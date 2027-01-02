# RKB-SCREEN-005 — extract the Main RKB screening module

**Task ID:** RKB-SCREEN-005  
**Stable Problem Key:** `screening.assessment.validator-module`  
**Status:** READY  
**Type / priority:** SUPPORTING_CODE / P0  
**Role sponsor:** Global Driver; FQO quality review  
**Canonical target:** `onedayonemasterpiece/rkb-comment@main`  
**Planning base:** `528dbe14e858b0c6588c110c523b8b0a64a3eaad`  
**Related parent:** RKB-SCREEN-001 (DRAFT). This task owns only the independent source-module/test extraction.

## Decision and concrete source evidence

The Main monitor currently carries the complete `RKB_SCREENING_SOURCE` Python module as a string in Notebook cell 1. It is executed into a synthetic `rkb_screening` module; Main cell 5 imports `validate_assessment`, `normalize_search_result`, `summarize_search_results`, and `validate_query_plan` from it. The embedded module is 366 lines / 15,923 characters in current Notebook blob `0d8213027c959ade7d418bfd50beb0c1b89df5b8`.

The high-value contract is evidence identity enforcement in the existing `validate_assessment(value, *, available_passage_ids)`: a model assessment may cite only distinct, non-empty passage IDs actually returned by the current RKB search; `supported` requires `direct_subject` plus real evidence; `partial` requires a related returned passage; `not_found` requires no supporting IDs and only incidental/unrelated relation. It also bounds assessment fields and validates anchor/commentability/reason.

On current `main`, neither `scripts/production/rkb_screening.py` nor `tests/test_rkb_screening.py` exists. The existing Main screening behavior is therefore not importable from the canonical Python package or directly covered by a focused test. This is a source/testability gap, not a claim that a false-citation runtime incident has already occurred. The decision is to extract the existing module without changing its semantics, then test the evidence gate offline.

## Exact write scope

Only these two paths may be added/changed:

1. `scripts/production/rkb_screening.py` — copy the current embedded `RKB_SCREENING_SOURCE` code exactly from the canonical Main Notebook at the task's fresh-main baseline. Preserve its imports, names, constants, signatures, return shapes and behavior. It is stdlib-only. Do not redesign it or add new policy.
2. `tests/test_rkb_screening.py` — a focused offline regression for the existing assessment contract.

No other source, test, documentation, Notebook, fixture, configuration or generated file belongs in this child diff.

## Distinguishing regression and acceptance

Add one focused test (parameterized cases are fine) proving that `validate_assessment`:

- accepts a valid `supported` assessment only when it is `direct_subject` and cites an actual available passage ID;
- accepts a valid `partial` assessment only with a real related passage ID;
- accepts `not_found` only with no passage IDs and an `incidental_overlap` or `unrelated` relation;
- rejects an invented/unavailable ID, duplicate ID, empty/non-text ID, too many IDs, and a basis/relation/evidence combination that violates those existing rules.

Preserve the exact current exception contract and normalized output. Do not broaden or weaken the allowed relations, bases, anchors or commentability values.

**Required command:** `pytest -q tests/test_rkb_screening.py`  
**Import check:** `from scripts.production.rkb_screening import validate_assessment` succeeds under the repository's existing Python test environment.  
**Diff budget:** source module at most 380 lines (the source baseline is 366 lines; the expected change is extraction, not added behavior); focused test at most 120 lines; exactly two changed paths. Run the focused test on the candidate and again after integration into canonical `main`. Do not claim product/runtime acceptance from this test.

## Dependencies and serialized Notebook integration

This task itself has no dependency on the Main Notebook writer, Kaggle, providers or FIOO-020. Its two paths are disjoint from the exact FIOO-020 reservation:

- `notebooks/main/rkb-vk-comments-monitor.ipynb`
- `tests/test_rkb_opencode_model_pool_history.py`

The later integration is owned by existing RKB-SCREEN-001 and is **not part of this task**. After this module is merged and its focused test passes on `main`, and only after the original FIOO-020 work item `work_8588c74fb04618fcdfd2f696` is explicitly completed/released, the SCREEN-001 executor may make one serialized change to Notebook cell 4: add the exact-SHA-pinned module source to the existing `scripts.production.*` materialization/import mapping, import `scripts.production.rkb_screening`, and set the existing top-level `sys.modules["rkb_screening"]` alias before unchanged cell 5 imports the four functions. Keep the existing consumer API. Verify the selected cell and source pin; no additional cell, new source transport, service, queue or Notebook writer is authorized here. Until that release, do not inspect, stage, write or test against either reserved path.

## Non-goals

No Notebook edit or Kaggle push/run; no OpenCode/Gemini/Gemma/provider call; no DB, Dataset, SQLite or SQL access; no VK reads or writes; no runtime/controller/service operation; no FIOO-020 work-item access, replay, release or cleanup; no modification to UR-025, source filters, model routing, queues, retry behavior, schema or persistence; no sibling-repository changes; no native DevCoveer/Codex/OpenCode implementation agent. Keep all existing task selectors, uncertain work operations and dirty workspaces untouched.

## Executor method

Use only the task-keyed Source Handoff and the ChatGPT Launcher child created for RKB-SCREEN-005. Re-fetch exact default `main` before any source write, inspect this packet and repository `AGENTS.md`, and follow the devserver-simplicity skill:

https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md

Record exact commit/PR, changed paths, focused test output and post-merge readback in the existing task registry, Handoff and append-only Worklog. Integrate the independently useful tested two-file slice into canonical `main` in the same window when possible. Keep the follow-on one-cell Notebook integration as the separate SCREEN-001 step above.
