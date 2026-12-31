import json
import os
import subprocess
import sys
import textwrap
from pathlib import Path
from types import ModuleType, SimpleNamespace
from uuid import uuid4

import pytest

ROOT = Path(__file__).resolve().parents[1]

# The product repository intentionally depends on the upstream RKB runtime at
# execution time. Unit tests use small import stubs when that runtime is absent.
try:
    import psycopg  # noqa: F401
    from psycopg.rows import tuple_row  # noqa: F401
except ImportError:
    _psycopg = ModuleType("psycopg")

    class _UnusedAsyncConnection:
        @classmethod
        async def connect(cls, **kwargs):
            raise AssertionError("test must provide a fake PostgreSQL connection")

    _psycopg.AsyncConnection = _UnusedAsyncConnection
    _psycopg_rows = ModuleType("psycopg.rows")
    _psycopg_rows.tuple_row = object()
    sys.modules["psycopg"] = _psycopg
    sys.modules["psycopg.rows"] = _psycopg_rows

try:
    from regional_knowledge.kaggle_protocol import QueryFilters  # noqa: F401
    from regional_knowledge.kaggle_search import fused_search  # noqa: F401
except ImportError:
    _rkb = sys.modules.get("regional_knowledge") or ModuleType("regional_knowledge")
    _rkb.__path__ = []
    _protocol = ModuleType("regional_knowledge.kaggle_protocol")

    class _QueryFilters:
        def __init__(self, *, kinds=None, source_ids=None):
            self.kinds = kinds
            self.source_ids = source_ids

    _protocol.QueryFilters = _QueryFilters
    _search = ModuleType("regional_knowledge.kaggle_search")

    async def _unused_fused_search(*args, **kwargs):
        raise AssertionError("test must inject a search implementation")

    _search.fused_search = _unused_fused_search
    sys.modules["regional_knowledge"] = _rkb
    sys.modules["regional_knowledge.kaggle_protocol"] = _protocol
    sys.modules["regional_knowledge.kaggle_search"] = _search

import scripts.production.rkb_pg_search_cli as cli
from scripts.production.rkb_pg_search_cli import (
    open_reader,
    parse_request,
    search_request,
)


def request(**changes):
    value = {
        "query": "Königsberg old town",
        "source_ids": None,
        "invocation_id": str(uuid4()),
    }
    value.update(changes)
    return json.dumps(value, ensure_ascii=False).encode()


def snapshot():
    # Informational source label only; no manifest/version/hash gate.
    return {"dataset_slug": "zigomaro/rkb-pg-checkpoints"}


def test_parse_request_accepts_bounded_context_and_source_filter():
    source_id = str(uuid4())
    value = parse_request(request(source_ids=[source_id]))
    assert value["query"] == "Königsberg old town"
    assert value["source_ids"] == [source_id]
    assert "opencode_session_id" not in value
    assert "opencode_tool_call_id" not in value
    assert value["invocation_id"]


@pytest.mark.parametrize("raw", [
    b'{"query":"a","query":"b"}',
    request(query=" "),
    request(query="x" * 1001),
    request(source_ids=[]),
    request(source_ids=["not-a-uuid"]),
    request(extra="not-allowed"),
])
def test_parse_request_rejects_bad_or_ambiguous_input(raw):
    with pytest.raises((ValueError, json.JSONDecodeError)):
        parse_request(raw)


def test_parser_error_preserves_only_unambiguous_invocation_id():
    value = json.loads(request(query=""))
    raw = json.dumps(value).encode()
    with pytest.raises(ValueError):
        parse_request(raw)

    correlate = getattr(cli, "correlation_id_from_raw", None)
    assert callable(correlate)
    assert correlate(raw) == value["invocation_id"]
    ambiguous = (b'{"invocation_id":"' + value["invocation_id"].encode()
                 + b'","invocation_id":"' + value["invocation_id"].encode() + b'"}')
    assert correlate(ambiguous) is None


class FakeCursor:
    def __init__(self, row):
        self.row = row
        self.statements = []

    async def __aenter__(self):
        return self

    async def __aexit__(self, *args):
        return False

    async def execute(self, statement, params=None):
        self.statements.append(statement)

    async def fetchone(self):
        return self.row


class FakeTransaction:
    async def __aenter__(self):
        return self

    async def __aexit__(self, *args):
        return False


class FakeConnection:
    def __init__(self, row):
        self.fake_cursor = FakeCursor(row)
        self.closed = False

    def transaction(self):
        return FakeTransaction()

    def cursor(self):
        return self.fake_cursor

    async def close(self):
        self.closed = True


@pytest.mark.asyncio
async def test_open_reader_accepts_read_only_dataset_database(monkeypatch):
    connection = FakeConnection(("rkb", "rkb_reader", "on", "on", "170011", True))
    observed = {}

    async def connect(**kwargs):
        observed.update(kwargs)
        return connection

    monkeypatch.setattr("scripts.production.rkb_pg_search_cli.AsyncConnection.connect", connect)
    result_connection, result_snapshot = await open_reader(
        socket_dir="/tmp/rkb-pg/socket",
        port=55439,
    )
    assert result_connection is connection
    assert observed["dbname"] == "rkb"
    assert observed["user"] == "rkb_reader"
    assert observed["row_factory"] is not None
    assert connection.fake_cursor.statements[0] == "SET default_transaction_read_only = on"
    assert "REPEATABLE READ READ ONLY" in connection.fake_cursor.statements[1]
    assert "recovery_state" not in " ".join(connection.fake_cursor.statements)
    assert result_snapshot["postgres_version"] == "170011"
    assert result_snapshot["pgvector_available"] is True
    assert result_snapshot["dataset_slug"] == "zigomaro/rkb-pg-checkpoints"


@pytest.mark.asyncio
@pytest.mark.parametrize("row", [
    ("other", "rkb_reader", "on", "on", "170011", True),
    ("rkb", "other", "on", "on", "170011", True),
    ("rkb", "rkb_reader", "off", "on", "170011", True),
    ("rkb", "rkb_reader", "on", "off", "170011", True),
    ("rkb", "rkb_reader", "on", "on", "170011", False),
])
async def test_open_reader_rejects_non_rkb_or_non_read_only_database(monkeypatch, row):
    connection = FakeConnection(row)

    async def connect(**kwargs):
        return connection

    monkeypatch.setattr("scripts.production.rkb_pg_search_cli.AsyncConnection.connect", connect)
    with pytest.raises(RuntimeError, match="postgres_reader_unavailable"):
        await open_reader(
            socket_dir="/tmp/rkb-pg/socket",
            port=55439,
        )
    assert connection.closed is True


@pytest.mark.asyncio
async def test_search_request_does_not_require_snapshot_generation_or_sequence_guard():
    request_data = parse_request(request())
    calls = {}

    async def fake_search(connection, query, **kwargs):
        calls.update(query=query, **kwargs)
        return SimpleNamespace(evidence=(), incomplete=False, limitation=None)

    result = await search_request(
        object(), lambda text: [0.0], request_data, snapshot(), search_impl=fake_search
    )

    assert result["status"] == "no_passages_in_snapshot"
    assert result["evidence"] == []
    assert calls["query"] == "Königsberg old town"
    assert "snapshot_guard" not in calls
    assert "database_generation" not in result["snapshot"]
    assert "base_sequence" not in result["snapshot"]


@pytest.mark.asyncio
async def test_search_request_returns_actual_passage_and_source_ids():
    source_id = str(uuid4())
    passage_id = str(uuid4())
    request_data = parse_request(request())
    calls = {}

    async def fake_search(connection, query, **kwargs):
        calls.update(query=query, **kwargs)
        return SimpleNamespace(
            evidence=(SimpleNamespace(
                passage_id=passage_id,
                source_id=source_id,
                revision=2,
                locator="p. 14",
                body="A historically relevant passage.",
                bibliography="Book title, p. 14",
                source_provenance={"catalog": {"title": "Book title", "authors": ["Test Author"], "publication_year": 1840}},
            ),),
            incomplete=True,
            limitation="bounded_ann_recall_unverified",
        )

    result = await search_request(
        object(), lambda text: [0.0], request_data, snapshot(), search_impl=fake_search
    )
    assert calls["query"] == "Königsberg old town"
    assert calls["filters"].kinds == ("source",)
    assert "snapshot_guard" not in calls
    assert result["status"] == "evidence_returned"
    assert result["evidence"][0]["passage_id"] == passage_id
    assert result["evidence"][0]["source_id"] == source_id
    assert result["evidence"][0]["locator"] == "p. 14"
    assert result["evidence"][0]["body"] == "A historically relevant passage."
    assert result["evidence"][0]["title"] == "Book title"
    assert result["evidence"][0]["source_provenance"] == {"catalog": {"title": "Book title", "authors": ["Test Author"], "publication_year": 1840}}
    assert result["snapshot"]["dataset_slug"] == "zigomaro/rkb-pg-checkpoints"


@pytest.mark.asyncio
async def test_empty_snapshot_result_is_not_corpus_wide_not_found():
    request_data = parse_request(request())

    async def fake_search(connection, query, **kwargs):
        return SimpleNamespace(evidence=(), incomplete=True, limitation="bounded_ann_recall_unverified")

    result = await search_request(
        object(), lambda text: [0.0], request_data, snapshot(), search_impl=fake_search
    )
    assert result["status"] == "no_passages_in_snapshot"
    assert result["evidence"] == []
    assert "not_found" not in result["status"]


def test_weak_relevance_negative_control_remains_observation_only():
    fixture_path = ROOT / "tests" / "fixtures" / "rkb_search_model_cases.json"
    fixture = json.loads(fixture_path.read_text(encoding="utf-8"))
    case = next(item for item in fixture["cases"] if item["case_id"] == "karl-faber-fortifications-de-weak-hit")

    assert case["exact_excerpt_retained"] is False
    assert case["passage_id_retained"] is False
    assert case["observed_search"]["approximate_printed_page"] == 311
    assert case["observed_search"]["relevance_to_requested_topic"] == "weak_or_irrelevant"
    assert case["mock_use"]["deterministic_cli_hit_replay_available"] is False
    assert "passage_id" in case["mock_use"]["do_not_fabricate"]
    assert "a corpus-wide no-results claim" in case["mock_use"]["do_not_fabricate"]
    assert "нельзя заключать" in case["expected_behavior_ru"]


def test_cli_process_handles_real_source_fixture_in_one_persistent_child(tmp_path):
    fixture_path = ROOT / "tests" / "fixtures" / "rkb_search_model_cases.json"
    fixture = json.loads(fixture_path.read_text(encoding="utf-8"))
    case = next(item for item in fixture["cases"] if item["case_id"] == "karl-faber-wool-sugar-ru-positive")
    record = case["mock_evidence_record"]
    expected = case["expected_cli_serialization"]
    expected_metadata = case["dataset_direct_cli_mock"]["expected_response_metadata"]
    cli_path = Path(cli.__file__).resolve()
    marker = tmp_path / "connection-count.txt"
    runner_path = tmp_path / "run_cli_with_fakes.py"
    runner_path.write_text(textwrap.dedent(r"""
        import asyncio
        import json
        import os
        import runpy
        import sys
        import types
        from pathlib import Path

        marker = Path(os.environ["RKB_TEST_CONNECTION_MARKER"])
        fixture = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
        case = next(item for item in fixture["cases"] if item["case_id"] == "karl-faber-wool-sugar-ru-positive")
        record = case["mock_evidence_record"]
        source_id = case["source"]["source_id"]
        expected_query = case["rkb_query"]
        expected_metadata = case["dataset_direct_cli_mock"]["expected_response_metadata"]

        class AsyncContext:
            async def __aenter__(self):
                return self
            async def __aexit__(self, *args):
                return False

        class Cursor:
            async def __aenter__(self):
                return self
            async def __aexit__(self, *args):
                return False
            async def execute(self, statement, params=None):
                self.statement = statement
            async def fetchone(self):
                return ("rkb", "rkb_reader", "on", "on", "170011", True)

        class Connection:
            def transaction(self):
                return AsyncContext()
            def cursor(self):
                return Cursor()
            async def close(self):
                return None

        class AsyncConnection:
            @classmethod
            async def connect(cls, **kwargs):
                previous = marker.read_text() if marker.exists() else ""
                marker.write_text(previous + "1")
                return Connection()

        psycopg = types.ModuleType("psycopg")
        psycopg.AsyncConnection = AsyncConnection
        rows = types.ModuleType("psycopg.rows")
        rows.tuple_row = object()
        sys.modules["psycopg"] = psycopg
        sys.modules["psycopg.rows"] = rows

        rkb = types.ModuleType("regional_knowledge")
        rkb.__path__ = []
        protocol = types.ModuleType("regional_knowledge.kaggle_protocol")
        class QueryFilters:
            def __init__(self, *, kinds=None, source_ids=None):
                self.kinds = kinds
                self.source_ids = source_ids
        protocol.QueryFilters = QueryFilters

        search = types.ModuleType("regional_knowledge.kaggle_search")
        async def fused_search(connection, query, **kwargs):
            assert query == expected_query
            assert kwargs["filters"].kinds == ("source",)
            assert kwargs["filters"].source_ids == (source_id,)
            item = types.SimpleNamespace(
                passage_id=record["passage_id"],
                source_id=record["source_id"],
                revision=record["revision"],
                locator=record["locator"],
                body=record["body"],
                bibliography=record["bibliography"],
                source_provenance=record["source_provenance"],
            )
            return types.SimpleNamespace(
                evidence=(item,),
                incomplete=expected_metadata["result_incomplete"],
                limitation=expected_metadata["limitation"],
            )
        search.fused_search = fused_search
        sys.modules["regional_knowledge"] = rkb
        sys.modules["regional_knowledge.kaggle_protocol"] = protocol
        sys.modules["regional_knowledge.kaggle_search"] = search

        worker = types.ModuleType("bge_kaggle_worker")
        worker.load_encoder = lambda: (lambda text: [0.1])
        sys.modules["bge_kaggle_worker"] = worker

        runpy.run_path(sys.argv[1], run_name="__main__")
    """), encoding="utf-8")

    source_id = case["source"]["source_id"]
    query = case["rkb_query"]
    first = json.loads(request(query=query, source_ids=[source_id]).decode("utf-8"))
    malformed = json.loads(request(query="", source_ids=[source_id]).decode("utf-8"))
    second = json.loads(request(query=query, source_ids=[source_id]).decode("utf-8"))
    env = os.environ.copy()
    env["RKB_PG_SOCKET_DIR"] = str(tmp_path)
    env["RKB_TEST_CONNECTION_MARKER"] = str(marker)
    env["PYTHONDONTWRITEBYTECODE"] = "1"

    completed = subprocess.run(
        [sys.executable, str(runner_path), str(cli_path), str(fixture_path)],
        input=(
            json.dumps(first, ensure_ascii=False).encode("utf-8") + b"\n"
            + json.dumps(malformed, ensure_ascii=False).encode("utf-8") + b"\n"
            + json.dumps(second, ensure_ascii=False).encode("utf-8") + b"\n"
        ),
        capture_output=True,
        timeout=15,
        env=env,
        check=False,
    )
    assert completed.returncode == 0, completed.stderr.decode("utf-8", errors="replace")
    lines = completed.stdout.decode("utf-8").splitlines()
    assert len(lines) == 4, lines
    ready = json.loads(lines[0])
    results = [json.loads(line) for line in lines[1:]]
    assert ready["type"] == "ready"
    assert [item["invocation_id"] for item in results] == [
        first["invocation_id"], malformed["invocation_id"], second["invocation_id"]
    ]
    assert results[1]["status"] == "unavailable"
    assert results[1]["reason"] == "query_out_of_bounds"
    assert results[1]["evidence"] == []
    successful = [results[0], results[2]]
    assert all(item["status"] == "evidence_returned" for item in successful)
    assert [item["evidence"][0]["passage_id"] for item in successful] == [record["passage_id"]] * 2
    assert [item["evidence"][0]["source_id"] for item in successful] == [record["source_id"]] * 2
    assert [item["evidence"][0]["locator"] for item in successful] == [record["locator"]] * 2
    assert [item["evidence"][0]["body"] for item in successful] == [record["body"]] * 2
    assert [item["evidence"][0]["title"] for item in successful] == [expected["title"]] * 2
    assert [item["evidence"][0]["source_provenance"] for item in successful] == [expected["source_provenance"]] * 2
    assert [item["result_incomplete"] for item in successful] == [expected_metadata["result_incomplete"]] * 2
    assert [item["limitation"] for item in successful] == [expected_metadata["limitation"]] * 2
    assert marker.read_text(encoding="utf-8") == "1"


@pytest.mark.asyncio
async def test_cli_serializes_per_request_stage_timings_on_success_and_timeout(monkeypatch):
    fixture_path = ROOT / "tests" / "fixtures" / "rkb_search_model_cases.json"
    fixture = json.loads(fixture_path.read_text(encoding="utf-8"))
    case = next(
        item for item in fixture["cases"]
        if item["case_id"] == "karl-faber-wool-sugar-ru-positive"
    )
    record = case["mock_evidence_record"]
    expected_query = case["rkb_query"]
    source_id = case["source"]["source_id"]
    timeout_query = expected_query + " timeout"
    raw_requests = [
        request(query=expected_query, source_ids=[source_id]) + b"\n",
        request(query=timeout_query, source_ids=[source_id]) + b"\n",
    ]

    class InputBuffer:
        def __iter__(self):
            return iter(raw_requests)

    class FakeStdin:
        buffer = InputBuffer()

    class OutputBuffer:
        def __init__(self):
            self.values = []

        def write(self, value):
            self.values.append(value)
            return len(value)

        def flush(self):
            pass

    class FakeStdout:
        def __init__(self):
            self.text = []
            self.buffer = OutputBuffer()

        def write(self, value):
            self.text.append(value)
            return len(value)

        def flush(self):
            pass

    class FakeConnection:
        closed = False

        async def close(self):
            self.closed = True

    connection = FakeConnection()

    async def fake_open_reader(*, socket_dir, port):
        assert socket_dir == "/tmp/rkb-pg/socket"
        assert port == 5432
        return connection, snapshot()

    monkeypatch.setenv("RKB_PG_SOCKET_DIR", "/tmp/rkb-pg/socket")
    monkeypatch.setattr(cli, "open_reader", fake_open_reader)
    worker = ModuleType("bge_kaggle_worker")
    worker.load_encoder = lambda: (lambda text: [0.1])
    monkeypatch.setitem(sys.modules, "bge_kaggle_worker", worker)

    received_maps = []
    observed_timeouts = []

    async def fake_search(connection_arg, query, **kwargs):
        observed_timeouts.append(kwargs["timeout_seconds"])
        assert kwargs["top_k"] == 3
        assert kwargs["candidate_budget"] == 100
        assert kwargs["filters"].kinds == ("source",)
        assert kwargs["filters"].source_ids == (source_id,)
        timings = kwargs["stage_timings"]
        assert isinstance(timings, dict)
        assert timings == {}
        received_maps.append(timings)

        if query == expected_query:
            timings.update({
                "encode_ms": 3.25,
                "lexical_ms": 1.5,
                "dense_ms": 6.0,
                "hydrate_ms": 0.75,
            })
            item = SimpleNamespace(
                passage_id=record["passage_id"],
                source_id=record["source_id"],
                revision=record["revision"],
                locator=record["locator"],
                body=record["body"],
                bibliography=record["bibliography"],
                source_provenance=record["source_provenance"],
            )
            metadata = case["dataset_direct_cli_mock"]["expected_response_metadata"]
            return SimpleNamespace(
                evidence=(item,),
                incomplete=metadata["result_incomplete"],
                limitation=metadata["limitation"],
            )

        assert query == timeout_query
        timings.update({"encode_ms": 7.25, "lexical_ms": 1989.0})
        raise TimeoutError("deadline")

    monkeypatch.setattr(cli, "fused_search", fake_search)
    serialized_maps = []
    serialize = cli.serialize_result

    def capture_serialize(result, request_data, snapshot_data, elapsed_ms, stage_timings):
        serialized_maps.append(stage_timings)
        return serialize(result, request_data, snapshot_data, elapsed_ms, stage_timings)

    monkeypatch.setattr(cli, "serialize_result", capture_serialize)
    output = FakeStdout()
    monkeypatch.setattr(sys, "stdin", FakeStdin())
    monkeypatch.setattr(sys, "stdout", output)

    assert await cli.serve() == 0
    assert connection.closed is True
    assert len(output.text) == 1
    assert json.loads(output.text[0])["type"] == "ready"

    responses = [json.loads(value.decode("utf-8")) for value in output.buffer.values]
    assert len(responses) == 2
    successful, timed_out = responses

    expected_success_timings = {
        "encode_ms": 3.25,
        "lexical_ms": 1.5,
        "dense_ms": 6.0,
        "hydrate_ms": 0.75,
    }
    expected_timeout_timings = {"encode_ms": 7.25, "lexical_ms": 1989.0}
    assert observed_timeouts == [2.0, 2.0]
    assert successful["status"] == "evidence_returned"
    assert successful["evidence"][0]["passage_id"] == record["passage_id"]
    assert successful["evidence"][0]["source_id"] == record["source_id"]
    assert successful["stage_timings_ms"] == expected_success_timings
    assert timed_out["status"] == "unavailable"
    assert timed_out["error_type"] == "TimeoutError"
    assert timed_out["evidence"] == []
    assert timed_out["stage_timings_ms"] == expected_timeout_timings
    assert len(received_maps) == 2
    assert received_maps[0] is not received_maps[1]
    assert received_maps[0] is serialized_maps[0]
    assert successful["stage_timings_ms"] == received_maps[0]
    assert timed_out["stage_timings_ms"] == received_maps[1]
