# RKB-MAIN-014 — Preserve provider-unavailable post results as terminal review

**Task ID:** `RKB-MAIN-014`  
**Problem Key:** `main.post-triage.provider-unavailable-terminal-review`  
**Task type:** `NOTEBOOK_CODE / P0`  
**Status:** `READY`  
**Role sponsor:** Global Driver (source/test scope only; no role or runtime takeover)  
**Dependencies:** None. This is an independently testable correction to the existing Main monitor disposition path.  
**Downstream consumers:** `RKB-MAIN-010` same-turn Main acceptance; `RKB-PROD-001` final product acceptance.  
**Target:** `notebooks/main/rkb-vk-comments-monitor.ipynb`; new regression `tests/test_rkb_main_post_triage_review_disposition.py`.  
**Canonical baseline:** current `main` at registration; the child must refresh and record its exact starting commit before editing.

## User-visible outcome

When the existing OpenCode post-triage adapter returns `decision="review"` because the provider is unavailable, the monitor records a terminal review disposition. It must not count that item as excluded, and it must not retry the same ambiguous/unavailable provider attempt on a later normal cycle. A normal explicit `maybe` remains review-pending according to the existing contract; `keep` and `exclude` retain their existing dispositions.

## Observed failure and root cause

Main kernel `154177798`, operation `op_83280cfb2f3ef7178a270c8f`, inner run `rkb-vk-monitor-20270101T201045Z` (/62), recorded 28 OpenCode post attempts as `inference_error`. The current post adapter in Notebook cell 5 maps the recognized provider-auth/region failure to a safe mapping with `decision="review"` and reason `opencode_provider_unavailable`; it does not expose raw provider text.

In the embedded monitor source `VK_MONITOR_SOURCE`, `collect_wall()` handles `decision=="maybe"` specially, but its final `else` branch increments `opencode_excluded` and calls `mark_scanned(..., "excluded")`. Consequently `review` is silently persisted as an exclusion. The current `Portfolio.mark_scanned()`, `was_scanned()` and `pending_wall_work()` already provide a suitable terminal review state: `maybe_reviewed` is not part of the retry queue and counts as scanned. Reuse this state; do not introduce a new schema or state.

This is a source-level defect established by the current notebook call path and the same-run evidence above. Do not replay /62 or inspect/modify its SQLite through a prohibited access route.

## Exact implementation scope

Only these paths may change:

1. `notebooks/main/rkb-vk-comments-monitor.ipynb`: in the embedded monitor's `collect_wall()` disposition branch, route provider-unavailable `decision="review"` to the existing terminal `maybe_reviewed` scan mark, without incrementing `opencode_excluded`. Preserve the existing `maybe`, `keep`, and `exclude` behavior.
2. `tests/test_rkb_main_post_triage_review_disposition.py`: add a fake-only regression that executes the relevant monitor path and proves a `review` result is stored as terminal review, is absent from `pending_wall_work()`, and is not sent to triage again on the next cycle. Also assert ordinary `maybe`, `keep`, and `exclude` disposition behavior remains unchanged where practical.

**Line budget:** at most 12 net added/changed nonblank production lines in the Notebook; keep the new test focused and under 180 lines. Use the existing test extraction patterns. No fixture corpus or production dependency is needed.

## Distinguishing tests and acceptance

Run and record exact exit status/count for:

- `pytest tests/test_rkb_main_post_triage_review_disposition.py -q -p no:cacheprovider` — must prove terminal review and no repeated triage callback on a second cycle.
- `pytest tests/test_rkb_main_provider_unavailable_classification.py tests/test_rkb_main_async_monitor_callback.py -q -p no:cacheprovider`.
- Parse Notebook JSON and compile every code cell using the existing project test conventions.

Acceptance is exact source/test evidence on the child SHA, a SHA-pinned PR, exact-head CI/repository-rule checks, normal merge to current canonical `main`, and verified merged-main blobs/test-input equivalence. If an external check is absent or unreadable, state that fact; do not bypass it. This task does not own Main kernel execution.

## Explicit non-goals and safety

- Do not push/run Main or any Kaggle kernel; do not touch the state Dataset or any PostgreSQL/RKB database.
- Do not retry, fallback, fan out, or send any provider request. Do not use shared-controller bypasses.
- No VK posts, comments, replies, reactions, or deletes.
- Do not inspect SQLite bytes through a prohibited `secret_path` or alternate reader; do not change provider/auth handling or expose secrets.
- Do not add a new database/table/column, retry policy, state machine, flag, mode, queue, timer, watchdog, daemon, transport, controller, or recovery mechanism. Reuse the existing `maybe_reviewed` terminal disposition.
- Do not edit unrelated Notebook cells, tests, packets, registry, or other workspaces. Do not enter, migrate, clean, or overwrite another task's handoff.

## Development prompt requirement

Before planning or editing code, read and obey:  
https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md

The implementation prompt must restate the user-visible outcome, observed failure/evidence, root cause, line budget, the distinguishing test, and these explicit non-goals. Include the skill's pre-PR self-check table with columns:

| Added element | Failure observed | Existing mechanism checked (file:line) and why it fails | Kept or deleted |
|---|---|---|---|

Prefer the smallest fix and reuse the existing working path. No speculative state or mechanism additions.

## Next action

The task dispatcher claims this exact task, stages a clean task-owned Source Handoff from the latest `main`, CAS-writes a unique Launcher `request_id` into this task's registry row, and immediately delivers the child through ChatGPT Task Launcher on desktop (`Маяк`). The child owns implementation, tests, PR, merge and merged-main verification.