# RKB-METRIC-003 — Owner-visible full-funnel health report

**Task ID:** `RKB-METRIC-003`  
**Problem Key:** `metrics.owner-visible.full-funnel-health-report`  
**Task type:** `NOTEBOOK_CODE / P0`  
**Status:** `DRAFT` — report scope and evidence are pinned; implementation belongs in the next value-bearing Main Notebook revision under the single-writer rule.  
**Role sponsor:** Global Driver; FQO reviews denominator/quality semantics.  
**Canonical repository:** `onedayonemasterpiece/rkb-comment`, default branch `main`.  
**Target:** Main Kaggle kernel `154177798`; use existing `run-receipt.json`, `triage-audit.json`, run history, outbox and checkpoint metadata.

## Owner-visible outcome

Every ordinary Main cycle emits:
- `pipeline-funnel.md`: a compact human-readable report owners can read without manually parsing large JSON files;
- `pipeline-funnel.json`: the complete machine-readable stage record with denominators, deltas, per-model breakdowns and raw-evidence references.

Both artifacts must identify the exact inner run ID, source Notebook SHA/commit, and same-run receipt/audit hashes. They are additional views of the existing run data, not a second metrics store.

## Why this task exists — exact Main /62 evidence

Main kernel `zigomaro/rkb-vk-comments-monitor/62` reached provider status `KernelWorkerStatus.COMPLETE`, but its inner result is mixed and demonstrates why owners need a stage-by-stage report rather than a single COMPLETE badge.

- Inner run: `rkb-vk-monitor-20270101T201045Z`.
- Notebook SHA-256: `c5b93ab9cf8c09ffa4104a61f0ee80be5a451ec847b4fea8ba2e3ec8ac4772b5`.
- `run-receipt.json`: 29,505 bytes; SHA-256 `5afa4c0e8d492c29b8ea5c2e45e6c9042f9678c0f915983a64b59a2adcaa7e91`.
- `triage-audit.json`: 143,747 bytes; SHA-256 `a6a78f27dd006c5bb10a09af887e45d911529e2fbbe0c3efa21b96fec01f18a7`.
- Main log SHA-256: `bd796e87654fad3afafc19c5f91c513a76b53ac24894ab30439badcd0174693a`.

Existing raw metrics already cover much of the early funnel:
- Configured guide registry: 209 entries (110 communities, 99 profiles).
- Included monitored roster: communities 137→139 (+2), profiles 103→103 (0).
- Crawler seen-source pool: communities 143→143 (0), profiles 526→526 (0); `new_sources_discovered=0`, `crawler_communities_added=0`, `crawler_profiles_added=0`.
- Discovery/source triage: 1 discovery page, 20 source samples, 95 sample posts fetched; 2 community decisions include, 15 review, 3 exclude; 7 community and 13 profile sample attempts.
- Monitored walls: 28 sources scanned (14 communities + 14 profiles), 28 wall pages, 2,513 wall items fetched, 38 skipped, 28 new posts seen.
- Primary prefilter: 28 passed, 0 excluded.
- OpenCode physical usage: 49 model attempts — 8 `inference_ok`, 1 `provider_free_limit`, 40 `inference_error`; 21 source-triage requests and 28 post-triage requests. The eight successful calls were source-level, not successful post screening.
- Post-level outcome: 28 attempted/assessed; 28 audit rows were `review`; RKB screening was `unavailable` for 28, with 0 queries planned, 0 searches and 0 native model-originated RKB tool calls.
- A separate diagnostic PG batch did 3 CLI queries and returned 9 evidence rows, but its result was `partial` (`bounded_candidate_fusion_unverified`). It is not a native same-turn model tool call.
- Shortlist saved: 0; candidate rows enqueued: 0. No POST→COMMENT-DRAFT or VK publication stage was implemented in this run.

Two current reconciliation hazards must be visible and fixed or explicitly explained by the implementation:
1. `opencode_excluded=28` coexists with `opencode_decision_excluded=0` and audit `post_decision_counts={review:28}`. The report must not mislabel unavailable/review rows as explicit model excludes.
2. `candidate_queue_pending_before=50`, `candidate_queue_pending_after=50`, while `candidate_queue_pending_after_claim=67`. Reconcile the different snapshot/claim semantics from raw evidence; do not flatten them into one queue delta.

The cycle-level status was `complete`, while `rkb_native_tool_integration_status=failed` because the offline attribution test could not find Node.js; the same test bundle's live Dataset CLI-result test passed. The PG batch itself remained partial. The report must display stage status independently of the outer Kaggle terminal status.

## Required funnel schema

1. **Configured/discovered sources:** configured communities/profiles; discovery pages and relation coverage; unique discovered IDs; discovery errors/blocked pages.
2. **Crawler/source triage:** sampled communities/profiles, posts fetched, model attempts/results by source type, include/review/exclude/blocked/error, source identities accepted/promoted, pending/review backlog before/after.
3. **Monitored roster:** included community/profile counts before/after, absolute delta and relative delta; make clear whether a source was newly discovered, newly accepted, newly promoted or already known.
4. **Wall acquisition:** sources selected/scanned/blocked, wall pages, raw items fetched/skipped, unique native originals newly seen, duplicate/rechecked/retry/pending fetched/deferred/missing, original-body/permalink availability.
5. **Primary prefilter:** inputs, pass, safe exclusion, uncertain pass-through, error and explicit exclusion reason; preserve logical post denominator.
6. **Inference:** logical posts/sources selected, physical generations, successful responses, invalid/parse errors, provider errors/timeouts, quota/admission denials, retries/follow-ups; group by provider, exact model ID, variant and task type. Separate model assessment from transport availability.
7. **RKB evidence:** planned queries, actual CLI invocations, native function calls, tool-call IDs, correlated CLI invocation IDs, result/completeness status, passages, source IDs, book/document IDs, printed pages and provenance. Distinguish model-originated tool calls from background diagnostic batches.
8. **Screening/shortlist:** keep/review/exclude/abstain/unavailable, high-confidence gate pass/reject, candidate insert/update/dedup, shortlist count, candidate queue before/after/claimed and reconciled deltas.
9. **Draft/pair:** once implemented, eligible positives, draft attempts/success/abstention/error, grounded draft pairs persisted, idempotency/dedup and RKB attribution.
10. **Publication:** once implemented and go-live is enabled, publication attempts, confirmed writes, actual VK comment IDs, verified URLs, duplicate suppression, uncertain outcomes and reconciled writes. Before go-live, show the stage as gated/disabled, not as a successful zero-output stage.

Every stage must carry `input_count`, `output_count`, relevant reason buckets, denominator, `status` and a source-evidence reference. Use explicit values such as `not_implemented`, `not_reached`, `unavailable`, `partial`, `failed` and `unknown`; do not turn missing data into zero.

## Trend and balance

Use existing run-history rows/metrics to compare the current run with the previous completed run and a bounded rolling window (for example the most recent 10 completed runs or 24 hours, whichever is supported by existing rows). Show:
- absolute and percentage deltas for configured/monitored/crawler communities and profiles;
- new originals and posts processed;
- prefilter pass-through and safe exclusions;
- per-model attempts/successes/errors/unavailable/quotas;
- same-turn RKB evidence rate and source/page provenance coverage;
- shortlist, draft and publication output when those stages exist.

When the history window is unavailable or too small, label the trend `unknown` and state the actual sample size. Do not invent target values, force source growth in each cycle, or call a system healthy merely because the outer run completed. Make imbalance visible (for example, crawler work without roster promotion, post acquisition without successful post inference, inference without RKB evidence, or shortlist without drafts).

## Acceptance criteria

- Both report files are emitted on every ordinary Main run and can be fetched through the existing official Kaggle output path.
- Totals and deltas reconcile to same-run raw receipt/audit/outbox/checkpoint evidence; the /62 mismatch examples above have explicit tested semantics and cannot be silently misclassified.
- Communities and profiles are separately counted at every source stage, with before/after roster totals and growth deltas.
- Posts, logical model decisions, physical model requests, RKB native calls, diagnostic PG batches, candidates, drafts and published comments remain distinct grains.
- Provider/model/task/variant stats preserve exact IDs and separate provider errors, parse errors, quota denials, review, abstention and actual negatives.
- Full future stages appear in the report as implemented only after their producing code exists; no synthetic draft/publication metrics.
- A focused offline regression covers metric derivations, stage statuses, denominator reconciliation and rolling trend semantics.
- One changed Main Notebook revision is pushed and the exact same-run report, receipt and audit are read back; no unchanged repeat-only Kaggle run.
- No new DB table, queue, service, controller, limiter or dashboard infrastructure; no VK writes before the one-time go-live gate; PostgreSQL remains read-only.

## Non-goals

Do not change UR-025, source discovery quotas, wall limits, inference routing, provider/controller policy or the owner acceptance contract in this task. Do not reopen METRIC-001/002 without a newly demonstrated field-level defect. Do not create a new metrics database or a separate dashboard service. This task turns existing product output into an auditable owner-facing view and fills only fields demonstrably needed to make the view truthful.

## Dependencies and next action

Reuse existing Main metrics and accepted metric semantics from METRIC-001/002. Coordinate the single Main Notebook writer. The next executor should first test the report builder against the /62 receipt/audit fixtures, then integrate the smallest report-generation delta into the current Main Notebook, run focused regression, and attach it to the next justified changed Kaggle revision/run.
