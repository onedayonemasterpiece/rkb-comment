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

## Current execution override — 2027-01-01 — independent RKB package producer

**Owner correction — Gemini Live is outside this shared provider-limits framework.** The owner has specified that Gemini Live is treated as unlimited by the shared project request/quota limiter and must not be forced through the Gemini/Gemma `google_ai` admission path. This exemption concerns provider allocation only; the RKB product's Live workload remains finite under its existing run/post budgets. FIOO-019 wires the shared admission authority for standard Gemini and hosted Gemma. FIOO-015 retains separate Live transport, same-session calls and required usage/finalization evidence. Do not add a second/local limiter or a new Live gate.

**Selection class:** B — build the provider-client construction prerequisite now. The actual Main Notebook caller placements are held by the distinct FIOO-010 / FIOO-015 writer scopes; this task must not edit their Notebook cell or materialization-test paths. The selected package-side adapter is independent and can be merged/tested without entering the active Main workspace.

### Verified source-path evidence

- Read-only Events Bot production factory: `festival_web_research/runtime.py`, blob `f0c722a1319dcd8f315bf4832ea2a6081071e3a5`. It imports `GoogleAIClient` and `build_google_ai_limiter_supabase_client`; its production constructor passes the returned dedicated Supabase client to `GoogleAIClient` with `require_configured=True`. The caller then hands that client to `AntigravityInteractionsClient` / its coordinator.
- The accepted Events Bot limiter modules are byte-identical to RKB-FIOO-014's RKB-owned package: `google_ai/client.py` blob `dba3f62b5441fefd5b61a6a83a2139daf1c61472`; `google_ai/limiter_supabase.py` blob `7d54d8a01ff49861bab333bf1274ba492b2c82de`. The RKB package also contains `google_ai/secrets.py` blob `fbc47f15fc1eacabc80c8a648c5f3960d74b1376` and `google_ai/__init__.py` blob `fa8cb6a5373548313f481cc8a86c85ad18c91650`.
- Authoritative shared-state source is read-only Events Bot migration `supabase/migrations/20260731170000_google_ai_canonical_limiter_bootstrap.sql`, blob `490b186d654828286f2ba7be62be76f39ae7c964`. It defines one `google_ai_api_keys` registry, request/attempt and usage tables, and `google_ai_reserve`. The RPC serializes admission by `quota_scope/model`, aggregates counters for keys sharing the same Google Cloud project quota scope, and returns the versioned `google_ai_project_model_atomic_v1` contract. The rolling-window migration `supabase/migrations/20260803074500_google_ai_rolling_windows_pacific_rpd.sql`, blob `c45662af81516f9acae9c70e58682f3c1b75d5d6`, records the `rolling_60s_pacific_day_v2` strategy and uses the same quota-scope/model reservation path. This is the existing authority; do not reproduce it.
- RKB's current Main Notebook materialization code reports `provider_send=false`, `controller_reservation=false`, and `secret_retrieval=false`. Its source materialization/importability report proves file delivery only; it does not construct the RKB `GoogleAIClient` with the shared Supabase client.
- RKB-FIOO-014's current focused test uses a FakeRPC injected directly into `GoogleAIClient`; it verifies reserve/send/finalize ordering but does not exercise the production builder or the dedicated shared-credential-to-client construction path.

### Bounded source change to unblock Main callers

Implement the smallest RKB-owned factory/adapter using only the accepted package components. It must obtain the existing dedicated limiter URL and service-key values through the already-existing `SecretsProvider` (which supports environment and Kaggle Secrets), pass that pair to the existing `build_google_ai_limiter_supabase_client(..., require_configured=True)`, and construct the existing `GoogleAIClient` with that exact client and same secrets-provider instance. Require explicit consumer identity (and account identity where the existing API needs it). Preserve the default fail-closed behavior for missing/partial dedicated configuration. Export the callable from the RKB package so the Main caller owners can consume the exact same tested path. Do not mutate process environment or log/return secret values. Do not change the copied limiter/client/secrets modules.

**Production line budget:** at most +35 lines, confined to `google_ai/__init__.py`.  
**Test line budget:** at most +80 lines, confined to `tests/test_google_ai_client_rkb.py`.  
**One distinguishing command:** `pytest -q tests/test_google_ai_client_rkb.py`. Extend the existing fake-based regression to instantiate the RKB factory (not a hand-constructed client), prove the dedicated URL/key are requested under their exact existing names and passed only to the existing builder, prove the returned GoogleAIClient carries the builder's fake shared Supabase client and the same SecretsProvider, and prove allow/deny still flows through the existing reserve → secret → mark-sent → provider → finalize order with deny stopping before secret/provider. Include a missing/partial-config fail-closed assertion. No live RPC, credentials or provider call.

**Main writer boundary:** do not edit `notebooks/main/rkb-vk-comments-monitor.ipynb`, `tests/test_rkb_google_ai_notebook_materialization.py`, or any other FIOO-010 / FIOO-015-owned file/workspace. Their existing Notebook writer will later refresh the already-pinned `google_ai/__init__.py` source blob and call this factory in its own accepted Main caller slice. This package prerequisite is not Main runtime acceptance and does not authorize provider send.

### Devserver-simplicity pre-PR self-check

| added element | concrete failure it handles (observed) | existing mechanism checked (file:line) and why it is not enough | kept / deleted |
|---|---|---|---|
| RKB package factory using SecretsProvider + existing dedicated Supabase builder | Main materializer reports controller reservation and secret retrieval false; current RKB tests inject FakeRPC directly and do not provide a production RKB construction path | `google_ai/limiter_supabase.py:48-115` already builds the dedicated client, but nothing in RKB package joins its required config to the existing Kaggle-capable SecretsProvider and supplies it to GoogleAIClient | Keep one thin factory; no new backend or limiter |
| Factory regression through existing provider test | Existing `tests/test_google_ai_client_rkb.py` tests the client only after direct FakeRPC injection, so it cannot catch a broken factory/config handoff | Existing success/deny tests cover client RPC ordering, but not factory construction or missing dedicated config | Extend the existing test module only; no second suite or live provider |
| Notebook or runtime configuration changes | Not part of this independent source producer; Main Notebook cell-4 and materialization test are owned by active FIOO writers | Existing task-scoped one-writer boundary already handles caller placement | Delete / do not touch in this slice |

**Net production budget:** +35 lines maximum; test budget +80 lines maximum.  
**Deliberately not added:** state, flags, modes, retries, polling, timers, queues, watchdogs, gates, caches, transports, controllers, local counters, fallback ledgers, direct-key paths or runtime recovery.  
**Deletion:** none; do not rewrite or fork the accepted copied modules.  
**Live visibility:** the factory becomes consumable only after merge to RKB `main` and later use by the separately owned ordinary Main caller. This slice alone is not deployed or accepted runtime behavior.

Before planning or editing, read and obey: https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md
