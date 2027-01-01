import json
from enum import Enum
from pathlib import Path
from types import SimpleNamespace
from uuid import UUID

import pytest

from scripts.production import rkb_googleai_rkb_cli_tool_turn as cli
from scripts.production import rkb_gemini_live_rkb_cli_screening as screening

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "tests" / "fixtures" / "rkb_search_model_cases.json"


class _Modality(Enum):
    TEXT = "TEXT"
    AUDIO = "AUDIO"


class _FakeCLI:
    def __init__(self, evidence):
        self.evidence = evidence
        self.requests = []
        self.ready = True
        self.stdin_closed = False
        self.wait_calls = 0
        self.stdin = SimpleNamespace(
            write=self._write, flush=lambda: None,
            close=lambda: setattr(self, "stdin_closed", True),
        )
        self.stdout = SimpleNamespace(readline=self._readline)

    def _write(self, line):
        self.requests.append(json.loads(line))

    def _readline(self):
        if self.ready:
            self.ready = False
            return '{"type":"ready"}\n'
        request = self.requests[-1]
        evidence = (self.evidence.get(request["query"], self.evidence)
                    if isinstance(self.evidence, dict) else self.evidence)
        evidence_rows = evidence if isinstance(evidence, list) else [evidence]
        return json.dumps({
            "codec": "rkb.local-search-result.v1",
            "status": "evidence_returned",
            "invocation_id": request["invocation_id"],
            "evidence": evidence_rows,
        }) + "\n"

    def wait(self):
        self.wait_calls += 1
        return 0


class _FakeLiveSession:
    def __init__(self, events):
        self.events = events
        self.sent = []
        self.received = []
        self.timeline = []
        self.receive_calls = 0
        self.complete_calls = 0
        self.detach_calls = 0

    async def send(self, message):
        self.sent.append(message)
        self.timeline.append(("send", message))

    async def receive(self):
        self.receive_calls += 1
        for event in self.events:
            if callable(event):
                event = event(self.sent)
            self.received.append(event)
            self.timeline.append(("receive", event))
            yield event

    async def complete(self):
        self.complete_calls += 1
        self.timeline.append(("complete", None))

    async def detach(self):
        self.detach_calls += 1
        self.timeline.append(("detach", None))


@pytest.mark.asyncio
async def test_live_post_function_call_cli_correlation_and_evidence_roundtrip(monkeypatch):
    case = next(item for item in json.loads(FIXTURE.read_text(encoding="utf-8"))["cases"]
                if item["case_id"] == "karl-faber-wool-sugar-ru-positive")
    record = case["mock_evidence_record"]
    evidence = {**record, **case["expected_cli_serialization"]}
    source_id = case["source"]["source_id"]
    live_call_id = "live-call-17"
    post_text = "Кёнигсбергский торговый пост для проверки"

    decision = {
        "substantive_subject": True,
        "rkb_evidence_supports_useful_comment": True,
        "reason": "The returned passage directly supports the historical trade topic.",
        "evidence_refs": [{
            "source_id": record["source_id"],
            "passage_id": record["passage_id"],
            "locator": record["locator"],
        }],
    }
    events = [
        {"event_type": "function_call", "call_id": live_call_id, "name": "rkb_search",
         "arguments": {"query": case["rkb_query"], "source_ids": [source_id]}},
        {"event_type": "output.audio.append", "data": b"audio-must-not-be-buffered"},
        {"event_type": "output.transcript.delta", "source": "model",
         "transcription_type": "interim", "text": '{"invalid":'},
        {"event_type": "output.transcript.delta", "source": "user",
         "transcription_type": "final", "text": '{"invalid":true}'},
        {"event_type": "output.transcript.delta", "source": "model",
         "transcription_type": "final", "text": json.dumps(decision, separators=(",", ":"))},
        {"event_type": "interaction.status_update", "status": "idle"},
        {"event_type": "usage_update", "usage": SimpleNamespace(total_input_tokens=900)},
        SimpleNamespace(event_type="interaction.completed", usage=SimpleNamespace(
            total_input_tokens=18, total_output_tokens=6, total_tokens=24,
            input_tokens_by_modality=[
                SimpleNamespace(modality=_Modality.TEXT, tokens=13),
                SimpleNamespace(modality=_Modality.AUDIO, tokens=5),
            ],
            total_audio_seconds=4, unknown_sentinel="must-not-leak")),
    ]
    session = _FakeLiveSession(events)
    child = _FakeCLI(evidence)
    popen_calls = []

    def fake_popen(args, **kwargs):
        popen_calls.append((args, kwargs))
        return child

    monkeypatch.setattr(cli.subprocess, "Popen", fake_popen)
    result = await screening.rkb_gemini_live_rkb_cli_screening(session, post_text)

    assert {key: value for key, value in result.items() if key != "usage"} == decision
    assert result["usage"] == {
        "total_input_tokens": 18, "total_output_tokens": 6, "total_tokens": 24,
        "input_tokens_by_modality": [
            {"modality": "TEXT", "tokens": 13}, {"modality": "AUDIO", "tokens": 5},
        ],
        "total_audio_seconds": 4,
    }
    assert "total_cached_tokens" not in result["usage"]
    assert "total_standby_seconds" not in result["usage"]
    assert "unknown_sentinel" not in result["usage"]
    assert session.sent[0] == post_text
    assert len(session.sent) == 2
    function_result = session.sent[1]
    assert set(function_result) == {"event_type", "call_id", "name", "is_error", "result"}
    assert function_result["event_type"] == "function_result"
    assert function_result["call_id"] == live_call_id
    assert function_result["name"] == "rkb_search" and function_result["is_error"] is False
    assert function_result["result"]["evidence"] == [evidence]

    assert len(popen_calls) == 1
    assert popen_calls[0][0][-1].endswith("rkb_pg_search_cli.py")
    assert len(child.requests) == 1
    request = child.requests[0]
    assert set(request) == {"query", "source_ids", "invocation_id"}
    assert request["query"] == case["rkb_query"] and request["source_ids"] == [source_id]
    assert UUID(request["invocation_id"]).version == 4
    assert request["invocation_id"] != live_call_id
    assert function_result["result"]["invocation_id"] == request["invocation_id"]

    assert result["evidence_refs"] == [{
        "source_id": evidence["source_id"], "passage_id": evidence["passage_id"],
        "locator": evidence["locator"],
    }]
    assert session.receive_calls == 1 and session.complete_calls == 1 and session.detach_calls == 1
    assert child.stdin_closed and child.wait_calls == 1
    assert b"audio-must-not-be-buffered" not in repr(result).encode()

    missing_decision = {**decision, "substantive_subject": False,
                        "rkb_evidence_supports_useful_comment": False, "evidence_refs": []}
    missing_session = _FakeLiveSession([
        {"event_type": "output.transcript.delta", "source": "model",
         "transcription_type": "final", "text": json.dumps(missing_decision)},
        {"event_type": "interaction.status_update", "status": "idle"},
        {"event_type": "interaction.completed"},
    ])
    with pytest.raises(ValueError, match="live_usage_receipt_missing"):
        await screening.rkb_gemini_live_rkb_cli_screening(missing_session, post_text)
    assert missing_session.complete_calls == 1 and missing_session.detach_calls == 1

    source = Path(screening.__file__).read_text(encoding="utf-8")
    assert all(value not in source for value in ("google.genai", "genai.Client", "interactions.create"))


@pytest.mark.asyncio
async def test_live_session_detaches_once_when_interaction_fails_after_ingress():
    session = _FakeLiveSession([{"event_type": "error"}])
    assert not hasattr(session, "close")

    with pytest.raises(RuntimeError, match="live_interaction_error"):
        await screening.rkb_gemini_live_rkb_cli_screening(session, "candidate post")

    assert session.sent == ["candidate post"]
    assert session.detach_calls == 1

@pytest.mark.asyncio
async def test_live_three_dependent_searches_share_one_interaction_and_union_evidence(monkeypatch):
    case = next(item for item in json.loads(FIXTURE.read_text(encoding="utf-8"))["cases"]
                if item["case_id"] == "karl-faber-wool-sugar-ru-positive")
    record = case["mock_evidence_record"]
    source_id = case["source"]["source_id"]
    post_text = "Кёнигсбергский торговый пост для трёх последовательных поисков"
    records = [
        {**record, "passage_id": f"{record['passage_id']}-chain-{index}",
         "locator": f"{record['locator']}:chain-{index}"}
        for index in range(1, 4)
    ]
    first_query = case["rkb_query"]
    dependent_queries = []
    evidence_by_query = {first_query: records[0]}

    def second_call(sent):
        first_result = sent[-1]
        assert first_result["event_type"] == "function_result"
        assert first_result["call_id"] == "live-call-1"
        query = "follow passage " + first_result["result"]["evidence"][0]["passage_id"]
        dependent_queries.append(query)
        evidence_by_query[query] = records[1]
        return {"event_type": "function_call", "call_id": "live-call-2", "name": "rkb_search",
                "arguments": {"query": query, "source_ids": [source_id]}}

    def third_call(sent):
        second_result = sent[-1]
        assert second_result["event_type"] == "function_result"
        assert second_result["call_id"] == "live-call-2"
        query = "verify locator " + second_result["result"]["evidence"][0]["locator"]
        dependent_queries.append(query)
        evidence_by_query[query] = records[2]
        return {"event_type": "function_call", "call_id": "live-call-3", "name": "rkb_search",
                "arguments": {"query": query, "source_ids": [source_id]}}

    decision = {
        "substantive_subject": True,
        "rkb_evidence_supports_useful_comment": True,
        "reason": "The combined passages support the subject across all three sequential searches.",
        "evidence_refs": [
            {"source_id": item["source_id"], "passage_id": item["passage_id"],
             "locator": item["locator"]}
            for item in records
        ],
    }

    def final_answer(sent):
        assert len(sent) == 4
        assert [item["call_id"] for item in sent[1:]] == [
            "live-call-1", "live-call-2", "live-call-3"
        ]
        assert sent[-1]["result"]["evidence"] == [records[2]]
        return {"event_type": "output.transcript.delta", "source": "model",
                "transcription_type": "final",
                "text": json.dumps(decision, separators=(",", ":"))}

    session = _FakeLiveSession([
        {"event_type": "interaction.status_update", "status": "idle"},
        {"event_type": "function_call", "call_id": "live-call-1", "name": "rkb_search",
         "arguments": {"query": first_query, "source_ids": [source_id]}},
        second_call,
        third_call,
        final_answer,
        {"event_type": "interaction.status_update", "status": "idle"},
        SimpleNamespace(event_type="interaction.completed", usage=SimpleNamespace(
            total_input_tokens=31, total_output_tokens=12, total_tokens=43)),
    ])
    child = _FakeCLI(evidence_by_query)
    popen_calls = []

    def fake_popen(args, **kwargs):
        popen_calls.append((args, kwargs))
        return child

    monkeypatch.setattr(cli.subprocess, "Popen", fake_popen)
    result = await screening.rkb_gemini_live_rkb_cli_screening(session, post_text)

    assert {key: value for key, value in result.items() if key != "usage"} == decision
    assert result["usage"] == {
        "total_input_tokens": 31, "total_output_tokens": 12, "total_tokens": 43
    }
    assert session.sent[0] == post_text
    assert len(session.sent) == 4
    function_results = session.sent[1:]
    assert [item["call_id"] for item in function_results] == [
        "live-call-1", "live-call-2", "live-call-3"
    ]
    assert all(item["event_type"] == "function_result"
               and item["name"] == "rkb_search" and item["is_error"] is False
               for item in function_results)
    assert [item["result"]["evidence"] for item in function_results] == [
        [records[0]], [records[1]], [records[2]]
    ]

    assert len(popen_calls) == 1
    assert popen_calls[0][0][-1].endswith("rkb_pg_search_cli.py")
    assert len(child.requests) == 3
    assert [item["query"] for item in child.requests] == [
        first_query, *dependent_queries
    ]
    invocation_ids = [item["invocation_id"] for item in child.requests]
    assert len(set(invocation_ids)) == 3
    assert all(UUID(value).version == 4 for value in invocation_ids)
    assert [item["result"]["invocation_id"] for item in function_results] == invocation_ids
    assert result["evidence_refs"] == decision["evidence_refs"]

    assert session.receive_calls == 1
    assert session.complete_calls == 1 and session.detach_calls == 1
    final_index = next(i for i, (kind, event) in enumerate(session.timeline)
                       if kind == "receive" and isinstance(event, dict)
                       and event.get("event_type") == "output.transcript.delta")
    complete_index = next(i for i, (kind, _) in enumerate(session.timeline)
                          if kind == "complete")
    completed_index = next(i for i, (kind, event) in enumerate(session.timeline)
                           if kind == "receive"
                           and cli._field(event, "event_type") == "interaction.completed")
    assert final_index < complete_index < completed_index
    assert child.stdin_closed and child.wait_calls == 1

    unknown_session = _FakeLiveSession([
        {"event_type": "function_call", "call_id": "unknown-call", "name": "other_tool",
         "arguments": {}}
    ])
    with pytest.raises(ValueError, match="unsupported_function_call"):
        await screening.rkb_gemini_live_rkb_cli_screening(unknown_session, post_text)
    assert unknown_session.sent == [post_text]
    assert unknown_session.complete_calls == 0 and unknown_session.detach_calls == 1

    malformed_session = _FakeLiveSession([
        {"event_type": "function_call", "call_id": "malformed-call", "name": "rkb_search",
         "arguments": {"query": first_query, "unexpected": True}}
    ])
    with pytest.raises(ValueError, match="invalid_rkb_search_arguments"):
        await screening.rkb_gemini_live_rkb_cli_screening(malformed_session, post_text)
    assert malformed_session.sent == [post_text]
    assert malformed_session.complete_calls == 0 and malformed_session.detach_calls == 1
    assert len(popen_calls) == 1
