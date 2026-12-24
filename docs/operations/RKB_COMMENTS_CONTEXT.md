# RKB Comments — shared working context

Updated: 24 December 2026  
Goal ID: rkb-comments  
Repository: onedayonemasterpiece/rkb-comment  
Branch: chatgpt/restore-kaggle-control-plane-20261222  
PR: [#1 — open, unmerged](https://github.com/onedayonemasterpiece/rkb-comment/pull/1)

This is the shared continuity note for every Task Launcher window. It is not a second requirements registry. Owner requirements remain in docs/requirements/USER_REQUIREMENTS.md; the exact scope and finite acceptance criteria remain in SHORTLIST_GOAL.md; detailed chronological evidence remains in RESTORE_CONTEXT.md.

## Goal boundary

Prepare a reliable, growing, deduplicated shortlist of suitable VK posts using two coordinated streams:
1. permanent monitoring of active guide communities and personal profiles;
2. crawler discovery, source sampling and source inclusion into the permanent monitor.

The goal ends when exact high-confidence candidate post records are durably handed off to the downstream ChatGPT workflow. It does not write final comments, research the full bibliography for comments, publish comments or enable VibePublish. Do not let unrelated project context change this scope.

## Current verified baseline

Latest real monitor run is Kaggle kernel v18:
- Kernel: zigomaro/rkb-vk-comments-monitor, kernel ID 154177798, version 18.
- Kaggle run: rkb-vk-comments-monitor-2612232330a63dfc.
- Inner monitor run: rkb-vk-monitor-20261223T233538Z.
- Kernel and inner monitor: COMPLETE / complete, stop_reason=completed, stop_stage=cycle_complete.
- Monitor: 28 wall sources scanned, 27 new wall posts, 26 successful OpenCode post assessments.
- Crawler: 8 completed source samples, 39 sample posts fetched.
- OpenCode physical: 35 requests = 34 successes + 1 provider_free_limit; zero triage errors. The model ledger is in the exact run output.
- Shortlist: 6 posts passed the high-confidence gate and were saved.
- VK: 52 API requests, no rate limit, zero writes.
- SQLite independent readback: 872,448 bytes, SHA-256 47fefc0b55bc22afc6b2a7ca9643e7ba783c96d0ffbabca771a74babe6e42364. Final runs.metrics_json exactly matched final run-receipt.json metrics after Preview claim.
- Exact outputs and previous checkpoint lineage: [RESTORE_CONTEXT.md §9.18](../../RESTORE_CONTEXT.md#918-live-kaggle-monitor-v18-clean-signed-out-opencode-fallback---24122026).

The last confirmed roster baseline was 209 active guide identities: 110 communities and 99 personal profiles. This is historical context, not a hard-coded target. Reload the live canonical roster on every run.

## Current operating decisions

- One private multi-source Kaggle Notebook: zigomaro/rkb-vk-comments-monitor.
- Use the existing DevCoveer RKB workspace/launcher and its existing Kaggle SDK/CLI path. Never use another launch route or create a second scheduler/service.
- VK access remains read-only in this goal, through the dedicated VK_USER_TOKEN_RKB_COMMENTS input. Do not write to VK.
- Keep communities and personal profiles separately identified and separately measured.
- Current phase order: crawler discovery → crawler source sampling/triage → monitored wall triage. The old monitor-first order starved crawler sampling in v13 and is no longer current.
- Initial caps are experimental, not a guaranteed provider quota: 4 discovery pages, 10 crawler source samples, 28 monitored wall-source slots, at most one new post per monitored source, 60 VK requests/run.
- Logical OpenCode decisions and physical model requests must be reported separately. Fallback attempts and optional vision are physical requests too; vision is a separate task type.
- OpenCode keep is not a shortlist entry. Only the complete UR-025 six-condition gate may save a candidate.
- Full audit remains enabled during calibration for keep/maybe/exclude/prefilter and crawler source samples. Do not persist rejected post text in the long-term SQLite checkpoint.
- Every run must report all UR-029 metrics as numeric fields including zeros, before/after totals, queue sizes, stop reason/stage and retry metadata. Every zero must be interpretable. Do not manufacture activity or loosen filters to improve counts.
- Each window must inspect real receipts, logs, SQLite readback and actual visual output, compare metrics with previous runs, decide on the smallest evidence-backed adjustment, and validate it with a new run when the provider/kernel state allows it.
- Do not use CI or Kaggle kernel COMPLETE alone as product proof.

## Empirical balance history

| Run | Monitor post decisions | Crawler source decisions/samples | OpenCode physical result | Finding |
|---|---:|---:|---:|---|
| v11 | 28 | 7 decisions; 10 sample attempts | 35 successes, 0 quota rejects | Both streams progressed. |
| v12 | 28 | 9 decisions; 10 attempts, 9 completed | 38 successes incl. one optional vision request | Both streams progressed; 2 shortlist candidates. |
| v13 | 25 | 0 samples attempted | 25 successes then quota rejection | Old monitor-first ordering starved crawler; reason for changing phase order. |
| v14 | 0 | 1 sample attempted, 0 decisions | First crawler inference quota-rejected | Provider remained exhausted after v13; not a capacity measurement. |
| v18 | 26 | 8 completed source samples | 34 successes, 1 quota rejection | Both streams progressed; 6 shortlist candidates. |

Do not infer a fixed free limit or quota reset interval from these runs. v11/v12/v18 show some successful windows around the mid-30s; v13/v14 show provider availability can stop early.

## Current source state and first next action

- PR #1 current code/test baseline at the goal setup: tested code/test commit 6610577008888c6bfc7586eb6c4b3964756f483c; later PR changes up to the docs handoff are documentation-only. Always reread current PR head before working.
- The latest known live monitor output/checkpoint is v18. Do not rerun an old kernel version or restore v15; use the v18 SQLite checkpoint lineage.
- The initial Task Launcher registration was mistakenly created as rkb-shortlist. That goal is paused. Its first job 39695959-2c1c-4026-924f-c0d65dbd98a7 was sent and reported started in chat https://chatgpt.com/c/6b2ce67b-a3bc-83eb-a63d-149e6dd8ab9b. Reconcile its terminal state before starting another job against the same Notebook/checkpoint. Do not duplicate its run or assume its work is complete.
- Correct goal is now registered as rkb-comments with unique lane ID comments, 30-minute interval and goal_ref pointing to RKB_COMMENTS_HANDOFF.md (which links the goal contract and this shared context). It is deliberately paused with run_count=0 until the mistaken started window reaches a terminal state; this prevents parallel work on the same Notebook/checkpoint. Once reconciled, activate this exact goal without changing its ID or lane.

## How every window updates this context

Before acting, reread this file and the latest sections of RESTORE_CONTEXT.md. Determine what actually changed since the previous window; do not repeat already completed analysis.

At the end of each window, update this file with:
1. latest verified code commit, Notebook blob/version and exact Kaggle run/checkpoint;
2. metrics for both streams, with zeros, deltas and exact stop reason;
3. visual inspection findings and representative original post IDs/links (without guessing unseen media);
4. what change was made, why the evidence justified it, tests and live result;
5. important decisions/failed approaches that future windows must not repeat;
6. unresolved risks and the next single concrete action.

Append detailed run receipts, artifacts, DB readbacks, diffs, visual review evidence and hashes to RESTORE_CONTEXT.md. This file is the concise state/decision handoff; RESTORE_CONTEXT.md remains the chronological evidence log. The goal contract remains the sole acceptance source.

## Mandatory reading

- [SHORTLIST_GOAL.md](SHORTLIST_GOAL.md) — scope, metric contract, tuning policy and finite completion criteria.
- [RESTORE_CONTEXT.md](../../RESTORE_CONTEXT.md) — detailed continuity record and run evidence.
- [USER_REQUIREMENTS.md](../requirements/USER_REQUIREMENTS.md) — immutable owner requirements, especially UR-019 and UR-024–UR-029.
- [CHATGPT_SCHEDULED_TASK.md](CHATGPT_SCHEDULED_TASK.md) — current Notebook/run behavior; downstream drafting sections are outside this goal.
- [AGENTS.md](../../AGENTS.md) — repository operating rules.
- [Devserver simplicity skill](https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md) — mandatory before code, prompt, routing, budget or test changes.