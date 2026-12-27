# RKB Comments — task-first context pointer

Every recurring window starts with [IMPLEMENTATION_TASKS.md](IMPLEMENTATION_TASKS.md), then reads only the selected self-contained task packet. Do not read the full Slack thread, Worklog, Handoff or Restore Context before selecting the task.

- Task register: current open tasks, priorities, statuses and packet links.
- Task packet: implementation decision, exact target/worktree, evidence, next action, tests, safety boundaries and acceptance criteria.
- Slack thread: targeted live claim/owner replies and coordination.
- [RKB_COMMENTS_WORKLOG.md](RKB_COMMENTS_WORKLOG.md): append-only evidence and decisions.
- [RKB_COMMENTS_HANDOFF.md](RKB_COMMENTS_HANDOFF.md): cross-task current override when the selected packet explicitly needs broader context or has become stale.
- [RESTORE_CONTEXT.md](../../RESTORE_CONTEXT.md): historical evidence only; read exact cited sections when necessary.

A window's primary job is to execute the selected packet through its acceptance criteria, not to rebuild the whole project narrative.
