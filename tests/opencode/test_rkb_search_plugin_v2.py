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

    def _invoke(self, cli_path: str, *, receipt_path: str | None = None) -> str:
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
                "permissions": [
                    {"action": "rkb_search", "resource": "*", "effect": "allow"}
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
                "Call it with query=" + json.dumps(self.fixture["query"], ensure_ascii=False) +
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
            return transcript

    def test_native_tool_discovery_exact_request_and_same_turn_mock_result(self) -> None:
        with tempfile.TemporaryDirectory(prefix="rkb-fake-cli-") as raw_dir:
            root = Path(raw_dir)
            fake_cli = root / "fake_cli.py"
            receipt = root / "requests.jsonl"
            _write_fake_cli(fake_cli)
            transcript = self._invoke(str(fake_cli), receipt_path=str(receipt))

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
            self.assertIn("rkb.local-search-result.v1", transcript)

    def test_native_tool_same_turn_live_dataset_cli_result(self) -> None:
        cli_path = os.environ.get("RKB_PG_SEARCH_CLI")
        socket_dir = os.environ.get("RKB_PG_SOCKET_DIR")
        if not cli_path or not Path(cli_path).is_file() or not socket_dir:
            raise unittest.SkipTest(
                "Live Dataset test requires RKB_PG_SEARCH_CLI and RKB_PG_SOCKET_DIR from the PG Lab runtime"
            )

        transcript = self._invoke(cli_path)
        self.assertIn("rkb.local-search-result.v1", transcript)
        self.assertIn("evidence_returned", transcript)
        self.assertIn("result_incomplete", transcript)
        self.assertIn(PASSAGE_ID, transcript)
        self.assertIn(SOURCE_ID, transcript)
        self.assertIn("Die Haupt- und Residenz-Stadt Königsberg in Preußen", transcript)
        self.assertIn("309", transcript)
        self.assertIn("317", transcript)


if __name__ == "__main__":
    unittest.main(verbosity=2)
