# RKB Comments — implementation task registry

**Updated:** 2026-12-27T17:56:48.000Z  
**Canonical location:** GitHub repository `onedayonemasterpiece/rkb-comment`, default branch `main`; always read/write this file and active packets here, without a branch override. Feature-branch copies are non-authoritative.  
**Scope:** current actionable implementation tasks for persistent goal `rkb-comments`. This is a static Markdown index of work packets, not a runtime queue, scheduler, lease, role registry or history log. The four role owners remain accountable as sponsors; task executors are delegated implementers.

> **Startup rule:** this file and its packets are canonical on GitHub `main` in `onedayonemasterpiece/rkb-comment`; omit `ref` when using GitHub Contents API. Read this registry and the selected packet first as read-only task routing. Before any project action, fully read Slack thread `C0C8RT9JB2P` / root `1798199123.337329` through all pages/cursors, then read `WINDOW_LIFECYCLE_AND_EXECUTION_RELIABILITY.md` and only the first CURRENT OVERRIDE in `RKB_COMMENTS_HANDOFF.md`. This does not require bulk-reading Worklog or historical Restore Context.

## Selection rules

1. Open tasks are every task not in `DONE`, `NO_CHANGE` or `SUPERSEDED`. Choose highest priority first (`P0` before `P1`), then sponsor accountability and available parallel capacity. Do not let a lower-priority READY item displace an overdue Main/PG Notebook P0.
2. `READY` means immediately claimable, not "waiting for Launcher". For each READY task, the current eligible goal window must either (a) dispatch exactly one one-shot job to a distinct executor that can start promptly, or (b) claim and begin the concrete packet action itself in the same window. The Launcher is a parallelization option, not an approval gate. If no independent executor is available, current window self-executes. Before dispatch, the packet must state required executor capabilities; verify that the selected ChatGPT context has those tools and can access the exact target worktree. Device-online status alone is not capability proof. If access cannot be confirmed, the current window self-executes or chooses a confirmed executor.
3. `DISPATCHED` means an exact Launcher request exists and delivery is unresolved. Reconcile only that job; never duplicate while queued, claimed, sent, uncertain or needs_review. Record request/job IDs and direct chat URL as soon as one exists. While this exact job is pending, the current window may advance another disjoint task, not the same write scope.
4. `IN_PROGRESS` means exact delivery/start is confirmed for a delegated executor, or a recurring goal window has claimed the task and begun its next action. These are separate execution modes; record which one. Task liveness is checked from task-specific Slack evidence, not Launcher state. Evidence <=5 minutes old keeps the overlapping write with that holder; stale evidence permits takeover only after exact operation and same-worktree reconciliation.
5. If a Launcher job reaches `blocked/expired/failed` before delivery, return the task to `READY`. If delivery was `sent` but the model reaches terminal `blocked/failed`, release the reservation and return to `READY` only when the exact terminal report confirms no project/worktree/artifact/external changes and the complete task thread has no claim/update. Preserve the failed job/chat IDs; never retry the same sent request. If any change or outcome is partial/unknown, keep the reservation until a tool-capable successor reconciles the exact worktree and external operations. Do not leave a proven no-change failure dormant.
6. Keep four role holders independent from task executors. A task claim is not a role claim; the role sponsor remains accountable. Do not have a delegated executor take the sponsor's role automatically.
7. If a task is `BLOCKED`, inspect its one named blocker and next safe action. If no safe work remains without an owner decision, record the exact decision needed and select another open task.
8. If a task is `VERIFY`, its sponsor performs the specified acceptance checks; do not reopen research unless evidence contradicts the packet.
9. Investigations may close as `NO_CHANGE` only with evidence that no code/runtime change is warranted. If no task is ready, existing role-led product research continues; the registry does not make the team idle.
10. Update status only on task creation, dispatch, claim/takeover, a real state transition, supersession or verified completion. Role heartbeats go to Slack; do not make registry commits for heartbeat-only changes.

## Status definitions

| Status | Meaning | Next action |
|---|---|---|
| `DRAFT` | Packet incomplete; not executable | Complete the missing task specification |
| `READY` | Self-contained, unowned and immediately claimable | Current window self-executes or dispatches one distinct executor in the same window |
| `DISPATCHED` | Exact one-shot job exists; delivery unresolved | Poll that job only; work a disjoint task while pending; restore READY only after proven unsent failure/expiry |
| `IN_PROGRESS` | Direct goal-window or delivered one-shot executor has claimed and begun work | Check task-specific Slack liveness; continue or take over the same worktree after >5m stale evidence |
| `BLOCKED` | A named external event/decision blocks the next step | Do safe independent work; resume when resolved |
| `VERIFY` | Implementation is present; acceptance remains | Sponsor performs the exact acceptance/readback; do not park the task |
| `DONE` | Every packet acceptance criterion is evidenced | No further action unless reopened by new evidence |
| `NO_CHANGE` | Investigation proved no implementation is warranted | Retain evidence; no artificial code change |
| `SUPERSEDED` | Replaced by a linked task | Continue the replacement |

## Reading Launcher/chat state correctly

A row records four separate signals; never compress them into one status:

- **Task status** is the registry lifecycle above.
- **Launcher delivery** is the exact job's `queued/claimed/sent/blocked/expired/needs_review/failed` state.
- **ChatGPT execution** is `not_started/started/progress/done/failed/blocked`, with its own last-report time.
- **Role ownership** is the named role's Slack CLAIM/HEARTBEAT/HANDOFF evidence. Provider kernel/version/run state is a fifth, independent lifecycle.

For every Launcher-dispatched task retain: idempotent `request_id`, `job_id`, delivery state, `model_status`/last report, `chat_id`, direct `chat_url`, execution mode (`one-shot` or `persistent-goal-window`) and latest task-specific Slack evidence ts. Link the ChatGPT conversation directly in the row. A chat URL proves where to inspect the conversation, not that its task is complete. A goal-window job that takes over a task must be labelled `persistent-goal-window`, never misrepresented as a one-shot ticket dispatch.

Execution modes are shown per row: RKB-PG-001 and RKB-MAIN-001 are recurring-goal windows; RKB-PG-002 is a one-shot executor dispatched to Фрегат. Never infer execution mode from the existence of a ChatGPT URL.

## Role and task ownership

The four existing roles (Global Driver, PG Steward, FIOO, FQO) remain independent rotating result owners with their existing scopes, Slack liveness/takeover/handoff/focus-rotation/review rules. The registry does not replace their ownership record. Each packet names its role sponsor; a delegated executor owns only the specified task/write scope. The sponsor remains accountable for integration and acceptance.

The 10-minute recurring goal remains the broad product/research driver. It must keep examining the whole system and the least-covered bottleneck. When evidence proves code/runtime change is needed, create a packet; when no change is warranted, record the evidence-backed result without manufacturing a task. One-shot Task Launcher jobs are created only for complete, parallelizable READY packets; do not create permanent lanes per ticket.

## Active P0 tasks

| ID | Status | Type / priority | Role sponsor | Launcher job / execution | ChatGPT task | Latest task evidence | Target | Packet | Immediate action |
|---|---|---|---|---|---|---|---|---|---|
| `RKB-PG-001` | `IN_PROGRESS` | `NOTEBOOK_CODE` / P0 | PG Steward | `persistent-goal-window`; delivery `sent`; request `goal-rkb-comments-comments-271`; job [`6afd836e-47f8-4ddc-9858-06f923a776b8`](https://chatgpt.com/c/6b314a2c-7468-83eb-aee3-df0edc26e2da) | [Open current PG Steward takeover chat](https://chatgpt.com/c/6b314a2c-7468-83eb-aee3-df0edc26e2da) | `[TAKEOVER]` `[ROLE CLAIM PG Steward]` `[TASK CLAIM RKB-PG-001]` Slack ts `1798392856.278419` (17:34:16.278Z), persistent-goal-window job `6afd836e-47f8-4ddc-9858-06f923a776b8`; continuing exact existing worktree/HEAD. Retry3 candidate verifier passed: Notebook 949,638B (≤1,000,000), SHA256 `78c1411b9a27484f7d135f9fb8e90a869ad86ffef407967657c8438d446d82d9`, 252 source hashes/round-trip and tamper regression PASS. A subsequent suite run failed at collection only because direct pytest omitted repo `src` path; use existing `artifacts/run_pg_stagec_suites.py`, which prepends `src`. | PG Lab kernel `155273942` | [RKB-PG-001](tasks/RKB-PG-001-stagec-source-envelope.md) | Run the existing six-suite Stage0/Dataset/session/OpenCode/PG-CLI regression runner; then verify exact launch-intent/source pins and reconcile official Kaggle version/readback before one changed-version push. Never push until all guards pass. |
| `RKB-MAIN-001` | `VERIFY` | `NOTEBOOK_CODE` / P0 | Global Driver | `persistent-goal-window`; delivery `sent`; request `goal-rkb-comments-comments-263`; job [`544bbeac-0a49-4d16-80fe-43ca46d610e9`](https://chatgpt.com/c/6b3139b3-891c-83eb-a166-04ba76f64744) | [Open Main executor chat](https://chatgpt.com/c/6b3139b3-891c-83eb-a166-04ba76f64744) | Slack heartbeat ts `1798391780.925009` (17:16:20.925Z); exact Main v37 watcher poll #35 at 17:15:56.807Z remains RUNNING/no failure. Live at this snapshot. | Main kernel `154177798` | [RKB-MAIN-001](tasks/RKB-MAIN-001-main-v37-audit-locators.md) | Continue exact v37 watcher `job_3d5d8131d82ac0aeecdd8598` / `op_408d7bfd7221be487c68cb5c` to terminal; verify five outputs + numeric audit locators/sanitizer + SQLite/checkpoint metrics. No duplicate push. |

## Independent review tasks

These tasks do not displace either overdue Notebook P0. They may execute in parallel only when their read/write scope is genuinely disjoint.

| ID | Status | Type / priority | Role sponsor | Launcher job / execution | ChatGPT task | Latest evidence | Packet | Immediate action |
|---|---|---|---|---|---|---|---|---|
| `RKB-PG-002` | `IN_PROGRESS` | `INVESTIGATION` / P1 | PG Steward | `persistent-goal-window`; delivery `started`; request `goal-rkb-comments-comments-271`; job [`6afd836e-47f8-4ddc-9858-06f923a776b8`](https://chatgpt.com/c/6b314a2c-7468-83eb-aee3-df0edc26e2da) | [Open current read-only closure-review chat](https://chatgpt.com/c/6b314a2c-7468-83eb-aee3-df0edc26e2da) | `[TASK CLAIM RKB-PG-002]` Slack ts `1798394208.253699` (17:56:48.253Z). Preflight: full canonical Slack thread 1,261 unique messages/has_more=false; GitHub main+packet and exact DevCoveer read-only project/worktree access confirmed. Worktree `/home/dev/projects/mira-rkb-local-binding-20261206`, branch `chatgpt/rkb-pg-opencode-stage-c-20261227`, HEAD `8b8da6965f7f957b0dec6369b99e2e325287499b`, tracked digest `74792692a71f24a34ce1f4a8678b5a280b80851f4a5dde0a708e5afe4a605263`; all dirty/untracked preserved. Read-only reviewer only; does not take PG Steward role or touch separate CLI package writer. | [RKB-PG-002](docs/operations/tasks/RKB-PG-002-stagec-package-closure-review.md) | Trace exact current Stage-C Notebook/CLI entrypoint, eager/lazy/dynamic imports and source-manifest edges; challenge 9-module probe vs 252-file bundle; report evidence/UNKNOWNs and one minimal next test, with no writes. |



## Execution continuity — tasks must not accumulate

The registry is a work index, not a holding pen. Each recurring window has an execution obligation:
- Start with the highest-priority actionable task. Check whether it is genuinely owned, whether its exact Launcher job has been delivered/started, and whether its task-specific evidence is <=5m old.
- An unlaunched `READY` task may be taken directly by the current window. Claim it in Slack, change the row to `IN_PROGRESS` on main and execute the packet's next concrete action. A one-shot job is used only when a distinct executor creates useful parallelism.
- If a new one-shot job is only `queued/claimed`, never submit another. Keep its exact row `DISPATCHED`, poll/reconcile it, and progress the next disjoint task meanwhile.
- If delivery is confirmed `sent` but the model has not started, retain the exact job and reconcile; do not create a duplicate. If the job is proven `blocked/expired/failed` before delivery, return the row to `READY` and self-execute or dispatch once.
- A task-specific Slack claim/heartbeat older than 5 minutes is takeover-eligible. Reconcile the external operation and continue the existing worktree; never restart the work from a fresh checkout just because its previous window ended.
- `VERIFY` requires sponsor acceptance work. `BLOCKED` requires a concrete blocker, the next observable condition and a safe disjoint task while waiting.
- No actionable `READY` task should survive a complete 10-minute goal cycle without being claimed or dispatched when capacity exists. If capacity genuinely does not exist, record the exact reason and the next action; do not silently defer it.
- Every window reports one of: implementation/test result; investigation result with evidence; verified runtime delivery/readback; acceptance result; or precise blocker plus the next executable action. A status scan or plan alone is not progress.

## Completion rule

A task is `DONE` only when its packet's full acceptance criteria are backed by exact implementation/evidence, tests where applicable, provider/operation receipts and real readback. An investigation may close as `NO_CHANGE` only with evidence. A plan, handoff, documentation-only change, local test pass, build, provider `COMPLETE` or pushed version alone is not enough.

The registry is current-state only. Append historical measurements and decisions to `RKB_COMMENTS_WORKLOG.md`; keep the active cross-task override in `RKB_COMMENTS_HANDOFF.md`. Never duplicate the complete history here.
