# CURRENT OVERRIDE — 27 December 2026 17:17Z — main-branch registry, active owners and execution continuity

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
- Latest PG Steward + RKB-PG-001 claim: recurring-goal job `c6064d8b-1522-4d80-a7cd-8ae3d3d86fd9`, Slack `[TAKEOVER] PG Steward` + `[TASK CLAIM RKB-PG-001]` ts `1798391452.008129` (17:10:52.008Z). At the complete Slack read through `1798391780.925009` (17:16:20.925Z), it is >5m stale; next arriving eligible goal window must reconcile exact job/worktree and take PG Steward + task takeover if no fresher PG-specific evidence exists. Keep same worktree and preserve all dirty/untracked state. Latest measured TAR.XZ+Base85 projection is 943,152B (`MEASURED_ONLY`); missing runtime member in expected manifest, receipt-SHA comparison and full 252-file round-trip remain unproven.
- `RKB-PG-002` is the separate read-only package-closure investigation, now `READY` again. Previous one-shot attempt: job `b5da17f5-efe8-4a5c-b5ec-5403e387c804`, request `rkb-pg-002-stagec-package-closure-review-20261227`, device `Фрегат`; delivery `sent`, then model execution ended `blocked` at `2026-12-27T17:14:52.164Z`; last successful exact status read reported `execution=blocked`. Chat: [6b31472d-c930-83eb-81d3-74b310b2412c](https://chatgpt.com/c/6b31472d-c930-83eb-81d3-74b310b2412c). The model summary explicitly reports no project files/artifacts or shared state changed; a complete Slack read through `1798391780.925009` (`has_more=false`) found no RKB-PG-002 claim/update. Фрегат was online/runtime-integrity-ok at `17:16:29Z`, but the executor chat lacked DevCoveer project probe, GitHub and Slack tools. This was an executor-context capability failure, not task progress. The failed job/chat are retained as evidence; do not retry the same sent request. A tool-capable recurring-goal window may claim and execute this read-only P1 task itself, or issue a new one-shot only after confirming required capabilities and exact worktree access. It must not displace PG-001 P0.

## Other role evidence

- Global Driver holder: job `544bbeac-0a49-4d16-80fe-43ca46d610e9`, substantive heartbeat ts `1798391780.925009` (17:16:20.925Z).
- FIOO: job `48096d3f-da83-4e62-864d-28cd3481184b` explicitly relinquished the role at Slack ts `1798391563.019579` (17:12:43Z); no new claim appears through the complete read at 17:16:20.925Z. FIOO is unowned; the next eligible window takes it if still relevant after binding Main/PG P0 actions. Source review is complete; runtime ledger analysis remains pending Main v37 terminal outputs.
- FQO remains inactive/subordinate while both Notebook P0s are overdue; no unrelated FQO audit may displace either launch blocker.

## Task execution — no accumulation

The next eligible window must not wait for an owner request to pick up an unowned task. A READY task with no existing Launcher job can be claimed and implemented directly by the current window; one-shot Launcher dispatch is preferred only when a distinct executor can run in parallel. Before dispatch, confirm the receiving ChatGPT context has the packet's required tools and access to the exact primary worktree; a device being online proves only launcher connectivity. Executors repeat that preflight before claiming. For an existing DISPATCHED job, reconcile that exact job and never duplicate; work a disjoint task while delivery is pending. A proven pre-delivery blocked/expired/failed job returns to READY. A sent job whose model ends terminally blocked/failed returns to READY only when its final report confirms no project/worktree/artifact/external changes and the complete task thread has no claim/update; preserve the failed job/chat IDs and never retry that sent request. If partial work or outcome is unknown, keep the reservation until exact worktree/operation reconciliation. IN_PROGRESS with task-specific Slack evidence older than 5m is takeover-eligible after exact external operation/worktree reconciliation. VERIFY means sponsor acceptance now. No READY item should sit through a full 10-minute cycle with capacity available. Do not create speculative packets or let development tasks pile up without an owner/next action.

## Safety and precedence

Both independent 60-minute Notebook clocks remain P0; PG Stage-C failure does not block a safe Main increment. Preserve checkpoint/backlog. VK writes=0; paid inference=0; credentials/ACL changes=0; production PG/Dataset writes=0; no unapproved Dataset mutation; PR merge/deploy=0. OpenCode Web Search disabled; Web Fetch forbidden. Do not repeat uncertain side effects.

---
