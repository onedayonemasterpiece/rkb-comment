# RKB-DISP-001 — Task dispatcher blocks progress / parallel execution contract

- **Status:** OPEN — initial audit recorded; corrective work not yet complete.
- **Opened:** 2027-01-02
- **Canonical repository:** `onedayonemasterpiece/rkb-comment`, default branch `main`.
- **Observed main HEAD:** `d7f4b843a9a0fa73953bc61e16e00947c3010d20` (2027-01-02 14:26 UTC).
- **Purpose:** keep a cumulative, evidence-based record until the task system reliably produces parallel, incrementally integrated product work.

## Symptom and required outcome

Task windows can spend time on selection, role/ownership checks, handoff/preflight and status reporting instead of advancing implementation. The desired system must support concurrent independent agents, bounded/decomposable work, continuation from the same usable attempt, executor-owned integration into `main`, and proactive removal of blockers without allowing stale workspaces or broad reservations to freeze unrelated work.

## Owner requirements (baseline)

1. Multiple independent tasks must make real concurrent implementation progress.
2. Each executor owns its changes and integrates its tested work into `main`.
3. Partial windows may continue the same task and same usable checkout; restart from clean current `main` only when technically preferable.
4. Worktree/handoff ownership must never create repository-wide or path-name-wide locks.
5. Complex work must be decomposed into window-sized, independently verifiable slices; any executor may split an oversized task when needed.
6. A separate planner owns reverse planning and proactive, high-authority deblocking across the planning/control plane.
7. A stale workspace must never block a clean new attempt from `main`; no migration/release/cleanup prerequisite.
8. The task itself normally resolves its integration conflicts by updating from `main`; a separate integration task is an exception for genuinely cross-task conflicts.
9. Task selection must inspect all unfinished work, not only rows already marked `READY`.
10. Planning must identify several independent tasks and be able to launch several child windows in the same planning session.
11. Planning starts from the accepted product outcome, traces prerequisites backward and forward, checks dependencies/cycles, performs gap analysis and proactively clears critical-path blockers.
12. Slack reads are limited to recent updates (target last 30) and already-pinned messages where available; start a fresh thread at 1,000 messages.
13. Every agent optimizes for verified product outcome, not reports or status transitions.
14. Kaggle access errors must first be diagnosed as invocation/routing mistakes where plausible; use the existing project code and official DevCoveer Kaggle CLI route, not a generic access-blocker assumption.
15. Remove any requirement to preflight the capabilities of a child chat that does not yet exist.

## Initial audit — 2027-01-02

Evidence snapshots from canonical `main`:

- `AGENTS.md`: blob `e9c74ff0044a9b62ec19a60f914af2ef710c39ff`.
- `docs/operations/IMPLEMENTATION_TASKS.md`: blob `ff1d6356123ae6114d0b782fde5672d0abb5a44f`.
- `docs/operations/WINDOW_LIFECYCLE_AND_EXECUTION_RELIABILITY.md`: blob `9905640127ccfed10b45af867cdf278bdb8596ff`.
- `docs/operations/RKB_COMMENTS_HANDOFF.md`: blob `2c878d98b62d49d32778e0e351171ad59418e146`.

Active goal configuration observed:

- `rkb-comments-tasks`: enabled, 8-minute interval, prompt updated `2027-01-02T14:20:09.304Z`; it is configured as the sole implementation dispatcher.
- `rkb-comments-plan`: enabled, 90-minute interval, prompt updated `2027-01-02T14:10:14.560Z`; it is explicitly forbidden from dispatching implementation children.
- `rkb-comments`: enabled, 10-minute interval, prompt updated `2027-01-02T14:12:19.170Z`; it does not dispatch implementation children.

### Requirement-by-requirement assessment

| Requirement | Initial result | Evidence / discrepancy |
|---|---|---|
| Parallel independent implementation | **PARTIAL / mechanism present** | `AGENTS.md` allows separate attempt workspaces, same-path edits in separate branches and multiple Launcher starts without a per-window cap. Handoff records two independent jobs/chats/handoffs (SCREEN-005 and METRIC-003), but at that snapshot neither had test/merge acceptance. |
| Executor owns merge to main | **MATCH** | Task prompt assigns branch, focused tests, PR, checks, merge and tested-SHA verification in `origin/main` to each implementation executor. |
| Continue same usable attempt / checkout | **MATCH** | Lifecycle says continue the same workspace when continuing the same attempt and it is usable. |
| Clean retry independent of old handoff | **MATCH** | A fresh attempt from current `main` gets a new `workspace_key`; no old-workspace migration, release, inventory or cleanup is required. |
| No global worktree/path lock | **MATCH IN CURRENT RULES; CHECK STALE PACKETS** | `AGENTS.md` scopes serialization to one physical checkout, live non-forkable effects and target-branch integration. Same repository paths in separate worktrees are allowed. |
| Bounded decomposition by any executor | **PARTIAL** | Planner must split proven gaps into independently verifiable tasks; task executor may add a linked prerequisite. There is no clear universal rule requiring any executor to split an oversized assigned task when it cannot fit a window. |
| Planner with broad privileged deblocking authority | **PARTIAL** | Planner has exclusive authority over planning/task-control, priorities, assignments, prompts, selectors, scheduler and continuity. This does not grant actual elevation of external credentials, ACLs, tool permissions or safety boundaries. |
| Task selection beyond READY | **MATCH** | Task prompt explicitly evaluates all unfinished P0/P1 rows and traces DRAFT/IN_PROGRESS/BLOCKED/VERIFY work to actionable roots. |
| Planner launches several children in one planning session | **CONFLICT** | Planner prompt and `AGENTS.md` say planner must not call `chatgpt_start`; `rkb-comments-tasks` is the sole dispatcher. This directly differs from the requested planning-session dispatch behavior. |
| Reverse planning / gap / dependency analysis | **MATCH** | Planner prompt starts from accepted production outcome, traces prerequisites backward and downstream effects forward, checks dependencies/critical path, and looks for parallel branches. |
| Slack last 30 / pinned items / rollover at 1,000 | **GAP / CONFLICT** | Current rules use a saved watermark/task-specific updates, but do not cap reads to 30. The task prompt says not to create a new thread. No Slack pins retrieval tool was exposed in the available connector; starred items are not pins. No 1,000-message rollover rule exists. |
| Product outcome over reporting | **MATCH IN PRINCIPLE** | Task prompt prioritizes implementation/prerequisites and says status, dispatch or handoff alone is not progress. Durable evidence reports remain required after substantive work. |
| Kaggle route and access diagnosis | **MOSTLY MATCH; LIVE TEST NOT RUN IN THIS AUDIT** | `AGENTS.md` records the supported route `kaggle_cli(project="rkb-comment")` from `/home/dev/projects/rkb-comment` with profile `zigomaro`; external blocking is allowed only after supported routes are exhausted. |
| Remove future-child capability preflight | **CONFLICT IN LIFECYCLE DOC** | `AGENTS.md` and current task prompt say the sender must not preflight a context that does not exist. The lifecycle document still says the sender must confirm the future recipient's tools/handoff before dispatch. |
| Slack startup bounded to recent updates | **CONFLICT IN LIFECYCLE DOC** | `AGENTS.md` says read only task-specific updates after the saved watermark and never replay the full thread. Lifecycle entry still says to fully read the canonical Slack thread and check all four role holders. |

## Corrective work still required

1. Decide and implement one consistent dispatch authority: the requested behavior is for the Planner to launch multiple independent children in the same planning session. Remove the conflicting sole-dispatcher rule or explicitly redesign the ownership boundary without introducing duplicate starts.
2. Reconcile stale lifecycle clauses: delete future-recipient preflight; remove full-thread replay and blanket four-role checks; make recent-message retrieval bounded.
3. Add the requested Slack policy: target last 30 new messages, consult pinned messages only when the available Slack surface exposes them, and roll to a fresh root thread at 1,000 messages. Do not build a parallel pin registry.
4. Make task-size/decomposition guidance explicit for every executor, while keeping slices independently testable and avoiding artificial microtasks.
5. Keep same-attempt workspace continuity explicit across partial windows, and preserve the existing clean-main fallback.
6. Clarify that ordinary integration conflicts belong to the task executor; a separate task is permitted only for a genuinely cross-task integration problem.
7. Verify planner privileges against actual connected tool permissions; do not confuse delegated engineering authority with credential/ACL or safety-policy elevation.
8. Exercise real parallel implementation through tested merges, not merely Launcher submissions or progress reports.

## Evidence still UNKNOWN

- End-to-end proof that multiple independent agents can make code changes concurrently and each merge a tested SHA into current `main`.
- Whether every active task packet has been reconciled with the latest no-global-lock rules.
- Live Kaggle CLI launch/readback under the current session; this audit relied on the previously recorded supported route and did not launch a kernel.
- The Slack thread's exact current message count and whether a pin-reading method is available outside the inspected connector surface.

## Change log

- **2027-01-02 — opened:** recorded owner requirements and first comparison against current `main` and active goal prompts. No product source, task packet, goal prompt or running workspace was changed by this audit. This incident file is the only intended repository change in this step.


## Corrective execution and verification — 2027-01-02

This section supersedes the initial audit's "Corrective work still required" items to the extent listed below. No product implementation child was selected or dispatched by this corrective-maintenance work; Planner and the recurring task goal retain that responsibility.

### Canonical instructions corrected on `main`

- `AGENTS.md` — commit `5e5e3afb300ae305727524d24486aaf07afcdb5a`, blob `1081b1c34093e8d176c8c110366a9d8273254d6e`. Removed the legacy paragraph that made `rkb-comments-tasks` the only dispatcher. Now the Planner may batch-dispatch and the task goal remains the routine dispatcher, both guarded by the same per-task CAS / unique `request_id`. Discovery covers all unfinished actionable tasks, not READY alone. Added bounded Slack policy, decomposition authority and direct DevCoveer Kaggle CLI route.
- `docs/operations/WINDOW_LIFECYCLE_AND_EXECUTION_RELIABILITY.md` — commit `c3f8800a40418366117f8751ba23363233bc39b5`, blob `7772a33bbc958a84f8304c948372fe99f35fff78`. Removed the Planner prohibition, the task-goal-only CAS rule and READY-only dispatch wording. Replaced the invalid `workspace_key=<stable Task ID>` rule with stable `task` + unique per-attempt `workspace_key`; new attempts may start from current `main` without predecessor migration/release/cleanup. Clarified same-attempt continuation and physical-write/effect-only serialization.
- `docs/operations/RKB_COMMENTS_HANDOFF.md` — commit `06733e02774877c7bc903e5cd2402a42f597895c`, blob `bd7b3111539c73ac0e9ed031991ed9e37af165c`, followed by the successor-root-pointer clarification commit in this update. Added a top-priority override that explicitly supersedes older sole-dispatcher instructions and defines dispatch, decomposition, merge, workspace, Slack, Kaggle and recipient-preflight rules.
- The previous Planner prompt referenced `docs/operations/AGENTS.md`, which does not exist in this repository. It now resolves the active root from root `AGENTS.md` plus the first current override in `RKB_COMMENTS_HANDOFF.md`.

### Active Goal prompts corrected and read back

- `rkb-comments-plan`: enabled, 90-minute interval; latest prompt save `2027-01-02T15:11:54.599Z`, 27,872 characters. It may dispatch multiple independent implementation children in one planning session using the shared per-task CAS. READY is a lifecycle result, not a discovery filter. It may decompose and make a task executable, but does not implement the product feature itself.
- `rkb-comments-tasks`: enabled, 8-minute interval; latest prompt save `2027-01-02T15:11:18.653Z`, 27,223 characters. It remains the routine selector/dispatcher and now dispatches any complete executable slice after setting READY only where the lifecycle requires it; blocked parents do not suppress independent helper/source/test slices. Slack reads are capped at 30 latest messages plus applicable pins.
- `rkb-comments` remains the product/runtime/role goal without implementation-child dispatch; `rkb-comments-task-review` remains review-only. Neither competes for the same task CAS.

### Direct Ops attempt-identity defect fixed and live-tested

- Root cause in `onedayonemasterpiece/codex-devcoveer-mcp`: `runtime/direct_actions.py` rejected `task != workspace_key` and selected the stable Task ID as the physical workspace key. The existing regression test encoded that incorrect rejection.
- PR #206 merged to `main` at commit `d8dcccdabc51b06e96c6fad853410de6a1ebc84e`. The updated regression verifies that a stable Task ID can be staged with a distinct attempt key while preserving legacy task-only and workspace-key-only callers. PR CI final result: 645 passed, 6 skipped, 0 failed.
- The canonical runtime was installed from `origin/main` with deferred restart and the tunnel was restarted once. Service readback returned active/running with a new PID. This was a targeted shared-runtime update required to make per-attempt workspace keys usable through the live Direct Ops endpoint.
- Live RKB stage request `op_4672c5c4c6a7abc14ef1b8c4` (receipt `2c3092ce5fe1a3f09e106e00`) succeeded with stable `task=RKB-FIOO-010` and distinct `workspace_key=RKB-FIOO-010/20270102T1659EET-clean-main-r2`. It created `handoff:src_b9a40f5c650c9f3960f17699`. Readback: `changedFiles=[]`, `currentChangeCount=0`, `active=false`, `clean=true`, `headReferenced=true`, `cleanupSafe=true`. No predecessor handoff was migrated, released, cleaned, entered or overwritten. This empty handoff is a mechanism-validation fixture, not an implementation-child dispatch and must not be presented as product progress.

### Current boundaries / not yet proven

- No new product implementation Launcher children were started by this corrective-maintenance work. Fresh implementation starts, child claims, concurrent code changes, tests and merges must be produced by `rkb-comments-plan` and `rkb-comments-tasks` under the updated prompts; historical job counts are not evidence of current parallel effectiveness.
- The source-handoff live test proves that a clean new attempt can be staged independently of the old handoff. It does not by itself prove two product agents have completed concurrent implementation and merged tested SHAs into `main`.
- Ordinary integration conflicts belong to each task executor. A separate integration task is allowed only as a bounded deblocking exception for a genuine cross-task conflict/merge-order problem, not as the normal integration path.
- `ACL` means access-control rules/permissions. Goal prompts delegate engineering authority but do not grant credentials or platform permissions absent from the connected environment.


### Latest Launcher scheduling observation — 2027-01-02T15:13Z

- Updated Handoff root-pointer clarification: commit `88dd5de336339692fd4c19c7333e9322e7dea8c8`, blob `ce8cc6f3d09f7a20281d0b6888950513ac3d6dee`. The current root pointer is kept in the first override of `docs/operations/RKB_COMMENTS_HANDOFF.md`, with root `AGENTS.md` consistent.
- The next Planner lane job is `c80ebce0-929f-4a0f-983d-8447febc629f`, request `goal-rkb-comments-plan-plan-58`, claimed/preloaded at `2027-01-02T15:13:58.337Z`, scheduled for `2027-01-02T16:43:40.164Z`. The next task-goal job is `6488e264-b6e5-42c7-a81d-ff32fce84676`, request `goal-rkb-comments-tasks-tasks-499`, claimed/preloaded at the same time, scheduled for `2027-01-02T15:20:53.998Z`.
- Both statuses are `claimed / execution=not_started / chat_id=null`: they are stored in the local Launcher queue, not delivered/executing ChatGPT conversations. These observations are **not** counted as fresh implementation starts, child claims, parallel code changes or product progress. Do not retry the same request IDs or create duplicates.
- The task goal remains the 8-minute routine dispatcher; the Planner remains authorized to batch-dispatch independent tasks in its own session. The actual child delivery/claim/change/test/merge evidence is still to be produced by those goal windows.


### 2027-01-02 — recurring child-window dead ends surfaced by owner

The owner supplied two recent child/window outcomes. This record captures only the shared orchestration failure classes, not the underlying product-task design:

- A Class C window stopped because a candidate existed only in a local Source Handoff and the available handoff read did not return the full content. This does not justify a Notebook-specific reader or any format-specific infrastructure. GitHub tools cannot fetch a local, unpushed handoff; they can fetch remote PR/commit content. As a control example, the standard GitHub `fetch_pr_patch` operation returned the PR #28 Notebook patch (53,163 characters) and the separate test patch. For a local-only candidate, use the native tool for that physical project/workspace and state its actual limitation; do not generalise the incident into a new file-format capability.
- PR #28 returned `checks_missing` through the earlier merge path. Subsequent standard GitHub reads found `main.protected=false`, classic required-status enforcement off with empty contexts/checks, an empty rulesets list, no Actions runs for the exact PR head or its base, and no `.github/workflows` directory in either current main or the PR base tree. The branch-protection detail endpoint itself is inaccessible to this GitHub App integration (403); that is an integration read limitation, not evidence that CI used to exist or that an owner must create it. The origin of the earlier `checks_missing` result has not yet been traced to a native GitHub rule; do not add a workflow to satisfy that unexplained gate. No status forgery or merge bypass is allowed.
- The sample Slack result timestamps were 2027-01-02 14:37:34.663Z and 14:39:57.735Z. The currently read `rkb-comments-tasks` prompt had already been revised later (15:12:53Z in the prior goal readback; latest status read at 15:21:37Z), so these samples must not be presented as evidence that the latest prompt version has already failed. They are evidence that the preceding prompt version allowed these dead ends.
- The 60-minute Launcher snapshot ending 2027-01-02T15:22:06Z contained 3 independent-task jobs: 2 `blocked`, 1 `started` at observation time. This is a small observed sample, not a defensible estimate of all task-window productivity.

Correction to the earlier response: the proposal to create a reusable Notebook reader and a repository CI producer was over-engineering and is withdrawn. No code change or CI workflow is authorised by these observations. The standard-tool-first principle now replaces the format-specific guidance. The task-goal prompt's prior narrow override is being removed. The already-started child job d56538a6-aca3-4a25-ba3f-94eccf2ddbe0 cannot be cancelled through the available Launcher API; its packet and the active Slack root are being corrected so it must make no source change and close the unsupported attempt. Preserve the existing PR and task history.



### Correction — rely on existing simplicity skill and native connectors

The extra general “standard-tool-first” sections and Goal-prompt prepends were removed in this correction because they duplicated the already-existing cross-product `devserver-simplicity` skill and risked becoming a second process standard. The existing skill already requires evidence of a concrete failure, use of existing mechanisms/platform guarantees, subtraction rather than extra gates, and no new parser/workflow/recovery path without proof that existing tools are insufficient.

For remote repository facts, use the standard GitHub connector (the PR #28 patch was retrievable through `fetch_pr_patch`). For a local-only, unpushed Source Handoff, use the tool for its actual project workspace; GitHub cannot fetch data that has never been pushed. Neither case warrants formalising a specific file format.

The only targeted correction retained is the owner override at the top of the RKB-METRIC-003 packet withdrawing the proposed CI workflow child. The already-started job could not be cancelled through the available Launcher API; the same withdrawal was posted in the active Slack root. Its child status must be reconciled before the task row is returned from DISPATCHED. No code change or CI workflow was written by this correction work.
