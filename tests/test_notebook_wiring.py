import ast
import json
from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]


def embedded_source(name: str) -> str:
    notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
    cells = "\n".join(
        "".join(cell.get("source", []))
        for cell in notebook.get("cells", [])
        if cell.get("cell_type") == "code"
    )
    matches = re.findall(rf"^{re.escape(name)}\s*=\s*(.+)$", cells, flags=re.MULTILINE)
    if len(matches) != 1:
        raise AssertionError(f"expected exactly one {name} assignment, found {len(matches)}")
    value = ast.literal_eval(matches[0])
    if not isinstance(value, str):
        raise AssertionError(f"{name} must be a string")
    return value


class NotebookSourceSyncTests(unittest.TestCase):
    def test_every_notebook_code_cell_compiles(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        for index, cell in enumerate(notebook.get("cells", [])):
            if cell.get("cell_type") != "code":
                continue
            source = "".join(cell.get("source", []))
            compile(source, f"notebook-cell-{index}", "exec")

    def test_opencode_runtime_cell_has_real_line_boundaries_and_top_level_function(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cell = next(cell for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime")
        lines = cell.get("source", [])
        self.assertGreater(len(lines), 50)
        self.assertTrue(all(line.endswith("\\n") for line in lines[:-1]))
        self.assertTrue(any(line.startswith("def run_opencode_post_triage(") for line in lines))
        self.assertTrue(any(line.startswith("OPENCODE_BIN = None") for line in lines))
        self.assertFalse(lines[0].startswith("# Install and configure") and lines[0].endswith("import os, shutil, subprocess"))

    def test_notebook_embeds_exact_editor_guard_source(self):
        expected = (ROOT / "prototype/comment_quality.py").read_text(encoding="utf-8")
        self.assertEqual(embedded_source("COMMENT_QUALITY_SOURCE"), expected)

    def test_notebook_embeds_exact_vk_monitor_source(self):
        expected = (ROOT / "prototype/vk_monitor.py").read_text(encoding="utf-8")
        self.assertEqual(embedded_source("VK_MONITOR_SOURCE"), expected)

    def test_kernel_metadata_template_uses_matching_id_slug_and_title(self):
        metadata = json.loads((ROOT / "kernel-metadata.template.json").read_text(encoding="utf-8"))
        self.assertEqual(metadata["id"].rsplit("/", 1)[-1], metadata["slug"])
        self.assertEqual(metadata["slug"], metadata["title"])

    def test_notebook_uses_the_dedicated_rkb_comments_session(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cells = "\\n".join("".join(cell.get("source", [])) for cell in notebook.get("cells", []))
        self.assertIn('secret_payload.get("VK_USER_TOKEN_RKB_COMMENTS")', cells)
        self.assertNotIn("VK_SERVICE_TOKEN", cells)
        self.assertNotIn('secret_payload.get("VK_USER_TOKEN")', cells)

    def test_notebook_reads_configured_multiple_sources_without_a_fixed_channel(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cells = "\\n".join("".join(cell.get("source", [])) for cell in notebook.get("cells", []))
        metadata = json.loads((ROOT / "kernel-metadata.template.json").read_text(encoding="utf-8"))
        self.assertIn('config.get("sources", [])', cells)
        self.assertIn("reader.resolve_source", cells)
        self.assertNotIn("eto_koenig", cells)
        self.assertEqual(metadata["id"].rsplit("/", 1)[-1], "rkb-vk-comments-monitor")

    def test_opencode_v2_is_installed_and_run_inside_kaggle(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cells = "\\n".join("".join(cell.get("source", [])) for cell in notebook.get("cells", []))
        self.assertIn("https://opencode.ai/v2/install", cells)
        self.assertIn('secret_payload.get("OPENCODE_API_KEY")', cells)
        self.assertNotIn("UserSecretsClient", cells)
        self.assertIn('[OPENCODE_BIN, "--version"]', cells)
        self.assertIn('OPENCODE_VERSION.removeprefix("opencode v")', cells)
        self.assertIn('"opencode_runtime": "kaggle"', cells)
        self.assertIn('OPENCODE_BIN, "run", "--standalone"', cells)
        self.assertNotIn("DEV COVEER", cells.upper())

    def test_wall_text_is_persisted_only_after_both_filters(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        source = "".join(next(
            cell["source"] for cell in notebook["cells"]
            if cell.get("id") == "rkb-filter-and-opencode"
        ))
        self.assertLess(source.index("deterministic_post_prefilter(item"), source.index("run_opencode_post_triage("))
        self.assertLess(source.index("run_opencode_post_triage("), source.index("store.save_wall_page(owner_id, selected_items)"))
        self.assertNotIn("store.save_wall_page(owner_id, wall_items)", source)
        self.assertIn('triage["decision"] == "maybe"', source)
        self.assertIn("store.advance_source_watermark", source) if "store.advance_source_watermark" in source else self.assertIn("UPDATE sources SET watermark", source)

    def test_opencode_v2_notebook_records_only_shortlist_outputs(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cells = "\\n".join("".join(cell.get("source", [])) for cell in notebook.get("cells", []))
        self.assertIn('"shortlisted_posts_saved"', cells)
        self.assertIn('"opencode_assessed"', cells)
        self.assertIn('"opencode_cli_version"', cells)
        self.assertIn('triage_json TEXT NOT NULL DEFAULT', cells)

    def test_notebook_does_not_fetch_private_github_sources_at_runtime(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cells = "\n".join("".join(cell.get("source", [])) for cell in notebook.get("cells", []))
        self.assertNotIn("raw.githubusercontent.com", cells)
        self.assertNotIn("urllib.request.urlopen", cells)


if __name__ == "__main__":
    unittest.main()
