import ast
import json
from pathlib import Path

NOTEBOOK_PATH = Path(__file__).parents[1] / "notebooks/main/rkb-vk-comments-monitor.ipynb"


def _source(cell):
    source = cell.get("source", "")
    return "".join(source) if isinstance(source, list) else source


def _audit_fragment(cell):
    tree = ast.parse(_source(cell))
    parents = {
        child: parent for parent in ast.walk(tree)
        for child in ast.iter_child_nodes(parent)
    }
    counters = {
        "rkb_status_counts", "rkb_queries_planned",
        "rkb_search_requests", "rkb_incomplete_search_count",
    }
    for loop in ast.walk(tree):
        iterator = getattr(loop, "iter", None)
        if not (
            isinstance(loop, ast.For) and isinstance(loop.target, ast.Name)
            and loop.target.id == "audit_row"
            and isinstance(iterator, ast.Subscript)
            and isinstance(iterator.value, ast.Name)
            and iterator.value.id == "triage_audit_rows"
            and isinstance(iterator.slice, ast.Constant)
            and iterator.slice.value == "posts"
        ):
            continue
        body = parents[loop].body
        start = body.index(loop)
        stop = next((i for i in range(start + 1, len(body)) if (
            isinstance(body[i], ast.Expr)
            and isinstance(body[i].value, ast.Call)
            and isinstance(body[i].value.func, ast.Attribute)
            and isinstance(body[i].value.func.value, ast.Name)
            and body[i].value.func.value.id == "metrics"
            and body[i].value.func.attr == "update"
        )), None)
        if stop is None:
            continue
        prefix = [
            stmt for stmt in body[:start]
            if isinstance(stmt, ast.Assign)
            and any(isinstance(t, ast.Name) and t.id in counters for t in stmt.targets)
        ]
        fragment = ast.Module(body=prefix + body[start:stop + 1], type_ignores=[])
        ast.fix_missing_locations(fragment)
        return fragment
    raise AssertionError("cell 6 audit aggregation block not found")


def test_provider_unavailable_is_distinct_from_successful_empty_query_plan():
    notebook = json.loads(NOTEBOOK_PATH.read_text(encoding="utf-8"))
    assert notebook["nbformat"] == 4
    cell5 = notebook["cells"][5]
    assert cell5["cell_type"] == "code"
    function = next(
        node for node in ast.parse(_source(cell5)).body
        if isinstance(node, ast.FunctionDef)
        and node.name == "run_opencode_rkb_screening"
    )
    cli_calls = []

    def forbidden_cli(*args, **kwargs):
        cli_calls.append((args, kwargs))
        raise AssertionError("these two paths must not invoke CLI/search")

    isolated = ast.Module(body=[function], type_ignores=[])
    ast.fix_missing_locations(isolated)
    namespace = {"_run_opencode_json": forbidden_cli}
    exec(compile(isolated, str(NOTEBOOK_PATH), "exec"), namespace)
    screen = namespace["run_opencode_rkb_screening"]
    post = {"id": "offline-regression", "date": 1, "text": "test post"}
    unavailable = screen(post, {
        "decision": "review", "reason": "opencode_provider_unavailable",
    })
    empty_plan = screen(post, {
        "decision": "include", "reason": "completed_without_historical_anchor",
        "rkb_queries": [],
    })

    rows = [
        {"opencode": {"rkb_screening": unavailable}},
        {"opencode": {"rkb_screening": empty_plan}},
    ]
    metrics = {}
    aggregation = _audit_fragment(notebook["cells"][6])
    aggregate_ns = {
        "triage_audit_rows": {"posts": rows}, "OPENCODE_MODEL_USAGE": [],
        "RKB_NATIVE_TOOL_RECEIPTS": [], "metrics": metrics,
    }
    exec(compile(aggregation, f"{NOTEBOOK_PATH}#cell-6-aggregation", "exec"), aggregate_ns)

    assert {
        "unavailable": unavailable, "empty_plan": empty_plan,
        "status_counts": metrics.get("rkb_screening_status_counts"),
        "unavailable_count": metrics.get("rkb_screening_unavailable"),
        "not_searchable_count": metrics.get("rkb_screening_not_searchable"),
        "cli_calls": cli_calls,
    } == {
        "unavailable": {
            "status": "unavailable", "basis": None,
            "reason": "opencode_provider_unavailable",
        },
        "empty_plan": {
            "status": "not_searchable", "basis": None,
            "reason": "no_specific_historical_search_anchor",
        },
        "status_counts": {"unavailable": 1, "not_searchable": 1},
        "unavailable_count": 1, "not_searchable_count": 1, "cli_calls": [],
    }
