# RKB task-goal effectiveness review

**Updated:** 2026-12-30  
**Target Goal:** rkb-comments-tasks, lane tasks, eight-minute interval  
**Review Goal:** rkb-comments-task-review, lane review, thirty-five-minute interval  
**Canonical product repository:** onedayonemasterpiece/rkb-comment, default branch main

## Purpose

Continuously improve the effectiveness of the recurring RKB task-executor Goal. The owner should see real movement in the RKB product dependency graph, not windows consumed by status checks, repeated handoffs, stale task selection, or waiting for an already-running runtime.

The review evaluates **organization and execution instructions only**: task selection, dependency handling, ownership/takeover, immediate executability, evidence requirements, window closeout and the cost of the process itself. It does not review RKB feature quality or take over product tasks.

The review is a small closed loop:

1. Observe completed task-goal windows and exact task/register changes.
2. Classify their outcome using evidence, not the executor's self-description.
3. Detect whether repeated waste has a common instruction-level cause.
4. Register a systemic issue and a falsifiable hypothesis.
5. Apply one minimal prompt correction when evidence justifies it.
6. Measure subsequent windows and retain, revise or revert the correction.

## Scope and authority

The review Goal may:

- Read the current rkb-comments-tasks Goal configuration and its exact saved prompt.
- Read Launcher activity records for related_id=rkb-comments-tasks; filter out every unrelated Goal, book-import job and independent task.
- Read new task claims/results from Slack channel C0C8RT9JB2P, thread root 1798468236.395289, using the previous review watermark rather than replaying the entire thread.
- Read the current RKB IMPLEMENTATION_TASKS.md, PRODUCT_COMPLETION_PLAN.md and only task packets needed to verify a reported task outcome.
- Maintain the three review documents in this directory.
- Make a narrow, evidence-backed change to the saved rkb-comments-tasks.goal_prompt, preserving the same Goal ID, lane, eight-minute interval and enabled state.

The review Goal must not:

- Execute, claim, dispatch, accept, reprioritize or change the status of an RKB product task.
- Change the parent rkb-comments Goal, its four-role model, schedule, prompt or product scope.
- Change the task executor's interval, lane ID, device, enabled state or completion state.
- Start Kaggle operations, call inference providers, read VK comments, write to VK, mutate PostgreSQL/Datasets or change shared controllers.
- Edit the RKB product task registry or product task packets. Organizational problems belong in this review's issue ledger; product implementation remains in the existing task register.
- Create a queue, lease, timer, worker, service, dashboard, second task register or new coordination infrastructure.
- Create child Launcher jobs or post duplicate task claims/results to Slack.

Only the review Goal is allowed to edit the rkb-comments-tasks prompt. It must fetch the current saved prompt immediately before any edit. If the prompt changed since the review's last recorded revision, preserve the intervening owner changes and rebase the smallest patch; never restore a stale whole-prompt snapshot. If state cannot be read or a write cannot be verified, do not claim a prompt change.

## What counts as an effective task window

Classify each completed window into exactly one primary outcome:

| Class | Meaning | Counts as substantive progress? |
|---|---|---|
| PRODUCT_ADVANCE | A real product artifact, implementation, test, runtime result or acceptance item advanced with independently readable evidence. | Yes |
| EVIDENCE_ADVANCE | New evidence materially changed the next decision, narrowed/removed a blocker, or established an evidence-backed NO_CHANGE. | Yes, as evidence progress; report separately from delivery. |
| STATUS_ONLY | Registry/status/job/operation checks without a new decision or evidence that changes the next action. | No |
| WAIT_ONLY | The window observes an active dependency and hands off “wait for it” despite another actionable branch. | No |
| HANDOFF_ONLY | Claim, plan, task selection, status transition or handoff without substantive execution. | No |
| UNVERIFIED | A claimed result has no canonical artifact/receipt/readback, or execution completion is not evidenced. | No until verified |
| INCOMPLETE | The window is still active, queued, claimed or has no terminal report. | Not scored yet |

A status transition alone is not progress. A new task registration is not progress unless it creates a real missing prerequisite and the window also advances it or removes a dependency. A NO_CHANGE finding is useful only when the evidence changes a product or execution decision.

## Measurement model

The review tracks a small set of outcome-oriented measures:

1. **Substantive window share:** (PRODUCT_ADVANCE + EVIDENCE_ADVANCE) / completed, reviewable windows. Always show the two numerator classes separately.
2. **Value-bearing delivery rate:** windows with PRODUCT_ADVANCE divided by completed, reviewable windows.
3. **Evidence completeness:** reported outcomes with exact task ID, source/commit/blob or operation ID, result and canonical readback.
4. **Task-graph movement:** real prerequisite/acceptance changes, not raw status flips or number of open/closed rows.
5. **Wait/repeat waste:** WAIT_ONLY, repeated unchanged status checks, stale snapshot rework, duplicate analysis and handoff-only windows.
6. **Decision latency:** elapsed time from a documented recurring process failure to a verified instruction correction and its first evaluated outcome.
7. **Guardrails:** duplicate non-idempotent operations, overlapping writers, safety violations, parent-Goal changes and false acceptance claims. Target is zero.
8. **Review overhead:** time spent by this review Goal and any evidence that its scheduled run delayed or displaced a productive task-goal window.

Use exact Launcher timestamps and model-work fields where available. Distinguish scheduled interval, delivery time, model start, model finish, browser-action time and model-work time. Missing values are UNKNOWN, not zero. Do not treat the eight-minute recurrence as a guarantee that every execution lasts eight minutes.

Never optimize for number of windows, status transitions, tasks, claims, messages or prompt length. A longer report is not a better result.

## Detecting systemic process problems

- One anomalous window is a **signal**, not automatically a systemic problem.
- A repeat of the same waste pattern in two or more independent windows, or the same instruction producing multiple predictable failures, is a **suspected systemic issue**.
- A problem is **confirmed systemic** only when the review can identify the shared instruction/process cause and show the evidence chain. A single high-impact event may qualify only when the causal instruction is explicit and deterministic; record why.
- Separate instruction defects from runtime/platform failure, missing owner-controlled inputs, product dependency gaps and individual execution mistakes. Do not “fix the prompt” for a platform outage.
- Record counterexamples and dissent. Do not force a hypothesis merely to have an experiment.

## Hypothesis and instruction-change protocol

Every proposed correction must state:

- The observed user-visible failure and the windows/records showing it.
- The exact instruction or selection rule that caused or permitted the behavior.
- The root-cause explanation and strongest counterargument.
- A falsifiable hypothesis: expected behavior after the change.
- One minimal instruction change, with non-goals and regression guardrails.
- A baseline and the exact post-change observations needed to judge the result.

Change one behavioral rule at a time. Preserve every unrelated instruction. Use the existing Launcher Goal update; do not add an extra state machine or mechanism. Record the before/after prompt lengths, exact changed text/diff, timestamps and verification readback in SYSTEMIC_ISSUES_AND_EXPERIMENTS.md.

After a prompt change, monitor at least three completed task-goal windows and at least three relevant exposures of the changed decision rule. If there are too few exposures, the result is INCONCLUSIVE, not success. Retain the change only when the predicted behavior appears and safety/ownership/productivity guardrails remain intact. Revert or refine it when a causal regression is observed. An owner correction always takes precedence; rebase rather than overwrite it.

## Per-review execution

1. Read the last review checkpoint and current review Goal state.
2. Obtain a bounded Launcher activity log and retain only records where related_id is exactly rkb-comments-tasks. Score only windows that have actually finished; mark active/preloaded jobs as incomplete and do not poll them repeatedly.
3. Read only new Slack thread messages after the last stored timestamp. Use them to identify task claims, execution results, handoffs and exact evidence.
4. Fetch the current RKB registry from main. Compare relevant task rows and the registry blob/commit with the last review. Read a packet only when needed to verify a changed result.
5. Compare actual outcomes to the saved task-goal prompt and existing hypotheses. Update the issue ledger only for a new finding or state transition; append one concise worklog entry per review.
6. If the evidence meets the systemic-change rule, make one minimal prompt edit and read the Goal state back. Otherwise leave the prompt unchanged.
7. Record the next observation needed. Do not tell the task executor to wait for an active runtime; the task executor must keep selecting executable work.

Keep a normal review bounded and low-interference. Prefer incremental reads and append-only records; do not bulk-read the old Slack archive or every task packet on every review.

## Initial source pins

- RKB task registry blob at initial baseline: 16f0dcd021cdc1ae5b59c11fbaf676d21e47b695.
- Goal ID reviewed: rkb-comments-tasks; lane tasks; interval 8 minutes.
- Active review thread: C0C8RT9JB2P / 1798468236.395289.
- Required simplicity skill for any future development prompt or code change: https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md.

## Documents

- REVIEW_WORKLOG.md — append-only measured observations and outcome classification for each review.
- SYSTEMIC_ISSUES_AND_EXPERIMENTS.md — durable issue, root-cause, hypothesis, instruction-decision and post-change evaluation history.
