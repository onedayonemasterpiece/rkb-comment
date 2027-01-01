## CURRENT OWNER CORRECTION — 2027-01-02 — Google Gemma uses the same shared ALLOW/DENY contract

For Google Gemma, the existing common cross-project limits framework's ordinary admission is the sole pre-send decision. This supersedes all lower/historical text below requiring separate zero-cost proof, a free-tier/billing receipt, price field, project/alias mapping or extra policy approval. The normal shared GoogleAIClient.generate_content_async invocation performs its standard reserve/admission → mark-sent → provider request → usage/finalize sequence. ALLOW (ReserveResult.ok=true / corresponding google_ai.reserve_ok receipt) means perform that exact request; DENY/LIMIT means do not send. No manual second reservation or separate price preflight.

FIOO-011 remains the independent model-specific acceptance for the Gemma model_id, but it consumes the single parameterized caller implemented by FIOO-010. Do not create another client or standalone Gemma run. Once the FIOO-010 caller is integrated, qualify Gemini and Gemma in the same changed Main revision and one value-bearing run, capturing separate model/request/turn/function-call/CLI/controller/usage receipts. This task remains DRAFT until that shared caller and its ordered Main writer slot are available. The 20 source-native originals in SCREEN-002 v52 are sufficient to begin; the remaining eight textless rows and SQLite integrity closure are not gates to initial caller qualification. Code/tests are not blocked by cost metadata; actual provider send follows only an ordinary framework ALLOW.

---

## CURRENT OWNER CORRECTION — 2027-01-01 — Google Gemma is a model ID on the shared GenerateContent caller

The legacy Problem Key `inference.gemma.hosted.generate-content.same-turn-rkb` is retained unchanged for continuity only. The product path is Google Gemma through the same Google GenerateContent caller used by standard Gemini; "hosted" does not name a separate service or integration.

Do not build or dispatch a separate Gemma client/provider package, handler, CLI, transport, limiter or controller. Consume the single parameterized implementation owned by RKB-FIOO-010 and set the exact configured Gemma `model_id`. Reuse the same native RKB handler, shared CLI, Dataset-backed read-only PG path and RKB-FIOO-019 common limits/controller path. Add a Gemma-specific compatibility change only for an observed and tested response difference.

Keep FIOO-011's model-specific same-turn acceptance independent from FIOO-010. When ready, its Gemma case is executed in the same changed Main revision/run as the Gemini case, with its own request/turn/function-call/CLI/controller/usage receipts. The same-original paired comparison is allowed only as the lab-only preliminary stage of EXP-002; it may independently supply both FIOO model acceptance records but does not close the full benchmark. Do not schedule a standalone Gemma Kaggle run.

Do not send either model until the existing common controller's ordinary policy authorizes the selected model under the existing no-paid-inference constraint. A quota/admission result alone must not be reinterpreted as a zero-cost entitlement.

---

## CURRENT OWNER DEPENDENCY CORRECTION — 2027-01-01 — Google Gemma uses the common limits integration

Google Gemma must use the existing common cross-project limits framework through RKB-FIOO-019. The framework's ordinary admission result is authoritative for this caller; do not add a second independent project/alias/paid-free/preflight gate. Preserve the existing task's stated zero-cost/provider policy as part of that ordinary shared admission contract. Gemini Live is outside this framework and is not an input/dependency to this task. The existing FQO-owned primary prefilter runs before any inference dispatch; do not add or take over filter work.

---

## CURRENT OWNER CORRECTION — 2026-12-31 — RKB implementation stays in rkb-comment

**Functional boundary.** RKB Comments delivers a positive evidence-backed registry of original historical VK posts. Its required Google Gemma caller runs in Main kernel 154177798: native model function call → RKB-owned handler → the one provider-neutral RKB CLI → latest Dataset-backed read-only PostgreSQL → real passages/source/page/provenance returned to the same model turn. RKB-specific code, tests, packets and PRs belong to `onedayonemasterpiece/rkb-comment`.

`events-bot-new` contains a generic GoogleAIClient provider implementation. RKB-FIOO-002/004/012 are retained as read-only source references for structured GenerateContent and opaque candidate-Content behavior. RKB-FIOO-012's merge into `events-bot-new/main` is an external application change; it is **not** RKB code delivery, proof of Main importability or RKB product acceptance. Do not edit, branch, PR, merge or run CI in `events-bot-new` from this task.

RKB-FIOO-003 defines the RKB-native handler contract; RKB-FIOO-013 has delivered its exact handler and focused test blobs to canonical `main` through PR #13 (merge commit `38ec0bbd197aadef23064028075f8a27e6a91350`; handler blob `7c12c54298a26e13d8ed451b8b43e4c0c7f4d8ae`, test blob `962495c2377c5a5f34e613bcca8f3dc07f06b8c7`). PR #8 remains OPEN/DRAFT/UNMERGED and is not the source-delivery acceptance. Its 5-pass suite is mock/component evidence, not Main live acceptance.

Before any provider send, prove the exact provider-client implementation/import path that is actually available inside the RKB-owned Main runtime. The source must be in `rkb-comment` or be an explicitly pinned package dependency whose exact version and runtime delivery are independently evidenced. The sibling repository is a reference only until that path is proven. The exact Main /44 source is now verified absent and RKB-FIOO-014 is the registered RKB-owned provider-source prerequisite. Do not create a duplicate package task. This task must consume the accepted merged package and separately prove its exact delivery/import and direct runtime dependencies in Main before any provider send.

---


# RKB-FIOO-011 — Deliver one Google Gemma same-turn RKB result in Main

**Task ID:** `RKB-FIOO-011`  
**Problem Key:** `inference.gemma.hosted.generate-content.same-turn-rkb`  
**Task type:** `RUNTIME_DELIVERY / P0`  
**Status:** `DRAFT` — waits for accepted RKB-FIOO-014 provider-client source/package delivery, the accepted RKB-MAIN-009 Main data-plane port, and its own available exclusive Main runtime writer.  
**Role sponsor:** FIOO  
**Target:** Main Kaggle kernel `154177798`; latest Dataset `zigomaro/rkb-pg-checkpoints`; existing shared RKB CLI and existing GoogleAIClient/SecretsProvider/shared-controller path.  
**Dependencies:** one usable source-native original from SCREEN-002 v52 (20 complete originals already available; full 8-textless-row / protected-SQLite closure is a parallel G5 data-quality requirement, not a gate to starting caller qualification); RKB-MAIN-009 accepted Main data-plane port; RKB-FIOO-005 Main topology; RKB-FIOO-003 RKB native handler contract; RKB-FIOO-013 accepted handler/test source-mainline delivery through PR #13; RKB-FIOO-014 accepted RKB-owned structured Google provider-client source package; PG-001/006/008 component evidence. FIOO-002/004/012 in `events-bot-new` remain read-only source references only, not RKB code-delivery dependencies. RKB-INT-001 and combined RKB-FIOO-008 are superseded and are NOT dependencies.
**Canonical repository:** `onedayonemasterpiece/rkb-comment`, default branch `main`.

## Current input bootstrap correction — 2026-12-31

Main v52 provides 20 complete source-native original bodies with exact body-hash continuity from v50; those 20 are enough to bootstrap one independent Google-Gemma caller test. Eight other rows remain textless, and the protected SQLite byte/integrity/provenance acceptance remains blocked under SCREEN-002. Do not wait for that separate closure to begin Gemma caller qualification once the serialized Main writer is available. `review`/`UNAVAILABLE` from another caller remains an audit result, not an input-drop instruction. Google Gemma must still apply its own screen/UR-025 and only use the normal shared-controller route if zero-cost eligibility is proven.

## Owner-visible result

One ordinary Google Gemma GenerateContent function-call turn in Main invokes the existing native RKB handler, runs the same shared CLI against the latest mounted Dataset and receives real source-backed passage evidence in that same Gemma turn. The same-run receipt records the guarded controller accounting. Standard Gemini is a separate independently accepted task.

## Required work

1. Re-read latest `rkb-comment/main` and the exact RKB-owned FIOO-003 / shared-CLI source pins. Verify RKB-FIOO-013's accepted PR #13 source-mainline delivery and exact handler/test blobs on current `main`; PR #8 remains intentionally OPEN/DRAFT/UNMERGED and must not be merged, retargeted or duplicated. In the actual Main process, prove the exact import and delivery of the accepted RKB-FIOO-014 package and the installed dependency versions. FIOO-002/004/012 may be read only as external design/API references; do not verify, merge or modify events-bot PR #1168 as RKB work. Consume the accepted RKB-FIOO-014 RKB-owned package. If the source package is not yet merged, wait for that exact dependency; do not create a duplicate package task. Once merged, prove its actual Main delivery/import and installed dependency versions under this runtime task; do not send until this path and strict zero-cost controller eligibility are established. Reuse the one existing controller and CLI; no new transport, controller, limiter, MCP/HTTP/socket bridge, Dataset copy or second runtime.
2. Use only the existing strict shared controller. A normal `google_ai.reserve_ok` must occur before secret retrieval, mark-sent and provider send. Capture redacted reserve, call, finalize and usage/accounting events correlated to the Gemma turn and CLI invocation.
3. Only a source/model/alias that the existing policy proves to be zero-cost and eligible may be sent. Paid inference is forbidden. If reservation fails, cost is not zero, or quota eligibility is not established by the ordinary guarded call, fail closed before provider send. Do not probe a provider outside the ordinary value-bearing cycle, use direct keys, rotate aliases, retry or fallback.
4. Reuse the already-tested native handler and candidate-content path from FIOO-002/003/004; change it only for a demonstrated Main placement defect with a specific regression. Consume one of the 20 complete source-native originals already recovered in SCREEN-002 v52 (or a newer ordinary monitor audit) and let Google Gemma screen it independently; no other caller's prior positive verdict is required. The eight textless rows and SQLite integrity closure are not this caller's input gate. Do not synthesize a post, promote `review` by default or bypass UR-025. Separately prove package delivery/import and the normal controller's zero-cost eligibility before any send. One Main Notebook writer at a time; create a fresh task-specific handoff from latest `main`, never reuse the protected `src_c4564d75bd084a8e02435924` handoff.
5. If a change is required, pin exact source/Notebook SHA and metadata, add a distinguishing regression, test the exact candidate, then perform at most one justified value-bearing official Kaggle operation and read back the same-run output.

## Acceptance criteria

- One real Google Gemma same-turn function call returns at least one actual latest-Dataset-backed passage with exact document/book/source IDs, printed-page locator, excerpt and provenance to that same Gemma turn.
- The same-turn record binds model/alias (redacted as required), request/turn ID, native function-call ID, CLI invocation ID, source/page result and terminal run receipt without inferring missing identifiers.
- The exact existing controller reports the normal reserve/call/finalize/usage path. The reservation proves zero-cost eligibility at send time; no paid inference is made.
- Main's ordinary monitoring cycle and checkpoint/outbox complete; exact source SHA, run ID, log/audit/output hashes and same-run readback are recorded.
- PostgreSQL is read-only; DB/Dataset/VK writes = 0; secrets are not logged; no alternate data plane/controller/transport is introduced.

## Non-acceptance / stop conditions

A mock handler test (already accepted as component evidence), PG Lab result, model catalogue entry, standalone provider probe, controller readiness receipt, provider `COMPLETE` without same-turn passage, or a call from a different kernel is not Main acceptance. Do not repeat the already-passed support suites unless the exact code changes. If no zero-cost ordinary route is eligible, do not send; retain DRAFT with the exact safe failure evidence.

## Lifecycle / integration

FIOO-011 depends on the independently accepted Main data-plane port and its own read-only topology qualification, but not on OpenCode or standard Gemini acceptance. The 20 complete source-native originals in SCREEN-002 v52 provide the minimum input for the first caller qualification; the remaining eight textless rows and protected SQLite integrity remain a separate final-source-quality dependency, not a reason to block initial caller work. No cross-caller positive result is a prerequisite. When RKB-FIOO-014 is accepted and RKB-MAIN-009 releases the Main writer, it receives its own task-specific executor and serialized Main writer slot; it does not wait for a broad integration parent. Merge every independently tested and verified source slice into canonical `main` as soon as integration-ready. After merge, verify the merge commit and relevant tests against the actual merged `main`; never merge incomplete or untested code.
