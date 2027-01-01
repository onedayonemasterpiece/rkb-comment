## CURRENT OWNER CORRECTION — 2027-01-02 — controller ALLOW/DENY is sufficient; no separate price-field investigation

The earlier Class-C finding below is retained as source evidence only: ReserveResult and the limiter capability surface do not contain a price/free-tier/billing field. That absence is not an unresolved blocker. The owner's policy is that the existing shared cross-project limits framework is the sole admission authority for standard Gemini and Google Gemma. Its ordinary request-level ALLOW (ReserveResult.ok=true / existing google_ai.reserve_ok receipt) authorizes the corresponding provider request; DENY/LIMIT suppresses the send. Do not require another non-secret zero-cost receipt, a separate free_tier/price field, billing-project lookup, alias mapping, owner attestation, or a further investigation.

Keep the one standard request path: existing shared GoogleAIClient.generate_content_async owns reserve/admission → mark-sent → provider send → usage/finalization. Do not make a manual/speculative reservation before it, double-reserve, create a local gate, or bypass the client. The no-paid-inference constraint remains delegated to the framework's configured policy. Source wiring, importability and mock allow/deny tests are permitted before provider traffic; a real send occurs only in the ordinary value-bearing Main cycle after ALLOW. Gemini Live stays outside this framework.

**Disposition.** The current source/package composition and focused offline regression already exist on canonical main; FIOO-019 remains IN_PROGRESS for the integrated Main runtime evidence. Its remaining acceptance is consumed through FIOO-010/FIOO-011's real Main caller results and correlated shared-controller receipts. Do not create another policy investigation or hold implementation on price metadata. FIOO-010 is READY but must take the single Main Notebook writer only after active FIOO-020 child dd8855bc-a06a-47cb-bf69-152339ea7e3e releases it. FIOO-011 remains DRAFT until that shared caller is integrated. Preserve all prior evidence and attempts.

---

## CURRENT POLICY-READBACK RESULT — 2027-01-01 — shared GenerateContent controller exposes quota, not price eligibility

**Selection / consumer decision.** Task-lane window/job `6ee75d9c-414b-4b0f-839d-8a8d3065c3c6` claimed only this bounded read-only Class C discriminator at Slack `1798839438.733219`. Question: does the already-materialized shared Google AI admission authority expose a non-secret zero-cost/billing eligibility proof that the FIOO-010/011 callers can consume? The answer changes whether a standard Gemini/Gemma provider send can be safely authorized under the existing no-paid-inference constraint. Canonical selection snapshot: RKB `main` HEAD `f6c7e21c0f623287d6dd8d5e5c18a90e10651b54`; registry blob `40988b559a1c7caf511bb95b343029b1fdcf307a`; this packet prior blob `a2a6f93b54bdd8a916664c153fb62e31c9283308`. Product Plan `2636985efadc31a56bfeb3b328ecc3befce0fdd1`; lifecycle `7ed169bac17586009ba9d404c05210e9f73060a4`; root `AGENTS.md` `d6157060c9d594947886be0b2e626ad592a67405`; first Handoff CURRENT OVERRIDE `c9fb6907acd4faeef87efc6f3672596cae2a6432`. Active root remains `C0C8RT9JB2P / 1798653918.246599`.

**Exact existing path, not a guessed sibling dependency.** RKB Main already contains the same `google_ai/client.py` blob `dba3f62b5441fefd5b61a6a83a2139daf1c61472` and `google_ai/limiter_supabase.py` blob `7d54d8a01ff49861bab333bf1274ba492b2c82de` as read-only reference `onedayonemasterpiece/events-bot-new@74db556851f7c8f88492f7671e9674fcb7de1305`. RKB's own `google_ai/__init__.py` factory blob is `f0781481b1729486dce87027838597778367cb5`; Main materializer/export evidence is already recorded above. The sibling was used only to trace the exact common implementation already materialized in RKB; no sibling write or dependency introduction.

**Real standard GenerateContent callers.** The current reference has real standard provider callers, not just a client/catalogue:
- `poster_ocr.py` blob `f6c1bfccaa33287ecdb6384f6e1b1099b1b4ec3c` builds `GoogleAIClient` with `build_google_ai_limiter_supabase_client(...)`, then calls `generate_content_async`.
- `video_announce/poster_overlay.py` blob `9a7aabbd78c88fc874921a35d76cf37e4ff710fb` uses the same limiter builder and calls `GoogleAIClient.generate_content_async`.
- In the common client, `generate_content_async` delegates to `_generate_content_result_async`; `_attempt_generate` calls `_reserve`, then `_mark_sent` before the provider call, then `_finalize` with provider usage and duration. Thus the shared framework is a genuine rate-limit admission and request-usage accounting path. `festival_web_research/runtime.py` is an Antigravity Interactions caller, not the standard GenerateContent path; it is not used as the proof here.

**Authoritative schema/result boundary.** The common client's `ReserveResult` contains only `ok`, key/account selectors, minute/day buckets, quota `limits` and `used_after`, `blocked_reason`, retry interval, `quota_scope`, limiter contract and bucket strategy. It has no price, cost, billing tier, free-tier or zero-cost eligibility field. The canonical SQL migration `supabase/migrations/20260731170000_google_ai_canonical_limiter_bootstrap.sql`, blob `490b186d654828286f2ba7be62be76f39ae7c964`, defines model RPM/TPM/RPD limits and key metadata (alias, env-var name, account, quota scope, active flag, priority); no price/billing entitlement column is present. Its read-only `google_ai_limiter_capabilities()` returns only limiter contract, project quota-scope dimension, lock dimension and counter aggregation. The mutating `google_ai_reserve()` returns quota admission plus `rpm/tpm/rpd` limits/usage and inserts reservations; it does not return billing eligibility. Later rolling-window and 2026-09-24 model-limit migrations continue to change quota limits/accounting only; they add no cost-policy interface. Source pins: rolling migration `c45662af81516f9acae9c70e58682f3c1b75d5d6`; full owner model-limit reconcile `2dc43dd48fc2729208c338da4a6b1ad5beee7324`; exact Flash-Lite reconcile `39c223249614fd3a38040aef82cf38d5d9fb40d9`.

**Decision / safety.** The existing shared controller is proven to provide project/model quota admission and post-request usage accounting. Its source contract does **not** prove a model or request is free; `ReserveResult.ok`, model quota rows, key alias or project quota scope must never be treated as price eligibility. This source-level check does not prove that no provider free tier exists or that no other authorized policy source exists: billing eligibility itself remains `UNKNOWN` until an existing authoritative non-secret policy/receipt establishes it. Do not probe by calling `google_ai_reserve` (it creates a reservation), do not call the provider, read secrets or query/write SQL, and do not add a second local controller/cost gate or fallback. No reserve RPC, provider send, SQL/DB/Dataset/VK action, Kaggle operation, source/test edit or test was performed in this window. Tests: 0. Product/runtime acceptance: unchanged / FALSE.

**Concurrent writer closure.** During this window, `RKB-MAIN-013` completed and explicitly released its cell-7 scope: CHANGE RESULT Slack `1798839520.019429`; canonical merge commit `b9880069d64587225da96945f85513058b423a15`; only `notebooks/main/rkb-vk-comments-monitor.ipynb` changed. Its registry status is now `DONE`; the former single-Notebook writer is released. This is a new post-selection fact, not a reason to duplicate MAIN-013 or change this FIOO-019 scope.

**Next execution decision.** Preserve this finding as a hard pre-send acceptance discriminator for existing consumers FIOO-010/011. The next task window must freshly check the current-main registry and current owner/selector before selecting the next P0 code task now that MAIN-013 released the Notebook. Standard provider sends remain prohibited until an existing authoritative non-secret zero-cost policy/receipt is available; implement caller/source prerequisites only within their packet and one-writer boundaries. FIOO-019 remains `IN_PROGRESS`; this source read does not complete runtime acceptance or create a new task.

---

## CURRENT IMPLEMENTATION OVERRIDE — 2027-01-01T20:11Z — factory materialization is now present; Main caller use remains absent

**Class C result / exact decision.** This is a new post-integration source discriminator, not a repeat of the 19:18Z materializer check. The prior FIOO-019 task-lane claim at Slack `1798823919.734769` was explicitly closed by its RESULT/HANDOFF at `1798824099.437349`. Since then, RKB-FIOO-010's accepted Main integration `55f16c84cf4f86192eebbb0d32f77bab4e5529fa` changed the Main Notebook source. This window's read-only claim is Slack `1798834306.493879`.

**Canonical source evidence.**
- Current repository remains `onedayonemasterpiece/rkb-comment@main`; no-ref HEAD at this check: `7b48f5ce7ba98c85d7c4ec36d5eba1eabbd4643b`. Registry blob at selection/check: `5fdd6b25cf224a3e421f7d62ccdf712aeebf4e0d`.
- Accepted package source `google_ai/__init__.py` is blob `f0781481b1729486dce87027838597778367cb5b`. It exports `build_rkb_google_ai_client`, which constructs `GoogleAIClient` with `build_google_ai_limiter_supabase_client(require_configured=True)`, `SecretsProvider()`, and fallback flags disabled.
- Main Notebook `notebooks/main/rkb-vk-comments-monitor.ipynb` is blob `fab21046c679345bd86962a189604cfa29ef8eca`. Cell 4 now pins that exact package blob, embeds the same factory implementation, and includes `build_rkb_google_ai_client` in `required_exports` / `RKB_GOOGLEAI_DELIVERY_IMPORTABILITY`.
- The bounded scan covered all 8 Notebook cells. The factory string appears only in the package-materializer cell 4; there are **zero** factory references or call sites in the other cells. Therefore the package is now materialized and importability-checked, but neither standard Gemini nor hosted Gemma constructs/uses the shared factory in Main's caller path.
- Current test source `tests/test_rkb_google_ai_notebook_materialization.py` is blob `bf283012b7c454379ac1b9e6e69ecf3b2769a38b`; it verifies package-factory composition/materialization only, not a live Main caller. Prior FIOO-019 package test receipts remain supporting offline evidence, not Main runtime acceptance.

**Consumer mapping / product decision.** The missing caller action belongs to existing consumers, not a new task:
- `RKB-FIOO-010` / standard Gemini is `IN_PROGRESS / RUNTIME_DELIVERY / P0`.
- `RKB-FIOO-011` / hosted Gemma is `DRAFT / RUNTIME_DELIVERY / P0`; its packet already identifies the accepted source-native originals and the normal shared-controller contract.
Both must use the existing FIOO-019 shared factory in their ordinary Main caller path, then prove same-turn handler → shared CLI → source-backed passage plus the ordinary shared reserve/call/finalize/usage path. Gemini Live remains outside this framework. No new Problem Key or duplicate task is justified.

**Runtime / ownership boundary.** Global Driver window `3d035034-1a3f-4a27-8106-076da3160ca9` owns RKB-MAIN-010 and the serialized Main Notebook/kernel. Its Slack heartbeat `1798834018.798889` records official DevCoveer Kaggle CLI push of version `/62` (project `rkb-comment`, profile `zigomaro`, exit 0; operation `op_83280cfb2f3ef7178a270c8f`, job `job_ef159571e49ca336ad8a0214`); the last reported same-kernel status is `QUEUED`. This window did not re-poll, fetch output, edit the Notebook, enter a workspace, push, run, cancel or interfere with that operation. Wait for its existing owner to terminally read back the exact run and release the one-Notebook writer before any FIOO-010/011 caller change.

**Provider safety.** FIOO-010's current planner override states that `reserve_ok` proves quota admission only, not zero-cost eligibility; no provider send is allowed until the existing shared authority's own policy or an authoritative non-secret controller receipt proves zero-cost eligibility. No secondary gate, direct key, alias rotation, speculative reservation, secret read or provider probe is permitted. Preserve UNKNOWN; no owner escalation.

**Class / accounting.** Selected Class C because the exact source integration changed the remaining consumer decision. Class A/B was not executable: all known standard Gemini/Gemma caller changes require the active serialized Main Notebook writer and its version-`/62` operation; FIOO-020's child is separately writing its own test-only scope; no independent supporting-code change is specified. Class D alone was lower precedence. This window changed no product source/test/Notebook paths, ran no tests, started no Kaggle/provider operation and produced no accepted runtime output. FIOO-019 remains `IN_PROGRESS / RUNTIME_DELIVERY / P0`; Main caller/runtime acceptance remains open.

**Next action.** After Main `/62` reaches terminal same-run readback and the Global Driver releases the Notebook writer, reselect the existing FIOO-010 consumer first against fresh main and exact task ownership. It should wire the already-materialized factory into the ordinary standard Gemini caller and add the packet-required distinguishing caller regression; then validate the real same-turn path only under the existing zero-cost shared-controller policy. FIOO-011 retains its own serialized slot after its dependencies and writer boundary are satisfied.

---

## CURRENT IMPLEMENTATION OVERRIDE — 2027-01-01T17:18:39.734Z — Main materializer does not yet deliver the accepted shared-client factory

**New exact consumer-side discriminator (Class C).** This is a source-read finding, not a Main runtime readback. Canonical repository is `onedayonemasterpiece/rkb-comment@main`; at this check GitHub main was `c96b01fb9431d0c6ad67ebd749bb0c9f1e8a0f0a`. The accepted FIOO-019 source remains commit `2a52dd6a5aeab3f31b2090b561f04f8fea2fd73b`, with current `google_ai/__init__.py` blob `f0781481b1729486dce87027838597778367cb5b`. That file exports `build_rkb_google_ai_client`, which constructs the required configured shared-limiter client and disables the existing fallback flags.

**Observed materialization mismatch.** Current Main Notebook `notebooks/main/rkb-vk-comments-monitor.ipynb` is blob `6b3a52a5b1f828dc307b9f3bc0f2886f7936989c`. Its `RKB_GOOGLEAI_SOURCE_PINS["google_ai/__init__.py"]` still pins old blob `fa8cb6a5373548313f481cc8a86c85ad18c91650`, not current accepted blob `f0781481b1729486dce87027838597778367cb5`. The corresponding embedded `RKB_GOOGLEAI_SOURCE_TEXT` is the older package implementation. The materialized-import `required_exports` tuple includes `GoogleAIClient` and other package symbols but omits `build_rkb_google_ai_client`. A bounded scan of all Notebook code-cell source found no reference/call to that factory. Thus the current Notebook bootstrap cannot materialize or verify the newly accepted factory; the offline FIOO-019 composition test is not evidence that Main's runtime can import or use it.

**Decision / consumer consequence.** This does not invalidate the accepted factory implementation or its offline tests; it identifies the remaining consumer delivery step. The existing Main standard-Gemini and hosted-Gemma caller tasks (`RKB-FIOO-010` and `RKB-FIOO-011`) must, within their single authorized Main Notebook writer, update the exact embedded `google_ai/__init__.py` source and pin to the current accepted blob, add `build_rkb_google_ai_client` to the required-export/importability check, and construct each standard Gemini/Gemma caller through that factory (or prove an exactly equivalent use of the same configured shared authority and fail-closed behavior). Their same-run evidence must still prove ordinary shared admission, usage/finalization correlation and provider call ordering. Gemini Live remains excluded. No new task was created because FIOO-010/011 are already the registered consumers and own the Main caller path.

**Ownership and execution boundary.** The current Handoff override identifies Main kernel `154177798`, version `/61`, last official status `KernelWorkerStatus.RUNNING` at `2027-01-01T17:02:53.616Z`; fresh Global Driver/Main-010 owner window `b5757190-88ff-40e5-bccc-98499f33c0fa` claimed exact runtime observation at Slack `1798823425.673069` and `RKB-MAIN-010` at `1798823449.030989`. This task window did not re-poll, edit the Notebook, enter a workspace, push, run, cancel or read Main outputs. The owner’s active operation and one-Notebook-writer boundary remain untouched.

**Class and close.** Selected Class C because this new source-pin/export mismatch changes the concrete next implementation action for the P0 FIOO-010/011 consumers. Class A/B was not immediately executable: all remaining P0 Main caller/materializer changes touch the same serialized Notebook/kernel path under the fresh Main owner and version-`/61` operation; FIOO-019's package factory and focused/full offline tests are already on `main`, and no separate supporting-code change was specified by the packet. Class D alone was lower precedence. Changed product source/test paths: none; this is a bounded source investigation only. Tests and runtime attempts by this window: 0. No new provider/controller/secret call, SQL/DB/Dataset write, VK action, sibling-repository access, PR, branch, merge or deployment. FIOO-019 remains `IN_PROGRESS / RUNTIME_DELIVERY / P0`; actual Main caller use and same-run runtime proof remain pending. Product and task-goal completion remain false.

**Next concrete action.** Once the existing Main owner has terminally read back `/61` and released the single Notebook writer, the next FIOO-010/011 consumer implementation must update the Notebook materializer pin/text/export and use the accepted factory before any standard Gemini/Gemma send, then validate one ordinary turn using the current shared-controller policy. No owner decision, additional credential or alternate source permission is required or requested.

---

## CURRENT IMPLEMENTATION OVERRIDE — 2027-01-01T14:10:42.839Z — claimed; offline source acceptance on main; runtime gate open

**Lifecycle: IN_PROGRESS.** Child task claim was posted to active Slack root `C0C8RT9JB2P / 1798653918.246599` at `1798812633.985719` (2027-01-01T14:10:33.985Z); child `[CHANGE START]` at `1798812642.839359` (14:10:42.839Z). Role is FIOO task executor only; FIOO sponsor-role ownership remains with the sponsor window.

**Exact workspace and candidate.** Only saved selector `handoff:src_5dc3909df29d4c1107700f9e`; detached base HEAD `2e6139db7e23526471b64175a92e304d0af94dcb`; pre-edit digest `b5d30ffe3474520cf79cd363c3d0d4b4d9c8c4090c7a4fd776327e7387a86860`; post-edit candidate digest `6c14cc0210f50ef6905544b93d214ea028a67777759c025ea0806e5b242aaa51`; no staged/untracked/conflict paths. Only task source/test paths changed.

**Implementation accepted on default main.** New exported package factory `build_rkb_google_ai_client(*, consumer, account_name=None, default_env_var_name="GOOGLE_API_KEY")` builds exactly one limiter via `build_google_ai_limiter_supabase_client(require_configured=True)`, injects that returned object, RKB `SecretsProvider()` and consumer/account identity into the existing `GoogleAIClient`, then disables the existing three fallback attributes. No request algorithm, new limiter/state/schema, retry, queue, service, worker or provider call was added. The single distinguishing offline regression sets all three fallback environment flags true and asserts the exact shared object, SecretsProvider injection, consumer/account/default env and three false instance flags. Existing allow/deny request-order tests were not duplicated or changed.

The exact tested source blobs are on `main` at corrective commit `2a52dd6a5aeab3f31b2090b561f04f8fea2fd73b`; intermediate commit `d98e8e7e34cfce91d25d772b3b5aa21e1821c4cd` was immediately corrected after an API read path masked the test fixture in a text payload. Final Git blob IDs `f0781481b1729486dce87027838597778367cb5b` and `f1bceb2a61d5324abb15d12dc0b26669f9e7418f` exactly match the two tested local handoff Git blob IDs. The final compare from pre-task main base `4a20e76408796d44ade35c66358e591602f2ca70` is limited to the two authorized code/test paths: `google_ai/__init__.py` +28/−1; `tests/test_google_ai_client_rkb.py` +37/−0 (net +64 lines).

**Focused offline verification on the exact candidate bytes.**
- `pytest -q tests/test_google_ai_client_rkb.py -k build_rkb_google_ai_client`: exit 0; `1 passed, 5 deselected in 0.13s`; operation `op_69292b17cc9cfedea1f13a14`.
- `pytest -q tests/test_google_ai_client_rkb.py`: exit 0; `6 passed in 0.18s`; operation `op_9228033054e055d8989fb415`.
- Exact tested Git blob IDs were verified against final main. No secret values were read, logged or printed. No model generation/provider request, DB/SQL/Dataset write, Kaggle operation, VK action, Main Notebook or Gemini Live change occurred.

**Remaining acceptance gate.** Task remains `IN_PROGRESS`, not DONE: the offline composition test proves the factory contract only; ordinary Main standard Gemini/Gemma caller evidence must still prove runtime use of the same shared admission authority. FIOO-015/Gemini Live and Main Notebook are excluded. Overall product goal remains `goal_done=false`.

---

## HISTORICAL DISPATCH SNAPSHOT — 2027-01-01T14:07Z — superseded by current claimed override

**Lifecycle at 14:07Z: DISPATCHED (historical; superseded by the current override above).** The previous first-live child `0c4bc337-fd84-4212-9408-4a221599b835` had no task-specific report since `2027-01-01T13:33:45.974Z`, zero model-action events/server receipts and no `[CHANGE START]`; its exact task claim/write reservation was released by recurring comments window/job `858cef71-1ef9-4a9a-b101-de445869a61f` at Slack `1798812241.637379` after exact-selector reconciliation. The later duplicate `26693551-5a91-4de3-b00d-18d94701ddb6` remains preserved as non-terminal/UNKNOWN but was explicitly parent-released at `1798810653.961339`; earlier attempt `67aa8daf-e7f3-4b89-916b-04a4e5689f33` remains preserved.

**Exact saved selector / side-effect reconciliation.** Continue only `handoff:src_5dc3909df29d4c1107700f9e`, stage op `op_6141ed05dc00b3f9915f26c2`, detached base/head `2e6139db7e23526471b64175a92e304d0af94dcb`. `source_handoff_list` at `2027-01-01T13:57:58.636481Z`: processScanComplete=true, active=false, clean=true, changedFiles=[], currentChangeCount=0. `git_state` at `2027-01-01T14:01:50.988834Z`: scan_complete=true, changed_during_read=false, clean=true, no staged/unstaged/untracked/conflict paths, tracked digest `b5d30ffe3474520cf79cd363c3d0d4b4d9c8c4090c7a4fd776327e7387a86860`. Stage op completed with base-only/empty patch. GitHub compare to latest main `e33df287260a9980db98fade0a3e0fddf616795f` showed 57 commits ahead / 0 behind, changed paths documentation-only; neither target source/test file changed. Existing read jobs `38849263-114f-45ff-8fd2-c7bd07e453ca` (read, no reply text) and `e31cdd5b-46d4-43be-a3ae-db40b742be25` (needs_review, no reply text) preserved.

**Current immediate child.** Stable Task ID remains `RKB-FIOO-019`. New request_id `rkb-fioo019-takeover-20270101T1403Z-858cef71`; Launcher job `0c688770-9aee-4cc2-b3f5-19d0f1a96a09`; chat `6b37b2a8-4aa8-83eb-9f11-8fc0dede51b8`. Confirmed status is `sent / model_status=started / execution=started`, with last report `2027-01-01T14:05:42.239Z`; progress says it is validating the existing selector before edits. Current status read shows zero model-action events and zero server receipts. No new child-specific task claim and no `[CHANGE START]` have been read back. This is delivery/model start, not confirmed task claim or source execution. Do not start a duplicate while live. The registry row is therefore `DISPATCHED`, not `IN_PROGRESS`.

**Write scope and immediate step.** After the child posts `[TASK CLAIM / TAKEOVER RKB-FIOO-019]` in active Slack root `C0C8RT9JB2P / 1798653918.246599`, transition row to `IN_PROGRESS`; after `[CHANGE START]`, it may modify only `google_ai/__init__.py` and `tests/test_google_ai_client_rkb.py`. Standard Gemini/hosted Gemma only; Gemini Live/FIOO-015 and Main Notebook excluded. Use the existing factory and distinguish only package composition; no direct provider send, secret/controller bypass, DB/Dataset/SQL/VK, no new workspace or cleanup. If no task-specific claim arrives within the 15-minute delivery boundary, reconcile exact job/workspace and guarded-return READY while preserving every attempt ID.

**Role sponsor remains FIOO.** Window/job `858cef71-1ef9-4a9a-b101-de445869a61f` took FIOO at Slack `1798812241.637379` and sent heartbeat at `1798812491.610139`. It explicitly released its own MAIN-010 task claim at `1798812418.695899`; separate Global Driver window `23ea4e74-009e-4911-a0f4-b7787065bda1` claimed MAIN-010 at `1798812405.010429`. No role transfer is implied by the FIOO-019 child task.

---

## Current owner correction — Gemini Live is explicitly out of scope

Gemini Live 1 is unlimited for this product at the provider-admission layer and is **not part of the common cross-project limits framework**. Do not add it to the shared framework, do not reserve a framework lease for it, and do not gate Live on paid/free, alias, project, quota, cost, or common-framework eligibility checks. Its operational volume is bounded by the RKB application's existing per-cycle post workload and the existing primary filters, not by a provider quota. RKB-FIOO-015 owns the Live caller path; this task must not block or modify it.

The common limits framework integration in this packet applies to **standard Gemini and hosted Gemma only**. Keep the framework's own allow/deny/limit decision as the admission authority for those callers. Do not build a parallel limiter or reproduce a second set of checks.

## Owner intent and task boundary

The owner clarified that a common cross-project limits framework already exists and is used by Events Bot. It is the shared authority that decides whether the next standard Gemini/Gemma provider request may proceed. RKB must use that same mechanism and shared state; it must not build another local or project-specific limit system.

This task exists because source-code reuse by itself does not prove that the RKB consumer actually reaches the same common admission authority at runtime. The task must trace the working Events Bot request path, establish the exact shared integration contract from that path, and ensure the RKB standard Gemini/Gemma callers use it.

The Events Bot repository is a read-only discovery/reference target. Do not edit it as part of this RKB task. Do not identify the required mechanism from repository names or package-name similarity alone: follow the actual imports and request execution path used by Events Bot to the point that returns the allow/deny/limit decision.

The already accepted RKB-FIOO-014 provider package is a candidate source delivery, not proof of runtime integration. Its files include the provider client and limiter construction helper copied from the Events Bot reference. Reconcile those exact sources with the real live Events Bot path and the RKB Main runtime before deciding whether the package is wired correctly.

## Dependencies and downstream consumers

**Reusable accepted prerequisites:** RKB-FIOO-005 (Main provider/handler/CLI topology), RKB-FIOO-013 (RKB native handler delivery), and RKB-FIOO-014 (RKB-owned provider package source).

**Downstream consumers:** RKB-FIOO-010 (standard Gemini), RKB-FIOO-011 (hosted Gemma), and RKB-INFER-001 (production selection/fallback). FIOO-015 / Gemini Live is explicitly excluded and must not wait on this task.

## Required work

1. **Trace the real Events Bot integration.** Starting from the current `events-bot-new/main` standard Gemini request call site, trace the complete call chain: caller → shared limits client/API → authoritative shared state → allow/deny/limit result → provider send → usage/finalization. Record exact repository paths, import symbols, source commit/blob SHAs, request lifecycle, identity/scope semantics, and non-secret receipt fields. Establish which component actually decides whether the next request can be sent and how multiple projects share the same limit state. The known source paths `google_ai/client.py` and `google_ai/limiter_supabase.py` are starting points only; follow the executed path rather than stopping at either file.

2. **Reconcile the RKB implementation.** Inspect the exact FIOO-014 source blobs and the current RKB Main Gemini/Gemma caller imports/dependency delivery. Determine whether the provider client is using the same common admission authority and shared state as Events Bot, or merely contains copied source that is not installed/configured/used by the actual RKB runtime. Do not infer this from a matching filename, class name or source hash.

3. **Wire RKB to the same authority.** Make the smallest RKB-owned change needed so ordinary standard Gemini/Gemma provider requests pass through the exact shared admission path before provider transmission. Reuse the existing shared mechanism and its canonical request/usage contract. No per-project local counter, alias rotation, second ledger, parallel limiter, shadow service, new queue, or alternate direct-key path.

4. **Cover only the standard Gemini/Gemma call paths.** Verify standard Gemini and hosted Gemma. Keep existing provider-native policy and zero-cost requirements already recorded in FIOO-010/011, but do not add a second, independent eligibility/admission gate on top of the common framework's authoritative result. Do not inspect Live or adapt Live Interactions into this framework; Live is explicitly exempt and belongs to FIOO-015.

5. **Test and verify.** Add a focused regression proving:
   - each RKB standard Gemini/Gemma request invokes the same shared admission path before provider send;
   - an allow result permits exactly the intended request and carries the shared receipt/identity;
   - a deny/limit result prevents provider send and does not fall back to a local counter or alternate key;
   - usage/finalization is correlated to the admitted request;
   - the shared limit state is common across project consumers, not isolated to a new RKB-only store.
   
   Prefer the framework's existing deterministic test fixtures/contracts. Do not make standalone provider probes or generate extra model calls merely for a test. Use ordinary value-bearing Main turns owned by FIOO-010/011 for runtime evidence where their inputs and Main writer are ready.

6. **Close the dependency accurately.** Update this packet and the canonical `IMPLEMENTATION_TASKS.md` row with exact source/runtime receipts, tests, commit/blob SHAs, and the callers that may now consume the integration. A successful offline test or copied source package alone does not close Main runtime integration. Keep FIOO-010/011 same-turn acceptance independent. Do not make FIOO-015 or Live acceptance a dependency.

## Acceptance criteria

- The exact common limits implementation used by Events Bot is identified from a real executed standard Gemini request path, with source pins and shared authority/state semantics.
- RKB's actual Main runtime uses that same shared admission authority for standard Gemini and hosted Gemma; it does not merely carry a copied client or use an isolated RKB-specific limit store.
- Every covered request is admitted/denied by the shared path before provider transmission. A deny/limit result prevents the provider request.
- Shared-state behavior across projects is evidenced by existing authoritative test/receipt evidence, not inferred from code resemblance.
- Redacted admission, call and usage/finalization evidence can be correlated with the ordinary RKB request and same-turn receipt.
- There is no separate per-alias/project paid/free preflight, owner-provided attestation, local counter, second ledger, second limiter or direct-key bypass.
- Gemini Live remains outside the shared limits framework; this task neither integrates nor blocks it.
- No changes are made to `events-bot-new`; all RKB implementation remains canonical in `rkb-comment`.

## Non-goals and safety

- Do not modify Gemini Live model selection, Live Interactions, its session handler, or its existing Main writer/attempts.
- Do not change product screening, UR-025, source selection, RKB CLI semantics, Dataset/PostgreSQL read-only behavior, VK behavior or one-backend-per-post routing.
- Do not create a new limits service, database, ledger, scheduler, queue, registry or credential pool.
- Do not inspect, print or transmit raw provider secrets or service credentials.
- Do not make isolated provider calls to test admission. Do not retry an uncertain provider side effect under a new request identity.
- Do not contact the owner for ordinary technical facts, configuration, integration decisions or evidence. The owner has assigned this as implementation work.

## Immediate next action

Read the exact Events Bot standard Gemini request path and the FIOO-014 accepted RKB package side by side, trace the shared admission authority, then make the smallest RKB-owned wiring correction and its discriminating tests. Keep all existing attempt IDs and active Main writer ownership intact.