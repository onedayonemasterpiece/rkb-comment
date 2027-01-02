import ast
import json
from pathlib import Path

import pytest


NOTEBOOK_PATH = (
    Path(__file__).parents[1]
    / "notebooks"
    / "main"
    / "rkb-vk-comments-monitor.ipynb"
)


class _TriageUnavailable(RuntimeError):
    def __init__(self, reason, *, context="", retry_after_ms=None):
        self.reason = reason
        self.context = context
        self.retry_after_ms = retry_after_ms
        self.raw_provider_body = "PRIVATE_PROVIDER_BODY_NEVER_TO_AUDIT"
        super().__init__(f"OpenCode unavailable ({reason}) for {context}")


def _source(cell):
    source = cell.get("source", "")
    return "".join(source) if isinstance(source, list) else source


def _load_source_triage(run_json, *, usage=None, last_model=None, model="opencode/default"):
    notebook = json.loads(NOTEBOOK_PATH.read_text(encoding="utf-8"))
    cell = notebook["cells"][5]
    assert cell["cell_type"] == "code"
    module = ast.parse(_source(cell))
    function = next(
        node
        for node in module.body
        if isinstance(node, ast.FunctionDef)
        and node.name == "run_opencode_source_triage"
    )
    isolated = ast.Module(body=[function], type_ignores=[])
    ast.fix_missing_locations(isolated)
    namespace = {
        "json": json,
        "TriageUnavailable": _TriageUnavailable,
        "_run_opencode_json": run_json,
        "OPENCODE_MODEL_USAGE": usage if usage is not None else [],
        "OPENCODE_LAST_USED_MODEL": last_model,
        "OPENCODE_MODEL": model,
    }
    exec(compile(isolated, str(NOTEBOOK_PATH), "exec"), namespace)
    return namespace["run_opencode_source_triage"], namespace


def test_source_provider_rate_limit_is_review_and_next_source_still_runs():
    attempts = []
    usage = []

    def fail_once_then_succeed(*args, **kwargs):
        attempts.append(kwargs)
        if len(attempts) == 1:
            usage.append(
                {
                    "model_id": "opencode/crux-alpha-free",
                    "task_type": "source",
                    "status": "provider_rate_limit",
                    "retry_after_ms": 6746,
                }
            )
            raise _TriageUnavailable(
                "provider_rate_limit",
                context="new source 767335257",
                retry_after_ms=6746,
            )
        return {"decision": "include", "reason": "regional historical source"}

    triage, namespace = _load_source_triage(
        fail_once_then_succeed,
        usage=usage,
        last_model="opencode/previous-model",
    )

    unavailable = triage({"user_id": 767335257, "posts": []})
    subsequent = triage({"user_id": 767335258, "posts": []})

    assert unavailable == {
        "decision": "review",
        "reason": "opencode_provider_unavailable",
        "opencode_model_id": "opencode/crux-alpha-free",
    }
    assert subsequent == {
        "decision": "include",
        "reason": "regional historical source",
        "opencode_model_id": "opencode/previous-model",
    }
    assert len(attempts) == 2
    assert usage[-1]["retry_after_ms"] == 6746
    assert "PRIVATE_PROVIDER_BODY_NEVER_TO_AUDIT" not in json.dumps(unavailable)
    assert "provider_rate_limit" not in unavailable.values()


def test_unrelated_typed_triage_unavailability_still_propagates():
    expected = _TriageUnavailable(
        "opencode_timeout",
        context="new source 767335257",
        retry_after_ms=9000,
    )

    def fail_unrelated(*args, **kwargs):
        raise expected

    triage, _ = _load_source_triage(fail_unrelated)

    with pytest.raises(_TriageUnavailable) as caught:
        triage({"user_id": 767335257, "posts": []})

    assert caught.value is expected


def test_existing_403_region_error_mapping_and_success_shape_are_unchanged():
    usage = [
        {
            "model_id": "opencode/403-model",
            "task_type": "source",
            "status": "inference_error",
        }
    ]

    def fail_403(*args, **kwargs):
        raise RuntimeError(
            "403 provider.auth RegionError This model is not available in your country "
            "PRIVATE_403_PROVIDER_BODY"
        )

    triage_403, _ = _load_source_triage(fail_403, usage=usage)
    unavailable = triage_403({"user_id": 767335257, "posts": []})
    assert unavailable == {
        "decision": "review",
        "reason": "opencode_provider_unavailable",
        "opencode_model_id": "opencode/403-model",
    }
    assert "PRIVATE_403_PROVIDER_BODY" not in json.dumps(unavailable)

    def succeed(*args, **kwargs):
        return {"decision": "exclude", "reason": "outside region"}

    triage_success, _ = _load_source_triage(
        succeed,
        last_model="opencode/success-model",
    )
    assert triage_success({"user_id": 767335259, "posts": []}) == {
        "decision": "exclude",
        "reason": "outside region",
        "opencode_model_id": "opencode/success-model",
    }


def test_notebook_json_and_every_code_cell_are_ast_and_compile_valid():
    notebook = json.loads(NOTEBOOK_PATH.read_text(encoding="utf-8"))
    assert notebook["nbformat"] == 4
    assert isinstance(notebook["cells"], list) and notebook["cells"]

    code_cells = [cell for cell in notebook["cells"] if cell["cell_type"] == "code"]
    assert code_cells

    for cell_index, cell in enumerate(notebook["cells"]):
        if cell["cell_type"] != "code":
            continue
        filename = f"{NOTEBOOK_PATH}#cell-{cell_index}"
        flags = ast.PyCF_ALLOW_TOP_LEVEL_AWAIT if cell_index == 6 else 0
        tree = compile(_source(cell), filename, "exec", flags=ast.PyCF_ONLY_AST | flags)
        compile(tree, filename, "exec", flags=flags)
