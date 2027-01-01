# RKB-FIOO-019 — Integrate the existing cross-project limits framework into RKB inference

**Task ID:** `RKB-FIOO-019`  
**Problem Key:** `inference.shared-cross-project-limits.rkb-integration`  
**Task type:** `RUNTIME_DELIVERY / P0`  
**Status:** `READY`  
**Role sponsor:** FIOO  
**Canonical implementation repository:** `onedayonemasterpiece/rkb-comment`, default branch `main`  
**Runtime target:** Main Kaggle kernel `154177798`; use the existing single Main runtime and the current RKB caller paths.  
**Read-only implementation reference:** `onedayonemasterpiece/events-bot-new`, default branch `main`.

## Owner intent and task boundary

The owner has clarified that a common cross-project limits framework already exists and is used by Events Bot. It is the shared authority that decides whether the next provider request may proceed. RKB must use that same mechanism and shared state; it must not build another local or project-specific limit system.

This task exists because source-code reuse by itself does not prove that the RKB consumer actually reaches the same common admission authority at runtime. The task must trace the working Events Bot request path, establish the exact shared integration contract from that path, and ensure the RKB callers use it.

The Events Bot repository is a read-only discovery/reference target. Do not edit it as part of this RKB task. Do not identify the required mechanism from repository names or package-name similarity alone: follow the actual imports and request execution path used by Events Bot to the point that returns the allow/deny/limit decision.

The already accepted RKB-FIOO-014 provider package is a candidate source delivery, not proof of runtime integration. Its files include the provider client and limiter construction helper copied from the Events Bot reference. Reconcile those exact sources with the real live Events Bot path and the RKB Main runtime before deciding whether the package is wired correctly.

## Dependencies and downstream consumers

**Reusable accepted prerequisites:** RKB-FIOO-005 (Main provider/handler/CLI topology), RKB-FIOO-013 (RKB native handler delivery), RKB-FIOO-014 (RKB-owned provider package source), and RKB-FIOO-016/017/018 (Live handler and final-usage supporting components).

**Downstream consumers whose provider acceptance depends on this task:** RKB-FIOO-010 (standard Gemini), RKB-FIOO-011 (hosted Gemma), RKB-FIOO-015 (Gemini Live), and RKB-INFER-001 (production caller selection). These consumers must use the accepted shared admission path; this task does not replace their own same-turn/source/runtime acceptance.

## Required work

1. **Trace the real Events Bot integration.** Starting from the current `events-bot-new/main` provider call site, trace the complete call chain: caller → shared limits client/API → authoritative shared state → allow/deny/limit result → provider send → usage/finalization. Record exact repository paths, import symbols, source commit/blob SHAs, request lifecycle, identity/scope semantics, and the non-secret receipt fields. Establish which component actually decides whether the next request can be sent and how multiple projects share the same limit state. The known source paths `google_ai/client.py` and `google_ai/limiter_supabase.py` are starting points only; follow the executed path rather than stopping at either file.

2. **Reconcile the RKB implementation.** Inspect the exact FIOO-014 source blobs and the current RKB Main caller imports/dependency delivery. Determine whether the provider client is using the same common admission authority and shared state as Events Bot, or merely contains copied source that is not installed/configured/used by the actual RKB runtime. Do not infer this from a matching filename, class name or source hash.

3. **Wire RKB to the same authority.** Make the smallest RKB-owned change needed so ordinary RKB provider requests pass through the exact shared admission path before provider transmission. Reuse the existing shared mechanism and its canonical request/usage contract. No per-project local counter, alias rotation, second ledger, parallel limiter, shadow service, new queue, or alternate direct-key path. Keep the existing provider client, RKB native handler and shared CLI boundaries.

4. **Cover the actual RKB call paths.** Verify standard Gemini and hosted Gemma first. Verify Gemini Live against the same shared authority using its existing interaction lifecycle; where transport-specific adaptation is needed, adapt the call to the existing common admission contract rather than inventing another admission system. Inventory other active RKB inference paths and state explicitly which are governed by this same shared authority and which have a separate documented provider-native limit. Do not silently omit a caller.

5. **Remove the artificial second gate.** The shared framework's ordinary allow/deny/limit result is the request-admission decision. Do not add a separate paid/free, zero-cost, alias→project, billing-attestation, credential-inventory or preflight-reservation requirement. Do not ask the owner to supply such evidence. Do not turn missing technical integration evidence into an owner gate. Preserve actual framework denials and uncertain operation outcomes; never bypass them.

6. **Test and verify.** Add a focused regression proving:
   - the RKB request invokes the same shared admission path before any provider send;
   - an allow result permits exactly the intended request and carries the shared receipt/identity;
   - a deny/limit result prevents provider send and does not fall back to a local counter or alternate key;
   - usage/finalization is correlated to the admitted request;
   - the shared limit state is common across project consumers, not isolated to a new RKB-only store.
   
   Prefer the framework's existing deterministic test fixtures/contracts. Do not make standalone provider probes or generate extra model calls merely for a test. Use the ordinary value-bearing Main turns owned by FIOO-010/011/015 for runtime evidence where their inputs and Main writer are ready.

7. **Close the dependency accurately.** Update this packet and the canonical `IMPLEMENTATION_TASKS.md` row with exact source/runtime receipts, tests, commit/blob SHAs, and the callers that may now consume the integration. A successful offline test or copied source package alone does not close Main runtime integration. Keep FIOO-010/011/015 same-turn acceptance independent.

## Acceptance criteria

- The exact common limits implementation used by Events Bot is identified from a real executed call path, with source pins and its shared authority/state semantics.
- RKB's actual Main runtime uses that same shared admission authority for supported Google model requests; it does not merely carry a copied client or use an isolated RKB-specific limit store.
- Every covered request is admitted/denied by the shared path before provider transmission. A deny/limit result prevents the provider request.
- Standard Gemini and hosted Gemma call paths are wired and covered; Gemini Live is wired through the same admission authority with an appropriate transport adapter, or its precise unsupported contract is split into an explicit linked task without inventing a substitute.
- Shared-state behavior across projects is evidenced by existing authoritative test/receipt evidence, not inferred from code resemblance.
- Redacted admission, call and usage/finalization evidence can be correlated with the ordinary RKB request and same-turn receipt.
- There is no separate per-alias/project paid/free check, owner-provided attestation, local counter, second ledger, second limiter or direct-key bypass.
- No changes are made to `events-bot-new`; all RKB implementation remains canonical in `rkb-comment`.

## Non-goals and safety

- Do not change product screening, UR-025, source selection, RKB CLI semantics, Dataset/PostgreSQL read-only behavior, VK behavior or one-backend-per-post routing.
- Do not create a new limits service, database, ledger, scheduler, queue, registry or credential pool.
- Do not inspect, print or transmit raw provider secrets or service credentials.
- Do not make isolated provider calls to test admission. Do not retry an uncertain provider side effect under a new request identity.
- Do not contact the owner for ordinary technical facts, configuration, integration decisions or evidence. The owner has assigned this as implementation work.

## Immediate next action

Read the exact Events Bot request path and the FIOO-014 accepted RKB package side by side, trace the shared admission authority, then make the smallest RKB-owned wiring correction and its discriminating tests. Keep all existing attempt IDs and active Main writer ownership intact.