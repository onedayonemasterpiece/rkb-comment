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

## ORG-002 — executable-task selection may underweight expected value and unlock leverage

**Status:** OWNER-PROPOSED HYPOTHESIS; NOT CONFIRMED; no task-executor instruction change approved.  
**Proposed:** 2026-12-30.  
**Affected Goal:** rkb-comments-tasks / lane tasks.  
**Question:** after tracing root dependencies and immediate executability, does the selector choose the action with the greatest expected product value per unit of effort and the greatest downstream unlock leverage—or does its current P0/P1 then oldest-work ordering leave high-leverage technical work behind in favor of locally convenient, lower-impact actions?

### Signal and evidence limits

- The current saved selector explicitly ranks by product priority (P0/P1/P2) and then oldest relevant work in the outcome chain. It requires root-dependency tracing, ownership and immediate executability, but it does not explicitly compare expected product value, effort to a verified result, confidence, or the number of downstream tasks/agents an action would unblock.
- Two completed post-H1 task-goal windows provide a reason to test this: job `881530ec-e876-49fb-ba12-84b5d3621498` advanced `RKB-METRIC-001` through raw/source reconciliation and found no demonstrated metric-code defect; job `5ae233d4-61a2-4208-9016-8a378771e606` made a canonical packet-scope correction to `RKB-VK-001`. Both were substantive evidence/document outcomes, but neither directly advanced the single-runtime implementation.
- Current product context is a strong counterargument to premature attribution: `RKB-INT-001` remains DRAFT because the owner has not selected the final runtime and exact compatible source/input pins. A high-leverage implementation may therefore not yet be an executable candidate. The two observed windows do not prove that the selector passed over a more valuable executable action.
- This is a hypothesis suggested by the owner, not a confirmed issue or an instruction defect. Do not label document work intrinsically low-value; a document change can remove a real gate or unlock implementation.

### Hypothesis H2 — root-first selection with Pareto-style value-density and unlock leverage

**Hypothesis:** after tracing the relevant root dependency chain and applying the existing ownership and immediate-executability gates, the executor should compare the currently executable actions by (a) expected contribution to the intended product outcome, (b) downstream unlock leverage—the number and importance of tasks/agents that become independently actionable if the action succeeds, (c) effort to reach a verifiable result, and (d) evidence/confidence. It should prefer the small set of actions that plausibly delivers most of the available product value for the effort, while keeping root-first dependency reasoning primary.

The “80/20” reference is a qualitative Pareto heuristic, **not** a literal percentage, quota, numerical score requirement or assumption that effort/value follows a measured power law. It must not become “always choose the easiest task.” A difficult root action can dominate when it removes a shared blocker; a small prerequisite can dominate when it opens several important branches.

**Predicted observable behavior:**
- At genuine competing decision points, the selected action has the strongest evidence-backed expected product value per effort and/or unlock leverage among the actions that are safe and executable now.
- Successful actions remove named dependency gates or make additional downstream tasks/agents actually READY/actionable—not merely add more task rows or status messages.
- The executor still chooses an upstream root prerequisite over an attractive leaf task when the root action is executable and materially unlocks the same high-priority outcome.

**Strongest counterargument:** the current bottleneck may be owner-controlled runtime selection rather than poor task ranking. When the best root is not executable, the remaining document/investigation work may be the only safe progress. In that case, adding value scoring would add overhead without unlocking implementation and could encourage speculative task switching.

**Evaluation protocol:**
1. Review at least three completed task-goal windows that contain at least three genuine decision points where two or more materially different candidate actions are independently executable. If these exposures do not occur, mark H2 INCONCLUSIVE and continue observing; do not manufacture a comparison from tasks that fail the executability gate.
2. For each decision, record the relevant root/dependency chain, candidate task/action IDs, priority and state, owner/conflict evidence, immediate action and acceptance evidence, expected product contribution, downstream tasks/agents that could be unblocked, estimated effort/uncertainty, selected candidate and reason the alternatives were parked.
3. After execution, verify actual artifacts and graph effects: which dependency gates were removed, which downstream tasks became actionable, whether another agent could actually start, and whether the predicted product value materialized. Keep expected leverage distinct from realized leverage.
4. Compare with the prior root-first/P0-first selection behavior using explicit denominators. Track value-bearing product/evidence advances, verified root-gate removals, downstream tasks newly actionable, effort only when supported by real timestamps, and low-leverage or document-only actions taken despite a better executable alternative. Do not invent numeric value or effort scores.
5. Retain the root-first rule. Only recommend a minimal selection-instruction change if evidence shows that a materially higher-value, higher-leverage root/prerequisite was executable but repeatedly passed over. If the owner-controlled runtime gate is the actual blocker or no competing executable actions exist, reject the instruction-change premise or leave H2 inconclusive.

**Guardrails / non-goals:**
- No change to parent `rkb-comments`, its roles or schedule; no change to the task Goal's interval, lane, enabled state or product scope.
- No unsafe/duplicate runtime or provider work, no bypass of owner decisions, access boundaries or one-writer rules.
- No unrelated lower-priority work merely because it is easy; candidates must contribute to the same intended high-priority product outcome.
- No forced numerical Pareto model, rigid 80/20 target, new scoring service, registry, queue, dashboard or coordination infrastructure.
- Do not change the executor prompt merely because H2 was recorded. Any future prompt patch requires measured evidence and a separate, one-variable decision.

### Initial evidence-based review — 2026-12-30

- `881530ec-e876-49fb-ba12-84b5d3621498`: **INCONCLUSIVE**. METRIC-001 was a substantive, immediately actionable evidence path, but the exact-time owner/conflict snapshot for all alternatives is incomplete; no higher-value executable root is shown to have been skipped.
- `5ae233d4-61a2-4208-9016-8a378771e606`: **COUNTERARGUMENT DOMINATES (provisional)**. METRIC-001 had task-specific activity less than five minutes before this window's model start, while INT-001's final-runtime/source-input decision remained owner-controlled. The exact selection timestamp is UNKNOWN, so the fresh-owner evidence is a counterargument, not proof of the complete candidate set.
- `a8277abb-dc5c-49a1-8c37-0186f765bd8e`: **INCONCLUSIVE**. FIOO-005 and METRIC-001 each have a claim/result attributed to the same Launcher job ID. Their timestamps indicate sequential actions within one model interval, not two separate windows; the conflict prevents a reliable single-decision reconstruction.
- **Counters:** completed task-goal windows inspected = 3/3 requested; confirmed decision points with at least two materially different independently executable candidates = 0/3 required; higher-leverage executable roots demonstrably skipped = 0; verified dependency gates removed = 0; downstream tasks/agents newly actionable = 0. Zero means not evidenced in this sample, not that no future path exists.
- **Initial disposition:** INCONCLUSIVE / PENDING. There is no SUPPORTED SIGNAL. The current owner-controlled INT-001 final-kernel/source-input decision, FIOO-005's PG-Lab-specific runtime/controller evidence, and owner-provided corpus/read prerequisites are material gates. The FIOO host-probe result did not prove Kaggle runtime readiness; the METRIC denominator review did not make downstream calibration/screening READY; the VK-001 scope correction did not remove its reader/positive-post gates.
- Do not change the executor prompt on this evidence. Preserve root-first reasoning and existing ownership/immediate-executability tests. Continue until three separate completed windows supply three genuine multi-executable-candidate decision points; if those exposures do not occur, close H2 as INCONCLUSIVE rather than manufacture them.

### Additional H2 observation — task-goal job 3806

**Window-specific disposition: NO COMPETING EXECUTABLE CANDIDATE.** This is an evaluation observation, not a qualifying two-candidate exposure and not evidence of a selector defect.

- Job `3806b12c-36a2-4161-aaca-31aa7f5dec4f` selected `RKB-EXP-003`; claim Slack `1798633229.523299`, result `1798633422.719049`, correction `1798633446.148199`. The bounded recursive Library metadata/search work is pinned by packet commit `2effe1f80d400b9c55a926c71144b94b66eb1c85` and fetch-back blob `b496f0eded9b4f23022c4034a22df3cf0ae90230`. EXP-003 remains BLOCKED; no qualifying owner corpus was found and no downstream gate opened.
- At the recorded decision, METRIC-001 had a fresh task writer (result `1798632813.686509`; job finished 12:13:48.637Z, under five minutes before job 3806 model start); INT-001 remained DRAFT behind owner kernel/source-input selection while a separate Global Driver graph window was active from `1798632502.233489`; and FIOO sponsor packet ownership was active (START `1798632789.780029`, change START `1798633004.464739`). EXP-001 shared the absent-corpus prerequisite; VK-001 lacked an eligible positive locator and authorized reader. No materially different independent action passed both ownership and immediate-executability gates.
- The Global Driver later completed INT-000 as a comparison/recommendation (claim `1798633322.591329`; registry commit `cd10c88e61c42cf1252f3e09b1312d7cbc231a19`; blob `8529edc57a6fb418ace9a5d14b06f7bbe86aaf70`). Current main still leaves INT-001 DRAFT until the Product Value Owner selects the final kernel and compatible inputs. This later graph update does not alter the earlier decision-time candidate set.
- Cumulative post-H1 completed task-goal windows reviewed: **6**. Qualifying H2 competing-candidate decision points: **0/3**. Verified dependency gates removed by the task-goal windows: **0**; downstream tasks/agents newly actionable: **0**. H2 remains **INCONCLUSIVE / PENDING**; do not patch the executor prompt with Pareto language absent a demonstrated skipped executable root.

**Current evaluation:** PENDING / INCONCLUSIVE. Six completed post-H1 windows have now been reviewed; confirmed qualifying competing-candidate decision points remain 0/3. The latest decision was NO COMPETING EXECUTABLE CANDIDATE. Owner-controlled final runtime/input selection and current task-specific owners remain the strongest counterargument to an instruction-level selection defect; continue until genuine multi-executable-candidate exposures are observed.

---

## Watchlist — not yet systemic issues

| Signal | Why monitor | Do not change until |
|---|---|---|
| Eight-minute recurrence and actual window/queue duration may diverge. | Launcher measures scheduled, delivery, browser action, model start/finish and model-work separately; these must not be conflated. | Per-goal evidence shows that scheduling/queue behavior itself, rather than prompt work, reduces useful throughput. |
| Review Goal can add load to the same Mayak serial browser queue. | Every persistent Goal lane is pinned to desktop/Mayak. A 35-minute reviewer should remain brief and incremental. | There is measured queue displacement or a reproducible decline in task-goal progress attributable to review executions. |
| Registry snapshots and Slack reports may disagree temporarily. | Current main is authoritative for task status; Slack claims/results are evidence of execution and ownership. | There is repeatable stale-read behavior or a clear source-of-truth conflict. |

No additional issue or prompt change is approved by these watchlist signals alone.
