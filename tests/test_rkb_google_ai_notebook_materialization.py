from __future__ import annotations

import ast
import builtins
import hashlib
import importlib
import importlib.metadata
import importlib.util
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from types import SimpleNamespace
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK = ROOT / "notebooks" / "main" / "rkb-vk-comments-monitor.ipynb"
EXPECTED_PINS = {
    "scripts/production/rkb_googleai_rkb_cli_tool_turn.py": (
        "b39768f18f1a3497f56b575e0e8467fc31fe085e",
        ("rkb_googleai_rkb_cli_tool_turn.py", "scripts/production/rkb_googleai_rkb_cli_tool_turn.py"),
    ),
    "scripts/production/rkb_gemini_live_rkb_cli_screening.py": (
        "3577d5661a8a479a4755b34ea1394644108c8a4e",
        ("scripts/production/rkb_gemini_live_rkb_cli_screening.py",),
    ),
    "google_ai/__init__.py": (
        "f0781481b1729486dce87027838597778367cb5b",
        ("google_ai/__init__.py",),
    ),
    "google_ai/client.py": (
        "dba3f62b5441fefd5b61a6a83a2139daf1c61472",
        ("google_ai/client.py",),
    ),
    "google_ai/exceptions.py": (
        "157bcec35f56e12f0f19ffcc1160fe747c1f97ae",
        ("google_ai/exceptions.py",),
    ),
    "google_ai/limiter_supabase.py": (
        "7d54d8a01ff49861bab333bf1274ba492b2c82de",
        ("google_ai/limiter_supabase.py",),
    ),
    "google_ai/secrets.py": (
        "fbc47f15fc1eacabc80c8a648c5f3960d74b1376",
        ("google_ai/secrets.py",),
    ),
}
HELPER_NAMES = {
    "rkb_git_blob_sha",
    "rkb_google_genai_version_meets_floor",
    "materialize_rkb_google_ai_sources",
    "_rkb_google_ai_path_is_under",
    "import_rkb_google_ai_materialized_sources",
    "rkb_google_genai_live_interactions_surface",
    "rkb_google_ai_dependency_metadata",
}
SOURCE_ASSIGNMENTS = {"RKB_GOOGLEAI_SOURCE_PINS", "RKB_GOOGLEAI_SOURCE_TEXT"}


def _load_cell_four_helpers() -> dict:
    notebook = json.loads(NOTEBOOK.read_text(encoding="utf-8"))
    cell_source = "".join(notebook["cells"][4]["source"])
    tree = ast.parse(cell_source)
    selected = []
    for node in tree.body:
        if isinstance(node, ast.Assign):
            target_names = {
                target.id for target in node.targets if isinstance(target, ast.Name)
            }
            if target_names & SOURCE_ASSIGNMENTS:
                selected.append(node)
        elif isinstance(node, ast.FunctionDef) and node.name in HELPER_NAMES:
            selected.append(node)

    namespace = {
        "Path": Path,
        "hashlib": hashlib,
        "sys": sys,
        "importlib": importlib,
    }
    exec(
        compile(ast.Module(body=selected, type_ignores=[]), str(NOTEBOOK), "exec"),
        namespace,
    )
    return namespace


class RkbGoogleAiNotebookMaterializationTests(unittest.TestCase):
    def test_exact_pins_materialize_and_import_without_provider_or_secret_calls(self) -> None:
        namespace = _load_cell_four_helpers()
        pins = namespace["RKB_GOOGLEAI_SOURCE_PINS"]
        source_text = namespace["RKB_GOOGLEAI_SOURCE_TEXT"]
        self.assertEqual(set(pins), set(EXPECTED_PINS))
        self.assertEqual(set(source_text), set(EXPECTED_PINS))

        for source_path, (expected_blob, runtime_paths) in EXPECTED_PINS.items():
            expected_pin = {"git_blob_sha": expected_blob, "runtime_path": runtime_paths[0]}
            if len(runtime_paths) > 1:
                expected_pin["additional_runtime_paths"] = list(runtime_paths[1:])
            self.assertEqual(pins[source_path], expected_pin)
            data = source_text[source_path].encode("utf-8")
            self.assertEqual(namespace["rkb_git_blob_sha"](data), expected_blob)

        cell_source = "".join(
            json.loads(NOTEBOOK.read_text(encoding="utf-8"))["cells"][4]["source"]
        )
        for unchanged_pin in (
            'RKB_CLI_GIT_BLOB_SHA = "236dd52263ee7f2faa41af77bc7b4e9696f7ca3f"',
            'RKB_CLI_SHA256 = "9a03e8bb37c0b803533afc0ae29fa6437ee3cc030a94d52d8fa0b94b72d5ecd7"',
            'RKB_PLUGIN_GIT_BLOB_SHA = "d13dd723d590716581aaddb0da46203a88920e74"',
            'RKB_PLUGIN_TEST_GIT_BLOB_SHA = "86b2a3ea5032896b31f7d8894556d78f697429b2"',
            'RKB_PLUGIN_FIXTURE_GIT_BLOB_SHA = "5ac914f61375b57f5e99d53fb587db961ed3ed9e"',
        ):
            self.assertIn(unchanged_pin, cell_source)

        optional_imports = {
            "google.genai",
            "google.generativeai",
            "supabase",
            "cryptography",
            "kaggle_secrets",
        }
        original_import = builtins.__import__

        def guarded_import(name, *args, **kwargs):
            if any(name == item or name.startswith(item + ".") for item in optional_imports):
                raise AssertionError("optional provider/secret dependency imported: " + name)
            return original_import(name, *args, **kwargs)

        isolated_prefixes = (
            "google_ai",
            "rkb_googleai_rkb_cli_tool_turn",
            "scripts",
            "google.genai",
            "google.generativeai",
            "supabase",
            "cryptography",
            "kaggle_secrets",
        )
        saved_modules = {
            name: module
            for name, module in list(sys.modules.items())
            if any(name == prefix or name.startswith(prefix + ".") for prefix in isolated_prefixes)
        }
        original_sys_path = list(sys.path)
        for name in saved_modules:
            sys.modules.pop(name, None)

        try:
            with tempfile.TemporaryDirectory(prefix="rkb-google-ai-materialize-") as raw_dir:
                workdir = Path(raw_dir).resolve()
                cli_path = workdir / "rkb_pg_search_cli.py"
                cli_bytes = b"existing shared CLI placeholder; materializer must leave it untouched\n"
                cli_path.write_bytes(cli_bytes)

                with patch.dict(
                    os.environ,
                    {
                        "GOOGLE_API_KEY": "RKB_TEST_SECRET_CANARY",
                        "GOOGLE_AI_LIMITER_SUPABASE_SERVICE_KEY": "RKB_TEST_SERVICE_CANARY",
                    },
                ), patch("builtins.__import__", side_effect=guarded_import):
                    receipts = namespace["materialize_rkb_google_ai_sources"](workdir)
                    import_receipt = namespace["import_rkb_google_ai_materialized_sources"](workdir)

                    sdk_surface = {
                        "google.genai.client": SimpleNamespace(
                            Client=SimpleNamespace(aio=property()),
                            AsyncClient=SimpleNamespace(interactions=property()),
                        ),
                        "google.genai._gaos.google_genai": SimpleNamespace(
                            AsyncGeminiNextGenInteractions=SimpleNamespace(
                                create=lambda *args, **kwargs: None,
                                connect=lambda *args, **kwargs: None,
                            ),
                        ),
                    }

                    with (
                        patch.object(
                            importlib.metadata,
                            "version",
                            side_effect=lambda name: {
                                "google-genai": "3.7.0",
                                "supabase": "2.0.0",
                                "cryptography": "44.0.0",
                            }.get(name),
                        ),
                        patch.object(
                            importlib.util,
                            "find_spec",
                            side_effect=lambda name: object() if name in {"google.genai", "kaggle_secrets"} else None,
                        ),
                        patch.object(importlib, "import_module", side_effect=sdk_surface.__getitem__),
                    ):
                        dependency_receipt = namespace["rkb_google_ai_dependency_metadata"]()

                    package = importlib.import_module("google_ai")
                    limiter = SimpleNamespace(kind="shared-limiter")
                    secrets_provider = SimpleNamespace(kind="secrets-provider")
                    client = SimpleNamespace(
                        allow_reserve_fallback=True,
                        allow_local_limiter_fallback=True,
                        allow_local_limiter_on_reserve_error=True,
                    )
                    consumer = "rkb-materialization-test"
                    account_name = "rkb-test-account"
                    default_env_var_name = "RKB_TEST_GOOGLE_API_KEY"
                    with (
                        patch.object(
                            package,
                            "build_google_ai_limiter_supabase_client",
                            return_value=limiter,
                        ) as build_limiter,
                        patch.object(
                            package, "SecretsProvider", return_value=secrets_provider
                        ) as secrets_provider_factory,
                        patch.object(
                            package, "GoogleAIClient", return_value=client
                        ) as google_ai_client_factory,
                    ):
                        returned_client = package.build_rkb_google_ai_client(
                            consumer=consumer,
                            account_name=account_name,
                            default_env_var_name=default_env_var_name,
                        )

                    self.assertIs(returned_client, client)
                    build_limiter.assert_called_once_with(require_configured=True)
                    secrets_provider_factory.assert_called_once_with()
                    google_ai_client_factory.assert_called_once_with(
                        supabase_client=limiter,
                        secrets_provider=secrets_provider,
                        consumer=consumer,
                        account_name=account_name,
                        default_env_var_name=default_env_var_name,
                    )
                    self.assertFalse(client.allow_reserve_fallback)
                    self.assertFalse(client.allow_local_limiter_fallback)
                    self.assertFalse(client.allow_local_limiter_on_reserve_error)
                    with (
                        patch.object(
                            package.GoogleAIClient,
                            "__init__",
                            side_effect=AssertionError("provider client must not be instantiated"),
                        ),
                        patch.object(
                            package.SecretsProvider,
                            "get_secret",
                            side_effect=AssertionError("secret retrieval must not be called"),
                        ),
                        patch.object(
                            package.SecretsProvider,
                            "get_secret_pool",
                            side_effect=AssertionError("secret pool retrieval must not be called"),
                        ),
                    ):
                        second_import = namespace["import_rkb_google_ai_materialized_sources"](workdir)

                    safe_report = {
                        "source_files": receipts,
                        "importability": import_receipt,
                        **dependency_receipt,
                    }
                    report_text = json.dumps(safe_report, sort_keys=True)
                    self.assertNotIn("RKB_TEST_SECRET_CANARY", report_text)
                    self.assertNotIn("RKB_TEST_SERVICE_CANARY", report_text)

                self.assertEqual(cli_path.read_bytes(), cli_bytes)
                self.assertEqual(Path(import_receipt["handler_file"]).with_name("rkb_pg_search_cli.py"), cli_path)
                self.assertEqual(import_receipt, second_import)
                self.assertEqual(sys.path[0], str(workdir))

                for source_path, (expected_blob, runtime_paths) in EXPECTED_PINS.items():
                    source_bytes = source_text[source_path].encode("utf-8")
                    self.assertEqual(receipts[source_path]["git_blob_sha"], expected_blob)
                    self.assertEqual(
                        receipts[source_path]["runtime_paths"],
                        [str((workdir / runtime_path).resolve()) for runtime_path in runtime_paths],
                    )
                    self.assertEqual(receipts[source_path]["runtime_path"], str((workdir / runtime_paths[0]).resolve()))
                    for runtime_path in runtime_paths:
                        target = (workdir / runtime_path).resolve()
                        self.assertEqual(target.read_bytes(), source_bytes)
                        self.assertEqual(
                            hashlib.sha256(target.read_bytes()).hexdigest(),
                            receipts[source_path]["sha256"],
                        )
                        self.assertEqual(receipts[source_path]["bytes"], target.stat().st_size)
                        self.assertTrue(target.is_relative_to(workdir))

                flat_helper = importlib.import_module("rkb_googleai_rkb_cli_tool_turn")
                self.assertTrue(hasattr(flat_helper, "rkb_googleai_rkb_cli_screening_turn"))
                package_helper = importlib.import_module("scripts.production.rkb_googleai_rkb_cli_tool_turn")
                live_handler = importlib.import_module("scripts.production.rkb_gemini_live_rkb_cli_screening")
                self.assertIs(live_handler.cli, package_helper)
                self.assertTrue(hasattr(live_handler, "LiveSession"))
                self.assertTrue(hasattr(live_handler, "rkb_gemini_live_rkb_cli_screening"))
                self.assertEqual(Path(flat_helper.__file__), (workdir / "rkb_googleai_rkb_cli_tool_turn.py").resolve())
                self.assertEqual(Path(package_helper.__file__), (workdir / "scripts/production/rkb_googleai_rkb_cli_tool_turn.py").resolve())
                self.assertEqual(Path(live_handler.__file__), (workdir / "scripts/production/rkb_gemini_live_rkb_cli_screening.py").resolve())

                expected_module_files = {
                    "google_ai": "google_ai/__init__.py",
                    "google_ai.client": "google_ai/client.py",
                    "google_ai.exceptions": "google_ai/exceptions.py",
                    "google_ai.limiter_supabase": "google_ai/limiter_supabase.py",
                    "google_ai.secrets": "google_ai/secrets.py",
                    "rkb_googleai_rkb_cli_tool_turn": "rkb_googleai_rkb_cli_tool_turn.py",
                    "scripts.production.rkb_googleai_rkb_cli_tool_turn": "scripts/production/rkb_googleai_rkb_cli_tool_turn.py",
                    "scripts.production.rkb_gemini_live_rkb_cli_screening": "scripts/production/rkb_gemini_live_rkb_cli_screening.py",
                }
                for module_name, relative_path in expected_module_files.items():
                    self.assertEqual(
                        Path(import_receipt["module_files"][module_name]),
                        (workdir / relative_path).resolve(),
                    )
                    self.assertTrue(Path(import_receipt["module_files"][module_name]).is_relative_to(workdir))

                self.assertFalse(dependency_receipt["provider_send"])
                self.assertFalse(dependency_receipt["controller_reservation"])
                self.assertFalse(dependency_receipt["secret_retrieval"])
                self.assertIsInstance(dependency_receipt["kaggle_secrets_module_available"], bool)
                google_genai = dependency_receipt["dependencies"]["google.genai"]
                self.assertEqual(google_genai["version"], "3.7.0")
                self.assertEqual(google_genai["minimum_version"], "3.7.0")
                self.assertTrue(google_genai["version_meets_minimum"])
                self.assertTrue(google_genai["module_available"])
                self.assertTrue(google_genai["live_interactions_available"])
                self.assertTrue(namespace["rkb_google_genai_version_meets_floor"]("3.7.0"))
                self.assertFalse(namespace["rkb_google_genai_version_meets_floor"]("2.12.1"))
                for dependency in dependency_receipt["dependencies"].values():
                    self.assertIsInstance(dependency["module_available"], bool)
                    self.assertTrue(
                        dependency["version"] is None or isinstance(dependency["version"], str)
                    )

                sha256_receipts = {
                    path: receipts[path]["sha256"] for path in sorted(receipts)
                }
                print("RKB_GOOGLEAI_SOURCE_SHA256", json.dumps(sha256_receipts, sort_keys=True))
        finally:
            for name in list(sys.modules):
                if any(name == prefix or name.startswith(prefix + ".") for prefix in isolated_prefixes):
                    sys.modules.pop(name, None)
            sys.modules.update(saved_modules)
            sys.path[:] = original_sys_path

        self.assertEqual(sys.path, original_sys_path)


if __name__ == "__main__":
    unittest.main()
