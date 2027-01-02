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
