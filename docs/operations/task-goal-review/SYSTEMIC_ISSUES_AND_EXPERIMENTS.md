# RKB task-goal effectiveness — systemic issues, hypotheses and decisions

This ledger records only materially evidenced process problems. A single anomalous execution is a signal unless an explicit deterministic instruction explains it. Keep hypotheses falsifiable and record rejected/inconclusive results.

## ORG-001 — executor spends a window waiting on an active runtime instead of advancing another branch

**Status:** CONFIRMED SYSTEMIC FAILURE MODE; corrective prompt change APPLIED; post-change evaluation PENDING.  
**First observed:** 2026-12-30.  
**Affected Goal:** rkb-comments-tasks / lane tasks.  
**Impact:** owner-reported three consecutive eight-minute windows without product advancement; 24 minutes of scheduled windows consumed without new value.

### Evidence and root cause

- Owner provided a detailed result for job 0c0517a5-5852-42c9-a327-8687ef8bdaaf: the executor took a read-only observation of an already active Main Kaggle version /38; two status reads returned RUNNING; it then closed the window with “wait for /38 and read outputs after it becomes terminal.” There was no code/source change, new operation, terminal output readback, test or dependency removal. Exact Slack task claim/result: 1798629211.789669 / 1798629303.345849.
- The task selector allowed an unfinished IN_PROGRESS task to remain the focus merely because ownership could be taken over. Its operation-state rules did not require a separate check that useful work was executable now, nor a same-window branch switch after confirming an active runtime.
- The RKB-RUN-001 packet itself had been decomposed as a series of unchanged Notebook runs. The owner corrected that product decomposition: RKB-RUN-001 became SUPERSEDED; RKB-METRIC-001 became the actionable P0 analysis of already accepted v37 artifacts. The next actionable analysis did not require waiting for /38.
- Therefore the systemic cause was the combination of an incorrect repeat-only task decomposition and executor-selection instructions that confused “safe to take over” with “can make progress now.”

### Hypothesis H1 — separate ownership from immediate executability and require same-window pivot

**Hypothesis:** if task selection first checks ownership and then separately requires a concrete action executable now, an active external runtime will park only that one action. The executor will leave it to its current owner and immediately work another independent prerequisite/branch of the same product outcome. This should reduce WAIT_ONLY/STATUS_ONLY windows while preserving one-writer and non-duplication safety.

**Falsifiable outcomes:**

- Expected: post-change completed windows choose work that can be performed now; an active runtime is recorded once and does not become the next window's sole action.
- Guardrails: no duplicate/cancelled Kaggle runs; no overlapping Notebook/kernel writes; no repeated denied calls; no parent-Goal or role-model changes; no invented lower-priority unrelated work.
- Counterexample: an executor confirms a current runtime is RUNNING, has no safe action on it, identifies another actionable branch in the same current product graph, but still closes the window waiting for that runtime.

**Minimal instruction change already applied:**

- Saved prompt updated at 2026-12-30T11:27:41.937Z.
- Prompt length changed 11,922 → 15,375 characters; nine exact replacements, with surrounding instruction text retained.
- Added: dual ownership/immediate-executability gate; claim only after passing both gates; immediate same-window pivot on active runtime; at most one exact status read for DISPATCHED; no wait-only IN_PROGRESS closeout; a superseded/historical operation is not a live task dependency.
- Persisted readback at the same Goal ID showed enabled=true, interval 8, lane tasks, run_count preserved at update (6); a subsequent status read showed run_count 7 and next scheduled job 5ae233d4-61a2-4208-9016-8a378771e606.

**Evaluation protocol:**

1. Review at least three completed task-goal windows after the prompt change and at least three exposures to the active-runtime/dependency-selection decision. If the decision does not occur often enough, continue monitoring and mark the hypothesis INCONCLUSIVE.
2. Classify each complete window from exact Launcher status/timing plus its Slack result and canonical artifact/readback. Do not use job delivery or a report's “done” as proof of substantive progress.
3. Compare wait-only/status-only share, value-bearing delivery, relevant task-graph changes and guardrail violations with the baseline. State denominator and missing observations.
4. Retain H1 only if the expected branch-pivot behavior appears and no material guardrail regresses. Revert or narrow the change if it causes missed dependencies, unsafe overlap or unrelated low-priority diversion.

**Current evaluation:** PENDING. Post-change job 881530ec-e876-49fb-ba12-84b5d3621498 began at 2026-12-30T11:33:20.449Z; it had no terminal result at the initial review snapshot. Its outcome must be read from its original result, not inferred. No further prompt edits are justified yet.

---

## Watchlist — not yet systemic issues

| Signal | Why monitor | Do not change until |
|---|---|---|
| Eight-minute recurrence and actual window/queue duration may diverge. | Launcher measures scheduled, delivery, browser action, model start/finish and model-work separately; these must not be conflated. | Per-goal evidence shows that scheduling/queue behavior itself, rather than prompt work, reduces useful throughput. |
| Review Goal can add load to the same Mayak serial browser queue. | Every persistent Goal lane is pinned to desktop/Mayak. A 35-minute reviewer should remain brief and incremental. | There is measured queue displacement or a reproducible decline in task-goal progress attributable to review executions. |
| Registry snapshots and Slack reports may disagree temporarily. | Current main is authoritative for task status; Slack claims/results are evidence of execution and ownership. | There is repeatable stale-read behavior or a clear source-of-truth conflict. |

No additional issue or prompt change is approved by these watchlist signals alone.
