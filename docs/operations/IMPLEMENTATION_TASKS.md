# RKB Comments — implementation task registry

**Updated:** 2026-12-27T16:51:25.530Z  
**Scope:** current actionable implementation tasks for persistent goal `rkb-comments`. This is a static Markdown index of work packets, not a runtime queue, scheduler, lease, role registry or history log. The four role owners remain accountable as sponsors; task executors are delegated implementers.

> **Startup rule:** read this file first, then read only the packet for the selected task. Do not read the complete Slack thread, Worklog, Handoff or Restore Context before choosing work.

## Selection rules

1. Open tasks are every task not in `DONE`, `NO_CHANGE` or `SUPERSEDED`. Choose the highest priority first (`P0` before `P1`), then consider role sponsorship and available parallel capacity.
2. If a task is `READY`, the role sponsor either implements it or dispatches one one-shot Task Launcher job to an independent executor. A dispatched task must be self-contained and include exact write scope and acceptance; do not create a recurring launcher lane for the task.
3. `DISPATCHED` means a Launcher job/request exists but delivery is unresolved. Poll/reconcile that exact job; never duplicate while sent, uncertain or needs_review. Change to `IN_PROGRESS` only after exact delivery and executor start are confirmed.
4. If a task is `IN_PROGRESS`, inspect only the exact task claim and replies since its recorded Slack evidence timestamp. A task-specific evidence-bearing update no more than 5 minutes old means the executor is live: do not overlap its target; choose another task. More than 5 minutes without evidence, or explicit handoff without successor, makes it takeover-eligible. Before takeover, reconcile the exact external job/operation and continue the existing worktree/candidate.
5. If a task is `BLOCKED`, inspect its one named blocker and next safe action. If no safe work remains without an owner decision, record the exact decision needed and select another open task. The sponsor role owner remains accountable.
6. If a task is `VERIFY`, the sponsor performs its specified acceptance checks; do not reopen research unless the evidence contradicts the packet.
7. Investigations may close as `NO_CHANGE` only with evidence that no code/runtime change is warranted. If no task is ready, existing role-led product research continues; the registry does not make the team idle.
8. Update status only on task creation, dispatch, claim/takeover, a real state transition, supersession or verified completion. Role heartbeats go to Slack; do not make registry commits for heartbeat-only changes.

## Status definitions

| Status | Meaning | Next action |
|---|---|---|
| `DRAFT` | Packet incomplete; not executable | Complete the missing task specification |
| `READY` | Self-contained packet and acceptance criteria are ready | Sponsor implements or dispatches one executor |
| `DISPATCHED` | One-shot Launcher job exists; delivery unresolved | Reconcile that exact job; never duplicate |
| `IN_PROGRESS` | Executor delivery/start confirmed | Check task-specific liveness; continue or take over |
| `BLOCKED` | A named external event/decision blocks the next step | Do safe independent work; resume when resolved |
| `VERIFY` | Implementation is present; acceptance remains | Sponsor runs exact acceptance/readback |
| `DONE` | Every packet acceptance criterion is evidenced | No further action unless reopened by new evidence |
| `NO_CHANGE` | Investigation proved no implementation is warranted | Retain evidence; no artificial code change |
| `SUPERSEDED` | Replaced by a linked task | Continue the replacement |

## Role and task ownership

The four existing roles (Global Driver, PG Steward, FIOO, FQO) remain independent rotating result owners with their existing Slack liveness/takeover/handoff rules. The registry does not replace their ownership record. Each packet names its role sponsor; a delegated executor owns only the specified task/write scope. The sponsor remains accountable for integration and acceptance.

The 10-minute recurring goal remains the broad product/research driver. When evidence proves code/runtime change is needed, create a packet; when no change is warranted, record the evidence-backed result without manufacturing a task. One-shot Task Launcher jobs are created only for complete, parallelizable READY packets; do not create permanent lanes per ticket.

## Active P0 tasks

| ID | Status | Type | Role sponsor / executor evidence | Target | Packet | Immediate action |
|---|---|---|---|---|---|---|
| `RKB-PG-001` | `IN_PROGRESS` | `NOTEBOOK_CODE` | PG Steward sponsor; executor window `5de53e8c-7ac3-4883-bf47-6d173720db91`; takeover claim Slack ts `1798390262.220349` (2026-12-27 16:51:02Z) | PG Lab kernel `155273942` | [RKB-PG-001](tasks/RKB-PG-001-stagec-source-envelope.md) | Fix the stale source-manifest/bundle accounting blocking the exact size probe; prove lossless 252-file hashes, measure the complete Notebook, then make the smallest runtime-preserving reduction needed to meet 1,000,000 bytes |
| `RKB-MAIN-001` | `VERIFY` | `NOTEBOOK_CODE` | Global Driver sponsor / Launcher job `544bbeac-0a49-4d16-80fe-43ca46d610e9`; latest task evidence ts `1798390072.154549` (16:47:52.154549Z) | Main kernel `154177798` | [RKB-MAIN-001](tasks/RKB-MAIN-001-main-v37-audit-locators.md) | Continue exact v37 watcher `job_3d5d8131d82ac0aeecdd8598` to terminal; verify five outputs + numeric audit locators/sanitizer + checkpoint |

## Completion rule

A task is `DONE` only when its packet's full acceptance criteria are backed by exact implementation/evidence, tests where applicable, provider/operation receipts and real readback. An investigation may close as `NO_CHANGE` only with evidence. A plan, handoff, documentation-only change, local test pass, build, provider `COMPLETE` or pushed version alone is not enough.

The registry is current-state only. Append historical measurements and decisions to `RKB_COMMENTS_WORKLOG.md`; keep the active cross-task override in `RKB_COMMENTS_HANDOFF.md`. Never duplicate the complete history here.
