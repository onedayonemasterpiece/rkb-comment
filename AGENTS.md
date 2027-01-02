# RKB Comments — canonical operational entrypoint

This repository is `onedayonemasterpiece/rkb-comment`; its GitHub default branch is `main`.

## Canonical task-index location

The single authoritative task index is:

- Repository: `onedayonemasterpiece/rkb-comment`
- Branch: `main` (default branch; omit `ref` when reading through GitHub Contents API)
- Path: `docs/operations/IMPLEMENTATION_TASKS.md`
- Browser URL: https://github.com/onedayonemasterpiece/rkb-comment/blob/main/docs/operations/IMPLEMENTATION_TASKS.md

This is the **only task registry** for RKB Comments. All active task IDs, Problem Keys, lifecycle statuses, priorities, dependencies, sponsors, execution reservations, acceptance state and next actions MUST exist here. Do not create or maintain a second task register, decomposition inventory, execution map or mirror table in another file. Task packets define one task's contract and evidence; the Product Completion Plan defines product requirements/architecture; Handoff and Worklog record continuity/evidence. None of those documents is a task selector or parallel status register. The former `RKB_COMMENTS_TASK_DECOMPOSITION_2026-12-31.md` is a superseded historical snapshot and MUST NOT be used or updated as a live task map.

All active task packets and required startup documents are also kept at their canonical paths on `main`. Task/status/dispatch/acceptance changes MUST be committed to `main`, not only to a feature branch or a draft PR. The static task registry on `main` is the current index; feature-branch copies and PR snapshots are non-authoritative and may be stale.

If the task index read returns 404:
1. Retry this exact repository + path with the default branch (omit the ref; do not guess a branch).
2. Open the exact browser URL above.
3. If both fail, report the exact access error and stop task discovery. Do not search another checkout or substitute another document.

Do NOT look for the task registry in the local `regional-knowledge-base` project. That checkout is a separate runtime/source workspace used for Main/PG Notebook work; it is not the task-index repository. The task registry lives in `rkb-comment` on GitHub `main`.

## Mandatory window startup

1. Read the current task registry from default `main`, then the selected packet and only the direct dependency packets needed for the next executable action.
2. Read the first CURRENT OVERRIDE in `docs/operations/RKB_COMMENTS_HANDOFF.md` and the relevant lifecycle rule. Read at most the latest 30 messages in the active root after the saved watermark, plus applicable pinned messages found with Slack `has:pin`. **Never replay the full thread or an archived predecessor.** At 1,000 messages in the current root, create one successor root in the same channel before adding more routine updates, carry a compact current decision/open-task handoff, and update the canonical Handoff root pointer. Do not create another channel or a separate pin registry. Do not create a new channel or pin registry.
3. Inspect the selected attempt's exact workspace, changed paths and live external effects. A role claim is not a repository, task-pool, file or runtime lock. Check another role only when the selected operation actually crosses that role's resource boundary.
4. Proceed to the smallest safe implementation, test, acceptance or task-system correction in this window. Read `PRODUCT_COMPLETION_PLAN.md` only when product requirements or dependency direction are unclear; document-reading is not a prerequisite checklist.

## Goal ownership — shared per-task dispatch authority

- `rkb-comments-tasks` is the routine 8-minute selector/dispatcher. It chooses from all unfinished actionable tasks, not only READY, and may enqueue multiple independent children in one window.
- `rkb-comments-plan` is independently authorized to batch-dispatch several independent implementation children in each planning session. Its reverse plan identifies task dependencies and critical-path slices; it does not have to leave every task for the next task-goal interval.
- Both dispatchers use the same existing canonical task-row CAS: write a unique `request_id` into that task's existing Launcher cell using the current registry blob SHA, then only the successful CAS winner calls `chatgpt_start`. A CAS loser refreshes and must not send. Multiple independent task rows may be claimed and sent sequentially in one session, without an arbitrary cap. A live attempt blocks only a duplicate of that exact logical task attempt.
- `rkb-comments` owns integrated product/runtime progress and existing role accountability. It may discover, register or correct actionable tasks and perform its own authorized runtime work; it does not dispatch implementation children.
- No other goal or window creates competing dispatch intent for the same attempt. Dispatch authority is per-task CAS, not an exclusive global dispatcher role.

## Registry-first task creation and explicit dispatch reporting

- A task is created by the Planner/window agent in the canonical registry, never by Launcher. Before any Launcher call, assign the permanent Task ID and Problem Key; create the complete packet and its row in `docs/operations/IMPLEMENTATION_TASKS.md`; commit both to `main`; then read back the exact row and packet. A task is not registered merely because a packet, Slack message, handoff or Launcher prompt exists.
- Only after that readback, CAS-reserve a unique attempt `request_id` in the same task row. The winning dispatcher may call `chatgpt_start`, passing the stable Task ID and links to the canonical registry row and packet. Record `request_id`, returned `job_id`, and the actual delivery state in that same row. The Launcher is a delivery/runner mechanism, not the task index or task identity.
- The Task ID persists across attempts and execution methods. `request_id`, `job_id`, `chat_id` and workspace/handoff keys identify attempts, not new tasks. Never create a replacement Task ID merely because a launch failed.
- If an attempt is definitively not delivered/started, preserve its attempt history and return the same task row to `READY` by guarded CAS; continue that same Task ID using another already-available authorised execution method. If delivery is uncertain or may have started, reconcile the exact attempt before any retry or handoff. A Launcher failure is not by itself a product `BLOCKED` state or an owner decision. Do not invent tools, queues, registries or infrastructure for fallback.
- Every window result that creates or dispatches work must report two separate facts: **registered task** — stable Task ID, Problem Key, canonical registry link, packet link, `main` commit/readback and lifecycle status; **delivery attempt** — `request_id`, `job_id` and exact state. Say explicitly when a task is registered but not yet dispatched. `QUEUED` means queued, not started. Do not describe a Launcher job as the task itself.



## Where work belongs

- **Task index and task packets:** `rkb-comment` / GitHub `main` only.
- **Current cross-task override:** `rkb-comment` / `main` / `docs/operations/RKB_COMMENTS_HANDOFF.md`.
- **Live role ownership and evidence:** the canonical Slack thread above.
- **Append-only detailed evidence:** `rkb-comment/RKB_COMMENTS_WORKLOG.md` on GitHub `main`, linked by task/lifecycle records.
- **RKB Comments implementation source:** `onedayonemasterpiece/rkb-comment` is the authoritative code repository. The canonical local checkout is `/home/dev/projects/rkb-comment`; every RKB Comments implementation worktree must be a Git worktree of this repository, based on its exact `main` or named feature branch. Keep a clean `main` checkout for integration and use separate worktrees only for genuinely parallel branch work.
- **Sibling application references:** `onedayonemasterpiece/events-bot-new` (and any other sibling application) is a separate product, not an RKB Comments implementation target. Its code may be read as a narrowly scoped design/API reference when it solves a relevant RKB problem; do not modify its source, branches, PRs or `main` from an RKB task, and do not register an RKB task whose deliverable is changing that repository. A sibling merge/test is not RKB implementation or acceptance. Before treating a sibling library as an RKB dependency, prove its exact package/import/delivery path into the RKB-owned Main runtime and name the RKB consumer. Without that proof, retain it as reference only; implement and test the RKB-specific integration in `rkb-comment`.
- **Upstream RKB dependency:** `onedayonemasterpiece/regional-knowledge-base` is a separate upstream product. Reuse its existing data, read-only Dataset/PostgreSQL interfaces, search algorithms and shared CLI contracts. Do not add RKB Comments crawler/monitor, Notebook, triage, provider adapters, tests, operational packets or other product-specific code to that repository. Any genuinely reusable upstream RKB change requires its own independently scoped RKB task and explicit owner authorization; it must not be used as a host for RKB Comments implementation.
- **Feature branches / PRs:** source code, tests and proposals only. Never make a feature branch the sole home of the live task index.

## Mandatory continuous integration into main

`main` is the canonical, continuously integrated product baseline, not merely the task registry. Feature branches and isolated handoffs are temporary development/test environments, not alternative product baselines.

- Every independently useful implementation slice that passes its packet's focused tests and is otherwise integration-ready MUST be merged into canonical `main` in the same work window, or as soon as its specifically documented integration blocker is resolved. Do not hold a proven slice in a long-lived branch/PR/handoff while waiting for unrelated tasks or whole-product completion.
- Do not merge code that is untested, incomplete, knowingly broken, outside its authorised scope, or dependent on an unresolved contract. Perform review only when the repository's actual branch rules or that task's packet explicitly require it; do not insert a separate sponsor/reviewer approval step into the normal task flow. A failed or unsupported integration is a specific blocker, not permission to accumulate unrelated completed branches.
- After each merge, record the merge commit SHA, exact changed paths, tests and results run against the actual merged `main`, and the verified resulting repository state. A branch-local test is not a substitute for testing the merged tree.
- Each new work window MUST begin from the latest canonical `main`, inspect the implementation already integrated there, and continue from that baseline. Re-implementing behavior already present in `main` is not acceptable without evidence of a distinct gap.
- The task registry, packets, Handoff, Worklog and agent entrypoint updates are themselves committed on `main`. Do not use feature branches or an additional registry as a substitute for continuous product integration.


## Task-scoped integration ownership

Continuous integration is mandatory, but integration ownership is **not global** and must not be duplicated across concurrent tasks.

- Each implementation packet owns integration of the source slices and dependencies it explicitly names. Its executor verifies the exact source/test pins, integrates those slices into their canonical repository, then records the merge SHA and runs the relevant tests against the merged `main`.
- If another existing packet explicitly owns a dependency's integration, every other task may inventory it read-only and must not duplicate the same PR/branch integration. The owning task normally fetches current `main`, incorporates the exact dependency, resolves its conflicts, reruns the affected tests and merges its own tested work. A separate integration task is an exceptional deblocking measure only when a genuine cross-task conflict or merge-order problem cannot reasonably be resolved inside the owning task; it must have bounded scope, tests, ownership and acceptance, and must not become a default approval stage or block disjoint work.
- Current examples: `RKB-MAIN-009` owns the PG-006/PG-008 shared-CLI contributions; `RKB-MAIN-010` owns the MAIN-004/MAIN-008 OpenCode adapter/attribution contributions; `RKB-FIOO-010` and `RKB-FIOO-011` own their respective Main caller placement and the supporting client/handler contributions explicitly assigned in their packets. Re-read the live packets before acting; this list is illustrative, not an immutable dependency map.
- A task must not perform a repository-wide branch/PR/worktree audit or unrelated cleanup as a side quest. It owns its own code, tests, and explicitly assigned dependency slices only. The one-time `RKB-OPS-002` task handles historical/unowned refs and workspace reconciliation; it defers task-owned slices to their named executors.
- A ref is not "stranded" merely because it remains outside `main` while a concrete packet owns its integration and records a specific next action. It becomes unowned integration debt only when no live packet owns the slice or the named task has terminally disposed of it without integrating it. Never solve ownership ambiguity by allowing two executors to act on the same PR/branch.

Routine task packets should carry only this compact rule and their own exact integration boundary; they do not inherit RKB-OPS-002's global inventory/cleanup scope.

## Resource-scoped parallel execution — current owner correction (2027-01-02)

- There is no global RKB implementation-writer lock, planner-writer lock, clean-checkout lock, dispatch lock or dedicated integrator. A same-file planning write may use a short exact-SHA compare-and-swap; it must not make unrelated tasks or role windows read-only.
- Keep the logical RKB Task ID stable in the registry. A Source Handoff/worktree identifies one physical attempt, not the whole task: use `task=<stable Task ID>` with a distinct `workspace_key=<Task ID>/<attempt identity>`. Reuse that workspace key only while continuing that same attempt. If a stale, drifted or dirty predecessor is more expensive to continue than a clean implementation from current `main`, create a fresh attempt with a new workspace key and preserve the predecessor unchanged. Do not require migration, release, inventory or cleanup of the old attempt before starting the new isolated attempt. Use `migrate_source_handoff` only when deliberately carrying the exact old patch forward; it is not the default recovery path.
- Each physical attempt has its own unique Launcher `request_id` and its own Source Handoff. Never share a physical workspace between simultaneous writers. Independent workspaces may edit identical repository-relative paths, including Notebook paths; a reservation protects writes in its exact physical workspace and non-forkable live effects, never the path name across all branches.
- RKB implementation children are ChatGPT Launcher conversations. Both the routine task goal and the Planner may enqueue one `chatgpt_start` per independent actionable task, sequentially in the same window and without waiting for earlier delivery or model completion. The browser's send actions are processed through its local stack; **model execution is not globally serialized** and separate delivered chats can work concurrently. The 16-job fetch batch is not an admission cap. Never add a per-window child limit, global semaphore, reservation registry or extra concurrency controller.
- The task sender cannot inspect the capabilities of a ChatGPT context that does not exist yet. Dispatch the complete packet and exact attempt selector; the receiving chat checks its own tools and workspace after delivery, before claiming or changing files. A receiver-side failure belongs to that attempt and must not block unrelated tasks.
- `rkb-comments-tasks` is the routine dispatcher; `rkb-comments-plan` may batch-dispatch in planning sessions. Both arbitrate every logical task attempt through the same existing registry CAS and unique request_id. Product/runtime goal may register/repair tasks but must not dispatch implementation children.
- A Launcher job state describes delivery/execution of that chat, not a file lock. A task claim identifies an attempt owner, not a project-wide lock. Reconcile only the exact same attempt or non-idempotent effect before repeating it; continue disjoint tasks immediately.
- Concurrency is physical-workspace/effect-scoped. Serialize only writes in the same physical checkout, mutation of the same live kernel/database/non-idempotent target, and the short merge into the shared target branch. A same-path edit in another isolated branch is not a conflict. The owning executor normally updates from current main, resolves ordinary Git conflicts and reruns the affected test. Create a separate integration task only as an exceptional deblocking measure for a genuine cross-task conflict/merge-order issue that the task owners cannot reasonably resolve; never make it a default gate or block disjoint work.
- A reservation protects writes/effects, never reads. Immutable blobs/commits may be fetched and inspected read-only from canonical GitHub `main` or a pinned commit while another work item owns a physical workspace.
- The canonical task registry remains one file on `main`. Update it using the exact current blob SHA. On a stale-SHA conflict, refresh and reapply only the task's own row delta. Handoff and Worklog writes are path-specific, not project-wide locks.
- Each implementation attempt owns its exact candidate SHA, focused tests and normal branch/PR integration. Verify the tested SHA in `origin/main` before cleaning that specific handoff. Cleanup is not a prerequisite for another independent task or a fresh attempt.
- An overlap or merge conflict blocks only the affected integration target. Continue every independent task whose workspaces and external effects are disjoint.


## Window-sized task decomposition

- Any Planner or task executor may decompose a task when it is too large/complex for one window, has an uncertain completion path, or contains independently verifiable outcomes. Prefer a small number of cohesive slices with explicit dependency direction, scope/files, distinguishing tests, acceptance and downstream consumers. Keep the parent task open until its full acceptance is satisfied. Do not split tightly coupled work, speculative changes or trivial microtasks. An executor should split proactively rather than allow an assignment to become unbounded.

## HARD PROJECT BOUNDARY — RKB Comments is its own project

RKB Comments is an independent product. Its only canonical implementation repository is `onedayonemasterpiece/rkb-comment`; its canonical DevCoveer project and working root are `rkb-comment` and `/home/dev/projects/rkb-comment`.

For **every** RKB Comments operation through a DevCoveer tool that accepts a project selector — including project/source inspection, host/runtime inspection, direct operations, tests/builds/Git actions and Kaggle CLI — pass the exact selector `project="rkb-comment"`. Never inherit a default or infer the project from a similar name, a historical task, a Dataset owner, or a library being reused. For every `kaggle_cli` call use `project="rkb-comment"`; check the returned `project` and `cwd` are exactly `rkb-comment` and `/home/dev/projects/rkb-comment` before relying on its result. Do not use native DevCoveer `start_task`/`continue_task`, Codex or OpenCode as RKB development agents.

`onedayonemasterpiece/regional-knowledge-base` and `/home/dev/projects/regional-knowledge-base` are a separate upstream project, **not** the RKB Comments workspace, parent project, default checkout, worktree base, execution cwd, or destination for comments source, Notebook, adapters, tests, operational packets, logs or generated artifacts. A matching substring in the product names does not create repository ownership. The only shared input explicitly in scope is the published Kaggle Dataset/database; selected algorithms or design decisions may be reused only as documented dependencies/ideas, without moving RKB Comments execution or product files into the upstream project.

If a task genuinely requires a read-only fact from the upstream repository, treat it as a separately scoped upstream read, state why it is necessary, and return to `rkb-comment` for all RKB Comments changes and execution. This narrow exception does not authorize an upstream project selector for routine RKB Comments work. If a DevCoveer operation cannot target `rkb-comment`, stop at that exact capability boundary and report it; **never fall back to `regional-knowledge-base`**.

The verified route is to invoke the existing official `kaggle_cli` through the direct `@codex DevCoveer` project tools with `project="rkb-comment"` → `cwd=/home/dev/projects/rkb-comment` → authenticated Kaggle profile `zigomaro`. This is a direct tool invocation, not a native Codex/OpenCode development-agent task. Use the already-written project launch code and existing CLI path first; diagnose wrong project/cwd/profile/command/invocation before classifying a failure as an access blocker. A genuine denied credential/permission boundary remains real. Both existing RKB Comments kernels were successfully status-read through this route on 2026-12-29.

## Delivery safeguards

For task-index, task-packet, handoff, Worklog and agent-entrypoint records that MUST live on `main`, use the GitHub Contents API `update_file` with the current file SHA, then fetch and guarded-fast-forward the local `main`. A local Direct Ops `git_commit_push` attempt on this repository's `main` was rejected as `branch_denied` (operation `op_0ca1248cbc5a2f87d387d503`); do not repeat that operation on `main` or create a feature-branch-only registry as a workaround.

A task status, Launcher delivery, ChatGPT execution state, Slack role ownership and external Kaggle run are separate lifecycles. Record exact request/job/chat IDs and direct ChatGPT URLs when available. `DISPATCHED` remains unresolved until exact delivery is confirmed; do not duplicate uncertain requests. Never report a queued job as a started ChatGPT conversation.

Before code changes or executor prompts, read and obey the Devserver simplicity skill:
https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md

Preserve dirty/untracked worktrees and exact checkpoints. VK writes=0, paid inference=0, no credentials/ACL changes, no production PG writes and no unapproved Dataset mutation. The owning task may merge only its own PR after required checks pass on the exact PR-head SHA and verify that tested SHA in origin/main; no unrelated PR merges, force-pushes or deployment. Launcher handoffs are cleaned only after exact-SHA ancestry/readback. OpenCode Web Search disabled; Web Fetch forbidden. RKB development uses ChatGPT Launcher conversations only; native Codex/OpenCode agents are prohibited.


## Task lifecycle state is not runtime state

The task lifecycle's `BLOCKED` status is reserved for a concrete external authority/capability/permission boundary that prevents the next required action after supported routes have been checked. Examples include an unavailable required tool/account/permission with no authorized alternative, a genuinely inaccessible external service needed for the action, or an explicit owner-only decision. Record the exact blocked action, boundary, evidence and next safe action; continue disjoint work.

A runtime observation is not a task status. `TimeoutError`, an internal CLI/search failure, a Kaggle run `ERROR`, a failed test, empty evidence, missing provider attribution, or incomplete output/readback must be diagnosed as product/runtime evidence; they do not automatically make the task `BLOCKED`. Keep the task `IN_PROGRESS` while its exact owner/run is active, return it to `READY` only after the prior writer/side effect is reconciled and a new safe attempt is possible, and use `VERIFY` for sponsor acceptance. The runtime loop may describe a proven internal defect as `REPAIR_REQUIRED`; this is a runtime classification, **not** a new task status. Preserve existing task statuses and dispatch/role rules.

## Task-scope handoff is not a product-owner gate

A Launcher child's `model_status=blocked` or `chatgpt_report(status="blocked")` terminates or pauses that **attempt**; it does not by itself set the canonical task to `BLOCKED`, establish an external authority boundary, or prove that the product owner must decide. Classify the exact reason before routing it.

When a child reaches the edge of its assigned file set, line budget, interface or accepted implementation scope, it must not widen its own write set. It must return the exact source evidence and the smallest needed scope/dependency correction to the delegated Planner/task owner. The Planner has authority to amend the packet, split or activate a bounded prerequisite, correct dependency/readiness, and dispatch through the existing per-task CAS. This is ordinary engineering/task-control work, not a product-owner decision. The routine task dispatcher must also consume a READY prerequisite in its next eligible window; do not leave a known executable prerequisite waiting for the slower planning cadence.

Escalate to the product owner only for an expressly reserved decision, an unresolved conflict in owner requirements, or a genuine external authority/access/credential/safety/spend boundary after supported routes are exhausted. A request for the Planner to resolve implementation scope is never to be rewritten as “owner decision required.”

Examples: a synchronous Main callback chain cannot directly await an existing async helper; do not construct an event loop, thread or bridge, but route the smallest awaitable change through the existing callback chain and its actual callsite as a source/test prerequisite. A stale Notebook materialization pin is an internal source defect; add the distinguishing materialization regression first, then correct the embedded copy. Unknown model/consumer values in a non-secret runtime config are to be read through the existing allowlisted project-scoped route, not guessed and not used as a reason to inspect secrets or ask the owner.

## Problem memory and duplicate prevention

Before opening a new analysis or task, search the open tasks and the permanent resolved-problem index in `IMPLEMENTATION_TASKS.md` by Problem Key, normalized problem statement, component, symptoms and error signature. Read the closest packet's conclusion and evidence. Continue/update/reopen the same Problem Key or create a linked follow-up when it is the same underlying issue; assign a new key only for a materially different root cause, outcome or scope. Every new packet records its stable Problem Key, normalized statement and recognition clues. Keep terminal rows in the resolved index permanently; put full chronology/evidence in the packet and Worklog.

Use `INVESTIGATION` packets for substantial multi-step analysis: question, bounded scope, hypotheses/evidence, distinguishing tests, report/decision deliverable and closure criteria. One investigation may yield several linked implementation tasks. `DONE` means the question was answered and warranted follow-ups registered; `NO_CHANGE` means evidence proves no implementation is warranted.

## Research-to-task closeout

Every material finding that identifies a supported product/code/runtime improvement must become an actionable canonical task in the same discovery window: update the existing Problem Key or create the smallest complete packet on `main`. Mark it `READY` when the lifecycle requires that state, but do not use `READY` as the discovery or selection filter. Record exact scope, baseline, test, acceptance and downstream consumer. Do not leave a Slack-only proposal or a vague ticket.

**Registration and dispatch use shared authority with per-task arbitration.** Any goal/window may discover, register, repair or decompose a task. `rkb-comments-plan` may batch-dispatch several independent implementation children in each planning session; `rkb-comments-tasks` remains the routine 8-minute selector/dispatcher. Both use the same canonical task-row compare-and-swap: write a unique `request_id` into that task's existing Launcher cell against the current registry blob SHA; only the successful CAS winner may call `chatgpt_start`. A CAS loser refreshes and must not send that task attempt. The Planner does not implement the product feature itself; it may create/repair the executable packet and dispatch it in that same planning session. The product/runtime goal `rkb-comments` does not dispatch implementation children. Multiple independent tasks may be claimed and sent sequentially without an arbitrary per-window cap. Analysis-only `INVESTIGATION` and packet-required `VERIFY` work may be performed directly by the appropriate window when no implementation child is needed. For genuine uncertainty, create one bounded `INVESTIGATION` with a falsifiable question, cheapest distinguishing test and closure condition. For proven no-change, record evidence-backed `NO_CHANGE`. Do not create speculative tickets or force code edits.


## Task execution and anti-accumulation rule

- `rkb-comments-tasks` is the routine recurring selector/dispatcher; `rkb-comments-plan` also has batch-dispatch authority within its planning sessions. Both arbitrate each logical task attempt through the same existing task-row CAS and unique `request_id`. A READY row is not a selection filter: the dispatcher inspects all unfinished actionable tasks, repairs or decomposes the next safe slice, uses READY where the existing lifecycle requires it, and dispatches any executable independent slice in the current window. Either dispatcher may enqueue multiple independent tasks without a one-job/window cap. `rkb-comments` does not dispatch implementation children.
- Do not preflight a future ChatGPT recipient. The sender provides the complete task packet and the exact attempt workspace selector. The new chat verifies its own tools, repository identity and selector after delivery, before claiming or changing files. An error in that attempt does not prohibit another independent task.
- For an existing DISPATCHED task, reconcile only its exact job when delivery state changes the next action. Do not send a duplicate for the same live attempt. A queued or sent job is not a reservation on unrelated task IDs, repository paths or physical workspaces.
- If an attempt is explicitly blocked/expired before delivery, or the delivered child ends without project/workspace changes, preserve its attempt IDs and return the task to READY using the current registry SHA. Start a new attempt with a new `request_id`; use a new per-attempt `workspace_key` from current `main` when a clean start is cheaper. Preserve the prior Handoff and dirty/untracked files. Do not require a tool-capable successor to release the old workspace before the new isolated attempt can begin.
- If a child made partial changes, preserve its exact workspace. Continue that same attempt when it is usable; otherwise create a new isolated attempt from current `main` without carrying the old diff. Only carry/migrate the exact old patch when that is demonstrably cheaper than a clean implementation.
- A live non-idempotent external effect (same Kaggle kernel operation, paid provider request, DB mutation) blocks only duplication of that exact effect. Read-only inspection and disjoint implementation work continue. Never infer a project-wide lock from an aggregate recovery flag, an inaccessible Launcher job, a stale claim or an old reservation note.
- A task-specific claim is evidence of ownership of that attempt only. Stale heartbeat triggers a narrow exact-attempt check; it does not by itself prove activity, stop another branch, or require a repository-wide process/diff/mtime audit. Preserve the incumbent workspace if its state is unknown, but allow a new isolated attempt or another disjoint task to proceed.
- `VERIFY` is actionable acceptance work, not a parking state. A READY task should not survive a full subsequent task-goal cycle without a dispatch attempt when an eligible executor is available. If no task is ready, trace the highest-priority unfinished product path to its earliest concrete prerequisite and make that slice actionable; do not end at a status-only report.
- Use only existing task types and statuses. `BLOCKED` is reserved for a concrete external authority/capability boundary with no supported safe route; a task-local attempt error is not automatically a task-wide block.


The role model is unchanged: task claim is not role claim; the task executor owns implementation through packet acceptance and merge into main, while role holders retain separate whole-product accountabilities. No sponsor approval/integration stage is inserted into normal code-task flow; independent verification remains only where the task packet or actual repository rules require it. The recurring goal continues whole-product research and may record evidence-backed NO_CHANGE, but concrete development tasks must be executed or explicitly blocked—not merely accumulated in Markdown.
