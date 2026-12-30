# RKB Comments — canonical operational entrypoint

This repository is `onedayonemasterpiece/rkb-comment`; its GitHub default branch is `main`.


## CURRENT OWNER OVERRIDE — 2026-12-30 — task-first execution and productive role windows

The persistent RKB Comments goal runs every 12 minutes. Each window reads the FULL nonterminal task index and chooses exactly one primary mode: TASK MODE (default whenever any pre-existing task is actionable; advance the highest-priority item) OR ROLE REVIEW MODE (only when no task is actionable; review one least-covered role and decompose all justified gaps). Do not mix modes or use role review as a substitute for open-task execution. Every role-owner window must make a concrete product advance in that same turn; role claims, status checks, inventories, plans, Launcher dispatches and handoffs alone do not count.

Keep Task Launcher intact as the supported mechanism for a role owner to register and delegate newly discovered implementation child tasks. Preserve task packets, canonical-main registry updates, atomic dispatch intent/request_id, capability/worktree preflight, exact delivery/claim evidence and sponsor acceptance. This mandatory dispatch applies to newly created child tasks; it must not prevent recurring windows from advancing tasks already present in the registry. Do not add per-task schedules, recurring lanes, queues or registries.

Global Driver's product obligation includes actual Main monitor/crawler Notebook execution: while runnable, obtain a changed, tested Notebook, authorized Kaggle push/run, terminal status, version-qualified outputs and inner metrics/checkpoint at least every 60 minutes. FQO filter work is not accepted on offline holdout or code-only evidence alone: after denominator-backed holdout/false-negative review, require integration and a real Main Kaggle run proving changed candidate decisions; FQO sponsor stays accountable while coordinating Global Driver as the single Main-kernel writer. PG Steward and FIOO similarly require their real Dataset/provider runtime acceptance, not mock-only evidence. Preserve one-writer, read-only DB, no VK writes, controller/cost and all other safety boundaries.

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
2. Before any project action, read canonical active Slack thread `C0C8RT9JB2P`, root `1798468236.395289`, through all replies/cursors until no more messages remain. The former root `1798199123.337329` is a historical archive; do not reread it wholesale. Open only curated historical links from the active root when a specific fact is needed.
3. Read `docs/operations/WINDOW_LIFECYCLE_AND_EXECUTION_RELIABILITY.md` from `main`, then only the first CURRENT OVERRIDE in `docs/operations/RKB_COMMENTS_HANDOFF.md`.
4. Check Global Driver, PG Steward, FIOO and FQO independently. Reconcile task ownership, exact external job/operation, and the task's primary worktree/branch/HEAD/digest. Numeric Slack message ts is the UTC source for five-minute liveness.
5. Keep the four-role model intact. A task executor is not automatically a role holder; the role sponsor remains accountable for integration and acceptance. If no task is ready, continue whole-product research and evidence-backed no-change work.

## Where work belongs

- **Task index and task packets:** `rkb-comment` / GitHub `main` only.
- **Current cross-task override:** `rkb-comment` / `main` / `docs/operations/RKB_COMMENTS_HANDOFF.md`.
- **Live role ownership and evidence:** the canonical Slack thread above.
- **Append-only detailed evidence:** `rkb-comment/RKB_COMMENTS_WORKLOG.md` on GitHub `main`, linked by task/lifecycle records.
- **RKB Comments implementation source:** `onedayonemasterpiece/rkb-comment` is the authoritative code repository. The canonical local checkout is `/home/dev/projects/rkb-comment`; every RKB Comments implementation worktree must be a Git worktree of this repository, based on its exact `main` or named feature branch. Keep a clean `main` checkout for integration and use separate worktrees only for genuinely parallel branch work.
- **Upstream RKB dependency:** `onedayonemasterpiece/regional-knowledge-base` is a separate upstream product. Reuse its existing data, read-only Dataset/PostgreSQL interfaces, search algorithms and shared CLI contracts. Do not add RKB Comments crawler/monitor, Notebook, triage, provider adapters, tests, operational packets or other product-specific code to that repository. Any genuinely reusable upstream RKB change requires its own independently scoped RKB task and explicit owner authorization; it must not be used as a host for RKB Comments implementation.
- **Feature branches / PRs:** source code, tests and proposals only. Never make a feature branch the sole home of the live task index.

## HARD PROJECT BOUNDARY — RKB Comments is its own project

RKB Comments is an independent product. Its only canonical implementation repository is `onedayonemasterpiece/rkb-comment`; its canonical DevCoveer project and working root are `rkb-comment` and `/home/dev/projects/rkb-comment`.

For **every** RKB Comments operation through a DevCoveer tool that accepts a project selector — including project/source inspection, host/runtime inspection, direct operations, task start/continuation, tests/builds/Git actions and Kaggle CLI — pass the exact selector `project="rkb-comment"`. Never inherit a default or infer the project from a similar name, a historical task, a Dataset owner, or a library being reused. For every `kaggle_cli` call use `project="rkb-comment"`; check the returned `project` and `cwd` are exactly `rkb-comment` and `/home/dev/projects/rkb-comment` before relying on its result.

`onedayonemasterpiece/regional-knowledge-base` and `/home/dev/projects/regional-knowledge-base` are a separate upstream project, **not** the RKB Comments workspace, parent project, default checkout, worktree base, execution cwd, or destination for comments source, Notebook, adapters, tests, operational packets, logs or generated artifacts. A matching substring in the product names does not create repository ownership. The only shared input explicitly in scope is the published Kaggle Dataset/database; selected algorithms or design decisions may be reused only as documented dependencies/ideas, without moving RKB Comments execution or product files into the upstream project.

If a task genuinely requires a read-only fact from the upstream repository, treat it as a separately scoped upstream read, state why it is necessary, and return to `rkb-comment` for all RKB Comments changes and execution. This narrow exception does not authorize an upstream project selector for routine RKB Comments work. If a DevCoveer operation cannot target `rkb-comment`, stop at that exact capability boundary and report it; **never fall back to `regional-knowledge-base`**.

The verified route is `kaggle_cli(project="rkb-comment")` → `cwd=/home/dev/projects/rkb-comment` → authenticated Kaggle profile `zigomaro`. Both existing RKB Comments kernels were successfully status-read through this route on 2026-12-29.

## Delivery safeguards

For task-index, task-packet, handoff, Worklog and agent-entrypoint records that MUST live on `main`, use the GitHub Contents API `update_file` with the current file SHA, then fetch and guarded-fast-forward the local `main`. A local Direct Ops `git_commit_push` attempt on this repository's `main` was rejected as `branch_denied` (operation `op_0ca1248cbc5a2f87d387d503`); do not repeat that operation on `main` or create a feature-branch-only registry as a workaround.

A task status, Launcher delivery, ChatGPT execution state, Slack role ownership and external Kaggle run are separate lifecycles. Record exact request/job/chat IDs and direct ChatGPT URLs when available. `DISPATCHED` remains unresolved until exact delivery is confirmed; do not duplicate uncertain requests. Never report a queued job as a started ChatGPT conversation.

Before code changes or executor prompts, read and obey the Devserver simplicity skill:
https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md

Preserve dirty/untracked worktrees and exact checkpoints. VK writes=0, paid inference=0, no credentials/ACL changes, no production PG writes, no unapproved Dataset mutation, no PR merge/deploy. OpenCode Web Search disabled; Web Fetch forbidden.


## Problem memory and duplicate prevention

Before opening a new analysis or task, search the open tasks and the permanent resolved-problem index in `IMPLEMENTATION_TASKS.md` by Problem Key, normalized problem statement, component, symptoms and error signature. Read the closest packet's conclusion and evidence. Continue/update/reopen the same Problem Key or create a linked follow-up when it is the same underlying issue; assign a new key only for a materially different root cause, outcome or scope. Every new packet records its stable Problem Key, normalized statement and recognition clues. Keep terminal rows in the resolved index permanently; put full chronology/evidence in the packet and Worklog.

Use `INVESTIGATION` packets for substantial multi-step analysis: question, bounded scope, hypotheses/evidence, distinguishing tests, report/decision deliverable and closure criteria. One investigation may yield several linked implementation tasks. `DONE` means the question was answered and warranted follow-ups registered; `NO_CHANGE` means evidence proves no implementation is warranted.

## Mandatory research-to-task closeout

Every material finding that identifies a supported product/code/runtime improvement must be dispositioned in the same recurring-goal window; do not leave it as a Slack-only finding or proposal. Check for an existing packet covering the same outcome first and update it rather than duplicating it. Otherwise, continue analysis until actionable, then add a complete implementation packet and `READY` row to canonical `rkb-comment/main`. In that same window, the creating analyst MUST launch one task-specific one-shot executor through `chatgpt_start` for every new implementation task (`NOTEBOOK_CODE`, `SUPPORTING_CODE`, `RUNTIME_DELIVERY`); this is mandatory, not optional parallelization. The packet states required executor capabilities, exact target/write scope, baseline pins, test and acceptance. Record idempotent `request_id` and returned `job_id`; set `DISPATCHED` and add delivery, `chat_id` and direct `chat_url` when available. The creator must not substitute self-execution or a persistent-goal-window claim for dispatch. If no separate executor passes tool/worktree preflight or Launcher delivery cannot start, set `BLOCKED` with exact reason/next action; never imply execution started. Existing `DISPATCHED`/`IN_PROGRESS` tasks keep their owner and are not duplicated. Each independent implementation task gets its own job; bundle only tightly coupled changes with one acceptance. A Slack proposal/`CHANGE START` is not registration or dispatch. For genuine uncertainty, create a bounded `INVESTIGATION` with falsifiable question, distinguishing test and closure condition; analysis-only investigation may continue in a recurring window. Every implementation child gets its own one-shot dispatch. For proven no-change, record evidence-backed `NO_CHANGE`. No speculative tickets or forced code edits.

## Task execution and anti-accumulation rule

A READY implementation task without an exact existing Launcher job must receive a task-specific one-shot dispatch through `chatgpt_start` from the eligible window; it is not a self-execution option. Dispatch is mandatory. Before sending, confirm the receiving ChatGPT context has required tools and exact target-worktree access; device-online status alone is not proof. Every implementation packet lists required capabilities, and the executor repeats preflight before claiming. Record exact `request_id`, `job_id` and delivery state; keep `DISPATCHED` until delivery/start/claim evidence supports transition. If no executor passes preflight or delivery cannot start, set `BLOCKED` with exact reason/next action; do not self-execute as substitute. Analysis-only `INVESTIGATION` and sponsor acceptance/review can continue in recurring windows. Existing `DISPATCHED`/`IN_PROGRESS` work continues without duplicate jobs.
- If a task is already DISPATCHED, reconcile only its exact job. Never create a duplicate while queued, claimed, sent, uncertain or needs_review. While delivery is pending, use the window on a different disjoint open task. After exact pre-delivery `blocked/expired/failed` proof, return the task to READY. After `sent`, require the exact chat/model-start state and a task-specific Slack claim; do not infer ownership from delivery alone. A delivered chat that reaches terminal `model_status=blocked/failed` may be released to READY only when its exact final report confirms no project/worktree/artifact/external changes and the complete task thread has no claim/update. Preserve that attempt's job/chat IDs and never retry its same sent request. If partial work or outcome is unknown, keep the reservation until a tool-capable successor reconciles the exact worktree and external operations.
- IN_PROGRESS ownership is live only with task-specific evidence-bearing Slack activity no older than 5 minutes. A stale claim permits takeover after reconciling the exact external side effect, same worktree and dirty state. Launcher/model status alone does not renew task ownership.
- VERIFY is actionable work: the sponsor performs the packet's exact acceptance/readback. It must not be used as a parking state after implementation.
- Each window must make a concrete disposition of the highest-priority actionable open task: execute, dispatch to a distinct executor, continue a live exact job, take over stale work, perform acceptance, or record the precise external blocker and advance a disjoint task. Status-only inspection is never a disposition.
- A READY task must not remain unclaimed through a full subsequent 12-minute goal cycle when an eligible executor or current-window capacity exists. If it cannot advance, write the exact reason and next executable action to the registry/Handoff. Do not grow a speculative backlog: create a task only when its scope, owner sponsor, next action, test and acceptance are concrete.

The role model is unchanged: task claim is not role claim; the role sponsor remains accountable for integration and acceptance. The recurring goal continues whole-product research and may record evidence-backed NO_CHANGE, but concrete development tasks must be executed or explicitly blocked—not merely accumulated in Markdown.
