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

1. Read `docs/operations/IMPLEMENTATION_TASKS.md` from `main`, then read the selected packet from the same `main` path. Treat both as read-only routing context; this alone does not authorize a claim or side effect.
2. Before any project action, read the canonical active Slack thread `C0C8RT9JB2P` at the root timestamp named by the **first CURRENT OVERRIDE** in `docs/operations/RKB_COMMENTS_HANDOFF.md`, through all replies/cursors until no more messages remain. As of this update the active root is `1798653918.246599`; `1798468236.395289` is its predecessor archive, not the current root. Future root migrations are resolved from the Handoff override, never from this historical literal. Open only curated historical links when a specific fact is needed.
3. Read `docs/operations/WINDOW_LIFECYCLE_AND_EXECUTION_RELIABILITY.md` from `main`, then only the first CURRENT OVERRIDE in `docs/operations/RKB_COMMENTS_HANDOFF.md`.
4. Check Global Driver, PG Steward, FIOO and FQO independently. Reconcile task ownership, exact external job/operation, and the task's primary worktree/branch/HEAD/digest. Numeric Slack message ts is the UTC source for five-minute liveness.
5. Keep the four-role model intact. A task executor is not automatically a role holder; the task executor owns its task through packet acceptance and merge into main. Role holders retain separate role/whole-product accountabilities and do not add a routine sponsor approval or integration handoff. If no task is ready, continue whole-product research and evidence-backed no-change work.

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
- If another existing packet explicitly owns a dependency's integration, every other task—including the one-time `RKB-OPS-002` repository reconciliation—may inventory and classify that branch/PR read-only, but MUST NOT independently cherry-pick, merge, retarget, close or delete the task-owned contribution. Record the exact owner task, packet, PR/branch/head SHA and next action in the existing packet/registry. The owning task performs the integration when its own prerequisites and acceptance permit it.
- Current examples: `RKB-MAIN-009` owns the PG-006/PG-008 shared-CLI contributions; `RKB-MAIN-010` owns the MAIN-004/MAIN-008 OpenCode adapter/attribution contributions; `RKB-FIOO-010` and `RKB-FIOO-011` own their respective Main caller placement and the supporting client/handler contributions explicitly assigned in their packets. Re-read the live packets before acting; this list is illustrative, not an immutable dependency map.
- A task must not perform a repository-wide branch/PR/worktree audit or unrelated cleanup as a side quest. It owns its own code, tests, and explicitly assigned dependency slices only. The one-time `RKB-OPS-002` task handles historical/unowned refs and workspace reconciliation; it defers task-owned slices to their named executors.
- A ref is not "stranded" merely because it remains outside `main` while a concrete packet owns its integration and records a specific next action. It becomes unowned integration debt only when no live packet owns the slice or the named task has terminally disposed of it without integrating it. Never solve ownership ambiguity by allowing two executors to act on the same PR/branch.

Routine task packets should carry only this compact rule and their own exact integration boundary; they do not inherit RKB-OPS-002's global inventory/cleanup scope.

## Resource-scoped parallel execution — current owner correction (2027-01-02)

- There is no global RKB implementation-writer lock, planner-writer lock, clean-checkout lock or dedicated integrator. A same-file planning write may require a short compare-and-swap; it must not make unrelated task/role windows read-only or force them to wait.
- Each implementation task owns one stable task-keyed Source Handoff; each Launcher submission has its own unique `request_id`. Different tasks may be queued when their exact write paths and non-idempotent resources do not conflict. Independence is a resource/path property, not a task type or label. Never share a Handoff between tasks.
- RKB development executors are ChatGPT Launcher conversations only. For each implementation task, call `chatgpt_start` with its own `request_id` and stable task-keyed Source Handoff. To enqueue several tasks, call `chatgpt_start` repeatedly, sequentially, in the same window; do not wait for earlier delivery/model start/finish. Chrome stores the jobs in its durable local stack (up to 16 per fetch) and executes them serially. This is the intended multi-task mechanism; no separate parallel-task type or label is required. Never use native DevCoveer `start_task`/`continue_task`, native Codex or OpenCode as development agents. OpenCode is used only for production inference inside Kaggle.
- Concurrency is resource-scoped: one writer per overlapping file, branch, Notebook/kernel or non-idempotent external target. Disjoint paths and independent helper, fixture, package and test work continue while another writer is active.
- The canonical task registry remains one file on `main`. Update it using the exact current blob SHA (CAS). On a stale-SHA conflict, fetch the newest version and reapply only the task's own row/field delta; never overwrite another writer's change. Handoff prepend and Worklog append are path-specific writes, not a project-wide lock.
- Each implementation child is a ChatGPT Launcher conversation using its task-keyed Source Handoff. It owns the exact candidate SHA, focused tests, its own branch/PR, merge under repository policy, and readback that the tested SHA is in `origin/main`. Verify exact-SHA ancestry/readback before safe cleanup. Do not use native managed worktrees or native DevCoveer/Codex/OpenCode development agents.
- An overlap, merge conflict or unavailable check blocks only the affected target. Continue every independent task whose paths and external effects are disjoint. The configured worktree limit of 32 is a resource ceiling, not proven throughput; measure actual overlap and accepted outcomes.

## HARD PROJECT BOUNDARY — RKB Comments is its own project

RKB Comments is an independent product. Its only canonical implementation repository is `onedayonemasterpiece/rkb-comment`; its canonical DevCoveer project and working root are `rkb-comment` and `/home/dev/projects/rkb-comment`.

For **every** RKB Comments operation through a DevCoveer tool that accepts a project selector — including project/source inspection, host/runtime inspection, direct operations, tests/builds/Git actions and Kaggle CLI — pass the exact selector `project="rkb-comment"`. Never inherit a default or infer the project from a similar name, a historical task, a Dataset owner, or a library being reused. For every `kaggle_cli` call use `project="rkb-comment"`; check the returned `project` and `cwd` are exactly `rkb-comment` and `/home/dev/projects/rkb-comment` before relying on its result. Do not use native DevCoveer `start_task`/`continue_task`, Codex or OpenCode as RKB development agents.

`onedayonemasterpiece/regional-knowledge-base` and `/home/dev/projects/regional-knowledge-base` are a separate upstream project, **not** the RKB Comments workspace, parent project, default checkout, worktree base, execution cwd, or destination for comments source, Notebook, adapters, tests, operational packets, logs or generated artifacts. A matching substring in the product names does not create repository ownership. The only shared input explicitly in scope is the published Kaggle Dataset/database; selected algorithms or design decisions may be reused only as documented dependencies/ideas, without moving RKB Comments execution or product files into the upstream project.

If a task genuinely requires a read-only fact from the upstream repository, treat it as a separately scoped upstream read, state why it is necessary, and return to `rkb-comment` for all RKB Comments changes and execution. This narrow exception does not authorize an upstream project selector for routine RKB Comments work. If a DevCoveer operation cannot target `rkb-comment`, stop at that exact capability boundary and report it; **never fall back to `regional-knowledge-base`**.

The verified route is `kaggle_cli(project="rkb-comment")` → `cwd=/home/dev/projects/rkb-comment` → authenticated Kaggle profile `zigomaro`. Both existing RKB Comments kernels were successfully status-read through this route on 2026-12-29.

## Delivery safeguards

For task-index, task-packet, handoff, Worklog and agent-entrypoint records that MUST live on `main`, use the GitHub Contents API `update_file` with the current file SHA, then fetch and guarded-fast-forward the local `main`. A local Direct Ops `git_commit_push` attempt on this repository's `main` was rejected as `branch_denied` (operation `op_0ca1248cbc5a2f87d387d503`); do not repeat that operation on `main` or create a feature-branch-only registry as a workaround.

A task status, Launcher delivery, ChatGPT execution state, Slack role ownership and external Kaggle run are separate lifecycles. Record exact request/job/chat IDs and direct ChatGPT URLs when available. `DISPATCHED` remains unresolved until exact delivery is confirmed; do not duplicate uncertain requests. Never report a queued job as a started ChatGPT conversation.

Before code changes or executor prompts, read and obey the Devserver simplicity skill:
https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md

Preserve dirty/untracked worktrees and exact checkpoints. VK writes=0, paid inference=0, no credentials/ACL changes, no production PG writes and no unapproved Dataset mutation. The owning task may merge only its own PR after required checks pass on the exact PR-head SHA and verify that tested SHA in origin/main; no unrelated PR merges, force-pushes or deployment. Launcher handoffs are cleaned only after exact-SHA ancestry/readback. OpenCode Web Search disabled; Web Fetch forbidden. RKB development uses ChatGPT Launcher conversations only; native Codex/OpenCode agents are prohibited.


## Task lifecycle state is not runtime state

The task lifecycle's `BLOCKED` status is reserved for a concrete external authority/capability/permission boundary that prevents the next required action after supported routes have been checked. Examples include an unavailable required tool/account/permission with no authorized alternative, a genuinely inaccessible external service needed for the action, or an explicit owner-only decision. Record the exact blocked action, boundary, evidence and next safe action; continue disjoint work.

A runtime observation is not a task status. `TimeoutError`, an internal CLI/search failure, a Kaggle run `ERROR`, a failed test, empty evidence, missing provider attribution, or incomplete output/readback must be diagnosed as product/runtime evidence; they do not automatically make the task `BLOCKED`. Keep the task `IN_PROGRESS` while its exact owner/run is active, return it to `READY` only after the prior writer/side effect is reconciled and a new safe attempt is possible, and use `VERIFY` for sponsor acceptance. The runtime loop may describe a proven internal defect as `REPAIR_REQUIRED`; this is a runtime classification, **not** a new task status. Preserve existing task statuses and dispatch/role rules.

## Problem memory and duplicate prevention

Before opening a new analysis or task, search the open tasks and the permanent resolved-problem index in `IMPLEMENTATION_TASKS.md` by Problem Key, normalized problem statement, component, symptoms and error signature. Read the closest packet's conclusion and evidence. Continue/update/reopen the same Problem Key or create a linked follow-up when it is the same underlying issue; assign a new key only for a materially different root cause, outcome or scope. Every new packet records its stable Problem Key, normalized statement and recognition clues. Keep terminal rows in the resolved index permanently; put full chronology/evidence in the packet and Worklog.

Use `INVESTIGATION` packets for substantial multi-step analysis: question, bounded scope, hypotheses/evidence, distinguishing tests, report/decision deliverable and closure criteria. One investigation may yield several linked implementation tasks. `DONE` means the question was answered and warranted follow-ups registered; `NO_CHANGE` means evidence proves no implementation is warranted.

## Mandatory research-to-task closeout

Every material finding that identifies a supported product/code/runtime improvement must be dispositioned in the same recurring-goal window; do not leave it as a Slack-only finding or proposal. Check for an existing packet covering the same outcome first and update it rather than duplicating it. Otherwise, continue analysis until actionable, then add a complete implementation packet and `READY` row to canonical `rkb-comment/main`. In that same window, the creating analyst MUST launch one task-specific one-shot executor through `chatgpt_start` for every new implementation task (`NOTEBOOK_CODE`, `SUPPORTING_CODE`, `RUNTIME_DELIVERY`); this is mandatory, not optional parallelization. The packet states required executor capabilities, exact target/write scope, baseline pins, test and acceptance. Record idempotent `request_id` and returned `job_id`; set `DISPATCHED` and add delivery, `chat_id` and direct `chat_url` when available. The creator must not substitute self-execution or a persistent-goal-window claim for dispatch. If no separate executor passes tool/worktree preflight or Launcher delivery cannot start, set `BLOCKED` with exact reason/next action; never imply execution started. Existing `DISPATCHED`/`IN_PROGRESS` tasks keep their owner and are not duplicated. Each independent implementation task gets its own job; bundle only tightly coupled changes with one acceptance. A Slack proposal/`CHANGE START` is not registration or dispatch. For genuine uncertainty, create a bounded `INVESTIGATION` with falsifiable question, distinguishing test and closure condition; analysis-only investigation may continue in a recurring window. Every implementation child gets its own one-shot dispatch. For proven no-change, record evidence-backed `NO_CHANGE`. No speculative tickets or forced code edits.

## Task execution and anti-accumulation rule

A READY implementation task without an exact existing Launcher job must receive a task-specific one-shot dispatch through `chatgpt_start` from the eligible window; it is not a self-execution option. Dispatch is mandatory. Before sending, confirm the receiving ChatGPT context has required tools and exact target-worktree access; device-online status alone is not proof. Every implementation packet lists required capabilities, and the executor repeats preflight before claiming. Record exact `request_id`, `job_id` and delivery state; keep `DISPATCHED` until delivery/start/claim evidence supports transition. If no executor passes preflight or delivery cannot start, set `BLOCKED` with exact reason/next action; do not self-execute as substitute. Analysis-only `INVESTIGATION` and sponsor acceptance/review can continue in recurring windows. Existing `DISPATCHED`/`IN_PROGRESS` work continues without duplicate jobs.
- If a task is already DISPATCHED, reconcile only its exact job. Never create a duplicate while queued, claimed, sent, uncertain or needs_review. While delivery is pending, use the window on a different disjoint open task. After exact pre-delivery `blocked/expired/failed` proof, return the task to READY. After `sent`, require the exact chat/model-start state and a task-specific Slack claim; do not infer ownership from delivery alone. A delivered chat that reaches terminal `model_status=blocked/failed` may be released to READY only when its exact final report confirms no project/worktree/artifact/external changes and the complete task thread has no claim/update. Preserve that attempt's job/chat IDs and never retry its same sent request. If partial work or outcome is unknown, keep the reservation until a tool-capable successor reconciles the exact worktree and external operations.
- For an IN_PROGRESS task, task-specific Slack evidence <=5 minutes old is a positive liveness signal. Evidence older than 5 minutes triggers reconciliation; it does **not** by itself prove the writer stopped or authorize takeover. Before any overlapping write/takeover, reconcile the exact Launcher/chat, active process or tool operation, workspace process scan, recent file writes/mtimes, Git diff/digest and external side effect. If workspace/tool activity is fresh or ownership remains ambiguous, preserve the incumbent workspace and write reservation; do disjoint work or obtain an explicit handoff. Take over only after exact evidence shows the prior writer is inactive/released and the external side effect is terminal or safely reconciled. Preserve every dirty/untracked path.
- VERIFY is actionable work: the sponsor performs the packet's exact acceptance/readback. It must not be used as a parking state after implementation.
- Each window must make a concrete disposition of the highest-priority actionable open task: execute, dispatch to a distinct executor, continue a live exact job, take over stale work, perform acceptance, or record the precise external blocker and advance a disjoint task. Status-only inspection is never a disposition.
- A READY task must not remain unclaimed through a full subsequent 10-minute goal cycle when an eligible executor or current-window capacity exists. If it cannot advance, write the exact reason and next executable action to the registry/Handoff. Do not grow a speculative backlog: create a task only when its scope, owner sponsor, next action, test and acceptance are concrete.

The role model is unchanged: task claim is not role claim; the task executor owns implementation through packet acceptance and merge into main, while role holders retain separate whole-product accountabilities. No sponsor approval/integration stage is inserted into normal code-task flow; independent verification remains only where the task packet or actual repository rules require it. The recurring goal continues whole-product research and may record evidence-backed NO_CHANGE, but concrete development tasks must be executed or explicitly blocked—not merely accumulated in Markdown.
