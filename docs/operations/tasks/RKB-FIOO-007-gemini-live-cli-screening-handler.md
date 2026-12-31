# RKB-FIOO-007 — mock-first Gemini Live screening handler over the shared RKB CLI

**Task ID:** RKB-FIOO-007  
**Problem Key:** inference.gemini-live.rkb-cli-screening-handler  
**Task type:** SUPPORTING_CODE  
**Priority:** P0  
**Status:** DONE — FIOO sponsor accepted the corrected two-file mock-only supporting-code child; real provider/controller/Kaggle/Dataset same-turn acceptance remains outside this task.
**Role sponsor:** FIOO  
**Parent investigation:** RKB-FIOO-006 — Gemini Live post-screening architecture  
**Product parent:** RKB-FIOO-001 — shared Google controller and provider integration  
**Related implementation baseline:** RKB-FIOO-003 / PR #8 (read-only dependency; do not edit its branch or files)  
**Product repository:** onedayonemasterpiece/rkb-comment

## Observable outcome and concrete root gap

For one candidate post, a mockable Gemini Live session adapter must:
1. send the post as discrete text to an already-open Live Interactions session;
2. accept the model-originated native `function_call` for `rkb_search`;
3. invoke the existing RKB CLI directly using the already implemented child-process protocol;
4. correlate the child response with the fresh CLI `invocation_id`;
5. send the matching `function_result` with the original Live `call_id` and tool name;
6. return the same Live turn's strict post-screening decision, including exact evidence references.

The root gap is the missing Live event-loop adapter. The provider-neutral CLI and GenerateContent adapter already exist as source on the separate PR #6/#8 branches; this task must reuse them, not fork the process protocol or retrieval.

## Ownership and boundary

- FIOO sponsor retains integration and product acceptance.
- This executor owns only one Live session event-handler module and its focused mock test.
- It does **not** create an SDK client, create/authenticate a real provider session, read keys, call the provider, or integrate the Google controller. Those are currently unproven and remain with the FIOO sponsor/controller owner.
- This task does not establish that the handler can run in Kaggle. FIOO-005 remains the independent runtime topology investigation; do not edit, wait on, or duplicate that task.
- No changes to PR #6, PR #8, PR #1168, FIOO-002, FIOO-004, shared controller, CLI schema/search, Notebook, PostgreSQL, Dataset, Kaggle or VK.

## Exact source baseline and isolated worktree

- Repository: `onedayonemasterpiece/rkb-comment`.
- Implementation branch: `chatgpt/rkb-fioo007-gemini-live-cli-screening-20261229`.
- Exact source base: PR #8 current head `cd0c9384d60f316c5a47a7f4188ad3d590198951` (PR #8 is open/draft/unmerged at dispatch time).
- Reuse the provider-neutral CLI at `scripts/production/rkb_pg_search_cli.py` and the already implemented process helpers in `scripts/production/rkb_googleai_rkb_cli_tool_turn.py` (`_start_cli`, `_cli_search`, `_close_cli`, and argument validation). Do not copy or reimplement those helpers.
- This is a ChatGPT Launcher executor, not a native DevCoveer thread. Never substitute its job/chat ID for `managed_worktree.task_ref` and do not require a native `work_id`. The assigned isolated workspace was allocated through the now-live `stage_source_handoff` using `workspace_key=chatgpt_start.request_id`: selector `handoff:src_9cf7ce2925e7496c25462183`, exact detached HEAD/base `cd0c9384d60f316c5a47a7f4188ad3d590198951`, clean tracked digest `1a1bc1204e50d15f429ff9aad9ef00b64f19e213ede37c736cc72e6d92d7d1d3`. Use this exact selector for every `project_probe` / `project_action` / read / write / test / Git operation. The request ID used to allocate it is `rkb-fioo007-gemini-live-cli-screening-mayak-20261229-2130-01`; repeat that exact key/base/empty patch only to resolve this same workspace without resetting edits. Never share this workspace with another task or write into the protected canonical root.
- The canonical task registry and this packet remain on `main`; the implementation branch is not a registry substitute.

## Ordered implementation

1. **[TASK CLAIM RKB-FIOO-007]** and **[CHANGE START]** in the canonical Slack thread before the first source edit. Record the exact selector `handoff:src_9cf7ce2925e7496c25462183`, HEAD/base `cd0c9384d60f316c5a47a7f4188ad3d590198951`, tracked digest `1a1bc1204e50d15f429ff9aad9ef00b64f19e213ede37c736cc72e6d92d7d1d3`, and clean state.
2. Add only `scripts/production/rkb_gemini_live_rkb_cli_screening.py` and `tests/test_rkb_gemini_live_rkb_cli_screening.py`.
3. Define a narrow injected Live-session Protocol. The caller supplies an already-open session configured with the `rkb_search` function declaration; this task must not instantiate `google.genai`, call `interactions.create`, resolve credentials, or connect to a real endpoint.
4. Send the one-post text using the Live SDK session's documented text form (`await session.send(post_text)`). Do not send `input.audio.append`, PCM, fake microphone data or VAD signals.
5. Handle exactly one supported `function_call` named `rkb_search`. Validate its `query` and optional `source_ids` using the existing PR #8 validation helper. Reuse the existing CLI child helpers directly; each CLI request must contain exactly `query`, `source_ids`, `invocation_id`, where the CLI helper supplies a fresh UUID and validates the echoed UUID. The Live `call_id` is separate and must not replace `invocation_id`.
6. Send a manual Live `function_result` with the exact originating `call_id` and `name`, `is_error=false`, and the actual CLI JSON response as `result`. Do not manufacture evidence or substitute mock data in production code.
7. Collect only final model transcript text (`source="model"`, `transcription_type="final"`). Drain/ignore `output.audio.append` without storing or playing it. Treat `output.audio.stop` as an audio-stream boundary only. After `interaction.status_update.status == "idle"`, call `session.complete()` and continue receiving until `interaction.completed`; do not treat disconnect/detach as server-side completion.
8. Parse and validate the model's compact JSON screening decision:
   - `substantive_subject: boolean`
   - `rkb_evidence_supports_useful_comment: boolean`
   - `reason: non-empty concise grounded string`
   - `evidence_refs: [{source_id, passage_id, locator}]`
   Evidence refs must be an exact subset of the passage/source/locator tuples returned by this invocation's CLI result. If there was no tool call or no supporting returned evidence, the result must not claim evidence-backed comment support and must have no evidence refs. A non-substantive subject cannot claim RKB support.
9. Close/release the injected session context and CLI child on both success and failure. Do not add retries, polling, another call loop, persistent session state or fallback paths.

## One distinguishing test

One focused mock test must drive the complete boundary:

`post text → fake Live session receives text → native function_call(call_id) → fake direct CLI child receives exact three-key request with fresh UUID → child echoes UUID and golden RKB evidence → adapter sends matching function_result(call_id,name) → fake session emits final model JSON decision with only exact fixture passage/source/locator refs → idle → complete → completed`.

Assert:
- the actual direct child helper path is used (inject a fake CLI process; do not fake a higher-level retrieval result);
- request keys are exactly `query`, `source_ids`, `invocation_id`;
- `invocation_id` is a fresh UUID and exact child-response correlation succeeds;
- Live `call_id` is echoed unchanged in `function_result` and is not used as the CLI UUID;
- final evidence refs are verified against the returned fixture-backed CLI result;
- no audio bytes are accumulated, no provider/network client is constructed, and no second tool invocation/retry occurs;
- completion uses `idle` → `session.complete()` → `interaction.completed`.

The test is mock/fixture acceptance only. It must not be described as real Gemini Live, controller, Kaggle, PostgreSQL or Dataset acceptance.

## Production LOC budget

Target **≤120 net production LOC** across the one new handler file. Add no new runtime dependency. If the required validation demonstrably exceeds this budget, stop and request sponsor review before expanding it.

## Devserver simplicity review (§6 keep/delete table)

| added element | concrete failure it handles (observed) | existing mechanism checked and why it is not enough | kept / deleted |
|---|---|---|---|
| One Live event adapter | There is no product handler for Live `function_call` → direct RKB CLI → matching Live `function_result`. | PR #8 `scripts/production/rkb_googleai_rkb_cli_tool_turn.py` handles GenerateContent `function_calls` and candidate Content roundtrip; those are not Live Interactions JSON events. | Keep one injected Live session handler; no Google client construction. |
| Reuse of the existing CLI helpers | Tool results must come from the same shared process, with a fresh CLI UUID and response correlation. | PR #8 `_start_cli` / `_cli_search` / `_close_cli` already implement the process and exact three-field JSONL protocol. | Reuse them directly; delete any copied CLI process/JSONL implementation. |
| One-call fail-closed boundary | This is one candidate post; unexpected additional tool calls must not silently become an unbounded tool loop. | Live event stream can emit multiple calls; no existing post-screening handler bounds them. | Keep one supported `rkb_search` call; fail closed on unknown or additional calls. |
| Strict result/ref validation | The post-screening decision must not cite invented or unrelated passages. | CLI output contains actual passage/source/locator tuples, but no existing Live screening-result schema checks the model response against them. | Keep minimal schema/subset validation; delete any extra filter, ranking or policy layer. |
| Text-only ingress and discarded audio | User requested text input and no microphone simulation; output audio has no product use. | The Live Interactions SDK accepts discrete text input; audio chunks can be ignored without a playback/persistence path. | Keep text send and discard; delete PCM generation, mic/VAD, audio buffers, recording and playback. |

## Explicit non-goals

No real provider call/spend; raw key, `.env` or `.env.production` reads; auth-token minting; controller/alias/model-registry/quota/limit changes; second limiter/controller; direct SDK/client creation; remote bridge, MCP, HTTP sidecar or alternate transport; copied CLI or search algorithm; retry/poll/session registry/queue/cache; local PG/Dataset; SQL/DB/Dataset writes; VK writes; Notebook edits; Kaggle push/run/cancel; PR merge/deploy; changes to FIOO-005 or active FIOO-002/004/PR #1168 scopes.

## Acceptance and handoff

- **PASS (mock only):** the single distinguishing test above passes on the exact final commit, with exact production/test blob SHAs and test command/exit code recorded.
- **NOT ACCEPTANCE:** mock success does not establish model eligibility, controller admission/accounting, API-key scope, usage/cost policy, runtime co-location or real same-turn Dataset-backed evidence.
- **Later live acceptance prerequisites:** FIOO sponsor must first obtain safe redacted confirmation that the shared controller authorizes `gemini-live-1` for the intended Google project/key alias/quota scope and defines one session's create/mark-sent/usage_update/finalize semantics; FIOO-005 must establish an already-supported process in which Live handler and CLI can directly reach the Kaggle-mounted Dataset PostgreSQL. No implementation here may bypass these prerequisites.
- Preserve UR-025 and every current triage filter/exclusion unchanged.
- Report source/branch/worktree/test evidence and explicit UNKNOWNs to the FIOO sponsor; do not merge or deploy.

## Required prerequisite and executor instructions

Before any design or child prompt, read and obey the exact Devserver Simplicity skill:
https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md

This task is code change work. The executor must post **[CHANGE START]** before the first edit and include the exact base SHA/worktree in that message. Use the one distinguishing test above. Net production LOC target is ≤120. The §6 keep/delete table above is mandatory and must remain in the task result.

The executor must not self-expand into controller/session creation or Kaggle runtime. The workspace capability is already available; do not report absence of native `task_ref` as a blocker. If the exact returned selector/base/digest fails preflight, stop before edits and report the concrete error without falling back to the protected root.


## Dispatch receipt — 2026-12-29

- Launcher request_id: `rkb-fioo007-gemini-live-cli-screening-mayak-20261229-2200-01`
- Launcher job_id: `3580d162-36f0-4696-9320-0fede1d43346`
- Explicit routing: `device_id=desktop` / Маяк
- Exact status readback: `SENT`, `model_status=started`, `execution=started`; model started `2026-12-29T20:14:10.718Z`.
- Chat: `6b34148a-5b90-83eb-947f-6ad7c584f881` — https://chatgpt.com/c/6b34148a-5b90-83eb-947f-6ad7c584f881
- Slack task thread: https://mira-projects.slack.com/archives/C0C8RT9JB2P/p1798468236395289
- The executor-specific `[TASK CLAIM RKB-FIOO-007]` and `[CHANGE START]` had not yet been observed in the thread at this read.
- Lifecycle remains `DISPATCHED`; do not mark `IN_PROGRESS` until exact task-specific claim and CHANGE START are posted and the executor has verified the clean task-bound worktree.



## Executor preflight result — BLOCKED before edits (2026-12-29)

Exact Launcher job `3580d162-36f0-4696-9320-0fede1d43346` reported `status=SENT`, `model_status=blocked`, `execution=blocked`, finished `2026-12-29T20:16:30.742Z`.

Observed blocker from executor:
- DevCoveer `project_action(managed_worktree)` requires a native DevCoveer thread UUID `task_ref`.
- This child has a ChatGPT Launcher chat ID `6b34148a-5b90-83eb-947f-6ad7c584f881`, not a native DevCoveer `task_ref`.
- `list_tasks(project="rkb-comment", search="RKB-FIOO-007")` returned zero native tasks.
- The exact implementation branch already exists at base `cd0c9384d60f316c5a47a7f4188ad3d590198951`, but no new task-bound clean worktree could be allocated.
- The preserved project root is dirty/protected and the exact-base detached handoff belongs to another task. Both were left untouched.
- No truthful worktree path existed, so executor correctly posted no `[CHANGE START]` and made no edit. No code, tests, branch updates, controller/provider, Notebook, Kaggle, DB or Dataset change occurred.

**Exact capability/decision required from the DevCoveer project/worktree owner:** expose a supported task-bound clean worktree allocation for this child (native `task_ref` + `work_id` binding), or an equivalent supported task-bound writer selector. Do not synthesize a task_ref from the Launcher chat ID and do not write into the protected root or another task's handoff.

Lifecycle: `BLOCKED`. Re-dispatch only after the owner exposes the capability and a clean exact-base task worktree is independently verified. The single distinguishing test and ≤120 net production LOC scope remain unchanged.


## Launcher-scoped workspace and corrected dispatch — 2026-12-29

**Previous blocked attempt (preserved; not retried):**
- request `rkb-fioo007-gemini-live-cli-screening-mayak-20261229-2200-01`
- job `3580d162-36f0-4696-9320-0fede1d43346`, chat `6b34148a-5b90-83eb-947f-6ad7c584f881`
- terminal before edits: `model_status=blocked`, no [CHANGE START], no file edits/tests/branch/commit.
- Its only stated blocker was missing native `task_ref + work_id`; that requirement is now superseded for Launcher-originated jobs.

**Current deployed capability:**
- DevCoveer PR #195 was merged to `codex-devcoveer-mcp/main` at `aa3d450a7199a524a3cad7c39f772f0ce7dc3ab8`.
- Canonical runtime was rebuilt from that exact main commit and `codex-devserver-tunnel.service` restarted. Live Direct Ops accepts `workspace_key`.
- A live same-base isolation/replay/dirty-edit test passed against `rkb-comment/origin/main=3344de283ae34ede56583d27c8ef04db2db032e9`: keys A/B produced separate selectors, same-key replay reused A, preserved a real untracked smoke edit, and left B clean; smoke edit was deleted and both workspaces returned to clean. This test is independent of the FIOO task workspace below.

**FIOO-007 assigned workspace:**
- Launcher request / `workspace_key`: `rkb-fioo007-gemini-live-cli-screening-mayak-20261229-2130-01`
- operation: `op_9e0dbf03d9739dd00a1438ad`
- project selector: `handoff:src_9cf7ce2925e7496c25462183`
- exact base/HEAD: `cd0c9384d60f316c5a47a7f4188ad3d590198951`
- pre-write state: detached, clean, no staged/unstaged/untracked; tracked digest `1a1bc1204e50d15f429ff9aad9ef00b64f19e213ede37c736cc72e6d92d7d1d3`.
- Use only this selector for this one executor. No other task may share it.



## Corrected Launcher dispatch and task claim — 2026-12-29T21:26Z

The earlier native-task-bound worktree blocker is resolved. The DevCoveer Source Handoff route is merged and live; the actual live schema accepts `workspace_key`. The previous blocked delivery remains historical and is not retried.

- request_id and workspace_key: `rkb-fioo007-gemini-live-cli-screening-mayak-20261229-2130-01`
- Launcher job_id: `f41b8398-8de2-4ed0-85e2-4697d2a45b53`
- Device: Маяк / desktop
- Delivery: `SENT`; model_status `started`; execution `started`
- model_started_at: `2026-12-29T21:26:08.077Z`
- chat_id: `6b342567-e0d4-83eb-acc1-14ab8dca3d25`
- chat URL: https://chatgpt.com/c/6b342567-e0d4-83eb-acc1-14ab8dca3d25
- Exact project selector: `handoff:src_9cf7ce2925e7496c25462183`
- Exact base/HEAD: `cd0c9384d60f316c5a47a7f4188ad3d590198951`
- Pre-edit workspace: detached, clean, staged/unstaged/untracked empty; tracked digest `1a1bc1204e50d15f429ff9aad9ef00b64f19e213ede37c736cc72e6d92d7d1d3`.
- Executor posted `[TASK CLAIM RKB-FIOO-007]` and `[CHANGE START]` together at Slack `1798579598.489939`, confirming exact workspace/base/digest and two-file scope.

Lifecycle: IN_PROGRESS. Reconcile only Launcher job `f41b8398-8de2-4ed0-85e2-4697d2a45b53`. Do not dispatch another attempt, use another workspace, or touch PR #8/FIOO-005/controller/Kaggle/PG/Dataset scope. FIOO sponsor retains integration and acceptance.



## Executor result and independent verification — 2026-12-29T21:34Z

**Executor result (child implementation only):**
- Launcher request / workspace key: `rkb-fioo007-gemini-live-cli-screening-mayak-20261229-2130-01`
- Job: `f41b8398-8de2-4ed0-85e2-4697d2a45b53`; chat `6b342567-e0d4-83eb-acc1-14ab8dca3d25`; model finished `2026-12-29T21:33:12.233Z`.
- Result Slack: `1798579988.320889`.
- Workspace: `handoff:src_9cf7ce2925e7496c25462183`.
- Branch: `chatgpt/rkb-fioo007-gemini-live-cli-screening-20261229`.
- Exact base: PR #8 source head `cd0c9384d60f316c5a47a7f4188ad3d590198951`.
- Commit/head: `70b4e0ca04d8cb50a77386ed9e99cf28977af3f2`; remote branch head independently read as the same SHA.
- Exactly two allowed paths:
  - `scripts/production/rkb_gemini_live_rkb_cli_screening.py`, Git blob `4c3739f32be7c97c92701a9914d708debb017a76`, content SHA-256 `5903c72c665a16dc8f84d36c47c17b45f7154db47a09b73a3821b67c141dc365`.
  - `tests/test_rkb_gemini_live_rkb_cli_screening.py`, Git blob `69a9c85b13998097ce8911abbecc176b68b82d84`, content SHA-256 `a1390f524d560f0c7c609ecb0e483fb1b99a703f36c519559f291e4dd44f2bb5`.
- Production net change +105 LOC (budget ≤120).
- PR #11: https://github.com/onedayonemasterpiece/rkb-comment/pull/11 — OPEN / DRAFT / UNMERGED, base/head exact as above; changed_files=2; PR #8 untouched.
- Executor focused test: `pytest -q tests/test_rkb_gemini_live_rkb_cli_screening.py -p no:cacheprovider` — exit 0, 1 passed, 0.10s; operation `op_38db75d18213386bc0b3a2ea`.
- Full mock path checked: post text → native `rkb_search` function call → shared CLI helper + mocked child → exact three-key request and UUID correlation → matching Live `function_result` → exact fixture evidence refs → idle → complete → completed. It asserts call_id/UUID separation, one child call, discarded audio and no SDK/provider construction.

**Independent sponsor-side verification (Global Driver; not product-role acceptance):**
- Pre-test readback: exact HEAD/branch as above, clean staged/unstaged/untracked state; tracked digest `95dbd3e90101330bb50a902eadf06b6ee959a2c2dff82ed784d1db0e594a0807`.
- Handler SHA-256 readback: `5903c72c665a16dc8f84d36c47c17b45f7154db47a09b73a3821b67c141dc365`, 5,055 bytes.
- Test SHA-256 readback: `a1390f524d560f0c7c609ecb0e483fb1b99a703f36c519559f291e4dd44f2bb5`, 5,537 bytes.
- Independent rerun of the exact focused command: exit 0, **1 passed in 0.05s**, operation `op_1e428f0d1ebb76df8486a4b6`.
- Post-test readback: same commit/head, clean staged/unstaged/untracked; tracked digest unchanged at `95dbd3e90101330bb50a902eadf06b6ee959a2c2dff82ed784d1db0e594a0807`.

**Disposition:** move task lifecycle to VERIFY. The FIOO sponsor still must explicitly review PR #11, the §6 added-element table, exact scope and mock-only acceptance boundary, then ACCEPT or REJECT. Do not mark DONE, merge or deploy before that disposition. No real Gemini Live/provider/controller/Kaggle/PG/Dataset acceptance is claimed.


## Sponsor review — concrete SDK cleanup mismatch (2026-12-29)

The original child result and its mock-only focused test were read back independently. The selected Google API is correctly Live Interactions v1beta WebSocket: Google's current Live skill documents discrete text input, native `function_call` / `function_result`, output transcript deltas, `interaction.status_update` with `idle`, and `session.complete()` followed by server completion. The relevant wire-event reference is https://github.com/google-gemini/gemini-skills/blob/main/skills/gemini-live-api-dev/SKILL.md (Wire Events Reference; verified 2026-12-29).

**Observed defect:** the current handler declares `LiveSession.close()` and unconditionally runs `await session.close()` in `finally`. The real Python SDK Live Interactions WebSocket session object `InteractionWebSocketConnection` in `google/genai/_interactions_websocket.py` (googleapis/python-genai current default-branch blob SHA `753d70a4e41962585586cd6bec0262650cf18a5f`) exposes `send`, `receive`, `complete`, `cancel` and `detach`, but no `close`. Its async context manager `InteractionWebSocketConnectionContext.__aexit__` performs cleanup by calling `detach()`. The official Live skill also documents `session.detach()` for the Live Interactions connection (reconnection section).

**Why the current test missed it:** `_FakeLiveSession` implements a synthetic `close()` method, so the focused mock test does not model the public SDK lifecycle. With the actual SDK session passed directly, the handler's `finally` raises `AttributeError` on success and may mask an earlier failure.

**Sponsor disposition:** PR #11 cannot be accepted as-is. A GitHub REQUEST_CHANGES review was rejected by GitHub because the authenticated repository owner is also the PR author (HTTP 422, `Review Can not request changes on your own pull request`). The same finding is recorded as a PR conversation comment: https://github.com/onedayonemasterpiece/rkb-comment/pull/11#issuecomment-8200700504.

## Corrective attempt — same task and Problem Key

Reopen this same RKB-FIOO-007 task (do not create a new Problem Key or alter the Live event contract). The corrective executor may modify only the two existing PR #11 files and must continue the existing PR branch from exact current head `70b4e0ca04d8cb50a77386ed9e99cf28977af3f2`:

1. Align the injected session Protocol and `finally` cleanup with the SDK's supported `detach()` lifecycle; do not introduce a wrapper unless an observed caller boundary requires one.
2. Update the session fake to expose the SDK-shaped lifecycle (including `detach`, not a synthetic `close`) and verify teardown after both a successful completed interaction and a failure event.
3. Preserve the existing text/function-call/function-result/transcript/idle/completed behavior, shared CLI helper usage, exact request and evidence validation. No SDK client creation, credentials, controller/provider calls, transport, retries, session registry, Kaggle/Notebook/PostgreSQL/Dataset/VK work.
4. Production diff should be a minimal rename of the cleanup API (target net production LOC 0; hard maximum +2). No new dependencies or files. The one distinguishing regression is that the SDK-shaped session fake has no `close()`, yet successful and failing handler paths both release it using `detach()`.
5. Run `pytest -q tests/test_rkb_gemini_live_rkb_cli_screening.py -p no:cacheprovider` on the exact new commit; record operation/exit/pass count, changed blob SHAs, branch/commit, and clean workspace readback. Push only the exact follow-up commit to the existing PR #11 branch; do not create another PR, merge or deploy.

The first child attempt remains preserved above. This is a new bounded corrective attempt under the same Problem Key, not independent product acceptance. FIOO sponsor retains integration/acceptance; real Gemini Live/controller/Kaggle/PG/Dataset same-turn acceptance remains outstanding.


## Corrective executor claim and CHANGE START — 2026-12-29T21:43Z

- Executor task claim / CHANGE START Slack ts: `1798580579.803619`.
- Exact task job `b3f1bf17-24e1-47df-ab22-f6e444c1a60e`; request/workspace_key `rkb-fioo007-live-session-detach-mayak-20261229-2340-01`; model started `2026-12-29T21:41:39.820Z`; chat `6b34290c-e4a8-83eb-8534-81a1be1edbe6`; device desktop/Маяк.
- Fresh isolated project selector `handoff:src_3c302b50c993710785e25816`; exact detached HEAD/base `70b4e0ca04d8cb50a77386ed9e99cf28977af3f2`; clean pre-edit, no staged/unstaged/untracked/conflicts; tracked workspace digest `95dbd3e90101330bb50a902eadf06b6ee959a2c2dff82ed784d1db0e594a0807`.
- Permitted paths remain exactly `scripts/production/rkb_gemini_live_rkb_cli_screening.py` and `tests/test_rkb_gemini_live_rkb_cli_screening.py`. No source result/test receipt observed yet.
- Canonical registry transition to IN_PROGRESS: commit `66e32bf798a404da79273ffc3549f021d8438858`, new registry blob `80dce961ff2c8819c3cf795d5f52f1467c6afdcb`.

## Corrective dispatch receipt — 2026-12-29T21:40Z

- Same task / Problem Key: RKB-FIOO-007 / inference.gemini-live.rkb-cli-screening-handler.
- request_id and workspace_key: `rkb-fioo007-live-session-detach-mayak-20261229-2340-01`.
- Launcher job_id: `b3f1bf17-24e1-47df-ab22-f6e444c1a60e`.
- Device: Маяк / `desktop`.
- First readback: `status=queued`, `execution=not_started`, `chat_id=null`; workspace not yet allocated/confirmed. Observe this exact job and do not duplicate.
- Registry CAS intent and post-start transition are recorded on canonical `main`; registry commit `2c45735617dcbf1b0557b0d87a2d53e528c18c76`.
- Executor instructions: continue the existing PR #11 branch at exact head `70b4e0ca04d8cb50a77386ed9e99cf28977af3f2`, allocate a new keyed empty-patch handoff and touch only the existing handler/test files. Old workspace remains exclusive to the first attempt.


## Sponsor acceptance — corrective SDK lifecycle fix (2026-12-30)

**Disposition: ACCEPTED — RKB-FIOO-007 is DONE as mock-first supporting code only.** FIOO sponsor reviewed the exact published PR-head commit and its two-file diff. This is not live Gemini Live/provider/controller/Kaggle/PG/Dataset acceptance.

- Sponsor window/job: `09f3e070-0a02-4583-b8e5-0afe018e248b`; FIOO-only role claim Slack `1798584136.034079`; sponsor acceptance comment on PR #11: https://github.com/onedayonemasterpiece/rkb-comment/pull/11#issuecomment-8202305167.
- Corrective executor request: `rkb-fioo007-live-session-detach-mayak-20261229-2340-01`; job `b3f1bf17-24e1-47df-ab22-f6e444c1a60e`; chat `6b34290c-e4a8-83eb-8534-81a1be1edbe6`; device desktop/Маяк; original task claim/CHANGE START Slack `1798580579.803619`. Launcher status lookup for this old job now returns `Job not found`; the chat remains visible as a SENT delivery. This is not used as acceptance evidence.
- The executor publication report says its model job reached terminal BLOCKED at the publication stage. The artifact was subsequently published independently to the **existing** PR #11 branch using a Git data commit and expected-old-head CAS; no new PR and no branch force rewrite.
- Exact PR #11 branch head: `6602f724800dd9b223e16c89f7430b9b7b348013`; parent `70b4e0ca04d8cb50a77386ed9e99cf28977af3f2`. Exact changed paths only:
  - `scripts/production/rkb_gemini_live_rkb_cli_screening.py`, blob `0c1f6ddcca2c2dce68c35db0629368717f353bd0` — `LiveSession.detach()` and `await session.detach()`; no `close()`.
  - `tests/test_rkb_gemini_live_rkb_cli_screening.py`, blob `413010dc9d239fb8a99b7056b15a8fdc6fae5c06` — SDK-shaped fake exposes detach only; explicit failure-path test verifies detach exactly once. Success path also asserts one detach.
- Corrective production patch is two API-name substitutions, net production LOC 0; no new file/dependency. Existing CLI process/UUID correlation, one-call boundary, evidence validation and idle→complete→completed contract remain unchanged.
- Exact focused command: `pytest -q tests/test_rkb_gemini_live_rkb_cli_screening.py -p no:cacheprovider`; exit 0, **2 passed**; operation `op_55a859acc0330afb2b4faae9`, job `job_2161bfbeda71dba714ba9755`. The two published blob SHAs were fetched at the exact PR head and match the corrected content.
- PR #11 remains OPEN / DRAFT / UNMERGED; PR body has been corrected to report detach and the two-test receipt; sponsor ACCEPTED comment is `8202305167`. No merge/deploy.
- The old corrective handoff `handoff:src_3c302b50c993710785e25816` remains preserved; its staged changes were not cleaned/reset after publication. Do not reuse or clean it.
- **Not accepted here:** live Gemini Live API call/spend, shared-controller authorization/accounting, Kaggle co-location, real Dataset-backed passage/source result or same-turn production acceptance. FIOO-005 remains separately DISPATCHED / execution UNKNOWN; no resend. Standard Gemini and Gemma same-turn paths remain required. Overall `goal_done=false`.


## Downstream mainline integration — RKB-FIOO-016 (2026-12-31)

The FIOO-016 supporting-code slice has been completed on canonical `main` without merging or retargeting this PR. Integrated commit `f5863359cc2d838e24bd8d79c2b9a9c1fb062881` is an ancestor of current default main `bfb2f89bf70fecb0901fd17e743cc6297faa452c`. The exact handler and test blobs remain `0c1f6ddcca2c2dce68c35db0629368717f353bd0` and `413010dc9d239fb8a99b7056b15a8fdc6fae5c06`; current-main helper/CLI/fixture inputs were independently checked unchanged. Focused test on the source-equivalent current-main tree passed: `pytest -q tests/test_rkb_gemini_live_rkb_cli_screening.py -p no:cacheprovider`, exit 0, 2 passed in 0.14s, operation `op_96e280397e37d2106fcf3f38`, job `job_2e0303e9a5155eee8a041794`. No provider, controller, Notebook, Kaggle, Dataset, DB, SQL or VK call was made. This closes the downstream source-port acceptance only; FIOO-015 still owns Live provider/controller usage and Main same-turn runtime acceptance. PR #11 remains OPEN / DRAFT / UNMERGED; its old shared-CLI branch must not be merged as a whole.