import ast
import asyncio
import inspect
import json
from collections.abc import Mapping
from pathlib import Path

import pytest


NOTEBOOK_PATH = (
    Path(__file__).parents[1]
    / "notebooks"
    / "main"
    / "rkb-vk-comments-monitor.ipynb"
)


def _source(cell):
    source = cell.get("source", "")
    return "".join(source) if isinstance(source, list) else source


def _monitor_tree():
    notebook = json.loads(NOTEBOOK_PATH.read_text(encoding="utf-8"))
    wrapper = ast.parse(_source(notebook["cells"][1]))
    assignment = next(
        node for node in wrapper.body
        if isinstance(node, ast.Assign)
        and any(isinstance(target, ast.Name) and target.id == "VK_MONITOR_SOURCE"
                for target in node.targets)
    )
    monitor_source = ast.literal_eval(assignment.value)
    return notebook, ast.parse(monitor_source)


def _call_name(node):
    return node.func.id if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) else None


def _awaited_calls(node, name):
    return [
        item for item in ast.walk(node)
        if isinstance(item, ast.Await) and _call_name(item.value) == name
    ]


def _load_invoker(tree):
    helper = next(
        node for node in tree.body
        if isinstance(node, ast.AsyncFunctionDef) and node.name == "_invoke_post_triage"
    )
    isolated = ast.Module(body=[helper], type_ignores=[])
    ast.fix_missing_locations(isolated)
    namespace = {"inspect": inspect, "Mapping": Mapping}
    exec(compile(isolated, str(NOTEBOOK_PATH), "exec"), namespace)
    return namespace["_invoke_post_triage"]


@pytest.mark.asyncio
async def test_awaitable_post_callback_finishes_before_mapping_returns():
    _, tree = _monitor_tree()
    invoke = _load_invoker(tree)
    completed = []

    async def callback(*args):
        await asyncio.sleep(0)
        completed.append(True)
        return {"decision": "keep"}

    result = await invoke(callback, {}, {}, {})
    assert completed == [True]
    assert result == {"decision": "keep"}


@pytest.mark.asyncio
async def test_synchronous_mapping_callback_remains_compatible():
    _, tree = _monitor_tree()
    invoke = _load_invoker(tree)
    mapping = {"decision": "keep"}
    result = await invoke(lambda *_: mapping, {}, {}, {})
    assert result == mapping
    assert result is not mapping


@pytest.mark.asyncio
async def test_awaitable_callback_must_resolve_to_a_mapping():
    _, tree = _monitor_tree()
    invoke = _load_invoker(tree)

    async def callback(*args):
        return [("decision", "keep")]

    with pytest.raises(TypeError, match="triage_post must return a mapping"):
        await invoke(callback, {}, {}, {})


def test_embedded_monitor_call_chain_and_main_callsite_are_awaited():
    notebook, tree = _monitor_tree()
    collect = next(node for node in tree.body
                   if isinstance(node, ast.AsyncFunctionDef) and node.name == "collect_wall")
    callback_await = _awaited_calls(collect, "_invoke_post_triage")
    assert len(callback_await) == 1
    success_audit = next(
        node for node in ast.walk(collect)
        if _call_name(node) == "audit_post"
        and node.args and isinstance(node.args[-1], ast.Name)
        and node.args[-1].id == "triage"
    )
    assert callback_await[0].lineno < success_audit.lineno

    cycle = next(node for node in tree.body
                 if isinstance(node, ast.AsyncFunctionDef) and node.name == "run_preview_cycle")
    assert len(_awaited_calls(cycle, "collect_wall")) == 1

    main_cell = ast.parse(_source(notebook["cells"][6]))
    calls = [node for node in ast.walk(main_cell) if _call_name(node) == "run_preview_cycle"]
    assert len(calls) == 1
    assert len(_awaited_calls(main_cell, "run_preview_cycle")) == 1
