## 2027-01-01T14:05Z — stale first-live executor reconciled; same-selector takeover dispatched

**Role / task ownership.** Recurring comments window/job `858cef71-1ef9-4a9a-b101-de445869a61f` released Global Driver and took only the FIOO role at Slack `1798812241.637379`. The former first-live FIOO-019 child `0c4bc337-fd84-4212-9408-4a221599b835` had no task-specific report since 13:33:45.974Z, still reported progress, but had no `[CHANGE START]`, zero model-action events and zero server receipts. Its parent/child reservation is explicitly released by the current takeover message. The later child `26693551-5a91-4de3-b00d-18d94701ddb6` remains preserved as non-terminal/UNKNOWN but its parent released it at Slack `1798810653.961339`.

**Exact side-effect reconciliation.** The preserved selector `handoff:src_5dc3909df29d4c1107700f9e` was checked without entering any other handoff: source_handoff_list at 2027-01-01T13:57:58.636481Z reports processScanComplete=true, active=false, clean=true, changedFiles=[], currentChangeCount=0; git_state at 2027-01-01T14:01:50.988834Z reports detached HEAD `2e6139db7e23526471b64175a92e304d0af94dcb`, no staged/unstaged/untracked/conflict paths, clean=true, tracked_workspace_digest `b5d30ffe3474520cf79cd363c3d0d4b4d9c8c4090c7a4fd776327e7387a86860`, scan_complete=true, changed_during_read=false. The original staging operation `op_6141ed05dc00b3f9915f26c2` is completed and returned a base-only empty patch. Existing read jobs returned: first-child reply job `38849263-114f-45ff-8fd2-c7bd07e453ca` status read with no reply text; released duplicate reply job `e31cdd5b-46d4-43be-a3ae-db40b742be25` needs_review with no reply text. GitHub compare from the saved base to latest main `e33df287260a9980db98fade0a3e0fddf616795f` is 57 commits ahead / 0 behind, and changes only documentation paths; neither target source/test file changed. Counterargument preserved: the previous Launcher job still reports progress, so a delayed model might resume; no prior request key is reused, and all prior attempt IDs remain recorded.

**New immediate attempt.** Registry CAS winner updated `docs/operations/IMPLEMENTATION_TASKS.md` at commit `e0240be0b42e11f929b25cc0bc942977f08e7a51`, blob `aefa35957f149026b2f23b5047507fcae8cd2d66`, preserving task status IN_PROGRESS and all earlier attempt IDs. New one-shot request `rkb-fioo019-takeover-20270101T1403Z-858cef71`; Launcher job `0c688770-9aee-4cc2-b3f5-19d0f1a96a09`. Latest status read at 2027-01-01T14:05:05.298Z is `claimed / execution=not_started`, with no chat_id, no model events and no server receipts. This is local Chrome queue claim, NOT confirmed delivery/model start or a child task claim. Do not retry/create another child while it remains claimed. Reuse the same saved selector; no new workspace or staging.

**Next action.** Observe only the exact new Launcher job until sent/model-started; require a new task-specific Slack claim and `[CHANGE START]` before source edits. Scope remains exactly `google_ai/__init__.py` and `tests/test_google_ai_client_rkb.py`; standard Gemini/hosted Gemma only. Local mock-first focused regression only. No Main Notebook, Gemini Live, Kaggle, provider request, secret/controller, SQL/DB/Dataset or VK action. Task remains IN_PROGRESS; this offline integration alone cannot establish same-project Main runtime acceptance.

---

## CURRENT DISPATCH / OWNERSHIP OVERRIDE — 2027-01-01T13:42Z — first-live writer retained; duplicate child released

**Lifecycle: IN_PROGRESS.** The current first-live executor is child job `0c4bc337-fd84-4212-9408-4a221599b835`, request `rkb-fioo019-retry-20270101T1428Z-57faef1d`, chat `6b37aa47-4b2c-83eb-a479-1fee21d94937`. Launcher sent at `2027-01-01T13:28:40.951Z`; model started `13:29:59.938Z`; latest status read at 13:48Z still reports `model_status=progress / execution=progress`, last model report `13:33:45.974Z`, zero model-action events / server receipts. Its child `[TASK CLAIM / FIRST-LIVE WRITER]` is Slack `1798810407.383409`; parent window/job `57faef1d-c6dc-4baf-9874-ca0c43f13a35` claimed first at `1798810070.922139`. The saved selector is `handoff:src_5dc3909df29d4c1107700f9e`, base `2e6139db7e23526471b64175a92e304d0af94dcb`, stage operation `op_6141ed05dc00b3f9915f26c2`.

The later overlapping child `26693551-5a91-4de3-b00d-18d94701ddb6` / request `rkb-fioo019-shared-limiter-factory-20270101T1326Z-7328528d-r3` and its parent claim were explicitly released at Slack `1798810653.961339`; ownership correction was confirmed at `1798810753.895109`. A continuation telling that child to stop before writes was refused while its model remained started, so its Launcher state is still **UNKNOWN/non-terminal**, not claimed as stopped. However, the task claim is explicitly released. The exact shared selector's latest read-only handoff-list observation (`2027-01-01T13:40:53.151881Z`) was `active=false`, process scan complete, clean, no changed files, currentChangeCount=0. Preserve both child IDs and the shared selector; do not enter a second workspace, clean/reset it, or create another child.

Before the first-live executor writes, it must refresh the exact job/chat and selector, confirm no newer overlapping writer, and post its `[CHANGE START]`. Then it proceeds only in `google_ai/__init__.py` and `tests/test_google_ai_client_rkb.py`, implementing the already specified narrow package factory and distinguishing offline regression. No source edit or test receipt is evidenced yet; do not infer implementation start from the claim. Standard Gemini/hosted Gemma only; Gemini Live/FIOO-015 and the Main Notebook are excluded. FIOO remains the role sponsor; this packet correction does not transfer the FIOO role.

**Stale-executor reconciliation — 2027-01-01T13:48Z.** The same-chat continuation request rkb-comments-plan-resume-fioo019-first-writer-20270101T1346Z-c383d6b9 was rejected by Launcher because child 0c… remains working/unconfirmed (progress); no continuation was delivered and no new child was created. Read-only read-reply jobs e31cdd5b-46d4-43be-a3ae-db40b742be25 (late child chat) and 38849263-114f-45ff-8fd2-c7bd07e453ca (first child chat) remain queued, not executed. The sponsor's duplicate-release/result Slack 1798810852.096919 and first-live parent result Slack 1798811041.131659 retain 0c… as sole authorized writer and advise exact same-selector reconciliation if it does not resume.

Fresh source_handoff_list at 2027-01-01T13:47:13.172191Z again reports this selector active=false, processScanComplete=true, clean=true, changedFiles=[], currentChangeCount=0, cleanupSafe=true. GitHub compare from saved source base 2e6139db7e23526471b64175a92e304d0af94dcb to current remote main 1ad416c30aaf8fc708fe9b80e3f7d108c5a2d02c is 51 commits ahead; its changed-file list is documentation-only, and neither google_ai/__init__.py nor tests/test_google_ai_client_rkb.py changed in that range. The local compare API could not resolve remote SHA 1ad… because the local mirror has not fetched it; do not claim the entire workspace is equal to current main. Preserve the existing clean selector and keep the task IN_PROGRESS while the first child's Launcher remains progress. Under lifecycle §0b, stale task-specific evidence triggers reconciliation, not automatic takeover. Next discriminator is reply_text/terminal state from the two existing read-reply jobs, followed by one fresh same-selector process/worktree check; only after terminal/release or stronger evidence of inactivity may a guarded same-selector takeover replace the stale child. Keep the existing Events Bot references read-only and preserve the earlier pre-delivery-blocked child `67aa8daf-e7f3-4b89-916b-04a4e5689f33` / request `rkb-fioo019-shared-limiter-rkb-client-factory-20270101T1313Z-ac165cc7-r2`.

---

# RKB-FIOO-019 — Integrate the existing cross-project limits framework into standard Gemini/Gemma RKB inference

**Task ID:** `RKB-FIOO-019`  
**Problem Key:** `inference.shared-cross-project-limits.rkb-integration`  
**Task type:** `RUNTIME_DELIVERY / P0`  
**Status:** `IN_PROGRESS` — canonical lifecycle/attempt state is maintained in `docs/operations/IMPLEMENTATION_TASKS.md`; first-live child job `0c4bc337-fd84-4212-9408-4a221599b835` / request `rkb-fioo019-retry-20270101T1428Z-57faef1d` is sent, model-started and has a task-specific claim. The later duplicate child `26693551-5a91-4de3-b00d-18d94701ddb6` was explicitly released; its Launcher outcome remains non-terminal/UNKNOWN. Preserve both attempts and do not create a duplicate.  
**Role sponsor:** FIOO  
**Canonical implementation repository:** `onedayonemasterpiece/rkb-comment`, default branch `main`  
**Runtime target:** Main Kaggle kernel `154177798`; use the existing standard Gemini and hosted Gemma callers.  
**Read-only implementation reference:** `onedayonemasterpiece/events-bot-new`, default branch `main`.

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