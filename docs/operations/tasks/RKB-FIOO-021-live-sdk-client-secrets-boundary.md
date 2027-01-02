## CURRENT OVERRIDE — 2027-01-02T08:40Z — DONE: linked unavailable-SDK regression accepted

This supersedes the pending-acceptance statements below. The source factory and original success/missing-key tests were merged in PR #23; the linked RKB-FIOO-022 test-only follow-up now supplies the required missing-SDK/non-callable-Client regression and has been merged/read back. FIOO-021's exact packet acceptance is complete. The separate Main Live runtime acceptance remains owned by FIOO-015.

**Accepted delivery chain**
- FIOO-021 source/helper PR #23 merge: ad150d1c0dbc8fe94a62c32f6a14b1dbec7ab97b. Exact production main blob: 1513ad564752cdcfa4d44645dce4f96bc3017ac6. Its original success/missing-key test blob: dac0ae142102453ed8ece3d06facc3b8f312be1f.
- Linked FIOO-022 test PR #24 merged by squash: 93f26f20814f92aa491cef31312f4e3a939d254d. Tested candidate head: 7344187bfe31bdbc07318d02050b4db8475b758d. Only changed path is tests/test_google_ai_live_sdk_client.py; merged-main blob 8762e586b1359074b101e6098e63957b4a3a5623 is byte-identical to the tested candidate.
- FIOO-022 focused regression operation op_a6d898de921c5af8576454e5: exit 0, 3 passed in 0.65s. It tests absent modern SDK and non-callable Client, checks ProviderError(provider_sdk_unavailable, retryable=false), and proves no fake constructor call. Original FIOO-021 focused PR-head op_8062ea94ae1dd8bdef303f97: 1 passed; broad op_c8e49fce3174465b3068cb08: 51 passed, 2 skipped.
- FIOO-022 child job 1da18017-bd10-4be8-8fca-68120e928f70; chat 6b38b433-7e00-83eb-b4a9-427369b3af2d; claim/change start Slack 1798878364.535659 / 1798878366.405819; result/release 1798878839.920229 / 1798878841.589999.

**Disposition and boundaries**
- Registry task RKB-FIOO-021 is DONE. This closes only the source/client construction prerequisite.
- RKB-FIOO-015's real Main Live Interactions v1beta same-turn result remains a separate runtime acceptance; FIOO-020's Main Notebook delivery dependency remains open and blocked by its verified managed-worktree routing/capacity issue.
- No real credentials/provider/Live request, Notebook/Main/Kaggle run, PostgreSQL/DB/Dataset/SQL, production SQLite, VK, deploy or publish occurred for this linked test acceptance.
- Product pipeline and one-time go-live acceptance remain incomplete; persistent goal stays enabled and goal_done=false.

---

## CURRENT OVERRIDE — 2027-01-02T03:43Z — PR #23 merged; linked test-only follow-up RKB-FIOO-022

This supersedes the 03:33Z same-task retry proposal. The first implementation child completed and released; its source and existing regression are merged. The remaining explicit fail-closed constructor case is now isolated as linked task RKB-FIOO-022 because the stable FIOO-021 Source Handoff cannot be safely re-staged at a new base after its branch commit.

**Verified FIOO-021 delivery**
- Canonical repo `onedayonemasterpiece/rkb-comment@main`; source merge commit `ad150d1c0dbc8fe94a62c32f6a14b1dbec7ab97b`; branch commit `bea25a020ca81fbe1602528ee696ff36671d261c`; PR #23.
- Exact main blobs: `google_ai/client.py` `1513ad564752cdcfa4d44645dce4f96bc3017ac6`; `tests/test_google_ai_live_sdk_client.py` `dac0ae142102453ed8ece3d06facc3b8f312be1f`.
- Child job `e8fcdcf0-28d7-43db-b881-c30f7415e8c8` completed at `2027-01-02T03:26:57.009Z`; child CHANGE RESULT `1798860410.947679`; explicit TASK RELEASE `1798860412.479409`.
- Focused PR-head pytest `op_8062ea94ae1dd8bdef303f97`: exit 0 / 1 passed / 0.22s. Broader suite `op_c8e49fce3174465b3068cb08`: exit 0 / 51 passed / 2 skipped. The merged regression covers successful fake construction and missing-key-before-construction.

**Remaining acceptance gap**
- The current owner correction at the 03:07Z override requires fail-closed behavior when the modern SDK import is absent or `Client` is non-callable. The production method contains that branch, but the merged regression does not exercise it. Do not waive this test requirement.
- The previous selector `handoff:src_bd2b6256fd9914a07bfd3b5b` is released, clean and committed at `bea25a020ca81fbe1602528ee696ff36671d261c`; its pinned original base is `0b946b25b6cc501187154218ab7b3c5b2eba89f5`.
- Same-task re-stage at a new base was rejected as workspace-key collision (op `op_595b6effed8c29b55764ecb1`); initial stage preflight also reported base unavailable before local fetch (op `op_526a7625fb90005494bf5d07`). Both migration attempts were rejected because the committed handoff HEAD no longer matches the pinned original base (ops `op_9b0fc1b1562ed22ac78582dc`, `op_53861850e8ad7ff62dd1bffc`). Recovery readbacks show no successor handoff or residual mutation. Do not reuse the old selector, replay these operations, or manufacture a migration patch.

**Linked follow-up / lifecycle**
- New task `RKB-FIOO-022`, Problem Key `inference.gemini-live.sdk-unavailable-constructor-regression`, is the smallest independent outcome: one offline test-only regression in `tests/test_google_ai_live_sdk_client.py`. It uses a new stable task key and its own clean Source Handoff. It depends only on the already-merged FIOO-021 source artifact `ad150d1c0dbc8fe94a62c32f6a14b1dbec7ab97b`, not on FIOO-021 task status; FIOO-021's acceptance depends on FIOO-022 completing. This keeps the graph acyclic.
- FIOO-021 remains `IN_PROGRESS` until FIOO-022's missing-SDK/non-callable-constructor regression is merged and read back. FIOO-015 remains `BLOCKED` until FIOO-021 is accepted; its own Main Live same-turn runtime acceptance remains separate and unproven.
- No production source change is permitted in FIOO-022. No real credentials/provider, Live session, Notebook/Main/Kaggle, PG/DB/Dataset/SQL/VK operations.

## CURRENT OVERRIDE — 2027-01-02T03:33Z — PR #23 merged; missing-SDK fail-closed test remains

This supersedes the 03:14Z child-in-progress lifecycle snapshot only. The first implementation child completed and released; the merged source is present on main. The task remains open because the exact offline regression does not exercise the unavailable-modern-SDK/non-callable-constructor branch required by the current task contract.

**Canonical delivery evidence**
- Repository `onedayonemasterpiece/rkb-comment@main`; merge/current HEAD at this read: `ad150d1c0dbc8fe94a62c32f6a14b1dbec7ab97b` (current main has since advanced through documentation/control-plane commits; re-fetch no-ref main before the next write).
- First child job `e8fcdcf0-28d7-43db-b881-c30f7415e8c8`, request `rkb-fioo021-live-sdk-client-20270102T0303Z-9e46fe13-r1`, chat `6b386a6a-90a8-83eb-b81a-2da30e3dfd0c`; model finished `2027-01-02T03:26:57.009Z`. Child CHANGE RESULT Slack `1798860410.947679`; explicit TASK RELEASE `1798860412.479409`.
- Branch commit `bea25a020ca81fbe1602528ee696ff36671d261c`; PR #23 merged at `2027-01-02T03:24:56Z`, merge commit `ad150d1c0dbc8fe94a62c32f6a14b1dbec7ab97b`. Exact main blobs: `google_ai/client.py` `1513ad564752cdcfa4d44645dce4f96bc3017ac6`; `tests/test_google_ai_live_sdk_client.py` `dac0ae142102453ed8ece3d06facc3b8f312be1f`. Both equal the tested branch blobs; only these two paths changed.
- Focused command `pytest -q tests/test_google_ai_live_sdk_client.py -p no:cacheprovider`: candidate operation `op_c7b48d8f434118a087b9d21e`, exit 0 / 1 passed / 0.48s; exact PR-head operation `op_8062ea94ae1dd8bdef303f97`, exit 0 / 1 passed / 0.22s. Broader suite operation `op_c8e49fce3174465b3068cb08`, exit 0 / 51 passed / 2 skipped. No merged-main rerun was performed; exact merged-main blobs match the tested PR head.
- The merged regression proves successful fake construction and missing-key-before-construction. It does **not** exercise `self.genai_new is None` or a non-callable `Client`, although the production helper has a fail-closed branch for those cases. The packet's current contract requires an explicit fake-backed unavailable-SDK/constructor negative case; do not waive it.

**Next attempt — same stable task / same Problem Key**
- Previous child and selector `handoff:src_bd2b6256fd9914a07bfd3b5b` are released/clean; no remaining writer.
- Return task to READY for one narrow follow-up. New attempt request key: `rkb-fioo021-sdk-constructor-negative-test-20270102T0332Z-e9210a39-r2`. Stage a fresh clean Source Handoff from the latest default main with stable task key `RKB-FIOO-021`; do not reuse the previous selector.
- New child may edit only `tests/test_google_ai_live_sdk_client.py`; production `google_ai/client.py` is already merged and must remain unchanged. Add fake-backed assertions for absent modern SDK and/or non-callable `Client`, proving fail-closed behavior before construction/provider interaction. Exact focused pytest must pass. No real credentials/provider call, no Live session, no Notebook/Main/Kaggle/DB/Dataset/SQL/VK work.
- After test commit/PR merge, compare exact merged-main test blob to the tested candidate; carry forward the passing receipt only if the relevant test/source/dependency closure is byte-identical. Then mark FIOO-021 DONE and unblock FIOO-015's separate runtime task. FIOO-015 runtime acceptance remains unsatisfied now.

## CURRENT OVERRIDE — 2027-01-02T03:14Z — child claim + CHANGE START verified; FIOO-021 IN_PROGRESS

This supersedes only the 03:10Z model-start-without-claim state. The exact implementation child has consumed the task and owns its two-file scope in the sole authorized handoff. This does not claim implementation completion.

- Canonical repo `onedayonemasterpiece/rkb-comment@main`; current main at the planner's fresh read before this update: `ced3f2a829af2418d608f7b035eda4f1d2af0ab6`. Registry transition commit `529991c7605abd3e883d2846bc74f6762d3dfa0e`, blob `30a197eec93ce9d39505c6046d7a0c3775d7cda4`; status `IN_PROGRESS / SUPPORTING_CODE / P0`.
- Exact child request `rkb-fioo021-live-sdk-client-20270102T0303Z-9e46fe13-r1`; Launcher job `e8fcdcf0-28d7-43db-b881-c30f7415e8c8`; chat `6b386a6a-90a8-83eb-b81a-2da30e3dfd0c`; model started `2027-01-02T03:09:42.184Z`.
- Child-authored task claim `[TASK CLAIM RKB-FIOO-021]` at Slack `1798859588.603439`; child-authored `[CHANGE START — RKB-FIOO-021]` at `1798859590.711479`. Active root `C0C8RT9JB2P / 1798653918.246599`.
- Sole authorized selector `handoff:src_bd2b6256fd9914a07bfd3b5b`; workspace `/home/dev/.local/share/openai-codex-mcp/handoffs/src_bd2b6256fd9914a07bfd3b5b/worktree`; detached HEAD/base `0b946b25b6cc501187154218ab7b3c5b2eba89f5`; digest `e150968136d31767c40e6479921c4ac926104e8066119d42404749d5593cb417`; initial clean scan, zero staged/unstaged/untracked/conflicts.
- Main drift is docs-only: main `ced3f2a829af2418d608f7b035eda4f1d2af0ab6` is 37 commits ahead of stage base; compare lists exactly 7 doc/control-plane/worklog paths, no allowed source path. Current `google_ai/client.py` blob remains `dba3f62b5441fefd5b61a6a83a2139daf1c61472`, identical to pinned stage; focused test still absent. The child is therefore authorized to proceed on this existing pinned handoff; do not create a second handoff or migrate it.
- Exact scope remains only `google_ai/client.py` and `tests/test_google_ai_live_sdk_client.py`; modern `self.genai_new.Client(api_key=key)` via existing `_get_api_key(self.default_env_var_name)`, local key handling, SDK-client-only return, fail closed, no legacy SDK fallback or session lifecycle. Focused offline pytest: `pytest -q tests/test_google_ai_live_sdk_client.py -p no:cacheprovider`.
- Both FIOO-015 registry views remain BLOCKED until FIOO-021's exact two-file source change is merged to canonical main and the focused regression is read back passing. No source diff, test, PR or merge is claimed at this point. FIOO-020 is the disjoint Notebook/test writer.

**Next action:** follow only this claimed child and selector; require exact two-file diff, focused test operation/exit/pass count, then review PR/checks and merged-main blob/test evidence. Do not unblock FIOO-015 on dispatch or source-branch status alone.

## CURRENT OVERRIDE — 2027-01-02T03:13Z — child task consumed; FIOO-021 IN_PROGRESS

This supersedes only the 03:10Z model-start-without-claim state. The child has now posted its own exact task claim and change-start in the active thread. This is verified task consumption, not code/test completion.

- Canonical repo `onedayonemasterpiece/rkb-comment@main`; current main at the latest fresh read: `ced3f2a829af2418d608f7b035eda4f1d2af0ab6`. Current registry row commit `529991c7605abd3e883d2846bc74f6762d3dfa0e`, blob `30a197eec93ce9d39505c6046d7a0c3775d7cda4`; status `IN_PROGRESS / SUPPORTING_CODE / P0`.
- Exact child request `rkb-fioo021-live-sdk-client-20270102T0303Z-9e46fe13-r1`; Launcher job `e8fcdcf0-28d7-43db-b881-c30f7415e8c8`; chat `6b386a6a-90a8-83eb-b81a-2da30e3dfd0c`; model started `2027-01-02T03:09:42.184Z`.
- Child-authored Slack claim `1798859588.603439`: `[TASK CLAIM RKB-FIOO-021]`, exact request/job/chat and sole selector `handoff:src_bd2b6256fd9914a07bfd3b5b`. Child-authored `[CHANGE START]` `1798859590.711479`: confirms observed root cause and isolated workspace.
- Child reports workspace path `/home/dev/.local/share/openai-codex-mcp/handoffs/src_bd2b6256fd9914a07bfd3b5b/worktree`, detached entry HEAD/base `0b946b25b6cc501187154218ab7b3c5b2eba89f5`, tracked digest `e150968136d31767c40e6479921c4ac926104e8066119d42404749d5593cb417`; clean, zero staged/unstaged/untracked/conflict paths, scan complete.
- Main moved to `ced3f2a829af2418d608f7b035eda4f1d2af0ab6` (37 commits ahead of staged base). Compare shows exactly seven documentation/control-plane paths only; neither allowed implementation path changed. `google_ai/client.py` current blob remains `dba3f62b5441fefd5b61a6a83a2139daf1c61472`, matching staged base; `tests/test_google_ai_live_sdk_client.py` remains absent (404). Child may proceed in the exact pinned source handoff: no path conflict, no second handoff or migration, and no need to rebase the active child before its bounded edit. Record this as docs-only Main drift, not as merged or refreshed source.
- Only writable paths: `google_ai/client.py` and `tests/test_google_ai_live_sdk_client.py`. Implementation still must use existing `_get_api_key(self.default_env_var_name)`, modern `self.genai_new`, callable `Client`, local `sdk.Client(api_key=key)`, SDK-client-only return; fail closed; no legacy SDK fallback or session lifecycle. Focused offline command: `pytest -q tests/test_google_ai_live_sdk_client.py -p no:cacheprovider`.
- FIOO-015 remains BLOCKED until FIOO-021's exact two-file source change is merged to canonical main and the focused regression is read back passing. No test, code diff, PR or merge is claimed yet. FIOO-020 remains the disjoint Notebook/test writer.

**Next action:** follow only this claimed child/workspace; inspect its two-file diff and focused test result when reported. Any new source-path movement on main requires fresh conflict analysis before integrating. Do not duplicate the child or mutate other workspaces.

## CURRENT OVERRIDE — 2027-01-02T03:10Z — executor model started; TASK CLAIM / CHANGE START not yet observed

This supersedes only the 03:09Z local-batch lifecycle state. A real desktop chat now exists and the model has begun reading/verifying the task, but formal task consumption is not yet established in the active coordination thread.

- Exact request `rkb-fioo021-live-sdk-client-20270102T0303Z-9e46fe13-r1`; Launcher job `e8fcdcf0-28d7-43db-b881-c30f7415e8c8`; desktop Маяк.
- Relay/Chrome local claim: `2027-01-02T03:08:21.706Z`. Model start: `2027-01-02T03:09:42.184Z`. Chat ID `6b386a6a-90a8-83eb-b81a-2da30e3dfd0c`; status `sent / model_status=started / execution=started`; first progress report: "Starting exact-scope RKB-FIOO-021 source handoff verification."
- The active Slack root read still contains no child-authored `[TASK CLAIM RKB-FIOO-021]` or `[CHANGE START]`. The prior parent reservation message includes these strings as instructions; do not mistake that parent message for child claim. Therefore the canonical registry lifecycle stays `DISPATCHED`, not `IN_PROGRESS`, and no source-write permission has been evidenced yet.
- Registry lifecycle readback commit `24d3d16b9389c2d14fe94b32207226475405d7cd`, blob `1ffd18a688c2f312b36cdf94a7e54aebdc1fdaaf`. The clean source handoff remains `handoff:src_bd2b6256fd9914a07bfd3b5b`; do not create or use another workspace.
- The exact implementation boundary remains the 03:07Z override: existing `_get_api_key(self.default_env_var_name)`; modern `self.genai_new`; callable `Client`; local `sdk.Client(api_key=key)`; SDK-client-only return; fail closed; no legacy SDK fallback or session lifecycle. Only `google_ai/client.py` and `tests/test_google_ai_live_sdk_client.py`.

**Next action:** inspect only chat `6b386a6a-90a8-83eb-b81a-2da30e3dfd0c` / job above for the child's exact task-specific Slack claim and CHANGE START. On proof, transition DISPATCHED→IN_PROGRESS and monitor only the two allowed files and focused fake-backed regression. Do not duplicate the live child and do not infer source progress from this initial message.

## CURRENT OVERRIDE — 2027-01-02T03:09Z — child locally claimed; still not model-started

This supersedes only the 03:06Z queued status. The child is not yet executing the task, and no source writes are authorized without its own TASK CLAIM + CHANGE START.

- Exact child request `rkb-fioo021-live-sdk-client-20270102T0303Z-9e46fe13-r1`; Launcher job `e8fcdcf0-28d7-43db-b881-c30f7415e8c8`.
- Status transitioned from Relay `queued` to `claimed` at `2027-01-02T03:08:21.706Z`, `local_batch=true`, desktop Маяк. Latest Launcher read still says `execution=not_started`, `chat_id=null`; it is preloaded into Chrome's durable local queue and may be waiting behind the current browser action. This is not a model delivery or task-consumption receipt.
- Canonical registry remains `DISPATCHED`; lifecycle row blob after this status correction `6f47d08644bd2e669839d2c8feb54741752a8dd6`, commit `4c1db8626239299fb5fb57c90efecb6f95995bc6`. Do not mark `IN_PROGRESS` until model delivery and child-owned `[TASK CLAIM RKB-FIOO-021]` + `[CHANGE START]` are both observed in the active Slack root.
- Keep the one reserved request and selector `handoff:src_bd2b6256fd9914a07bfd3b5b`; do not launch or create a duplicate while the local-batch entry remains live. If it expires unstarted, reconcile terminal job state, task registry and selector before a new reservation.
- Exact implementation boundary remains in the next lower 03:07Z override: modern `self.genai_new`, callable `Client`, local `Client(api_key=key)`, existing `_get_api_key(self.default_env_var_name)`, no legacy `google.generativeai` fallback, no Live session lifecycle or non-scoped paths.

## CURRENT OVERRIDE — 2027-01-02T03:07Z — FIOO sponsor resolved the exact SDK construction boundary

This supersedes only the phrase "supported Live SDK constructor" in the lower task text; the task ID, exact two-file scope, source handoff, dispatch request, budgets and acceptance criteria remain unchanged.

- Independent read-only FIOO sponsor review (Slack role claim `1798859093.273579`, result/release `1798859185.327039`) confirmed the canonical `google_ai/client.py` boundary: `GoogleAIClient.genai_new` lazily imports modern `from google import genai` and returns `None` if import fails (lines 1254–1263); the existing SDK construction idiom is `new_sdk.Client(api_key=api_key)` (line 3039); `_get_api_key()` (line 3377 onward) resolves through injected SecretsProvider first with the existing configured environment fallback; existing missing-key call sites raise terminal `ReservationError` (e.g. line 2073). No credential values were read.
- Required implementation shape: resolve via the existing `_get_api_key(self.default_env_var_name)`; obtain `self.genai_new`; require that the SDK object exists and `Client` is callable; keep the key local to `sdk.Client(api_key=key)`; return only that SDK-client instance. Fail closed if key, modern SDK import or callable constructor is missing, using existing exception conventions.
- Do NOT fall back to legacy `google.generativeai`; do not add a credential route, direct Monitor secret read, duplicate env/Kaggle/decryption logic, public credential parameter, key cache, retry, quota gate, dependency pin or state.
- Accepted FIOO-016 handler takes an already-open `LiveSession` and handles the native function_call/function_result + CLI invocation UUID + completion/usage path. It neither creates the SDK client nor opens a Live session. FIOO-021 owns only the private client factory; Live session creation, persistent Interactions v1beta same-turn behavior, Main/CLI/Dataset proof remain FIOO-015. No `aio.interactions` or session lifecycle code in this task.
- Offline test should inject a fake SecretsProvider and fake modern SDK object as `client._genai_new`; assert fake key reaches only fake `Client(api_key=...)`, method returns only the fake SDK-client instance, and missing key/SDK constructor never calls the constructor. No real secrets/provider request.

Current task/job status remains DISPATCHED / queued: request `rkb-fioo021-live-sdk-client-20270102T0303Z-9e46fe13-r1`, Launcher job `e8fcdcf0-28d7-43db-b881-c30f7415e8c8`; no model start, child claim or source change is established. Preserve the exact existing selector `handoff:src_bd2b6256fd9914a07bfd3b5b`; do not duplicate while this request remains queued.

## CURRENT OVERRIDE — 2027-01-02T03:06Z — FIOO-021 dispatched; Launcher child remains queued

This supersedes only the 03:01Z READY/handoff next-action state. The implementation is not yet consumed or started; do not infer code progress, test results or task completion from the queue receipt.

- Canonical target `onedayonemasterpiece/rkb-comment@main`; last verified HEAD at this update is `ffc8b3d7c1d445b810e9646e8fb8e0eab3ce7411`. Registry blob `704044b1fc560733ab621143e41d35a9c4ebcd7e`; FIOO-021 row is `DISPATCHED / SUPPORTING_CODE / P0`.
- Stable request ID: `rkb-fioo021-live-sdk-client-20270102T0303Z-9e46fe13-r1`. Atomic READY→DISPATCHED reservation used registry blob `8f08cd2f0eda37c3888e513aab7b3c5b2eba89f5`; reservation commit `50107883275070279eaf4d2009c5077ad9616d77`; job-ID readback commit `9197f6c1dbbf5e35c1d509fd23ea972adbeaaaa4`; current row blob `704044b1fc560733ab621143e41d35a9c4ebcd7e`.
- Task-specific Slack reservation/claim record is `1798859024.820439`; planner PLAN_ADVANCE result is `1798859181.411909`; active thread root remains `C0C8RT9JB2P / 1798653918.246599`.
- Child job `e8fcdcf0-28d7-43db-b881-c30f7415e8c8` was accepted by Relay at `2027-01-02T03:04:02.086Z` on desktop Маяк, but repeated latest status reads still report `queued`, `execution=not_started`, `chat_id=null`. No `[TASK CLAIM RKB-FIOO-021]` or `[CHANGE START]` from the child has been observed. Executor consumption is UNKNOWN; no source writes are authorized until the child task claim and CHANGE START appear.
- Exact Source Handoff remains `handoff:src_bd2b6256fd9914a07bfd3b5b`, stage op `op_aff8fb7af2f0e8a5df4c9dea`, exact base `0b946b25b6cc501187154218ab7b3c5b2eba89f5`, baseOnly=true/reused=false, zero changed files, clean digest `e150968136d31767c40e6479921c4ac926104e8066119d42404749d5593cb417`. Keep using this selector only; do not create another attempt while the current request remains queued.
- The child implementation scope and acceptance are unchanged: only `google_ai/client.py` and `tests/test_google_ai_live_sdk_client.py`; re-use existing `_get_api_key()`/SecretsProvider; return only SDK-client object; offline fake regression; production net delta ≤35 LOC; test ≤100 LOC; focused command `pytest -q tests/test_google_ai_live_sdk_client.py -p no:cacheprovider`; no Notebook/Main/Kaggle/provider send/secret/DB/Dataset/SQL/VK/controller/admission/dep-pin work.
- FIOO-015 remains BLOCKED until FIOO-021's exact two-file source change is merged to main and focused test passes on merged-main readback. FIOO-020 remains a disjoint Notebook/test writer. Owner contact zero; overall product acceptance and go-live remain unverified.

**Next action:** check only child job `e8fcdcf0-28d7-43db-b881-c30f7415e8c8`; keep DISPATCHED while queued. On exact child TASK CLAIM + CHANGE START, transition to IN_PROGRESS and monitor its test/diff/PR. If it reaches terminal failure or expires unclaimed, reconcile status and selector before any new reservation. Do not duplicate during a live/queued job.

## CURRENT OVERRIDE — 2027-01-02T03:01Z — clean task-keyed Source Handoff staged

This supersedes only the pending-staging next action above. FIOO-021 is now genuinely READY for an implementation child; this does not assert child consumption, code delivery, test success or Main runtime acceptance.

- Exact default-main base at stage: `0b946b25b6cc501187154218ab7b3c5b2eba89f5`. Local `origin/main` refreshed without checkout mutation: operation `op_c01d38829bb835f9ba43777f`, `checkout_updated=false`.
- Stable task key: `RKB-FIOO-021`; unique stage request key: `rkb-fioo021-live-sdk-client-20270102T0302Z-9e46fe13-r1`.
- Source Handoff stage succeeded: operation `op_aff8fb7af2f0e8a5df4c9dea`; exact selector `handoff:src_bd2b6256fd9914a07bfd3b5b`; base SHA matches `0b946b25b6cc501187154218ab7b3c5b2eba89f5`; empty patch SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`; `baseOnly=true`, `reused=false`, no changed files.
- Selector readback at `2027-01-02T03:01:27.903251Z`: detached HEAD equals the exact base; staged/unstaged/untracked/conflicts are all empty; `scan_complete=true`, `clean=true`, `changed_during_read=false`; tracked workspace digest `e150968136d31767c40e6479921c4ac926104e8066119d42404749d5593cb417`. `google_ai/client.py` is tracked, 159,272 bytes, SHA-256 `4ec51114a6f81006378efd7edc1a0456ca11a920a45e3010ac525b2c4a7b0c13`; target regression path is absent, ready to be added.
- Conflict check: the active FIOO-020 implementation writer owns only `notebooks/main/rkb-vk-comments-monitor.ipynb` and `tests/test_rkb_opencode_model_pool_history.py`. No current FIOO-015 implementation child is active; old FIOO-015 workspaces remain untouched. This task's two exact files do not overlap the FIOO-020 writer.
- Next action: atomic READY→DISPATCHED reservation against a fresh registry blob SHA, task-specific Slack reservation, and immediate desktop child start using request ID `rkb-fioo021-live-sdk-client-20270102T0303Z-9e46fe13-r1`. The child must make its own `[TASK CLAIM RKB-FIOO-021]` and `[CHANGE START]` before any source writes; only that proves task consumption.

# RKB-FIOO-021 — Private Gemini Live SDK client construction at the existing secret boundary

## CURRENT OVERRIDE — 2027-01-02 — separated source prerequisite for FIOO-015

This task owns the independently testable RKB source prerequisite only. It does not replace, complete or accept RKB-FIOO-015. RKB-FIOO-015 remains the consumer and owns the real Main Live Interactions v1beta same-turn result, Main runtime, Dataset evidence and final usage receipt.

### Observed problem and root cause

The canonical repository is `onedayonemasterpiece/rkb-comment@main`. At HEAD `5ba1366ac97d5bfee7cf27916f572801d38fd14c` (2027-01-02T02:45:36Z), `google_ai/client.py` is blob `dba3f62b5441fefd5b61a6a83a2139daf1c61472`. Its existing `GoogleAIClient._get_api_key()` uses the injected `SecretsProvider` first and the existing environment aliases as its current fallback. The class has no private Live SDK factory (`_build_live_sdk_client`); `tests/test_google_ai_live_sdk_client.py` does not exist on main (404).

The missing producer is narrowly the SDK-client construction boundary: the existing RKB GoogleAIClient can obtain its key through the established secret-provider method, but cannot yet construct and return the Live SDK client without pushing credential handling into a caller. The user-visible consequence is that a selected Live post cannot be serviced by the Main caller through the existing client boundary. This affects each Live-qualified post; it is not a request for a new credential system or a provider preflight.

The old FIOO-015 source dispatch is not a clean execution path: r1 (`6bf0e3b1-40c4-4685-a928-c7668bc30bd8`) ended blocked/released; r2 (`70a28f2d-ec84-4491-a857-fa6b6a266349`) was released at Slack `1798853556.552889` without source changes, branch, PR or commit; r3 (`96093ac9-4a4f-4f8a-a49f-86d4dbe3f8ad`) was blocked before delivery and has no child task claim or writes. The two-file candidate capture `src_04967b6d2cf145864a117f4a` is not bound to a stable task key. The existing stable FIOO-015 selector `src_9ab08bb3d36e4bf1a3bb3a43` contains four changed paths, including the Main Notebook and its materializer test; guarded migration to a two-path allowlist was rejected as `outcome_unknown` (`op_9de616e59c3988e32c3840a2`) and must not be replayed. A new task key is used here because the existing FIOO-015 workspace identity is occupied by a mixed, preserved handoff; old captures remain untouched.

### Scope

Only these two paths may change:

1. `google_ai/client.py` — add a private `GoogleAIClient._build_live_sdk_client` method that obtains the key through the existing `_get_api_key` / injected `SecretsProvider` boundary, uses it locally only to construct the supported Live SDK client, and returns only the SDK-client object. Preserve the existing key-source behavior. Fail closed if no usable key or required SDK constructor is available. Do not return, store, log, or expose key material to Monitor/caller code.
2. `tests/test_google_ai_live_sdk_client.py` — add a focused offline regression using fake SecretsProvider and SDK constructor objects. Prove the injected key is used only for SDK construction, the method returns the SDK client rather than the key, and the missing-key path fails before construction. Never use real credentials, environment secrets or provider calls.

### Dependencies and consumer

- Prerequisite: RKB-FIOO-014 (DONE) — RKB-owned GoogleAIClient package and SecretsProvider source are present on main.
- Consumer: RKB-FIOO-015 (Live Main same-turn runtime delivery). The dependency direction is **FIOO-015 depends on FIOO-021**. FIOO-021 does not depend on the FIOO-015 runtime outcome.
- The accepted FIOO-016 Live handler and FIOO-018 local multi-tool contract remain unchanged. No FIOO-019/shared standard Gemini/Gemma admission dependency applies to Gemini Live.

### Acceptance criteria

- The helper uses only the existing client key-resolution boundary; no new secret route, credential parameter from Monitor, state, provider/session registry, retry, fallback, environment lookup, key cache or logging path is added.
- The SDK constructor receives the key obtained by the existing client boundary; the only return value is the constructed SDK client. Missing key/constructor fails closed before any provider interaction.
- The regression is fully offline and proves both success and fail-closed behavior with fakes.
- Exact focused command passes on the task branch and is rerun against the exact PR head: `pytest -q tests/test_google_ai_live_sdk_client.py -p no:cacheprovider`.
- Diff contains only the two listed files. Production delta budget: at most +35 net LOC; test delta budget: at most +100 LOC. Report actual production/test LOC changes in the PR and explain any shortfall rather than exceeding the budget.
- The task executor owns its own merge into canonical `main` through the existing PR/check policy and verifies the exact merged-main blobs/test. No sponsor approval or second integration task is required.

### Non-goals and safety boundaries

No Notebook or Kaggle changes; no Main kernel push/run; no real Gemini Live session or provider request; no credential reads outside the existing fake-backed unit boundary; no controller/limiter/admission/accounting changes; no PostgreSQL, Dataset, production SQLite, SQL, VK, publishing, scheduler, package pin or dependency-manifest change. Live remains outside the common Gemini/Gemma limits framework and bounded by the existing application post budget. No change to one-selected-backend-per-post or FIOO-015 runtime acceptance.

### Distinguishing test and rollback

The single distinguishing regression must fail on current main because the helper/test are absent, then pass on the task branch. Use the existing test runner and fakes; no live service is needed. If review or merged-main verification fails, revert only this task's two-file commit/PR contribution; preserve all unrelated workspaces and historical FIOO-015 selectors.

### Immediate executable action

After this packet and registry dependency are present on main, create a fresh clean Source Handoff bound to task key `RKB-FIOO-021` at the exact current default-main HEAD. The executor must read root `AGENTS.md`, the first CURRENT OVERRIDE in `docs/operations/RKB_COMMENTS_HANDOFF.md`, this packet, and the devserver-simplicity skill before code changes. Then claim this exact task in the active Slack root, implement only the two files, run the focused regression, and integrate its own tested change under normal repository checks.

### Executor simplicity record

- Who notices / frequency: the Live same-turn Main caller, on every selected Live post before client construction succeeds.
- Concrete failure: the factory method and its test are absent on canonical main.
- Root: missing private client-construction method; the existing _get_api_key/SecretsProvider path is present and must be reused.
- No new persistent state, retry, cache, gate, transport, service, controller or fallback is authorized.
- PR description must include the devserver-simplicity §6 element table, net production/test LOC, deleted behavior (if any), deliberate non-additions, and the precise live visibility limitation (source merge is not Main runtime acceptance).
