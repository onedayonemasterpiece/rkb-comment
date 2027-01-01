import ast
import json
from pathlib import Path


NOTEBOOK_PATH = (
    Path(__file__).parents[1]
    / "notebooks"
    / "main"
    / "rkb-vk-comments-monitor.ipynb"
)


def _load_notebook_function(cell_index, function_name, namespace):
    notebook = json.loads(NOTEBOOK_PATH.read_text(encoding="utf-8"))
    cell = notebook["cells"][cell_index]
    assert cell["cell_type"] == "code"
    source = cell.get("source", "")
    source = "".join(source) if isinstance(source, list) else source
    module = ast.parse(source, filename=f"{NOTEBOOK_PATH}#cell-{cell_index}")
    function = next(
        node
        for node in ast.walk(module)
        if isinstance(node, ast.FunctionDef) and node.name == function_name
    )
    isolated = ast.Module(body=[function], type_ignores=[])
    ast.fix_missing_locations(isolated)
    exec(compile(isolated, str(NOTEBOOK_PATH), "exec"), namespace)
    return namespace[function_name]


class _StopBeforeProvider(Exception):
    pass


def test_selected_model_survives_visual_refinement_and_reaches_rkb_evidence():
    selected_model = "opencode/muse-ember-1.1-free"
    post = {"id": 566, "date": 1, "text": "A source-native post"}
    source = {
        "owner_id": -128773382,
        "title": "Regional history source",
        "kind": "community",
        "source_kind": "community",
        "source_origin": "configured",
        "base_region": "Kaliningrad",
    }
    initial_triage = {
        "decision": "keep",
        "social_fit": "appropriate",
        "rkb_queries": ["Königsberg historical source"],
        "opencode_model_id": selected_model,
    }
    refined = {
        "decision": "keep",
        "social_fit": "appropriate",
        "reason": "visual refinement completed",
    }
    visual_calls = []
    screening_inputs = []
    metrics = {
        "visual_posts_considered": 0,
        "visual_posts_reviewed": 0,
        "visual_model_requests": 0,
        "visual_reviews_completed": 0,
        "visual_reviews_unavailable": 0,
    }

    def run_visual_triage(_post, *, initial_triage, **_kwargs):
        visual_calls.append(initial_triage)
        return refined, {
            "status": "completed",
            "reason": "visual refinement completed",
            "model_requests": 1,
        }

    def capture_screening(_post, triage):
        screening_inputs.append(triage)
        return {"status": "stubbed"}

    triage_post = _load_notebook_function(
        6,
        "triage_post",
        {
            "source_region_context": "Kaliningrad region",
            "visual_run_metrics": metrics,
            "visual_post_budget": 1,
            "run_opencode_post_triage": lambda *_args, **_kwargs: dict(initial_triage),
            "should_request_visual_review": lambda *_args: True,
            "run_opencode_visual_triage": run_visual_triage,
            "run_opencode_rkb_screening": capture_screening,
        },
    )

    result = triage_post(post, source, {})
    assert visual_calls == [initial_triage]
    assert screening_inputs == [refined]
    assert screening_inputs[0]["opencode_model_id"] == selected_model
    assert result["opencode_model_id"] == selected_model
    assert result["rkb_queries"] == initial_triage["rkb_queries"]
    assert result.get("reason") != "opencode_provider_unavailable"
    assert result["rkb_screening"] == {"status": "stubbed"}

    provider_boundary_calls = []

    def stop_before_provider(*_args, **kwargs):
        provider_boundary_calls.append(kwargs)
        raise _StopBeforeProvider

    run_rkb_screening = _load_notebook_function(
        5,
        "run_opencode_rkb_screening",
        {
            "json": json,
            "_copy_history_context": lambda _post: [],
            "_run_opencode_json": stop_before_provider,
        },
    )
    evidence = run_rkb_screening(post, result)

    assert evidence["status"] == "unavailable"
    assert len(provider_boundary_calls) == 1, evidence
    assert provider_boundary_calls[0]["task_type"] == "rkb_evidence"
    assert provider_boundary_calls[0]["model"] == selected_model
