# RKB Comments — canonical live handoff

Updated: 24 December 2026, 13:23 Europe/Tallinn  
Goal ID: `rkb-comments`  
Lane: `comments`  
Repository: `onedayonemasterpiece/rkb-comment`  
Branch: `chatgpt/restore-kaggle-control-plane-20261222`  
PR: [#1 — open, unmerged](https://github.com/onedayonemasterpiece/rkb-comment/pull/1)

This file is the exact `goal_ref` of the persistent Task Launcher goal. It is the authoritative current state and next action for every recurring window. Do not create a replacement one-off window or re-register the goal to change prompt text.

The **only authoritative append-only Worklog** is the repository-root file [`RKB_COMMENTS_WORKLOG.md`](../../RKB_COMMENTS_WORKLOG.md). The old duplicate at `docs/operations/RKB_COMMENTS_WORKLOG.md` is deprecated and must not be read or updated. The acceptance contract is [`SHORTLIST_GOAL.md`](SHORTLIST_GOAL.md); detailed evidence is [`RESTORE_CONTEXT.md`](../../RESTORE_CONTEXT.md).

## Mandatory window bootstrap

Before tool discovery, project searches, code changes or runtime actions, restore the saved state in this exact order:

1. Read the newest entry at the end of the **root Worklog**. Continue backward only as far as needed to establish the latest completed action, current job/run, exact operation IDs, evidence, blocker and next action. Stop when that boundary is clear; do not re-summarize old setup history.
2. Read this Handoff and reconcile its current-state section with the newest Worklog entry.
3. Read `SHORTLIST_GOAL.md` §§1–7 for scope and acceptance criteria.
4. Read only the exact evidence sections or saved operation receipts linked by the newest Worklog/Handoff entry.
5. Read project/runtime instructions only when the next concrete operation requires them and the relevant version has not already been read.
6. Perform one targeted live reconciliation of the current job/kernel/run, then continue the recorded action.

Memory restoration is the first work, not a preliminary step before broad discovery. Never rediscover the established launcher, kernel identity, workspace, credentials or generic Kaggle SDK/API methods.

## Goal and scope

Deliver a reliable, growing, deduplicated shortlist of suitable VK posts using the permanent guide-source monitor and the source-discovery crawler. The cycle is:

**TUNE OR IMPROVE → TEST → LAUNCH A REAL KAGGLE RUN → FOLLOW EXECUTION → DEBUG THE RESULT → SAVE METRICS/DECISIONS → TUNE AGAIN.**

This is an execution goal, not a recurring readiness review or documentation exercise. Each window must make a concrete contribution. A window that only rereads files, checks static statuses or describes a future action is not productive.

This lane ends at the shortlist handoff. Do not write final comments, perform downstream comment research, publish comments/posts or enable VibePublish. Preserve the existing UR-025 gate and no-VK-write boundary.

## Established execution route

- Code/PR repository: `onedayonemasterpiece/rkb-comment`, this branch and PR #1. Do not merge or deploy.
- Runtime workspace: DevCoveer project `regional-knowledge-base`, physical path `/home/dev/projects/regional-knowledge-base`. This is the established shared RKB runtime/launcher workspace; preserve its existing in-progress changes.
- Launch route: the existing RKB launcher in that workspace using its official Kaggle Python SDK/CLI.
- Stable private kernel: `zigomaro/rkb-vk-comments-monitor`, kernel ID `154177798`. Keep the same slug.
- Saved operation lookup: use the existing DevCoveer `direct_ops_v2` / `operation_get` route with the exact `operation_id`. Reuse existing receipts rather than repeating their work.
- Do not use the ChatGPT Kaggle connector, create another launcher/service, inspect generic SDK endpoints, or search for an alternate runtime route.

## Verified baseline and exact checkpoint

Latest real monitor run is v18:

- Kaggle run: `rkb-vk-comments-monitor-2612232330a63dfc`.
- Inner run: `rkb-vk-monitor-20261223T233538Z`.
- Kernel and inner run are terminal COMPLETE.
- Exact SQLite checkpoint: 872,448 bytes; SHA-256 `47fefc0b55bc22afc6b2a7ca9643e7ba783c96d0ffbabca771a74babe6e42364`.
- Saved operation `op_f13c31ba36d8559e4bb6a67e` verifies one complete `runs` row, exact equality between stored `runs.metrics_json` and `output/run-receipt.json`, and six claimed/shortlisted candidates.
- Kernel identity/status receipt: `op_b535dc8dacc6cdfdeabc5652`.
- Do not retrieve, redownload, recreate or re-probe this checkpoint. The existing verified bytes are the v19 starting checkpoint.

Current code identity:

- Module blob: `1d304210321fcc5f7f9e8645c2b1697356dfe143`, change commit `7fd7cb4ca5c166109a17856ad027dc5e6ce32dcc`.
- Notebook blob: `dea26f59f45e76dcc1daf2b76680dbf2ded8caf6`; embedded `SOURCE_COMMIT` matches the module.
- Focused exact-branch test: 28 passed in 0.771s, operation `op_05e5d411a058dd5f62c7b30b`, code-bearing commit `b481d47b25eacdd37b5c1b3d2764aa1dd1fcb1c2`.
- No exact-head GitHub Actions run is recorded. Do not claim CI success.

## Attempt budget and v19 decision

- The persistent goal registration timestamp is `2026-12-24T09:41:21.550Z`.
- The newest authoritative Worklog reconciliation at `2026-12-24T11:19:43.988Z` proves **0 of 8 post-registration Kaggle run attempts**. Historical kernel versions v11–v18 predate registration and do not consume this budget.
- One evidence-backed v19 tuning change is selected: `discovery_pages_per_run: 4 → 1`. Keep `wall_sources_per_run=28`, `discovered_sources_per_run=10`, current execution order, current source/module and UR-025 unchanged.
- Launch exactly one real v19 monitor/crawler run from the verified v18 checkpoint, through the established launcher, to the same private kernel. A quota-limited push still counts as attempt 1/8. No smoke/metadata-only run, duplicate push, new slug, gate relaxation or VK write.
- Before pushing, perform one narrow reconciliation of the latest Task Launcher job and actual kernel/run state. A ChatGPT job marked `started` is not proof that Kaggle was pushed; use the actual launcher intent/operation and run evidence. If a v19 push/run already exists, inherit and inspect it instead of launching again. If no push/run exists and the kernel remains at v18 COMPLETE, proceed with the single v19 launch. Do not let an unchanged ChatGPT status create endless runless windows.

## Persistent Task Launcher state

Last verified goal state:

- `goal_id=rkb-comments`, `goal_ref` points to this file, enabled and active, lane `comments`, interval 20 minutes.
- Goal `updated_at=2026-12-24T09:58:35.543Z`; cadence/configuration have not been changed.
- `run_count=5`; latest scheduled job is `ad40db7c-02d7-4dd9-9ae0-47ba836a5b98`, created `2026-12-24T11:20:41.950Z` UTC. At last read it was queued/not_started with no chat ID. Desktop was offline at its last device check.
- Previous same-lane job `fe2b32d7-a24c-492a-8240-971f02a90626` remained marked `sent / model_status=started` at last read; its progress note had not established a Kaggle launch. Reconcile its current durable result and the actual kernel/launcher evidence once; do not assume it launched, and do not wait indefinitely on a stale ChatGPT status.
- The currently exposed goal-registration interface stores `goal_ref`, interval, enabled state and lanes; it has no separate prompt-text field. The durable instruction source is this file. Do not call goal registration/update merely to change prose: it starts a new chat immediately and would create another window.

Only the recurring goal should advance this lane. Do not create a manual replacement chat or another one-off task.

## Remaining acceptance work

The goal is incomplete. Still required: five comparable real runs, balanced monitor/crawler throughput, stable community/profile backlog, complete manual/visual candidate audit, and two consecutive final clean audited runs. Keep exact run receipts and numeric metrics (including zeros); count every actual post-registration Kaggle push against the eight-attempt ceiling.

## Continuous memory rule

Append every material observation, decision, test, launch, result or blocker immediately to the **root** `RKB_COMMENTS_WORKLOG.md`. Refresh this Handoff whenever current state or next action changes. Read back both files before dependent risky work. The Worklog is chronological evidence; this Handoff is the current state and next action. Persistent memory supports the execution cycle; it must never replace it.
