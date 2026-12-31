# RKB-FIOO-012 — Integrate accepted structured GenerateContent provider-client source into events-bot-new main

**Task ID:** `RKB-FIOO-012`  
**Problem Key:** `inference.googleai.generate-content.structured-result.provider-client.mainline-integration`  
**Task type:** `SUPPORTING_CODE`  
**Priority:** P0  
**Status:** `READY` — the accepted source and tests already exist; the exact remaining action is a bounded integration of the existing provider-client PR into its canonical default branch.  
**Role sponsor:** FIOO  
**Canonical task registry:** `onedayonemasterpiece/rkb-comment`, default `main`, `docs/operations/IMPLEMENTATION_TASKS.md`.  
**Execution target:** `onedayonemasterpiece/events-bot-new`, default `main`, existing PR #1168 only.

## User-visible outcome

The existing structured Gemini/Gemma GenerateContent result API and opaque candidate-Content preservation accepted by FIOO-002/FIOO-004 become part of `events-bot-new/main`. The two independent Main runtime callers, FIOO-010 (standard Gemini) and FIOO-011 (hosted Gemma), can consume the same canonical client implementation without duplicating or separately rebasing the provider PR.

## Exact observed gap and evidence

- FIOO-002 is DONE. Its accepted endpoint is `events-bot-new` PR #1168, head `031f01209aec17aece040649bc975f844946e3bb`; focused exact-head `pytest -q tests/test_google_ai_client.py`: **88 passed**, exit 0, DevCoveer operation `op_2aa0c22222e7ba611aefa414`. The PR adds the backward-compatible structured GenerateContent result with ordered function-call metadata and UsageInfo.
- FIOO-004 is DONE. Its accepted endpoint within the same PR is `f4b3da1c322fa6e5e734f3986b7922263bcc31cd`; focused exact-head suite: **87 passed**, exit 0, operation `op_f6b0f47297c48c6d73bfe567`. The original provider-native first-candidate Content is preserved by identity and excluded from repr/logging.
- At selection, PR #1168 was OPEN, non-draft and UNMERGED; head `031f01209aec17aece040649bc975f844946e3bb` is NOT assumed: refresh the exact PR head before any action. The verified exact head from the immediately preceding canonical read is `031f01209aec17aece040649bc975f844946e3bb`; old PR base `cb37b77d72b7c6f6d935bf9b63dfa0e515362c04); events-bot current main `ca3694153d90f9f21c2f44532c11d0b0d0c9302e). Compare showed 13 commits ahead / 3 behind. Refresh all refs; these are checkpoints, not permission to overwrite a moved head.
- PR #1168 changes exactly four paths: `google_ai/client.py`, `tests/test_google_ai_client.py`, `docs/features/llm-gateway/README.md`, `CHANGELOG.md`. The main-side three-commit delta changes six paths; the only overlap is `CHANGELOG.md`. Keep both independent `[Unreleased]` entries and every current-main entry. The other three PR paths do not overlap the current-main delta.
- Current-main comparison at selection showed exactly six files: `CHANGELOG.md`, `deploy/runcoveer/README.md`, `deploy/runcoveer/compose.yaml`, `docs/features/vk-publishing/README.md`, `social_metrics_batch.py`, `tests/test_social_metrics_batch.py`. Preserve them all; do not revert or rewrite these paths.
- The GitHub branch object for events-bot `main` reported `protected=false`, with no required status checks/contexts. The existing `.github/workflows/ci.yaml` is active. Combined status on the then-current PR head and main returned empty arrays and the PR-head pull_request workflow lookup returned no runs; do not infer a green check from an empty result.
- The existing provider-path audit reports 18 unapproved findings in two unchanged notebook files (`kaggle/GuideExcursionsMonitor/guide_excursions_monitor.ipynb` and `kaggle/TelegramMonitor/telegram_monitor.ipynb`). Exact base/head notebook blobs and the audit script were byte-identical in the accepted FIOO evidence. The focused client suite passed independently at the accepted PR head. Preserve this distinction: repository-wide audit is RED; the accepted client change introduced zero findings in its four-file scope.

## Root cause and technical decision

The provider-client source contracts were implemented and accepted as separate supporting-code tasks, but their shared PR #1168 remains outside its owning repository's canonical `main`. Both P0 consumer packets currently describe integrating that same PR, creating duplicated integration responsibility and the risk of two independent rebases/merges. One narrowly scoped prerequisite now owns this single shared source integration. FIOO-010 and FIOO-011 continue to own their respective Main runtime caller outcomes; they consume the result of this task and must not integrate PR #1168 again.

This is not a new client or feature. Preserve the exact accepted source blobs. The only known merge collision is a distinct `[Unreleased]` line in `CHANGELOG.md`; integrate both lines without dropping any intervening current-main content.

## Dependencies and ownership

**Dependencies:** `RKB-FIOO-002` (DONE, structured GenerateContent results); `RKB-FIOO-004` (DONE, candidate Content identity).  
**Consumers:** `RKB-FIOO-010` and `RKB-FIOO-011`; both remain DRAFT until their own Main/runtime prerequisites are met.  
**Exclusive scope:** existing `events-bot-new` PR #1168 and its four allowed paths. Do not enter the RKB Comments Main Notebook, Main kernel 154177798, PG Lab, or any unrelated events-bot task-owned PR.  
**Current ownership check:** FIOO-002/004 are terminal DONE; no fresh task-specific FIOO-012 claim/writer existed when selected. OPS-002's global branch/workspace reconciliation is separate and its blocked Source Handoff operation is not this task's prerequisite. MAIN-009 has a different active child and exclusive Main Notebook scope; this task performs no Main writes. RKB PR #8 is the separate FIOO-003 native-handler source path and is not modified here.

## Required execution

1. Refresh `events-bot-new/main`, PR #1168 metadata/head/base, changed paths, commit tree and all four PR blobs. Confirm no task-specific writer appeared and the provider source/test blobs still match the accepted FIOO-002/004 artifacts. Never use the dirty local `events-bot-new` checkout, any existing worktree, Source Handoff, or stale branch ref.
2. Integrate the current `main` into the existing PR branch without force-push or history loss. Preferred exact-ref route: create a merge commit whose first parent is the refreshed PR head and second parent is the refreshed `main` head; use a tree based on current `main` and add only the three non-overlapping PR blobs plus a `CHANGELOG.md` that preserves both complete `[Unreleased]` histories. Update only the existing PR branch with an expected-head compare-and-swap. If refs move, inspect them and reconstruct from the new exact heads; never retry a rejected expected-head update blindly.
3. Read back the candidate tree, parents, compare and exact four source/test/docs blobs. The candidate must preserve the six current-main-side paths and contain exactly the expected four PR paths in addition; no unrelated file changes. Confirm the original production/test changes are byte-for-byte the accepted FIOO-002/004 blobs.
4. Allow the existing PR #1168 pull_request CI workflow to run for the refreshed candidate. Inspect its actual run/job/step evidence. The repository-wide provider audit may still fail on the two known unchanged notebooks; compare the exact audit script/notebook blobs and findings against the known baseline. Do not call the audit green or attribute inherited findings to this PR. The focused provider-client test must run independently on the exact candidate tree and pass. If any new audit finding, focused test failure, unexpected changed path, or unexplained CI failure appears, do not merge; diagnose the new failure within this same task and preserve the branch.
5. If the exact candidate is accepted, merge existing PR #1168 into canonical `events-bot-new/main` with the exact current PR head as the expected-head guard. Do not open a second PR, cherry-pick a stale head, force-push, deploy, or ask for routine engineering approval.
6. Fetch the resulting default `main` commit and tree. Verify the merge commit, all four exact source/test/docs/changelog blobs, the retained current-main changes, and the final relevant test evidence. Record the merge SHA and exact changed paths in this task packet/registry and hand off only that accepted provider-client baseline to FIOO-010/011.

## Distinguishing test and acceptance

**Distinguishing regression:** `pytest -q tests/test_google_ai_client.py` on the exact integrated candidate tree. It must retain the preferred-SDK tool-only structured function-call result and UsageInfo, original candidate Content by object identity without repr/log exposure, and the legacy two-item `(text, UsageInfo)` API contract. The existing exact PR-head receipt is 88 passed; run it again against the merged candidate, or prove that the tested candidate tree SHA is exactly the merged-main tree SHA.

Acceptance requires:
- PR #1168 is merged into `events-bot-new/main`; record the exact merge commit SHA and parent refs.
- The four provider PR file blobs preserve the accepted source and test changes. `CHANGELOG.md` contains both the new provider-client `[Unreleased]` entry and all current-main entries.
- The distinguishing focused suite passes on the exact integrated tree; no source-code addition is made by this integration task (new production LOC **0**).
- CI/audit status is recorded truthfully. The known 18 unrelated unchanged-notebook findings may remain RED, but there must be no new finding attributable to the integrated PR and no unexplained focused-suite failure.
- The downstream FIOO-010/011 packets and registry use this task as the sole integration owner for the shared FIOO-002/004 provider-client source. No live provider request, secret access, controller change or Main same-turn claim is implied.

## Devserver simplicity and mandatory self-check

Read and obey: https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md

Who notices/how often: every Main Gemini or Gemma RKB function-call turn needs the shared structured provider result and original candidate Content; both separate P0 callers need the same canonical source.

Observed failure/evidence: FIOO-002/004 are accepted with exact-head focused tests, but their sole provider PR is still unmerged and behind current events-bot `main`; two independent caller packets otherwise carry overlapping integration instructions. One exact file overlap is `CHANGELOG.md`.

Root cause: accepted shared client source has not yet been integrated into the provider repository's current default branch. This is an ownership/integration gap, not a missing client mechanism.

Production-line budget for this task: **0 additional production LOC**. Do not edit `google_ai/client.py` or tests to improve/extend the accepted implementation. The one distinguishing test is the focused suite above.

| added element | concrete failure it handles (observed) | existing mechanism checked and why it is not enough | kept / deleted |
|---|---|---|---|
| One guarded merge commit from the existing PR head plus current main | PR #1168 is three commits behind current main and is reported non-mergeable; its one overlapping file has distinct new Unreleased entries | Existing PR branch/Contents API does not move the old base forward; the existing Git Data API plus expected-head ref update can integrate without local checkout or force-push | Keep one merge commit; no new branch, PR, queue or worktree |
| Preserve both changelog entries while composing the current tree | The main-side and provider-side changes both modify `CHANGELOG.md` | Git merge cannot decide the product ordering/content of two independent Unreleased bullets; an explicit tree read/write is required for this one known conflict | Keep both complete entries; delete nothing else |

Before completion, report in the RESULT/PR description: net production LOC (0), what was deliberately not added, what was deleted (nothing), and how the user sees the result live (canonical merged source is available to the two downstream Main callers; actual live Gemini/Gemma same-turn results remain separate runtime acceptance).

## Explicit non-goals and safety

- No new feature, provider client, function-call parser, adapter, CLI, controller, transport, MCP/HTTP/socket bridge, state, flag, mode, retry, polling loop, timer, watchdog, queue, limiter, recovery path or fallback.
- No live Gemini/Gemma request, model catalogue probe, provider spend, secret/env inspection, raw credential, direct-key path or shared-controller bypass.
- No Kaggle/Notebook/kernel/Dataset/PostgreSQL/SQL/DB/VK operation or write.
- No changes to PR #8, #11, #12, the RKB Comments repository source code, other provider consumers, the two audit notebooks, audit script, deployment manifests or production deployment.
- No dirty local checkout, cleanup/reset/switch, existing worktree adoption, Source Handoff reuse/staging, new branch, second PR, force-push or branch deletion.
- Do not merge if the exact focused test fails, new audit findings appear, unexpected paths change, or the branch/ref ownership gate is no longer clear. Preserve the exact blocker and return to READY only after a concrete fix is available; no owner decision is expected for ordinary merge engineering.

## Dispatch and history

- Parent task-selector Launcher job: `73462638-66df-422b-b423-9774b88a54e5`.
- Parent task claim in active Slack thread `C0C8RT9JB2P` / root `1798653918.246599`: `1798712722.328059`.
- Unique child request_id reserved by the canonical registry: `rkb-fioo012-provider-client-integration-mayak-20261231-window7346-01`.
- Child job_id, delivery/model-start, child task claim, branch update, workflow IDs, merge SHA and final tests are appended here only after exact readback.
- No provider/runtime operation has been started by this task-selector window.


### One-shot dispatch — 2026-12-31

- Parent task-selector Launcher job: `73462638-66df-422b-b423-9774b88a54e5`.
- Unique request_id: `rkb-fioo012-provider-client-integration-mayak-20261231-window7346-01`.
- Child Launcher job_id: `c8ac7480-64ed-49a6-9dde-cb87b7a3a017`.
- Initial `chatgpt_start` receipt: `status=queued`, `execution=not_started`, `chat_id=null`, created `2026-12-31T10:28:51.788Z`, device desktop / Маяк.
- No child task-specific Slack claim or model-start receipt is established by this initial return. Keep lifecycle `DISPATCHED`; do not mark `IN_PROGRESS` until model delivery/start and the child posts `[TASK CLAIM RKB-FIOO-012]` in the active root.
- Do not resend while this exact job is queued/claimed/sent/active. The task scope remains limited to existing events-bot-new PR #1168 and its four paths.


### Single launcher status read — 2026-12-31

- Exact child status read for `c8ac7480-64ed-49a6-9dde-cb87b7a3a017` after initial QUEUED return: `status=claimed`, `local_batch=true`, `execution=not_started`, `chat_id=null`, `claimed_at=2026-12-31T10:29:40.813Z`.
- Launcher states the task is preloaded into Chrome's durable local queue and may wait behind the current browser action; this is not delivery/model-start confirmation. The local copy remains valid for up to 3 days from the later of claim and schedule.
- Active Slack root read after this status lookup contains no child `[TASK CLAIM RKB-FIOO-012]`. Therefore keep task `DISPATCHED`, do not mark `IN_PROGRESS`, do not resend/duplicate, and do not poll this job again in this window.
