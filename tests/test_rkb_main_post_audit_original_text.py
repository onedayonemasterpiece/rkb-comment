import ast
import json
from pathlib import Path


def test_main_post_audit_preserves_original_text_and_omits_repost_media_text():
    notebook_path = (
        Path(__file__).parents[1]
        / "notebooks"
        / "main"
        / "rkb-vk-comments-monitor.ipynb"
    )
    notebook = json.loads(notebook_path.read_text(encoding="utf-8"))
    cell = notebook["cells"][7]
    assert cell["cell_type"] == "code"
    cell_source = cell["source"]
    source = "".join(cell_source) if isinstance(cell_source, list) else cell_source

    cell_ast = ast.parse(source)
    sanitizer = next(
        node
        for node in cell_ast.body
        if isinstance(node, ast.FunctionDef)
        and node.name == "sanitize_triage_audit_payload"
    )
    isolated_module = ast.Module(body=[sanitizer], type_ignores=[])
    ast.fix_missing_locations(isolated_module)
    namespace = {}
    exec(compile(isolated_module, str(notebook_path), "exec"), namespace)

    original_text = "Source-native VK text: Привет.\nExact trailing spaces  "
    payload = {
        "posts": [
            {
                "original_text": original_text,
                "effective_text_with_reposts": "repost-expanded content",
                "text_sample": "truncated text sample",
                "attachment_text": "extracted attachment text",
                "text": "duplicate raw post text",
                "copy_history": [
                    {
                        "text": "reposted source text",
                        "original_text": "copied original text",
                        "attachment_text": "copied attachment text",
                    }
                ],
                "attachments": [
                    {
                        "title": "attachment title",
                        "description": "attachment description",
                        "caption": "attachment caption",
                        "alt": "attachment alt text",
                        "ocr_text": "attachment OCR text",
                        "transcript": "attachment transcript",
                        "text": "attachment raw text",
                        "attachment_text": "attachment extracted text",
                        "original_text": "attachment source text",
                    }
                ],
            }
        ]
    }

    sanitized = namespace["sanitize_triage_audit_payload"](payload)
    post = sanitized["posts"][0]

    assert post["original_text"] == original_text
    for field in ("effective_text_with_reposts", "text_sample", "attachment_text", "text"):
        assert field not in post

    copied = post["copy_history"][0]
    for field in ("text", "original_text", "attachment_text"):
        assert field not in copied

    attachment = post["attachments"][0]
    for field in (
        "title",
        "description",
        "caption",
        "alt",
        "ocr_text",
        "transcript",
        "text",
        "attachment_text",
        "original_text",
    ):
        assert field not in attachment
