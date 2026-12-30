# RKB-METRIC-002 — Implement proven monitor/crawler metric instrumentation and debug fixes

**Task ID:** RKB-METRIC-002  
**Problem Key:** metrics.main-monitor.instrumentation-and-runtime-debug  
**Task type:** NOTEBOOK_CODE / P0  
**Priority:** P0  
**Status:** DRAFT — not READY until RKB-METRIC-001 identifies exact field-level defects or missing required counters and pins the target source.  
**Role sponsor:** Global Driver; FQO reviews denominator and quality semantics.  
**Dependencies:** RKB-METRIC-001 accepted reconciliation; exact Main Notebook/source SHA; no dependency on a standalone run series.  
**Target:** existing Main monitor component for diagnostic development; production promotion remains subject to PIPE-001's final one-runtime decision.

## Outcome

Make the smallest demonstrated Notebook/runtime change needed so the monitor reports truthful, denominator-backed stage measurements and useful diagnostics while performing its real product work. The changed Notebook must both implement the metric/debug improvement and execute the mature stages already accepted for that target revision. This is not a no-op telemetry-only run and not a metrics-service project.

## Exact change scope

The implementation packet remains DRAFT until METRIC-001 supplies:
- exact incorrect/missing metric names and definitions;
- offending Notebook cell/function/source line;
- expected numerator/denominator/grain and missing/partial semantics;
- raw receipt proving the discrepancy;
- distinguishing regression test and expected same-run output fields.

Only those named fields/functions may be changed. Do not create a new store, database, queue, scheduler, telemetry service, dashboard or background daemon. Reuse existing run receipts, logs, JSONL/audit output, SQLite/checkpoint and Worklog.

## Required implementation and execution

1. Integrate the exact counter/debug fixes from METRIC-001 into the pinned Notebook while preserving accepted monitor/crawler behavior and all mature in-scope features already available for that target.
2. Add focused tests for the raw-to-emitted reconciliation, denominators, logical/physical distinctions and partial/error semantics.
3. Build a genuinely changed exact-SHA Notebook. Use the official DevCoveer/Kaggle route under project `rkb-comment`, verify returned cwd, and push to the exact selected diagnostic component kernel.
4. Follow that exact pushed version to terminal. If a stage fails, debug inside Kaggle and fix the actual cause; do not stop at local tests or provider COMPLETE.
5. Independently read back same-run logs, metric receipt, output artifacts and checkpoint; capture names, byte counts and SHA-256.
6. Append all per-stage measurements to the existing cumulative Worklog. Record the code increment, exact source/Notebook SHA and operation/run IDs together so every metric sample is attributable to a product revision.

## Acceptance

- All METRIC-001 field-level defects in scope are corrected and focused tests pass.
- Each emitted counter reconciles to raw evidence with explicit denominator and grain.
- Logical decisions, physical calls/retries, planned/actual CLI calls, source acquisition and error classes remain separate.
- A changed real Kaggle Notebook executes mature target stages; terminal same-run receipts/readback prove the metric increment works in the actual runtime.
- No unexplained counter regressions, dropped checkpoint progress or silently-zero missing metrics.
- VK writes=0, DB/SQL/Dataset writes=0, secrets exposed=0.

## Closure

DONE only after exact source/Notebook revisions, focused tests, official Kaggle push/run, in-Kaggle debugging as needed, and independent same-run metric/output/checkpoint readback are verified. If METRIC-001 finds no required instrumentation change, close this packet as NO_CHANGE with evidence rather than dispatching a no-op.
