# RKB-SCREEN-007 — Wire strict positive RKB evidence into Main candidate admission

**Task ID:** RKB-SCREEN-007  
**Problem Key:** `screening.main.strict-positive-evidence-admission`  
**Type / priority:** NOTEBOOK_CODE / P0  
**Status:** IN_PROGRESS — the exact task-owned child has started this isolated source/test attempt; source/test acceptance and Main runtime remain open. SCREEN-005 and SCREEN-006 are DONE. No Main runtime, provider send, database write or FIOO work-item access is required for this source/test delivery.  
**Active attempt:** request_id `rkb-screen007-main-admission-20270102-646a3f69-r1`; Launcher job `921daee4-3aec-4dc5-9fda-2af92e628485`; chat `6b39283f-741c-83eb-836a-1ded0322c05f`; Source Handoff `src_a5936982b41a95bdebaa5f0f`; workspace `RKB-SCREEN-007/attempt-01-646a3f69`; dispatch base `646a3f694018be5393e64ee7a8e6168d459da9c3`. Launcher readback: `sent / model_status=started / execution=started`, model_started_at `2027-01-02T16:39:41.006Z`. Child `[CHANGE START]` at active Slack root `1798903212.713849`, message `1798908165.062079`, confirms it entered the exact task-owned handoff; it will refresh the handoff to current main before edits. No duplicate attempt is authorized.  
**Sponsor:** Global Driver; FQO review  
**Parent / consumer:** RKB-SCREEN-001 (remains DRAFT until its selected-runner, Main baseline and real-runtime criteria are met).  
**Dependencies:** RKB-SCREEN-005 DONE; RKB-SCREEN-006 DONE.  
**Target:** `notebooks/main/rkb-vk-comments-monitor.ipynb` (embedded source cells 1 and 6 only) plus `tests/test_rkb_screening_main_admission.py`.

## User-visible outcome

A post becomes a persisted positive Main candidate only when the exact post triage has complete, supported, direct-subject RKB evidence and passes the existing UR-025 predicate. RKB unavailable, not-applicable, unsearched, partial, missing, mismatched or incomplete outcomes remain in the existing audit and never enter the positive candidate registry. Existing SQLite/candidate/outbox contracts remain unchanged.

## Observed failure

Canonical Main Notebook blob `13732c4e00529a49b756611dddc94dd9cb7a2501` contains the production monitor source in code cell 1 and the monitoring loop in cell 6. The current `high_confidence_comment_candidate()` rejects some negative RKB statuses, but allows `unavailable`, `not_checked` and `not_applicable`; for `supported` it only checks assessment fields and presence of passage IDs, not matching source+locator+body records or complete search receipts. The cell-6 production admission call uses that permissive predicate after `triage_post()` has attached `rkb_screening`. The current run's legacy-queue reconciliation also uses the permissive predicate.

The strict pure helper already exists and is merged: `scripts/production/rkb_screening.py` blob `1be7559d6d6a3e7f5e26f5c26e48b3f813c0f942`; `is_positive_evidence_candidate()` requires unchanged UR-025 plus supported/direct-subject RKB evidence, matching passage/source/locator/body, complete retrieval and successful complete searches. Its focused module tests are in `tests/test_rkb_screening.py` blob `a5bc5889405a09bed255c577e1c95b03c09887bb`.

## Root cause and existing mechanism

The helper exists but is not wired into the live candidate admission and legacy pending-row reconciliation. The Notebook's cell 1 already installs and executes the embedded `rkb_screening_module` into `sys.modules` before it installs/executes `vk_monitor_module`; therefore the embedded VK monitor module can import the existing helper without a new transport or cell-4 materialization path. The visual-refinement function calls `high_confidence_comment_candidate()` before RKB screening is attached; preserve that pre-RKB use unchanged. Apply the strict helper only to the post-RKB production admission and legacy queue reconciliation.

## Exact write scope

Only these two paths may be changed:

1. `notebooks/main/rkb-vk-comments-monitor.ipynb` — embedded `VK_MONITOR_SOURCE` in cell 1: import `is_positive_evidence_candidate` from the already-loaded `rkb_screening` module; use it for the persisted candidate admission and legacy pending-candidate reconciliation. Keep `high_confidence_comment_candidate()` for pre-RKB visual refinement. The existing `triage_post()` returns the RKB screening result before the production admission branch.
2. `tests/test_rkb_screening_main_admission.py` — one offline regression that parses the embedded module/call sites and proves the real Main candidate-admission and legacy-reconciliation paths invoke the strict helper, while the pre-RKB visual-refinement check remains on its original predicate. Exercise the strict helper with a complete supported case and an otherwise-UR-025-valid unavailable case.

No other path is in this child write set. In particular, do not edit the cell-4 handler materialization, FIOO-020 model-pool work, cell 5/7, `tests/test_rkb_opencode_model_pool_history.py`, or any FIOO child test. Use a separate task-owned Source Handoff/workspace from current main; do not enter, modify, release or clean any predecessor/FIOO workspace. Independent task branches may carry disjoint cell edits in the same tracked Notebook file; resolve only real integration conflicts after refreshing current `main`.

## Distinguishing regression and acceptance

One focused offline regression must fail against the current Notebook and pass after the change. It must establish all of the following from the actual embedded Notebook source:

- Main cell 1 imports the existing `is_positive_evidence_candidate` after the module-loader ordering makes `rkb_screening` available.
- The production cell-6 positive-save branch calls `is_positive_evidence_candidate(triage)`, not the permissive pre-RKB predicate.
- Legacy pending rows are reconciled against the same strict helper.
- Visual refinement before RKB screening continues to use `high_confidence_comment_candidate(refined)`; do not make that pre-RKB path require a result that does not yet exist.
- The helper accepts a complete, matching supported/direct-subject RKB result and rejects a triage whose UR-025 fields pass but whose RKB result is unavailable.

**Required command:** `pytest -q tests/test_rkb_screening_main_admission.py tests/test_rkb_screening.py -p no:cacheprovider`  
**Diff budget:** at most 8 net changed production lines in the Notebook and at most 80 added test lines; prefer deletion/reuse. Exactly two changed paths. Candidate PR and post-merge readback must confirm exact tested blobs and current-main ancestry. This child accepts only source/test integration, not real Main runtime behavior.

## Explicit non-goals

No Kaggle push/run or kernel restart; no provider/model requests; no VK reads or writes; no DB, SQLite, Dataset or SQL access/writes; no cell-4 materialization, model-pool, Live, Gemini/Gemma caller, or shared-limits changes; no new table, queue, state, flag, mode, retry, polling, timer, watchdog, controller, transport, recovery path or metric service; no changes to UR-025 semantics; no draft/comment generation or publication; no FIOO workspace access, ownership changes or cleanup.

## Development instructions

Read and obey before planning or editing:
https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md

Three-line problem statement:
1. Outcome: Main's durable positive queue contains only fully supported RKB-evidence candidates that also pass UR-025.
2. Observed failure: current Main admission accepts `rkb_screening.status` values `unavailable`, `not_checked`, and `not_applicable`, despite the strict helper already existing.
3. Root cause: `is_positive_evidence_candidate()` is not wired into the post-RKB admission and legacy reconciliation call sites.

Line budget: at most 8 net production lines and 80 test lines. One distinguishing regression: actual Notebook source/callsite integration plus an UR-025-valid-but-RKB-unavailable case. Non-goals are listed above.

Before PR, complete this exact self-check table:

| added element | concrete observed failure it handles | why the existing mechanism is insufficient | kept / deleted |
|---|---|---|---|
| strict-helper import and Main call-site wiring | unavailable/not-checked/not-applicable RKB outcomes can currently enter the positive queue | the pure helper is already correct but the Notebook production call sites still invoke the older permissive predicate | Keep import and two strict call sites; delete no working transport |
| focused Notebook-source regression | future edits can silently bypass the strict helper | existing helper tests do not assert the Main Notebook actually calls the helper | Keep one focused integration test; no new runtime mechanism |

Report exact paths, tested diff/commit SHA, line count, focused pytest output, PR/check status, merge commit and exact-main readback. Do not claim Kaggle/runtime acceptance from offline tests.
