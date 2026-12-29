from __future__ import annotations

import asyncio
import json
import shutil
import sys
from pathlib import Path
from uuid import UUID

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


ROOT = Path(__file__).resolve().parents[1]
SERVER_SOURCE = ROOT / "scripts" / "production" / "rkb_opencode_mcp_server.py"
FIXTURE_SOURCE = ROOT / "tests" / "fixtures" / "rkb_search_konigsberg.json"


def test_mcp_search_returns_correlated_source_evidence_from_shared_cli(tmp_path):
    asyncio.run(_exercise_mcp_stdio(tmp_path))


async def _exercise_mcp_stdio(tmp_path: Path) -> None:
    fixture = json.loads(FIXTURE_SOURCE.read_text(encoding="utf-8"))
    workspace = tmp_path / "workspace"
    server_path = workspace / "scripts" / "production" / "rkb_opencode_mcp_server.py"
    fake_cli_path = workspace / "scripts" / "production" / "rkb_pg_search_cli.py"
    fixture_path = workspace / "tests" / "fixtures" / "rkb_search_konigsberg.json"

    server_path.parent.mkdir(parents=True)
    fixture_path.parent.mkdir(parents=True)
    shutil.copyfile(SERVER_SOURCE, server_path)
    shutil.copyfile(FIXTURE_SOURCE, fixture_path)

    fake_cli_path.write_text(
        """\
import json
import sys
import uuid
from pathlib import Path

root = Path(__file__).resolve().parents[2]
fixture = json.loads(
    (root / "tests" / "fixtures" / "rkb_search_konigsberg.json").read_text(encoding="utf-8")
)
print(json.dumps({"type": "ready", "snapshot": {"fixture_process": True}}), flush=True)

for raw in sys.stdin.buffer:
    request = json.loads(raw)
    with (root / "captured_requests.jsonl").open("a", encoding="utf-8") as request_log:
        request_log.write(json.dumps(request, ensure_ascii=False) + "\\n")
    invocation_id = str(uuid.UUID(request["invocation_id"]))
    response = {
        **fixture["cli_mock_response"],
        "invocation_id": invocation_id,
        "evidence": [fixture["evidence"]],
    }
    print(json.dumps(response, ensure_ascii=False, separators=(",", ":")), flush=True)
""",
        encoding="utf-8",
    )

    parameters = StdioServerParameters(
        command=sys.executable,
        args=[str(server_path)],
        cwd=str(workspace),
    )
    async with stdio_client(parameters) as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()
            listing = await session.list_tools()
            search_tools = [tool for tool in listing.tools if tool.name == "search"]
            assert len(search_tools) == 1

            result = await session.call_tool(
                "search",
                arguments={
                    "query": fixture["query"],
                    "source_ids": [fixture["source"]["source_id"]],
                },
            )

    assert result.is_error is False
    assert len(result.content) == 1
    assert result.content[0].type == "text"
    returned = json.loads(result.content[0].text)
    captured_requests = [
        json.loads(line)
        for line in (workspace / "captured_requests.jsonl")
        .read_text(encoding="utf-8")
        .splitlines()
    ]
    assert len(captured_requests) == 1
    request = captured_requests[0]
    assert set(request) == {"query", "source_ids", "invocation_id"}
    assert request["query"] == fixture["query"]
    assert request["source_ids"] == [fixture["source"]["source_id"]]
    assert UUID(request["invocation_id"])
    assert returned["invocation_id"] == request["invocation_id"]

    assert returned["codec"] == fixture["cli_mock_response"]["codec"]
    assert returned["status"] == fixture["cli_mock_response"]["status"]
    assert returned["result_incomplete"] is True
    assert returned["limitation"] == fixture["cli_mock_response"]["limitation"]
    assert UUID(returned["invocation_id"])
    assert returned["evidence"] == [fixture["evidence"]]
    assert returned["evidence"][0]["passage_id"] == fixture["source"]["passage_id"]
    assert returned["evidence"][0]["source_id"] == fixture["source"]["source_id"]
    assert returned["evidence"][0]["body"] == fixture["excerpt_verbatim"]
    assert returned["evidence"][0]["locator"] == fixture["source"]["locator"]
    assert returned["evidence"][0]["source_provenance"] == fixture["fused_search_source_provenance"]
