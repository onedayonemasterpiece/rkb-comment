# Agent instructions — rkb-comment

These instructions apply to every human or AI agent working in this repository.

## Repository ownership — current owner correction (2026-12-29)

- The authoritative source repository for this product is `onedayonemasterpiece/rkb-comment`; the canonical local root is `/home/dev/projects/rkb-comment`.
- All RKB Comments product source belongs in a Git worktree of `rkb-comment`: monitor/Notebook source, builders, triage, RKB CLI adapters, provider integrations, fixtures, tests, operational packets and product documentation. Keep the root `main` checkout clean for integration; create/select a dedicated branch/worktree within this repository before implementation.
- `onedayonemasterpiece/regional-knowledge-base` is an upstream dependency only. Reuse its existing data, read-only Dataset/PostgreSQL interfaces, search algorithms and shared contracts. Its existing DevCoveer/Kaggle CLI route may be used for provider operations, but that does not make its checkout a source workspace for RKB Comments.
- Historical packets may name an upstream RKB checkout as the place where an earlier candidate was edited or inspected. That path is provenance/read-only context, not continuing write authorization. Never add, edit, test, stage or commit RKB Comments product files in the upstream repository.
- A genuinely reusable change to RKB itself needs a separately scoped RKB task and owner authorization; it must not be bundled into a RKB Comments change.

## 1. Restore context before acting

For every recurring RKB Comments window, the first project tool call MUST be a complete read of the canonical Slack thread C0C8RT9JB2P / root 1798199123.337329, limit=1000, following pagination to the terminal cursor. Do not inspect project files, Worklog/Handoff, GitHub, receipts, providers, runtimes or run mutations before that read succeeds. If the read is incomplete or fails, retry it once; if it still fails, stop project work and report the exact read blocker. A memory summary or another window's read is not a substitute.

After the Slack read, restore current state in this order:
1. Read the newest [RKB_COMMENTS_WORKLOG.md](RKB_COMMENTS_WORKLOG.md) entry; continue backward only enough to identify the last completed action, current operation/job/run, exact receipt/checkpoint, blocker and next action.
2. Read [docs/operations/RKB_COMMENTS_HANDOFF.md](docs/operations/RKB_COMMENTS_HANDOFF.md), beginning with its current override, and reconcile it with Worklog.
3. Read [docs/operations/SHORTLIST_GOAL.md](docs/operations/SHORTLIST_GOAL.md) for scope and acceptance.
4. Read only the exact [RESTORE_CONTEXT.md](RESTORE_CONTEXT.md) sections and receipts linked by current Worklog/Handoff.
5. Read [docs/requirements/USER_REQUIREMENTS.md](docs/requirements/USER_REQUIREMENTS.md) before requirement-sensitive changes.
6. Read [docs/approaches/APPROACH_VARIANTS.md](docs/approaches/APPROACH_VARIANTS.md) only for the specific open design decision.
7. Before changing code, prompts, routing, budgets or tests, read the [Devserver simplicity skill](https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md). Before Kaggle work, also read the current RKB DevCoveer workspace AGENTS.md and the kaggle-warm-debugging skill plus its current RKB profile and applicable lifecycle/evidence references.

For every new window, use the current-state precedence below; the goal_prompt is not a frozen latest-run pointer.

**Current-state precedence:**
1. Newest provider/launcher receipt and operation; checkpoint validity requires all required outputs plus exact SQLite byte count and SHA-256 readback.
2. Newest entry in root RKB_COMMENTS_WORKLOG.md.
3. First/current override in RKB_COMMENTS_HANDOFF.md.
4. Relevant chronological evidence in RESTORE_CONTEXT.md.
5. SHORTLIST_GOAL.md acceptance contract.
6. README and PR description are summaries only.

If these disagree, reconcile the newest receipts, preserve the correct valid checkpoint, and align the current documents before risky work. Historical paragraphs and static prompt snapshots never override newer evidence. A pushed kernel version alone is not a checkpoint. Launcher lane run_count counts recurring ChatGPT windows, not Kaggle kernel versions or push attempts.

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
> **Change registration is mandatory for every code/Notebook/test/config improvement.** Before editing, post `[CHANGE START]` to the canonical Slack thread and record in the existing root Worklog: role, target Notebook (main/PG Lab/both), hypothesis/failure evidence, worktree/branch, base HEAD and intended paths/test. On completion post `[CHANGE RESULT]` and record final branch/commit/HEAD, changed paths and diff size, whether files are committed or still untracked, exact red→green test command/result, Notebook/source blob pins, and (when launched) push operation/job, kernel ID/version, provider/run result and output receipt. If not launched, record the exact blocked stage, evidence, responsible role and next concrete action. A branch-local or untracked change is not integrated or handed off merely because its tests passed. Use only Slack, Worklog and current Handoff; do not create a separate registry or change the four roles.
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

After the mandatory complete Slack read, each window assesses two independent things: (a) whether the general coordination driver is live, and (b) whether the PG→OpenCode workstream has a live steward. Do not confuse them: a window can take the PG role while remaining a contributor to general coordination.

- The steward records `[PG-ROLE CLAIM]`, substantive `[PG-ROLE HEARTBEAT]` updates, and `[PG-ROLE HANDOFF]` in the existing canonical Slack thread. A heartbeat must show concrete PG-specific evidence/progress (or a precise blocker and distinguishing next test), the current action and the next step. A bare claim, generic project heartbeat or “still working” does not renew ownership. While actively holding the role, update at least every five minutes.
- If there is no steward, the last PG-role heartbeat is older than five minutes, or a handoff has no successor, the next arriving window **MUST** post `[PG-ROLE TAKEOVER]` and take the PG workstream immediately, even when the general driver is active. This is separate from the general-driver [TAKEOVER] rule. Re-read the thread after claiming: the earliest still-live claim owns the next PG write; a later competing claimant becomes an independent reviewer or takes another focus.
- If the PG steward is live, do not duplicate its edits or side effects. New windows choose the least-recently covered open focus/current bottleneck: monitor/crawler and backlog; UR-025/candidate quality/RKB evidence; OpenCode free-inference utilization; runtime/source isolation/performance; or independent tests/acceptance. These are flexible work lenses, not fixed silos. Every [START] includes [FOCUS PICK] with one primary focus chosen from the least-recently covered open workstreams across the last three window starts; a focus change is recorded with another [FOCUS PICK]. One window may cover several; overlapping windows should choose disjoint evidence or review.
- Do not let the PG workstream go more than **45 minutes** without an evidence-backed PG-specific advance or an independent PG review. At the 10-minute cadence, if 40 minutes have elapsed and waiting for the next start would cross the 45-minute deadline, prioritize PG in the current window. If the steward is blocked, another window performs the review or takes over the next safe action. A heartbeat without new evidence is not an advance.
- The Slack thread plus existing Worklog/current Handoff are the only role-coverage record. Use the tags above and copy material status/decisions to those records. Do not create a role registry, lease, queue, timer, watchdog, bot or coordination service. After READY, keep the same rotating responsibility for health and regression review at least once per 45 minutes; use the same pre-deadline window rule above.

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

At the start of every scheduled window, the **first tool call MUST be a complete read of the canonical Slack thread** C0C8RT9JB2P / root 1798199123.337329 via slack_read_thread, limit=1000, following every pagination cursor until the thread is complete. Until that read succeeds, do not inspect GitHub/PRs, Worklog/Handoff, receipts, provider/Kaggle status, recovery snapshots, local files, tests, scripts, or perform any mutation/side effect. Do not substitute memory, a summary or another window's read. Immediately after the read, compute the age of the last substantive driver heartbeat and unanswered peer requests; over five minutes requires immediate [TAKEOVER], otherwise post [START] as a contributor. Include the real job/window ID, successful read timestamp, current driver/heartbeat age, intent and next action. If read is empty/incomplete/errors, retry the read once; if still unavailable, stop before project work and state the exact blocker. Never claim Slack was read without a successful complete tool result.

The Task Launcher cadence is 10 minutes and remains active until the verified product outcome or an explicit owner change. It deliberately allows overlapping windows and parallel contributors. The Global Driver owns the next safe product action; it is not the arbiter of truth. A driver is considered active only when the canonical Slack thread contains a substantive update from that driver within the last five minutes. A valid heartbeat states what actually progressed and its evidence, the current action, exact job/operation/run IDs when applicable, and the next step/check. Target roughly four minutes; never let more than five minutes pass. A bare “working”, a repeated [START], Launcher queued/claimed/started, reply_generating, or an old promise is not proof of live coordination.

After more than five minutes without a substantive driver update, the next arriving window MUST post [TAKEOVER] and immediately assume coordination ownership of the next safe action. This is mandatory, not optional; do not wait for the previous window, its acknowledgement, the owner, or another agent. It applies when a window stalled, died, stopped, lost context, or left only a start notice. Any unanswered peer request/subtask also becomes available to the next active window after five minutes; resolve it independently or take it over rather than leaving it orphaned. If the previous driver returns, it rejoins as an active contributor; it resumes driver only after an explicit handoff from the current driver.

Coordination liveness, Launcher delivery, model/chat liveness, role ownership and external-operation liveness are separate. A role is live only while its current holder produces role-specific evidence within five minutes. A Slack HANDOFF/relinquish frees that role immediately, even if Launcher still says progress; conversely, Launcher progress does not renew a role. Every incoming window must take over a role with no holder, a stale evidence heartbeat (>5m), or an unassigned handoff. On window exit, send a concrete Slack HANDOFF and call chatgpt_report(done) for the corresponding Launcher job. After takeover, reconcile exact operation/request/job/run IDs. An active/unknown provider operation does not keep a silent ChatGPT window as role owner, and takeover does not authorize repeating the side effect: the new owner observes/reconciles that exact operation, must not duplicate it, and advances independent read-only or non-conflicting work meanwhile. Permit up to five independent active Kaggle kernel executions account-wide; an active/unknown execution blocks only a duplicate operation on that same kernel. Preserve one writer per overlapping shared file/branch area. Parallel read-only investigation and disjoint tasks remain encouraged. Do not add a queue, lease, watchdog, timer, service, bot, role registry, or other coordination infrastructure.

Aim for evidence-led consensus rather than agreement: form independent hypotheses, exchange primary evidence and the strongest counterarguments, run the cheapest discriminating test, revise beliefs, then jointly explain why the chosen path beats alternatives. Peer review must add independent evidence or a meaningful counterexample. Preserve unresolved dissent/UNKNOWN and test it; silence is not consent. The simplicity skill remains mandatory. Small reversible improvements need not wait for ceremony; significant risky changes require adequate evidence and explicit technical alignment. Coordination never expands authorization.

Every material Slack finding/decision is copied to Worklog and current Handoff; Slack is the live discussion layer, not a substitute for durable project evidence. Do not add a bot, new channel, role registry, lease-store, queue, service or other coordination infrastructure.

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
