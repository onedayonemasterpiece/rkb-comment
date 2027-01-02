## OWNER CORRECTION — 2027-01-02 — withdraw repository CI workflow attempt

The instruction below to add `.github/workflows/rkb-metric003-funnel.yml` is withdrawn. Do not create or edit workflow files, do not modify PR #28 or its branch, and do not stage or commit a CI change. The evidence now verified through standard GitHub tools is: `main.protected=false`; classic required-status enforcement is off with no contexts/checks; repository rulesets are empty; PR #28 head `c9c1c47eec346222121f1be764dcca1003aea22b` has no combined statuses and no Actions workflow runs; neither current main nor the PR base contains `.github/workflows`. The branch-protection detail endpoint is not exposed to this integration, but the branch metadata and ruleset results do not show a native required-check rule.

The earlier `checks_missing` result has not been traced to a native GitHub merge-policy requirement. Do not satisfy an unverified gate by introducing repository automation. Keep PR #28 unchanged and use the standard GitHub PR/status/merge APIs for any subsequent, separately authorised integration decision. This task remains about the owner-visible report and its existing acceptance; no CI implementation is part of it.

The task child `d56538a6-aca3-4a25-ba3f-94eccf2ddbe0` was already delivered and started before this correction. Preserve its staged handoff; make no source change, report the correction and exact current workspace state, and finish the window as no-change/withdrawn CI attempt. Do not launch a replacement attempt.

---

## CURRENT OVERRIDE — 2027-01-02T15:05Z — missing check-run is an in-scope CI implementation, not an owner wait

**Selection:** Class A — IMPLEMENT NOW. The report implementation and distinguishing offline test are already complete in the preserved PR candidate; the only current code/merge gate is the absence of a real check-run. This window establishes a minimal repository-owned producer for that check instead of waiting for an owner to supply a check manually.

**Exact current evidence**
- Canonical `main`: `88dd5de336339692fd4c19c7333e9322e7dea8c8`.
- Existing PR #28 remains open on `chatgpt/rkb-metric003-owner-funnel-d7f4b84`, exact head `c9c1c47eec346222121f1be764dcca1003aea22b`; its only product paths are the Notebook caller and the focused regression.
- Fresh `get_commit_combined_status` on that head returned `statuses=[]`; `fetch_commit_workflow_runs(event="push")` returned `workflow_runs=[]`. The current `.github/workflows` path returns 404. The `main` branch metadata is `protected=false`, with classic required statuses disabled and no configured contexts. The earlier exact normal merge attempt was denied `checks_missing`; do not fabricate a status or bypass the guard.
- The exact focused test on the existing PR head already passed: `pytest -q tests/test_rkb_pipeline_funnel_report.py` — 2 passed / 0.38s. The test and helper imports use only the Python standard library plus pytest; no project install or secrets are needed.

**Minimal implementation scope for this continuation**
- Add only `.github/workflows/rkb-metric003-funnel.yml` to the existing task-owned feature branch. Trigger on pushes to `chatgpt/**` and pull requests targeting `main`; grant only `contents: read`; use GitHub-hosted Ubuntu, Python 3.13, install pytest, and run exactly `python -m pytest -q tests/test_rkb_pipeline_funnel_report.py`.
- Keep the existing Notebook and test patch unchanged. Reuse PR #28 and update its branch with a new commit so the workflow's push-triggered run emits a real check on the new exact head. Preserve the old handoff `src_121d887ecd0dcb3d89c28361`; create a new attempt-keyed Source Handoff using stable task ID `RKB-METRIC-003` and a unique workspace key. The previous patch is worth carrying forward; do not enter or rewrite the predecessor workspace.
- Line budget: at most 24 new workflow lines; zero additional production Notebook lines; zero test-file changes.
- Distinguishing acceptance: on the exact updated PR #28 head, a real GitHub Actions push run completes successfully with the named funnel regression check and the focused pytest command passes. Then re-read exact PR head/checks and use the normal guarded merge only if GitHub permits it. If Actions is disabled or the real check cannot run, preserve the exact provider/API denial and do not bypass the merge guard.

**Explicit non-goals:** no changes to report logic, Notebook cells, helper, existing test or metrics semantics; no Kaggle push/run, provider calls, DB/Dataset/SQLite/SQL, VK action, secrets, branch-protection change, fake status, merge bypass, deployment, additional workflows, full-suite expansion, queues, controllers, retries, timers, polling or new recovery machinery. Do not enter FIOO-020's physical workspace or handoff. Runtime same-run report/receipt/audit/checkpoint readback remains outstanding after code integration.

**Devserver-simplicity pre-PR self-check**
| added element | concrete failure it handles (observed) | existing mechanism checked and why it is not enough | kept / deleted |
|---|---|---|---|
| One push/PR workflow running the exact funnel regression | PR #28 head has zero check-runs, zero combined statuses and zero workflow runs; the normal merge guard returned `checks_missing` | `.github/workflows` does not exist; a local pytest pass validates code but cannot publish a GitHub check-run | Keep this one read-only, least-privilege regression workflow; add no other automation |

Report the exact workflow diff/commit, the exact new PR head, run and check-run IDs/status, exact pytest result, whether PR #28 merged, and the post-merge main SHA. The owner-visible result is the actual green check attached to the report PR, not a local test claim.

---
CURRENT EXECUTION — 2027-01-02 — Notebook integration implemented; final exact-head tests pass; PR #28 awaiting CI

- Canonical `main` at latest lifecycle evidence read: `2a2fcdbc586082d387a05a1a32ef6971403fbdb9`. The current `main` advanced beyond the feature base only in documentation; its latest intervening commit added the independent task-dispatcher incident record. No overlap with this task's Notebook/test diff was observed.
- Launcher child job `e37c4ce3-fc55-4b1e-9267-7a0f6fd1ab18`. Initial supplied handoff `src_3e5e7af29a7484acbdf07fec` was preserved unmodified. Final task-owned handoff: `src_121d887ecd0dcb3d89c28361`, base `d7f4b843a9a0fa73953bc61e16e00947c3010d20`; branch `chatgpt/rkb-metric003-owner-funnel-d7f4b84`; exact candidate HEAD `c9c1c47eec346222121f1be764dcca1003aea22b`.
- Changed paths only: `notebooks/main/rkb-vk-comments-monitor.ipynb` and `tests/test_rkb_pipeline_funnel_report.py`. The Notebook cell-4 materializer pins/embeds the exact existing helper blob `scripts/production/rkb_pipeline_funnel.py` (`81f057cfd3e9e5bad2b94b42893e42a0231001a7`). Main cell 7 reads back the same-run receipt, audit, outbox and checkpoint, checks run identity, supplies existing terminal run-history metrics, and emits `pipeline-funnel.md` and `pipeline-funnel.json` into the run output directory. Runtime notebook Git commit remains explicitly unknown; executed code-cell SHA-256 and embedded monitor-module commit are separately identified.
- Existing /62 fixture regression was not changed.
- Ordering correction: final review found that the existing run-summary print referenced the funnel artifact paths before they were assigned. The report block was moved ahead of that summary print, and the same integration assertion now fails if this ordering regresses. The single new integration assertion verifies the exact helper source/pin mapping, Main cell caller, and that artifact-path assignments precede the summary print. On exact candidate HEAD: `pytest -q tests/test_rkb_pipeline_funnel_report.py` → `2 passed in 0.38s`, exit 0. Candidate worktree readback was clean after commit/test.
- PR #28: [RKB-METRIC-003](https://github.com/onedayonemasterpiece/rkb-comment/pull/28), exact head `c9c1c47eec346222121f1be764dcca1003aea22b`, state OPEN. Exactly two changed files. Current `main` was `2a2fcdbc586082d387a05a1a32ef6971403fbdb9` at latest read; its 11 intervening commits from the feature base affected only Worklog/registry/Handoff/review/incident/task-packet docs, with no Notebook/test/helper path conflict.
- Merge is BLOCKED by repository merge guard: no check-runs exist for this exact PR head (0 check-runs, 0 combined statuses, 0 PR workflow runs); `.github/workflows` directory returns 404; rulesets endpoint returned empty; branch-protection read returned 403 `Resource not accessible by integration`. The guard denied merge with `checks_missing`; no merge was performed and no status was fabricated. PR metadata last reported mergeable after GitHub recomputation, but the merge guard still requires a genuine check-run. Next action requires an authorized repository owner/admin to enable/dispatch a real check-run or resolve the CI requirement; then re-read checks and merge normally if permitted.
- No Kaggle/Main kernel push/run was started. No provider, database, Dataset, SQLite, SQL, VK or service operation occurred. Same-run output/receipt/audit/checkpoint readback remains later runtime acceptance, not claimed here. FIOO-020's physical worktree/handoff was never entered or modified.

CURRENT EXECUTION — 2027-01-02T14:02Z — METRIC-003 child started on separate Notebook branch

- Canonical main at this read: `2ca3e546ab47c0f5828408be5e7c736ed923c4a6`; registry dispatch/lifecycle receipt is in the current `IMPLEMENTATION_TASKS.md` row.
- Child job `e37c4ce3-fc55-4b1e-9267-7a0f6fd1ab18`, request `rkb-metric003-owner-funnel-20270102T1400Z-r1`, chat `6b3902d5-6cd4-83eb-8781-ffd5a547ca00`; model started `2027-01-02T13:59:59.088Z`.
- Child posted `[CHANGE START RKB-METRIC-003]` and confirms its independent task handoff `handoff:src_3e5e7af29a7484acbdf07fec`, clean, base `d2911bf08f11e11076dd4b4154fa3318d89a03bc`. It has confirmed fresh main `13c6aa7200f7ed4cc0b46abc963ab0c710fa38dd` is two docs-only commits ahead. Refresh only this handoff before editing.
- FIOO-020's work item `work_8588c74fb04618fcdfd2f696` remains untouched in its own physical checkout. METRIC-003 may make its own Notebook change on this independent branch; no same-path reservation transfers across checkouts. Merge conflicts are normal PR integration, with no separate integration task.
- This child must not start Kaggle/Main push/run; same-run report/receipt/audit readback remains final acceptance. No source/test write, test, PR or merge is reported yet.

---

## CURRENT CORRECTION — 2027-01-02T13:56Z — independent Notebook branch may proceed; no global path lock

This supersedes only the old `single Main Notebook writer` / `serialize behind FIOO-020` wording in this packet and registry. It does not take over, release or enter FIOO-020's physical work item.

- The pure report builder is already merged as RKB-METRIC-004 / PR #22 (`a1f5055fcdaafb8b1ea635ddad15d9cc33d77975`) with its focused regression. The parent report semantics and /62 discriminator are already specified in this packet; do not repeat that investigation.
- FIOO-020 work item `work_8588c74fb04618fcdfd2f696` remains active and reserves its physical workspace and two paths for that work item. That does not reserve the repository-relative Notebook path across independent branches. METRIC-003 may edit the same Notebook in its own task-keyed handoff/branch, run offline tests, and own its ordinary PR/merge. Do not enter or write FIOO-020's physical checkout or its handoff.
- Implement the smallest Notebook caller for the existing helper `scripts/production/rkb_pipeline_funnel.py`, materialized through the existing cell-4 `scripts.production.*` mechanism. Reuse its existing fixture/regression and add only the narrow integration assertion needed; do not add another metrics store or transport.
- Do not start a Kaggle/Main kernel push/run in this child. That is a shared live effect and remains separate from code-branch parallelism; the exact same-run report/receipt/audit output readback remains outstanding for later authorized runtime execution. This does not block the code/test/PR branch.
- Do not change filters, UR-025, provider routing, source quotas, OpenCode allocation, FIOO-020, database/SQLite/SQL/Dataset state or VK. No provider, Kaggle, DB, Dataset, SQLite, SQL, VK or service operation is required for the branch implementation.

---

# RKB-METRIC-003 — Owner-visible full-funnel health report

**Task ID:** `RKB-METRIC-003`  
**Problem Key:** `metrics.owner-visible.full-funnel-health-report`  
**Task type:** `NOTEBOOK_CODE / P0`  
**Status:** `DISPATCHED` — Launcher child `d56538a6-aca3-4a25-ba3f-94eccf2ddbe0` is queued (created `2027-01-02T15:17:00.355Z`, `execution=not_started`); request `rkb-metric003-ci-workflow-20270102T1505Z-r1-88dd5de`; exact task attempt/workspace is unchanged. The parent [TASK CLAIM] is now in active successor root Slack `1798903784.487369`; do not resend while queued. Focused source test had already passed 2/2 on PR #28 pre-workflow head; no new run/check/merge is yet claimed.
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

Reuse existing Main metrics and accepted metric semantics from METRIC-001/002 and the merged METRIC-004 helper. Use a fresh task-owned branch from current main; the Notebook path may be edited independently from FIOO-020's isolated physical workspace. First run the existing /62 fixture regression, then add the smallest Notebook source-pin/call delta and focused integration assertion. Do not access the FIOO-020 worktree or start a Kaggle/Main kernel operation in this child. Same-run output/receipt/audit readback remains required for final acceptance but does not gate source implementation, tests, PR or merge.


## 2027-01-01 — /62 source-level reconciliation of the two acceptance ambiguities

**Read-only evidence pins.** Canonical Main Notebook blob `fab21046c679345bd86962a189604cfa29ef8eca` (the same source used by Main /62); embedded `VK_MONITOR_SOURCE` was extracted from Notebook cell 1. Main /62 same-run receipt: `run_id=rkb-vk-monitor-20270101T201045Z`, status `complete`, 29,505 bytes, SHA-256 `5afa4c0e8d492c29b8ea5c2e45e6c9042f9678c0f915983a64b59a2adcaa7e91`. Same-run audit: 143,747 bytes, SHA-256 `a6a78f27dd006c5bb10a09af887e45d911529e2fbbe0c3efa21b96fec01f18a7`; 28 post rows, all `decision=review`, all carrying `reason=opencode_provider_unavailable`; no post-level `exclude` decisions. Receipt has `opencode_excluded=28`, `opencode_decision_excluded=0`, `candidate_queue_pending_before=50`, `candidate_queue_pending_after=50`, `candidate_queue_pending_after_claim=67`, `candidate_queue_claim_status=completed`, and `candidate_queue_claimed_in_run=0`.

**1. Decision denominator — do not render 28 as explicit exclusions.** In embedded `VK_MONITOR_SOURCE`, the post disposition branch at lines 2234–2238 increments `opencode_excluded` for the general `else` branch after keep/maybe handling. Within that branch it increments `opencode_decision_excluded` only when the actual decision equals `exclude`; a `keep` rejected by the high-confidence gate increments `high_confidence_gate_rejected` instead. Therefore `opencode_excluded` is a legacy non-promotion/disposition aggregate, not a model-negative denominator. The emitted audit's `summary.post_decision_counts` is the appropriate decision-level distribution. For /62, show 28 REVIEW / provider-unavailable, 0 explicit EXCLUDE, 0 KEEP, 0 MAYBE; retain the raw aggregate only under an explicitly non-negative label or explanatory annotation. Do not reinterpret transport/provider unavailability as a model judgment.

**2. Candidate queue — three different snapshots, not one delta.**
- `candidate_queue_pending_before` is read after `reconcile_noncompliant_pending_candidates()` and before source/wall work (embedded module lines 2322–2330).
- `candidate_queue_pending_after` is read after `enqueue_candidates(100)` and the run's candidate-list selection, at the end of `run_monitor_cycle`, before the separate Notebook claim cell (lines 2633–2650).
- The following Notebook cell then calls `claim_pending_candidates()`, calls `reserve_claim_for_preview()`, and only then records `candidate_queue_pending_after_claim` (cell 7 lines 4–20). In `claim_pending_candidates` (embedded module lines 1475–1561), expired `claimed` rows are first returned to `pending`, their claims marked expired, and noncompliant rows reconciled; only after that does the method select up to the configured batch limit and mark selected rows `claimed`. `reserve_claim_for_preview` (lines 1567–1630) validates the claim and persists preview effects; it does not change queue status.
- Consequently the post-claim pending snapshot can rise when expired leases are reclaimed, and can fall when a new eligible batch is claimed. It is not simply the number of items claimed. In /62, handoff status `completed` and `candidate_queue_claimed_in_run=0` show that this run reserved no candidates, while the pending count moved from 50 to 67. The source path explains why expiry reclamation can raise the later snapshot; however, this run's receipt does not emit expired-row counts/IDs, so the exact expiry denominator and per-row disposition remain UNKNOWN. Report all three raw snapshots with their phase definitions; do not describe +17 as 17 successful claims or infer a precise number of expired claims from the aggregate alone.

**Distinguishing offline regression for the report builder.** Using the exact /62 receipt/audit fixtures, assert that 28 audit `review` / `opencode_provider_unavailable` rows remain REVIEW and explicit EXCLUDE remains 0 despite `opencode_excluded=28`. Assert that the three queue counts (50, 50, 67) are emitted as phase-labelled snapshots, `candidate_queue_claimed_in_run=0` remains distinct, and the missing expired-row denominator is represented as unknown rather than derived from +17. The test should fail if either legacy aggregate is presented as an explicit negative or the after-claim snapshot is described as the current run's claim count.

**Ownership and effects.** Task window/job `2a8dec9f-9896-4185-acda-42a1898b85d8` made the task-specific read-only claim in the active root at Slack `1798836088.926689`. Global Driver's newer active MAIN-010 takeover is window/job `3464a602-c0be-4316-9390-aa6faffe2d98`, Slack `1798836028.540399`; it retains the exclusive Main Notebook/runtime scope. This window did not enter any handoff, edit Notebook/source/tests, invoke Kaggle/provider/DB/SQL/Dataset/VK, or read protected SQLite. No test was run and no report artifact/product acceptance is claimed. The next code integration remains with the authorized Main writer after its explicit release; the source-level evidence above closes the report-semantics discriminator and must not be re-investigated without a new receipt/source change.


## 2027-01-01 — independent supporting-code prerequisite

The exact /62 decision and queue-snapshot semantics above are resolved. Their next producer is now split into linked task `RKB-METRIC-004` (`metrics.owner-visible-funnel-report-builder`), `SUPPORTING_CODE / P0 / READY`, packet `docs/operations/tasks/RKB-METRIC-004-owner-visible-funnel-report-builder.md`.

METRIC-004 owns only the pure deterministic report builder under `scripts/production/`, its one offline regression and a safe /62 projection fixture. This is an independently testable prerequisite, not a second metrics service or persistent data path: Main cell 4 already materializes exact pinned `scripts.production.*` modules. METRIC-004 does not edit the Notebook or take the Main writer; it integrates its accepted helper into canonical `main` for the parent to pin and call.

METRIC-003 remains `DRAFT / NOTEBOOK_CODE / P0` and depends on METRIC-004's accepted merged helper and focused test. Its own acceptance is unchanged: one Main Notebook revision must call the helper, emit both same-run report artifacts, and pass exact same-run output readback. The active Main writer's runtime/accounting work remains a separate scope; do not enter its handoff or start another Main operation.

