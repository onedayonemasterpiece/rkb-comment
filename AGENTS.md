# RKB Comments — canonical operational entrypoint

This repository is `onedayonemasterpiece/rkb-comment`; its GitHub default branch is `main`.

## Canonical task-index location

The single authoritative task index is:

- Repository: `onedayonemasterpiece/rkb-comment`
- Branch: `main` (default branch; omit `ref` when reading through GitHub Contents API)
- Path: `docs/operations/IMPLEMENTATION_TASKS.md`
- Browser URL: https://github.com/onedayonemasterpiece/rkb-comment/blob/main/docs/operations/IMPLEMENTATION_TASKS.md

All active task packets and required startup documents are also kept at their canonical paths on `main`. Task/status/dispatch/acceptance changes MUST be committed to `main`, not only to a feature branch or a draft PR. The static task registry on `main` is the current index; feature-branch copies and PR snapshots are non-authoritative and may be stale.

If the task index read returns 404:
1. Retry this exact repository + path with the default branch (omit the ref; do not guess a branch).
2. Open the exact browser URL above.
3. If both fail, report the exact access error and stop task discovery. Do not search another checkout or substitute another document.

Do NOT look for the task registry in the local `regional-knowledge-base` project. That checkout is a separate runtime/source workspace used for Main/PG Notebook work; it is not the task-index repository. The task registry lives in `rkb-comment` on GitHub `main`.

## Mandatory window startup

1. Read `docs/operations/IMPLEMENTATION_TASKS.md` from `main`, then read the selected packet from the same `main` path. Treat both as read-only routing context; this alone does not authorize a claim or side effect.
2. Before any project action, fully paginate canonical Slack thread `C0C8RT9JB2P`, root `1798199123.337329`, through all cursors until no more messages remain.
3. Read `docs/operations/WINDOW_LIFECYCLE_AND_EXECUTION_RELIABILITY.md` from `main`, then only the first CURRENT OVERRIDE in `docs/operations/RKB_COMMENTS_HANDOFF.md`.
4. Check Global Driver, PG Steward, FIOO and FQO independently. Reconcile task ownership, exact external job/operation, and the task's primary worktree/branch/HEAD/digest. Numeric Slack message ts is the UTC source for five-minute liveness.
5. Keep the four-role model intact. A task executor is not automatically a role holder; the role sponsor remains accountable for integration and acceptance. If no task is ready, continue whole-product research and evidence-backed no-change work.

## Where work belongs

- **Task index and task packets:** `rkb-comment` / GitHub `main` only.
- **Current cross-task override:** `rkb-comment` / `main` / `docs/operations/RKB_COMMENTS_HANDOFF.md`.
- **Live role ownership and evidence:** the canonical Slack thread above.
- **Append-only detailed evidence:** root `RKB_COMMENTS_WORKLOG.md` in the project source repository, linked by the task/lifecycle records.
- **Implementation source:** the exact primary DevCoveer worktree named in the task packet. Do not assume it is the `rkb-comment` repository or the task-index checkout.
- **Feature branches / PRs:** source code, tests and proposals only. Never make a feature branch the sole home of the live task index.

## Delivery safeguards

A task status, Launcher delivery, ChatGPT execution state, Slack role ownership and external Kaggle run are separate lifecycles. Record exact request/job/chat IDs and direct ChatGPT URLs when available. `DISPATCHED` remains unresolved until exact delivery is confirmed; do not duplicate uncertain requests. Never report a queued job as a started ChatGPT conversation.

Before code changes or executor prompts, read and obey the Devserver simplicity skill:
https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md

Preserve dirty/untracked worktrees and exact checkpoints. VK writes=0, paid inference=0, no credentials/ACL changes, no production PG writes, no unapproved Dataset mutation, no PR merge/deploy. OpenCode Web Search disabled; Web Fetch forbidden.
