# Experiment Flow Accountability

## Owner correction — independent Kaggle kernel concurrency (26 December 2026)

The former global one-active-run restriction across the monitor and PG/OpenCode lab is withdrawn. The live rkb-comments Task Launcher goal and the current PG/OpenCode Lab charter permit up to **five independent Kaggle kernel executions account-wide**. Different kernel identities may run concurrently, including the main monitor, the separate PG/OpenCode lab, and independent BGE/backup kernels, subject to available slots and genuine provider/resource limits.

A RUNNING or UNKNOWN result blocks only another dispatch/retry for that **same kernel identity / same target side effect** until its exact run has been reconciled through the official Kaggle CLI/SDK. It does not block a different kernel. Never duplicate an uncertain same-kernel operation; never stop or repurpose an unrelated kernel just to free capacity. Each kernel still has its own source pins, checkpoint, attestation, no-write and quality gates. Historical entries below that describe the former global serialization rule are superseded by this correction.

**Status:** standing accountability inside the existing `rkb-comments` goal. This is not a new agent role, team, lane, scheduler, service, watchdog, queue, registry, timer, or launch counter.

## 1. Why this accountability exists

The canonical Slack thread and receipt-backed launch events on 26 December 2026 showed a flow failure that ordinary role coverage did not catch:

- The rolling 24-hour window ending 2026-12-26 15:39 UTC contained three confirmed pushes to the existing monitor kernel: v30 at 2026-12-25 16:25:16 UTC, v31 at 2026-12-26 13:04:43 UTC, and v32 at 2026-12-26 15:26:05 UTC.
- The v30→v31 push gap was **20 h 39 min 27 s**. The v31→v32 gap was 2 h 21 min 22 s.
- v30 and v31 reached provider `COMPLETE`, but their inner monitor cycles were `PARTIAL` at `monitor_wall_triage/provider_free_limit`. v32 was still `RUNNING` at the last observation; its inner result was not yet known.
- Therefore, the bottleneck was not simply "too few pushes": the team could spend many windows in preparation and repeated repair, while successful provider execution still failed to complete the intended value-producing cycle.

This is a dated diagnosis, not a permanent run count or a claim that every subsequent day will have the same pattern. Newer receipts supersede it.

## 2. Accountability owner

The **Global Driver** is one of four independently rotating result owners: Global Driver (monitor/crawler experiment flow and next compatible Notebook); PG Steward (PG→OpenCode result); FIOO (zero-cost inference capacity); and FQO (recall/triage quality). These are separate accountabilities, not permanent agent identities. Each has one active holder, role-specific evidence liveness and explicit handoff. The driver owns the end-to-end experiment flow and delivery, while the other owners retain their technical result accountability; overlapping windows should divide roles instead of one window claiming all four. See [Window Lifecycle and Execution Reliability](WINDOW_LIFECYCLE_AND_EXECUTION_RELIABILITY.md).

The driver does not own every technical implementation. The PG steward remains accountable for the PG→OpenCode outcome; the temporary Free Inference Owner remains accountable for useful zero-cost model capacity; FQO remains accountable for recall/triage quality while needed; other windows remain active contributors and reviewers. The driver owns the end-to-end question:

> Are we converting preparation and debugging into frequent, safe, evidence-producing iterations that increase fresh product value?

The driver may delegate a technical action, but remains responsible for ensuring that it has a concrete next step, an observable result, and a handoff.

### Next-version assembly is part of the same responsibility

The active Global Driver is the single accountable owner for assembling the next tested snapshot. This is not a new role and does not take technical ownership away from contributors: workstream owners remain accountable for the correctness of their changes and report the exact change/commit, relevant test result, intended effect and known dependency or compatibility issue in the existing Slack/Handoff. No separate template or sign-off.

The driver selects the smallest ready, compatible set. Unfinished, unknown or conflicting changes are deferred; they do not hold up unrelated ready work. Check only the integration seams touched by the selected changes, while preserving all existing applicable safety and product requirements. Use the existing `launch-intent.json` cutoff to pin and build/push that exact snapshot, then follow the existing CI/build/provider/inner-run/checkpoint evidence to a verifiable result. Changes after the cutoff belong to a later snapshot.

This covers assembly and delivery verification, not merge or deployment. Those remain separate and require the owner's explicit request.

## 3. Mandatory decision in every Launcher window

After the mandatory full Slack read and current-state restoration, explicitly classify the main monitor stream into one of these states:

1. **RUN ACTIVE/UNKNOWN** — observe and reconcile that exact operation/job/run to terminal. Do not issue another push, cancel it, or create an equivalent retry.
2. **RUN-READY** — no active/unknown monitor run; recovery guard is clear; the latest accepted SQLite checkpoint is byte/hash verified; the existing private kernel and exact source pins are verified; launcher preflight and all no-write/source-isolation/quality gates pass. Start the next bounded, value-producing monitor iteration in this eligible window.
3. **BLOCKED** — name the precise failed gate, the evidence and stage where it failed, the smallest distinguishing test/fix, the next executor, and the next decision point. Do not substitute generic planning, another documentation-only loop, or an owner request for the next executable action.

The window must record the decision and why. A window that only reports status without taking the next safe action or advancing the blocker has not met the flow responsibility.

## 4. Readiness-aware cadence objective

The Task Launcher cadence is 10 minutes and remains active until the verified product outcome or an explicit owner change. It is the decision/continuity rhythm, not a command to push blindly every 10 minutes. Every RUN-READY window is expected to assemble and launch the next safe value increment; a 10-minute interval does not excuse repeated status-only or preparation-only windows.

- When the main monitor is RUN-READY, the expected action is to launch the next meaningful increment in that 10-minute window, not to leave it in preparation for another day.
- **Rolling cadence review:** after each 15-start block, compare the same measures against the preceding block using existing Slack-thread, launcher and run receipts: RUN-READY→confirmed notebook_pushed latency; evidence-backed useful result per start; full/partial cycles and source-discovery plus community/profile backlog deltas; concurrent unfinished windows; stale-snapshot conflicts and time spent waiting for a quiet branch. Builds, tests, docs commits and status polls are not value results; duplicate pushes/runs for the same kernel identity and target side effect must remain zero. Distinct kernels may run concurrently within the five account-wide slots. This is measurement, not an automatic expiry: keep the 10-minute cadence until the verified product outcome or an explicit owner change. Do not restore 15 or reduce to 10 minutes without a separate owner decision.
- **Superseded four-hour wording:** the former eligible-idle threshold is historical only. For the Main monitor and PG Lab kernels, §4a's independent 60-minute alert and P0 execution precedence are the sole active rule. Four hours is not an allowed waiting period or alternate grace window.
- The hourly rule does not authorize bypassing an ACTIVE/UNKNOWN same-kernel operation, invalid checkpoint, workspace guard, quality/security contract or a genuine Kaggle provider-dispatch authority boundary. This provider boundary does not create user OAuth/ReadAuthority/SharedReadAdmission requirements for the local PG snapshot consumer. Continue exact blocker work and prepare the next changed candidate in parallel; the overdue alert remains open.
- Do not count builds, tests, docs commits, metadata probes, kernel-version increments without a push receipt, or provider status polls as launches. Derive event times from existing `notebook_pushed` / launch receipts; do not add a counter or scheduler.

## 4a. One-hour two-Notebook debugging guard — current owner correction

This section supersedes the four-hour eligible-idle guard above for the two named RKB Comments execution targets. The Launcher remains on the owner-set **10-minute** window cadence; this is a per-kernel execution guard, not a new scheduler, counter or role.

| Required execution stream | Existing Kaggle kernel | Accountable existing role |
|---|---|---|
| Main monitor + crawler | `zigomaro/rkb-vk-comments-monitor`, ID `154177798` | Global Driver |
| PG/OpenCode local RKB CLI lab | `zigomaro/rkb-pg-opencode-lab`, ID `155273942` | PG Steward |

At every arriving window, calculate the elapsed time since the last confirmed **new-version run** for each stream independently, using the existing `notebook_pushed` receipt and exact kernel/version provider state. If either stream has gone more than **60 minutes** without a confirmed new-version run, post `[HOURLY DEBUG ALERT]` in the canonical Slack thread and make that target the immediate execution priority. The two clocks are independent: a main monitor run does not satisfy the PG Lab target, and a PG Lab run does not satisfy the main monitor target.

**P0 priority precedence (binding).** An overdue target owns the primary focus of the current 10-minute window and every successor until its first safe improved version is accepted by Kaggle and its exact version is observed QUEUED/RUNNING. This takes precedence over FQO/FIOO rotation, optional audits, general review and routine role-coverage work unless that exact work directly unblocks the target's next launch. Do not make an unrelated FQO audit primary while either target is overdue. If both are overdue, work the older clock first while preserving independent progress/actions for the other target; do not serialize the kernels or make one depend on the other.

Every 10-minute window must take a concrete launch-directed action for each overdue target it owns. Once a genuinely changed, source-pinned Notebook candidate has passed relevant tests and its input/checkpoint/workspace/security guards are green, make the actual push attempt in that window through the existing authorized RKB CLI path. While a target remains overdue, make at least one real push attempt in each elapsed hour whenever a newly improved, tested and guard-valid candidate is available. Capture exact dispatch result, stage and operation/request ID. If dispatch fails, fix the proven pre-dispatch/dispatch problem before another attempt; never retry the identical failure blindly. If a genuine authority boundary remains, it stays fail-closed and P0; the next action is concrete authorized-path resolution plus continued launch preparation, not unrelated work. BLOCKED is not closure and does not reset the clock.

The owner must move through the full engineering loop, not stop at analysis:
1. Reconcile the previous exact version and its outputs/logs; identify the concrete error, stop reason, missing evidence or current unknown.
2. State one discriminating hypothesis and the smallest useful source/Notebook change. Prefer an actual fix; where diagnosis is blocked by missing telemetry, add only the minimum instrumentation needed to expose the next failing boundary.
3. Record the change in the existing Slack thread and root Worklog, run the focused regression (show the failing case before the fix where practical, then passing), run the relevant existing test suite, and assemble a source-synchronized Notebook with exact pins.
4. Push one genuinely improved version to the same existing kernel through the documented RKB DevCoveer/official Kaggle SDK/CLI path. The launch counts only when the push receipt is accepted and that exact version is observed QUEUED or RUNNING. A `kernels pull`, read-only metadata query, local test/build, docs commit, status poll, or version increment without a push receipt is not a launch.
5. Observe the exact run to terminal; inspect the version-qualified logs, receipt and required outputs; record provider state separately from inner monitor/lab result. Convert the observed failure into the next minimal fix and continue with the next version rather than treating a failed run as the end of the debugging cycle.

**No false cadence and no duplicate side effects.** A no-op push, unchanged Notebook, stale source pin or push made only to reset the clock is not allowed. An ACTIVE/UNKNOWN execution on one target kernel blocks a duplicate on that same kernel/version/operation, not work on the other kernel. Continue observing the exact active operation; prepare and test the next improved version in parallel, then launch it as soon as the previous run is terminal and its required input/checkpoint is available. The one-hour alert remains open while this is pending and must appear in the handoff; do not silently reset it.

A tool/guard failure before the Kaggle API is invoked is not a Kaggle run. In particular, if a guarded read-only `kaggle kernels pull` or launch-preparation action is rejected because the tracked-workspace digest changed, re-read exact current Git state, inspect the changed tracked paths and identify the intended current workspace before retrying with a refreshed, evidence-backed guard. Do not bypass the guard, reuse a stale digest, or label this as a provider-side Kaggle error. For authentication/permission failures, follow the existing authorized RKB access route; do not copy credentials, alter ACLs or switch to an unapproved connector.

**Keep the two streams independent.** The PG Lab exists specifically to iterate on the local RKB CLI/OpenCode/SQL/passages contract. A PG Stage-C failure or missing local CLI/tool/SQL integration blocks only claims of candidate-level RKB evidence and later main-monitor integration of that path. The isolated local consumer does not require public RKB user authorization; its read boundary is the hash-pinned snapshot plus the local rkb_reader read-only DB role. It must not, by itself, block a safe main monitor/crawler run: the main Notebook continues collecting and triaging, while affected candidates remain explicitly unavailable/UNKNOWN and are not represented as supported or corpus-wide `not_found`. Conversely, a main monitor run does not substitute for the PG Lab's own exact local-tool acceptance.

If an owner cannot launch during its window, the handoff must preserve the exact branch/HEAD, changed paths, focused and full test results, prepared Notebook/source pins, failed operation/request IDs, precise failed stage and one next executable action. The next arriving window must take up that same target-specific blocker and make the launch its priority; it must not restart from generic planning or wait for another owner request. A genuine authority/security boundary remains fail-closed, but it does not close the alert.

No additional role, lane, timer, launch counter, queue, registry, service, approval gate or coordination infrastructure is introduced. Existing Global Driver and PG Steward accountabilities remain unchanged.

---

## 5. Optimize for useful value, not pushes

Every planned iteration must have a short experiment statement:

- **Hypothesis / bottleneck:** what concrete failure or throughput limit is being addressed?
- **Smallest change:** one bounded fix, test, or configuration change; avoid batching unrelated refactors.
- **Expected value:** which real metric or user-visible capability should improve?
- **Acceptance:** what exact receipt, regression, runtime behavior, or metric delta will show that it worked?
- **Fallback:** what is the safe continuation if the hypothesis fails?

A pushed Notebook is an experiment attempt, not a success. Keep these stages distinct:

- dispatch accepted / `notebook_pushed`;
- provider `QUEUED`, `RUNNING`, and terminal state;
- inner monitor status and stop stage/reason;
- required artifact bundle present;
- exact SQLite byte count and SHA-256 readback, SQLite integrity and receipt↔`runs.metrics_json` equality;
- accepted durable checkpoint;
- useful incremental product value (fresh wall intake, triage decisions, unique source discovery, per-type backlog delta, eligible Preview candidates, and real local PG passages when available).

Only an inner `COMPLETE` with `stop_stage=cycle_complete`, all required artifacts and exact checkpoint acceptance counts as a comparable full monitor cycle. Provider `COMPLETE` with inner `PARTIAL` remains a partial result. Partial runs may still deliver useful incremental data; record that value without relabeling the run complete.

Repeated partials caused by the same known bottleneck require a changed experiment or a clear explanation of why another run can still add value. In particular, do not repeatedly accept `provider_free_limit` without progressing the compatible zero-cost pool, quota-aware continuation, or another evidence-backed mitigation.

### Snapshot cutoff at existing launch-intent creation

When RUN-READY, select the last fully committed and tested snapshot, then persist its exact source commit, Notebook/module/test blob SHAs, input Dataset ref/version and SQLite byte-count/SHA in the existing `launch-intent.json`. Creation of that intent is the cutoff: build and push from that exact tuple. Commits made after the cutoff belong to the next run; never wait for the entire branch to become quiet or for unrelated/peer documentation changes. Hold only when the selected snapshot itself fails its required safety, correctness, source/test or input-checkpoint gate. Reuse the existing pins and intent; do not add a release branch, lock, registry or other coordination mechanism.

## 6. Flow scorecard — derived from existing evidence

At each substantive handoff, report (or explicitly mark UNKNOWN):

- last confirmed `notebook_pushed` UTC timestamp and age;
- gap from the previous confirmed push;
- current active/unknown job and its exact IDs/status, or proof that none exists;
- push→QUEUED→RUNNING→terminal durations when available;
- provider status versus inner status/stop reason;
- timestamp and age of the last accepted full cycle and last accepted SQLite checkpoint;
- monitor intake and decisions; crawler discovery/sample/source-triage progress;
- pending backlog before/after, **communities and profiles separately**;
- candidate/Preview deltas and UR-025 pass/reject counts;
- physical OpenCode attempts by model×task×status, logical tasks completed, quota stops, and usable capacity;
- actual local OpenCode tool invocations, PG executions, returned passage/source IDs and evidence outcomes (planned intents do not count as calls);
- the smallest next step and named temporary executor.

All launch/cadence values must be reconstructed from current provider/launcher receipts and logs. Do not create a persistent launch counter, extra telemetry database, service or dashboard just to produce this scorecard.

## 7. Scope and safety

- Existing main kernel remains `zigomaro/rkb-vk-comments-monitor` (ID 154177798). Do not create a second monitor kernel.
- Permit up to five independent active Kaggle kernel executions account-wide. The main monitor and approved PG/OpenCode lab use distinct kernel identities and may overlap; other distinct kernels (including BGE workers) also consume slots but do not become blockers solely because they are RUNNING. Reconcile the exact target kernel through the official Kaggle CLI/SDK before repeating a dispatch. An active/unknown run blocks only a duplicate/retry against that same kernel identity until its outcome is known. A different kernel may start whenever a slot and its own prerequisites/resources are available.
- Never repeat an unknown operation, launch a duplicate, bypass exact checkpoint verification, weaken UR-025, use paid inference, or perform VK writes.
- Do not let a cadence target authorize a side effect that current safety/authorization rules prohibit.
- Do not build a parallel scheduler, role registry, lease, watchdog, queue, coordination service, or permanent agile department.

## 8. Definition of healthy flow

Flow is healthy when:
1. Every 10-minute window during the pilot makes an evidence-backed RUN ACTIVE/UNKNOWN, RUN-READY, or BLOCKED decision.
2. For each of the two named kernels, apply the independent 60-minute P0 execution guard in §4a; the former four-hour threshold is superseded and is not an allowed grace period.
3. Each launch tests a bounded hypothesis and is observed to terminal; it is not abandoned after push.
4. Provider completion is not confused with monitor-cycle completion or a valid checkpoint.
5. The rolling five comparable full cycles improve or preserve useful intake, source discovery, per-type backlog trend and candidate quality; no run-frequency target is met by degrading those outcomes.
6. Repeated preparation work is converted into a working runtime test or a precise blocker with a discriminating next action.
