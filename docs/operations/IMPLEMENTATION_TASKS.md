# RKB Comments — implementation task registry

**Updated:** 2026-12-27T20:38Z
**Canonical location:** GitHub repository `onedayonemasterpiece/rkb-comment`, default branch `main`; always read/write this file and active packets here, without a branch override. Feature-branch copies are non-authoritative.  
**Scope:** open actionable implementation tasks plus a compact, permanent index of resolved problems and their outcomes for persistent goal `rkb-comments`. This is the single lookup point for both current work and prior decisions; it is not a runtime queue, scheduler, lease, role registry or narrative history log. Detailed evidence remains in each packet, Worklog and linked receipts. The four role owners remain accountable as sponsors; task executors are delegated implementers.

> **Startup rule:** this file and its packets are canonical on GitHub `main` in `onedayonemasterpiece/rkb-comment`; omit `ref` when using GitHub Contents API. Read this registry and the selected packet first as read-only task routing. Before any project action, fully read Slack thread `C0C8RT9JB2P` / root `1798199123.337329` through all pages/cursors, then read `WINDOW_LIFECYCLE_AND_EXECUTION_RELIABILITY.md` and only the first CURRENT OVERRIDE in `RKB_COMMENTS_HANDOFF.md`. This does not require bulk-reading Worklog or historical Restore Context.

## Problem identity and duplicate prevention

Every packet includes a stable human-readable `Problem Key`, normalized problem statement, affected component/scope and recognition clues (symptoms, alternate wording, error signature). The key identifies the underlying problem/outcome, not a window, executor, branch or attempt.

Before starting a new analysis or creating a packet, search both open tasks and the resolved-problem index by key, statement, component, symptoms and error signature, then inspect the closest packet's conclusion/evidence. If it is the same underlying problem, continue/update/reopen it or add a linked follow-up under the same key; do not create a new problem because the wording or executor changed. A materially different root cause, outcome or scope gets a new key. A recurrence after a claimed fix reopens the same key and records the regression.

## Large analytical work is a task

Use task type `INVESTIGATION` for substantial or multi-step analysis that deserves planned ownership and continuity. The packet states one primary question, bounded scope/non-goals, evidence and competing hypotheses, cheapest distinguishing experiments, required findings/decision report, and explicit closure criteria. One investigation may create multiple linked implementation child tasks. Close it `DONE` when the question is answered and all warranted child tasks are registered; close it `NO_CHANGE` only when evidence proves no implementation is warranted. A research plan alone is not a completed result.

## Selection rules

1. Open tasks are every task not in `DONE`, `NO_CHANGE` or `SUPERSEDED`. Choose highest priority first (`P0` before `P1`), then sponsor accountability and available parallel capacity. Do not let a lower-priority READY item displace an overdue Main/PG Notebook P0.
2. `READY` means the implementation packet is complete and must be started by a task-specific one-shot Launcher job. In the creation window (or next eligible window for a pre-existing unlaunched READY row), call `chatgpt_start` once for a distinct executor; record idempotent `request_id`, returned `job_id` and packet link, then set `DISPATCHED`. Mandatory for every `NOTEBOOK_CODE`, `SUPPORTING_CODE` and `RUNTIME_DELIVERY` task, not only parallelizable ones. The creator must not self-execute as substitute. The packet states required executor capabilities; verify the receiving context has those tools and exact worktree access. Device-online status alone is not capability proof. If no executor passes preflight or delivery cannot start, set `BLOCKED` with exact reason/next action. Analysis-only `INVESTIGATION` and sponsor acceptance/review may use recurring-goal windows. If access cannot be confirmed, set `BLOCKED` with the exact capability/access reason and next action; do not self-execute.
3. `DISPATCHED` means an exact Launcher request exists and delivery is unresolved. Reconcile only that job; never duplicate while queued, claimed, sent, uncertain or needs_review. Record request/job IDs and direct chat URL as soon as one exists. While this exact job is pending, the current window may advance another disjoint task, not the same write scope.
4. `IN_PROGRESS` means exact delivery/start is confirmed for a delegated executor, or a recurring goal window has claimed the task and begun its next action. These are separate execution modes; record which one. Task liveness is checked from task-specific Slack evidence, not Launcher state. Evidence <=5 minutes old keeps the overlapping write with that holder; stale evidence permits takeover only after exact operation and same-worktree reconciliation.
5. If a Launcher job reaches `blocked/expired/failed` before delivery, preserve its IDs, correct the exact transport/preflight cause, return the task to `READY` and launch a new one-shot attempt; never substitute self-execution. If delivery was `sent` but the model reaches terminal `blocked/failed`, release the reservation and return to `READY` only when the exact terminal report confirms no project/worktree/artifact/external changes and the complete task thread has no claim/update. Preserve failed job/chat IDs; never retry the same sent request. If any change/outcome is partial/unknown, keep the reservation until a tool-capable successor reconciles exact worktree and external operations. Do not leave a proven no-change failure dormant.
6. Keep four role holders independent from task executors. A task claim is not a role claim; the role sponsor remains accountable. Do not have a delegated executor take the sponsor's role automatically.
7. If a task is `BLOCKED`, inspect its one named blocker and next safe action. If no safe work remains without an owner decision, record the exact decision needed and select another open task.
8. If a task is `VERIFY`, its sponsor performs the specified acceptance checks; do not reopen research unless evidence contradicts the packet.
9. Investigations may close as `NO_CHANGE` only with evidence that no code/runtime change is warranted. If no task is ready, existing role-led product research continues; the registry does not make the team idle.
10. Update status only on task creation, dispatch, claim/takeover, a real state transition, supersession or verified completion. Role heartbeats go to Slack; do not make registry commits for heartbeat-only changes.

## Status definitions

| Status | Meaning | Next action |
|---|---|---|
| `DRAFT` | Packet incomplete; not executable | Complete the missing task specification |
| `READY` | Complete, unowned implementation packet awaiting its mandatory one-shot dispatch | Dispatch one distinct executor through Task Launcher in the same window |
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

Execution modes are shown per row: RKB-PG-001 and RKB-MAIN-001 are recurring-goal windows; RKB-PG-002 was self-executed by a tool-capable persistent-goal window after the prior Фрегат one-shot ended blocked with no changes. These are historical executions under the earlier optional-dispatch rule; do not retroactively dispatch/duplicate tasks already `IN_PROGRESS`/`VERIFY`. Apply mandatory one-shot dispatch to new implementation tasks and unlaunched `READY` tasks going forward. Never infer mode from the existence of a ChatGPT URL.

## Role and task ownership

The four existing roles (Global Driver, PG Steward, FIOO, FQO) remain independent rotating result owners with their existing scopes, Slack liveness/takeover/handoff/focus-rotation/review rules. The registry does not replace their ownership record. Each packet names its role sponsor; a delegated executor owns only the specified task/write scope. The sponsor remains accountable for integration and acceptance.

The 10-minute recurring goal remains the broad product/research driver. It examines the whole system and least-covered bottleneck. When code/runtime change is needed, create a packet; when no change is warranted, record evidence-backed outcome. Every complete implementation packet gets its own task-specific one-shot Launcher job; do not create permanent lanes per ticket. Analysis-only investigations remain in the recurring goal unless separately delegated.

## Active P0 tasks

| ID | Problem Key | Status | Type / priority | Role sponsor | Launcher job / execution | ChatGPT task | Latest task evidence | Target | Packet | Immediate action |
|---|---|---|---|---|---|---|---|---|---|
| `RKB-MAIN-002` | `main.opencode.local-rkb-tool-binding` | `IN_PROGRESS` | `INVESTIGATION` / P0 | Global Driver | Persistent-goal-window investigator `b136126e-6529-4f72-a595-88be8aa9e5b8`; claim Slack `1798403738.395739` (analysis-only; no implementation dispatch) | Current contributor window; role sponsor is the independently held Global Driver | Exact v37 Notebook SHA `581928654ae136bc70b6f4117cac8d276040e10ee49fd7167287c05a04109bae`: `bind_rkb_local_search` is defined but never invoked; `RKB_LOCAL_SEARCH` stays None; `local_rkb_reader_not_bound`; Main metrics show 0 RKB searches / 0 model-originated RKB attempts. Existing PG native tool/CLI and Kaggle kernel-output-to-kernel-source path are identified; runtime mount and Main-local PG bootstrap remain UNKNOWN. | Main kernel `154177798` + related PG kernel `155273942` (read-only investigation) | [RKB-MAIN-002](tasks/RKB-MAIN-002-opencode-local-rkb-tool-binding.md) | Prove output-bundle export and Main `kernel_sources` mount with exact file path/SHA; establish Main-local PG bootstrap and native plugin discovery; then register separate PG-export and Main Notebook implementation children only after the boundary is demonstrated. Do not edit either active Notebook or duplicate the PG v14 run. |
| `RKB-PG-001` | `pg.stagec.latest-mounted-dataset` | `IN_PROGRESS` | `NOTEBOOK_CODE` / P0 | PG Steward | Persistent-goal-window `a5ed63b8-c5de-4f57-83d7-d870b174b6e7`; request `goal-rkb-comments-comments-284`; claim `1798400684.056689`; latest PG heartbeat `1798403322.592479` | Current PG Steward window; Global Driver/Main and FIOO/FQO are separately held by current windows recorded in the P1 packet | Retry5/v13 is terminal ERROR (`Stage0Error: stage0_preparation_failed`) before PostgreSQL; retry6/v14 was pushed exit0 and exact slug readback is still QUEUED, with the Stage0 root fix but static v1190/70039 pins (diagnostic experiment only). Retry7 is built locally and passes compact verifier + 105-test Stage-C suite: Notebook SHA `d22d84ccaf0246aaac4a58fc9a6304b2d2e71e3ad9b76454ddf1e2168e69bc68` (950,825 B), payload SHA `a89dd309c1a61459b893e22bc2b0ec298614b805f7735cea041d0641d17d56a9` (753,724 B), 252 source hashes PASS (4,106,301 B), current CLI pin `d3e4aacaa5d6193084ce6c072619ff0581332a77ffbaf79a1056ea032f482f07`, dynamic two-fixture identity/mismatch tests and secure Stage0 root bootstrap PASS. Sponsor verifier `op_ffc40a2b598539664ae81913`; Stage-C `op_93adbee9f44d3b6aa1e7d340` and independent sponsor rerun `op_76dda3483410afd0f6607e9b`, 105/105. PG-003 consumer is sponsor-verified DONE separately. | PG Lab kernel `155273942` | [RKB-PG-001](tasks/RKB-PG-001-stagec-source-envelope.md) | Observe the SAME v14 kernel to terminal, retrieve its exact logs/output/checkpoint, then push verified retry7 through the existing authenticated `zigomaro` route once that kernel is terminal; no duplicate push/cancel. After retry7 terminal, verify the runtime-mounted manifest/control/archive receipts, Stage0, actual model-originated OpenCode `rkb_search` call → local CLI → real read-only SQL → actual passage/source IDs/provenance and evidence-backed candidate decision. Parent P1 remains open; retry7 not yet pushed. |


## Resolved problem index — permanent compact memory

Keep one compact row for every task/problem that reaches a terminal disposition (`DONE`, `NO_CHANGE` or `SUPERSEDED`). Do not delete resolved rows when the active backlog changes. This is an index, not the detailed history: the packet contains the full question/change and conclusion; Worklog/Slack/provider receipts contain evidence. A task may have several attempts or linked child tasks under one Problem Key.

| Problem Key | Problem / recognition clues | Task / disposition | What was learned or changed | Closure evidence | Residual / non-repeat boundary |
|---|---|---|---|---|---|
| `pg.stagec.latest-mounted-dataset` | Optional Dataset version in local PG snapshot reader blocked latest-mounted snapshots when the provider did not expose a numeric version. | `RKB-PG-003` — `DONE` (supporting-code facet) | `read_snapshot()` accepts absent/null `dataset_version`; if present it must be a true positive integer. Required slug/manifest/generation/base-sequence/timestamp/coverage and unknown-key rejection preserved; existing `rkb_reader`, `REPEATABLE READ READ ONLY`, exact same-transaction `snapshot_guard`, and `fused_search` path retained. | Sponsor-reviewed CLI SHA `d3e4aacaa5d6193084ce6c072619ff0581332a77ffbaf79a1056ea032f482f07`, test SHA `8bd54ddeca6d3296fdefe23174a8dca6b40dceb2ae7986124a1bd02db7a1ad31`; focused 25/25 PASS (`op_93c54c5d3aeb9a2b51c2f785`) and Stage-C 105/105 PASS (`op_76dda3483410afd0f6607e9b`); local retry7 integration and dynamic identity verifier PASS. Sponsor result Slack `1798403228.306729`, packet `RKB-PG-003`. | Parent `RKB-PG-001` remains open: retry7 is built/tested but not pushed while exact PG kernel 155273942 is still QUEUED on v14. No actual same-run passage/source result implied. |
| `main.attachment-audit.numeric-locators` | Main monitor attachment audit did not reliably expose numeric VK owner/post/date locators. | `RKB-MAIN-001` — `DONE` | Main v37 delivered; numeric locator audit and the scoped privacy/reference boundary passed. This task did not authorize broader attachment scrubbing or filter changes. | [Task packet](tasks/RKB-MAIN-001-main-v37-audit-locators.md); terminal v37 bundle, SQLite/checkpoint audit and 151/151 CI + boundary regression receipts recorded in the packet and Worklog. | The eight pending posts identified for a later Main increment are separate follow-up work; do not reopen this completed locator task unless new evidence contradicts its accepted result. |
| `pg.stagec.package-closure` | Proposed shrinking the PG Stage-C source bundle based on a static/AST import-closure estimate. | `RKB-PG-002` — `NO_CHANGE` | The AST closure under-approximated real relative/lazy imports; the exact 252-file SHA-pinned bundle must be preserved. No justified pruning was found. | [Investigation packet](tasks/RKB-PG-002-stagec-package-closure-review.md); AST probe and package-size measurements, reviewer conclusion and supporting Worklog/Slack evidence. | Do not repeat static-only pruning analysis or weaken the 252-file source/hash contract without new runtime import evidence. |

## Execution continuity — tasks must not accumulate

The registry is a work index, not a holding pen. Each recurring window has an execution obligation:
- Start with the highest-priority actionable task. Check whether it is genuinely owned, whether its exact Launcher job has been delivered/started, and whether its task-specific evidence is <=5m old.
- An unlaunched `READY` implementation task must be dispatched through a task-specific one-shot Launcher job; the current window must not claim/self-execute it as substitute. Record `request_id`/`job_id` and set `DISPATCHED`. If executor/transport preflight fails, set `BLOCKED` with exact reason/next action. Analysis-only INVESTIGATION and sponsor acceptance may continue in recurring goal.
- If a new one-shot job is only `queued/claimed`, never submit another. Keep its exact row `DISPATCHED`, poll/reconcile it, and progress the next disjoint task meanwhile.
- If delivery is confirmed `sent` but the model has not started, retain the exact job and reconcile; do not duplicate. If proven `blocked/expired/failed` before delivery, preserve IDs, correct the exact cause, return to `READY` and start a new one-shot; do not self-execute as substitute.
- A task-specific Slack claim/heartbeat older than 5 minutes is takeover-eligible. Reconcile the external operation and continue the existing worktree; never restart the work from a fresh checkout just because its previous window ended.
- `VERIFY` requires sponsor acceptance work. `BLOCKED` requires a concrete blocker, the next observable condition and a safe disjoint task while waiting.
- No actionable `READY` task should survive a complete 10-minute goal cycle without being claimed or dispatched when capacity exists. If capacity genuinely does not exist, record the exact reason and the next action; do not silently defer it.
- Every window reports one of: implementation/test result; investigation result with evidence; verified runtime delivery/readback; acceptance result; or precise blocker plus the next executable action. A status scan or plan alone is not progress.

## Completion rule

A task is `DONE` only when its packet's full acceptance criteria are backed by exact implementation/evidence, tests where applicable, provider/operation receipts and real readback. An investigation may close as `NO_CHANGE` only with evidence. A plan, handoff, documentation-only change, local test pass, build, provider `COMPLETE` or pushed version alone is not enough.

The registry keeps all open tasks and a permanent compact resolved-problem index; never remove a terminal row merely because it is old. Append detailed measurements/chronology to `RKB_COMMENTS_WORKLOG.md`; keep the active cross-task override in `RKB_COMMENTS_HANDOFF.md`. Do not duplicate the complete history in the index.
