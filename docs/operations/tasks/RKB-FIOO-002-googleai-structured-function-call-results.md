# RKB-FIOO-002 — Preserve Gemini/Gemma GenerateContent function-call results

**Task ID:** `RKB-FIOO-002`  
**Problem Key:** `inference.googleai.generate-content-function-call-preservation`  
**Parent:** `RKB-FIOO-001` (`inference.gemini-gemma-shared-controller-rkb-tool`)  
**Task type:** `SUPPORTING_CODE`  
**Priority:** P0 (unblocks model-originated function calls required by the shared RKB path)  
**Status:** DONE  
**Role sponsor:** FIOO (rotating inference result owner)  
**Canonical task source:** `onedayonemasterpiece/rkb-comment`, default branch `main`.


## CURRENT OWNER CORRECTION — RKB runtime/reference boundary

This DONE task records a generic structured Google GenerateContent client implementation in the separate sibling application `onedayonemasterpiece/events-bot-new`. It is retained as a read-only API/design reference for RKB. Its PR, source files and test results are **not** RKB Comments code delivery, and this packet does not establish that the module is importable or installed in RKB Main. Do not select, dispatch, modify or merge the sibling repository from an RKB task. RKB downstream consumers must prove the exact package/import path in the RKB-owned Main runtime; absent that proof, create and test the smallest RKB-owned prerequisite in `onedayonemasterpiece/rkb-comment`.
## OWNER CORRECTION — 2026-12-29 — exact-SHA GitHub branch is the execution path; local worktree is not a blocker

The prior `BLOCKED` disposition was too broad. It accurately records that DevCoveer's `managed_worktree(create)` inherits the dirty canonical checkout's branch/HEAD and that the Source Handoff path was rejected by `managed_worktree(adopt)`; those facts describe limitations of those two local helper routes only. They do **not** prevent this change.

A supported isolated path has now been verified:
1. GitHub can create a named branch directly from an exact commit SHA using the repository branch API.
2. GitHub Contents API can commit each allowed file update to that named branch. Update files sequentially using the latest returned content SHA; do not make concurrent writes to the same path.
3. Opening a pull request to `main` triggers the repository's existing `.github/workflows/ci.yaml` (`pull_request: branches: [main]`). Its `python-ci` job runs `scripts/inspect/audit_google_ai_provider_paths.py --root .` and `pytest -q tests/test_google_ai_client.py` (plus existing limiter/audit regressions). The workflow was read at blob `4858e669b72f36714b351871543130ee7f50d22f`.
4. The verified upstream baseline at this correction was `origin/main=b4730f870f83738fe6d0d1d2ce00df1d21b52855`. The executor must refresh the default-branch SHA immediately before creating its branch and record the actual base in the result; use that exact SHA. No local worktree is required.

Executor workflow:
- Create branch `fix/rkb-fioo002-google-function-call-20261229` from the exact current `events-bot-new/main` commit SHA (use a unique suffix only if that branch already exists).
- Update only the four allowed paths below through GitHub Contents API. Each successful update returns the new blob SHA; fetch/use the current SHA before each sequential update.
- Open an unmerged PR to `main`; confirm the expected `python-ci` workflow ran for its head SHA and record workflow/run ID and exact job conclusion. Do not merge or deploy.
- If GitHub branch/file write or PR-triggered CI actually fails, report that exact failure and stage; do not fall back to a dirty checkout or reintroduce the old local-worktree gate.

This owner correction supersedes the local-managed-worktree prerequisite above and every historical packet instruction that treated that helper limitation as a task-wide blocker. Preserve all prior job/worktree/source-handoff errors below as attempt-level history; do not erase or reinterpret them. The task is now READY for the existing Problem Key.

## Person-level outcome and observed defect

Gemini 3.5 Flash-Lite and hosted Gemma 4 can issue function calls, but the existing shared Google GenerateContent client does not expose those calls to its caller. The person waiting for RKB is the operator/reader requesting historical knowledge: a model must be able to call the one shared RKB CLI and receive actual passage/source evidence in that same model turn, rather than fail on an empty text response.

Concrete root component: `onedayonemasterpiece/events-bot-new/google_ai/client.py`, `GoogleAIClient.generate_content_async` and its text-only response extraction. It sends `generation_config` to the Google SDK (so a tool declaration can reach the provider), but the response extractor collects only text parts and does not preserve `response.function_calls` / function-call parts. A tool-only response therefore cannot be represented by the public `(response_text, UsageInfo)` result; current handling reaches the empty/non-success response error path instead of returning a callable function request. The exact call shape must be established from the existing SDK public response API and a fake response fixture, not guessed.

Baseline evidence on current `origin/main`:
- Repository HEAD: `b4730f870f83738fe6d0d1d2ce00df1d21b52855`.
- `google_ai/client.py` blob: `93307d8ccc74fb278dc65f4bb7b862590fb2f156`.
- `tests/test_google_ai_client.py` blob: `3dd19e492dbd778b3727ad2e3b807a6606de6bcd` (2,286 lines; existing fake SDK/provider/Supabase seams; no function-call regression found).
- `docs/features/llm-gateway/README.md` blob: `d0f5a7b920c82fbe4e8d8879c8073404045d065c`.
- `CHANGELOG.md` blob: `a97736ff24fd5b0eabff90f1e6d65d5d2b7d667c`.
- `AGENTS.md` blob: `0ad43b4b5e7c89f73401d1551edc2ac17677acbd`.
- Skill `devserver-simplicity/SKILL.md` blob: `dbc6271eecf2ba12a261bdcf6f009424cc432412`.

## Minimal scope

Target repository: `onedayonemasterpiece/events-bot-new`. Use an isolated **GitHub remote branch created from the exact fresh `origin/main` commit SHA**, then apply the four allowed file updates to that branch through the GitHub Contents API and open an unmerged PR to `main`. This avoids every local checkout/worktree and must not touch, clean, switch, reset, reuse or delete the dirty canonical checkout, any existing managed worktree, or any Source Handoff. Do not require a local DevCoveer managed worktree for this task.

Allowed write paths only:
- `google_ai/client.py`
- `tests/test_google_ai_client.py`
- `docs/features/llm-gateway/README.md`
- `CHANGELOG.md` (`[Unreleased]`)

Design outcome: expose a small typed/structured GenerateContent result API (new sibling method or equally backward-compatible seam) that preserves provider function-call items — at least the provider-supplied function name and arguments, and the provider call ID when present — together with ordinary text and `UsageInfo`. Preserve call ordering and multiple calls. Do not expose hidden thought parts. Keep the existing `generate_content_async` public signature and `(text, UsageInfo)` behavior unchanged for every existing caller; do not silently reinterpret its legacy contract. No function is executed in this task: the RKB adapter/tool loop is a later linked step.

Keep every real request on the current ordinary Google request-ledger lifecycle, unchanged: `google_ai_reserve` → `google_ai_mark_sent` → provider → `google_ai_finalize`. Reuse the current `GoogleAIClient`/SDK call seam. The current model normalization and per-provider accounting are not part of this change.

## Required discriminating test

Add one focused fake-provider regression using the existing `_FakeGenAI` / `_FakeSupabase` / `_call_provider` test seams (inspect their current definitions before use): a mocked SDK response has no user-visible text and contains one provider function-call part with a known name, arguments and ID (where the SDK fixture supports ID), plus usage metadata. The new structured API must return the function call and usage in order without raising the current empty-text error. Also verify the legacy text-only method remains backward compatible with its existing tuple result. The test must not execute the function or make a network request. Use only a dummy test credential through existing mocks; never inspect or print any real env value.

Run, and report exact outcomes:
1. Offline provider-path audit before edits and after: `python3 scripts/inspect/audit_google_ai_provider_paths.py`; the repository contract expects `unapproved=0` and `allowlisted_debt=0`. This is static/offline; no provider call.
2. Focused suite: `pytest -q tests/test_google_ai_client.py`.
3. Any directly relevant formatting/type check already configured for these files; do not install tools or add a new check.
4. Exact source diff, net production LOC, changed path list, HEAD/branch and focused test receipts.

## Explicitly forbidden

- No live Gemini/Gemma request, diagnostic SDK/HTTP request, key-value/env inspection, or provider spend.
- No direct-key bypass, new limiter/controller, local fallback, retry/poll loop, key rotation, new flags, new state/mode, extra quota gate, new consumer policy, ACL or credential changes.
- Do not use `reserve_external_call` / `ExternalCallLease`: its inspected current caller is the Antigravity-specific `/v1beta/interactions` client, not the Gemini/Gemma GenerateContent path.
- Do not substitute `ai-resource-control.Control.acquire` (Live-only route) or `WorkloadAdmission` (admission without provider key issuance/call) for the existing Google request ledger.
- Do not alter `GOOGLE_AI_NORMAL_KEY_ENVS`, `google_ai_api_keys`, quota scopes/limits, provider model IDs or endpoint routing.
- Do not implement the RKB CLI bridge/tool executor or `functionResponse` turn loop in this child. No RKB repository, Main Notebook/kernel, PG worktree, Dataset or VK mutation.
- Do not merge a PR, deploy, publish a package, upgrade/install dependencies, or change any other consumers.

## Simplicity decision / line budget

Who notices/how often: an RKB user waiting for a model-initiated historical knowledge lookup; every tool-only provider response is affected when the RKB adapter requests a function call.

Observed behavior/root: a tool declaration can be sent through `generation_config`, but the ordinary GenerateContent result parser is text-only; it discards provider function-call structure, so its public return cannot drive the CLI.

Existing mechanism checked: the same shared `GoogleAIClient` already owns reserve/mark-sent/provider/finalize and ordinary text extraction. Reuse that request/response path; `ExternalCallLease` is Antigravity-specific and does not handle GenerateContent; `ai-resource-control.WorkloadAdmission` does not invoke providers. No second controller or request transport is warranted.

Production-code target budget: **at most +60 net production lines**. Documentation/test lines are separate. If the correct minimal implementation cannot fit, report the exact deficit and stop rather than exceed the budget or add infrastructure.

Before any source edit or PR: read current `AGENTS.md`, `docs/features/llm-gateway/README.md`, `docs/operations/repository-workflow.md` and the required simplicity skill: https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md. Post `[CHANGE START]` in the canonical Slack thread before edits. In the PR description include the simplicity table (each added element, observed failure, existing mechanism checked, kept/deleted), net production LOC, what was deliberately not added, what was deleted, and how the user sees the live outcome. Finish with `[CHANGE RESULT]` in the same Slack root. Existing repo provider policy: no real Google call unless it follows `google_ai_project_model_atomic_v1` reserve → mark_sent → provider → finalize; never test with raw keys. This task itself is mock-only.

## Acceptance and handoff

- New structured API returns provider function-call details and usage for a tool-only fake response, without exposing thoughts or executing the function.
- Existing text-only API remains backward compatible; all current tests pass.
- Offline provider-path audit has no unapproved paths or allowlisted debt introduced.
- Documentation and `[Unreleased]` changelog reflect the actual public contract.
- Changes are isolated to the four allowed paths, committed and pushed on a feature branch based on the exact `origin/main` SHA; provide commit SHA and branch/PR URL if available. Do not merge.
- Post `[TASK CLAIM RKB-FIOO-002]` only after Launcher delivery and executor model start; the role sponsor FIOO remains accountable for integration, verification and close-out.
- This task only preserves function-call structure; it does not prove a live RKB provider route or end-to-end RKB acceptance. Return exact UNKNOWNs and one next action to the FIOO sponsor.

## Recognition clues / reuse

Search for this same problem by any of: `functionCall`, `function_calls`, `UNEXPECTED_TOOL_CALL`, `empty_response`, `GoogleAIClient.generate_content_async`, `google_ai/client.py` response extraction. Do not create another task for this same parser defect; link future RKB tool-loop work to parent `RKB-FIOO-001` as a separate component.


### One-shot dispatch
- `request_id`: `81e3e32e-8c57-49d2-bf31-718f4f12e002`
- `job_id`: `bebbcc6c-8906-4375-b061-4897caf15242`
- Launcher initial return: `status=QUEUED`, `execution=not_started`, `chat_id=null`, `chat_url=null` (2026-12-28T16:11:00.125Z).
- Delivery/model start/task claim: not yet observed at the initial return. Keep `DISPATCHED` until exact status reports delivery and model start plus `[TASK CLAIM RKB-FIOO-002]` appears in the canonical Slack thread.
- Do not duplicate this job/request while queued, claimed, sent, uncertain or needs_review. Reconcile this exact `job_id` only.

## Dispatch record

- READY registered on canonical `main` in the creating window.
- Executor job/request/chat IDs and delivery/model/claim status are appended here only after the one-shot dispatch returns them.


### Exact executor capability blocker — 2026-12-28T16:20Z

One-shot was delivered and model started, but the executor reported terminal `BLOCKED` before edits. Exact Launcher job `bebbcc6c-8906-4375-b061-4897caf15242`, request `81e3e32e-8c57-49d2-bf31-718f4f12e002`, chat `6b328bae-ec24-83eb-a599-701d8776a188`, device `Фрегат`. `chatgpt_task_status` at `2026-12-28T16:19:30.284Z` returned `model_status=blocked`, `execution=blocked`.

Executor summary (verbatim failure categories):
- Active container has no target repository checkout (`/workspace` is empty).
- DNS/network cannot resolve `github.com` or `raw.githubusercontent.com` (`curl: exit 6`, `Could not resolve host`).
- Available tools expose no managed-worktree creation or git-repository execution capability.
- No Slack posting tool is installed/available in that executor.
- Therefore the executor could not read this canonical packet, `AGENTS.md`, feature README or repository-workflow instructions; offline provider audit was not run; no source edit, commit, test, push or Slack claim occurred.

Decision: lifecycle is BLOCKED, **not** IN_PROGRESS or DONE. No retry/new one-shot was sent. The creator’s desktop diagnostic shows Маяк online but actively serving book-import tasks; no compatible code executor/worktree transport was identified in this window. Next action: provide/enable a distinct executor environment with authenticated GitHub repository access, managed worktree + git execution, and Slack posting; then refresh the exact main baseline, return this task to READY and dispatch one new task-specific one-shot. Preserve both failed attempt IDs above. No code change occurred.


### Sponsor source-path correction — 2026-12-28T18:25Z (acceptance clarification; status remains BLOCKED)

A read-only read of exact current `onedayonemasterpiece/events-bot-new` `origin/main` (HEAD `b4730f870f83738fe6d0d1d2ce00df1d21b52855`) corrected an important ambiguity in the test instruction above:

- In `google_ai/client.py` blob `93307d8ccc74fb278dc65f4bb7b862590fb2f156`, `GoogleAIClient._call_provider` (around lines 2897–3220) **prefers the current `google.genai` SDK** when `self.genai_new` is available: it constructs `new_sdk.Client(api_key=...)` and calls `gen_client.aio.models.generate_content(model=..., contents=..., config=...)`. The `google.generativeai.GenerativeModel` branch is the deprecated fallback, and is bypassed only when the new SDK is available or deliberately disabled by an injected legacy fake.
- The current test blob `3dd19e492dbd778b3727ad2e3b807a6606de6bcd` defines `_FakeGenAI` with only `GenerativeModel`; its tests set `client._genai = fake_genai`. Production code explicitly treats that injection as a legacy fake and sets `new_sdk = None`. Therefore a regression using only this existing fake does **not** exercise the preferred production SDK route.
- The production response parser collects visible `part.text` (and intentionally skips thought parts) but does not collect `part.function_call`. A tool-only response consequently produces empty text and the existing failure path. The current `requirements.txt` declares `google-genai>=1.75.0`.
- Required regression must stub the preferred current-SDK boundary: fake `genai_new.Client(...).aio.models.generate_content(...)`, returning a response shaped as `candidates[].content.parts[]` with function-call-only and mixed text/function-call parts. Verify name, args, ordering/multiple calls, visible text and UsageInfo; preserve the optional provider call ID only when present in the SDK response. A separate legacy assertion must demonstrate that `generate_content_async` still returns the exact legacy `(text, UsageInfo)` contract. No network request or function execution. Do not rely solely on `_FakeGenAI`'s legacy path.
- The official Google GenerateContent reference documents Python response parts and function-call handling under the same `candidates[0].content.parts` structure; function calls are structured tool requests which the application executes and returns to the model. The same docs distinguish GenerateContent from the separate Interactions API. Reference: https://docs.cloud.google.com/gemini/platform/models/tools/function-calling (Python GenerateContent example and function-call response sections). The provider call ID is optional; do not fabricate one.

This is a test-target correction only. Keep the existing line budget (≤60 net production LOC), allowed paths, shared request-ledger lifecycle, and all prohibitions unchanged. No source change, test, build, or provider call has occurred in this sponsor window.


### Executor capability unblock and READY — 2026-12-28T18:32Z

The previous executor failure is preserved above as historical evidence. A separate desktop executor has now passed a read-only capability preflight:

- Launcher preflight request: `rkb-fioo002-executor-preflight-desktop2-20261228T1824Z`.
- Launcher job: `eadb92b0-8cff-44d0-9830-0216274a6f98`; chat: `6b32aad8-6fa4-83eb-afae-fbd73d56481e`; status: `sent`; model execution: `done` at `2026-12-28T18:31:24.409Z`.
- GitHub connector read `onedayonemasterpiece/events-bot-new` default `main`; fresh `origin/main` SHA verified exactly as `b4730f870f83738fe6d0d1d2ce00df1d21b52855`.
- DevCoveer `find_projects` and `project_probe` succeeded; project worktree inventory was complete. The executor confirmed the primary checkout is dirty and did not select it.
- `direct_ops_v2` `project_action describe` returned the supported `managed_worktree` create/status/finish operation schema. Actual create was deliberately not attempted in a no-mutation preflight; the authorized implementation job must create its own isolated worktree bound to its task/thread before edits.
- Slack read of the canonical thread `C0C8RT9JB2P`, root `1798468236.395289`, succeeded. The simplicity skill was read from the canonical GitHub repository. No errors were reported; no task claim or project mutation occurred.

This is sufficient to move from BLOCKED to READY and dispatch one task-specific implementation attempt. The job must create its own isolated managed worktree as its first scoped project action; if creation is denied or does not yield an isolated worktree from the exact base SHA, stop before any source edit and report the exact error. Do not select or mutate existing dirty/worktree checkouts.

### New one-shot dispatch

- This READY packet and the canonical index READY row are committed to `main` before the new one-shot dispatch.
- The executor must post `[TASK CLAIM RKB-FIOO-002]` in the canonical Slack thread only after Launcher delivery and its model start are confirmed.
- The task remains `DISPATCHED` (not IN_PROGRESS) until delivery/model start and the task-specific Slack claim are proven.

### One-shot dispatch attempt — 2026-12-28T18:33:47Z

- `request_id`: `rkb-fioo002-implementation-20261228T1833Z`
- `job_id`: `88ec2f6a-bbce-4fca-88a1-537c1c26df58`
- Launcher target device: `desktop` / Маяк; effort requested `high`.
- Initial Launcher result: `status=QUEUED`, `execution=not_started`, `chat_id=null`, `chat_url=null`.
- Preserve the prior blocked attempt and preflight IDs above. Do not retry or duplicate this queued job. Reconcile this exact job only.
- Keep task status `DISPATCHED` until exact status confirms delivery and model start and the executor posts `[TASK CLAIM RKB-FIOO-002]` in the canonical Slack thread.

### Delivery readback — 2026-12-28T18:35Z

- Exact `chatgpt_task_status(job_id=88ec2f6a-bbce-4fca-88a1-537c1c26df58)` returned `status=SENT`, `execution=awaiting_confirmation`, chat `6b32abf0-b374-83eb-9d55-49c48970ef08`, delivery reported `2026-12-28T18:35:36.273Z`.
- Launcher message confirms new chat created via Send button. Model start confirmation is still pending; no task-specific Slack claim observed yet. Keep `DISPATCHED`, do not infer `IN_PROGRESS` from delivery alone.
- Next: reconcile only this exact job until model start and task-specific Slack claim appear; do not dispatch another attempt.

### Model start readback — 2026-12-28T18:36:15Z

- Exact `chatgpt_task_status(job_id=88ec2f6a-bbce-4fca-88a1-537c1c26df58)` now reports `status=SENT`, `execution=started`, `model_status=started`, `model_started_at=2026-12-28T18:36:15.527Z`, chat `6b32abf0-b374-83eb-9d55-49c48970ef08`.
- Model progress confirms it will verify the exact project state, create a new isolated managed worktree at the specified base, read skill/docs/packet, and stop before editing on any worktree/coordination blocker.
- Canonical Slack root was read after delivery; no `[TASK CLAIM RKB-FIOO-002]` or `[CHANGE START]` is present yet. Keep `DISPATCHED`, not `IN_PROGRESS`; no implementation acceptance or worktree receipt is yet available.
- A read-only reply retrieval was requested once: request `rkb-fioo002-implementation-readback-20261228T1837Z`, read job `7d4e2695-1aeb-4610-81df-72de544cf418`, currently QUEUED. Reconcile this exact read job only if needed; it is not a second implementation dispatch.

### Executor terminal blocker — managed worktree create inherited wrong canonical base — 2026-12-28T18:39Z

The task-specific executor successfully posted `[TASK CLAIM RKB-FIOO-002]` at Slack `1798483060.115969`, then invoked `direct_ops_v2(project=events-bot-new, plane=project_action, operation=managed_worktree, mode=create)` exactly once for task_ref `6a5a4ec9-7d6a-4f20-ae31-c1e79b1c9a02`, requesting expected branch `chatgpt/rkb-fioo-002-function-call` and base `b4730f870f83738fe6d0d1d2ce00df1d21b52855`.

Creation reported `status=ok`, `created=true`, operation id `op_1a126215548fa78983f92ac8`, but used current canonical checkout state instead of the requested expectations:
- Created path: `/home/dev/.codex/worktrees/devcoveer-managed/events-bot-new-6a5a4ec97d6a4f20ae31c1e79b1c9a02`.
- Actual branch: `chatgpt/devcoveer-events-bot-new-6a5a4ec97d6a4f20ae31c1e79b1c9a02`, not requested branch.
- Actual target branch/base: `feature/review-registry-islands-home-20260926` / `8f9f70e267cfd06aaa90d42310d1cf0c0fb4fd9b`, not `origin/main` SHA `b4730f870f83738fe6d0d1d2ce00df1d21b52855`.
- Executor's own subsequent mode=status op `op_37ddfe392766b3b5e7436225` confirmed `head=8f9f70e267cfd06aaa90d42310d1cf0c0fb4fd9b`, `dirty=false`, canonical target still dirty.
- Independent sponsor mode=status read at `2026-12-28T18:39Z` returned `status=ok`, `state=active`, exact same path/branch/base/head; operation id for the read `op_10b758a6b6df11c43a95a4d7`. Thus the incorrect worktree is real, registered, clean and still active.

### Root cause from the actual DevCoveer implementation contract

Read-only GitHub source on `onedayonemasterpiece/codex-devcoveer-mcp` default `main`: `runtime/native_managed_worktrees.py` blob `3651b28b18b49f810deac55c317ff74a72e26584`; `docs/managed-native-worktrees.md` blob `92aeba52b6a9b2a1eef416ad9dcda7fe031d4385`.

- `managed_worktree(mode=create)` accepts the task UUID, derives the worktree branch from the project slug + task UUID, and explicitly uses `_branch(root)` and `_head(root)` as target branch/base. It does **not** consume `expected_branch` or `expected_head` in create mode.
- The documented create payload is only `{mode: "create", task_ref: <exact native task/thread UUID>}` and its worktree intentionally inherits current canonical checkout branch and HEAD.
- `expected_branch`/`expected_head` belong to `mode=adopt`, where the API verifies an already-existing registered worktree's exact identity. The child prompt incorrectly relied on those fields during `create`, so the strict desired exact-main base cannot be achieved from this project's current canonical root (`feature/review-registry-islands-home-20260926`, dirty, HEAD `8f9f70...`).
- The wrong worktree must be preserved unchanged for operator inspection. No code edits, CHANGE START, offline audit, tests, commit, push or PR occurred. No retry/new worktree was attempted.

Status is now BLOCKED, not IN_PROGRESS. Required unblock: provide a supported isolated registered worktree at exact `b4730f870f83738fe6d0d1d2ce00df1d21b52855` (e.g. correct canonical project base once safe, or a separately supported exact-base materialization that can be bound using the documented `adopt` contract), without altering/reusing dirty existing checkouts. The current wrong managed worktree remains active and untouched; do not retry create or adopt it.

### Owner-directed worktree unblock — 2026-12-29

The owner directed active remediation; the prior BLOCKED disposition is superseded for the next one-shot attempt. Do not retry the same managed-worktree create operation and do not touch any existing worktree.

**Supported route to create a distinct exact-base workspace:**
1. Read current `origin/main` and confirm it is still `b4730f870f83738fe6d0d1d2ce00df1d21b52855`; if it changed, stop and refresh the packet baseline before proceeding.
2. Use `stage_source_handoff` with that exact base and a unique, temporary bootstrap patch that adds one file under `.devcoveer/runtime-tmp/` (not a product path). This must produce a new, distinct workspace; the previous empty-patch handoff is dirty/unique and must not be reused. Do not reuse the existing handoff `src_6cbade2210d3864cca5462c5`.
3. Bind that newly created exact-base worktree to this executor's own ChatGPT thread UUID using `managed_worktree(mode=adopt, task_ref=<this thread UUID>, worktree=<new path>, expected_head=b4730f870f83738fe6d0d1d2ce00df1d21b52855)`. Verify the adopt result before source edits. If adoption is not supported or the exact HEAD does not match, stop before editing and report the exact error; do not use another worktree.
4. Remove only the temporary bootstrap file in the newly adopted worktree, create the task branch from the exact base, then implement the packet scope. No other worktree or root checkout may be touched.
5. The task claim must identify the actual executor thread/worktree and be posted only after delivery/model start. Run the required audit and tests, commit and push the feature branch, and return exact receipts.

Why this route is permitted: `managed_worktree` supports `mode=adopt` with an explicit worktree path and exact expected HEAD; the previous blocker came from `mode=create` inheriting the dirty root branch. The prior base-only `stage_source_handoff` attempt was rejected because its idempotently reused workspace was no longer exact/clean; its operation was reconciled via `recovery_snapshot` and will not be replayed. A unique non-empty bootstrap patch avoids that stale handoff identity. Keep production scope, +60 net LOC limit, mock-only provider boundary, and all other packet constraints unchanged.


### Owner-directed one-shot attempt — 2026-12-29T01:15Z

- READY packet/index were committed to default `main` before dispatch: packet update commit `07f4212c4f528f13c39e0836c1f824a608713f45`; index READY commit `c2570851296b74725f850cc48e9331b1990809be`.
- One-shot request_id `rkb-fioo002-owner-unblock-20261229T0115Z`; Launcher job `aed7a5af-75bc-46ef-8c1a-80e17c7ab81c`; initial result `QUEUED`, `execution=not_started`, `chat_id=null`, device Маяк.
- Exact status lookup repeated immediately: still `QUEUED` / `not_started`; do not dispatch a duplicate. Task remains DISPATCHED, not IN_PROGRESS. No executor task claim yet.
- Executor prompt requires a unique non-empty bootstrap Source Handoff at exact origin/main SHA followed by managed_worktree adopt to its own thread UUID. Existing dirty root and all old worktrees remain untouched.


### Sponsor diagnosis — 2026-12-29T00:00:01Z — latest executor block / exact worktree registration root

- Latest one-shot: request `rkb-fioo002-owner-unblock-20261229T0115Z`, job `aed7a5af-75bc-46ef-8c1a-80e17c7ab81c`; terminal executor result at canonical Slack ts `1798501745.472659`: no source edits, task claim or tests.
- The executor staged a new non-empty Source Handoff `src_e599054cc1dd1d26f0d8e9ff` at exact `events-bot-new/origin/main=b4730f870f83738fe6d0d1d2ce00df1d21b52855`, path `/home/dev/.local/share/openai-codex-mcp/handoffs/src_e599054cc1dd1d26f0d8e9ff/worktree`. `managed_worktree(mode=adopt)` for task_ref `6b32f48d-e658-83eb-b719-b4876819122d` rejected it: `adopt requires absolute registered worktree, exact chatgpt branch and SHA`, operation `op_8c79d9926292c1338d2b22c6`.
- The exact implementation contract was read from `onedayonemasterpiece/codex-devcoveer-mcp` default main: `runtime/native_managed_worktrees.py` blob `3651b28b18b49f810deac55c317ff74a72e26584`; `docs/managed-native-worktrees.md` blob `92aeba52b6a9b2a1eef416ad9dcda7fe031d4385`. Function `_registered_external` requires (a) an absolute existing Git worktree, (b) registered by `git worktree list` under the canonical `events-bot-new` repository, (c) path beneath one of `/home/dev/projects`, `/home/dev/worktrees`, `/home/dev/.codex/worktrees`, and (d) exact `chatgpt/*` branch plus exact SHA. The staged Source Handoff path is outside those adoption roots and is not registered under the canonical root; the rejection is correct.
- `managed_worktree(mode=create)` in that implementation intentionally derives both target branch and base from the canonical root's current branch/HEAD; it does not honor `expected_branch` or `expected_head`. The current canonical root remains dirty at branch `feature/review-registry-islands-home-20260926`, HEAD `8f9f70e267cfd06aaa90d42310d1cf0c0fb4fd9b`; therefore native create cannot produce the exact required main base. Current fresh remote main is still `b4730f870f83738fe6d0d1d2ce00df1d21b52855`.
- Read-only `managed_worktree(mode=status)` for the failed executor task_ref returned `not_found`, operation `op_e56a8149d68bafe6ad87f15c`. Do not reuse, clean, delete, rebase or otherwise mutate the wrong-base managed worktree, the Source Handoff, or any existing checkout.
- Current supported direct operation surface has no typed operation for creating a Git-registered worktree at an explicitly supplied base SHA. An exact-base candidate would require an executor capability to run a single normal `git worktree add -b chatgpt/<unique-task-branch> <path-under-ADOPT_ROOTS> b4730f870f83738fe6d0d1d2ce00df1d21b52855`, confirm the repo lists that path as a worktree and its HEAD/branch exactly match, then bind it using `managed_worktree(mode=adopt)` with that executor's exact thread UUID. This candidate path has not been executed or proven; stop if the Git ancestry check or adopt check fails. Do not substitute `stage_source_handoff` or retry native `create`.
- Status remains BLOCKED until a distinct executor has that exact Git-worktree creation capability. Preserve all prior request/job/chat/operation IDs. No code change, provider call, dependency install, audit or test occurred. The parser fix remains the original unique Problem Key; do not create a duplicate ticket.

Sponsor result Slack: https://mira-projects.slack.com/archives/C0C8RT9JB2P/p1798502401671129?thread_ts=1798468236.395289.


### New owner-corrected one-shot dispatch — remote GitHub branch path — 2026-12-29T00:34:15Z

- Canonical packet and index were changed to READY on default main before this dispatch. Packet update commit: 4926721bda4936a6464eb9791d1dc27ffb127534; packet blob: eef72c971d9cb822708e734ace615ab361f6ad81. Index READY update commit: 47dce5ceb1f91980c019cb93c909c62e63009272; index blob: 5f0bdd85aae71456c2e5624e9906a15558b66834.
- New one-shot request_id: rkb-fioo002-remote-gh-branch-mayak-20261229-0030.
- Launcher job_id: d2369630-f5b7-4fc9-b345-51e4be42bfa2.
- Device: desktop / Маяк. Initial status: QUEUED, execution=not_started, chat_id=null, chat_url=null (2026-12-29T00:34:15.366Z).
- Task status is DISPATCHED, not IN_PROGRESS. No model start or new task-specific claim is evidenced yet. Reconcile this exact job only; do not duplicate it.
- Executor is explicitly instructed to use the exact-SHA GitHub branch + sequential Contents API + unmerged PR/CI route. It must not use local DevCoveer managed worktrees, Source Handoff, or touch any existing local checkout/worktree.
- Existing previous jobs and local-worktree failures remain historical attempt evidence. They are not a current task-wide blocker and are not deleted.


### Executor delivery and task claim — 2026-12-29T00:35Z

- Exact one-shot request: `rkb-fioo002-remote-gh-branch-mayak-20261229-0030`; Launcher job `d2369630-f5b7-4fc9-b345-51e4be42bfa2`.
- Launcher exact status: SENT; device Маяк/desktop; chat `6b330029-0138-83eb-a734-8921711a2fcd`; `model_started_at=2026-12-29T00:35:00.363Z`; latest status reports `execution=started`.
- Task-specific executor claim in canonical Slack thread: `[TASK CLAIM RKB-FIOO-002]` at ts `1798504530.173789` (2026-12-29 02:35:30 EET). The executor confirms remote exact-SHA GitHub branch work, four-path scope, legacy tuple preservation, preferred SDK offline fake, +60 production LOC cap, unmerged PR/CI and no local checkout/worktree or provider call.
- Canonical lifecycle is now `IN_PROGRESS`. FIOO sponsor remains accountable for integration, verification and acceptance.
- No source code changes, provider call, credential access, DB/Dataset/Notebook/VK mutation, PR merge or deployment had been reported at this status transition. Reconcile this exact job and wait for its CHANGE RESULT; do not dispatch another executor for the same Problem Key.


### Sponsor review — 2026-12-29T01:26Z — PR/CI exact-head readback and focused-test attempt

- FIOO sponsor takeover in recurring-goal window `1903e1ed-1a44-4153-a67e-6e3afe398ab9`; role claim Slack `1798507038.575219`; final role release/result Slack `1798507608.300159`.
- GitHub PR #1168 exact current readback: OPEN, not draft, UNMERGED, mergeable=true; branch `fix/rkb-fioo002-google-function-call-20261229-mayak`; head `f4548cfddf9ab37faecd5c1fd12f46ea5e06dfe2`; base `main` at `b4730f870f83738fe6d0d1d2ce00df1d21b52855`; four changed files. PR diff remains the four authorized paths and reports net +59 production LOC (under +60).
- Exact PR-head workflow readback: CI run `52418927203` #2100 and Static collections quality E2E run `52418927206` #866 both failed. The relevant `python-ci` job `162149588927` failed in the provider-path audit before the focused pytest in that same shell step could run. Prior exact audit receipt: 1,268 files scanned; `approved_gateway=10`, `approved_dependency_probe=3`, `allowlisted_debt=0`, `unapproved=18`. All 18 are in unmodified `kaggle/GuideExcursionsMonitor/guide_excursions_monitor.ipynb` and `kaggle/TelegramMonitor/telegram_monitor.ipynb`. Do not change those paths within RKB-FIOO-002.
- `.github/workflows/ci.yaml` main blob `4858e669b72f36714b351871543130ee7f50d22f` triggers only on `pull_request`; audit and pytest are sequential in one shell step, so an audit failure short-circuits pytest. No standalone `workflow_dispatch` trigger exists. This workflow fact does not justify a CI-file change in this four-path task.
- Sponsor created exact-head test-only DevCoveer task `dvt_b2849d2c687248459ad2cf1e79324f3a`; Python `3.14.4` and pytest `9.0.2` were observed; exact branch fetch succeeded and `COMMIT_PRESENT` for `f4548cfddf9ab37faecd5c1fd12f46ea5e06dfe2`. The last visible shell invocation remained running while creating a detached temp worktree at `/tmp/rkb-fioo002-verify-20261229-4016100`; no exact worktree HEAD, pytest result, exit status, or cleanup receipt is present. A cancellation request failed because the OpenCode localhost service was unavailable; the task remained RUNNING/session idle on last read. A subsequent project worktree read failed internally. This is UNKNOWN, not a test result. Next sponsor/window must reconcile the exact task and its own temporary path, finish or safely clean only that created worktree, and must not dispatch a duplicate or touch the dirty canonical checkout.
- No source edit, package install, env/key read, provider call, Notebook/Dataset/DB/VK action, merge or deployment occurred in this sponsor review. FIOO-002 remains IN_PROGRESS and not accepted until exact focused-test evidence and required audit disposition are resolved. Existing one-shot/job IDs and prior executor claims remain unchanged.


## Sponsor review — 2026-12-29T23:48Z — implementation above line budget; same-PR correction queued

- FIOO sponsor window `d72a1643-819a-4d35-927f-0c08dbeee385`; role claim Slack `1798587830.041259`. Exact PR #1168 head `f4b3da1c322fa6e5e734f3986b7922263bcc31cd`; four allowed paths, OPEN/non-draft/UNMERGED.
- Independent exact-head focused client suite operation `op_f6b0f47297c48c6d73bfe567`: `pytest -q tests/test_google_ai_client.py` → 87 passed, exit 0, mock-only. Structured preferred-SDK function-call parsing, original candidate Content identity and legacy two-item tuple are evidenced by the exact test/diff.
- Sponsor measured exact `google_ai/client.py` patch at 84 additions / 4 deletions = +80 physical lines; nonblank 77 / 4 = +73. This exceeds the packet's +60 net production LOC target by 20 physical lines and contradicts PR-body count +59. Sponsor review comment `8203804505`. No code/branch write was performed by sponsor window.
- CI provider audit run `52430248738` / job `162187627145` remains failed with 18 unapproved hits, all in two notebooks unchanged across base, current main and head (Guide SHA `4a6141c36a976a5d6882b9176526fc888db9ee27`; Telegram SHA `bbb58d6db229fc3f524e5f809ef564d0a6b851c2`; audit script SHA `05bc9c0beeeda282eaaa18c1ec13f16b4037cf2a`). PR introduces no audit finding, but repository audit remains RED. No scope expansion to those notebooks/audit script.
- Current events-bot-new/main `cb37b77d72b7c6f6d935bf9b63dfa0e515362c04`; PR compares 10 ahead / 1 behind. E2E failure on old head is a hard-coded past-date fixture in unchanged `tests/test_event_update_merge.py`; current main updates the fixture to a future-relative date.
- Same existing executor chat was continued, not duplicated: request `rkb-fioo002-budget-rebase-mayak-20261230-0010`, Launcher job `7738b286-e20d-4277-b48e-c8d8f2565605`, desktop/Маяк, initial QUEUED / not_started / chat_id null. Prompt requires a fresh task claim and CHANGE START before edits, reduce production diff under +60, update same PR branch to current main, run focused tests and PR checks; leave audit red/inherited, do not edit notebooks, merge or deploy. Do not resend this continuation.
- **Lifecycle remains IN_PROGRESS.** Sponsor acceptance is withheld until the line budget and current-main/check rerun are resolved. Provider audit remains explicitly red with inherited findings; the four-path task does not authorize notebook cleanup. Overall parent FIOO-001 and product outcome remain open.


## Sponsor correction — 2026-12-29T23:52Z — separate child budgets; no production shrink required

- The previous sponsor note incorrectly treated the aggregate PR production diff (+80) as a breach of this task's +60 cap. Exact GitHub compare proves the FIOO-002 contribution independently: base b4730f870f83738fe6d0d1d2ce00df1d21b52855 to FIOO-002 endpoint f4548cfddf9ab37faecd5c1fd12f46ea5e06dfe2, google_ai/client.py 63 additions / 4 deletions = +59, within this task's +60 budget.
- The subsequent FIOO-004 contribution is separately registered: f4548cfddf9ab37faecd5c1fd12f46ea5e06dfe2 to combined head f4b3da1c322fa6e5e734f3986b7922263bcc31cd, 23 additions / 2 deletions = +21, within its separate +30 limit. Aggregate +80 is therefore not a breach. No production code reduction is requested; the earlier instruction to remove 20 lines is withdrawn (PR comment 8203804505 updated).
- FIOO-004 has now been independently sponsor-accepted as DONE supporting code only, with exact-head 87-pass focused test evidence; its packet/index transitions are recorded. The single current writer is the FIOO-002 continuation below.
- Current FIOO-002 continuation: request rkb-fioo002-budget-rebase-mayak-20261230-0010, job 7738b286-e20d-4277-b48e-c8d8f2565605, chat 6b3446eb-2840-83eb-a734-8921711a2fcd, task claim/CHANGE START Slack 1798588241.737119. Sponsor correction Slack 1798588314.765309 limits work to updating this same branch onto current main cb37b77d72b7c6f6d935bf9b63dfa0e515362c04, clarifying PR description with child/aggregate counts, and rerunning exact focused tests plus PR checks. No production source refactor. Do not edit the two inherited notebook/audit paths, merge or deploy.
- Provider audit remains RED with unapproved=18, all in byte-identical unchanged notebooks; exact audit-script and notebook blob hashes are recorded in Worklog/Handoff. Zero findings were introduced by either child. No green audit claim.
- Lifecycle remains IN_PROGRESS until the current-main update and checks are read back. Parent RKB-FIOO-001 remains open for actual live Gemini/Gemma same-turn Dataset-backed model results.


## Sponsor review — 2026-12-29T23:56Z — public signature changed on refreshed head

- Current events-bot-new PR #1168 head e9ac2923715f3df13cf2100eed732be16a1c2469, base main cb37b77d72b7c6f6d935bf9b63dfa0e515362c04, OPEN/unmerged, four allowed paths. Client diff against current main is +53/-2 = +51 net.
- Exact task budget remains met: FIOO-002 base b4730f870f83738fe6d0d1d2ce00df1d21b52855 to original endpoint f4548cfddf9ab37faecd5c1fd12f46ea5e06dfe2 was +59 net / +60 cap. Separate FIOO-004 contribution f4548... to f4b3da1... was +21 / +30 cap and is sponsor-accepted DONE. Aggregate +80 was not a breach; no 20-line reduction requested.
- **Acceptance blocker:** current PR-head signature for GoogleAIClient.generate_content_async adds private _response_capture parameter, while exact same method on current main ends at prompt_version and has no such parameter. The packet requires original public method signature to remain unchanged; retaining a 2-tuple is insufficient. No explicit signature regression exists in the current new tests. Sponsor asked the same executor/branch writer to remove this parameter safely without shared mutable instance state, preserve candidate_content identity and add a signature regression (Slack 1798588472.985099).
- Current CI run 52640612365, python-ci job 162901191191 was still on incident regression step 10 at 23:56:23Z; provider audit step 11 pending. Existing prior 87-pass operation op_f6b0f47297c48c6d73bfe567 belongs to pre-simplification head f4b3..., not current e9ac...; exact-head focused test receipt remains UNKNOWN. Audit known RED/unapproved=18 in unchanged out-of-scope notebook files.
- Same FIOO-002 continuation job 7738b286-e20d-4277-b48e-c8d8f2565605/chat 6b3446eb-2840-83eb-b3e6-aa3cc8007387 still reported progress at 23:52:23.532Z; no post-correction CHANGE RESULT yet. Do not start a second writer or new branch; reconcile only this exact job and read_reply 4c4f51b3-a0c7-43a6-9172-0abd4223d93e.
- Lifecycle remains IN_PROGRESS; no sponsor acceptance until the public signature is unchanged on exact final head, signature/focused tests pass, current-main base and four-path scope are read back, and inherited audit red is explicitly distinguished from new findings. No provider request, secret/controller change, Kaggle/DB/Dataset/VK mutation, PR merge or deployment.


## Sponsor verification update — 2026-12-29T23:58Z — CI result and outstanding signature fix

- Current PR head e9ac2923715f3df13cf2100eed732be16a1c2469 on current main cb37b77d72b7c6f6d935bf9b63dfa0e515362c04. PR remains open/unmerged, exactly four permitted paths, production client diff +53/-2 = +51 net.
- The current public generate_content_async signature is still changed by an added _response_capture parameter, unlike exact main. FIOO-002 contract remains unmet. No sponsor acceptance. Same existing executor owns single write scope; sponsor has requested removal and a signature regression, with revert of b8521d680c261f745cdc6ef106de1c77b0f417ee as the minimal no-new-state route while retaining current-main merge.
- CI 52640612365: python-ci job 162901191191 failed at provider-path audit after incident regression suite 626 passed in 85.68s. Audit outputs unapproved=18, all in two byte-identical unchanged Kaggle notebook blobs; subsequent focused pytest block never executed. Other CI jobs: static-browser-release-gate 162901190455 SUCCESS, guide-visual-delivery 162901190966 SUCCESS, smart-update-identity-state-machine 162901191154 SUCCESS.
- E2E workflow 52640612432: facts-v3 offline contract 162901396168 SUCCESS; contract 162901396570 SUCCESS; browser 162901545355 SKIPPED; gate 162902021297 SUCCESS. This confirms current-main E2E gate is passing, but is not the focused Google AI suite.
- Current-head focused client test remains UNKNOWN. The only 87-pass operation op_f6b0f47297c48c6d73bfe567 is from pre-refactor head f4b3... and cannot be carried forward. Run pytest -q tests/test_google_ai_client.py after exact final code fix and record the operation/test receipt.
- Executor job 7738b286-e20d-4277-b48e-c8d8f2565605 still SENT/model_status progress at last read (model_last_report_at 23:52:23.532Z), chat 6b3446eb-2840-83eb-b3e6-aa3cc8007387. No final CHANGE RESULT. Read-only read_reply job 4c4f51b3-a0c7-43a6-9172-0abd4223d93e is CLAIMED; do not duplicate. No second writer.
- **Lifecycle remains IN_PROGRESS.** Parent Gemini/Gemma live same-turn outcome remains unaccepted. No provider request, secret/controller change, Kaggle/DB/Dataset/VK mutation, PR merge or deployment.


## Sponsor acceptance — 2026-12-30 — DONE as supporting code only

- FIOO sponsor window/job: `fba3a4c2-4c15-45d3-8b87-c0ef949fb096`; sponsor takeover Slack `1798593323.375129`; acceptance CHANGE START Slack `1798593428.534669`. The executor's completed CHANGE RESULT was already present at Slack `1798590888.666929`; this sponsor did not edit the PR branch or reuse the executor's worktree.
- Exact source result: `onedayonemasterpiece/events-bot-new`, PR #1168, branch `fix/rkb-fioo002-google-function-call-20261229-mayak`, head `031f01209aec17aece040649bc975f844946e3bb`, base/current main `cb37b77d72b7c6f6d935bf9b63dfa0e515362c04`. PR remains OPEN, non-draft and UNMERGED. Compare is 13 ahead / 0 behind, merge base equals current main; exactly four allowed paths: `google_ai/client.py`, `tests/test_google_ai_client.py`, `docs/features/llm-gateway/README.md`, `CHANGELOG.md`.
- Current source readback confirms `GoogleAIClient.generate_content_async` has the exact original public parameter list through `prompt_version`; no private `_response_capture` parameter remains. The sibling `generate_content_structured_async` exposes ordered provider function-call items and original first-candidate Content while the legacy method retains its two-item `(text, UsageInfo)` result. The request continues through the existing Google request ledger; no function is executed here.
- Exact-head focused regression: `pytest -q tests/test_google_ai_client.py` — **88 passed in 1.73s**, exit 0; DevCoveer operation `op_2aa0c22222e7ba611aefa414`; detached exact-SHA handoff `src_62318520bf4c031bc32ab09c`. The signature regression is in the exact-head test blob `0eb00f98244c8a35bb2af32051bf2124889f9871`; client blob `dba3f62b5441fefd5b61a6a83a2139daf1c61472`.
- Per-child production budgets are satisfied: FIOO-002's own increment is +59 net / +60 cap; separate FIOO-004 is +21 net / +30 cap. Aggregate PR client diff is +80 net and is not a child-budget breach. Docs and [Unreleased] changelog are among the four permitted paths.
- Exact-head CI is NOT green: run `52646196776`, python-ci job `162919991331` failed at `Enforce shared Google AI limiter contracts` before the focused pytest CI step. Audit summary: approved_gateway=10, approved_dependency_probe=3, allowlisted_debt=0, unreadable_files=0, unapproved=18. All 18 findings are in two unrelated notebook files. Exact Git-tree blob SHAs are byte-identical between PR base and head for the audit script `05bc9c0beeeda282eaaa18c1ec13f16b4037cf2a`, Guide notebook `4a6141c36a976a5d6882b9176526fc888db9ee27`, and Telegram notebook `bbb58d6db229fc3f524e5f809ef564d0a6b851c2`. None is a changed path and no finding is attributed to this four-path PR. The repository-wide audit remains RED; no global green claim is made. Separate static collections quality E2E run `52646196667` succeeded.
- Disposition: task accepted as `DONE` for the scoped SUPPORTING_CODE increment because the exact public API regression is fixed, the exact-head focused suite passes, scope/budgets/docs are verified, and the audit has no findings introduced by this PR. The pre-existing global audit remains RED and the two notebooks/audit script are outside this task; they were not edited. PR remains open/unmerged and no deployment is implied.
- Parent `RKB-FIOO-001` remains `IN_PROGRESS`; actual Gemini and hosted Gemma same-turn calls returning latest-Dataset-backed passages/source IDs/locators/provenance remain UNKNOWN. No live provider request, secret read, controller change, Kaggle/Notebook/Dataset/DB/SQL mutation, VK write, PR merge or deployment occurred. Overall `goal_done=false`.
