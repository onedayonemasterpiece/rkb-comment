# RKB Comments — canonical operational entrypoint

This repository is `onedayonemasterpiece/rkb-comment`; its GitHub default branch is `main`.

## Canonical task-index location

The single authoritative task index is:

- Repository: `onedayonemasterpiece/rkb-comment`
- Branch: `main` (default branch; omit `ref` when reading through GitHub Contents API)
- Path: `docs/operations/IMPLEMENTATION_TASKS.md`
- Browser URL: https://github.com/onedayonemasterpiece/rkb-comment/blob/main/docs/operations/IMPLEMENTATION_TASKS.md

All active task packets and required startup documents are also kept at their canonical paths on `main`. Task/status/dispatch/acceptance changes MUST be committed to `main`, not only to a feature branch or a draft PR. The static task registry on `main` is the current index; feature-branch copies and PR snapshots are non-authoritative and may be stale.

If the task index read returns 404:
1. Retry this exact repository + path with the default branch (omit the ref; do not guess a branch).
2. Open the exact browser URL above.
3. If both fail, report the exact access error and stop task discovery. Do not search another checkout or substitute another document.

Do NOT look for the task registry in the local `regional-knowledge-base` project. That checkout is a separate runtime/source workspace used for Main/PG Notebook work; it is not the task-index repository. The task registry lives in `rkb-comment` on GitHub `main`.

## Mandatory window startup

1. Read `docs/operations/IMPLEMENTATION_TASKS.md` from `main`, then read the selected packet from the same `main` path. Treat both as read-only routing context; this alone does not authorize a claim or side effect.
2. Before any project action, fully paginate canonical Slack thread `C0C8RT9JB2P`, root `1798199123.337329`, through all cursors until no more messages remain.
3. Read `docs/operations/WINDOW_LIFECYCLE_AND_EXECUTION_RELIABILITY.md` from `main`, then only the first CURRENT OVERRIDE in `docs/operations/RKB_COMMENTS_HANDOFF.md`.
4. Check Global Driver, PG Steward, FIOO and FQO independently. Reconcile task ownership, exact external job/operation, and the task's primary worktree/branch/HEAD/digest. Numeric Slack message ts is the UTC source for five-minute liveness.
5. Keep the four-role model intact. A task executor is not automatically a role holder; the role sponsor remains accountable for integration and acceptance. If no task is ready, continue whole-product research and evidence-backed no-change work.

## Where work belongs

- **Task index and task packets:** `rkb-comment` / GitHub `main` only.
- **Current cross-task override:** `rkb-comment` / `main` / `docs/operations/RKB_COMMENTS_HANDOFF.md`.
- **Live role ownership and evidence:** the canonical Slack thread above.
- **Append-only detailed evidence:** root `RKB_COMMENTS_WORKLOG.md` in the project source repository, linked by the task/lifecycle records.
- **Implementation source:** the exact primary DevCoveer worktree named in the task packet. Do not assume it is the `rkb-comment` repository or the task-index checkout.
- **Feature branches / PRs:** source code, tests and proposals only. Never make a feature branch the sole home of the live task index.

## Delivery safeguards

A task status, Launcher delivery, ChatGPT execution state, Slack role ownership and external Kaggle run are separate lifecycles. Record exact request/job/chat IDs and direct ChatGPT URLs when available. `DISPATCHED` remains unresolved until exact delivery is confirmed; do not duplicate uncertain requests. Never report a queued job as a started ChatGPT conversation.

Before code changes or executor prompts, read and obey the Devserver simplicity skill:
https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md

Preserve dirty/untracked worktrees and exact checkpoints. VK writes=0, paid inference=0, no credentials/ACL changes, no production PG writes, no unapproved Dataset mutation, no PR merge/deploy. OpenCode Web Search disabled; Web Fetch forbidden.


## Problem memory and duplicate prevention

Before opening a new analysis or task, search the open tasks and the permanent resolved-problem index in `IMPLEMENTATION_TASKS.md` by Problem Key, normalized problem statement, component, symptoms and error signature. Read the closest packet's conclusion and evidence. Continue/update/reopen the same Problem Key or create a linked follow-up when it is the same underlying issue; assign a new key only for a materially different root cause, outcome or scope. Every new packet records its stable Problem Key, normalized statement and recognition clues. Keep terminal rows in the resolved index permanently; put full chronology/evidence in the packet and Worklog.

Use `INVESTIGATION` packets for substantial multi-step analysis: question, bounded scope, hypotheses/evidence, distinguishing tests, report/decision deliverable and closure criteria. One investigation may yield several linked implementation tasks. `DONE` means the question was answered and warranted follow-ups registered; `NO_CHANGE` means evidence proves no implementation is warranted.

## Mandatory research-to-task closeout

Every material finding that identifies a supported product/code/runtime improvement must be dispositioned in the same recurring-goal window; do not leave it as a Slack-only finding or proposal. Check for an existing packet covering the same outcome first and update it rather than duplicating it. Otherwise, continue analysis until the change is actionable, then add a complete packet and a `READY` row to canonical `rkb-comment/main`. A window may register multiple independent tasks when it finds multiple distinct outcomes; bundle only tightly coupled work sharing one acceptance result. In that same window, dispatch one capability-verified one-shot executor when it can start promptly and work disjointly; otherwise claim and start the task directly. A Slack proposal or `CHANGE START` is not registration or dispatch. For genuine uncertainty, create a bounded `INVESTIGATION` packet with a falsifiable question, distinguishing test and closure condition; for a proven no-change result, record evidence-backed `NO_CHANGE`. Do not create speculative tickets or force code changes.

## Task execution and anti-accumulation rule

A READY task is immediately available to any eligible incoming goal window; it does not need a separate owner request or a pre-existing Launcher job.

- A one-shot Task Launcher dispatch is the preferred *parallelization mechanism* when a different executor can start promptly and work in a genuinely disjoint scope. It is not a prerequisite or approval gate. Before dispatch, confirm that the receiving ChatGPT context has the packet's required tools and can reach the exact target worktree; device-online status alone is not proof. Every packet sent one-shot must list its required executor capabilities, and the executor repeats this preflight before claiming.
- If a READY task has no existing Launcher job and no suitable independent executor is available, the current recurring-goal window MUST claim it as a task contributor and begin the packet's concrete next action in that same window. Post `[TASK CLAIM <ID>]` in the canonical Slack thread before overlapping writes; update the registry to `IN_PROGRESS` on `main`. Do not leave an executable task waiting for someone to remember to dispatch it.
- If a task is already DISPATCHED, reconcile only its exact job. Never create a duplicate while queued, claimed, sent, uncertain or needs_review. While delivery is pending, use the window on a different disjoint open task. After exact pre-delivery `blocked/expired/failed` proof, return the task to READY. After `sent`, require the exact chat/model-start state and a task-specific Slack claim; do not infer ownership from delivery alone. A delivered chat that reaches terminal `model_status=blocked/failed` may be released to READY only when its exact final report confirms no project/worktree/artifact/external changes and the complete task thread has no claim/update. Preserve that attempt's job/chat IDs and never retry its same sent request. If partial work or outcome is unknown, keep the reservation until a tool-capable successor reconciles the exact worktree and external operations.
- IN_PROGRESS ownership is live only with task-specific evidence-bearing Slack activity no older than 5 minutes. A stale claim permits takeover after reconciling the exact external side effect, same worktree and dirty state. Launcher/model status alone does not renew task ownership.
- VERIFY is actionable work: the sponsor performs the packet's exact acceptance/readback. It must not be used as a parking state after implementation.
- Each window must make a concrete disposition of the highest-priority actionable open task: execute, dispatch to a distinct executor, continue a live exact job, take over stale work, perform acceptance, or record the precise external blocker and advance a disjoint task. Status-only inspection is never a disposition.
- A READY task must not remain unclaimed through a full subsequent 10-minute goal cycle when an eligible executor or current-window capacity exists. If it cannot advance, write the exact reason and next executable action to the registry/Handoff. Do not grow a speculative backlog: create a task only when its scope, owner sponsor, next action, test and acceptance are concrete.

The role model is unchanged: task claim is not role claim; the role sponsor remains accountable for integration and acceptance. The recurring goal continues whole-product research and may record evidence-backed NO_CHANGE, but concrete development tasks must be executed or explicitly blocked—not merely accumulated in Markdown.
