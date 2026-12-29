import hashlib
import json
from pathlib import Path
from types import SimpleNamespace
from uuid import UUID

import pytest

from scripts.production.rkb_googleai_rkb_cli_tool_turn import (
    MissingCandidateContent,
    rkb_googleai_rkb_cli_tool_turn,
)

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "tests" / "fixtures" / "rkb_search_model_cases.json"


def _golden_result(case, invocation_id):
    record = case["mock_evidence_record"]
    expected = case["expected_cli_serialization"]
    metadata = case["dataset_direct_cli_mock"]["expected_response_metadata"]
    evidence = {**record, **expected}
    return {
        "codec": "rkb.local-search-result.v1",
        "status": metadata["status"],
        "invocation_id": invocation_id,
        "snapshot": {"dataset_slug": "zigomaro/rkb-pg-checkpoints"},
        "query_sha256": hashlib.sha256(case["rkb_query"].encode()).hexdigest(),
        "result_incomplete": metadata["result_incomplete"],
        "limitation": metadata["limitation"],
        "elapsed_ms": 1.0,
        "evidence": [evidence],
    }


class _FakeCLI:
    def __init__(self, case):
        self.case = case
        self.requests = []
        self.stdin = SimpleNamespace(write=self._write, flush=lambda: None, close=lambda: None)
        self.stdout = SimpleNamespace(readline=self._readline)

    def _write(self, line):
        self.requests.append(json.loads(line))

    def _readline(self):
        invocation_id = self.requests[-1]["invocation_id"]
        return json.dumps(_golden_result(self.case, invocation_id), ensure_ascii=False) + "\n"

    def wait(self):
        return 0


@pytest.mark.asyncio
@pytest.mark.parametrize("model", ["gemini-3.5-flash-lite", "gemma-4-26b-a4b-it"])
async def test_same_turn_preserves_original_candidate_and_correlates_golden_cli_result(model):
    case = next(x for x in json.loads(FIXTURE.read_text(encoding="utf-8"))["cases"]
                if x["case_id"] == "karl-faber-wool-sugar-ru-positive")
    source_id = case["source"]["source_id"]
    signature = "opaque-thought-signature-sentinel"
    original_candidate = SimpleNamespace(parts=[SimpleNamespace(thought_signature=signature)])
    usage = SimpleNamespace(input_tokens=8, total_tokens=11)
    function_calls = [
        {"name": "rkb_search", "args": {"query": case["rkb_query"], "source_ids": [source_id]}, "id": "google-call-17"},
        {"name": "rkb_search", "args": {"query": case["rkb_query"], "source_ids": [source_id]}, "id": "google-call-18"},
    ]

    class FakeGoogleAIClient:
        def __init__(self):
            self.requests = []
            self.responses = [
                SimpleNamespace(text="", usage=usage, function_calls=function_calls, candidate_content=original_candidate),
                SimpleNamespace(text="The source describes the wool trade and sugar refineries.", usage=usage, function_calls=(), candidate_content=None),
            ]

        async def generate_content_structured_async(self, **request):
            self.requests.append(request)
            return self.responses.pop(0)

    client = FakeGoogleAIClient()
    children = []

    def make_child():
        child = _FakeCLI(case)
        children.append(child)
        return child

    result = await rkb_googleai_rkb_cli_tool_turn(
        client, "Find sources about Königsberg trade", model=model, cli_factory=make_child
    )

    assert len(client.requests) == 2
    assert all(request["model"] == model for request in client.requests)
    declarations = client.requests[0]["generation_config"]["tools"][0]["function_declarations"]
    assert len(declarations) == 1 and declarations[0]["name"] == "rkb_search"
    assert set(declarations[0]["parameters"]["properties"]) == {"query", "source_ids"}
    assert declarations[0]["parameters"]["required"] == ["query"]
    second_prompt = client.requests[1]["prompt"]
    assert second_prompt[-2] is original_candidate
    responses = [part["function_response"] for part in second_prompt[-1]["parts"]]
    assert [item["name"] for item in responses] == ["rkb_search", "rkb_search"]
    assert [item["id"] for item in responses] == ["google-call-17", "google-call-18"]
    assert [item["response"] for item in responses] == list(result.cli_results)

    assert len(children) == 1
    requests = children[0].requests
    assert len(requests) == 2
    for request in requests:
        assert set(request) == {"query", "source_ids", "invocation_id"}
        assert request["query"] == case["rkb_query"]
        assert request["source_ids"] == [source_id]
        UUID(request["invocation_id"])
    assert requests[0]["invocation_id"] != requests[1]["invocation_id"]
    evidence = result.cli_results[0]["evidence"][0]
    assert result.text.startswith("The source describes")
    assert evidence["passage_id"] == case["mock_evidence_record"]["passage_id"]
    assert evidence["source_id"] == source_id
    assert evidence["locator"] == case["mock_evidence_record"]["locator"]
    assert evidence["source_provenance"] == case["expected_cli_serialization"]["source_provenance"]
    assert result.usage == (usage, usage)
    assert signature not in repr(result)

    source = Path(__import__("scripts.production.rkb_googleai_rkb_cli_tool_turn", fromlist=["__file__"]).__file__).read_text()
    for forbidden in ("google.genai", "mcp", "os.environ", "fused_search", "thought_signature"):
        assert forbidden not in source


@pytest.mark.asyncio
async def test_missing_candidate_content_fails_before_cli_creation():
    class MissingContentClient:
        async def generate_content_structured_async(self, **_):
            return SimpleNamespace(text="", usage=None, function_calls=[{"name": "rkb_search", "args": {"query": "Königsberg"}}])

    starts = []

    def make_child():
        starts.append(True)
        raise AssertionError("CLI must not start without provider-native candidate Content")

    with pytest.raises(MissingCandidateContent, match="candidate_content_required"):
        await rkb_googleai_rkb_cli_tool_turn(
            MissingContentClient(), "Find sources", model="gemini-test", cli_factory=make_child
        )
    assert starts == []