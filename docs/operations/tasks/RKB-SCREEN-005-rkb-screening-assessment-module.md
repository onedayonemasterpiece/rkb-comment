## Subsequent Planner dispatch reconciliation — 2027-01-02T13:41Z

The earlier task-lane result below correctly records that its own window did not call `chatgpt_start`; a separate Planner window then called `chatgpt_start` with the already-reserved, identical idempotency key `rkb-screen005-assessment-module-20270102T1334Z-r1`. It returned Launcher job `62807270-59ce-4693-85c3-4f41fbe340b1`, chat `https://chatgpt.com/c/6b38fde8-1400-83eb-a714-f1669baf3d45`, status `sent`, model started `2027-01-02T13:39:02.172Z` on Маяк/desktop. This is one child, not two.

The child re-read current `main` and the corrected packet, then reported `model_status=blocked` / `execution=blocked` at `2027-01-02T13:41:26.453Z`. Its result confirms no Notebook inspection, no source/test writes, no tests, branch, commit, PR or merge. It also confirms that `handoff:src_b2ae9328ac9b3188713d31a4` is only a clean base-only selector with zero changed paths, not a source artifact. The child posted its result to the active Slack thread at `1798897284.656799`.

Thus the task remains **BLOCKED**. The earlier packet statement `No child chatgpt_start was sent` is historical to the task-lane window and is superseded by this exact later dispatch/readback. No duplicate child or continuation was attempted. The child had no authority to read, stage, write or test the reserved Notebook or history-test paths.

Exact reactivation condition is unchanged: the original FIOO-020 work item `work_8588c74fb04618fcdfd2f696` must be explicitly completed/released by its owner/executor; a FIOO role release is not sufficient. Then re-fetch main and resume this same task/handoff.

---

## 2027-01-02 — CURRENT EXECUTION GATE OVERRIDE

The earlier wording that this task had no dependency on the Main Notebook writer was incomplete: only the output write set is disjoint. The module source itself must be copied exactly from `RKB_SCREENING_SOURCE` in Notebook cell 1, and the original FIOO-020 work item `work_8588c74fb04618fcdfd2f696` is active at revision 6 / HEAD `ec405490f6459f2c4c757afde2d2d0ce1f6410b4`, reserving `notebooks/main/rkb-vk-comments-monitor.ipynb` and `tests/test_rkb_opencode_model_pool_history.py`. The current FIOO-020 handoff expressly says not to inspect, stage, write or test against those paths until release. The output files in this task are separate, but the source bytes are not independently available from a non-reserved source artifact in this packet. No bypass or stale/inferred code copy is authorized.

**Status correction:** BLOCKED until that same original FIOO-020 work item is explicitly completed/released. No replacement work item, Main Notebook read, test against the reserved paths, or child dispatch is permitted before then. Reactivation is triggered by an exact current-main/Handoff readback showing that same work item is terminal/released; then re-fetch current main, read the cell-1 source once under the released boundary, extract the two exact output paths, run the focused test/import check, and continue the existing acceptance/merge flow. This gate does not change or release FIOO-020 ownership.

**Window evidence:** current default main was `93ed56027331d793a09da74399c78956ec5b0779`; the task-keyed base-only Source Handoff `handoff:src_b2ae9328ac9b3188713d31a4` was staged at that SHA with an empty patch (no changed paths). No child `chatgpt_start` was sent. The earlier base staging attempt against `aac0c735fb266493743f378a47942233719c2e95` failed in preflight because the commit was not yet present locally; it made no side effects. Preserve the task-keyed handoff; do not clean it.

---
# RKB-SCREEN-005 — extract the Main RKB screening module

**Task ID:** RKB-SCREEN-005  
**Stable Problem Key:** `screening.assessment.validator-module`  
**Status:** BLOCKED — source input is in the Notebook reserved by the active FIOO-020 work item; reactivate only after that exact work item explicitly releases the Notebook.  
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

The two output paths below are disjoint from FIOO-020's exact write reservation, but this task does have an input-read dependency: the only identified source for the module is embedded in Main Notebook cell 1. The active original FIOO-020 work item reserves that Notebook and explicitly forbids inspecting, staging, writing or testing against either reserved path until it is released. Therefore source extraction is not executable before that exact release; do not fetch or inspect the Notebook through another route. The task becomes READY again only after the same original work item is explicitly completed/released and the current main/source input can be safely read. Its two output paths remain:

- `notebooks/main/rkb-vk-comments-monitor.ipynb`
- `tests/test_rkb_opencode_model_pool_history.py`

The later integration is owned by existing RKB-SCREEN-001 and is **not part of this task**. After this module is merged and its focused test passes on `main`, and only after the original FIOO-020 work item `work_8588c74fb04618fcdfd2f696` is explicitly completed/released, the SCREEN-001 executor may make one serialized change to Notebook cell 4: add the exact-SHA-pinned module source to the existing `scripts.production.*` materialization/import mapping, import `scripts.production.rkb_screening`, and set the existing top-level `sys.modules["rkb_screening"]` alias before unchanged cell 5 imports the four functions. Keep the existing consumer API. Verify the selected cell and source pin; no additional cell, new source transport, service, queue or Notebook writer is authorized here. Until that release, do not inspect, stage, write or test against either reserved path.

## Non-goals

No Notebook edit or Kaggle push/run; no OpenCode/Gemini/Gemma/provider call; no DB, Dataset, SQLite or SQL access; no VK reads or writes; no runtime/controller/service operation; no FIOO-020 work-item access, replay, release or cleanup; no modification to UR-025, source filters, model routing, queues, retry behavior, schema or persistence; no sibling-repository changes; no native DevCoveer/Codex/OpenCode implementation agent. Keep all existing task selectors, uncertain work operations and dirty workspaces untouched.

## Executor method

Use only the task-keyed Source Handoff and the ChatGPT Launcher child created for RKB-SCREEN-005. Re-fetch exact default `main` before any source write, inspect this packet and repository `AGENTS.md`, and follow the devserver-simplicity skill:

https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md

Record exact commit/PR, changed paths, focused test output and post-merge readback in the existing task registry, Handoff and append-only Worklog. Integrate the independently useful tested two-file slice into canonical `main` in the same window when possible. Keep the follow-on one-cell Notebook integration as the separate SCREEN-001 step above.
