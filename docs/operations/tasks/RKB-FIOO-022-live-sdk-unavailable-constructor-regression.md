## CURRENT OVERRIDE — 2027-01-02T08:39Z — DONE: PR #24 merged and exact test readback verified

This supersedes only the pending execution/integration state below. The task's required offline regression is implemented, tested, merged, and independently read back on the canonical default branch. The broader Gemini Live and Main pipeline runtime outcomes remain separate.

**Canonical delivery**
- Repository: onedayonemasterpiece/rkb-comment@main.
- Child request: rkb-fioo022-sdk-constructor-negative-test-20270102T0824Z-6662d7e6-r3; Launcher job: 1da18017-bd10-4be8-8fca-68120e928f70; chat: 6b38b433-7e00-83eb-b4a9-427369b3af2d.
- Child TASK CLAIM / CHANGE START: Slack 1798878364.535659 / 1798878366.405819; CHANGE RESULT / TASK RELEASE: 1798878839.920229 / 1798878841.589999.
- Existing selector only: handoff:src_7c5af525d0aa448339ec0d08. Candidate branch commit 7344187bfe31bdbc07318d02050b4db8475b758d. Test-only PR #24 merged by squash as 93f26f20814f92aa491cef31312f4e3a939d254d.

**Accepted change**
- Only path: tests/test_google_ai_live_sdk_client.py. Exact diff +24/-0 by retrieved PR diff; one parameterized test exercises absent modern SDK and non-callable Client.
- Each case asserts ProviderError(error_type="provider_sdk_unavailable", retryable=False) and zero fake constructor calls. Existing success and missing-key coverage remains.
- Candidate raw SHA-256: 73f8941aeef5fe76b4030ca042dd316f18d0965663af368617e3655dc2cc6277 (2,389 bytes).
- Focused command: pytest -q tests/test_google_ai_live_sdk_client.py -p no:cacheprovider; operation op_a6d898de921c5af8576454e5; exit 0, 3 passed in 0.65s, empty stderr.

**Canonical readback and policy**
- PR changed-filename API and PR diff show only the test file. The merged main Git blob 8762e586b1359074b101e6098e63957b4a3a5623 is identical to the tested candidate; production google_ai/client.py main blob 1513ad564752cdcfa4d44645dce4f96bc3017ac6 remains unchanged.
- Rulesets read returned []; commit statuses and PR/push workflow runs were empty. Child's repo-policy inspection found main unprotected with required checks disabled. Branch-protection read to this integration returned 403; do not claim CI success or bypass.
- No provider/credential/Live/Kaggle/Notebook/DB/Dataset/SQL/VK/deploy/publish action occurred.

**Disposition**
- RKB-FIOO-022 is DONE for its exact offline regression outcome only.
- Linked parent RKB-FIOO-021's remaining acceptance dependency is satisfied; its source/helper and original success/missing-key tests were already merged by PR #23. FIOO-021 can close.
- RKB-FIOO-015 Main Live same-turn runtime acceptance remains separate and blocked by RKB-FIOO-020. Do not treat this unit test as provider or Main runtime acceptance.
- This is not completion of the RKB COMMENTS product goal; goal_done=false.

---

## CURRENT OVERRIDE — 2027-01-02T04:05Z — corrected r2 route verified; same existing handoff, no new workspace

This supersedes the first child's 04:00Z blocked result and the 03:47Z one-shot staging snapshot.

**Attempt 1 reconciled**
- Job `b62f8d13-e199-474a-9c0c-48f0f5e84d72`, chat `6b3874c8-96d0-83eb-a7f0-3da52cf4e786`, request `rkb-fioo022-sdk-constructor-negative-test-20270102T0346Z-e9210a39-r1` finished `blocked` at `2027-01-02T04:00:12.662Z`, posted CHANGE RESULT + TASK RELEASE at Slack `1798862410.105879`. No file edits, tests, commit, PR or provider side effect. Do not retry that chat/job.
- The claimed missing capability was a wrong-route diagnosis. FIOO sponsor verified the top-level `mcp__Codex_DevCoveer__project_action` resolves the exact saved handoff selector and runs tests there. Baseline-only proof: op `op_d3cc30dd7457626c4d1009e1`, exit 0 / 1 passed / 0.17s; this is not candidate acceptance.

**Verified exact handoff route**
- Use top-level `mcp__Codex_DevCoveer__project_action` with `project="handoff:src_7c5af525d0aa448339ec0d08"` for all file reads, writes and tests. Do not use `direct_ops_v2` project_action against the canonical root; do not use the canonical root checkout.
- Exact selector remains clean at HEAD/base `7130cd9def221011f54b090bdac0878cad69f1c6`, tracked digest `0605242c3d7de2daba96ead0e3e6a33a1db62c8bdaa32bd0b2f168800be9c15d`.
- Only writable file: `tests/test_google_ai_live_sdk_client.py`; baseline raw SHA-256 `4c780baec7f8c4a789c4c9518a3fa5de3d9d67772e0f94cdc9b3eb19b0df2f36`, 1,505 bytes. Production `google_ai/client.py` raw SHA-256 `5c09683fa33d38e6f9a87deeed30d051d6cea75ee203d8bd6ba2c258daca3a59`; immutable.
- For the edit use action `text_edit` on that exact path with `expected_sha256` equal to the baseline test SHA, `expected_head` equal to the handoff HEAD and `expected_workspace_digest` equal to the clean digest above. After editing, read back `git_state`, `file_sha256` and the one-file diff using the same selector.
- Run `pytest -q tests/test_google_ai_live_sdk_client.py -p no:cacheprovider` through the same top-level `project_action` selector with `action.kind="run_tool"`, `tool="pytest"`, and the refreshed post-edit `expected_head` / `expected_workspace_digest`. Verify the PR diff is exactly this test file against current main; the source/test paths are unchanged by the docs-only main advances.

**Attempt 2 — already reserved by FIOO sponsor**
- Stable Task ID `RKB-FIOO-022`; request ID `rkb-fioo022-sdk-constructor-negative-test-20270102T0402Z-4b9fd164-r2` is the sponsor's READY→DISPATCHED reservation. The registry row is authoritative; this packet does not start or duplicate the child.
- FIOO sponsor window `4b9fd164-365f-4dcc-ba94-d648eb20c142` owns the single immediate desktop child start. New child must post a fresh TASK CLAIM + CHANGE START in the active root before editing; no new workspace, migration, re-stage or second task.
- Add fake-backed cases for `self.genai_new is None` and a non-callable `Client`, assert existing `ProviderError` and zero constructor calls. Fake key only; no real secret/provider. Production delta 0. After focused test, commit/push only the test file, open/merge the PR, verify merged-main test blob equals the tested candidate, then post CHANGE RESULT and TASK RELEASE.
- FIOO-021 remains IN_PROGRESS and FIOO-015 BLOCKED until this regression is merged and read back.

## CURRENT OVERRIDE — 2027-01-02T03:47Z — clean task-keyed Source Handoff staged; READY for one-shot dispatch

- Canonical repo `onedayonemasterpiece/rkb-comment@main`; exact no-ref base `7130cd9def221011f54b090bdac0878cad69f1c6`.
- Stable task key `RKB-FIOO-022`; child request ID `rkb-fioo022-sdk-constructor-negative-test-20270102T0346Z-e9210a39-r1`; staging request key `rkb-fioo022-sdk-constructor-negative-test-20270102T0346Z-e9210a39-r1-stage`.
- Source Handoff stage operation `op_23fbe9ffd7430681692a75e9`; selector `handoff:src_7c5af525d0aa448339ec0d08`; base-only empty patch SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`; no changed files.
- Exact selector readback: detached HEAD/base `7130cd9def221011f54b090bdac0878cad69f1c6`; clean, zero staged/unstaged/untracked/conflicts, scan complete; tracked workspace digest `0605242c3d7de2daba96ead0e3e6a33a1db62c8bdaa32bd0b2f168800be9c15d`.
- Pinned source `google_ai/client.py` raw SHA-256 `5c09683fa33d38e6f9a87deeed30d051d6cea75ee203d8bd6ba2c258daca3a59`; sole writable test `tests/test_google_ai_live_sdk_client.py` raw SHA-256 `4c780baec7f8c4a789c4c9518a3fa5de3d9d67772e0f94cdc9b3eb19b0df2f36`.
- The current test covers successful construction and missing-key fail-closed. Add only the missing-SDK and non-callable-Client fake negative cases. Expected existing exception is `ProviderError` (see `google_ai/client.py` factory and `google_ai/exceptions.py`); the constructor must not be called in either failure case.
- No child job has started yet. Next: atomic READY→DISPATCHED registry reservation, task-specific Slack reservation in the active root, then immediate desktop `chatgpt_start` with this exact request ID. Child must post its own TASK CLAIM + CHANGE START before edits.

# RKB-FIOO-022 — Offline regression for unavailable Gemini Live SDK constructor

**Problem Key:** `inference.gemini-live.sdk-unavailable-constructor-regression`

**Type / priority:** SUPPORTING_CODE / P0

**Sponsor:** FIOO

**Status:** DISPATCHED (registry is authoritative; sponsor retry r2 is queued)

## Observed problem and root cause

RKB-FIOO-021 merged the private Live SDK-client factory in PR #23. Canonical source is already on `onedayonemasterpiece/rkb-comment@main` at merge commit `ad150d1c0dbc8fe94a62c32f6a14b1dbec7ab97b`. The factory obtains the key through the existing `_get_api_key(self.default_env_var_name)`, checks the modern `self.genai_new` SDK and callable `Client`, and fails closed if the SDK constructor is unavailable.

The merged offline regression proves successful fake construction and missing-key-before-construction, but it does not exercise `self.genai_new is None` or a non-callable `Client`. This leaves the explicitly required unavailable-SDK/constructor fail-closed branch without a distinguishing regression. The defect is test coverage, not missing production behavior.

**User-visible consequence:** a future change could accidentally call through an unavailable SDK constructor or stop failing closed without a test catching the regression. This is a prerequisite to closing FIOO-021's acceptance and then allowing FIOO-015 to consume the client factory; it does not itself prove or perform Live runtime behavior.

## Dependencies and downstream

- Source prerequisite is the already-merged FIOO-021 artifact: PR #23 / merge commit `ad150d1c0dbc8fe94a62c32f6a14b1dbec7ab97b`; `google_ai/client.py` main blob `1513ad564752cdcfa4d44645dce4f96bc3017ac6`. No dependency on FIOO-021 task status is needed because the source commit is already present; this avoids a task-graph cycle.
- Linked parent acceptance: RKB-FIOO-021 remains IN_PROGRESS and depends on this follow-up for its final missing-SDK/constructor regression criterion.
- Downstream consumer: RKB-FIOO-015 depends on accepted FIOO-021. FIOO-015 remains a separate RUNTIME_DELIVERY task and owns real Main Live Interactions v1beta same-turn behavior, Dataset evidence and usage receipt.

## Exact scope

Only `tests/test_google_ai_live_sdk_client.py` may change.

- Use the existing fake SecretsProvider and a fake key; do not read environment secrets.
- Add a small parameterized or equivalent offline regression for both `client._genai_new = None` and an SDK object whose `Client` is non-callable.
- Assert the existing fail-closed `ProviderError` is raised before any SDK constructor/provider interaction; no fake constructor call may occur.
- Reuse the current production method and exception conventions. Do not change `google_ai/client.py`, dependency versions, configuration, prompts or product behavior.

## Non-goals / prohibited scope

- No production source changes; no new state, flags, retry, fallback, gate, cache, credential route or dependency pin.
- No legacy `google.generativeai` fallback.
- No Live session lifecycle, `aio.interactions`, Interactions v1beta request, Main Notebook/runtime, Kaggle push/run, provider call, credential/secret read, PostgreSQL/SQL/DB/Dataset/SQLite access, VK action, deploy or publish.
- No edits to any file other than `tests/test_google_ai_live_sdk_client.py`.

## Distinguishing test and acceptance

Run exactly:

```bash
pytest -q tests/test_google_ai_live_sdk_client.py -p no:cacheprovider
```

Acceptance requires:
1. A fake-backed negative case for absent modern SDK and a case for non-callable `Client` both raise the existing `ProviderError`.
2. The fake SDK constructor is not called in either failure case.
3. The existing successful-construction and missing-key regression remain passing.
4. The focused command exits 0; record exact operation ID, exit code, pass count and duration.
5. The test-only commit is merged to canonical `main`; read back the exact merged test blob and verify it equals the tested candidate. Reuse unchanged test/source closure evidence only when the exact relevant blobs are identical.
6. Explicit child CHANGE RESULT and TASK RELEASE are posted in the active Slack root.

## Executor packet

- One task-specific ChatGPT one-shot child on desktop; no persistent-goal self-execution and no duplicate child.
- Fresh clean Source Handoff with stable task key `RKB-FIOO-022`, based on the exact latest no-ref default-main SHA recorded at dispatch. Child may write only the test file above.
- Before code work, read current root `AGENTS.md`, the first CURRENT OVERRIDE in `docs/operations/RKB_COMMENTS_HANDOFF.md`, this packet, and [devserver-simplicity](https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md).
- Person-level goal: protect each Live-qualified post from a regression in the private SDK factory's fail-closed boundary. Concrete failure: missing modern SDK/non-callable constructor currently has no dedicated regression. Root cause: test fixture covers only missing key. Keep production delta 0; test-only net addition budget <=30 lines; one distinguishing parameterized test.
- Before PR, include the devserver-simplicity §6 table, net production/test lines, what was deliberately not added, and how the result is visible to the user (the merged regression, not live provider operation).

## Risk, access, cost and rollback

- Risk is limited to a deterministic offline unit test. No credentials, external provider, network, billing, Notebook, database, Dataset or VK permissions are needed.
- Rollback is a revert of the single test-only commit; production source is untouched.
- If the expected exception differs, inspect existing exception conventions and report the exact mismatch; do not change production code or weaken the assertion in this task.
- Next action: stage the task-keyed handoff from the latest default main, reserve READY→DISPATCHED against the current registry blob SHA, post the task-specific Slack reservation, and start the child immediately.

