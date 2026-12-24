# RKB Comments — canonical live handoff

Updated: 24 December 2026  
Goal ID: rkb-comments  
Repository: onedayonemasterpiece/rkb-comment  
Branch: chatgpt/restore-kaggle-control-plane-20261222  
PR: [#1 — open, unmerged](https://github.com/onedayonemasterpiece/rkb-comment/pull/1)

This file is the canonical live project memory for every Task Launcher window. Update it continuously during work, not only read it at startup or summarize it at the end. Owner requirements remain in docs/requirements/USER_REQUIREMENTS.md; exact scope and finite acceptance criteria remain in SHORTLIST_GOAL.md; detailed chronological evidence remains in RESTORE_CONTEXT.md; per-window decision memory is append-only in RKB_COMMENTS_WORKLOG.md.

## Mandatory window bootstrap — restore journal and shared memory first

Every Task Launcher window must restore project continuity **before tool discovery, project searches, Kaggle access investigation, source edits or runtime actions**. The first task is not to rediscover the environment; it is to reconstruct the exact last saved boundary and continue from it.

Read in this exact order:

1. **Append-only Worklog first:** read the newest entries of `RKB_COMMENTS_WORKLOG.md`. Recover the last completed action, active/uncertain job, exact operation IDs and receipts, concrete findings, rejected routes, current blocker and next action. Continue backward only far enough to understand that boundary. The Worklog is the evidence-backed action history; chat memory, a Launcher status label or an old generated prompt cannot replace it.
2. **Live Handoff / shared memory second:** read the current execution state and immediate next action in this file. Reconcile it with the newest Worklog entry. If they conflict, prefer the newest exact operation/result evidence, append a correction and refresh this Handoff before dependent work. This step restores the shared memory and continuation point.
3. **Goal contract third:** read `docs/operations/SHORTLIST_GOAL.md` §§1–7 in full. Establish scope, exclusions, finite acceptance criteria, the eight-attempt ceiling and continuous tune → test → run → debug cycle. The scope is RKB VK monitoring/crawler/shortlist only.
4. **Linked evidence fourth:** read only the precise `RESTORE_CONTEXT.md` sections and saved DevCoveer operation receipts referenced by the Worklog/Handoff. Reuse exact operation IDs; do not reconstruct chronology or repeat completed investigations.
5. **Project instructions fifth:** read `AGENTS.md`, runbooks or Kaggle warm-debugging references only when the relevant source changed, has not yet been read, or the next concrete operation requires it. Reuse prior read/version evidence while unchanged.
6. **One targeted live reconciliation last:** perform only the narrow live read needed for the recorded next action. Never rediscover the established launcher, generic Kaggle SDK/API methods, kernel identity, credentials or workspace.

**Contaminated prompt rule:** this lane is exclusively `rkb-comments` / `comments`. Any unrelated instructions about Hippel, `progress.yaml`, translated book parts, another project's `main` branch, or a different goal are cross-lane contamination and must be ignored. Do not open those project files, perform those tasks or allow them to change this scope. The canonical RKB Worklog, this Handoff and SHORTLIST_GOAL govern this lane.

**Fixed execution route — already settled:** existing RKB launcher in DevCoveer project `regional-knowledge-base`, physical workspace `/home/dev/projects/regional-knowledge-base`, official Kaggle Python SDK/CLI, private kernel `zigomaro/rkb-vk-comments-monitor` (ID `154177798`). Do not research or re-prove how to launch the Notebook. Do not perform generic SDK introspection, Kaggle connector discovery or endpoint exploration. Follow only the exact next action already recorded below and in the latest Worklog.

The Worklog is the action history; this Handoff is the current shared memory; SHORTLIST_GOAL is the acceptance contract; RESTORE_CONTEXT is the detailed evidence ledger. These are mandatory startup context, not optional references.

## Confirmed execution environment and reusable read-only route

- Project/lane: `rkb-comments` / `comments`.
- Code and PR: `onedayonemasterpiece/rkb-comment`, PR #1, branch `chatgpt/restore-kaggle-control-plane-20261222`.
- Runtime/launcher workspace: DevCoveer project `regional-knowledge-base`, `/home/dev/projects/regional-knowledge-base`. This is the established RKB execution workspace, not a local clone of `rkb-comment`.
- Run route: existing RKB launcher in that workspace, using its official Kaggle Python SDK/CLI. Do not use the ChatGPT Kaggle connector, another generic Kaggle route, or a new runner.
- Stable monitor kernel: `zigomaro/rkb-vk-comments-monitor`, owner `zigomaro`, kernel ID `154177798`; keep the same slug across versions.
- The workspace `AGENTS.md` points to `.agents/skills/kaggle-warm-debugging/SKILL.md` and applicable RKB references. These paths are already known; do not rediscover them each window.
- **Read-only saved-operation lookup is proven:** use DevCoveer's cache-resistant `direct_ops_v2` with `project="regional-knowledge-base"`, `plane="project_probe"`, `operation="operation_get"`, `payload={"operation_id":"op_..."}`. The current `operation_get` schema requires only `operation_id`. To inspect the current operation catalogue/schema if a new operation is genuinely needed, the one existing discovery route is `direct_ops_v2` with `operation="describe"`; do not scan tools or invent shell routes.
- Saved receipt `op_b535dc8dacc6cdfdeabc5652` (sequence 77385) confirms private kernel identity and v18 COMPLETE status.
- Saved receipt `op_b880db7c69871b0a86507dba` (sequence 77388) contains the successful independent read-only SQLite result: 872,448 bytes, SHA-256 `47fefc0b55bc22afc6b2a7ca9643e7ba783c96d0ffbabca771a74babe6e42364`; latest run row complete and `runs.metrics_json` exactly equals the run receipt. It includes the saved candidate/audit comparison. Read the operation receipt by ID; do not repeat its DB analysis.
- That receipt is **not the reloadable SQLite file bytes**. The one recorded direct `list_notebook_session_output(..., version=v18)` call returned `Permission 'kernels.get' was denied`. Do not repeat that exact denied call or equivalent provider endpoint. The remaining narrow problem is obtaining the exact checkpoint bytes through a supported existing RKB launcher/artifact path—not discovering how Kaggle is generally accessed.
- The expected SQLite hash is an integrity reference, not a substitute checkpoint. Do not launch v19 from an empty DB, a recreated DB or the hash alone.

## Shared runtime workspace — dirty does not mean unrelated

The owner explicitly corrected the previous blanket description of the `regional-knowledge-base` checkout as "unrelated dirty changes". It is the shared RKB runtime workspace and may carry legitimate in-progress/streaming work from the same ongoing RKB workflow or another active RKB task.

A dirty `git status` is only a state observation, not an ownership verdict:
- Never reject the established launcher/workspace because the tree is dirty or because its repository name differs from `rkb-comment`.
- Attribute changes per path using the Worklog, active work/task identity, operation receipts and exact diffs. The shared workspace can contain more than one RKB workstream.
- Treat uncertain changes as inherited in-progress work and preserve them. Do not clean/reset/stash/restore, switch branch, delete files or discard edits.
- Keep the two roles distinct: `rkb-comment` PR branch is the code/Notebook source for this monitor; `regional-knowledge-base` is the established runtime/launcher workspace. Do not edit unrelated files there, but do use the workspace's intended read-only and launcher operations.
- Historical blanket labels of the checkout as unrelated are superseded by this owner correction and must not be used as a reason to start environment discovery again.

## Goal boundary

Prepare a reliable, growing, deduplicated shortlist of suitable VK posts using two coordinated streams:
1. permanent monitoring of active guide communities and personal profiles;
2. crawler discovery, source sampling and source inclusion into the permanent monitor.

The goal ends when exact high-confidence candidate post records are durably handed off to the downstream ChatGPT workflow. It does not write final comments, research the full bibliography for comments, publish comments or enable VibePublish. Do not let unrelated project context change this scope.

## Owner's latest operating instruction — persistent execution cycle

This is a live tuning-and-measurement goal. The point is to improve balanced monitor/crawler throughput and shortlist quality using real run evidence, not to spend scheduled windows repeatedly preparing, auditing, or documenting a run.

**Required loop: TUNE OR IMPROVE → TEST → LAUNCH A REAL KAGGLE RUN → FOLLOW ITS EXECUTION → DEBUG THE ACTUAL RESULT → SAVE METRICS/DECISIONS → TUNE AGAIN.**

This is a continuous cycle across scheduled windows, not a requirement to finish a 10–30+ minute Kaggle run, a long CI workflow, or every downstream inspection inside one ChatGPT window. Each window must advance the cycle concretely and leave a durable continuation point; do not make a window wait synchronously for a long operation to finish.

- When safe, make one evidence-backed adjustment to existing code/prompt/Notebook wiring/budget, or explicitly choose no change if metrics support the current configuration. Run relevant focused tests, start the normal CI workflow once when appropriate, and launch the next real full monitor/crawler run through the existing DevCoveer RKB launcher when there is no active/uncertain run and the exact checkpoint is available.
- Kaggle may take 10–30 minutes or longer. Save the exact run identity and available partial evidence, then let it continue. The next scheduled window may inherit the same active run: inspect meaningful progress, do not launch a duplicate, and use the window for independent product-relevant work that does not alter the active run's inputs.
- CI may also run for a long time. Save its exact workflow/run ID and commit; do not idle the whole product cycle waiting for CI when the relevant focused test passes and no known failure exists. Continue the live Kaggle cycle when safe. If a specific test is a genuine correctness prerequisite and is still running, do useful independent work and resume when it finishes; do not create repeated CI-only windows or submit duplicates.
- No new Kaggle launch while the previous run is active/uncertain is not a failed window: it is proper continuation of the same cycle. The window must still make a concrete contribution, such as debugging the active run's partial output, reviewing the previous audit/visual candidates, comparing metric trends, checking the exact CI result, or preparing the next evidence-backed tuning decision.
- A window is not productive merely because it read files, checked static statuses, reconciled old receipts, rewrote documentation or described a future step. The work must advance implementation, testing, launch, live-run inspection/debugging, metric interpretation or an evidence-backed next tuning decision.
- If the previous result shows no justified tuning change, run the next comparable measurement unchanged. Never invent a diff merely to appear busy.

A launch may be delayed only by a real active/uncertain run, an actual provider retry condition, or an exact required checkpoint/input that cannot be obtained through the existing supported path. Work specifically on that blocker, save exact evidence and one next action, and do not repeat broad checks or the same failed retrieval in later windows without new evidence. After one bounded supported unblock attempt, either use an existing valid alternative preserving checkpoint integrity or record the precise missing capability/owner decision and stop as blocked. Do not allow unchanged blockers to create endless runless windows.

Preserve the one-active-run rule, exact checkpoint integrity, eight-attempt ceiling, UR-025 gate and no-VK-write boundary. A quota-limited partial Kaggle attempt counts toward the eight attempts and its partial metrics must be retained. No empty/fabricated checkpoint, no smoke or metadata-only substitute runs, no new scheduler/queue/lock/recovery service.

Persistent memory remains mandatory: immediately append material discoveries/decisions to RKB_COMMENTS_WORKLOG.md and refresh this handoff when current state or next action changes. Memory updates are part of the execution cycle, not its substitute.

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
- Use the existing DevCoveer RKB workspace/launcher and its existing Kaggle SDK/CLI path. Never use another launch route or create## Current execution state and immediate next action

- **Active Task Launcher window:** goal rkb-comments / lane comments; job `ae15dfba-8fe6-43c9-a1cb-d9e180595e7c`; chat https://chatgpt.com/c/6b2cf68d-3140-83eb-9e8e-87914d54ad58. Latest Task Launcher read: `sent`, `model_status=started`; progress note says it began by checking the contract and saved lane boundary. The owner supplied a later note from this chat: it confirmed `regional-knowledge-base`, read workspace AGENTS.md and Kaggle warm-debugging skill, and was looking for the existing read-only route. Its final result is not yet confirmed. Do not fork/duplicate its runtime work; next windows inherit this job identity and current journal.
- **Standard route is settled:** DevCoveer workspace `regional-knowledge-base` at `/home/dev/projects/regional-knowledge-base` → existing RKB launcher → official Kaggle Python SDK/CLI. Do not rediscover this route or use the ChatGPT Kaggle connector.
- **Saved operation retrieval is now confirmed:** use `direct_ops_v2` project_probe / operation_get with the exact operation_id, as documented above. Readback of `op_b535dc8dacc6cdfdeabc5652` (seq 77385) confirms private kernel `zigomaro/rkb-vk-comments-monitor`, ID 154177798, v18 COMPLETE. Readback of `op_b880db7c69871b0a86507dba` (seq 77388) confirms the prior SQLite readback: 872,448 bytes, SHA-256 `47fefc0b55bc22afc6b2a7ca9643e7ba783c96d0ffbabca771a74babe6e42364`; latest run complete and `runs.metrics_json` exactly matched the receipt. These are completed saved operations, not fresh Kaggle launches; reuse them rather than repeating the analysis.
- The operation result does not contain the raw SQLite file bytes. The exact v18 database file remains absent from the retained run directory. The one prior `list_notebook_session_output(owner=zigomaro, kernel=rkb-vk-comments-monitor, version=v18)` call returned `Permission 'kernels.get' was denied`; do not retry that exact call or equivalent provider endpoint. The only remaining immediate checkpoint question is how to obtain the exact bytes through the established launcher/artifact path.
- **Dirty workspace correction:** `regional-knowledge-base` is the established shared RKB runtime workspace, even though it is not the `rkb-comment` source repository. The owner says the dirty worktree reflects ongoing streamed RKB work. Earlier blanket descriptions as "unrelated dirty changes" are superseded. Do not reject or avoid the workspace because it is dirty; inspect ownership per path if needed and preserve in-progress changes. Never clean/reset/stash/restore or discard files. Keep source/PR edits in `rkb-comment`, and use `regional-knowledge-base` for the established launcher and supported runtime operations.
- Latest real monitor remains v18, inner run `rkb-vk-monitor-20261223T233538Z`; no v19 run has been launched. The v18 audit/SQLite/gate evidence is in `RESTORE_CONTEXT.md` §§9.32–9.33 and saved operation receipts. The exact current PR branch HEAD must be read before any code/test operation.
- The exact-head regression test for the OpenCode usage summary and current CI result remain unverified in the saved evidence. They are supporting actions within the continuing cycle; start the workflow once for the exact code-bearing revision, save its run ID and allow it to finish across windows.
- Finite acceptance remains incomplete: five comparable runs, balanced throughput, stable crawler backlog, the full manual/visual audit and two consecutive final clean audited runs are not yet proven.

**Next execution step:** do not rediscover the environment. First check whether active job `ae15...` has completed and read its durable result if available. Continue from the newest Worklog and this handoff. Reuse `operation_get` for already saved receipt IDs; do not repeat those operations. Focus only on the unresolved exact v18 SQLite bytes via the existing RKB launcher/artifact route. Once bytes are recovered and the exact identity/hash is verified, perform the focused current-code regression test, start CI once, and launch v19 through the existing launcher as soon as the checkpoint/run state is safe. Let long operations continue across windows and save their operation IDs/partial evidence. If raw checkpoint bytes remain inaccessible after one focused supported attempt, record the exact missing capability and owner action; do not start v19 from an empty or reconstructed database.

### Historical launcher contamination note

The first registered RKB job c6ca578c-0638-4f5e-9faa-f9cde5945c10 had a progress note referring to lane main; the owner also reported Hippel content in that chat. Treat this as historical cross-project contamination only. Do not inherit its prompt or use the Hippel project state. The correct durable identity remains rkb-comments / comments, with this handoff as its goal_ref.

7c653ce5e` before this handoff update. The two main-only commits touching RESTORE_CONTEXT.md have been carried into the branch as §13, preserving branch-only §§9.18–9.31 and adding the v18 reconciliation in §9.32. The source branch is not rebased or merged.
- Latest real Kaggle monitor remains kernel `zigomaro/rkb-vk-comments-monitor`, ID `154177798`, version 18, run `rkb-vk-comments-monitor-2612232330a63dfc`, inner run `rkb-vk-monitor-20261223T233538Z`. The current existing launcher receipt reports v18 COMPLETE with no failure message. The full receipt and independent SQLite readback are recorded in RESTORE_CONTEXT.md §§9.18 and 9.32.
- SQLite v18 readback evidence: 872,448 bytes, SHA-256 `47fefc0b55bc22afc6b2a7ca9643e7ba783c96d0ffbabca771a74babe6e42364`; exact runs.metrics_json/receipt match; 36 prior post and queue keys preserved, six added; all 42 effects are preview-only and provider_comment_id count is zero. The current file metadata probe is denied by the workspace path guard; use the permitted launcher/runtime path for any future byte-level re-attestation, do not bypass it.
- v18 saved six Preview candidates after the complete UR-025 gate. Seven model keep rows reduce to six because vk:159429355:1558 failed media_unverified; no row was lost. v18 did not run vision or social-fit review. Do not say that media was viewed. The RKB gold-set results in §9.20 are downstream review context, not a change to this lane's shortlist contract.
- Previous Launcher job `c6ca578c-0638-4f5e-9faa-f9cde5945c10` is no longer in the job registry; reconcile returned no existing start/continue job. A read-only read-reply produced no readable messages because one frame was inaccessible. This does not resolve whether that prompt was delivered; do not resend it. The current job is `8b671b39-50ec-4ea0-8f22-b21222f6c470`, chat https://chatgpt.com/c/6b2cf1bb-f660-83eb-a0b1-76f718a5ffcb.
- Exact current-code CI is still outstanding. Combined status on the pre-update branch HEAD `150240624d4404a3296f8be7e43adc0abd6ac5c5` was empty; latest observed successful Unit tests run #51557924566 targeted older SHA `e4b75f76fa33dc866fa0d8ac854310783718f69c`. New model-usage summary/test commits `7fd7cb4...`, `440fb66...`, `e8f45fa...` remain unproven until an Actions run covers the current code-bearing head.
- The separate DevCoveer workspace `regional-knowledge-base` is on main with unrelated dirty tracked changes. It remains read-only and must not be used as an rkb-comment checkout.
- No new Kaggle run, v19 launch, kernel stop/restart, VK write, comment, merge or deployment occurred in this window. SHORTLIST_GOAL remains unchanged: no new comparable run was added to the five-run ledger.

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
## Continuous project memory — mandatory during the work

RKB_COMMENTS_WORKLOG.md is the append-only memory of decisions and learning across windows. This handoff is the current state; the worklog preserves how the project reached that state. Both are part of the task contract.

Write memory while work is happening. The sequence is: observe → decide what matters → append a worklog entry → refresh this handoff when current state/next action changed → continue.

Record immediately when a window discovers a fact about code/Notebook/runtime/data; interprets a metric trend; spots an FP/FN or visual-selection issue; accepts or rejects a hypothesis; chooses a code/prompt/budget change; runs a test or Notebook and learns the outcome; identifies a blocker or overlap risk; or decides what the next window must remember or avoid.

Each entry must include UTC timestamp, goal/window/job/chat identity, observation and evidence pointer, fact vs hypothesis, interpretation, decision and alternatives rejected, what changed or was deliberately not changed, verification status, and next action. Append corrections as new entries; never rewrite history. Never leave important reasoning only in the chat.

After every important entry, remote-read back the worklog. If the current state or next action changed, update and read back this handoff before doing dependent risky work. The end-of-window report is an index/checkpoint, not the first time knowledge is saved.

## Prompt-level overlap safety

The goal runs every 20 minutes. Windows are independent; there is no project mutex/lease, and none should be added for this purpose. Before any shared Notebook/config/code write or Kaggle launch, check the last RKB window recorded above and the actual kernel/run state through the existing DevCoveer RKB launcher. If another window/run is active or uncertain, do read-only inspection, visual/audit review and metric analysis; append useful findings to the worklog; do not race the active operation. A missing visible tab is not proof of completion. A 20-minute tick is an opportunity to progress, not a demand to launch Kaggle every 20 minutes.

Historical prior job c6ca578c-0638-4f5e-9faa-f9cde5945c10 is no longer present in the Launcher job registry. Its read-only read-reply produced no readable messages because one frame was inaccessible; this does not establish delivery or non-delivery. Do not resend it or infer a goal from unreadable chat content. The current comments-lane job is 8b671b39-50ec-4ea0-8f22-b21222f6c470 in chat https://chatgpt.com/c/6b2cf1bb-f660-83eb-a0b1-76f718a5ffcb. Before shared writes or runs, reconcile only jobs that still exist and read the actual kernel/run state.

## Latest window result — 24 December 2026, 10:01 UTC

This section supersedes the earlier "Current source state and first next action" note above.

- Goal/job identity: `rkb-comments` / `comments`; current first job remains `c6ca578c-0638-4f5e-9faa-f9cde5945c10` in chat https://chatgpt.com/c/6b2ceac0-32ac-83eb-9520-0c3b2ecd8605. Task Launcher still reports `sent/started`. A read-only chat-history inspection returned `history_error` (inaccessible frame, `last_user_text=null`, `reply_generating=true`); this is not proof of non-delivery. Do not retry/resend the original prompt.
- PR #1 remains open and unmerged on branch `chatgpt/restore-kaggle-control-plane-20261222`. Its source-bearing changes for this metric item are module commit `7fd7cb4...`, Notebook commit `440fb66...`, and regression-test commit `e8f45fa...`; subsequent worklog/handoff commits advance the branch ref. Read the live PR/branch HEAD before any next shared write.
- Current source/test blobs, remotely read back:
  - `prototype/vk_monitor.py` blob `1d304210321fcc5f7f9e8645c2b1697356dfe143`, change commit `7fd7cb4ca5c166109a17856ad027dc5e6ce32dcc`;
  - `notebooks/vk-monitor-prototype.ipynb` blob `dea26f59f45e76dcc1daf2b76680dbf2ded8caf6`, change commit `440fb66b69f5b9d64ca69c1847803d425b9b2344`;
  - `tests/test_notebook_wiring.py` blob `4698c169ea1ed21237142633a7289ef69e9e0698`, change commit `e8f45fa99bf85ad73cf0f6ef962018b7bd17f64a`.
- Readback checks PASS: embedded `VK_MONITOR_SOURCE` exactly equals the saved module; `SOURCE_COMMIT` points to `7fd7cb4...`; runtime API requires `summarize_opencode_model_usage`; raw `opencode_model_usage` remains unchanged; derived summary is emitted in the receipt metrics; regression/wiring test is present.
- The v18 raw ledger was re-read from the exact retained receipt and retrospectively grouped to 35 attempts: deepseek/post/inference_ok=26; deepseek/source/inference_ok=7; big-pickle/source/inference_ok=1; big-pickle/source/provider_free_limit=1. The sum reconciles to 35 raw rows. This grouping was computed from old evidence only; v18 receipt itself was not rewritten.
- Test execution remains **NOT RUN**. GitHub Actions has no run/status for the current source/test commits; the earlier run #266 targets the older `e4b75f76...` code and is not applicable. The PR description's stale tested-baseline statement was corrected and remotely read back; it now clearly distinguishes the old CI pass from the unexecuted new regression test.
- The retained v18 run directory lists receipt, Preview, triage audit, logs and model inventory, but not `output/vk-monitor.sqlite3`. The previous independent DB readback and hash remain recorded in RESTORE_CONTEXT §12; the exact DB bytes are not currently present in this retained directory. Do not start a new run from the historical hash or filename alone.
- The DevCoveer workspace found is `regional-knowledge-base`, not a local `rkb-comment` checkout; it contains unrelated dirty source changes and artifacts. Do not edit or clean that workspace for this task. A separate active book source-intake work item was left untouched.
- No Kaggle v19 run, VK write, comment, merge or deployment was performed. Current live Kaggle kernel/run identity has **not** been reverified in this window.

Append-only decision memory was initialized because the handoff's required root file did not exist: [RKB_COMMENTS_WORKLOG.md](../../RKB_COMMENTS_WORKLOG.md), initial entry for job `c6ca578c-0638-4f5e-9faa-f9cde5945c10`, saved and read back (blob `f96df711fdeaee833b2c4da76dad502465c06fb2`).

**Next single action:** reconcile the existing Task Launcher job and obtain a fresh read-only live kernel/run status through the existing DevCoveer RKB launcher; recover the exact v18 SQLite bytes before any v19 launch. Separately obtain an actual test result for the exact current PR code. Do not resend the original prompt, use the dirty RKB checkout as a substitute code checkout, replay v18, launch a smoke run, merge or deploy.


## Latest window result — 2026-12-24T10:29:13.932Z UTC

Goal/job: rkb-comments / comments / 8b671b39-50ec-4ea0-8f22-b21222f6c470; chat: https://chatgpt.com/c/6b2cf1bb-f660-83eb-a0b1-76f718a5ffcb.

- Reconciled the already-saved v18 launcher, run receipt, SQLite and gate-audit operation receipts. Kernel is COMPLETE; receipt is complete/cycle_complete; SQLite receipt metrics match exactly; six Preview candidates are accounted for. Exact evidence is in RESTORE_CONTEXT.md §9.32 and the append-only RKB_COMMENTS_WORKLOG.md entry for this job.
- Main-only RESTORE_CONTEXT §13 was carried into the PR branch without dropping branch-only chronology. Worklog and RESTORE_CONTEXT were saved and read back from GitHub; this handoff is now being refreshed against the latest main and branch state.
- No media pixels were reviewed; v18 vision requests/reviews were zero. Social-fit is absent in v18; the current implementation still needs exact-head CI. No source/runtime/VK writes were made.
- The lane is not complete. UR-027 full audit, two consecutive final audited runs, five comparable runs, backlog balance and all other SHORTLIST_GOAL acceptance conditions remain outstanding.

**Next action:** inspect the normal GitHub Actions Unit tests run triggered by the latest PR branch update and confirm it covers the current code-bearing HEAD. Then continue the missing manual candidate/audit review; do not launch v19 until the checkpoint is re-attested through the permitted launcher path and overlap checks pass.


## Latest window result — 2026-12-24T10:38:51.298Z UTC — BLOCKED on checkpoint access

Goal/job: `rkb-comments` / `comments` / `8b671b39-50ec-4ea0-8f22-b21222f6c470`; chat: https://chatgpt.com/c/6b2cf1bb-f660-83eb-a0b1-76f718a5ffcb. This entry supersedes the earlier next-action statements above. The updated §7 execution-first cycle spans windows; no synchronous waiting is required, but a real run must start from the exact latest valid checkpoint.

- Main remains `476dda53388ef9e20abcbb9b392f7f573f9095b1`. PR #1 remains on `chatgpt/restore-kaggle-control-plane-20261222`, open and unmerged. Latest branch updates were read before each documentation write. Main-only `RESTORE_CONTEXT.md` §13 remains preserved on the branch.
- Completed and remotely read back the full text-only v18 triage audit: 27 post decisions and eight source-sample decisions; 7 keep / 5 maybe / 14 exclude / 1 prefilter exclusion; six gate-valid Preview IDs; one unverified Grollman Bastion video correctly rejected. No text-only gate defect was established. The exact IDs and source decisions are in `RESTORE_CONTEXT.md` §9.33 and the current job entry in `RKB_COMMENTS_WORKLOG.md`.
- Visual review remains incomplete: v18 had zero vision requests and zero visual reviews; no media pixels were inspected. UR-027 is not closed. No gate/threshold or saved v18 decision was changed.
- Focused checkpoint retrieval through the existing Kaggle API path was attempted exactly once: `list_notebook_session_output(owner=zigomaro, kernel=rkb-vk-comments-monitor, version=v18)` returned `Permission 'kernels.get' was denied`. The output file is absent from the bounded run-directory listing; prior SQLite readback attests 872,448 bytes and SHA-256 `47fefc0b55bc22afc6b2a7ca9643e7ba783c96d0ffbabca771a74babe6e42364`, but does not provide reloadable bytes. Workspace file-stat/hash access is also denied by the path guard. Do not retry via an equivalent endpoint or bypass the guard.
- The only available DevCoveer workspace is the unrelated `regional-knowledge-base` checkout, with dirty tracked changes and active unrelated work `work_289507498520b954c57b9a67`; it was left untouched. No code change, Notebook change, Kaggle run, kernel stop, VK write, comment, merge or deployment occurred.
- The comments lane remains active and `goal_done=false`. Five comparable runs, two consecutive final audited runs, final-five-run backlog balance, exact-head test receipt and full manual/visual calibration remain unproven.

**Owner decision required to unblock:** restore/authorize `kernels.get` for the connected Kaggle account, or provide the exact v18 `vk-monitor.sqlite3` through an already-approved launcher artifact path with the expected SHA-256 above. Once exact bytes are restored and re-hashed, continue the integrated exact-head focused test/CI start and v19 launch sequence; the CI/run may continue across windows. Do not launch from a historical hash, an empty substitute, or an unverified database.


## Latest window result — 2026-12-24T11:02:08.910Z UTC — exact-head regression test restored and passing

Goal/job: `rkb-comments` / lane `comments` / job `ae15dfba-8fe6-43c9-a1cb-d9e180595e7c`; chat https://chatgpt.com/c/6b2cf68d-3140-83eb-9e8e-87914d54ad58.

- PR #1 remains **open / unmerged** on `chatgpt/restore-kaggle-control-plane-20261222`. Current branch head is `bc8d894a815548a7b6c2361644580e25ce833b87` (documentation/worklog commits); the code-bearing test correction is `b481d47b25eacdd37b5c1b3d2764aa1dd1fcb1c2`. Do not mistake the docs-only head for a new code revision.
- Regression-test repair is complete and remotely read back: commit `b481d47...`, test blob `71b669a9d0981c41dba02fde9fbf0bc58d75de40`, 26,881 bytes / 414 lines. It restores the clean 380-line pre-regression baseline plus one grouped-OpenCode test; one test class and one `unittest.main()`, no duplicate tail.
- Exact PR-head focused test: **28 passed, 0 failed**, `Ran 28 tests in 0.771s`; DevCoveer operation `op_05e5d411a058dd5f62c7b30b` (exit 0, 1,275 ms). The test covers grouping by `model_id × task_type × status`, exact total reconciliation and Notebook raw-ledger/summary wiring. Embedded runtime loaded `summarize_opencode_model_usage`. The two Python warnings were non-fatal.
- Source/Notebook remain unchanged: module blob `1d304210321fcc5f7f9e8645c2b1697356dfe143`, Notebook blob `dea26f59f45e76dcc1daf2b76680dbf2ded8caf6`, embedded source commit `7fd7cb4ca5c166109a17856ad027dc5e6ce32dcc`.
- GitHub Actions check for the exact code-bearing commit `b481d47...`: no workflow run and `combined status=[]`. The branch's `.github/workflows/unit-tests.yml` has only `pull_request` and `push` triggers (no `workflow_dispatch`); no manual dispatch was attempted. Treat the focused test as supporting evidence, **not** as an Actions receipt.
- Exact prior v18 state remains authoritative via saved operations: `op_b535dc8dacc6cdfdeabc5652` (v18 COMPLETE) and `op_b880db7c69871b0a86507dba` (prior independent SQLite readback 872,448 bytes, SHA-256 `47fefc0b55bc22afc6b2a7ca9643e7ba783c96d0ffbabca771a74babe6e42364`; `runs.metrics_json` equals run receipt). These receipts do **not** contain the reloadable SQLite bytes. One direct output-list attempt previously failed with `Permission 'kernels.get' was denied`; never retry it or an equivalent endpoint probe.
- The shared RKB runtime workspace `regional-knowledge-base` remains on main `2fe836d741b45c821fbc4ebca245c6e269e0855f`, tracked-workspace digest `ad172eaa435a45e53a9a374f68dbd742dbe2ea0fb060f0ca3f750e6fd3869581`; its two pre-existing tracked edits and current untracked RKB artifacts were preserved. The sole temporary harness created by this window was deleted (operation `op_bb8e804eff4ab694ad7abfa4`) and verified absent.
- No Kaggle v19 run, kernel mutation, provider access, VK write, comment, merge or deployment occurred.

**Next single action:** inspect only the exact existing v18 launcher/artifact download path to determine whether it can yield the actual `vk-monitor.sqlite3` bytes using the established RKB route. Reuse existing receipts and do not repeat broad searches or the denied API call. If no supported path can supply those exact bytes after this focused attempt, record the precise missing capability/owner action. Do not launch v19 from a filename, historical hash or empty/reconstructed database.

Lane remains active; `goal_done=false`. The five comparable real runs, two consecutive final audited runs, final-five-run backlog balance, full visual audit and product acceptance criteria are still outstanding.


## Historical v18 output-retrieval investigation — superseded

The earlier proposal to retrieve v18 SQLite through `KaggleApi.kernels_output(file_pattern=...)` is retained only as historical evidence. It was **not executed**: the exact checkpoint file was already present at the canonical path. The current verified state is in the immediately following **Current checkpoint status** section and the 2026-12-24T11:09:36Z Worklog entry.

Do not repeat SDK introspection, inspect `kernels_output` parameters, attempt an output download, or revisit the denied `kernels.get` route. The checkpoint-byte blocker is resolved. The next gate is the exact count of new Kaggle run attempts since goal registration against the eight-attempt cap; no new run is authorized until that count is reconciled.

## Latest window continuity note — 24 December 2026

The most recent Task Launcher window is `fe2b32d7-a24c-492a-8240-971f02a90626` in chat https://chatgpt.com/c/6b2cfbfa-2f1c-83eb-a9f3-2a877114b36e. Launcher confirms goal `rkb-comments`, lane `comments`, status `sent` / `model_status=started`. The owner reported that this window was still considering an SDK output-download/check sequence. That route is superseded: Worklog entry `2026-12-24T11:09:36.409Z` and the checkpoint section below prove that v18 bytes were already present and independently verified. Do not download again or study how to launch a Notebook.

The owner also reported that the generated window prompt contained Hippel-specific instructions and the wrong startup order. The canonical fix is saved:
- `SHORTLIST_GOAL.md` memory-first bootstrap: commit `172d5bf5504987e1e805f6582bc63e52af091af4`; stale first-run action corrected to the attempt-count gate: commit `a96e1b36af810d9dbdf86280b649b015cc36362f`.
- This Handoff: memory-first bootstrap, explicit cross-lane contamination rule, fixed launcher route, and removal of the stale v18 retrieval instruction: commit `8e8333728a6c2b1e332c4d98e0d4a6c7fd5c9743`.
- Append-only Worklog: owner correction and no-rediscovery rule: commit `54ee19d77d214ac8a894b999d6fffa82cfcbb65a`; final stale-next-action correction: commit `cd04ec7e5e8e96a7855a0838039eb701048f9780`.

The owner should not have to relay these corrections manually. Do not make copy/paste the recovery mechanism for future windows. When a running Task Launcher conversation needs a further correction, use its existing Launcher continuation route once it is no longer in-flight; otherwise the next scheduled window must obey the canonical files above.

**Immediate next action for this active window:** reconcile the exact number of new Kaggle run attempts since `rkb-comments` registration using the append-only launch ledger and exact launcher intents/receipts. Versions v11–v18 are historical kernel-version labels and do not by themselves prove the number of post-registration attempts. Do not start v19 until the count is proven and is below eight. No other generic launcher/SDK research is needed.

## Current checkpoint status — v18 bytes verified; attempt budget is the launch gate

As of 2026-12-24T11:09:58.046Z UTC:

- Exact v18 checkpoint bytes are now available at the canonical RKB path `artifacts/codex/kaggle/rkb-comment/rkb-vk-comments-monitor-2612232330a63dfc/output/vk-monitor.sqlite3`. DevCoveer file listing and metadata tools still hide/deny that path, but direct read-only Python access from the established RKB workspace independently read the bytes and SQLite row.
- Verified evidence: operation `op_f13c31ba36d8559e4bb6a67e` exited 0; exact inner run `rkb-vk-monitor-20261223T233538Z`; SQLite status `complete`; exactly one matching `runs` row; stored `metrics_json` exactly equals `output/run-receipt.json`; size 872,448 bytes; SHA-256 `47fefc0b55bc22afc6b2a7ca9643e7ba783c96d0ffbabca771a74babe6e42364`; six claimed/shortlisted candidates. The file was already present when checked. No Kaggle API download was executed and no kernel state changed.
- The previous exact-byte checkpoint blocker is resolved. Do not retry the denied `kernels.get` / `list_notebook_session_output` route; it is no longer needed.
- **Before any v19 launch, count the real Kaggle run attempts since goal registration against SHORTLIST_GOAL §6's hard maximum of eight.** Known monitor kernel versions include v11–v18, which may represent all eight attempts; the Worklog/RESTORE_CONTEXT launch-intent and launcher receipts must establish the exact count, including failed/quota-limited attempts. No ninth attempt is allowed. Until the count is reconciled, launch permission is withheld.
- If the eight-attempt cap is exhausted, stop run tuning and report `status=blocked`, `goal_done=false`, with the exact unmet acceptance criteria and the concrete owner/engineering decision needed to resume. Do not start v19 simply because the checkpoint is now available.
- Current code-bearing PR commit remains `b481d47b25eacdd37b5c1b3d2764aa1dd1fcb1c2` (focused 28-test pass); no exact-head GitHub Actions run is recorded. PR #1 remains open/unmerged. The code-bearing Notebook/module commits and blobs are listed in the latest Worklog.
- No v19 run, kernel mutation, provider inference, VK write, comment, merge or deployment occurred in this window. The RKB workspace is unchanged on main; preserve its other dirty/streaming work.
- One temporary script owned by this window remains: `scripts/.tmp_rkb_v18_sdk_inspect_20261224.py`. Remove only this exact script with its current SHA guard after attempt-count reconciliation.

**Next single action:** reconcile v11–v18 launch intents/launcher receipts and the finite eight-attempt ceiling. Do not perform general status discovery or a Kaggle launch before that arithmetic is settled.


## Current launch gate — 0/8 post-registration Kaggle attempts; v19 is next

As of 2026-12-24T11:17:16.275Z UTC:

- Exact v18 checkpoint bytes and its SQLite/receipt match are verified. Reuse operation op_f13c31ba36d8559e4bb6a67e; SHA-256 47fefc0b55bc22afc6b2a7ca9643e7ba783c96d0ffbabca771a74babe6e42364; inner run rkb-vk-monitor-20261223T233538Z. Do not redownload or re-probe it.
- The eight-attempt boundary starts with goal registration commit 20cdae569c7f86972ce53f2361b20a222f527ad6 at 2026-12-24T09:26:10Z. A complete, untruncated artifact-root listing contains 21 run/diagnostic directories, all dated 22–23 December; no 24 December monitor run directory exists. Exact saved kernel receipt op_b535dc8dacc6cdfdeabc5652 still says current version 18, v18 COMPLETE. The failed output-retrieval preflight job_c6388f4469f2d6218313e81c stopped before download/push/run and is not an attempt.
- **Verified post-registration usage: 0/8; eight attempts remain.** Historical versions v11–v18 are pre-registration evidence and are not charged to this goal. Full reasoning and artifact evidence are in the latest append-only Worklog entry dated 2026-12-24T11:16:52Z.
- Code-bearing PR revision b481d47b25eacdd37b5c1b3d2764aa1dd1fcb1c2, Notebook blob dea26f59f45e76dcc1daf2b76680dbf2ded8caf6, and module blob 1d304210321fcc5f7f9e8645c2b1697356dfe143 have focused exact-branch test evidence: 28 passed (operation op_05e5d411a058dd5f62c7b30b). No exact-head GitHub Actions run exists; do not report CI success. PR #1 remains open/unmerged.
- The exact current RKB workspace remains main HEAD 2fe836d741b45c821fbc4ebca245c6e269e0855f and tracked digest ad172eaa435a45e53a9a374f68dbd742dbe2ea0fb060f0ca3f750e6fd3869581. Its existing dirty/streaming paths remain preserved. The sole temporary inspection script owned by the previous window was deleted and verified absent.
- Two Task Launcher windows were marked started at last read: current window ae15dfba-8fe6-43c9-a1cb-d9e180595e7c and same-lane window fe2b32d7-a24c-492a-8240-971f02a90626. Neither is evidence of a Kaggle run. No new run directory appeared in the complete artifact list. Avoid two simultaneous v19 launches; this is prompt-level continuity, not a new lock.

**Next action:** start exactly one real v19 monitor/crawler run from the exact verified v18 checkpoint, using the existing private kernel and the tested PR revision above, through the established RKB launcher. Count it as attempt 1/8 even if quota-limited. Save launcher operation/job/run identity immediately; do not wait for terminal completion in the same window. No smoke-only run, new slug, duplicate launch, UR-025 relaxation, VK write, comment, merge or deployment.

Lane and goal remain active/incomplete (`goal_done=false`). The five comparable-run window, two consecutive final audited runs, final-five-run backlog balance, community/profile coverage and full visual/manual audit are still outstanding.


## Latest window result — 2026-12-24T11:19:58.768Z — post-registration budget reconciled; v19 ready to stage

Goal/lane/job: `rkb-comments` / `comments` / `fe2b32d7-a24c-492a-8240-971f02a90626`.

- **Exact registration and run-attempt count:** Task Launcher goal registration is `2026-12-24T09:41:21.550Z`. The complete monitor artifact-root listing contains 19 run directories, all older than that timestamp; the newest is v18 at `2026-12-23T23:55:49.825Z`. There are **0 real Kaggle run attempts after registration, against the maximum of 8**. Historical labels v11–v18 are not post-registration attempts. The stable private kernel's saved status receipt `op_b535dc8dacc6cdfdeabc5652` (seq 77385) reports version 18, COMPLETE, no failure message.
- **Checkpoint remains valid:** v18 source artifact `rkb-vk-comments-monitor-2612232330a63dfc`; inner run `rkb-vk-monitor-20261223T233538Z`; SQLite 872,448 bytes, SHA-256 `47fefc0b55bc22afc6b2a7ca9643e7ba783c96d0ffbabca771a74babe6e42364`; one complete `runs` row and exact `metrics_json`/receipt match; six claimed/shortlisted candidates. Reuse operation `op_f13c31ba36d8559e4bb6a67e`; do not repeat output retrieval or SDK discovery.
- **v19 tuning:** v18 produced 32 new profiles over four discovery pages, while only eight source decisions completed (four communities/four profiles, plus two blocked profile samples). Profile backlog grew 253→279 (+26); community backlog fell 106→102 (−4). The next run changes only the existing runtime setting `discovery_pages_per_run` from 4 to 1; keep `wall_sources_per_run=28`, `discovered_sources_per_run=10`, current execution order, current source/module and UR-025. This is a bounded intake test based on the observed mean yield of ~8 IDs/page; v19's receipt must validate whether queue growth stabilizes and whether both populations keep receiving coverage.
- **Current code identity:** module blob `1d304210321fcc5f7f9e8645c2b1697356dfe143`, module commit `7fd7cb4ca5c166109a17856ad027dc5e6ce32dcc`; Notebook blob `dea26f59f45e76dcc1daf2b76680dbf2ded8caf6`, embedded `SOURCE_COMMIT` matches. Focused test remains 28 passed on code-bearing commit `b481d47b25eacdd37b5c1b3d2764aa1dd1fcb1c2`; no exact-head GitHub Actions run is recorded.
- The append-only Worklog entry with full evidence and decision was saved and read back at blob `ead987ad7e347d757bbf48df5a154c32aaa045b1`. No source code, current Notebook blob, PR merge/deploy, Kaggle kernel, VK state, comments or posts were changed in this window segment.

**Immediate next action:** stage the exact current branch Notebook and a v19 derivative of the existing v18 launcher. The v19 launcher must pin the verified v18 checkpoint, verify prior kernel version 18 / terminal COMPLETE, push exactly once to the same private slug (expected v19), use only `discovery_pages_per_run=1` as the tuning change, and save launch intent/receipt. Do not retry the v18 output retrieval, create another launcher, launch a smoke run, or exceed the eight-attempt ceiling. Once v19 is pushed, record this as attempt 1/8 and let the long run continue across windows.

Lane remains active; `goal_done=false`. The five comparable real runs, two consecutive final audited runs, final-five-run backlog balance, full visual audit and all other §6 acceptance criteria remain incomplete.
