## CURRENT REACTIVATION — 2027-01-01T02:12Z — provider-unavailable is misclassified as not-searchable

**Lifecycle:** IN_PROGRESS / NOTEBOOK_CODE / P0. Global Driver is the Notebook writer/sponsor; FQO supplies metric/quality review. One-shot child job b222ea72-d53f-43d4-933b-6969c8d0e256 / request rkb-metric002-cell5-impl-20270101T0250Z-622f738a-r1 was sent to desktop/Mayak and model execution started at 2027-01-01T02:52:11.773Z. Its task-only claim is Slack 1798772017.997709; chat 6b3714d0-3534-83eb-a269-c3925eb78abf. It owns only the saved-selector cell-5 candidate/test, not the GD role or Main runtime. Selector handoff:src_ad069daac8d2ee00aa99228a; preserve the existing baseline test bytes. Main 154177798 version 51 is RUNNING; no new push/run until that exact operation is terminal.

**Exact same-run evidence (reactivation discriminator satisfied):**
- Canonical Main source: `notebooks/main/rkb-vk-comments-monitor.ipynb`, blob `8a9c703c518abe8066271dfc9e8b01bd51f759ff`; embedded code cell 5.
- Lines 654–664: a recognized OpenCode provider/auth/region failure returns `decision="review"` and `reason="opencode_provider_unavailable"` without an `rkb_queries` field.
- Lines 718–727: `run_opencode_rkb_screening()` treats any empty query list as `status="not_searchable"`, `reason="no_specific_historical_search_anchor"`, without distinguishing that upstream unavailable outcome.
- Code cell 6 lines 240–256 aggregates those returned statuses into `rkb_screening_not_searchable` and `rkb_screening_unavailable`.
- Main kernel `154177798`, v50 / inner run `rkb-vk-monitor-20270101T001829Z`, terminal COMPLETE. Same-run `triage-audit.json`: 148,991 B, SHA-256 `d9786b9b43b6d12c801e71fc68d165bf24379082681250d79b401d175f3f501b`. All 28/28 records have top-level OpenCode `review / opencode_provider_unavailable` and downstream RKB `not_searchable / no_specific_historical_search_anchor`; none of those 28 had a model-originated query plan or a downstream RKB search. Thus all 28 are attributed to the wrong downstream class. This is a measurement/diagnostic semantic defect, not evidence that the underlying posts lack historical anchors.

**Smallest proposed correction:**
1. In the existing `run_opencode_rkb_screening()`, before the generic empty-query branch, distinguish the explicit upstream `opencode_provider_unavailable` result and return the existing `unavailable` status with that reason and no CLI invocation.
2. Keep a successfully completed triage with an actually empty query plan as `not_searchable / no_specific_historical_search_anchor`.
3. Add one focused offline two-case regression; verify both the per-post audit status and existing `rkb_screening_status_counts` aggregation. Preserve the existing public schema and all other reasons.

**Acceptance:** exact candidate Notebook SHA/source pins; focused regression; official changed-version Main push and terminal run/readback on kernel `154177798`; audit/receipt/checkpoint hashes; demonstrate that an upstream unavailable outcome is never recorded as a historical-search negative, while genuine empty-plan triage remains `not_searchable`. Run the mature accepted monitor stages in the same execution. No numeric Kaggle version prerequisite.

**Guardrails / non-goals:** no filter, prefilter, prompt, UR-025, candidate-promotion or model-quality change; no new status, queue, worker, table, counter, service or retry path; no provider send/controller/secret action as part of this classification fix; VK writes=0, SQL/DB/Dataset writes=0. Existing source unavailable behavior remains terminal `review`; do not add fallback or positivity cascade here. Holdout/false-negative evidence remains mandatory for any later filter change, but this classification-only fix does not change filtering.

**Current owner coordination:** FQO evidence and proposed bounded scope posted in the canonical active thread at Slack `1798769544.973219`. Global Driver is currently unheld per Slack role correction 1798772010.701569; the next eligible recurring window must claim GD and handle Main runtime after v51 terminal. The prior METRIC-002 NO_CHANGE disposition below is preserved as historical evidence, not erased.

# RKB-METRIC-002 — Implement proven monitor/crawler metric instrumentation and debug fixes

**Task ID:** RKB-METRIC-002  
**Problem Key:** metrics.main-monitor.instrumentation-and-runtime-debug  
**Task type:** NOTEBOOK_CODE / P0  
**Priority:** P0  
**Status:** READY — reactivated 2027-01-01 from a new exact integrated-Main v50 raw-to-emitted semantic-classification defect (recorded below). The earlier METRIC-001 v37/v38 NO_CHANGE remains valid for its original arithmetic/producer scope; this reactivation is limited to provider-unavailable versus not-searchable classification.  
**Role sponsor:** Global Driver; FQO reviews denominator and quality semantics.  
**Dependencies:** RKB-METRIC-001 accepted reconciliation; exact Main Notebook/source SHA; no dependency on a standalone run series.  
**Target:** existing Main monitor component for diagnostic development; production promotion remains subject to PIPE-001's final one-runtime decision.

## Intended outcome if later reactivated

Make the smallest demonstrated Notebook/runtime change needed so the monitor reports truthful, denominator-backed stage measurements and useful diagnostics while performing its real product work. The changed Notebook must both implement the metric/debug improvement and execute the mature stages already accepted for that target revision. This is not a no-op telemetry-only run and not a metrics-service project.

## Reactivation evidence required

This packet would be dispatchable only if later accepted evidence supplies all of the following; the current METRIC-001 investigation supplied none of these defect discriminators:
- exact incorrect/missing metric names and definitions;
- offending Notebook cell/function/source line;
- expected numerator/denominator/grain and missing/partial semantics;
- raw receipt proving the discrepancy;
- distinguishing regression test and expected same-run output fields.

Only those named fields/functions may be changed. Do not create a new store, database, queue, scheduler, telemetry service, dashboard or background daemon. Reuse existing run receipts, logs, JSONL/audit output, SQLite/checkpoint and Worklog.

## Required implementation and execution if reactivated

1. Integrate the exact counter/debug fixes from METRIC-001 into the pinned Notebook while preserving accepted monitor/crawler behavior and all mature in-scope features already available for that target.
2. Add focused tests for the raw-to-emitted reconciliation, denominators, logical/physical distinctions and partial/error semantics.
3. Build a genuinely changed exact-SHA Notebook. Use the official DevCoveer/Kaggle route under project `rkb-comment`, verify returned cwd, and push to the exact selected diagnostic component kernel.
4. Follow that exact pushed version to terminal. If a stage fails, debug inside Kaggle and fix the actual cause; do not stop at local tests or provider COMPLETE.
5. Independently read back same-run logs, metric receipt, output artifacts and checkpoint; capture names, byte counts and SHA-256.
6. Append all per-stage measurements to the existing cumulative Worklog. Record the code increment, exact source/Notebook SHA and operation/run IDs together so every metric sample is attributable to a product revision.

## Acceptance if reactivated

- All METRIC-001 field-level defects in scope are corrected and focused tests pass.
- Each emitted counter reconciles to raw evidence with explicit denominator and grain.
- Logical decisions, physical calls/retries, planned/actual CLI calls, source acquisition and error classes remain separate.
- A changed real Kaggle Notebook executes mature target stages; terminal same-run receipts/readback prove the metric increment works in the actual runtime.
- No unexplained counter regressions, dropped checkpoint progress or silently-zero missing metrics.
- VK writes=0, DB/SQL/Dataset writes=0, secrets exposed=0.

## Closure criteria

DONE only after exact source/Notebook revisions, focused tests, official Kaggle push/run, in-Kaggle debugging as needed, and independent same-run metric/output/checkpoint readback are verified. If METRIC-001 finds no required instrumentation change, close this packet as NO_CHANGE with evidence rather than dispatching a no-op.


## 2026-12-30 — evidence-backed NO_CHANGE disposition

**Decision basis:** RKB-METRIC-001 is sponsor-accepted as `NO_CHANGE` (current packet blob at selection: `c3a077132489555a72a91c0c728a69bc9581ad6d`). Its completed source trace and accepted v37/v38 raw-output reconciliation found no arithmetic or producer defect and no missing required stage counter. The shared `errors` field has an identified legacy mixed-event scope; it is not a physical-attempt or universal-failure count. `candidate_queue_pending_after_claim` is a post lease-expiration-reconciliation pending snapshot, not a claimed count. Exact protected queue-row identities remain `UNKNOWN` under the existing `secret_path` boundary and are explicitly permitted to remain unknown by Product Completion Plan G1; that does not constitute a metric instrumentation defect.

**Scoped outcome:** No field-level change is justified by the accepted component evidence. Therefore this conditional NOTEBOOK_CODE task closes as `NO_CHANGE`, exactly as its closure rule requires. No source/Notebook edit, test, Kaggle push/run, metric output fabrication, database/checkpoint read, provider call or VK action was performed for this disposition.

**Reactivation condition:** Reopen this same Problem Key only if an accepted integrated-Main same-run metric revalidation produces a new, source-backed field-level defect or missing required counter. The reactivation evidence must identify the exact raw receipt/output, exact producer function/field and pinned source, expected numerator/denominator/grain/missing semantics, and a distinguishing regression. Until then, METRIC-001's metric contract is revalidated in PROD-001's integrated-runtime acceptance; no separate METRIC-002 implementation is scheduled.
