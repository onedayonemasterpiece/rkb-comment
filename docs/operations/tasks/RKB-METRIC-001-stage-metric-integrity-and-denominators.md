# RKB-METRIC-001 — Reconcile existing runtime metrics and identify concrete instrumentation/debug work

**Task ID:** RKB-METRIC-001  
**Problem Key:** metrics.stage-counter-integrity-and-denominators  
**Normalized problem:** Existing Main run reports contain useful counts, but their counters/denominators are not fully reconciled to raw same-run artifacts, so throughput, errors and candidate yield can be misclassified.  
**Task type:** INVESTIGATION  
**Priority:** P0  
**Status:** READY — start from already available v37 raw outputs and source now; do not wait for an arbitrary number of new runs.  
**Role sponsor:** Global Driver; FQO performs independent quality/denominator review.  
**Inputs:** accepted Main v37 output/checkpoint artifacts and exact Notebook/source; supplementary version /38 artifacts only if its already-started operation becomes terminal and safely readable. The old /38 operation is not a dependency.  
**Target:** Main monitor/crawler as a component measurement target; later revalidate definitions in the PIPE-001-selected integrated runtime.

## Owner-visible outcome

Produce an evidence-backed metric dictionary and raw-to-emitted reconciliation for the existing monitor/crawler. Identify exactly which counters are valid, which are missing or misleading, and what narrow code/runtime changes are needed. This is the measurement/debugging step that determines the next value-bearing Notebook increment.

This investigation does not authorize another unchanged Kaggle run. Use accepted real artifacts first; any new execution must be attached to the specific metric defect/debug experiment being tested.

## Immediate work

1. Read the exact current Main source/version and the existing accepted v37 raw outputs already preserved in the project readback directories. Preserve their original bytes/hashes; do not clean or overwrite any worktree/readback directory.
2. Reconstruct the existing historical observation from raw artifacts: wall pages/items/skipped; profile/community samples and acquisition outcomes; logical source/post decisions; physical model generations/retries/quota rejections; planned versus actual RKB CLI calls; candidate/outbox insert/update/dedup and checkpoint deltas.
3. For each reported number, record exact source file/field or raw derivation, numerator, denominator, unit, logical/physical grain, freshness and partial/missing semantics. Compare raw-derived count against the emitted run receipt/log/audit/output fields.
4. Distinguish:
   - configured/due source versus poll attempt versus completed source acquisition;
   - page request versus successful page versus wall item versus unique original post;
   - sample/triage logical decision versus physical model call, retry, follow-up/tool turn;
   - quota/parse/timeout/provider failure versus crawler/source acquisition failure;
   - RKB request planned versus actual CLI invocation versus correlated result with passage/source IDs;
   - eligible positive candidate versus persisted insert/update/dedup/carry-forward;
   - positive candidate eligible for comment scan versus actual read call (currently NOT ENABLED until VK-002 acceptance).
5. Trace representative item IDs end-to-end across raw output, audit and checkpoint. Report missing joins/fields as UNKNOWN; never convert absent or inaccessible data into zero.
6. Inspect actual Notebook source to determine whether each metric is already emitted, derivable from existing raw logs, or not instrumented. Do not infer instrumentation from task prose or local fixtures.
7. Create or update one narrow implementation packet for every demonstrated counter/instrumentation defect, with exact source field/function, required output schema, local/focused test, and a changed-Notebook Kaggle debug/readback acceptance. Do not create speculative tickets for counters already valid.
8. FQO reviews quality denominators and false-negative/uncertain treatment; UR-025 remains unchanged.

## Required deliverables

- Metric dictionary: name, stage, unit, grain, numerator, denominator, source field/artifact, freshness and missing/partial semantics.
- Reconciliation table: raw-derived count, emitted count, delta, explanation and receipt/hash per run.
- Per-stage error taxonomy separating acquisition, triage, provider quota, parse/timeout, CLI and comment-read outcomes.
- A prioritized set of concrete code/debug increments (or evidence-backed NO_CHANGE where no code change is warranted), each with an exact acceptance test.
- A cumulative baseline that later value-bearing Kaggle runs can append to; no separate metrics service or database.

## Rules for real execution and statistics

- Do not require 10 runs or three windows by default. Choose sample size from the question, variability and the amount of independent source/time coverage needed.
- Every new Kaggle run must validate a named code increment, metric/debug fix or predeclared controlled hypothesis and must carry the stage metrics into the cumulative baseline.
- An unchanged Notebook is permitted only as a matched control or repeatability/variance observation inside a named experiment, with stated comparison and stop criterion. It is not a standalone deliverable.
- For runtime code/instrumentation changes, use a genuinely changed exact-SHA Notebook, official Kaggle push, observe that exact version to terminal, debug the actual stage inside Kaggle and independently read back same-run outputs/checkpoint. Keep provider/controller, VK and DB safety boundaries.

## Closure

DONE when the current accepted artifacts have been reconciled, missing/incorrect metric behavior is precisely identified, every warranted instrumentation fix is registered as a concrete implementation packet (or NO_CHANGE is justified), and the cumulative metric contract is usable by subsequent feature and runtime deliveries.
