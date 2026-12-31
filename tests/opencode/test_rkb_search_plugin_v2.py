"""Kaggle-runtime integration tests for the native OpenCode V2 RKB tool.

The tests require an already-installed OpenCode v2 CLI and a zero-cost model
configured by the Kaggle notebook. They do not install dependencies or touch
the production CLI. The mock test replaces only the CLI child process.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
import uuid


ROOT = Path(__file__).resolve().parents[2]
PLUGIN_SOURCE = ROOT / ".opencode" / "plugins" / "rkb-search" / "index.ts"
FIXTURE_PATH = ROOT / "tests" / "fixtures" / "rkb_search_konigsberg.json"
PASSAGE_ID = "c44b4edc-c544-5fe9-9d42-ad578af43485"
SOURCE_ID = "3b415103-a921-4008-b5d6-b0d418b06588"


def _runtime() -> tuple[str, str]:
    binary = os.environ.get("RKB_OPENCODE_BIN") or shutil.which("opencode")
    model = os.environ.get("RKB_OPENCODE_MODEL")
    if not binary or not model:
        raise unittest.SkipTest(
            "Set RKB_OPENCODE_BIN and RKB_OPENCODE_MODEL in the existing Kaggle OpenCode runtime"
        )
    return binary, model


def _find_result_frame(value):
    if isinstance(value, dict):
        if value.get("codec") == "rkb.local-search-result.v1":
            return value
        for nested in value.values():
            found = _find_result_frame(nested)
            if found is not None:
                return found
    elif isinstance(value, list):
        for nested in value:
            found = _find_result_frame(nested)
            if found is not None:
                return found
    elif isinstance(value, str) and "rkb.local-search-result.v1" in value:
        try:
            return _find_result_frame(json.loads(value))
        except (json.JSONDecodeError, TypeError):
            return None
    return None


def _extract_result_frame(transcript: str) -> dict:
    for line in transcript.splitlines():
        try:
            frame = _find_result_frame(json.loads(line))
        except json.JSONDecodeError:
            frame = _find_result_frame(line)
        if frame is not None:
            return frame
    frame = _find_result_frame(transcript)
    if frame is None:
        raise AssertionError("OpenCode JSON transcript omitted the actual correlated RKB result frame")
    return frame


def _write_receipt(name: str, receipt: dict) -> None:
    directory = os.environ.get("RKB_OPENCODE_RECEIPT_DIR")
    if not directory:
        return
    root = Path(directory)
    root.mkdir(parents=True, exist_ok=True)
    (root / name).write_text(
        json.dumps(receipt, ensure_ascii=False, sort_keys=True, indent=2) + "\n",
        encoding="utf-8",
    )


def _write_fake_cli(path: Path) -> None:
    script = r'''import hashlib
import json
import os
import sys
import uuid

fixture = json.loads(open(os.environ["RKB_FIXTURE_PATH"], encoding="utf-8").read())
source = fixture["source"]
item = fixture["evidence"]
print(json.dumps({"type": "ready", "snapshot": {"dataset_slug": "zigomaro/rkb-pg-checkpoints"}}, ensure_ascii=False), flush=True)

for raw in sys.stdin:
    request = json.loads(raw)
    if set(request) != {"query", "source_ids", "invocation_id"}:
        raise SystemExit("invalid_request_shape")
    uuid.UUID(request["invocation_id"])
    if request["query"] != fixture["query"]:
        raise SystemExit("unexpected_query")
    if request["source_ids"] != [source["source_id"]]:
        raise SystemExit("unexpected_source_ids")
    with open(os.environ["RKB_FAKE_CLI_RECEIPT"], "a", encoding="utf-8") as receipt:
        receipt.write(json.dumps(request, ensure_ascii=False) + "\n")

    result = {
        "codec": "rkb.local-search-result.v1",
        "status": "evidence_returned",
        "invocation_id": request["invocation_id"],
        "snapshot": {"dataset_slug": "zigomaro/rkb-pg-checkpoints"},
        "query_sha256": hashlib.sha256(request["query"].encode("utf-8")).hexdigest(),
        "result_incomplete": fixture["cli_mock_response"]["result_incomplete"],
        "limitation": fixture["cli_mock_response"]["limitation"],
        "elapsed_ms": 1.0,
        "evidence": [{
            "passage_id": item["passage_id"],
            "source_id": item["source_id"],
            "revision": item["revision"],
            "locator": item["locator"],
            "title": source["title"],
            "source_provenance": item["source_provenance"],
            "body": item["body"],
            "bibliography": item["bibliography"],
        }],
    }
    sys.stdout.write(json.dumps(result, ensure_ascii=False, separators=(",", ":")) + "\n")
    sys.stdout.flush()
'''
    path.write_text(script, encoding="utf-8")


class NativeOpenCodeRkbToolTests(unittest.TestCase):
    def setUp(self) -> None:
        if not PLUGIN_SOURCE.is_file():
            raise unittest.SkipTest("native plugin source is not present")
        if not FIXTURE_PATH.is_file():
            raise unittest.SkipTest("golden fixture is not present")
        self.fixture = json.loads(FIXTURE_PATH.read_text(encoding="utf-8"))
        self.binary, self.model = _runtime()
        self.timeout = int(os.environ.get("RKB_OPENCODE_TEST_TIMEOUT", "360"))

    def _invoke(
        self,
        cli_path: str,
        *,
        receipt_path: str | None = None,
        query: str | None = None,
    ) -> tuple[str, dict]:
        query = query or self.fixture["query"]
        with tempfile.TemporaryDirectory(prefix="rkb-opencode-v2-") as raw_dir:
            root = Path(raw_dir)
            workdir = root / "workdir"
            home = root / "home"
            plugin_dir = workdir / ".opencode" / "plugins" / "rkb-search"
            plugin_dir.mkdir(parents=True)
            home.mkdir()
            shutil.copy2(PLUGIN_SOURCE, plugin_dir / "index.ts")

            config = {
                "$schema": "https://opencode.ai/config.json",
                "websearch": False,
                "permissions": [
                    {"action": "shell", "resource": "*", "effect": "deny"},
                    {"action": "webfetch", "resource": "*", "effect": "deny"},
                    {"action": "websearch", "resource": "*", "effect": "deny"},
                    {"action": "rkb_search", "resource": "*", "effect": "allow"},
                ],
                "policies": [
                    {"action": "tool.use", "resource": "websearch:*", "effect": "deny"},
                    {"action": "tool.use", "resource": "webfetch:*", "effect": "deny"},
                ],
            }
            (workdir / "opencode.json").write_text(
                json.dumps(config, separators=(",", ":")) + "\n",
                encoding="utf-8",
            )

            env = os.environ.copy()
            env.update({
                "HOME": str(home),
                "XDG_CONFIG_HOME": str(home / ".config"),
                "XDG_DATA_HOME": str(home / ".local" / "share"),
                "XDG_CACHE_HOME": str(home / ".cache"),
                "OPENCODE_CONFIG_DIR": str(home / ".config" / "opencode"),
                "OPENCODE_WORKDIR": str(workdir),
                "RKB_PG_SEARCH_CLI": cli_path,
                "RKB_PYTHON": sys.executable,
                "RKB_FIXTURE_PATH": str(FIXTURE_PATH),
            })
            if receipt_path:
                env["RKB_FAKE_CLI_RECEIPT"] = receipt_path

            prompt = (
                "You must use the rkb_search tool exactly once. Do not answer from memory. "
                "Call it with query=" + json.dumps(query, ensure_ascii=False) +
                " and source_ids=[" + json.dumps(self.fixture["source"]["source_id"]) + "]. "
                "After the tool returns, reply with the exact passage_id, source_id, locator, "
                "and the exact phrase 'Wollhandel in Königsberg'. Do not invent or alter IDs."
            )
            command = [
                self.binary,
                "run",
                "--standalone",
                "--format",
                "json",
                "--model",
                self.model,
                prompt,
            ]
            completed = subprocess.run(
                command,
                cwd=workdir,
                env=env,
                capture_output=True,
                text=True,
                timeout=self.timeout,
                check=False,
            )
            transcript = (completed.stdout or "") + "\n" + (completed.stderr or "")
            self.assertEqual(
                completed.returncode,
                0,
                msg="OpenCode run failed; stdout/stderr tail:\n" + transcript[-12000:],
            )
            self.assertIn("rkb_search", transcript)
            self.assertIn(PASSAGE_ID, transcript)
            self.assertIn(SOURCE_ID, transcript)
            self.assertIn("Wollhandel in Königsberg", transcript)
            return transcript, _extract_result_frame(completed.stdout or "")

    def test_native_tool_discovery_exact_request_and_same_turn_mock_result(self) -> None:
        with tempfile.TemporaryDirectory(prefix="rkb-fake-cli-") as raw_dir:
            root = Path(raw_dir)
            fake_cli = root / "fake_cli.py"
            receipt = root / "requests.jsonl"
            _write_fake_cli(fake_cli)
            transcript, frame = self._invoke(str(fake_cli), receipt_path=str(receipt))

            records = [
                json.loads(line)
                for line in receipt.read_text(encoding="utf-8").splitlines()
                if line.strip()
            ]
            self.assertEqual(len(records), 1)
            request = records[0]
            self.assertEqual(set(request), {"query", "source_ids", "invocation_id"})
            self.assertEqual(request["query"], self.fixture["query"])
            self.assertEqual(request["source_ids"], [SOURCE_ID])
            self.assertEqual(str(uuid.UUID(request["invocation_id"])), request["invocation_id"])
            self.assertEqual(frame["status"], "evidence_returned")
            self.assertEqual(frame["codec"], "rkb.local-search-result.v1")
            self.assertEqual(frame["evidence"][0]["passage_id"], PASSAGE_ID)
            self.assertEqual(frame["evidence"][0]["source_id"], SOURCE_ID)
            self.assertEqual(frame["evidence"][0]["locator"], self.fixture["evidence"]["locator"])
            _write_receipt("opencode_rkb_mock_turn.json", {
                "codec": "rkb.opencode.same-turn-test-receipt.v1",
                "status": "passed",
                "model": self.model,
                "opencode_version": os.environ.get("RKB_OPENCODE_VERSION"),
                "transcript_sha256": hashlib.sha256(transcript.encode("utf-8")).hexdigest(),
                "request": request,
                "result": frame,
            })

    def test_native_tool_same_turn_live_dataset_cli_result(self) -> None:
        cli_path = os.environ.get("RKB_PG_SEARCH_CLI")
        socket_dir = os.environ.get("RKB_PG_SOCKET_DIR")
        if not cli_path or not Path(cli_path).is_file() or not socket_dir:
            raise unittest.SkipTest(
                "Live Dataset test requires RKB_PG_SEARCH_CLI and RKB_PG_SOCKET_DIR from the PG Lab runtime"
            )

        query = os.environ.get(
            "RKB_LIVE_TEST_QUERY",
            "Как Карл Фабер описывает торговлю шерстью и сахаром?",
        )
        transcript, frame = self._invoke(cli_path, query=query)
        self.assertEqual(frame["codec"], "rkb.local-search-result.v1")
        self.assertEqual(frame["status"], "evidence_returned")
        self.assertTrue(frame["result_incomplete"])
        self.assertIsInstance(frame["invocation_id"], str)
        self.assertEqual(str(uuid.UUID(frame["invocation_id"])), frame["invocation_id"])
        self.assertGreaterEqual(len(frame["evidence"]), 1)
        evidence = frame["evidence"]
        matching = next(
            (
                item for item in evidence
                if item.get("passage_id") == PASSAGE_ID
                and item.get("source_id") == SOURCE_ID
            ),
            None,
        )
        self.assertIsNotNone(matching, msg="the live same-turn result omitted the accepted PG passage")
        self.assertEqual(matching["locator"], "pages 309, 317")
        self.assertEqual(matching["title"], "Die Haupt- und Residenz-Stadt Königsberg in Preußen")
        self.assertIn("Wollhandel in Königsberg", matching["body"])
        self.assertIn("Zuckerraffinerien", matching["body"])
        _write_receipt("opencode_rkb_pg_live_turn.json", {
            "codec": "rkb.opencode.same-turn-live-receipt.v1",
            "status": "passed",
            "dataset_slug": frame.get("snapshot", {}).get("dataset_slug"),
            "model": self.model,
            "opencode_version": os.environ.get("RKB_OPENCODE_VERSION"),
            "query": query,
            "transcript_sha256": hashlib.sha256(transcript.encode("utf-8")).hexdigest(),
            "invocation_id": frame["invocation_id"],
            "result": frame,
        })


class NativeOpenCodeAttributionUnitTests(unittest.TestCase):
    def test_exact_tool_turn_model_attribution_without_provider_request(self) -> None:
        node = shutil.which("node")
        self.assertIsNotNone(node, "Node.js is required for the offline attribution regression")
        source = PLUGIN_SOURCE.read_text(encoding="utf-8")
        start = source.index("const findToolAttribution = ")
        end = source.index("\n\nexport default Plugin.define", start)
        script = source[start:end] + """
const assert = require("node:assert/strict")
const messages = [
  { id: "msg-other", type: "assistant", model: { providerID: "configured-default", id: "default-model" }, content: [{ type: "tool", id: "call-other", name: "rkb_search" }] },
  { id: "msg-exact", type: "assistant", model: { providerID: "origin-provider", id: "origin-model" }, content: [{ type: "tool", id: "call-exact", name: "rkb_search" }] },
]
const cli = { codec: "rkb.local-search-result.v1", invocation_id: "cli-invocation", status: "evidence_returned" }
const found = findToolAttribution(messages, "msg-exact", "call-exact")
assert.deepStrictEqual(found, { assistant_message_id: "msg-exact", tool_call_id: "call-exact", provider_id: "origin-provider", model_id: "origin-model" })
for (const [messageID, id] of [["missing-message", "call-exact"], ["msg-exact", "wrong-call"]]) {
  const attribution = findToolAttribution(messages, messageID, id)
  assert.deepStrictEqual(attribution ? { ...cli, tool_attribution: attribution } : cli, cli)
}
"""
        completed = subprocess.run(
            [node, "--experimental-strip-types", "-e", script],
            capture_output=True, text=True, check=False,
        )
        self.assertEqual(completed.returncode, 0, msg=completed.stdout + completed.stderr)


if __name__ == "__main__":
    unittest.main(verbosity=2)
