# RKB Comments — task-first startup and execution contract

These instructions apply to every human or AI agent working in this repository.

## Repository ownership — current owner correction (2026-12-29)

- The authoritative source repository for this product is `onedayonemasterpiece/rkb-comment`; the canonical local root is `/home/dev/projects/rkb-comment`.
- All RKB Comments product source belongs in a Git worktree of `rkb-comment`: monitor/Notebook source, builders, triage, RKB CLI adapters, provider integrations, fixtures, tests, operational packets and product documentation. Keep the root `main` checkout clean for integration; create/select a dedicated branch/worktree within this repository before implementation.
- `onedayonemasterpiece/regional-knowledge-base` is an upstream dependency only. Reuse its existing data, read-only Dataset/PostgreSQL interfaces, search algorithms and shared contracts. Its existing DevCoveer/Kaggle CLI route may be used for provider operations, but that does not make its checkout a source workspace for RKB Comments.
- Historical packets may name an upstream RKB checkout as the place where an earlier candidate was edited or inspected. That path is provenance/read-only context, not continuing write authorization. Never add, edit, test, stage or commit RKB Comments product files in the upstream repository.
- A genuinely reusable change to RKB itself needs a separately scoped RKB task and owner authorization; it must not be bundled into a RKB Comments change.

## 1. Full-team startup + task-first routing — mandatory

**The first task-routing artifact is the implementation task registry:** [IMPLEMENTATION_TASKS.md](docs/operations/IMPLEMENTATION_TASKS.md). Read it first, select the highest-priority open task and read only its packet. This is read-only routing context; it does not authorize a claim, code edit, test/build, provider action or other project side effect.

At every recurring window:

1. Immediately call `chatgpt_report(started)` with the exact Launcher job_id. State the target deliverable, current known blocker and immediate action in outcome-led wording.
2. Read the small task registry and the selected packet. Do not bulk-read Worklog, Restore Context or historical docs.
3. **Before any project action**, fully read the canonical Slack thread `C0C8RT9JB2P`, root `1798199123.337329`, through every page/cursor until the provider says there are no more messages. A tail-only or abbreviated read is not a substitute. The full read is the owner correction after windows began without reconciling team state.
4. After the full Slack read, read [Window Lifecycle and Execution Reliability](docs/operations/WINDOW_LIFECYCLE_AND_EXECUTION_RELIABILITY.md) and only the first `CURRENT OVERRIDE` in [RKB_COMMENTS_HANDOFF.md](docs/operations/RKB_COMMENTS_HANDOFF.md). Do not start with older historical Handoff sections.
5. Reconcile the four role holders independently, then the selected task's claim, exact external job/operation/version and exact primary worktree/branch/HEAD/digest/dirty paths. Compute evidence age from numeric Slack message ts as UTC epoch. If stale, refresh only that fact and continue.
6. If the selected task writer is live (task-specific evidence ≤5m), do not overlap its files/kernel; choose another disjoint task or work in another role. If stale/handoff, reconcile the exact side effect, take over as appropriate and continue the existing candidate/worktree.
7. Claim/dispatch and proceed. When the packet has a concrete next action, implement it; do not replace execution with another status summary or handoff. If no task is ready, continue role-led product research and evidence-backed no-change work.
8. Continue through code/Notebook change, distinguishing regression, relevant suite, source-pinned build, authorized dispatch and exact readback as far as safety/provider boundaries allow.

A packet is the starting context and the implementation decision. It does not override fresh provider state, exact operation receipts, repository instructions or security boundaries. Reconcile those narrowly before a side effect.

## 1a. Task registry and status semantics

The registry is the single current index of actionable work packets across the existing roles; each detailed packet is the execution specification. It tracks task lifecycle only, not role ownership. The registry is **not** a runtime queue, scheduler, lease system, role registry or historical log. Do not create a second index.

Allowed statuses:
- `DRAFT`: packet is incomplete; not executable.
- `READY`: packet is complete and can be claimed or dispatched.
- `DISPATCHED`: a one-shot Task Launcher job/request exists; delivery is unresolved. Reconcile that exact job; do not dispatch a duplicate.
- `IN_PROGRESS`: a window has confirmed delivery and claimed implementation; verify task-owner liveness before overlapping work.
- `BLOCKED`: the next step depends on a named external event/decision; preserve safe independent work and work another READY task.
- `VERIFY`: implementation is present; only explicit acceptance checks remain.
- `DONE`: every packet acceptance criterion has evidence and readback.
- `NO_CHANGE`: an investigation proved that an implementation change is not warranted; record the evidence and decision.
- `SUPERSEDED`: replaced by a linked task; never silently delete it.

Transitions: DRAFT → READY → DISPATCHED → IN_PROGRESS → VERIFY → DONE; direct READY → IN_PROGRESS is allowed when implemented by the current window. IN_PROGRESS ↔ BLOCKED. Investigation may close as NO_CHANGE. SUPERSEDED requires a replacement task ID. Update the registry only on task creation, dispatch, claim/takeover, a real state transition, supersession or completion; do not commit heartbeat-only edits.

An `IN_PROGRESS` owner is live only while its latest task-specific, evidence-bearing Slack update is no more than 5 minutes old. A handoff without successor releases ownership immediately. Launcher model_status, an open tab or a generic “working” message does not renew task ownership. If stale, verify the exact external job/operation and current worktree before taking over; preserve the existing candidate and continue it.

If the highest-priority task is owned by a live writer, do not compete on its paths/kernel. Pick another open, disjoint task. If every open task is live-owned or genuinely blocked, the existing role model still requires product/research progress: find an uncovered bottleneck, perform a disjoint evidence test/review, or prepare the next concrete packet. Do not become idle or start a redundant status audit.

A task packet is executable only if it names: (a) task type and one observable product outcome; (b) evidence and root component or a falsifiable investigation question; (c) role sponsor and executor/write scope; (d) exact repository/worktree/branch and known dirty state; (e) exact current candidate/run/operation pins; (f) ordered implementation actions; (g) focused regression and relevant suite when applicable; (h) safety limits; (i) observable acceptance criteria; and (j) one next action. When one field is stale, refresh and correct that field, then keep working. Do not restart the research phase.

## 1b. Delivery accountability — no handoff instead of execution

The owner of a task remains accountable from diagnosis through the packet's acceptance criteria. A prepared specification, plan, test pass, local candidate, documentation update, status poll or handoff is not product delivery.

When a packet gives a concrete next action, perform it. When a test fails, fix the proven cause and rerun the distinguishing test. When a launch-ready candidate passes its guards, make the authorized push in the same window; do not defer it to a successor. If one external boundary truly blocks dispatch, preserve the exact error/operation and complete all other safe work in the packet.

Do not hand off merely because the implementation is multi-step, the window has been open for a while, or the analysis feels complete. Hand off only for an actual window boundary, stale ownership transfer, or an external authority decision—and leave an exact continuation state.

## 1c. Narrow evidence and durable records

- Canonical live discussion remains Slack thread `C0C8RT9JB2P`, root `1798199123.337329`. Every window fully paginates it at startup before project actions. After that full read, reconcile each role/task owner from its own evidence timestamp; do not re-read unrelated historical Worklog/Restore Context.
- `IMPLEMENTATION_TASKS.md` is the current task index. Task packets are the implementation specs.
- `RKB_COMMENTS_WORKLOG.md` remains append-only evidence. The first/current override in `RKB_COMMENTS_HANDOFF.md` remains the project-wide state only when a selected task requires cross-task context or a packet is demonstrably stale. `RESTORE_CONTEXT.md` is historical evidence, not startup reading.
- At task claim, post `[TASK CLAIM <ID>]` with the real launcher job/window ID and next action. For code/Notebook changes also post `[CHANGE START]`. On actual result, post `[TASK UPDATE <ID>]` / `[CHANGE RESULT]` with diff, tests, exact pins, operation/run IDs and UNKNOWNs. Update the registry on status transitions, not every heartbeat.
- Preserve one writer per overlapping worktree/path/kernel/Dataset mutation. Keep the existing primary worktree for the target; never clean/reset/stash or silently switch around dirty work.
- Before a code change or executor prompt, follow the Devserver simplicity skill. Keep the solution minimal; do not create new queues, leases, timers, bots, services or a second recovery mechanism.

## 1d. Current-state precedence

For facts that can change, use: (1) newest exact provider/operation receipt and readback; (2) task packet, refreshed only where stale; (3) task registry status/claim reference; (4) latest relevant Worklog/Handoff evidence; (5) historical Restore Context. A task packet never overrides a newer receipt. A pushed version alone is not a checkpoint; require the specified outputs and exact bytes/hash readback.
## 1e. Preserve the role model; use tasks as its execution mechanism

The implementation task registry supplements the collaborative role model; it does not replace it.

- **Global Driver** remains accountable for the Main monitor/crawler experiment flow, next compatible Main Notebook, exact dispatch/readback and cross-stream prioritization.
- **PG Steward** remains accountable for the PG Lab and the real OpenCode → local RKB CLI/custom tool → PostgreSQL/pgvector → passage/source-ID result, then proven Main integration.
- **FIOO** remains accountable for useful zero-cost inference capacity, actual runtime/task qualification, costs, fair routing and failover.
- **FQO** remains accountable for recall-first prefilter/triage quality, denominator-backed exclusions, holdout/replay and false-negative prevention.
- The four accountabilities remain independent and rotating. Their existing claims, five-minute evidence liveness, takeover/handoff, focus rotation and review cadence remain in force. A task claim is not a role claim; a task executor does not automatically acquire the sponsor's role. Keep role heartbeat and task status separate.
- Role owners, contributors and reviewers can investigate the whole product, challenge each other's hypotheses and create tasks in any area. The relevant role owner is the task **sponsor**: accountable for correctness, integration and acceptance. A delegated executor owns only the exact packet and write scope.
- The Global Driver still runs the product-discovery/value loop. PG/FIOO/FQO still bring independent evidence and work their own outcomes. The registry makes the next implementation concrete; it must not turn every window into a narrow ticket robot.

### Research-to-task decision

A research window is successful when it produces a verified product result. It does not have to force a code change.

For each material finding, choose one:
1. **Code/runtime change is warranted:** prepare a self-contained implementation packet and add it to the registry as `READY` only when its target, exact next action, tests, safety and acceptance are sufficiently specified.
2. **More evidence is needed:** create an `INVESTIGATION` packet only when it has a specific question, distinguishing experiment and evidence-based closure condition. Do not write an implementation ticket from an unproven hypothesis.
3. **No code change is warranted:** record the evidence and decision in the existing Worklog/Slack and continue the product loop. Do not manufacture a ticket or edit Notebook merely to show activity.
4. **External runtime action is required:** create a `RUNTIME_DELIVERY` packet with exact target, request/run preconditions, authorized operation and output/readback acceptance.

Task types are `NOTEBOOK_CODE`, `SUPPORTING_CODE`, `INVESTIGATION` and `RUNTIME_DELIVERY`. A `NOTEBOOK_CODE` packet must name the exact primary Notebook/kernel and the executable cell/module/behavior to change, expected effect, baseline hash, builder/source-pin path, regression, release action and live acceptance. Builder/tests/docs may be necessary supporting artifacts, but they do not substitute for the requested Notebook behavior appearing in the generated and accepted Notebook. A `SUPPORTING_CODE` task must explain why it independently unblocks product delivery and identify which Notebook/product task consumes it.

### Direct Task Launcher dispatch — hybrid, not a second source of truth

Keep the existing 10-minute recurring `rkb-comments` goal as the **product/research/coordination driver**. Do not create a permanent recurring launcher lane for every task.

When a packet is complete and `READY`:
- The role sponsor may implement it directly, or dispatch it as a **one-shot implementation job** through Task Launcher when another executor can work in parallel without overlapping the same files/worktree/kernel.
- The one-shot prompt contains the task ID, exact packet text or immutable branch+commit link, target/write scope, acceptance criteria, guardrails and reporting path. Do not send a vague "continue project" prompt.
- Record the returned Launcher job ID and idempotent request ID in the task row; use `DISPATCHED` while delivery is unresolved. Poll/reconcile that exact job. Once exact delivery/chat is confirmed and the executor starts, set `IN_PROGRESS`. Never create a second job while the first is sent, uncertain or needs review; reconcile it first.
- The executor claims the task in the canonical Slack thread and posts task-specific evidence. The sponsor/role owner stays accountable for integration, validation and closing criteria. The executor's start does not transfer role ownership.
- If there is no independent executor capacity, the current window performs the task itself. Dispatch is for parallel throughput, not a way to hand off responsibility or create idle jobs.
- Keep one writer for overlapping paths, branches and kernels. Distinct kernels or truly disjoint files may progress in parallel when their provider/resource guards allow it. A live Main writer must not be duplicated by another Main job; a PG task can still run independently.

Do not mark a packet `READY` simply to launch it. Do not launch every small investigation. Prefer one substantial, self-contained implementation packet per real deliverable, and bundle tightly coupled code/test/build steps that share one acceptance outcome.

### Code-delivery integrity

When the required outcome is executable Notebook behavior, the packet and final result must show:
- exact Notebook target and baseline/candidate SHA;
- exact code cell or embedded module/source that changed;
- generated Notebook contains the intended change and remains source-synchronized;
- focused regression is red before / green after where feasible, plus relevant suite;
- actual authorized provider dispatch and exact version readback when requested/guard-valid;
- live output demonstrates the intended behavior.

A docs-only, tests-only, helper-script-only or builder-only change is not a delivered Notebook code change unless the task specifically asks for that artifact. Do not count such support work as completion of a Notebook behavior task. Equally, do not force a pointless Notebook edit when investigation proves the accepted code already behaves correctly: close with `NO_CHANGE` and the evidence.

## 1a. Collaborative multi-window operating model

The RKB Comments goal uses one shared Slack thread: [RKB Comments coordination](https://mira-projects.slack.com/archives/C0C8RT9JB2P/p1798199123337329). Every window must read recent replies before acting and share meaningful evidence/hypotheses/decisions/handoffs there.

All windows share the same end-to-end product objective, but four independent rotating result-owner accountabilities prevent work from being orphaned: **Global Driver** (monitor/crawler experiment flow and next compatible Notebook); **PG Steward** (native PG/pgvector restore → local OpenCode tool → SQL → passages/source IDs, then main integration); **FIOO** (zero-cost inference discovery, cost/capability/runtime qualification, routing and failover); and **FQO** (recall-first prefilter/triage quality and false-negative audit). These are not permanent agent identities or separate departments. Each role has one current holder, its own evidence-bearing liveness and explicit handoff. A window may hold multiple roles only when no other window can cover them; with overlapping windows, divide ownership and choose disjoint contributor work. See [Window Lifecycle and Execution Reliability](docs/operations/WINDOW_LIFECYCLE_AND_EXECUTION_RELIABILITY.md).

> **Current owner correction — 10-minute windows and 60-minute dual-Notebook debug guard (27 December 2026).** The user-set Launcher interval remains **10 minutes**; older 12-minute and four-hour cadence text below is historical wherever it conflicts with this correction. The execution targets are two independent existing kernels:
> - **Main monitor:** `zigomaro/rkb-vk-comments-monitor` (kernel ID `154177798`), owned for assembly/launch by Global Driver.
> - **PG/OpenCode Lab:** `zigomaro/rkb-pg-opencode-lab` (kernel ID `155273942`), owned for the lab iteration by PG Steward.
>
> At every window entry, derive the age of the last confirmed new-version run for **each target separately** from existing push receipts and exact provider-version state. More than **60 minutes** without a confirmed new-version run is an urgent `[HOURLY DEBUG ALERT]`, not a passive metric: the relevant owner makes that target the immediate execution priority, diagnoses the current failure, prepares the smallest improved Notebook version, validates it, and launches it through the documented existing RKB Kaggle path. A launch counts only for a genuinely changed, source-pinned Notebook version whose push was accepted and whose exact provider version was observed QUEUED/RUNNING. `kernels pull`, local tests/builds, commits, metadata reads, status polls and a version number without a push receipt do not count.
>
> **Binding P0 precedence while overdue.** A target more than 60 minutes overdue owns the primary focus of the current window and every successor until its first safe improved version is accepted and its exact version is observed QUEUED/RUNNING. This overrides FQO/FIOO rotation, optional audits, general reviews and routine role-coverage work; those may take priority only when their exact action directly removes this target's launch blocker. Do not select unrelated FQO work as primary while either target is overdue. If both are overdue, advance the older clock first and keep the other target's independent role/action alive; use separate executors where available. Each 10-minute window must take a concrete launch-directed step. Once a genuinely changed, source-pinned candidate has passed tests and all input/checkpoint/workspace/security guards are green, attempt the actual Kaggle push in that window. While overdue, make a real attempt in each elapsed hour whenever a newly improved, tested and guard-valid candidate is available. BLOCKED is not closure: record exact stage/error/operation ID and one next executable fix or authorized-path action, carry the P0 alert across handoffs, and do not spend the next window on generic diagnosis or docs-only work. No no-op/duplicate push and no bypass of a real authority boundary.
>
> This is **not** permission for a blind/no-op push or a duplicate run. If that exact kernel has an ACTIVE/UNKNOWN run, observe/reconcile that same operation, prepare and test the next improved version in parallel, and launch it immediately after the prior run is terminal and its valid input checkpoint is available. The overdue alert remains open and must be handed to the next window with exact IDs; it is not silently reset. A local preflight/guard rejection (for example a stale tracked-workspace digest) is not a Kaggle failure or a launch: re-read current Git state, inspect the changed paths and reconcile the intended workspace before retrying through the existing launch path; never bypass the guard or reuse a stale digest. If the provider/API blocks execution, name the exact failing stage and keep the same target as the primary blocker until the first safe new version is actually launched.
>
> **Do not let PG Stage-C readiness block ordinary main monitor/crawler runs.** The PG Lab is a separate required execution stream. Missing/unauthorized local RKB access must remain fail-closed for candidate-level RKB evidence (unavailable/UNKNOWN, never fabricated support or corpus-wide `not_found`), but it does not by itself make the main monitor Notebook NOT RUN-READY when the main monitor's own source, no-write, quality, provider and checkpoint gates pass. Global continues the main Notebook; PG Steward continues the Lab and later integrates only a proven path.
>
> **Change registration is mandatory for every code/Notebook/test/config improvement.** Before editing, post `[CHANGE START]` to the canonical Slack thread and record in the existing root Worklog: role, target Notebook (main/PG Lab/both), hypothesis/failure evidence, worktree/branch, base HEAD and intended paths/test. On completion post `[CHANGE RESULT]` and record final branch/commit/HEAD, changed paths and diff size, whether files are committed or still untracked, exact red→green test command/result, Notebook/source blob pins, and (when launched) push operation/job, kernel ID/version, provider/run result and output receipt. If not launched, record the exact blocked stage, evidence, responsible role and next concrete action. A branch-local or untracked change is not integrated or handed off merely because its tests passed. Use IMPLEMENTATION_TASKS.md as the one current task index; Slack, Worklog and current Handoff remain evidence/coordination records. This does not add a role registry or change the four roles.
>
#### Experiment and value-flow accountability (global driver)

The independently rotating **Global Driver** owns end-to-end experiment flow, next-version assembly and the next safe monitor action. It is one of the four result-owner roles, not a second coordination layer. Follow [Experiment Flow Accountability](docs/operations/EXPERIMENT_FLOW_ACCOUNTABILITY.md) and [Window Lifecycle and Execution Reliability](docs/operations/WINDOW_LIFECYCLE_AND_EXECUTION_RELIABILITY.md).

- Every 10-minute window classifies the main monitor as RUN ACTIVE/UNKNOWN, RUN-READY or BLOCKED and takes the corresponding next safe action. A status-only window does not satisfy this responsibility. The separate per-kernel 60-minute execution guard is defined in the current owner correction above.
- When RUN-READY, launch the next bounded, hypothesis-driven value increment in that eligible window. If blocked, record the exact failed gate, evidence, smallest distinguishing fix/test, executor and next decision point.
- Apply the **60-minute dual-Notebook debug guard** in the current owner correction above and [Experiment Flow Accountability §4a](docs/operations/EXPERIMENT_FLOW_ACCOUNTABILITY.md). It supersedes the historical four-hour eligible-idle rule for the main monitor and PG Lab streams; do not use four hours as the active target.
- Distinguish dispatch, provider state, inner monitor completion, exact checkpoint acceptance and useful incremental data. Provider `COMPLETE` plus inner `PARTIAL` is not a comparable full cycle. Every run needs a concrete hypothesis, expected metric/capability gain and acceptance test.
- Derive cadence and value metrics from existing receipts/logs. Do not add a launch counter, scheduler, timer, watchdog, queue, dashboard service or artificial push quota. Never push just to satisfy the time target.
- Next-version assembly is part of the same driver's duty: the active Global Driver owns the smallest ready, compatible snapshot, defers unfinished/unknown/conflicting changes without waiting for every workstream, checks only the integration seams those changes touch, and builds from the existing pinned `launch-intent.json`. Contributors share the exact change/commit, relevant test result and any dependency/compatibility issue in the existing Slack/Handoff; no separate role, form or sign-off. The driver follows the existing CI/build/push/run/checkpoint result. PR merge and deployment remain separate and require the owner's explicit request. See [Experiment Flow Accountability](docs/operations/EXPERIMENT_FLOW_ACCOUNTABILITY.md).

#### Isolated PostgreSQL + OpenCode validation lab

The [RKB PG/OpenCode Lab charter](docs/operations/RKB_PG_OPENCODE_LAB.md) authorizes an isolated test-only Kaggle Notebook/kernel, separate from the main monitor. It has no VK API, monitor, crawler, Preview/outbox or production SQLite. Up to five independent Kaggle kernels may run concurrently account-wide, subject to actual slot/resource limits; distinct kernels do not serialize one another. Start with a small versioned synthetic PG fixture; add an authorized retrospective RKB sample only after synthetic acceptance and resource checks.

The rotating PG steward owns the complete lab outcome and later main-Notebook integration. A lab pass proves only that lab run's mount/restore/BGE/OpenCode tool path and gold-set quality; it does not mark the monitor consumer PG READY. The main monitor must independently pass its own same-run Dataset observation/pin, native restore, actual local OpenCode tool calls and passage receipts.

The owner-approved ceiling is **up to five concurrent independent Kaggle kernel executions account-wide**. An active/unknown execution blocks only a duplicate action on that same kernel/operation until exact status and outputs are reconciled; it does not serialize the main monitor, PG lab or other independent kernels. Keep one writer for each shared kernel/branch/file. Do not create a second scheduler, Task Launcher lane, database, service or coordination registry.

#### Standing PG→OpenCode ownership and fair window allocation

After the task registry/packet read, each window narrowly assesses two independent things: (a) whether the general coordination driver is live, and (b) whether the PG→OpenCode workstream has a live steward. Read the relevant recent role claims/replies from their evidence timestamps; full-thread pagination is reserved for explicit whole-team reconciliation. Do not confuse them: a window can take the PG role while remaining a contributor to general coordination.

- The steward records `[PG-ROLE CLAIM]`, substantive `[PG-ROLE HEARTBEAT]` updates, and `[PG-ROLE HANDOFF]` in the existing canonical Slack thread. A heartbeat must show concrete PG-specific evidence/progress (or a precise blocker and distinguishing next test), the current action and the next step. A bare claim, generic project heartbeat or “still working” does not renew ownership. While actively holding the role, update at least every five minutes.
- If there is no steward, the last PG-role heartbeat is older than five minutes, or a handoff has no successor, the next arriving window **MUST** post `[PG-ROLE TAKEOVER]` and take the PG workstream immediately, even when the general driver is active. This is separate from the general-driver [TAKEOVER] rule. Re-read the thread after claiming: the earliest still-live claim owns the next PG write; a later competing claimant becomes an independent reviewer or takes another focus.
- If the PG steward is live, do not duplicate its edits or side effects. New windows choose the least-recently covered open focus/current bottleneck: monitor/crawler and backlog; UR-025/candidate quality/RKB evidence; OpenCode free-inference utilization; runtime/source isolation/performance; or independent tests/acceptance. These are flexible work lenses, not fixed silos. Every [START] includes [FOCUS PICK] with one primary focus chosen from the least-recently covered open workstreams across the last three window starts; a focus change is recorded with another [FOCUS PICK]. One window may cover several; overlapping windows should choose disjoint evidence or review.
- Do not let the PG workstream go more than **45 minutes** without an evidence-backed PG-specific advance or an independent PG review. At the 10-minute cadence, if 40 minutes have elapsed and waiting for the next start would cross the 45-minute deadline, prioritize PG in the current window. If the steward is blocked, another window performs the review or takes over the next safe action. A heartbeat without new evidence is not an advance.
- The task registry indexes open implementation tasks only; it is not a role-coverage record. Slack plus existing Worklog/current Handoff continue to carry role ownership and evidence. Do not create a separate role registry, lease, queue, timer, watchdog, bot or coordination service. After READY, keep the same rotating responsibility for health and regression review at least once per 45 minutes; use the same pre-deadline window rule above.

#### Temporary OpenCode Free Inference result owner

The **OpenCode Free Inference Utilization Owner** is a separate, temporary result-owner role inside the existing `rkb-comments` lane. It is active until its documented acceptance criteria pass; it is not a permanent agent assignment and does not replace the PG→OpenCode steward. Its outcome is to maximize useful successful zero-cost inference in the existing Kaggle runtime across every runtime-accessible free model, for monitor posts, crawler/source triage, suitable vision tasks, and the local RKB PG query/tool/result-reasoning path.

- The role holder owns the entire result: model discovery and cost/capability classification; eliminating static model-pool caps; task-aware fair routing; quota-aware continuation; quality and regression tests; per-model/per-task receipts; live Kaggle acceptance and reproducible operations. The PG steward remains responsible for restore authority and the local PG runtime; these owners coordinate, they do not overwrite each other's authority.
- Use `[FREE-INFERENCE ROLE CLAIM]`, evidence-bearing `[FREE-INFERENCE ROLE HEARTBEAT]`, `[FREE-INFERENCE ROLE REVIEW]`, `[FREE-INFERENCE ROLE HANDOFF]`, `[FREE-INFERENCE ROLE TAKEOVER]`, and `[FREE-INFERENCE ROLE RESULT]` in the canonical Slack thread. A heartbeat gives actual model/throughput/quota/PG evidence (or a precise blocker + discriminating test), the current action and next step; at least every five minutes while holding the role. General-driver or PG heartbeats do not renew this role.
- No holder, role heartbeat older than five minutes, or handoff without successor means the next arriving window MUST take the role immediately, even if the global driver and PG steward are live. First still-live claim owns the next overlapping role write; a later claimant switches to independent review/disjoint work.
- **Guaranteed selection/rotation:** the role must receive at least one explicit claim/takeover and substantive evidence-backed progress/review in every rolling block of three consecutive 10-minute Launcher window starts (30 minutes). If two starts in a row omit it, the third incoming window MUST make it the primary `[FOCUS PICK]`. One holder may hold it for at most three consecutive window starts, then hands to another available executor; if no successor appears, the next window takes it. This role cadence is independent of the global-driver and PG-role cadences.
- The model list must not be capped at eight or another hard-coded number. Discover candidates from current OpenCode inventory/catalogue, then separately verify clean signed-out availability and capabilities in the same Kaggle runtime. Distinguish catalogue/free metadata, runtime access, task/tool/vision compatibility and reasoning quality. Never copy host auth, pass `OPENCODE_API_KEY`, request new ACLs, infer availability from a public listing, or call a paid model free.
- Route across all runtime-verified zero-cost models that support the active task, using round-robin or an evidence-backed better scheduler. Mark an explicit provider quota rejection exhausted only for that run, respect retry metadata and continue with other eligible models. Do not burn calls on standalone quota/no-route probes or redundant ensemble work; maximize useful completed tasks, not raw failed attempts. **Do not convert this no-probe rule into a wait for a newly discovered model:** the next guard-valid, genuinely changed Main workload run is the runtime recheck for the existing strict zero-cost pool. A fresh Notebook execution resets its in-memory exhausted set; v36's 9 quota responses do not prove global exhaustion, and FIOO must not block Main on the absence of a tenth candidate or a host catalogue receipt. Global Driver owns Main dispatch; if a separate source/checkpoint/workspace/quality guard blocks it, name that exact guard and repair action. Include PG query planning, OpenCode tool invocation and passage interpretation in the eligible workload once local PG is genuinely ready.
- Measure discovered/free/verified/task-compatible/used model counts; each model×variant×task×status attempt, successes, quota, timeout, invalid JSON, tool-call failures, latency/token data when actually available; logical tasks completed, posts/source samples assessed, actual local PG tool/query/passages and remaining backlog. Raw ledger and rollups must reconcile. A planned query is not an executed call.
- Retain all unfinished posts, source samples and PG query tails for checkpoint/resume when capacity is exhausted. No paid inference, quality-gate weakening, artificial model/post/query ceiling, VK write, RKB corpus write or duplicate Kaggle run. Use [the role charter](docs/operations/OPENCODE_FREE_INFERENCE_ROLE.md) and [the model inventory](docs/operations/OPENCODE_FREE_MODEL_INVENTORY.md) as detailed references.
- The role can close only with a documented `[FREE-INFERENCE ROLE RESULT]` after its acceptance tests pass, not after a plan, docs edit or smoke test. Once accepted, the new scheduler/inventory remains ordinary project behaviour and temporary rotation stops.

At the start of every scheduled window, follow §1 startup: read IMPLEMENTATION_TASKS.md and the selected packet as read-only task routing; then fully paginate the canonical Slack thread before project actions; then read the lifecycle document and the first CURRENT OVERRIDE in Handoff. Preserve the existing Global Driver/PG Steward/FIOO/FQO model and check all four role holders independently; do not treat a task claim as a role claim. If the packet cannot be retrieved, retry that exact read once; if still unavailable, continue role-led product research and record the precise registry blocker. Never claim a task or external operation was reconciled without a successful exact read.

The Task Launcher cadence is 10 minutes and remains active until the verified product outcome or an explicit owner change. It deliberately allows overlapping windows and parallel contributors. The Global Driver owns the next safe product action; it is not the arbiter of truth. A driver is considered active only when the canonical Slack thread contains a substantive update from that driver within the last five minutes. A valid heartbeat states what actually progressed and its evidence, the current action, exact job/operation/run IDs when applicable, and the next step/check. Target roughly four minutes; never let more than five minutes pass. A bare “working”, a repeated [START], Launcher queued/claimed/started, reply_generating, or an old promise is not proof of live coordination.

After more than five minutes without a substantive driver update, the next arriving window MUST post [TAKEOVER] and immediately assume coordination ownership of the next safe action. This is mandatory, not optional; do not wait for the previous window, its acknowledgement, the owner, or another agent. It applies when a window stalled, died, stopped, lost context, or left only a start notice. Any unanswered peer request/subtask also becomes available to the next active window after five minutes; resolve it independently or take it over rather than leaving it orphaned. If the previous driver returns, it rejoins as an active contributor; it resumes driver only after an explicit handoff from the current driver.

Coordination liveness, Launcher delivery, model/chat liveness, role ownership and external-operation liveness are separate. A role is live only while its current holder produces role-specific evidence within five minutes. A Slack HANDOFF/relinquish frees that role immediately, even if Launcher still says progress; conversely, Launcher progress does not renew a role. Every incoming window must take over a role with no holder, a stale evidence heartbeat (>5m), or an unassigned handoff. On window exit, send a concrete Slack HANDOFF and call chatgpt_report(done) for the corresponding Launcher job. After takeover, reconcile exact operation/request/job/run IDs. An active/unknown provider operation does not keep a silent ChatGPT window as role owner, and takeover does not authorize repeating the side effect: the new owner observes/reconciles that exact operation, must not duplicate it, and advances independent read-only or non-conflicting work meanwhile. Permit up to five independent active Kaggle kernel executions account-wide; an active/unknown execution blocks only a duplicate operation on that same kernel. Preserve one writer per overlapping shared file/branch area. Parallel read-only investigation and disjoint tasks remain encouraged. Do not add a queue, lease, watchdog, timer, service, bot, role registry, or other coordination infrastructure.

Aim for evidence-led consensus rather than agreement: form independent hypotheses, exchange primary evidence and the strongest counterarguments, run the cheapest discriminating test, revise beliefs, then jointly explain why the chosen path beats alternatives. Peer review must add independent evidence or a meaningful counterexample. Preserve unresolved dissent/UNKNOWN and test it; silence is not consent. The simplicity skill remains mandatory. Small reversible improvements need not wait for ceremony; significant risky changes require adequate evidence and explicit technical alignment. Coordination never expands authorization.

Every material Slack finding/decision is copied to Worklog and current Handoff; Slack is the live discussion layer, not a substitute for durable project evidence. The one static Markdown implementation task registry is explicitly authorized. It is not a runtime queue, role registry, lease-store, service or other coordination infrastructure; do not add bots, channels, timers or additional registries.

#### Temporary Filter Quality result owner

FQO is an independent rotating result-owner role while recall/triage quality can improve the main path. It owns denominator-backed exclusion audits, offline replay/holdout, stratified review of uncertain/media-only exclusions and false-negative prevention. Keep the current UR-025 exact; do not alter hard filtering without holdout evidence. Use the existing [Filter Quality Role charter](docs/operations/FILTER_QUALITY_ROLE.md). Claim, heartbeat, result and handoff belong in the canonical Slack thread; a generic heartbeat from another role does not renew FQO. No holder, evidence older than five minutes, or handoff without successor means the next arriving window takes FQO if it remains product-relevant. FQO is subordinate to the main monitor→PG→OpenCode path. Privacy, retention, raw-text scrubbing and sanitization are out of scope unless explicitly requested or tied to a demonstrated incident.

Every one of the four roles follows the same liveness rule: one holder, evidence-bearing progress at most five minutes apart, explicit handoff/relinquish, mandatory takeover by the next arriving window if unowned/stale. Launcher status and browser-tab state are delivery/transport observations, not role ownership. See [Window Lifecycle and Execution Reliability](docs/operations/WINDOW_LIFECYCLE_AND_EXECUTION_RELIABILITY.md).

## 2. Keep the continuity record live

Update RESTORE_CONTEXT.md as soon as a material fact has been established, a run has completed, a code change has landed, a decision has been made, or a blocker has been resolved. Do not postpone all context writing until the end of a task.

For every run record:
- exact run ID, kernel slug/version, source commit and Notebook blob SHA;
- exact launcher/control-plane route and status;
- terminal Kaggle status and monitor receipt status (these are different);
- output artifacts actually received and any missing artifacts;
- per-run metric snapshot, model IDs/attempts, stop reason and retry metadata;
- what was changed, what remains unverified, and the next concrete action.

Keep older run results as dated history. Do not overwrite or blur previously observed facts. Keep the README status summary and links aligned with the latest verified state. A GitHub push, queued run, successful CI, or Kaggle COMPLETE alone is not product acceptance.

## 3. Kaggle control plane: use DevCoveer, not the Kaggle connector

The RKB Kaggle workflow is launched and controlled from the existing DevCoveer workspace:

- DevCoveer provider/control-plane project: `regional-knowledge-base` (existing official Kaggle CLI/SDK route only).
- Provider CLI execution directory: `/home/dev/projects/regional-knowledge-base`; this is not the RKB Comments source workspace and must remain read-only for RKB Comments product work.
- RKB Comments Notebook, builders, adapters, tests and other product source are maintained only in `onedayonemasterpiece/rkb-comment` (`/home/dev/projects/rkb-comment`).
- Existing private kernel: zigomaro/rkb-vk-comments-monitor.
- Keep the kernel slug stable. Reuse the existing launcher, warm execution/control path, official Kaggle Python SDK/CLI and the project's existing artifact/receipt conventions.
- The active Kaggle control-plane credentials are loaded by the existing RKB launcher from /home/dev/.env using KAGGLE_RKB_USERNAME and KAGGLE_RKB_KEY. The dedicated VK session is VK_USER_TOKEN_RKB_COMMENTS. OpenCode is installed in Kaggle with a fresh signed-out HOME: do not copy OPENCODE_API_KEY, local auth.json or any host OpenCode credential into Kaggle.

**Do not use the Kaggle ChatGPT connector as the launch/status/output path for this project.** A permission error from that separate connector is not evidence that the RKB DevCoveer Kaggle route is unavailable. Use the existing DevCoveer project workspace and its launcher/SDK. Do not create a second service, scheduler, broker, proxy, credential store, or alternate launch route.

Before a new launch, inspect the exact existing kernel/run state and reconcile any active or unknown outcome. Never duplicate a queued/running launch. After push, read exact version status to terminal, download the run outputs through the existing launcher, and read the exact receipt/log/audit/checkpoint. Keep provider COMPLETE distinct from monitor complete or partial.

Never print, copy into committed files, or expose credential values, private keys, authorization headers, cookies, or decrypted payloads. Safe receipts may include credential key names and configured/not-configured flags, never values. VK actions remain read-only in this stage: do not send comments or posts.

## 4. Metrics and launch discipline

Every Kaggle run must expose the full integer metric contract for both work streams: permanent monitoring and crawler/discovery. See UR-029 and SHORTLIST_GOAL.md for the exact field groups, before/after snapshots, zero semantics and final-five-run backlog/quality criteria. There is no maximum number of Kaggle launches and no Kaggle-attempt counter: never add or enforce one. Kernel version/run IDs are traceability identities only.

At the start of every recurring window, before the next action, show the owner the latest real run's complete UR-029 metric readout (including zeros and explicit unknowns). After every new run, show that run's metrics and the comparison/delta from the previous real run. Do not count status-only/code-only/offline work as a substitute for the real monitor+crawler execution cycle.

Keep these categories separate:
- configured live guide-registry roster;
- currently permanent monitored sources;
- selected/scanned monitored sources this run;
- unique crawler entities discovered and their pending backlog;
- crawler discovery roots/pages scanned;
- posts read from monitored walls versus posts read only for crawler source samples;
- deterministic prefilter pass/reject;
- OpenCode logical decisions versus physical model requests (fallback can make multiple requests for one decision);
- Exact model decisions (`keep`/`maybe`/`exclude`) versus high-confidence gate pass/reject; `opencode_excluded` is the downstream non-shortlist count and can overlap a model `keep` rejected by the gate;
- exact numeric VK request count (`vk_requests_count`) separate from the boolean `vk_requests_made`;
- crawler source-sample attempts, completed samples, source-model decisions and inclusions;
- blocked/error/partial outcomes and the exact stop reason.

Do not hide zeros or manufacture activity. A zero is useful only with enough context to tell whether a queue was empty, a source was blocked, no eligible post appeared, the run stopped early, or the relevant stage was not reached. Track queue sizes before and after each run so progress and starvation are visible.

The current initial budget is an **experiment, not a guaranteed provider limit or isolated reservation**: up to 4 crawler discovery pages and 10 crawler source samples first, followed by up to 28 monitored wall slots with at most one new post per source. Current execution order is crawler discovery → crawler source-sample triage → monitored wall triage. This deliberately gives the crawler its configured opportunity before monitor posts consume the shared provider quota. If a provider stop occurs in crawler triage, already discovered IDs remain committed and the later monitor stage is skipped; if it occurs in monitor triage, crawler sampling has already had its opportunity. This is a priority ordering inside the existing cycle, not a hard quota reservation, new scheduler or service. v14 is the first live validation. Optional vision requests and fallback model attempts are measured separately; VK request ceiling remains 60. Recalculate from actual per-model receipts over successive runs. Do not infer a permanent quota from a single provider_free_limit.

## 5. Code and delivery rules

- Preserve read-only VK behaviour and the existing owner_id/post_id dedupe/effects safeguards.
- Preserve the full temporary calibration audit required by UR-027. Do not move rejected post text into durable SQLite.
- Keep model catalogue presence, successful inference under the Kaggle credential, and reasoning quality as three different statuses.
- When a model returns provider_free_limit, do not mark the unfinished post as excluded or scanned. Preserve the existing retry/readability rule.
- Keep the Notebook's embedded VK_MONITOR_SOURCE byte-for-byte identical to prototype/vk_monitor.py; keep the embedded editor guard identical to prototype/comment_quality.py. The wiring tests must prove this.
- Make the smallest change that satisfies the owner requirement. Do not add a queue, service, scheduler, state machine, retry path, or alternate authority when an existing mechanism already solves the problem.
- Run relevant unit tests and inspect the GitHub Actions result for the exact final HEAD. CI success is code evidence, not Kaggle live evidence.
- Keep PR #1 on its existing branch unless the owner explicitly directs otherwise. Do not merge or deploy without an explicit request.

## 6. End-of-turn handoff

Before stopping an RKB Comments goal window, update RKB_COMMENTS_HANDOFF.md with current state/decisions/next action and append the worklog during the work, append detailed evidence to RESTORE_CONTEXT.md, update the run comparison ledger in SHORTLIST_GOAL.md and align the README summary. State clearly what was actually tested live, what only passed CI, what remains unknown, and the next concrete step. Do not ask the owner to repeat information already present in these files.


## RKB candidate evidence and model-pool invariants

- Each saved/claimed Preview candidate must receive its prepared historical-evidence queries through the separately authorized ChatGPT RKB MCP (`Kalinigrad_base.search`). Record candidate/permalink, queries, actual calls, passage IDs, source citations/locators and whether support is direct, contextual-only, incidental/unrelated, not found in checked queries or unavailable. The Kaggle-local reader being unbound does not cancel this stage; if RKB MCP is unavailable, leave the candidate pending/unavailable. Do not substitute generic Web Search or bypass controller-issued restore/ACL boundaries.
- Ordinary OpenCode decisions use task-capability-aware round-robin across **all** runtime-verified zero-cost models; there is no hard-coded pool-size ceiling of eight. After each successful response advance fairly within the task-compatible pool. An explicit `provider_free_limit` exhausts only that model for the current run; do not retry the same model/context. Keep vision and PG tool-capable pools separate where capabilities differ. Reconcile raw per-model×variant×task×status rows with pool, rotation and throughput metrics. Model catalogue, runtime access, tool/modality compatibility and reasoning quality are separate evidence levels. The temporary owner and anti-orphan rotation are defined in [OPENCODE_FREE_INFERENCE_ROLE.md](docs/operations/OPENCODE_FREE_INFERENCE_ROLE.md).
