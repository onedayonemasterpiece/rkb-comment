## CURRENT DISPATCH OVERRIDE — 2027-01-01 — preserve queued child; Gemini/Gemma only

The canonical registry records the current child job `26693551-5a91-4de3-b00d-18d94701ddb6`, request `rkb-fioo019-shared-limiter-factory-20270101T1326Z-7328528d-r3`, currently `queued / execution=not_started / chat_id=null`. Earlier pre-delivery attempt `67aa8daf-e7f3-4b89-916b-04a4e5689f33` remains preserved. Do not resend, create a duplicate child, restage its selector or overlap a live attempt. Before any implementation edit, the child must read this current packet and use only the standard Gemini and hosted Gemma scope below. Gemini Live/FIOO-015 is excluded and is not a dependency. The existing FQO-owned primary filter is not part of this task.

---

# RKB-FIOO-019 — Integrate the existing cross-project limits framework into standard Gemini/Gemma RKB inference

**Task ID:** `RKB-FIOO-019`  
**Problem Key:** `inference.shared-cross-project-limits.rkb-integration`  
**Task type:** `RUNTIME_DELIVERY / P0`  
**Status:** `DISPATCHED` — canonical lifecycle/attempt state is maintained in `docs/operations/IMPLEMENTATION_TASKS.md`; latest child job `26693551-5a91-4de3-b00d-18d94701ddb6` / request `rkb-fioo019-shared-limiter-factory-20270101T1326Z-7328528d-r3` is queued, not model-started; preserve prior attempts and do not resend.  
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