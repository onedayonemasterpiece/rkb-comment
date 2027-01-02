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

**Status:** DISPATCHED (registry is authoritative)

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

