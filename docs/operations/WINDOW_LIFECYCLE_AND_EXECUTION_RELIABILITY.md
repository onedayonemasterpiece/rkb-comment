## CURRENT OWNER OVERRIDE — 2026-12-30 — 10-minute task-first windows and productive role ownership

This narrow override supersedes only conflicting lower-level cadence/task-selection rules; it does not replace the four roles, task statuses, one-writer/worktree rules, Launcher capability checks, atomic dispatch claims, or evidence/report formats.

Each 10-minute recurring window chooses exactly ONE primary mode per window: **TASK MODE** when a pre-existing registry task is actionable (default: take the highest-priority task and advance it); otherwise **ROLE REVIEW MODE** (review one least-covered role, its complete product slice and missing decomposition). Do not use a role review to avoid actionable tasks, and do not mix the two modes in one window. Enumerate all nonterminal registry rows before selecting; do not inspect only a convenient task or let `DISPATCHED`/UNKNOWN accumulate without disposition.

Every role-owner window must make a useful product advance in that same turn. Role claims, heartbeats, inventory, research plans, task creation/dispatch, status checks and handoffs are prerequisites or records, not the result. A window must also complete one substantive action: advance an existing task, run a distinguishing experiment, deliver a code/Notebook change with tests, make an authorized Kaggle run and verify outputs/checkpoint, or perform exact sponsor acceptance. A role review can discover and decompose work, but it must still deliver a concrete result in that window.

**Launcher boundary:** retain `chatgpt_start` as the supported mechanism for a role owner/window to create and delegate newly discovered implementation child tasks; retain its idempotent request IDs, existing-row atomic dispatch intent, capability/worktree preflight and exact delivery evidence. The mandatory child-dispatch language below applies to newly created child tasks. It must not cause pre-existing registry tasks to be skipped or left to accumulate: recurring goal windows are responsible for making progress on the existing task register and may continue an existing task after reconciling its exact writer/worktree/kernel/provider operation. Do not add a per-task schedule, recurring lane, queue, lease or registry.

**Real runtime is part of value ownership:** Global Driver must keep the Main monitor/crawler kernel `154177798` moving through changed Notebook → authorized Kaggle push/run → terminal provider status → version-qualified output/readback → inner monitor metrics/checkpoint, with no more than 60 minutes between qualifying runs while runnable. A `kernels status COMPLETE` read alone does not reset this cadence. FQO's filter change/acceptance requires denominator-backed holdout and false-negative review plus a real Main Kaggle run after integration showing actual candidate decisions; FQO sponsor remains accountable until that runtime evidence exists, working with Global Driver as the single Main-kernel writer. PG Steward's Dataset/CLI and FIOO's Gemini/Gemma routes likewise require their real Kaggle/provider same-turn evidence; mocks and code-only results are supporting evidence, not product acceptance.

For a `DISPATCHED` task, reconcile its exact attempt. `needs_review`, inaccessible chat or `Job not found` remains attempt-level UNKNOWN—not task completion and not proof of an active writer. Preserve IDs; do not blindly retry or duplicate a proven live side effect. Inspect task Slack evidence, exact worktree/dirty paths and external operation before takeover; then continue the same task when no real concurrent writer/side effect remains. Keep the current role scopes, status semantics and safety limits.

## CURRENT OVERRIDE — 2026-12-29 — RKB Comments Launcher device is Маяк only

**Every ChatGPT Task Launcher job started or continued for RKB Comments MUST use `device_id="desktop"` (device name **Маяк**). Never route RKB Comments work to Фрегат or another device.** Apply this to implementation executors, recurring-goal child jobs and every continuation. Do not rely on the Launcher's default device: pass `device_id="desktop"` explicitly. The only exception is a later explicit owner change to this routing rule.

A misrouted RKB Comments job `1afed30c-a410-4d7e-83f1-cc89c8ed4e6f` (`rkb-main004-owner-unblock-parallel-20261229-8f32d2c1`) was sent to Фрегат by mistake. It was still QUEUED with no chat ID at last status read. The available Launcher controls do not expose cancellation of a queued job; it is **invalid for RKB execution**. If it appears, do not claim or execute it. The corrected M004 task must be independently dispatched on Маяк/desktop.

Keep the separate owner correction intact: Launcher is unlimited; `Job not found` is not a reservation, duplicate lock or task-wide blocker. Parallel/repeated jobs are permitted, but for RKB Comments they all target Маяк/desktop.

## CURRENT OWNER CORRECTION — 2026-12-29 — LIVE keyed Launcher workspace routing

A ChatGPT Task Launcher job/chat is not a native DevCoveer thread. `managed_worktree` intentionally requires a real native `task_ref` plus its bound `work_id`; never synthesize either from Launcher IDs. **Missing native `task_ref` alone is not a BLOCKED reason for a Launcher executor.**

**The keyed Source Handoff is merged and deployed.**
- DevCoveer PR #195 was merged to `codex-devcoveer-mcp/main` at `aa3d450a7199a524a3cad7c39f772f0ce7dc3ab8`.
- Canonical runtime was rebuilt from this exact main commit using `scripts/install-current-canonical-runtime.sh --defer-restart`; candidate MCP and canonical wrapper acceptance passed. Evidence: `/home/dev/artifacts/codex-devcoveer-mcp/20261229T211722Z-install-current-runtime`.
- `codex-devserver-tunnel.service` was restarted through the registered host action and read back active/running. `opencode-devcoveer.service` was not restarted.
- Fresh live Direct Ops schema digest: `46bca1e5b9259fc33ae87529ae43673dd5a73393a53b441920f845f9db996546`.
- A live RKB validation using one exact base and two distinct keys proved separate handoff IDs; same-key replay after a real untracked write preserved that write; the other handoff remained clean; guarded delete returned both to clean state. The protected canonical RKB checkout was untouched.

**Mandatory Launcher executor route now:**
1. Fetch the exact target repository base SHA (`origin/main`, unless the task explicitly pins another ref).
2. Choose the unique `chatgpt_start.request_id` and call live `stage_source_handoff` from the canonical project with a SHA-pinned empty patch and `workspace_key=<that request_id>`.
3. Use only the returned `handoff:<id>` as the `project` selector for every `project_probe` / `project_action` read, write, test and Git operation.
4. For retries/recovery of the SAME task, replay the exact same request_id, base and patch. The same workspace is returned without resetting/cleaning dirty work. A different task or intentional new attempt uses a new request_id and gets a different workspace. Same key with changed base/patch fails closed.
5. Native DevCoveer executors continue using `managed_worktree` only with a real verified native thread `task_ref` and bound `work_id`.

Never share a returned handoff selector between task writers. Never write into the protected canonical checkout or another task's workspace. Do not retain pre-deployment warning language or ask for native task_ref for Launcher-originated jobs.

## HARD PROJECT BOUNDARY — RKB Comments is its own project

RKB Comments is an independent product. Its only canonical implementation repository is `onedayonemasterpiece/rkb-comment`; its canonical DevCoveer project and working root are `rkb-comment` and `/home/dev/projects/rkb-comment`.

For **every** RKB Comments operation through a DevCoveer tool that accepts a project selector — including project/source inspection, host/runtime inspection, direct operations, task start/continuation, tests/builds/Git actions and Kaggle CLI — pass the exact selector `project="rkb-comment"`. Never inherit a default or infer the project from a similar name, a historical task, a Dataset owner, or a library being reused. For every `kaggle_cli` call use `project="rkb-comment"`; check the returned `project` and `cwd` are exactly `rkb-comment` and `/home/dev/projects/rkb-comment` before relying on its result.

`onedayonemasterpiece/regional-knowledge-base` and `/home/dev/projects/regional-knowledge-base` are a separate upstream project, **not** the RKB Comments workspace, parent project, default checkout, worktree base, execution cwd, or destination for comments source, Notebook, adapters, tests, operational packets, logs or generated artifacts. A matching substring in the product names does not create repository ownership. The only shared input explicitly in scope is the published Kaggle Dataset/database; selected algorithms or design decisions may be reused only as documented dependencies/ideas, without moving RKB Comments execution or product files into the upstream project.

If a task genuinely requires a read-only fact from the upstream repository, treat it as a separately scoped upstream read, state why it is necessary, and return to `rkb-comment` for all RKB Comments changes and execution. This narrow exception does not authorize an upstream project selector for routine RKB Comments work. If a DevCoveer operation cannot target `rkb-comment`, stop at that exact capability boundary and report it; **never fall back to `regional-knowledge-base`**.

The verified route is `kaggle_cli(project="rkb-comment")` → `cwd=/home/dev/projects/rkb-comment` → authenticated Kaggle profile `zigomaro`. Both existing RKB Comments kernels were successfully status-read through this route on 2026-12-29.

# RKB Comments — window lifecycle and execution reliability

## CURRENT OWNER OVERRIDE — 2026-12-28 — compact Slack startup + Dataset-direct multi-provider scope

Active coordination root: <https://mira-projects.slack.com/archives/C0C8RT9JB2P/p1798468236395289>. It is the canonical current Slack working thread. The former root `1798199123.337329` contains 2,018 historical messages and is now an evidence archive; agents must not reread it wholesale every window. Read the compact current thread and follow only its curated links as needed. This supersedes older full-history startup instructions below.

Product scope: download the latest `zigomaro/rkb-pg-checkpoints` Dataset and query the PostgreSQL data inside that download directly. Do not require live PG service connectivity, Publisher investigation, backup restore/recovery, journal replay, `pg_verifybackup`, generation/base_sequence/applied_seq equality, fixed version/hash, source-control parity, or a code-export/Main-kernel-source mount. Use only the mechanical startup required to open downloaded DB files. Read all available book/knowledge data using the existing search algorithms through one shared read-only RKB CLI; do not mutate DB contents or add user OAuth/ACL/consumer gates to book SQL. Correct flow: OpenCode/Gemini/Gemma → CLI → downloaded Dataset DB; real passages/source IDs/locators/provenance return to the requesting model.

Gemini/Gemma access remains an existing owner requirement: six provider keys exist in `.env`; issue/use them only through the existing shared rate-limit/controller mechanism and its limits. Do not ask for new keys, expose values, create another controller or bypass the current controller. Recover the existing RKB Retrieval Model Lab. OpenCode remains an option, not the only provider. See the first CURRENT OVERRIDE in Handoff and the active Slack root for the full acceptance contract.


## OWNER CORRECTION — 2026-12-29 — Launcher is unlimited; Job not found is not a reservation

The owner explicitly authorizes parallel and repeated ChatGPT Task Launcher jobs. Launcher capacity is unlimited; there is no slot budget to conserve. A missing Launcher job record (`Job not found`) says only that the record was not found. It does **not** prove delivery, non-delivery, a live writer, or a file/worktree/task reservation. It must not block source inspection, a fresh or isolated run, or independent product progress. Resolve uncertainty from available Launcher history/request IDs, task/chat records, executor output and actual Git/worktree/runtime evidence; do not wait indefinitely for an inaccessible record. A reservation/isolation decision is justified only by evidence of an actual concurrent write conflict on the same artifact. UNKNOWN remains scoped to the individual attempt, not the task. This owner correction supersedes all lower historical rules that treat an inaccessible Launcher job as a no-duplicate lock or indefinite reservation.

**Canonical copy:** repository `onedayonemasterpiece/rkb-comment`, default branch `main`. Read the registry, this document and first CURRENT OVERRIDE from `main`; feature-branch copies are non-authoritative.

**Updated:** 27 Dec 2026, 17:17 UTC. This document consolidates task-first recurring-window, role-ownership and Notebook-delivery rules. One static Markdown task registry is now the current work index; Slack, Worklog and current Handoff remain evidence/coordination records. This adds no runtime scheduler, queue, lease, watchdog or service.

## 0. Full-team startup with task-first routing

The first read-only routing artifact is `docs/operations/IMPLEMENTATION_TASKS.md`, followed by the single selected task packet. This selects the work without a status-history crawl; it does not authorize a claim or side effect.

**Before any project action**, read the compact current Slack working thread linked in the CURRENT OWNER OVERRIDE at the top of this document. The previous 2,018-message thread is historical; open specific messages via curated links only. Then read this lifecycle document and only the first `CURRENT OVERRIDE` in `docs/operations/RKB_COMMENTS_HANDOFF.md`. Do not begin with old Handoff history. This restores the owner's explicit team-state correction while keeping the task registry as the first task-routing read.

After that startup, perform focused reconciliations:
1. **Role/task ownership:** check Global Driver, PG Steward, FIOO and FQO independently, then the selected task claim and replies newer than its evidence timestamp. Evidence age comes from numeric Slack ts converted to UTC epoch. A task-specific evidence update <=5 minutes old keeps the overlapping write with that holder; an explicit handoff without successor releases it immediately. If stale, reconcile the exact external job/operation before takeover.
2. **External state:** read the exact target kernel/version/run/operation named by the packet. ACTIVE/UNKNOWN blocks only a duplicate action on that same target; prepare/test disjoint work in parallel.
3. **Workspace:** inspect the exact packet worktree, path, branch, HEAD, digest and changed files before writing. Continue the same target worktree; preserve every dirty/untracked path.

If one packet fact is stale, refresh that fact and continue. Do not restart broad repository archaeology or bulk-read historical Worklog/Restore Context. When the packet has a concrete next action, execute it in this window. Handoff is not a substitute for implementation.

## 0a. The task layer supplements the four-role operating model

The task register does not replace role accountability. Global Driver, PG Steward, FIOO and FQO remain independently rotating result owners with their existing scopes, five-minute evidence liveness, takeovers, handoffs, focus rotation and review cadence. A task claim is separate from a role claim. Its role sponsor remains accountable for correctness, integration and acceptance even when a one-shot Launcher executor is assigned.

The recurring 10-minute goal is task-first; role review is the alternative only when no registry task is actionable. It must keep examining the whole system and choose the least-covered bottleneck. A window may complete a verified investigation with no code change; do not create artificial code work. When evidence proves a code/runtime change is needed, convert it into a packet with a concrete primary artifact, exact next action, test and acceptance. For Notebook behavior changes, generated Notebook code is the product artifact; tests/builders/docs are supporting artifacts, not substitutes.

Every newly created implementation child (`NOTEBOOK_CODE`, `SUPPORTING_CODE`, `RUNTIME_DELIVERY`) discovered by a role-owner window uses the task-specific one-shot Task Launcher flow; retain capability/worktree preflight, idempotent request ID, exact job/delivery evidence, task-specific claim and sponsor acceptance. For a pre-existing READY row in the canonical registry, the recurring goal window advances it in TASK MODE; a distinct one-shot is optional for genuine parallel progress, not a prerequisite. Dispatch failure/uncertainty does not park that existing task: preserve attempt IDs, reconcile exact external effects and continue safe work. No recurring lane per task. Sponsor validates/closes. Analysis-only investigations and sponsor acceptance may run in recurring windows.

## 0a1. Mandatory research-to-task closeout

For every material finding that indicates a real product/code/runtime change, the discovering window must finish the task-definition work; it must not stop at an analytical conclusion, Slack `[PROPOSAL]`, or `[CHANGE START]`. First check whether an open packet already covers the same outcome. If so, add the new evidence/needed acceptance detail to that packet; do not duplicate it. Otherwise, continue the cheapest useful investigation until the task is executable, then create its packet and `READY` row in canonical `onedayonemasterpiece/rkb-comment` `main`.

A complete implementation packet names the observable product outcome, evidence and root component, accountable role sponsor, executor/write scope, exact target and primary worktree/base SHA (or the precise refresh needed), ordered implementation actions, focused regression, measurable acceptance, safety boundaries and next action. Use the existing packet format and task types. Multiple independent findings may produce multiple packets in one window; bundle only tightly coupled changes that share one acceptance outcome. There is no one-task-per-window limit.

A pre-existing `READY` implementation task is actionable by the recurring goal window; the window claims and advances it in TASK MODE, or delegates it through `chatgpt_start` when a separate capable executor creates real parallel progress. The mandatory capability-verified one-shot path applies to additional implementation child tasks newly created by role-owner decomposition in that window. When using Launcher, record the idempotent request ID, exact job ID and delivery/chat details in the existing registry row and preserve the atomic intent. No child-job delivery failure may turn the pre-existing task into a permanent blocker. The Launcher remains execution transport, not a second registry or approval gate.

If the needed change is not yet proven, do not write a vague implementation ticket: continue the cheapest distinguishing analysis or create a bounded `INVESTIGATION` packet that states one falsifiable question, the experiment/evidence needed and the explicit closure condition. If evidence shows no change is warranted, record `NO_CHANGE` with its supporting evidence. Every material finding must leave the window in exactly one of these dispositions: (a) existing task updated, or new packet registered and started/dispatched; (b) bounded investigation registered; or (c) evidence-backed no-change. Weak hypotheses do not require tickets, and this rule does not force code edits.

## Problem identity, duplicate prevention and large investigations

Every task packet must carry a stable, human-readable `Problem Key`, a normalized one-sentence problem statement, affected component/scope and recognition clues (symptoms, alternate wording, error signature). The key identifies the underlying problem/outcome, not a temporary executor, window, branch or attempt.

Before starting a new analysis or creating a task, search the open-task list AND this resolved-problem index by key, normalized statement, component, symptoms and error signature; open the closest packet and inspect its conclusion/evidence. If it is the same problem, continue/update/reopen the existing problem thread or add a linked follow-up task under the same key. Do not create a new problem merely because the symptom is phrased differently or another window found it. Assign a new key only when evidence shows a materially different root cause, product outcome or scope. A recurrence after a claimed fix reopens/continues the same problem key and records the regression; it does not erase the previous resolution.

Large or multi-step analysis is itself a first-class `INVESTIGATION` task. Its packet must state one primary research question, bounded scope/non-goals, known evidence and competing hypotheses, cheapest distinguishing experiments, a concrete deliverable (findings/decision report plus supporting evidence), and explicit closure criteria. It can produce multiple linked implementation child tasks when separate fixes are required. The investigation closes `DONE` when its question is answered, the evidence-backed conclusion is recorded and all warranted child tasks are registered; it closes `NO_CHANGE` only when evidence proves no implementation is warranted. A research plan without an answer or closure test is not a completed investigation.

## 0b. Open tasks are execution obligations, not backlog inventory

A pre-existing `READY` row is an executable obligation for the recurring goal window. It may be delegated through Launcher for genuine parallelism; the receiving context must verify required tools and exact target worktree before claiming. Failed child preflight does not block the recurring window from advancing the existing task after exact writer/side-effect reconciliation. Newly created child tasks still use the mandatory one-shot dispatch path.

- At every scheduled window, select the highest-priority actionable open task after task-index/Slack/lifecycle startup. Advance a pre-existing task in the recurring window; use a one-shot for an additional child or genuine parallel executor. Reconcile exact `DISPATCHED` attempts, do not duplicate proven live owners/side effects, and leave sponsor `VERIFY` with the sponsor. An uncertain/failed optional dispatch is not a reason to abandon the task.
- The one-shot Launcher remains the mandatory start path for newly created implementation child tasks; it is optional parallel transport for pre-existing registry tasks. A recurring window discovering additional implementation work registers and dispatches it through the existing guarded flow, then still makes its own productive advance. A delivered one-shot posts the task-specific claim; keep its row `DISPATCHED` until exact delivery/start/claim evidence supports `IN_PROGRESS`.
- **Atomic dispatch claim (prevent duplicate starts):** before calling `chatgpt_start`, choose one unique `request_id` and update the READY task's existing `Launcher job / execution` cell on canonical `main` to `DISPATCH_INTENT request_id=<id> creator=<window/job>` using the exact current file blob SHA. This compare-and-swap update is the dispatch claim; only the window whose update succeeds may call Launcher. A READY row with a dispatch intent is already claimed and is not available to another window. If the SHA-guarded update loses, refresh the registry and do not send. After `chatgpt_start` returns, replace the intent with exact job/chat/delivery evidence and set DISPATCHED. If the Launcher response is lost, replay only the same `request_id` (Launcher is idempotent by that key); never create a second request ID for the same intent. A proven pre-delivery failure preserves the old IDs; only then may a guarded update clear the intent/return READY for a new attempt. Use the existing registry cell—no new status, field, queue, lease or registry.
- An existing DISPATCHED job is a reservation against duplicate delivery. Poll/reconcile that exact job; do not start a competing writer for the same scope while queued, claimed, sent, uncertain or needs_review. While it is pending, advance a different disjoint task or workstream. Once exact status proves blocked/expired/failed before delivery, preserve old IDs, correct exact cause, return task to READY and launch a new one-shot; never self-execute as substitute. When sent and the model has started, require its task-specific Slack claim/heartbeat to establish task ownership. If a sent executor reaches terminal `model_status=blocked/failed`, release the reservation and return the task to READY only when its exact terminal report confirms no project/worktree/artifact/external changes and the complete canonical task thread contains no claim/update. Preserve the failed job/chat IDs; never retry the same sent request. If any change or outcome is partial/unknown, keep the reservation until a tool-capable successor reconciles the exact worktree and external operations.
- IN_PROGRESS is live only when its task-specific Slack evidence is <=5 minutes old. Launcher started/progress alone does not keep a task's overlapping write. On stale task evidence, reconcile exact external side effects and continue the same task's primary worktree, preserving dirty/untracked changes.
- VERIFY is an acceptance task for the role sponsor. Inspect the exact criteria and readbacks; do not leave a task in VERIFY simply because the implementation window has ended.
- No actionable READY task should survive a complete subsequent 10-minute cycle without goal-window execution or a concrete disposition. Child dispatch is optional parallel transport for pre-existing tasks; newly created implementation children retain the mandatory Launcher path. Analysis-only INVESTIGATION and sponsor VERIFY remain actionable; perform the distinguishing experiment or exact acceptance rather than parking them.
- Before a newly created child task is dispatched, confirm the receiving ChatGPT context has the packet's required tools and can reach the exact primary worktree. A device being online proves only Launcher connectivity, not DevCoveer/GitHub/Slack availability. The executor repeats this preflight before claiming; missing access means no claim or side effects. If no eligible executor exists, record the exact blocker for that child, but do not abandon the current window's productive work or park an already registered task.
- Task creation is not a way to defer work. Create a packet only when the exact scope, sponsor, baseline, next action, test and acceptance can be stated. Evidence-backed NO_CHANGE is allowed; artificial code edits are not.

This does not add a queue, lease, scheduler, timer, service or role. The existing main-branch registry, canonical Slack thread, current Handoff and recurring goal are sufficient.

## 1. A window, a role and an external run are different lifecycles

Never infer one lifecycle from another.

| Signal | What it proves | What it does not prove |
|---|---|---|
| Launcher queued/claimed | Delivery is pending/in progress | A ChatGPT window exists or started |
| Launcher sent + chat_id | Prompt was delivered to a chat | Work started or a role was claimed |
| model_status=started/progress | The chat reported model work | A role is still owned, or an external run is alive |
| Slack CLAIM/HEARTBEAT with evidence | The named role has an active owner | The owner's browser/job will remain alive |
| Slack HANDOFF/relinquish | That role is released or transferred as stated | The launcher job has reached done |
| Provider RUNNING/COMPLETE | The exact external kernel state | Outputs were transferred or inner work completed |
| Exact output receipt + checkpoint readback | Required artifacts were received and verified | The product objective is complete unless its acceptance criteria pass |

A claimed job without a chat_id is transitional, not a dead window. A tab marked closed is not proof of task completion. model_status=progress is not proof of a live role. blocked/expired/failed/needs_review must be reconciled using exact job/chat delivery evidence; do not blindly resend a possibly delivered task.

### Window entry and exit

1. **Entry:** read IMPLEMENTATION_TASKS.md and one selected packet as routing context, fully read the canonical Slack thread, then read this lifecycle document and the first CURRENT OVERRIDE in Handoff before any project action. Check all four role holders independently. If no task is ready for this window, continue the existing role-led discovery and product-value loop; the role system does not stop when the registry has no READY rows.
2. **Reconcile:** check only the relevant task owner and target. Consult other role holders only when the task overlaps their work; do not build a full role table at every startup. Reconcile the exact provider operation by kernel/version/run/operation ID before a side effect.
3. **Claim:** no holder, evidence older than 5 minutes, or a handoff without successor makes that role available to the next arriving window. Compute heartbeat age from the Slack message timestamp (ts) as an absolute UTC instant; do not infer it from rounded prose timestamps, EET labels or a different window's report. A role explicitly relinquished with no successor is immediately unowned. Take only the roles needed; do not bundle all roles when other windows can hold them. Post a primary focus and why it is disjoint from live work.
4. **Work:** keep a substantive role heartbeat at most 5 minutes apart (about 4 minutes target), with evidence, current action and next test. A status-only message does not renew ownership.
5. **Exit:** post a durable result with three distinct sections, in order: `Сделано` (actual action completed and its exact artifact/target/result; for a substantive investigation, the distinguishing experiment and evidence-backed decision), `Проверки` (exact commands, CI jobs, operation/receipt IDs and PASS/FAIL/NOT RUN/UNKNOWN states), and `Передача результата` (remaining work, UNKNOWNs, exact owner/operation and next executable action). A report with only checks and handoff is not a completed result; do not describe an unperformed next step as work done. If the current target is blocked, take safe disjoint work while any exists and state the exact blocker. Also call Launcher `chatgpt_report(done)` for that job only after the exit criteria in this document are met. If the role is relinquished, it is free immediately even if the Launcher still says progress. A returning former holder rejoins as contributor until explicitly re-assigned.

An external run may outlive its originating window. The successor owns observation and reconciliation of that same operation; it must not repeat the push. Conversely, an active provider run does not keep a silent ChatGPT window as role owner.

### Persistent worktree continuity across role holders

A window, chat, Launcher job and role holder are temporary. The physical checkout is persistent state for the continuing product target. **A new window taking over the same target must continue in the previous holder's primary worktree; it must not select or create another worktree merely because the window, agent, job or holder changed.** Role ownership/heartbeat and worktree identity are separate: relinquishing a role releases its owner, not its checkout.

For RKB Comments, resolve continuity by the durable target owned by the role, not by the transient window ID:
- Global Driver → Main monitor/crawler kernel 154177798.
- PG Steward → PG/OpenCode Lab kernel 155273942.
- FIOO/FQO code contributions use the primary worktree of the target they are improving; a separate contributor checkout is allowed only for a genuinely disjoint change and must be explicitly handed back/integrated by the target owner.

**At every START/TAKEOVER:**
1. From the selected task packet, take the exact prior DevCoveer project/worktree ID and physical path, branch, last recorded HEAD/digest and outstanding changed paths. The task packet is the target continuity map; Slack/Worklog/Handoff carry the evidence. Do not create a separate worktree registry.
2. Resolve and select that exact addressable worktree/project before any write, test, build or candidate generation. Do not default to the repository root, an arbitrary related worktree, or a newly allocated checkout when a same-target primary already exists.
3. Freshly inspect repository identity, host/runtime, physical path, branch, HEAD/upstream and complete staged, unstaged and untracked state (including relevant diffs/digests). The HEAD may have advanced since the last handoff; preserve and continue that state. Dirty/untracked predecessor work is part of the continuation, not a reason to reset, clean, stash, overwrite or silently start over.
4. Reconcile any active writer/operation and preserve the one-writer-per-overlapping-file/branch rule. Reusing the same worktree does not grant simultaneous write ownership; other windows may review or work on disjoint paths.

**At CHANGE START and HANDOFF:** record the DevCoveer project/worktree ID, canonical physical path, branch, entry HEAD and current HEAD, upstream, tracked digest where available, staged/unstaged/untracked paths and their disposition, plus the next concrete action. State whether this remains the primary continuation worktree for the target. A role handoff does not retire or reset this mapping.

**Changing the primary worktree is an explicit migration, not normal window startup.** Do so only when the previous checkout is genuinely unavailable/unusable or a deliberate target split is required. Record the old and new project IDs/paths, reason, old HEAD, how every dirty/untracked change was preserved or integrated, and the new primary branch/HEAD in the existing Handoff and Slack thread before the next takeover. If no prior path can be established, mark it UNKNOWN and resolve it from the latest receipts/owner evidence; do not silently guess or treat the default root as authoritative.

This rule changes neither the four rotating accountabilities nor their liveness/TAKEOVER rules. The static task registry tracks tasks only; it adds no role/worktree registry, lease, runtime queue, scheduler or service.

## 2. Four independent result owners and their evidence feeds

- **Global Driver:** main monitor/crawler progress, compatible Notebook assembly, launch/readback and checkpoint progression. Feed: run receipts, SQLite, monitor/crawler metrics, page/source counts, pending/review backlog, stop reason, exact source and Notebook pins.
- **PG Steward:** native PG restore/readiness and real OpenCode → local RKB tool → SQL → passage/source IDs, followed by main-monitor integration. Feed: exact Dataset/version/manifest/sequence, archive and package hashes, kernel receipt, PG tool discovery, SQL call evidence and passage IDs. A binary inventory or lab-only success is not PG READY.
- **FIOO:** useful zero-cost model capacity, cost semantics, runtime qualification, task capability, fair routing and failover. Feed: catalogue candidates separately from runtime-verified models; model × task × variant physical attempts; parse/tool success, quota/timeout/invalid-JSON, latency and logical tasks completed. Raw attempts must reconcile to grouped totals. A zero base price does not prove zero cost when multipliers exist.
- **FQO:** recall-first prefilter and triage quality. Feed: denominator-backed exclusion audit, stratified holdout/replay, exclusion reason and source IDs, especially attachment-only/media-only candidates; readable/missing counts and labelled outcomes. No hard filter/UR-025 change without a holdout-backed result. FQO is subordinate to the main product path.

These are rotating accountability areas, not permanent agent identities. PG and Global are independent; FIOO and FQO are independent while needed. The Task Launcher goal cadence is 10 minutes and remains active until the verified product outcome or an explicit owner change. It is the decision/continuity rhythm, not a command to push blindly every 10 minutes. The independent 60-minute per-kernel execution guard is defined in §3a above.

## 3. Repeatable Notebook value loop

1. Classify the main monitor as **ACTIVE/UNKNOWN**, **RUN-READY**, or **BLOCKED**. ACTIVE/UNKNOWN means observe the same run and work on a disjoint task. RUN-READY means assemble and launch one bounded value increment in that eligible window. BLOCKED means fix the proven failure with the smallest distinguishing test.
2. Integrate only completed, compatible changes. One writer per shared branch/file/kernel. The Global Driver need not wait for unrelated PG/FIOO/FQO work: include only ready changes whose integration seams can be verified; leave unfinished changes staged.
3. Build from the exact current PR/source pins and existing launch-intent. Verify embedded module equals standalone module, Notebook/source commit markers, metadata, input Dataset/version, byte/hash pins and validators/tests. Record expected metric or capability gain.
4. Push once to the existing kernel slug. Keep exact request key, push receipt, kernel ID/version and launch nonce. Attach/continue observation of that exact version. Up to **five independent Kaggle kernels** may run concurrently; an ACTIVE/UNKNOWN run blocks only a duplicate action on that same kernel/operation.
5. Observe the exact provider version to terminal, then retrieve the version-qualified output bundle. Verify every required file, size/hash, run ID and semantic checks. Distinguish provider COMPLETE, inner monitor COMPLETE/PARTIAL, successful artifact transfer, and accepted checkpoint.
6. Only a verified checkpoint becomes the next input. Preserve partial state and resumable queues; do not publish the same state twice. A missing output is a delivery/readback problem, not permission to repeat the run.
7. Send each role the resulting evidence feed above and a concrete next action. No synthetic green status, planned query, catalogue count, code-only change or CI pass substitutes for a real kernel result or local PG search.

## 3a. Hourly debug execution and change registration

The current one-hour two-Notebook guard is defined in [Experiment Flow Accountability §4a](EXPERIMENT_FLOW_ACCOUNTABILITY.md). Apply it without changing the four role boundaries:

**Priority is binding, not advisory:** when either kernel is more than 60 minutes overdue, that target is P0 for the current window and every successor until a genuinely changed version has an accepted push receipt and exact QUEUED/RUNNING confirmation. This overrides FQO/FIOO rotation, optional audits and broad reviews unless their exact work directly removes the launch blocker. The 45-minute PG evidence cadence and three-window specialist rotation do not grant permission to displace an overdue kernel's launch work. If both are overdue, advance the oldest clock first and keep the second target independently progressing. Every 10-minute window must make a launch-directed change/test/preparation step; when a changed, tested, source-pinned candidate passes its guards, make the real push attempt in that same window. A BLOCKED label is not closure: record the failed stage, exact operation/request ID, and next executable correction/authorized-path step; successor inherits the same P0. No no-op, duplicate ACTIVE/UNKNOWN run, stale guard or authority bypass.

- **Global Driver → main monitor/crawler Notebook.** It must continue to produce safe, useful new versions even while PG Stage C is unfinished. The missing local RKB path keeps candidate-level RKB evidence unavailable and blocks only that path's integration/claims; it does not stop monitor/crawler iteration when the main Notebook's own gates are clear.
- **PG Steward → separate PG/OpenCode Lab Notebook.** It owns successive improvements and runtime checks of the local RKB CLI/custom tool → PostgreSQL/pgvector → passage/source-ID path. A passing fixture or local unit suite is necessary source evidence, not the lab run. The same Lab kernel must receive the next improved version when its safe prerequisites are met.
- **FIOO and FQO keep their existing independent scopes.** They register source/test/config improvements against the target Notebook they are intended to improve. They do not acquire a new release role; Global Driver or PG Steward incorporates a ready, compatible change into the appropriate Notebook. Do not wait for all four roles to finish before launching a compatible version.

A real debugging iteration is: **observe exact previous run → isolate the failure → state a falsifiable hypothesis → make the smallest fix/instrumentation → add a focused regression → run the relevant suite → assemble/pin a changed Notebook → launch the exact existing kernel → observe terminal output → fix the next proven issue.** Do not treat repeated source reviews, untracked candidates, green local tests or a draft handoff as a substitute for the runtime half of this loop. Each run should either validate the fix or expose the next concrete failure boundary.

### Change registration in the existing records

Every contributor who changes code, Notebook content, tests or runtime configuration must record the work in the existing canonical Slack thread and root `RKB_COMMENTS_WORKLOG.md`; the current Handoff carries the active next action. The task registry is the current task index; Slack and Worklog remain the live/evidence records. Do not duplicate the task list in those records.

- **At start — `[CHANGE START]`:** role and holder; target (main / PG Lab / both); observed defect and evidence; hypothesis; exact worktree/branch and base HEAD; intended file paths; focused regression/acceptance check.
- **At result — `[CHANGE RESULT]`:** final branch and commit/HEAD; changed paths and diff size; committed vs staged/untracked state; focused test and suite command/result (including the original failure when available); exact Notebook blob/source pins; target kernel ID/version; confirmed push timestamp plus operation/job/request IDs; provider and inner status; output/receipt IDs and next fix.
- **At handoff:** list every still-open change separately with its branch/HEAD, files, test status, whether it is included in a launched Notebook or still excluded, why it is excluded, and the next concrete action. A test-passing branch-local or untracked file is not an integrated product improvement and cannot disappear from the handoff.

The Global Driver's assembly note must say which registered changes were included in the main version and which were deferred, with a specific compatibility or readiness reason. The PG Steward does the same for the PG Lab version. Preserve one writer per overlapping file/kernel and never claim another role's change as integrated without exact source pins.

A tool failure before provider dispatch must be recorded at its actual stage: workspace selection/guard, build, push/API acceptance, provider queue/start, execution, or output retrieval. In particular, a stale tracked-workspace digest is a local checkpoint mismatch, not a Kaggle execution error. Reconcile the current intended workspace and exact changed files before retrying; do not bypass the guard or relabel the failure as a run.

## 4. Confirmed failure patterns and current work

- **Role orphaning:** the original one-driver model left PG→OpenCode without an independent owner; this was why PG Steward, then FIOO and FQO, were added. Later windows sometimes claimed every role, creating concentration rather than coverage. The final owner correction restored four independent holders and separate liveness.
- **Launcher/status mismatch:** window #216 explicitly relinquished FQO in Slack (1798325531.415139) while its Launcher job still reported model_status=progress. This is not a role-liveness signal. Its FQO evidence (1798325467.920929) must survive in Worklog/Handoff; Launcher completion should still be reported separately.
- **Main monitor v34 stop:** provider_free_limit incorrectly aborted unrelated crawler/monitor stages. Minimal item-local continuation fix is PR commit 79f4010ca709f190078fbb9fc2dd221c2682c672; exact CI run 52020517906, job 160843558131, compileall and 150/150 tests passed. This is source/CI acceptance only, not live runtime acceptance.
- **v35 is pre-fix:** main kernel zigomaro/rkb-vk-comments-monitor, ID 154177798, version 35, was built from pre-fix source 8d4dbb3a..., pushed once, and must not be duplicated. At the snapshot its exact provider state was RUNNING; watcher job job_95633f4d3ed01a634296b07a was active and had not yet downloaded the required version-qualified outputs. Next Global action: finish this exact v35 readback; then build the next monitor Notebook from the tested 79f4010c source before another push.
- **FIOO candidate-price bug:** staged test proved a catalogue model with zero base text price and non-empty cost.multipliers was incorrectly admitted (RED pool 14 vs expected 13); a one-line staged fix made the same test GREEN, and 125 staged tests passed. Notebook SHA 42de341d...; this remains staged, not current PR or live Kaggle. Integrate minimally, then verify the exact live model-attempt ledger. Catalogue discovery (93 OpenCode models / 9 explicit-zero base-price candidates) is not runtime qualification.
- **PG lab is not product readiness:** v6 returned stale v5 source/output; v7 now has exact versioned outputs and confirms the image lacks PG17/server/pgvector packages. The Dataset/archive inventory is complete, but providing a compatible PG17.11 + pgvector0.8.4 runtime and proving the actual local tool→SQL→passages path remain open. No v6 retry or v7 duplicate push.
- **FQO recall UNKNOWN:** attachment-only posts without textual anchors may be dropped before vision triage; existing audit does not contain media itself/descriptions. No holdout-backed false-negative rate exists. Review actual IDs from a completed run; do not infer a false negative or tighten filters yet.
- **Earlier monitor regressions:** a v28 preflight conflated social-fit review with the six exact UR-025 fields and falsely blocked otherwise valid rows; a partial invalid OpenCode output stopped a cycle; both require keeping the predicates and error handling distinct. v27/v28 crawler observations also showed a 20-sample aggregate source cap being fully consumed; discovery/backlog must be judged by completed samples and backlog deltas, not discovery counts alone.
- **Scope drift:** the owner explicitly removed privacy/scrubbing work from this goal. Do not revive it without a direct request or a demonstrated incident. Do not invent a separate operation journal as a prerequisite for read-only PG snapshot search.
- **Separate RKB mass-book importer complaint (not this PR/goal):** user has reported launcher windows stopping/appearing late, registered books not being claimed, weak productive parallelism (a prior sample showed 7 active reader slots but only 4 progressing), underused Фрегат, and the loss of auto-resume when the Kaggle notebook becomes ready. That work must measure page deltas per book over a rolling 10-minute window, count only productive non-error streams, preserve persistent registrations, and explain queued/claimed/zero-progress. Do not merge this separate import queue into RKB Comments.

## 5. Current role-ready next actions

- **Global:** reconcile v35 terminal status and all required /35 outputs; then assemble the smallest exact-source Notebook containing 79f4010c (and FIOO's multiplier fix only if merged/tested on the same pins), validate, push one new version, and attach its exact watcher.
- **PG:** continue from exact v7 output receipt; solve the missing compatible PG17.11/pgvector0.8.4 runtime and then prove OpenCode's direct local tool call, SQL and passages. Keep lab and main monitor readiness separate.
- **FIOO:** inspect v35 per-model raw attempt/parse/tool ledger; qualify candidates individually, integrate the multiplier correction, and preserve unfinished work when a model quota is exhausted.
- **FQO:** wait for a completed run's exclusion audit, then stratify media_only_without_textual_anchor IDs and label readable/missing evidence. Keep UR-025 and routing recall-first until there is holdout evidence.

**Safety and scope remain unchanged:** VK writes=0; paid inference=0; no ACL/credential change; no production PG mutation; no PR merge/deploy. PR #1 remains OPEN.


## 6. P0 window completion: progress is not a terminal result (27 Dec 2026)

A window owning an overdue Notebook must not report itself complete after only reading the alert, stating the overdue age, START/HEARTBEAT, a plan/handoff, a blocker label, read-only status calls or documentation-only edits. Those are progress records, not delivery.

A five-minute heartbeat is a checkpoint during active work, not a maximum execution allowance. Continue beyond the first diagnostic pass whenever a safe, non-conflicting action remains; use the existing progress reporting while continuing substantive work.

For a P0 owner, keep moving through the same end-to-end correction in one window where possible: prove the defect, make the minimal correction, run the distinguishing regression and relevant suite, integrate exact tested bytes into the source-synchronized Notebook, then make the real authorized Kaggle push once all guards pass. If a launch blocker remains, perform an action that removes or narrows it (verify primary artifact/hash, reconcile the correct historical input, reproduce/correct the candidate, or establish the precise authorized-path failure). Do not end after merely naming it.

Window done requires a durable, target-specific result and all immediately available safe dependent steps completed, or a proven external/authority boundary with no remaining safe/non-conflicting action. Correctable pin/hash mismatches, ordinary implementation effort, slow tests or an untried authorized route do not qualify. A status, handoff, local candidate, green test or BLOCKED label alone is never sufficient. If work remains, report progress and continue.

The final P0 report must state the exact changed/remediated item, test/receipt/operation ID and readback, whether the actual push was attempted (and why not if unavailable), and the safe work still outstanding. This is a prompt/role completion rule only: it changes no Launcher mechanics, schedule, lane, role or coordination infrastructure.


## 7. P0 task naming: describe the engineering outcome, not the diagnostic tools (27 Dec 2026)

Do not name or frame an overdue-work window as "check Slack/Kaggle", "status review" or "collect receipts". Those are prerequisites. Name it by its target and result using an action verb, e.g. "Deliver the improved PG Lab version" or "Remove the Main monitor launch blocker and publish a new version". The first response must state the concrete target deliverable, current blocker and immediate engineering action. Do not imply that inspection itself completes the task. This governs prompt framing only, not the Launcher UI title API or its mechanics.


Mode selection is per window, not a global lock. Different windows may hold different roles and advance disjoint tasks in parallel; preserve existing five-minute liveness/takeover and one-writer protection only for genuinely overlapping files, kernels or external side effects. Do not serialize unrelated roles.