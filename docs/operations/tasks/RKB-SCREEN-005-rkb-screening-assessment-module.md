## CURRENT CORRECTION — 2027-01-02T13:47Z — immutable source reads are allowed; FIOO write reservation remains intact

This supersedes only the false source-read dependency and BLOCKED disposition below. It does not release, mutate or take over FIOO-020's original work item.

- Canonical `rkb-comment/main` at source inspection was `79b49104b9373ef79d5902240fe8ef5fc2a00984`; immutable Notebook blob was `0d8213027c959ade7d418bfd50beb0c1b89df5b8` (`notebooks/main/rkb-vk-comments-monitor.ipynb`).
- A read-only GitHub fetch of that exact blob succeeded without entering the FIOO worktree. The Notebook has 8 cells; cell 1 contains `RKB_SCREENING_SOURCE` and the embedded definitions including `validate_assessment` and `normalize_search_result`. The previous claim that no independent source artifact was available was incorrect.
- FIOO-020 remains active at `work_8588c74fb04618fcdfd2f696`, revision 6 / HEAD `ec405490f6459f2c4c757afde2d2d0ce1f6410b4`. Its write reservation remains exactly the Notebook and `tests/test_rkb_opencode_model_pool_history.py`. No entry/write to that physical worktree, no modification of either reserved path, and no Main/Kaggle/provider/DB/VK effect is authorized by this correction.
- Reservation is a write/effect boundary, not a read lock. SCREEN-005 is **READY** for only `scripts/production/rkb_screening.py` and `tests/test_rkb_screening.py`. Start a fresh task-owned branch/handoff from current `main`, copy the exact embedded source, add the specified offline regression and run its focused test. No FIOO work-item release is required for this source-only slice.
- Do not edit the Notebook or FIOO history test in SCREEN-005. The follow-on materialization/import change remains owned by SCREEN-001 and must respect the actual Notebook write/effect boundary.
- Prior child job `62807270-59ce-4693-85c3-4f41fbe340b1` remains preserved as a blocked attempt with zero edits/tests. Its no-read decision followed the now-superseded packet rule. The old empty handoff `src_b2ae9328ac9b3188713d31a4` is historical only; it is not the fresh implementation base.

---

## Subsequent Planner dispatch reconciliation — 2027-01-02T13:41Z

The earlier task-lane result below correctly records that its own window did not call `chatgpt_start`; a separate Planner window then called `chatgpt_start` with the already-reserved, identical idempotency key `rkb-screen005-assessment-module-20270102T1334Z-r1`. It returned Launcher job `62807270-59ce-4693-85c3-4f41fbe340b1`, chat `https://chatgpt.com/c/6b38fde8-1400-83eb-a714-f1669baf3d45`, status `sent`, model started `2027-01-02T13:39:02.172Z` on Маяк/desktop. This is one child, not two.

The child re-read current `main` and the corrected packet, then reported `model_status=blocked` / `execution=blocked` at `2027-01-02T13:41:26.453Z`. Its result confirms no Notebook inspection, no source/test writes, no tests, branch, commit, PR or merge. It also confirms that `handoff:src_b2ae9328ac9b3188713d31a4` is only a clean base-only selector with zero changed paths, not a source artifact. The child posted its result to the active Slack thread at `1798897284.656799`.

Thus the task remains **BLOCKED**. The earlier packet statement `No child chatgpt_start was sent` is historical to the task-lane window and is superseded by this exact later dispatch/readback. No duplicate child or continuation was attempted. The packet incorrectly extended the FIOO write reservation into a read prohibition. The no-read decision is superseded by the current correction above; the FIOO write reservation itself remains intact.

Reactivation condition superseded: no FIOO-020 release is needed for this read-only source acquisition and separate two-file task branch. Read the immutable source from canonical GitHub main and continue the same task on a fresh current-main handoff. FIOO-020's write reservation remains unchanged.

---

## 2027-01-02 — CURRENT EXECUTION GATE OVERRIDE

The source/input dependency is satisfied by immutable canonical GitHub data: Notebook blob `0d8213027c959ade7d418bfd50beb0c1b89df5b8` contains `RKB_SCREENING_SOURCE` in cell 1. FIOO-020's original work item `work_8588c74fb04618fcdfd2f696` remains active at revision 6 / HEAD `ec405490f6459f2c4c757afde2d2d0ce1f6410b4`; it reserves the Notebook and `tests/test_rkb_opencode_model_pool_history.py` for writes/effects. It does not forbid immutable GitHub reads. SCREEN-005 writes only its two separate output files on an isolated fresh-main branch; do not enter or modify the FIOO worktree.

**Status correction:** READY. The source-read requirement is satisfied by the immutable blob above. Start the same SCREEN-005 task as a new task-specific implementation attempt on a fresh isolated branch from current main; preserve the prior blocked attempt in history. Do not read/write the incumbent FIOO worktree, edit the Notebook or reserved FIOO history test, or touch its live effects. This task does not change or release FIOO-020 ownership.

**Window evidence:** current default main was `93ed56027331d793a09da74399c78956ec5b0779`; the task-keyed base-only Source Handoff `handoff:src_b2ae9328ac9b3188713d31a4` was staged at that SHA with an empty patch (no changed paths). No child `chatgpt_start` was sent. The earlier base staging attempt against `aac0c735fb266493743f378a47942233719c2e95` failed in preflight because the commit was not yet present locally; it made no side effects. Preserve the task-keyed handoff; do not clean it.

---
# RKB-SCREEN-005 — extract the Main RKB screening module

**Task ID:** RKB-SCREEN-005  
**Stable Problem Key:** `screening.assessment.validator-module`  
**Status:** READY — immutable source is readable from canonical GitHub blob `0d8213027c959ade7d418bfd50beb0c1b89df5b8`; write reservation remains scoped to the incumbent FIOO-020 physical workspace/effects.  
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

The two output paths below are disjoint from FIOO-020's write reservation. The source input is available as immutable canonical GitHub blob `0d8213027c959ade7d418bfd50beb0c1b89df5b8`, so no FIOO work-item release is required to fetch/read the source or prepare an independent task branch. Do not enter the reserved physical workspace or write either reserved path. The SCREEN-005 output paths remain:

- `notebooks/main/rkb-vk-comments-monitor.ipynb`
- `tests/test_rkb_opencode_model_pool_history.py`

The later integration is owned by existing RKB-SCREEN-001 and is **not part of this task**. After this module is merged and its focused test passes on `main`, the SCREEN-001 executor may perform its Notebook cell 4 materialization/import change only when the actual Notebook write/effect reservation is free. SCREEN-005 may read the immutable source blob but must not edit the Notebook or FIOO history test. Add the exact-SHA-pinned module source to the existing `scripts.production.*` mapping, import `scripts.production.rkb_screening`, and set the existing `sys.modules["rkb_screening"]` alias before unchanged cell 5 imports. Keep the existing consumer API. No new source transport, service, queue or Notebook writer is authorized here.

## Non-goals

No Notebook edit or Kaggle push/run; no OpenCode/Gemini/Gemma/provider call; no DB, Dataset, SQLite or SQL access; no VK reads or writes; no runtime/controller/service operation; no FIOO-020 work-item access, replay, release or cleanup; no modification to UR-025, source filters, model routing, queues, retry behavior, schema or persistence; no sibling-repository changes; no native DevCoveer/Codex/OpenCode implementation agent. Keep all existing task selectors, uncertain work operations and dirty workspaces untouched.

## Executor method

Use only the task-keyed Source Handoff and the ChatGPT Launcher child created for RKB-SCREEN-005. Re-fetch exact default `main` before any source write, inspect this packet and repository `AGENTS.md`, and follow the devserver-simplicity skill:

https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md

Record exact commit/PR, changed paths, focused test output and post-merge readback in the existing task registry, Handoff and append-only Worklog. Integrate the independently useful tested two-file slice into canonical `main` in the same window when possible. Keep the follow-on one-cell Notebook integration as the separate SCREEN-001 step above.
