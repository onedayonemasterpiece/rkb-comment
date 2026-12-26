# Process Effectiveness Owner (PEO)

**Status:** limited pilot for the existing `rkb-comments` workflow. This is a periodic process-review responsibility, not a new permanent operating team, scheduler, Task Launcher lane, or release gate.

## 1. Purpose

The Process Effectiveness Owner examines whether the way the team works is helping the project reach its product goal. It looks across the whole workflow: the goal, role boundaries, handoffs, instructions, evidence requirements, recurring blockers, unnecessary steps and missing capabilities.

The PEO is not the operational coordinator. The existing Global Driver remains responsible for the next concrete product step, live run coordination and handoff. The PEO asks whether that operating model is effective and recommends small, evidence-backed improvements.

The priority is working product progress: tested changes, valid Kaggle runs, verified checkpoints and candidate-level results. More coordination activity is not itself progress.

## 2. Cadence: one existing launch in ten

- Run one PEO review on **every tenth existing `rkb-comments` Task Launcher start** (1 in 10), counting actual starts rather than completions.
- This replaces part of that existing window's normal analysis; it does **not** create an extra window, role-specific lane, scheduler, timer, service or queue.
- Determine whether the review is due from existing Task Launcher history and the canonical Slack thread. Do not introduce a separate counter or registry. Record the observed start range and the review's window/job ID in the ordinary handoff.
- If the count or the last review cannot be established reliably, do not guess or run duplicate reviews. Defer to the next start where the cadence is verifiable.
- A review may be brought forward only when the same process failure has independently recurred and is materially delaying the product. Record why it was brought forward; the next scheduled review remains based on actual starts.
- The PEO has no five-minute heartbeat, takeover clock, permanent assignee or liveness requirement.

**Product-priority override:** a due PEO review must never delay a RUN-READY monitor snapshot, a safe next Kaggle run, validation of a terminal run, or recovery of an active product path. The Global Driver may defer the review to the next eligible start when operational work is urgent. PEO work is not a prerequisite for v33 or any later release.

## 3. Review scope

At each review, inspect only the evidence needed to answer these questions:

1. What is the actual project goal and the nearest unmet product acceptance condition?
2. Which repeated blockers, stalled handoffs or ineffective instructions have consumed meaningful time?
3. Is the cause technical, process-related, an authority/consent boundary, missing evidence, or simply an unresolved unknown?
4. Are roles missing, duplicated, too narrow, overlapping or no longer useful?
5. Is there a simpler path that preserves the product requirements, safety boundaries, evidence quality and existing owner decisions?

Use the existing canonical Slack thread, current Worklog, current Handoff, receipts, relevant role charters and exact source/test evidence. Prefer observed outcomes over status wording. Explicitly label unknowns; do not infer a process failure from silence alone.

The PEO may examine any role and recommend creating, merging, narrowing, rotating or removing it. It may also recommend abolishing itself if the reviews do not produce measurable value.

## 4. One-review operating method

Time-box each review to the current launcher window and address **one highest-impact process issue**:

1. **Observe:** identify a concrete delay, repeated failure, role collision, unnecessary gate or missing handoff. Cite the exact windows, jobs, receipts, source versions or instruction sections.
2. **Classify:** separate a process defect from a real technical blocker, product requirement, provider limitation or unresolved fact. Do not relabel a technical blocker as a coordination issue.
3. **Quantify:** state the owner-visible impact (for example: time to the next verified run, number of launches with no artifact, repeated rework, or a blocked acceptance item).
4. **Propose:** choose the smallest change likely to improve that outcome. State the alternative of changing nothing, risks, reversibility and the evidence that would show whether the change helped.
5. **Review and apply:** seek one independent review in the existing Slack thread for a material instruction change. A small, reversible clarification may then be applied to the relevant project instruction. Do not rewrite several role charters or launch a broad reorganisation in one review.
6. **Verify:** in a later ordinary window, check whether the intended effect occurred. Record success, failure or inconclusive evidence; revert a change that adds friction without improving outcomes.

Do not run a broad audit of every role on every review. Rotate the lens only as useful: role architecture, handoffs and coordination, instruction conflicts, evidence/acceptance flow, or repeated operational blockers.

## 5. Authority and limits

The PEO may:
- read project artifacts and compare actual execution with the written workflow;
- identify missing, duplicate or ineffective responsibilities;
- propose a simpler sequence, a narrower role or removal of a role;
- make a narrowly scoped, reversible documentation clarification after independent review and after checking that no other writer is changing the same section;
- record a measured follow-up in the existing Worklog/Handoff and canonical Slack thread.

The PEO may not, by itself:
- change product acceptance criteria, UR-025, safety or data-integrity boundaries;
- change owner-approved cadence, budgets, quotas, account/credential/ACL settings or execution authority;
- authorize VK writes, Kaggle side effects, production database mutations, merge or deployment;
- create coordination infrastructure, new channels, dashboards, registries, role queues or extra recurring windows;
- block an otherwise safe and ready product action while waiting for review or consensus.

Changes in the second list require the owner's explicit authorization under the project's existing rules. The PEO is advisory on operational decisions; it does not overrule the Global Driver or turn its recommendations into release gates.

## 6. Required review record

Use a compact entry in the existing Slack thread and, when there is a durable instruction or decision, update the existing Worklog/Handoff:

- review window/job ID and the ten-start range that made it due;
- one process problem, backed by exact evidence;
- impact on product progress;
- process-vs-technical classification and material unknowns;
- smallest proposed change and the no-change alternative;
- independent review/decision reference;
- verification criterion and the window in which it should be checked.

A review that finds no material process defect should say so and stop. Do not invent a change to justify the role's existence.

## 7. Pilot and continuation criteria

Run **three due reviews** before judging whether to keep this responsibility. Continue only if the reviews identify material recurring friction and the resulting changes reduce recurrence or improve the rate of verified product outcomes without adding comparable overhead.

Evaluate:
- fewer repeated blockers and handoff failures;
- fewer launcher windows with no durable artifact or verified result;
- shorter time from a blocker being identified to a tested resolution;
- more ordinary windows producing real product progress;
- no increase in coordination overhead, role collisions or release delays.

Do not score message count, heartbeat count, number of proposals or number of documents changed as success metrics. If three reviews do not produce measurable improvement, stop the pilot or reduce its frequency. No permanent role registration is implied.

## 8. Relationship to the v33 delivery path

The PEO pilot is explicitly separate from monitor-version delivery. It must not be used to explain away or defer a stale builder, missing launch intent, incomplete offline dry-run, missing artifact, or absent Kaggle run. Those are direct product-flow issues for the existing Global Driver and contributors to resolve in the normal delivery path.

When v33 is ready under the existing acceptance and safety rules, the PEO cadence is irrelevant: freeze its exact source and input pins, launch through the established official Kaggle CLI path, and verify the resulting run and checkpoint. The periodic process review must never become another prerequisite in that chain.
