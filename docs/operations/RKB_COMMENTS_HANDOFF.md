# CURRENT OVERRIDE — 27 December 2026 17:12Z — canonical main-branch task index and current P0 run state

This file is intentionally a small, current-only startup handoff. The authoritative task list is [IMPLEMENTATION_TASKS.md](IMPLEMENTATION_TASKS.md) in the same repository's default branch `main`. Historical detail belongs in Slack/Worklog/Restore Context, not above this override.

## Canonical storage correction

Repository: `onedayonemasterpiece/rkb-comment`; default branch: `main`.

The task registry and the active packets are now committed at their canonical paths on `main`. Before this correction, they existed only on feature branch `chatgpt/task-first-implementation-flow-20261227`, while the PR was draft/open and based on another branch. GitHub Contents API reads with omitted `ref` therefore returned 404 on `main`. The local `regional-knowledge-base` checkout is a separate implementation/runtime workspace, not a valid fallback for the task index.

**Binding rule:** read and update the registry, active task packet metadata/status and current Handoff on `main`. Do not rely on a PR or feature-branch copy. Source-code changes still belong in the exact task worktree/branch named by each packet.

## Main monitor — v37 is still executing

- Kernel: `zigomaro/rkb-vk-comments-monitor` / 154177798.
- Accepted push: official Kaggle CLI exit 0; push receipt SHA256 `1b422cfee05cb755ecd3568322e70ac25608f82595b0997e8ecd23dcfe676afd`.
- Exact version readback: v37 RUNNING at `2026-12-27T16:36:23.889252Z`; no failure.
- Sole terminal watcher: job `job_3d5d8131d82ac0aeecdd8598`, operation `op_408d7bfd7221be487c68cb5c`.
- Latest evidence: Slack `1798391436.966489`; poll #29 at `2026-12-27T17:09:56.131235Z` still RUNNING, `failure_present=false`. No terminal output/checkpoint yet.
- `RKB-MAIN-001` remains `VERIFY`. Continue the same watcher; do not push/cancel/duplicate. On terminal, verify five outputs, inner receipt, SQLite/checkpoint hashes and integrity, exact numeric attachment locators, sanitizer boundary, backlog/model metrics and VK writes=0.

## PG Lab — overdue, no compliant v15 candidate yet

- Kernel: `zigomaro/rkb-pg-opencode-lab` / 155273942.
- Last known provider run: COMPLETE, `lastRunTime=2026-12-27T10:02:52.760Z`; no accepted changed v15 version QUEUED/RUNNING.
- Prior changed candidate: 1,800,125 bytes vs existing 1,000,000-byte envelope; prior unchanged SaveKernel HTTP400 attempts must not be repeated.
- Solid LZMA payload measured 698,948 bytes; Base85 projection yields full Notebook 1,170,006 bytes, still 170,006 bytes too large. Base85-only correction is disproven.
- Latest failing local probe: `artifacts/probe_pg_v15_envelope.py:73`, source byte total does not reconcile with current source-manifest size sum. Reconcile the existing manifest/bundle producer before another build or encoding experiment.
- Primary worktree to preserve: project `mira-rkb-local-binding-20261206`, `/home/dev/projects/mira-rkb-local-binding-20261206`, branch `chatgpt/rkb-pg-opencode-stage-c-20261227`, last known HEAD `8b8da6965f7f957b0dec6369b99e2e325287499b`. Tracked file `src/regional_knowledge/kaggle_bootstrap.py` is modified; numerous untracked candidate/probe artifacts exist. Last known workspace digest `74792692a71f24a34ce1f4a8678b5a280b80851f4a5dde0a708e5afe4a605263` is stale-risk; re-probe before writing. Preserve all dirty/untracked files.
- Task claim `5de53e8c-7ac3-4883-bf47-6d173720db91` at Slack ts `1798390262.220349`; no later PG implementation update through 17:10:36.966Z, so task liveness requires reconciliation. PG Steward role was explicitly handed back to job `4889e79a-7024-4c00-84b1-ba86d4a2cf4f` at ts `1798390302.570409`; that role evidence is stale too. The next arriving goal window must reconcile exact job/worktree and take over PG role if no fresher PG-specific evidence exists.
- `RKB-PG-002` is the separate read-only package-closure investigation. One-shot job `b5da17f5-efe8-4a5c-b5ec-5403e387c804`, request `rkb-pg-002-stagec-package-closure-review-20261227`, device `Фрегат`; last status `queued`, no chat_id/url. Poll the exact job; do not duplicate.

## Other role evidence

- Global Driver holder: job `544bbeac-0a49-4d16-80fe-43ca46d610e9`, substantive heartbeat ts `1798391436.966489` (17:10:36.966Z).
- FIOO holder: job `48096d3f-da83-4e62-864d-28cd3481184b`, heartbeat ts `1798391409.146599` (17:10:09.146Z); next action is same-run v37 ledger reconciliation only after terminal outputs are available.
- FQO remains inactive/subordinate while both Notebook P0s are overdue; no unrelated FQO audit may displace either launch blocker.

## Safety and precedence

Both independent 60-minute Notebook clocks remain P0; PG Stage-C failure does not block a safe Main increment. Preserve checkpoint/backlog. VK writes=0; paid inference=0; credentials/ACL changes=0; production PG/Dataset writes=0; no unapproved Dataset mutation; PR merge/deploy=0. OpenCode Web Search disabled; Web Fetch forbidden. Do not repeat uncertain side effects.

---
