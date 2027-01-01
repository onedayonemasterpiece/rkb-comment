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