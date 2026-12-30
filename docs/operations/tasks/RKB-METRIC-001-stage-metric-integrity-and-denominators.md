# RKB-METRIC-001 — Validate stage metrics, counters and denominators against real runs

**Task ID:** RKB-METRIC-001  
**Problem Key:** metrics.stage-counter-integrity-and-denominators  
**Normalized problem:** Runtime counters are repeated in reports but are not yet proven to reconcile to raw per-run artifacts, so measured volume, failures and throughput can be misclassified.  
**Task type:** INVESTIGATION  
**Priority:** P1  
**Status:** DRAFT — start after RKB-RUN-001 has captured a usable multi-run sample.  
**Role sponsor:** Global Driver; FQO performs independent quality/denominator review.  
**Dependencies:** RKB-RUN-001; exact raw output and checkpoint bundles from its distinct Kaggle runs.  
**Target:** same existing Main monitor/crawler component series as RUN-001; later revalidate accepted definitions in the PIPE-001-selected integrated runtime.

## Owner-visible outcome

For every important stage, establish that a reported counter means what its name says, has a defensible denominator, reconciles to raw evidence, and distinguishes missing work from failed work. The product owner can compare operational runs without confusing plan counts, logical decisions, physical calls, sampled posts, fetched pages or persisted candidates.

This is measurement validation and debugging, not a request to add a monitoring service.

## Required metric groups and denominator definitions

1. **Source discovery and polling:** profiles/communities configured, due, attempted, completed, newly discovered and errored. Report acquisition outcomes separately for profile and community sources.
2. **Wall pagination / crawl:** page requests, successful pages, returned wall items, unique original posts, duplicates, skipped/filtered records, cursor advancement, truncated or partial pages. A wall item is not a post candidate; a page is not an item.
3. **Sampling:** sample attempts and successful samples by source kind; configured/actual caps; posts observed; unique originals. Distinguish source acquisition from subsequent source triage.
4. **Triage/screening:** logical source/post decisions versus physical provider model generations, retries, follow-up turns and tool/function calls. Reconcile success, positive, negative, uncertain, abstain, quota, parse, timeout and other error outcomes; an unavailable model is not a negative decision.
5. **RKB retrieval:** logical calls planned, CLI calls actually invoked, correlated responses, evidence-returning results, zero-result, incomplete and unavailable/unbound outcomes. Never count planned as actual or a successful model turn as proof the CLI ran.
6. **Candidate registry:** positives eligible for insertion, new records, updates, duplicates/upserts, retained pending candidates and records removed/closed under existing rules. Reconcile native post identity and persisted checkpoint/outbox bytes.
7. **Conditional comment reads:** before VK-002 passes, the metric is NOT ENABLED. Afterwards, denominator is positive eligible posts; record positive posts eligible, read attempts, successful posts, pages, total-vs-returned comments, nested replies, duplicate pages, known-empty, denied/deleted/disabled, truncated and partial results. A negative/uncertain post must never increment read attempts.
8. **Freshness / latency / recovery:** run start/end, per-stage duration where instrumented, age of latest output, checkpoint before/after, backlog delta and partial/error status. Report missing timestamps as missing, not zero.

## Validation method

- For each distinct RUN-001 execution, derive counts independently from raw same-run receipts/JSONL/logs/SQLite/checkpoint and compare them with summary fields.
- Write explicit formulas and denominators. Show identity reconciliation: configured/due → attempted → completed/error; received → unique/duplicate/skipped; logical decision → physical request(s); planned RKB → actual CLI → correlated result; positive candidate → conditional comment read.
- Sample individual items and trace their IDs across stages. Prove totals and per-item statuses reconcile, and identify counters that double-count retries, collapse partial results, count plans as execution or hide acquisition failure.
- Reproduce each discrepancy in the actual Kaggle runtime. If a counter cannot be derived from current outputs, identify the exact missing source field/log and mark it UNKNOWN. Do not infer instrumentation from documentation or fixtures alone.
- If an instrumentation/code defect is proven, create a separate smallest NOTEBOOK_CODE packet with exact offending field/function, a distinguishing test and same-runtime Kaggle readback. Do not change production code from this investigation without the corresponding packet/dispatch.
- Have FQO review false-negative and uncertain denominators, and keep UR-025 unchanged.

## Deliverables

- Metric dictionary: name, unit, numerator, denominator, stage, source artifact/field, freshness and partial/missing semantics.
- Reconciliation table per run: raw-derived count, emitted count, delta, explanation and evidence link.
- Explicit separation of acquisition errors, triage errors, model quota failures, CLI failures, thread-read failures and crawler failures.
- Prioritized metric defects/missing instruments with executable follow-up tasks where warranted.
- A clear decision for each metric: VALIDATED, DEFECT, NOT INSTRUMENTED or UNKNOWN.

## Safety and non-goals

No new metric store, dashboard, queue, scheduler, telemetry service, database table or background daemon. Do not alter source selection, quotas, filter thresholds or UR-025. No VK writes, DB writes, secret reads or provider/controller bypass. Real Kaggle evidence is mandatory for metric behavior; local fixture checks are supplemental.

## Closure criteria

DONE only when important stage metrics have explicit denominators and raw-evidence reconciliation across the RUN-001 sample, all discrepancies are either resolved by accepted follow-up tasks or precisely dispositioned, and incomplete/uninstrumented metrics remain visibly UNKNOWN rather than silently reported as zero.
