# RKB-TUNE-001 — Empirically tune monitor/crawler operating parameters

**Task ID:** RKB-TUNE-001  
**Problem Key:** monitor.crawler.empirical-parameter-calibration  
**Normalized problem:** Existing monitor/crawler settings have not been compared under repeated real workloads, so throughput, source coverage, freshness and backlog are not known to be operating near an effective balance.  
**Task type:** RUNTIME_DELIVERY  
**Priority:** P1  
**Status:** DRAFT — wait for the real RUN-001 baseline and accepted metric definitions from METRIC-001.  
**Role sponsor:** Global Driver; FQO reviews quality-preservation constraints.  
**Dependencies:** RKB-RUN-001; RKB-METRIC-001; exact current Main Notebook/source pins and access to the same Kaggle component runtime. Final production promotion remains subject to INT-001's one-runtime decision.

## Owner-visible outcome

Choose empirically supported operating values for existing monitor/crawler parameters, improving useful throughput and freshness without sacrificing coverage, creating backlog loss, triggering provider/API limits or weakening screening quality. Any setting retained must be backed by before/after real Kaggle runs and reproducible evidence.

This is a controlled parameter-calibration task, not a redesign or a new runtime subsystem.

## Scope of tunable settings

Inspect the actual pinned Notebook and identify only parameters that already exist, such as source/profile/community sampling caps, wall page/batch sizes, lookback/crawl interval, per-cycle work budgets, concurrency, timeout, retry/backoff or checkpoint batch size. The exact eligible parameter list must be copied from the tested source; do not invent settings or tune undocumented values.

Do not tune UR-025, semantic screening thresholds, hard exclusions, model/provider selection, shared-controller quotas or safety boundaries. Semantic thresholds require the independent gold-corpus calibration in EXP-002. Do not optimize raw candidate count at the expense of evidence quality.

## Experimental method

1. Use the validated RUN-001 baseline and METRIC-001 dictionary. Pin the exact Notebook SHA, current parameter values, kernel and external-policy limits before the first treatment.
2. Change one parameter at a time (or a tightly coupled set only when a single-variable experiment is technically impossible, with that limitation stated). Preserve a baseline control.
3. For each configuration, collect at least **three distinct terminal real Kaggle runs** using comparable source windows and normal cadence. Increase the sample if variance or external conditions prevent a defensible comparison. Do not run repeated copies against the same source window merely to inflate N.
4. Compare per-run and aggregate source coverage, page/item throughput, unique originals, duplicate/skipped rate, checkpoint/cursor advancement, backlog delta, freshness, wall/API errors, provider attempts/quota errors, candidate-registry yield and resource/cost use where actually measured.
5. Check every candidate setting against coverage and error guardrails. No claimed improvement is accepted if it merely increases retries, duplicates, quota rejects, failed pages or unreviewable candidates.
6. For every adopted change, create a genuinely changed exact-SHA-pinned Notebook, use the official DevCoveer/Kaggle push route, follow the same operation to terminal, debug actual behavior inside Kaggle and independently read back same-run outputs/checkpoint. Retain before/after Notebook SHA, official operation/run IDs and all output hashes.
7. If evidence shows the existing defaults are already effective, return an evidence-backed NO_CHANGE instead of forcing a parameter edit.

## Required report

For every tested configuration record exact parameter name/value and source line/cell; Notebook SHA and kernel; unique Kaggle operation/run and inner run IDs; run timestamps and source-window comparability; per-run metric numerators/denominators and output/checkpoint hashes; observed effect and variability; regressions/confounders; adopted/rejected value and reason.

## Safety / non-goals

Respect configured VK/API rate limits, existing shared inference controller, zero-cost/provider policy and run cadence. Do not increase request intensity beyond existing authorization. No direct-key bypass, paid inference, VK writes, PostgreSQL/Dataset writes, secret reads, new queue, scheduler, service, DB, controller or CLI. UR-025 and all semantic exclusions remain unchanged. The Main component experiment is not final integrated product acceptance.

## Closure criteria

DONE only when every adopted setting has repeated real-run Kaggle evidence and same-run readback, metric definitions are validated, and no coverage/quality/safety guardrail regresses. NO_CHANGE is allowed only with a measured comparison showing current values are adequate. A code/Notebook change must be independently reviewed, specifically dispatched under existing Launcher rules, and accepted from exact Kaggle receipts; documentation or local tests alone are insufficient.
