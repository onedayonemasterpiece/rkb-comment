# RKB-RUN-001 — Real monitor/crawler execution series and operational baseline

**Task ID:** RKB-RUN-001  
**Problem Key:** monitor.real-run-series.and-crawler-baseline  
**Normalized problem:** Fresh repeated runtime observations are missing, so crawler throughput, source coverage, error rates, candidate yield and operating limits are discussed from stale single-run evidence rather than measured workloads.  
**Task type:** INVESTIGATION  
**Priority:** P0  
**Status:** IN_PROGRESS — official Kaggle kernel version 38 has been accepted and is currently RUNNING; observe that exact version to terminal and read back its same-run outputs/checkpoint before any subsequent run.  
**Role sponsor:** Global Driver  
**Target:** existing Main monitor/crawler kernel `zigomaro/rkb-vk-comments-monitor`, kernel ID `154177798`, project `rkb-comment`, profile `zigomaro`. This is a component-measurement target only, not a decision that Main is the final integrated production runtime.  
**Last known source reference:** Main v37 Notebook SHA-256 `cc9b8d00e174528c46b0a880bee7ed18dcad01dff04ecd42dae30f12ec2d4e95`; last known inner run `rkb-vk-monitor-20261227T163630Z`. Re-read current kernel/version/source before acting; do not assume v37 is still deployed.

## Owner-visible outcome

Produce a trustworthy multi-run empirical baseline for the existing VK monitor/crawler. Replace one-run anecdotes and status-only checks with raw, independently readable Kaggle execution receipts and comparable per-cycle measurements. The result states what the monitor actually polls, fetches, advances, skips, retains, screens, fails on and how its backlog changes.

This measures the existing component. It does not claim that Main is the final one-runtime product or that its currently missing Dataset/CLI integration is accepted.

## Immediate execution rule

1. Read the current Main kernel operation state and exact deployed Notebook/version/source metadata through the approved DevCoveer/Kaggle route. Verify `project="rkb-comment"`, `cwd="/home/dev/projects/rkb-comment"`, profile `zigomaro`, kernel ID and exact active operation before doing anything.
2. If a run is active or its outcome is uncertain, observe that exact operation to terminal; do not create a duplicate run on the same kernel.
3. Otherwise start a **fresh real diagnostic execution** of the existing monitor using the official Kaggle/DevCoveer path. An unchanged Notebook SHA is permitted for this explicitly diagnostic run: it measures current runtime behavior, not an implementation change, code-fix proof or final product acceptance. A status read, stale output replay, local fixture or no-op build is not a run.
4. Continue in later recurring windows until at least **10 distinct terminal Kaggle run/operation IDs** have been captured across at least **three separate operational windows**. Respect existing monitor cadence, VK/API rate limits, configured zero-cost/shared-controller policy and budgets. Do not hammer the source or repeat the same input window merely to inflate the sample. Keep partial runs and classify them.
5. The first run should be executed in the next eligible window. A Launcher child is not required for this read-only `INVESTIGATION`; the recurring window must perform/reconcile the actual run, not dispatch another planning task.

## Per-run evidence contract

For every distinct run, retain:
- local and UTC start/end timestamps; kernel ID; official Kaggle operation/run/version identifiers as actually returned; inner run ID; terminal state and partial/error status;
- exact Notebook SHA-256, metadata/source SHA, embedded source commit and Dataset identity if attached; state clearly when a component run has no Dataset/CLI integration;
- output names, byte counts and SHA-256; log/traceback artifacts; exact independent readback operation and whether it returned same-run outputs/checkpoint;
- monitor/source discovery: profiles and communities separately; polls/attempts/completions/acquisition errors; source counts before/after; cursor/checkpoint before/after;
- wall collection: pages requested/returned, wall items received, new/duplicate/skipped items, pagination/partial errors;
- sampling: profile/community samples attempted/completed, sampling cap actually applied, unique original posts acquired;
- source triage and post screening separately: logical items, physical model generations, retries/follow-up turns, successes, quota rejections, malformed/timeout/error categories and unknowns;
- RKB screening separately: logical requests planned, actual shared CLI invocations, successes/zero results, result-incomplete flag, unbound/unavailable reasons; planned is never actual;
- candidate registry: eligible positives inserted, updated, deduplicated and retained; negative/uncertain decisions remain in audit, not the positive registry;
- comments: before VK-002 is accepted, report NOT ENABLED/NOT RUN rather than a synthetic zero; after it is accepted, count only positive-screen posts submitted for comment reads, requests/pages/items and completeness/errors;
- per-stage durations where the runtime emits start/end evidence; output freshness and checkpoint continuity.

Logical post/source decisions must never be conflated with physical model requests, retries, tool turns, CLI calls, pages or wall items. Distinguish source-acquisition errors from source-triage errors, and a post-screening quota failure from crawler failure.

## Required run summary

After each run, append an evidence row to the existing append-only Worklog and link the exact receipt in the registry/task packet. After the series, report for each metric its denominator, valid sample count, missing/partial count, min/median/p90/max where meaningful, observed trend and confidence limitation. Separate actual facts, hypotheses and UNKNOWNs.

Do not create a new metrics database, queue, scheduler, telemetry service or dashboard. Use existing Kaggle outputs, logs, SQLite/checkpoint and the Worklog.

## Existing historical baseline — comparison only

Main v37's 2026-12-27 inner run `rkb-vk-monitor-20261227T163630Z` recorded 28 monitored wall pages, 2,512 wall items, 37 skipped, 90 sampled posts (60 profile + 30 community), 19 source-triage attempts, one separate community acquisition error (7 attempted / 6 completed), 8 logical post `provider_free_limit` errors among 48 physical model attempts (39 success / 9 quota rejections), 20 RKB searches planned / 0 actual, and candidate queue 50→54. This is a single stale run, not a stable baseline and not evidence that counters are complete.

## Safety and non-goals

- Read-only VK use only; no posts, comments, replies, likes or other VK writes.
- PostgreSQL/Dataset/SQL writes = 0; raw secrets exposed = 0.
- Do not bypass the existing shared controller or configured zero-cost inference policy. Do not trigger paid inference to fill a sample.
- No changes to UR-025, screening thresholds, sampling caps, retry policy or Notebook source in this investigation.
- No local-only fixture, model mock or status-only COMPLETE counts as a real run.
- Do not read comment threads in this task. That is downstream work gated by a positive candidate and VK-002.
- Do not treat this Main component series as final integrated product acceptance.

## Closure criteria

DONE only after at least 10 distinct terminal real Kaggle run/operation IDs across three or more operational windows have exact same-run output/checkpoint readbacks and the per-run evidence contract is complete enough to compare the monitor/crawler's actual throughput, source coverage, freshness, backlog and failure classes. If external capability or policy prevents a qualifying run, preserve the exact error/operation and next executable action; do not close as a successful baseline. Incomplete instrumentation remains explicitly incomplete and feeds METRIC-001.

## Next action

Read the exact current Main operation/source state, then execute or observe the first fresh official Kaggle diagnostic run in kernel `154177798`. Do not spend the window merely re-reading the old v37 receipt.


## Window observation — 2026-12-30 — version 38 RUNNING; output readback pending

- **Observation timestamp (UTC):** 2026-12-30T11:03:06.680Z.
- **Current recurring task window:** Launcher goal job `967df981-3747-45d4-a272-d40d0c372ec6`; task claim in the canonical Slack thread at `1798628370.736049`. Prior RUN-001 window/job `cc66f8ef-e912-4006-9fbe-ce077fcbc276` and earlier task claim `1798627982.048219` are retained as history; this does not create a child task or transfer another role.
- **Exact external operation:** kernel `zigomaro/rkb-vk-comments-monitor`, ID `154177798`, pushed version `38`. Official `kaggle kernels status zigomaro/rkb-vk-comments-monitor/38` returned `KernelWorkerStatus.RUNNING` with exit code 0 and `timed_out=false` on repeated reads. Route receipt: project `rkb-comment`, profile/user `zigomaro`, executable `/home/dev/.local/bin/kaggle`, cwd `/home/dev/projects/rkb-comment`. No separate operation UUID was returned; the exact version reference is retained. The observation was posted to Slack at `1798628489.211989`.
- **Source refresh discriminator:** `kernels pull zigomaro/rkb-vk-comments-monitor/38 -p /tmp/rkb-run001-v38-readback-967df981 -m` exited 1 with exact stderr `[Errno 122] Disk quota exceeded`. CLI help confirmed the version-qualified pull syntax and `-p` / `-m` options. Do not blindly repeat this download against unchanged local storage conditions. Last recorded Notebook SHA-256 `cc9b8d00e174528c46b0a880bee7ed18dcad01dff04ecd42dae30f12ec2d4e95` and metadata SHA-256 `79a4104f2189ebebd902f9acf3a1e77b352c5017a29c550386a176da581818ea` remain the previous Handoff's references, not a fresh source readback in this window.
- **Acceptance boundary:** version 38 is still active, not terminal. No inner run ID, terminal state, same-run output list/hash, checkpoint bytes/hash or independent output readback is available yet. Count qualifying terminal runs from version 38 as **0** until terminal and readback. No duplicate push/run, Notebook edit, VK operation, provider request, DB/Dataset write, credential/controller change, PR merge or deployment occurred.
- **Immediate next action:** continue observing only exact version `/38`. When it becomes terminal, obtain the same-run output/log/checkpoint artifacts and independently read back their bytes/hashes before counting this run. Preserve prior push and Launcher IDs; do not start a new run while version 38 is active or outcome is uncertain.