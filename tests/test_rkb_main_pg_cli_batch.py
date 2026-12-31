import ast
import hashlib
import json
import subprocess
from pathlib import Path

import pytest


NOTEBOOK_PATH = Path(__file__).resolve().parents[1] / "notebooks" / "main" / "rkb-vk-comments-monitor.ipynb"
SOURCE_ID = "3b415103-a921-4008-b5d6-b0d418b06588"
FIXTURE_SHA256 = "34e2b2e353dea313abbfa42488867af937535e8e8cb0caa720fbc8c46843e355"
EXPECTED_QUERIES = [
    "Как Карл Фабер описывает торговлю шерстью и сахаром?",
    "Welche Rolle spielten Handel, Wolle und Zucker in Königsberg und Ostpreußen?",
    "How did regional trade and urban life shape historical Königsberg in Prussia?",
]


@pytest.mark.skipif(
    not NOTEBOOK_PATH.is_file(),
    reason="The Main Notebook is pulled from Kaggle into the isolated handoff before this test.",
)
def test_main_notebook_runs_three_source_scoped_queries_in_one_same_run_cli(monkeypatch, tmp_path):
    notebook = json.loads(NOTEBOOK_PATH.read_text(encoding="utf-8"))

    cell4_source = notebook["cells"][4].get("source", "")
    cell4_source = "".join(cell4_source) if isinstance(cell4_source, list) else cell4_source
    tree = ast.parse(cell4_source)
    function_node = next(
        node for node in tree.body
        if isinstance(node, ast.FunctionDef) and node.name == "_rkb_main_pg_cli_batch"
    )
    module = ast.Module(body=[function_node], type_ignores=[])
    namespace = {}
    exec(compile(ast.fix_missing_locations(module), str(NOTEBOOK_PATH), "exec"), namespace)
    batch = namespace["_rkb_main_pg_cli_batch"]

    cell6_source = notebook["cells"][6].get("source", "")
    cell6_source = "".join(cell6_source) if isinstance(cell6_source, list) else cell6_source
    run_id_at = cell6_source.index('run_id = "rkb-vk-monitor-"')
    call_at = cell6_source.index("RKB_MAIN_PG_CLI_RECEIPT = _rkb_main_pg_cli_batch(")
    vk_branch_at = cell6_source.index("if isinstance(VK_USER_TOKEN_RKB_COMMENTS")
    assert run_id_at < call_at < vk_branch_at

    cell7_source = notebook["cells"][7].get("source", "")
    cell7_source = "".join(cell7_source) if isinstance(cell7_source, list) else cell7_source
    assert "rkb_pg_cli_batch_status" in cell7_source
    assert 'receipt["rkb_main_pg_cli_receipt_file"]' in cell7_source

    calls = []

    def fake_run(command, *, input, env, capture_output, text, check):
        calls.append((command, input, env, capture_output, text, check))
        requests = [json.loads(line) for line in input.splitlines() if line.strip()]
        assert [row["query"] for row in requests] == EXPECTED_QUERIES
        assert all(set(row) == {"query", "source_ids", "invocation_id"} for row in requests)
        assert all(row["source_ids"] == [SOURCE_ID] for row in requests)
        ready = {
            "type": "ready",
            "snapshot": {
                "dataset_slug": "zigomaro/rkb-pg-checkpoints",
                "postgres_version": "170011",
                "pgvector_available": True,
            },
        }
        responses = []
        for request in requests:
            evidence = []
            for index in range(3):
                evidence.append({
                    "passage_id": f"test-passage-{request['invocation_id']}-{index}",
                    "source_id": SOURCE_ID,
                    "locator": f"printed page {309 + index}",
                    "title": "Die Haupt- und Residenz-Stadt Königsberg in Preußen",
                    "body": "synthetic regression excerpt",
                    "source_provenance": {
                        "catalog": {
                            "title": "Die Haupt- und Residenz-Stadt Königsberg in Preußen",
                            "authors": ["Karl Faber"],
                            "publication_year": 1840,
                        }
                    },
                })
            responses.append({
                "codec": "rkb.local-search-result.v1",
                "status": "evidence_returned",
                "invocation_id": request["invocation_id"],
                "snapshot": {"dataset_slug": "zigomaro/rkb-pg-checkpoints"},
                "elapsed_ms": 4.2,
                "stage_timings_ms": {"lexical_ms": 1.0, "vector_ms": 2.0},
                "result_incomplete": True,
                "limitation": "bounded_candidate_fusion_unverified",
                "evidence": evidence,
            })
        stdout = "\n".join(
            json.dumps(frame, ensure_ascii=False) for frame in [ready, *responses]
        ) + "\n"
        return subprocess.CompletedProcess(command, 0, stdout, "")

    monkeypatch.setattr(subprocess, "run", fake_run)
    pg_open_record = {
        "status": "postgres_open_read_only_sql_pass",
        "postgres": {
            "version": "postgres (PostgreSQL) 17.11",
            "tcp_disabled": True,
            "default_transaction_read_only": True,
        },
        "rkb_read_only_sql": {"exit_code": 0, "role": "postgres", "line_count": 83},
        "database_mutations": 0,
        "dataset_mutations": 0,
    }
    receipt = batch(
        tmp_path / "rkb_pg_search_cli.py",
        {"RKB_PG_SOCKET_DIR": "/tmp/pgsocket", "RKB_PG_PORT": "55439"},
        tmp_path,
        "test-cli-source-sha256",
        "rkb-vk-monitor-test",
        pg_open_record,
    )

    assert len(calls) == 1, "all three request lines must use one persistent CLI process"
    requests = [
        json.loads(line)
        for line in (tmp_path / "rkb_pg_cli_requests.jsonl").read_text(encoding="utf-8").splitlines()
    ]
    responses = [
        json.loads(line)
        for line in (tmp_path / "rkb_pg_cli_responses.jsonl").read_text(encoding="utf-8").splitlines()
    ]
    assert len({row["invocation_id"] for row in requests}) == 3
    assert [row["invocation_id"] for row in responses] == [
        row["invocation_id"] for row in requests
    ]
    assert receipt["run_id"] == "rkb-vk-monitor-test"
    assert receipt["fixture_source_sha256"] == FIXTURE_SHA256
    assert receipt["cli_process_count"] == 1
    assert receipt["all_invocations_correlated"] is True
    assert receipt["all_passages_source_scoped"] is True
    assert receipt["evidence_count"] == 9
    assert receipt["status"] == "partial"
    assert receipt["result_incomplete"] is True
    assert receipt["limitation"] == ["bounded_candidate_fusion_unverified"]
    assert receipt["postgres_read_only"]["sql_line_count"] == 83
    assert receipt["postgres_read_only"]["default_transaction_read_only"] is True
    assert receipt["postgres_read_only"]["database_mutations"] == 0
    assert receipt["postgres_read_only"]["dataset_mutations"] == 0
    assert all(item["stage_timings_ms"] for item in receipt["response_summaries"])
    assert receipt["request_sha256"] == hashlib.sha256(
        (tmp_path / "rkb_pg_cli_requests.jsonl").read_bytes()
    ).hexdigest()
    assert receipt["response_sha256"] == hashlib.sha256(
        (tmp_path / "rkb_pg_cli_responses.jsonl").read_bytes()
    ).hexdigest()
