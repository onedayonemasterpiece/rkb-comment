import ast
import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Mapping


TARGET_OWNER_ID = -128773382
RUN_ID = "rkb-exp004-test-run"


def _cell_source(cell):
    source = cell.get("source", [])
    return "".join(source) if isinstance(source, list) else str(source)


def _function_node(source, name):
    matches = [
        node
        for node in ast.walk(ast.parse(source))
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
        and node.name == name
    ]
    assert len(matches) == 1, f"expected one {name} definition, got {len(matches)}"
    return matches[0]


def _load_function(source, name, namespace):
    node = _function_node(source, name)
    module = ast.Module(body=[node], type_ignores=[])
    exec(compile(module, f"<{name}>", "exec"), namespace)
    return namespace[name], node


def _embedded_vk_source(cell_source):
    tree = ast.parse(cell_source)
    matches = [
        node.value
        for node in tree.body
        if isinstance(node, ast.Assign)
        and any(isinstance(target, ast.Name) and target.id == "VK_MONITOR_SOURCE"
                for target in node.targets)
    ]
    assert len(matches) == 1
    return ast.literal_eval(matches[0])


def test_main_captures_original_35_post_page_before_prefilter_and_accounts_dispositions():
    root = Path(__file__).parents[1]
    fixture = json.loads(
        (root / "tests/fixtures/rkb_main_prefilter_sequence_page_35.json").read_text(
            encoding="utf-8"
        )
    )
    assert fixture["source_identity"]["owner_id"] == -190000006
    assert fixture["source_identity"]["owner_id"] != TARGET_OWNER_ID
    notebook = json.loads(
        (root / "notebooks/main/rkb-vk-comments-monitor.ipynb").read_text(
            encoding="utf-8"
        )
    )
    cells = [_cell_source(cell) for cell in notebook["cells"]]
    module_source = _embedded_vk_source(cells[1])

    assert "PREFILTER_SEQUENCE_SOURCE_OWNER_ID = -128773382" in module_source
    assert "PREFILTER_SEQUENCE_CAPTURE_COUNT = 35" in module_source
    collect = _function_node(module_source, "collect_wall")
    collect_calls = [
        node for node in ast.walk(collect) if isinstance(node, ast.Call)
    ]
    wall_calls = [
        node for node in collect_calls
        if isinstance(node.func, ast.Attribute)
        and isinstance(node.func.value, ast.Name)
        and node.func.value.id == "reader"
        and node.func.attr == "wall"
    ]
    capture_calls = [
        node for node in collect_calls
        if isinstance(node.func, ast.Name) and node.func.id == "audit_page"
    ]
    prefilter_calls = [
        node for node in collect_calls
        if isinstance(node.func, ast.Name)
        and node.func.id == "deterministic_post_prefilter"
    ]
    assert len(wall_calls) == 1
    assert len(capture_calls) == 1
    assert prefilter_calls and capture_calls[0].lineno < min(x.lineno for x in prefilter_calls)
    collect_lines = ast.get_source_segment(module_source, collect)
    assert "page_index == 0" in collect_lines
    assert "owner == PREFILTER_SEQUENCE_SOURCE_OWNER_ID" in collect_lines
    assert "remaining_budget = max_new_posts" in collect_lines

    runner = cells[6]
    assert 'posts_per_source=min(max(int(config.get("posts_per_source_per_run", 1)), 1), 1)' in runner

    namespace = {
        "Mapping": Mapping,
        "datetime": datetime,
        "timezone": timezone,
        "json": json,
        "run_id": RUN_ID,
        "PREFILTER_SEQUENCE_CAPTURE_COUNT": 35,
        "triage_audit_rows": {"schema_version": 3, "run_id": RUN_ID, "posts": [], "source_samples": []},
        "_candidate_text_with_reposts": lambda post: post.get("text", ""),
        "_copy_history_context": lambda post: list(post.get("copy_history") or []),
    }
    record_page, page_node = _load_function(runner, "record_wall_page_audit", namespace)
    record_post, post_node = _load_function(runner, "record_post_audit", namespace)
    capture_source = ast.get_source_segment(runner, page_node)
    assert "for position, wall_item in enumerate(" in capture_source
    assert "else wall_item" in capture_source
    assert "if isinstance(post, Mapping)]" not in capture_source
    assert '"post_id": native_id' in capture_source
    sanitize, sanitize_node = _load_function(cells[7], "sanitize_triage_audit_payload", namespace)

    # One synthetic normal wall.get response; no live reader or provider is present.
    source = {
        "owner_id": TARGET_OWNER_ID,
        "title": "Это Кёниг, детка!",
        "kind": "community",
        "source_kind": "community",
    }
    fixture_posts = fixture["source_page"]["items"]
    page_posts = [dict(post, owner_id=TARGET_OWNER_ID) for post in fixture_posts]
    page_posts[8]["id"] = str(page_posts[8]["id"])  # native IDs must not be nulled just because they are not ints
    page = {"items": page_posts, "count": fixture["source_page"]["count"]}
    page_offset, requested_page_size = 240, 100
    record_page(page, source, page_offset, requested_page_size)

    audit = namespace["triage_audit_rows"]
    sequence = audit["original_wall_sequence"]
    captured = sequence["source_page"]["items"]
    assert len(captured) == 35
    assert sequence["run_id"] == RUN_ID
    assert sequence["source_identity"]["owner_id"] == TARGET_OWNER_ID
    assert sequence["source_identity"]["title"] == "Это Кёниг, детка!"
    assert sequence["source_receipt"] == {
        "run_id": RUN_ID,
        "method": "wall.get",
        "owner_id": TARGET_OWNER_ID,
        "offset": page_offset,
        "count": requested_page_size,
    }
    assert sequence["source_page"]["offset"] == page_offset
    assert sequence["source_page"]["requested_page_size"] == requested_page_size
    assert sequence["source_page"]["response_item_count"] == 35
    assert sequence["source_page"]["reported_total_count"] == 35

    positions = [row["source_page_position"] for row in captured]
    assert positions == list(range(35))
    assert len(set(positions)) == 35
    assert [row["post_id"] for row in captured] == [post["id"] for post in page_posts]
    for position, (row, post) in enumerate(zip(captured, page_posts)):
        assert row["owner_id"] == TARGET_OWNER_ID
        assert row["permalink"] == f"https://vk.com/wall{TARGET_OWNER_ID}_{post['id']}"
        assert row["published_at"] == post["date"]
        assert row["raw_text"] == post["text"]
        assert json.loads(row["raw_wall_item_json"]) == post
        assert json.loads(row["raw_attachments_json"]) == post["attachments"]
        assert json.loads(row["raw_copy_history_json"]) == post["copy_history"]
        assert row["run_id"] == RUN_ID
        assert row["source_page_offset"] == page_offset
        assert row["source_page_size"] == requested_page_size
        assert row["source_page_position"] == position
        assert row["screening_disposition"] == "NOT_PROCESSED"

    expected = fixture["expected_dispositions"]
    decisions = {
        "processed_keep": "keep",
        "processed_review": "maybe",
        "processed_exclude": "exclude",
        "deterministic_prefilter_excluded": "prefilter_excluded",
    }
    for disposition in expected:
        expected_disposition = disposition["expected_disposition"]
        if expected_disposition == "NOT_PROCESSED":
            continue
        post = page_posts[disposition["expected_source_position"]]
        prefilter = {"send_to_opencode": expected_disposition != "deterministic_prefilter_excluded"}
        triage = {"decision": decisions[expected_disposition]}
        record_post(post, source, prefilter, triage)

    actual = [row["screening_disposition"] for row in captured]
    assert actual == [row["expected_disposition"] for row in expected]
    assert Counter(actual) == Counter(row["expected_disposition"] for row in expected)
    for position, disposition in enumerate(expected):
        row = captured[position]
        if disposition["expected_disposition"] == "NOT_PROCESSED":
            assert row["deterministic_prefilter"] == {"status": "NOT_PROCESSED"}
            assert row["opencode"] == {"decision": "NOT_PROCESSED"}
        else:
            assert row["deterministic_prefilter"]["send_to_opencode"] is (
                disposition["expected_disposition"] != "deterministic_prefilter_excluded"
            )
            assert row["opencode"]["decision"] == decisions[disposition["expected_disposition"]]

    sanitized = sanitize(audit)    exported_rows = sanitized["original_wall_sequence"]["source_page"]["items"]
    assert [row["raw_text"] for row in exported_rows] == [post["text"] for post in page_posts]
    assert [json.loads(row["raw_wall_item_json"]) for row in exported_rows] == page_posts
    assert [json.loads(row["raw_attachments_json"]) for row in exported_rows] == [
        post["attachments"] for post in page_posts
    ]
    assert [json.loads(row["raw_copy_history_json"]) for row in exported_rows] == [
        post["copy_history"] for post in page_posts
    ]

    # These are data-only callbacks. They cannot fetch VK data, consume a model
    # quota, write storage, or trigger provider work on their own.
    for node in (page_node, post_node):
        names = {item.id for item in ast.walk(node) if isinstance(item, ast.Name)}
        assert not names.intersection({
            "reader", "triage_post", "run_opencode_post_triage",
            "store", "sqlite3", "VKReader", "OPENCODE_MODEL_USAGE",
        })
    assert "audit_page=record_wall_page_audit" in runner
    assert "audit_post=record_post_audit" in runner
    assert "audit_source_sample=record_source_audit" in runner