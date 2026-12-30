# RKB-TUNE-001 — Controlled empirical tuning of existing monitor/crawler settings

**Task ID:** RKB-TUNE-001  
**Problem Key:** monitor.crawler.empirical-parameter-calibration  
**Normalized problem:** Existing settings should be adjusted only when real product runs show a measurable bottleneck or a clear parameter hypothesis; repeated launches of the unchanged old Notebook are not tuning.  
**Task type:** RUNTIME_DELIVERY  
**Priority:** P1  
**Status:** DRAFT — wait for RKB-METRIC-001's validated denominator contract and one concrete parameter hypothesis.  
**Role sponsor:** Global Driver; FQO reviews coverage/quality preservation.  
**Dependencies:** RKB-METRIC-001; a value-bearing accepted Notebook revision (e.g. RKB-METRIC-002 or another mature feature integration); exact current parameter/source pins. Final promotion remains subject to INT-001's one-runtime decision.

## Outcome

Improve a specific measured operating constraint (e.g. crawl freshness, unique post throughput, profile/community coverage, backlog drain or failure recovery) by changing an existing parameter, without weakening coverage, evidence quality, rate limits or safety.

This is not a generic “run the old Notebook several times” task.

## Entry contract

Before any treatment/control run, record:
- a quantified bottleneck/hypothesis and the metric definition/denominator from METRIC-001;
- exact source cell/parameter and current value;
- proposed value and technical rationale based on current implementation;
- primary success metric, guardrails, comparable source/time window, expected confounders and explicit stop/reject criterion;
- why an unchanged control observation is necessary and what it will be compared against.

Only parameters that actually exist in the pinned Notebook may be tuned: sampling caps, wall page/batch size, crawl lookback/cadence, per-cycle work budget, concurrency, timeout, retry/backoff or checkpoint batch size. Do not invent settings or tune semantic screening thresholds, UR-025, provider selection, shared-controller quotas or safety boundaries.

## Experimental method

1. Start from an accepted value-bearing Notebook revision; never tune against an unpinned or stale source.
2. Change one parameter at a time unless technically inseparable. Each treatment run uses a genuinely changed exact-SHA Notebook and official Kaggle execution.
3. Use a matched unchanged control only when needed to distinguish a parameter effect from source/time variance. It is part of the same experiment, not a standalone deliverable.
4. Select the number of comparable observations based on the hypothesis, observed variance and available independent source/time windows. Do not impose an arbitrary universal run count or repeat identical work to inflate N.
5. Compare the chosen primary metric and all guardrails: profile/community coverage, pages and unique originals, duplicates/skips, cursor/checkpoint movement, freshness, backlog, API/provider failures, quotas, candidate quality and resource/cost use where measured.
6. Every execution appends the same stage metrics to the cumulative evidence set. For changes, push the genuinely changed Notebook, observe the exact operation to terminal, debug actual behavior inside Kaggle and independently read back same-run outputs/checkpoint.
7. Reject or roll back settings that improve raw volume only by increasing retries, duplicates, quota rejects, failed pages or low-quality candidates. Evidence-backed NO_CHANGE is acceptable.

## Closure

DONE only when the named operational hypothesis is resolved by comparable real Kaggle evidence, the adopted value (or NO_CHANGE) respects all guardrails, and exact before/after source/Notebook hashes plus operation/run/output receipts are independently read back. No run without an explicit comparison question.
