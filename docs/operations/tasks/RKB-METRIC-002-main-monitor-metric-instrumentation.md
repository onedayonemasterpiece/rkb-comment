# RKB-METRIC-002 — Implement proven monitor/crawler metric instrumentation and debug fixes

**Task ID:** RKB-METRIC-002  
**Problem Key:** metrics.main-monitor.instrumentation-and-runtime-debug  
**Task type:** NOTEBOOK_CODE / P0  
**Priority:** P0  
**Status:** NO_CHANGE — the sponsor-accepted RKB-METRIC-001 v37/v38 reconciliation demonstrated no field-level counter arithmetic/producer defect or missing required counter. No code patch or no-op Notebook run is warranted for this scoped instrumentation task. Reactivate only if later accepted integrated-Main same-run evidence proves a new exact field-level defect with a pinned source and raw-to-emitted discriminator.  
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
