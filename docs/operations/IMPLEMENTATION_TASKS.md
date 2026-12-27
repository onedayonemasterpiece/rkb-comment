# RKB Comments — implementation task registry

**Updated:** 2026-12-27T17:04:15.000Z  
**Scope:** current actionable implementation tasks for persistent goal \`rkb-comments\`. This is a static Markdown index of work packets, not a runtime queue, scheduler, lease, role registry or history log. The four role owners remain accountable as sponsors; task executors are delegated implementers.

> **Startup rule:** read this registry and the selected packet first as read-only task routing. Before any project action, fully read Slack thread \`C0C8RT9JB2P\` / root \`1798199123.337329\` through all pages/cursors, then read \`WINDOW_LIFECYCLE_AND_EXECUTION_RELIABILITY.md\` and only the first CURRENT OVERRIDE in \`RKB_COMMENTS_HANDOFF.md\`. This does not require bulk-reading Worklog or historical Restore Context.

## Selection rules

1. Open tasks are every task not in \`DONE\`, \`NO_CHANGE\` or \`SUPERSEDED\`. Choose highest priority first (\`P0\` before \`P1\`), then role sponsorship and available parallel capacity.
2. If a task is \`READY\`, its role sponsor either implements it or dispatches one one-shot Task Launcher job to an independent executor. A dispatched task must be self-contained and include exact write scope and acceptance; do not create a recurring launcher lane for the task.
3. \`DISPATCHED\` means a Launcher job/request exists but delivery is unresolved. Poll/reconcile that exact job; never duplicate while sent, uncertain or needs_review. Store the request ID, job ID and ChatGPT chat URL when available.
4. \`IN_PROGRESS\` means exact delivery and executor start are confirmed. Assess task-owner liveness separately: only a task-specific evidence-bearing Slack update ≤5 minutes old keeps the overlapping write with that holder. A stale claim or explicit handoff without successor makes it takeover-eligible after exact external operation/worktree reconciliation. Launcher/model status alone does not renew ownership.
5. Keep four role holders independent from task executors. A task claim is not a role claim; the role sponsor remains accountable. Do not have a delegated executor take the sponsor's role automatically.
6. If a task is \`BLOCKED\`, inspect its one named blocker and next safe action. If no safe work remains without an owner decision, record the exact decision needed and select another open task.
7. If a task is \`VERIFY\`, its sponsor performs the specified acceptance checks; do not reopen research unless evidence contradicts the packet.
8. Investigations may close as \`NO_CHANGE\` only with evidence that no code/runtime change is warranted. If no task is ready, existing role-led product research continues; the registry does not make the team idle.
9. Update status only on task creation, dispatch, claim/takeover, a real state transition, supersession or verified completion. Role heartbeats go to Slack; do not make registry commits for heartbeat-only changes.

## Status definitions

| Status | Meaning | Next action |
|---|---|---|
| \`DRAFT\` | Packet incomplete; not executable | Complete the missing task specification |
| \`READY\` | Self-contained packet and acceptance criteria are ready | Sponsor implements or dispatches one executor |
| \`DISPATCHED\` | One-shot Launcher job exists; delivery unresolved | Reconcile that exact job; never duplicate |
| \`IN_PROGRESS\` | Exact delivery and executor start are confirmed | Check Slack task liveness and continue or take over |
| \`BLOCKED\` | A named external event/decision blocks the next step | Do safe independent work; resume when resolved |
| \`VERIFY\` | Implementation is present; acceptance remains | Sponsor runs exact acceptance/readback |
| \`DONE\` | Every packet acceptance criterion is evidenced | No further action unless reopened by new evidence |
| \`NO_CHANGE\` | Investigation proved no implementation is warranted | Retain evidence; no artificial code change |
| \`SUPERSEDED\` | Replaced by a linked task | Continue the replacement |

## Reading Launcher/chat state correctly

A row records four separate signals; never compress them into one status:

- **Task status** is the registry lifecycle above.
- **Launcher delivery** is the exact job's \`queued/claimed/sent/blocked/expired/needs_review/failed\` state.
- **ChatGPT execution** is \`not_started/started/progress/done/failed/blocked\`, with its own last-report time.
- **Role ownership** is the named role's Slack CLAIM/HEARTBEAT/HANDOFF evidence. Provider kernel/version/run state is a fifth, independent lifecycle.

For every Launcher-dispatched task retain: idempotent \`request_id\`, \`job_id\`, delivery state, \`model_status\`/last report, \`chat_id\`, direct \`chat_url\`, execution mode (\`one-shot\` or \`persistent-goal-window\`) and latest task-specific Slack evidence ts. Link the ChatGPT conversation directly in the row. A chat URL proves where to inspect the conversation, not that its task is complete. A goal-window job that takes over a task must be labelled \`persistent-goal-window\`, never misrepresented as a one-shot ticket dispatch.

At this snapshot, both linked task conversations below were created by the recurring goal. They are separate ChatGPT conversations, but neither is a one-shot task dispatch. Future one-shot executors must be labelled explicitly.

## Role and task ownership

The four existing roles (Global Driver, PG Steward, FIOO, FQO) remain independent rotating result owners with their existing scopes, Slack liveness/takeover/handoff/focus-rotation/review rules. The registry does not replace their ownership record. Each packet names its role sponsor; a delegated executor owns only the specified task/write scope. The sponsor remains accountable for integration and acceptance.

The 10-minute recurring goal remains the broad product/research driver. It must keep examining the whole system and the least-covered bottleneck. When evidence proves code/runtime change is needed, create a packet; when no change is warranted, record the evidence-backed result without manufacturing a task. One-shot Task Launcher jobs are created only for complete, parallelizable READY packets; do not create permanent lanes per ticket.

## Active P0 tasks

| ID | Status | Type / priority | Role sponsor | Launcher job / execution | ChatGPT task | Latest task evidence | Target | Packet | Immediate action |
|---|---|---|---|---|---|---|---|---|---|
| \`RKB-PG-001\` | \`IN_PROGRESS\` | \`NOTEBOOK_CODE\` / P0 | PG Steward | \`persistent-goal-window\`; delivery \`sent\`; request \`goal-rkb-comments-comments-267\`; job [\`5de53e8c-7ac3-4883-bf47-6d173720db91\`](https://chatgpt.com/c/6b314079-f9bc-83eb-9358-407148e72205) | [Open PG executor chat](https://chatgpt.com/c/6b314079-f9bc-83eb-9358-407148e72205) | Slack claim ts \`1798390262.220349\` (16:51:02.220Z); no later PG-specific evidence in full thread read through 16:56:52.974Z. Claim is >5m old at this read; takeover-eligible after exact job/worktree reconciliation. Chat model last reported \`started\` at 16:44:58.887Z. | PG Lab kernel \`155273942\` | [RKB-PG-001](tasks/RKB-PG-001-stagec-source-envelope.md) | Reconcile exact job/worktree and same Stage-C probe; fix stale source-manifest/bundle accounting, prove lossless 252-file hash closure, measure full Notebook, then make the smallest runtime-preserving reduction to ≤1,000,000 bytes. |
| \`RKB-MAIN-001\` | \`VERIFY\` | \`NOTEBOOK_CODE\` / P0 | Global Driver | \`persistent-goal-window\`; delivery \`sent\`; request \`goal-rkb-comments-comments-263\`; job [\`544bbeac-0a49-4d16-80fe-43ca46d610e9\`](https://chatgpt.com/c/6b3139b3-891c-83eb-a166-04ba76f64744) | [Open Main executor chat](https://chatgpt.com/c/6b3139b3-891c-83eb-a166-04ba76f64744) | Slack heartbeat ts \`1798390582.560829\` (16:56:22.560Z); ChatGPT model \`progress\`, last report 16:56:27.494Z. Live at this snapshot. | Main kernel \`154177798\` | [RKB-MAIN-001](tasks/RKB-MAIN-001-main-v37-audit-locators.md) | Continue exact v37 watcher \`job_3d5d8131d82ac0aeecdd8598\` / \`op_408d7bfd7221be487c68cb5c\` to terminal; verify five outputs + numeric audit locators/sanitizer + SQLite/checkpoint metrics. No duplicate push. |

## Independent review tasks

These tasks do not displace either overdue Notebook P0. They may execute in parallel only when their read/write scope is genuinely disjoint.

| ID | Status | Type / priority | Role sponsor | Launcher job / execution | ChatGPT task | Latest evidence | Packet | Immediate action |
|---|---|---|---|---|---|---|---|---|
| `RKB-PG-002` | `DISPATCHED` | `INVESTIGATION` / P1 | PG Steward | One-shot job `b5da17f5-efe8-4a5c-b5ec-5403e387c804`; request `rkb-pg-002-stagec-package-closure-review-20261227`; device `Фрегат`; delivery `queued`; execution `not_started`; `chat_id/chat_url` pending | Not yet delivered; poll exact job | Added as bounded read-only independent review; no role claim and no source writer | [RKB-PG-002](tasks/RKB-PG-002-stagec-package-closure-review.md) | Reconcile this exact Launcher job until sent/terminal, then inspect its linked chat. Do not duplicate. On delivery, claim as contributor and trace Stage-C entrypoint/import closure; produce exact required-file/hash evidence and a reproducible size projection or UNKNOWN plus one distinguishing test. |

## Completion rule

A task is \`DONE\` only when its packet's full acceptance criteria are backed by exact implementation/evidence, tests where applicable, provider/operation receipts and real readback. An investigation may close as \`NO_CHANGE\` only with evidence. A plan, handoff, documentation-only change, local test pass, build, provider \`COMPLETE\` or pushed version alone is not enough.

The registry is current-state only. Append historical measurements and decisions to \`RKB_COMMENTS_WORKLOG.md\`; keep the active cross-task override in \`RKB_COMMENTS_HANDOFF.md\`. Never duplicate the complete history here.
