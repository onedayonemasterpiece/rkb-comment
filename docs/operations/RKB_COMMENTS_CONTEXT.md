# RKB Comments — task-first context pointer

**Canonical home:** GitHub repository `onedayonemasterpiece/rkb-comment`, default branch `main`. The task registry, active packets, lifecycle document and current Handoff must all exist and be updated on `main`; feature branches are not the operational index.

The task registry supplements, and does not replace, the existing collaborative four-role operating model. Each 10-minute window reads the full registry and selects exactly one mode: TASK MODE (advance the highest-priority actionable existing task) OR ROLE REVIEW MODE (only when no task is actionable; examine one least-covered role and decompose justified gaps). Before project action, read the compact active Slack thread C0C8RT9JB2P/root 1798468236.395289 through current replies, then [Window Lifecycle and Execution Reliability](WINDOW_LIFECYCLE_AND_EXECUTION_RELIABILITY.md) and only the first CURRENT OVERRIDE in [RKB_COMMENTS_HANDOFF.md](RKB_COMMENTS_HANDOFF.md). The former root 1798199123.337329 is a historical archive; do not reread it wholesale. In either mode, every window must make a concrete productive advance; a role claim, task list or handoff alone is not progress. All four role holders remain independently governed. Different windows may hold different roles and advance disjoint tasks in parallel; the per-window mode does not lock other windows.

- **Global Driver:** Main monitor/crawler experiment flow, Main Notebook assembly, launch/readback and overall product prioritization.
- **PG Steward:** native PG/pgvector Lab, OpenCode local custom-tool → CLI → SQL → passage/source-ID evidence, then proven Main integration.
- **FIOO:** zero-cost inference cost/runtime/task qualification, fair routing and quota failover.
- **FQO:** recall-first prefilter/triage quality, holdout/replay, denominator-backed exclusions and false-negative prevention.

These are independently rotating result-owner accountabilities, not permanent identities or silos. Preserve their existing liveness, takeover, handoff, focus rotation and review rules. Task sponsorship does not create a fifth role: the relevant role owner remains accountable for the outcome while a delegated executor owns only the exact packet.

The recurring 10-minute goal uses exactly one primary mode per window: TASK MODE (default; advance the highest-priority actionable pre-existing registry task) OR ROLE REVIEW MODE (only when no task is actionable; examine one least-covered role/product slice and decompose every justified gap). Enumerate all nonterminal rows before choosing; do not let dispatched/unknown work disappear from consideration. In either mode the window must deliver one concrete, evidence-backed product action in that same turn—not only a claim, plan, task list, status check or handoff. Launcher remains the supported mechanism to register and dispatch additional child tasks discovered by a role owner.

For parallel implementation, the role sponsor may dispatch a bounded packet through a one-shot Task Launcher job. The registry is the source of truth; Launcher is only the execution transport. Do not create a permanent recurring lane per task or dispatch duplicates. The executor receives the exact packet, while the sponsor remains responsible for integration and acceptance.

- [RKB_COMMENTS_WORKLOG.md](../../RKB_COMMENTS_WORKLOG.md): append-only evidence and decisions.
- [RKB_COMMENTS_HANDOFF.md](RKB_COMMENTS_HANDOFF.md): cross-task current override when the selected packet needs broader context or has become stale.
- [RESTORE_CONTEXT.md](../../RESTORE_CONTEXT.md): historical evidence only; read exact cited sections when necessary.

A window's primary job is still the next verified product result. Tasks make implementation concrete; they do not replace research, collaboration or end-to-end accountability.


## Task execution reliability

A READY task is immediately claimable by the next eligible recurring goal window. One-shot Launcher jobs provide parallelism but are not an approval gate: if no exact job exists and no independent executor can start promptly, the current window claims and executes the task. Existing DISPATCHED jobs must be reconciled, never duplicated; a proven pre-delivery failure/expiry returns the task to READY. IN_PROGRESS claims go stale after 5 minutes without task-specific Slack evidence and are takeover-eligible after exact side-effect/worktree reconciliation. VERIFY requires sponsor acceptance. No actionable READY task should remain unclaimed through a complete 10-minute cycle when capacity exists. See [Window Lifecycle §0b](WINDOW_LIFECYCLE_AND_EXECUTION_RELIABILITY.md) and [AGENTS.md](../../AGENTS.md).
