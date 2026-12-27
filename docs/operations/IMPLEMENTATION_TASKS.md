# RKB Comments — implementation task registry

**Updated:** 2026-12-27T16:34:14.748Z  
**Scope:** current actionable implementation tasks for persistent goal `rkb-comments`. This is a static Markdown index, not a runtime queue, scheduler, lease, role registry or history log.

> **Startup rule:** read this file first, then read only the packet for the selected task. Do not read the complete Slack thread, Worklog, Handoff or Restore Context before choosing work.

## Selection rules

1. Open tasks are every task not in `DONE` or `SUPERSEDED`. Choose the highest priority first (`P0` before `P1`).
2. If a task is `READY`, read its packet, confirm its target is not being written by a live owner, claim it and implement it.
3. If a task is `IN_PROGRESS`, inspect only the exact task claim and replies since its recorded Slack evidence timestamp. A task-specific evidence-bearing update no more than 5 minutes old means the owner is live: do not overlap that target; choose another task. More than 5 minutes without evidence, or explicit handoff without successor, makes it takeover-eligible. Before takeover, reconcile the exact external job/operation and continue the existing worktree/candidate.
4. If a task is `BLOCKED`, inspect its one named blocker and next safe action. If no safe work remains without an owner decision, record the exact decision needed and select another open task.
5. If a task is `VERIFY`, perform its specified acceptance checks; do not reopen research or start unrelated work before verification.
6. Update status only on creation, claim/takeover, a real state transition, supersession or verified completion. Heartbeats go to Slack; do not make registry commits for heartbeat-only changes.

## Status definitions

| Status | Meaning | Next action |
|---|---|---|
| `DRAFT` | Packet incomplete; not executable | Complete the missing task specification |
| `READY` | Self-contained packet and acceptance criteria are ready | Claim and implement |
| `IN_PROGRESS` | A window has claimed the task | Verify liveness; continue or take over |
| `BLOCKED` | A named external event/decision blocks the next step | Do safe independent work; resume when resolved |
| `VERIFY` | Implementation is complete; acceptance remains | Run the exact acceptance/readback |
| `DONE` | Every acceptance criterion is evidenced | No further action unless reopened by new evidence |
| `SUPERSEDED` | Replaced by a linked task | Continue the replacement |

## Active P0 tasks

| ID | Status | Outcome | Current owner / last evidence | Target | Packet | Immediate action |
|---|---|---|---|---|---|---|
| `RKB-PG-001` | `IN_PROGRESS` | Fit PG Stage-C Notebook within 1 MB and prove OpenCode → local RKB → SQL → passages | PG Steward job `4889e79a-7024-4c00-84b1-ba86d4a2cf4f`; ts `1798388707.927919` (takeover-eligible if no newer task evidence) | PG Lab kernel `155273942` | [RKB-PG-001](tasks/RKB-PG-001-stagec-source-envelope.md) | Measure exact Base85/LZMA Notebook size and lossless source-hash round-trip; add builder guard/test |
| `RKB-MAIN-001` | `IN_PROGRESS` | Publish Main v37 and verify attachment audit locators in real run output | Global Driver job `544bbeac-0a49-4d16-80fe-43ca46d610e9`; ts `1798389254.497559` (live at snapshot; recheck narrowly) | Main kernel `154177798` | [RKB-MAIN-001](tasks/RKB-MAIN-001-main-v37-audit-locators.md) | Correct the verifier's expected Notebook SHA literal and make one guarded official push |

## Completion rule

A task is `DONE` only when its packet's full acceptance criteria are backed by exact code diff, tests, provider/operation receipts and real readback. A plan, handoff, documentation-only change, local test pass, build, provider `COMPLETE` or pushed version alone is not enough.

The registry is current-state only. Append historical measurements and decisions to `RKB_COMMENTS_WORKLOG.md`; keep the active cross-task override in `RKB_COMMENTS_HANDOFF.md`. Never duplicate the complete history here.
