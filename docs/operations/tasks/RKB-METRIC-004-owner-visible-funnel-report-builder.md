# RKB-METRIC-004 — Build the pure owner-visible funnel report renderer

**Task ID:** `RKB-METRIC-004`  
**Problem Key:** `metrics.owner-visible-funnel-report-builder`  
**Task type:** `SUPPORTING_CODE / P0`  
**Priority:** P0  
**Status:** READY  
**Role sponsor:** Global Driver; FQO denominator review.  
**Parent consumer:** `RKB-METRIC-003` — `metrics.owner-visible.full-funnel-health-report`.  
**Canonical repository:** `onedayonemasterpiece/rkb-comment`, default branch `main`.  
**DevCoveer project:** `rkb-comment`, canonical checkout `/home/dev/projects/rkb-comment`.

## User-visible outcome and why this prerequisite exists

Every ordinary Main cycle must emit a concise owner-readable `pipeline-funnel.md` and machine-readable `pipeline-funnel.json` correlated to the same run receipt, triage audit and existing history. This supporting task supplies the deterministic report derivation/rendering code that the parent `RKB-METRIC-003` Notebook integration will call. This task alone does not claim that the report is live or emitted by Main.

Main /62 demonstrates why the report must derive decisions and queue stages from evidence rather than relabel raw counters:

- Inner run `rkb-vk-monitor-20270101T201045Z`, outer receipt status `complete`.
- Main Notebook source blob `fab21046c679345bd86962a189604cfa29ef8eca`.
- Receipt: 29,505 B, SHA-256 `5afa4c0e8d492c29b8ea5c2e45e6c9042f9678c0f915983a64b59a2adcaa7e91`.
- Triage audit: 143,747 B, SHA-256 `a6a78f27dd006c5bb10a09af887e45d911529e2fbbe0c3efa21b96fec01f18a7`.
- Audit contains 28 post rows, all `review / opencode_provider_unavailable`; no post-level explicit `exclude`.
- Receipt contains `opencode_excluded=28`, `opencode_decision_excluded=0`; therefore the former is a legacy non-promotion/disposition aggregate, not a model-negative count.
- Queue snapshots are `candidate_queue_pending_before=50`, `candidate_queue_pending_after=50`, and `candidate_queue_pending_after_claim=67`; `candidate_queue_claimed_in_run=0`, claim status `completed`. The snapshots are read at different phases. The exact expired-row denominator is absent and must remain UNKNOWN.

The root is a missing report producer plus existing counters with different grains/phase semantics. There is no existing `pipeline-funnel` renderer or regression in `main`. The existing Main materialization/import mechanism in Notebook cell 4 already pins and imports modules under `scripts.production.*`; reuse that existing path later rather than inventing a package transport, service or store.

## Exact scope and targets

Only these new files are owned by this task:

1. `scripts/production/rkb_pipeline_funnel.py` — pure deterministic derivation and Markdown rendering.
2. `tests/test_rkb_pipeline_funnel_report.py` — one focused distinguishing regression.
3. `tests/fixtures/rkb_main_v62_pipeline_funnel.json` — minimal safe projection of the exact /62 receipt/audit facts above, with source run ID, source Notebook blob, raw artifact byte counts and SHA-256 values. This is a projection fixture, not a copy of the complete raw receipt/audit; do not fabricate post identities or source records.

No existing file is in this task's write scope. In particular, do not edit the Main Notebook or any existing provider/adapter/monitor source file.

## Implementation contract

Implement a pure Python helper module with a small public API, suitable for import from the existing `scripts.production` namespace:

- `build_pipeline_funnel_report(receipt, audit, history_rows=(), outbox=None, checkpoint_metadata=None)` returns a JSON-serializable report object.
- `render_pipeline_funnel_markdown(report)` returns the owner-readable Markdown string for that same report object.

The functions must not read files, open SQLite/PostgreSQL, call Kaggle, perform network/provider calls, write outputs, mutate input mappings, create persistent state, or depend on the notebook global namespace. The eventual Notebook caller owns file I/O and passes already-read same-run evidence into these functions.

Use the current canonical Main Notebook and embedded source on `main` to map actual existing metric keys; do not guess key names or turn missing fields into zero. Keep logical posts, physical model requests, source-triage decisions, native RKB calls, diagnostic PG batches, candidates, drafts and publications as separate grains. Communities and profiles remain separate. Every stage must include explicit input/output counts where evidenced, denominator, reason buckets, status and source-evidence references. Use explicit `not_implemented`, `not_reached`, `unavailable`, `partial`, `failed` and `unknown` semantics rather than synthetic zeros.

The report must cover these ten existing/product stages from the parent task contract: configured/discovered sources; crawler/source triage; monitored roster; wall acquisition; primary prefilter; inference by provider/exact model ID/variant/task type; model-originated RKB calls and returned provenance; screening/shortlist/candidate persistence; POST→COMMENT-DRAFT pairs; VK publication. Derive trends only from supplied existing run-history rows. When the history window is missing or too small, emit trend status `unknown` and its actual sample size; do not add a history store or target values. Draft and publication stages must be `not_implemented` or `not_reached` until their producing code exists.

Required /62 regression semantics:

- 28 audit `review / opencode_provider_unavailable` rows remain REVIEW; explicit decision EXCLUDE is 0 even though legacy `opencode_excluded=28`.
- Preserve the raw legacy aggregate only under a clearly named non-promotion/disposition field with its actual grain; it must never be labelled a negative decision count.
- Render all three pending snapshots as phase-labelled values: after reconciliation/before monitor work (50), after enqueue/end-of-cycle before separate claim cell (50), and after claim/reconciliation in the separate cell (67).
- Preserve `candidate_queue_claimed_in_run=0` separately. The expired-claim row denominator/identities are UNKNOWN; never derive 17 expired rows or 17 successful claims from the aggregate delta.
- Outer cycle status `complete`, native integration test `failed` (missing Node.js in Kaggle), and diagnostic PG batch `partial` are independent stage outcomes, not one overall healthy state.

## Distinguishing regression

One offline test, run as:

```bash
pytest -q tests/test_rkb_pipeline_funnel_report.py
```

The test must use the source-pinned safe /62 projection and fail before the helper exists. It must assert the review-versus-explicit-exclude semantics, the three correctly labelled queue snapshots, the zero claimed-in-run value, the UNKNOWN expired-row denominator, and that absent history/future stages are not rendered as measured zero/success. No provider, Kaggle, database or VK call is permitted in the test.

## Line budget and simplicity constraints

- Production helper: maximum **180 added lines**.
- Regression: maximum **180 added lines** (fixture lines are not counted).
- Prefer a compact mapping over a new abstraction hierarchy. If accurate coverage cannot fit this budget, report the exact missing requirement and line deficit; do not silently exceed it.
- Do not add state, flags, modes, retries, polling, timers, watchdogs, gates, queues, transports, controllers, stores, services, dependencies, dashboards or recovery paths. The observed failure is absent reporting/ambiguous aggregation; a pure deterministic transformation is sufficient.

## Explicit non-goals

No Main Notebook edit/materialization pin/caller integration in this task; that is owned by parent `RKB-METRIC-003` after the active Main writer's release. No Kaggle push/run/output retrieval, provider spend, model inference, OpenCode/Google requests, VK posts/comments/replies/reactions/deletes, SQL, SQLite, PostgreSQL, DB or Dataset reads/writes, secret/credential/config reads, source quota/filter/routing changes, changes to UR-025, or sibling-repository changes. Do not enter, read, edit, revert, commit, push or clean any other task's saved selector/handoff, especially protected `handoff:src_4a835f967bbf83bd39ce0435`.

## Ownership and integration

This task owns only its three new paths in an isolated clean `rkb-comment` handoff based on the exact current `main`. Verify current task-specific ownership in the canonical Slack root before editing; do not touch Main Notebook/runtime scope. Use the existing repository test environment and normal branch/PR policy. The executor owns acceptance and integration of these exact files into canonical `main`; after merge/commit, record the merge SHA and run the focused test against the merged `main`. Do not wait for unrelated Main runtime completion to integrate this independently useful helper.

The parent `RKB-METRIC-003` consumes the exact helper blob and its regression evidence. Its Main integration remains one changed Notebook revision and same-run output readback. This task does not accept METRIC-003 or final `RKB-PROD-001`.

## Required implementation prompt and PR self-check

Before planning or writing code, read and obey:

https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md

The development executor prompt must repeat that exact link, the user-visible result, observed /62 failure/evidence, root cause, line budgets, the single distinguishing test, and the explicit non-goals above. Include this self-check table in the PR description, one row per added element:

| added element | concrete failure it handles (observed) | existing mechanism checked (file:line) and why it is not enough | kept / deleted |
|---|---|---|---|
| Pure funnel report helper | Main /62 exposes raw counters but no owner-readable, phase-correct funnel report; legacy `opencode_excluded` misstates grain if treated as negative | Existing Main receipts/audit carry the facts but no pure owner-facing renderer consumes them; existing `scripts.production.*` import/materialization path is reused | kept |
| Focused regression + safe projection fixture | /62 exact review/queue snapshots distinguish valid semantics from the misleading legacy aggregate/delta | Existing tests do not test this report derivation; one source-pinned fixture/test supplies the discriminator | kept |

In the PR description also report net production lines (+/−) and the 180-line budget; what was deliberately not added; what was deleted; test command/result and exact operation; and how the owner will see the result live (the parent Notebook integration is still required; this helper merge alone is not live product acceptance).

## Readiness

READY — all acceptance semantics and independent paths are specified; implementation can proceed now without the Main Notebook writer. The exact /62 source discriminator is already completed in the parent packet; do not repeat it or expand scope into another investigation.
