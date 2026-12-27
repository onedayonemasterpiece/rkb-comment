# RKB Comments — implementation task registry

**Updated:** 2026-12-27T17:10:52.008Z  
**Scope:** current actionable implementation tasks for persistent goal `rkb-comments`. This is a static Markdown index of work packets, not a runtime queue, scheduler, lease, role registry or history log. The four role owners remain accountable as sponsors; task executors are delegated implementers.

> **Startup rule:** read this registry and the selected packet first as read-only task routing. Before any project action, fully read Slack thread `C0C8RT9JB2P` / root `1798199123.337329` through all pages/cursors, then read `WINDOW_LIFECYCLE_AND_EXECUTION_RELIABILITY.md` and only the first CURRENT OVERRIDE in `RKB_COMMENTS_HANDOFF.md`. This does not require bulk-reading Worklog or historical Restore Context.

## Selection rules

1. Open tasks are every task not in `DONE`, `NO_CHANGE` or `SUPERSEDED`. Choose highest priority first (`P0` before `P1`), then role sponsorship and available parallel capacity.
2. If a task is `READY`, its role sponsor either implements it or dispatches one one-shot Task Launcher job to an independent executor. A dispatched task must be self-contained and include exact write scope and acceptance; do not create a recurring launcher lane for the task.
3. `DISPATCHED` means a Launcher job/request exists but delivery is unresolved. Poll/reconcile that exact job; never duplicate while sent, uncertain or needs_review. Store the request ID, job ID and ChatGPT chat URL when available.
4. `IN_PROGRESS` means exact delivery and executor start are confirmed. Assess task-owner liveness separately: only a task-specific evidence-bearing Slack update ≤5 minutes old keeps the overlapping write with that holder. A stale claim or explicit handoff without successor makes it takeover-eligible after exact external operation/worktree reconciliation. Launcher/model status alone does not renew ownership.
5. Keep four role holders independent from task executors. A task claim is not a role claim; the role sponsor remains accountable. Do not have a delegated executor take the sponsor's role automatically.
6. If a task is `BLOCKED`, inspect its one named blocker and next safe action. If no safe work remains without an owner decision, record the exact decision needed and select another open task.
7. If a task is `VERIFY`, its sponsor performs the specified acceptance checks; do not reopen research unless evidence contradicts the packet.
8. Investigations may close as `NO_CHANGE` only with evidence that no code/runtime change is warranted. If no task is ready, existing role-led product research continues; the registry does not make the team idle.
9. Update status only on task creation, dispatch, claim/takeover, a real state transition, supersession or verified completion. Role heartbeats go to Slack; do not make registry commits for heartbeat-only changes.

## Status definitions

| Status | Meaning | Next action |
|---|---|---|
| `DRAFT` | Packet incomplete; not executable | Complete the missing task specification |
| `READY` | Self-contained packet and acceptance criteria are ready | Sponsor implements or dispatches one executor |
| `DISPATCHED` | One-shot Launcher job exists; delivery unresolved | Reconcile that exact job; never duplicate |
| `IN_PROGRESS` | Exact delivery and executor start are confirmed | Check Slack task liveness and continue or take over |
| `BLOCKED` | A named external event/decision blocks the next step | Do safe independent work; resume when resolved |
| `VERIFY` | Implementation is present; acceptance remains | Sponsor runs exact acceptance/readback |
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

At this snapshot, both linked task conversations below were created by the recurring goal. They are separate ChatGPT conversations, but neither is a one-shot task dispatch. Future one-shot executors must be labelled explicitly.

## Role and task ownership

The four existing roles (Global Driver, PG Steward, FIOO, FQO) remain independent rotating result owners with their existing scopes, Slack liveness/takeover/handoff/focus-rotation/review rules. The registry does not replace their ownership record. Each packet names its role sponsor; a delegated executor owns only the specified task/write scope. The sponsor remains accountable for integration and acceptance.

The 10-minute recurring goal remains the broad product/research driver. It must keep examining the whole system and the least-covered bottleneck. When evidence proves code/runtime change is needed, create a packet; when no change is warranted, record the evidence-backed result without manufacturing a task. One-shot Task Launcher jobs are created only for complete, parallelizable READY packets; do not create permanent lanes per ticket.

## Active P0 tasks

| ID | Status | Type / priority | Role sponsor | Launcher job / execution | ChatGPT task | Latest task evidence | Target | Packet | Immediate action |
|---|---|---|---|---|---|---|---|---|---|
| `RKB-PG-001` | `BLOCKED` | `NOTEBOOK_CODE` / P0 | PG Steward | `persistent-goal-window`; delivery `sent`; request `goal-rkb-comments-comments-268`; executor job `5de53e8c-7ac3-4883-bf47-6d173720db91` | [Current PG executor](https://chatgpt.com/c/6b314448-3f90-83eb-b6b9-dcfde92f5bc6) | Takeover after stale c606 evidence; Slack takeover ts `1798393310.792929`. No RUNNING same-target DevCoveer job. Local compact retry3 candidate accepted by verifier at 949,638 B; 252 source hashes and 93 existing tests PASS; exact launch intent is prepared_not_pushed. | PG Lab kernel `155273942` | [RKB-PG-001](tasks/RKB-PG-001-stagec-source-envelope.md) | Blocked only on a version-bearing current kernel readback via official `zigomaro` Kaggle route: CLI shows COMPLETE / lastRunTime `2026-12-27T10:02:52.760000` but no version integer. Do not push until exact next version is derivable; then dispatch once and prove same-run Stage-C passage/source IDs |
| `RKB-MAIN-001` | `IN_PROGRESS` | `NOTEBOOK_CODE` / P0 | Global Driver | existing Global Driver sponsor; current executor update ts `1798393680.900899` | [Open Main executor chat](https://chatgpt.com/c/6b3139b3-891c-83eb-a166-04ba76f64744) | v37 watcher terminal COMPLETE; five outputs + SQLite integrity/metrics + 4/4 exact preview claims verified. Recursive audit found 5 residual attachment `url` fields (4 audio, 1 link) in nested copy_history/source_samples; all numeric locators are integers, but sanitizer acceptance FAIL. No newer owner update after this verification message. | Main kernel `154177798` | [RKB-MAIN-001](tasks/RKB-MAIN-001-main-v37-audit-locators.md) | Global Driver: extend the existing attachment sanitizer recursively across posts, copy_history and source_samples; add regression for nested audio/link records; then build/push one changed version and reverify exact audit has numeric locator fields and zero URL/access_key/caption/description/media content. v37 run also had 9 triage errors and zero RKB search requests; candidate-level PG evidence remains separate |

## Independent review tasks

These tasks do not displace either overdue Notebook P0. They may execute in parallel only when their read/write scope is genuinely disjoint.

| ID | Status | Type / priority | Role sponsor | Launcher job / execution | ChatGPT task | Latest evidence | Packet | Immediate action |
|---|---|---|---|---|---|---|---|---|
| `RKB-PG-002` | `DISPATCHED` | `INVESTIGATION` / P1 | PG Steward | One-shot job `b5da17f5-efe8-4a5c-b5ec-5403e387c804`; request `rkb-pg-002-stagec-package-closure-review-20261227`; device `Фрегат`; delivery `queued`; execution `not_started`; `chat_id/chat_url` pending | Not yet delivered; poll exact job | Added as bounded read-only independent review; no role claim and no source writer | [RKB-PG-002](tasks/RKB-PG-002-stagec-package-closure-review.md) | Reconcile this exact Launcher job until sent/terminal, then inspect its linked chat. Do not duplicate. On delivery, claim as contributor and trace Stage-C entrypoint/import closure; produce exact required-file/hash evidence and a reproducible size projection or UNKNOWN plus one distinguishing test. |

## Completion rule

A task is `DONE` only when its packet's full acceptance criteria are backed by exact implementation/evidence, tests where applicable, provider/operation receipts and real readback. An investigation may close as `NO_CHANGE` only with evidence. A plan, handoff, documentation-only change, local test pass, build, provider `COMPLETE` or pushed version alone is not enough.

The registry is current-state only. Append historical measurements and decisions to `RKB_COMMENTS_WORKLOG.md`; keep the active cross-task override in `RKB_COMMENTS_HANDOFF.md`. Never duplicate the complete history here.
