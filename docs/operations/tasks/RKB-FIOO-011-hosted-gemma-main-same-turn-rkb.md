## OWNER DIRECTIVE — 2026-12-31 — REUSE TESTED SUPPORTING CODE; ONLY MAIN INTEGRATION REMAINS

This is **not** a fresh hosted-Gemma GenerateContent client or function-calling implementation task. The supporting source contracts have already been independently accepted and tested:

- FIOO-002 structured GenerateContent/function-call result: events-bot-new PR #1168; exact accepted FIOO-002 endpoint `031f01209aec17aece040649bc975f844946e3bb`; focused exact-head client suite **88 passed**. Ordered structured function-call results and original candidate Content are preserved while the legacy GenerateContent signature remains compatible.
- FIOO-004 candidate Content identity preservation: same PR #1168; exact FIOO-004 endpoint `f4b3da1c322fa6e5e734f3986b7922263bcc31cd`; focused exact-head suite **87 passed**. The original provider-native Content object is passed through by identity, not reconstructed or exposed in repr/logging.
- FIOO-003 native Gemini/Gemma CLI handler contract: RKB PR #8; exact later verified branch head `cd0c9384d60f316c5a47a7f4188ad3d590198951`; focused mock-only regression **5 passed** at operation `op_6865658b851c4b906ef0eb9c`. It already owns the bounded same-turn handler loop and one persistent CLI child.
- PG-001/006/008 are the accepted Dataset/PG/shared-CLI component and persistent process/timing contracts. MAIN-009 ports this same data plane into the single Main Notebook.

The shared FIOO-002/004 provider-client source integration in events-bot-new PR #1168 is owned exclusively by RKB-FIOO-012. Verify its exact merge SHA and accepted client/test blobs in events-bot-new/main; do not independently rebase, merge, cherry-pick or copy PR #1168. The RKB PR #8 native-handler integration remains separate from this shared provider-client task; refresh its exact task-owned status before caller execution and do not duplicate its implementation. Preserve the existing strict shared controller and zero-cost-only policy.

The only product gap owned here is to use the existing hosted-Gemma handler/client/controller/CLI path in the Dataset-bearing Main runtime and obtain one ordinary, strictly guarded hosted-Gemma same-turn result. No test provider call or model catalogue probe substitutes for this.

---

# RKB-FIOO-011 — Deliver one hosted Gemma same-turn RKB result in Main

**Task ID:** `RKB-FIOO-011`  
**Problem Key:** `inference.gemma.hosted.generate-content.same-turn-rkb`  
**Task type:** `RUNTIME_DELIVERY / P0`  
**Status:** `DRAFT` — waits only for the exact existing Main topology/source pins and an available exclusive Main runtime writer.  
**Role sponsor:** FIOO  
**Target:** Main Kaggle kernel `154177798`; latest Dataset `zigomaro/rkb-pg-checkpoints`; existing shared RKB CLI and existing GoogleAIClient/SecretsProvider/shared-controller path.  
**Dependencies:** RKB-FIOO-005 (Main same-process handler/CLI/controller topology, read-only qualification); RKB-FIOO-012 (merged FIOO-002/004 provider-client source); RKB-FIOO-002 (structured GoogleAIClient contract); RKB-FIOO-003 (native handler mock contract); RKB-PG-001 (Dataset-direct CLI component baseline). RKB-INT-001 and combined RKB-FIOO-008 are superseded and are NOT dependencies.  
**Canonical repository:** `onedayonemasterpiece/rkb-comment`, default branch `main`.

## Owner-visible result

One ordinary hosted Gemma GenerateContent function-call turn in Main invokes the existing native RKB handler, runs the same shared CLI against the latest mounted Dataset and receives real source-backed passage evidence in that same Gemma turn. The same-run receipt records the guarded controller accounting. Standard Gemini is a separate independently accepted task.

## Required work

1. Re-read latest RKB `main` and exact FIOO-002/003/005 source/test pins. Verify RKB-FIOO-012's exact merge SHA and the accepted FIOO-002/004 provider-client blobs on `events-bot-new/main`; do not integrate PR #1168 again here. Confirm the existing FIOO-003 native handler and its exact task-owned integration state without modifying/reimplementing it. Confirm the direct native handler, existing shared CLI, GoogleAIClient, SecretsProvider and shared controller execute in the intended Main process. No new transport, controller, limiter, MCP/HTTP/socket bridge, Dataset copy or second runtime.
2. Use only the existing strict shared controller. A normal `google_ai.reserve_ok` must occur before secret retrieval, mark-sent and provider send. Capture redacted reserve, call, finalize and usage/accounting events correlated to the Gemma turn and CLI invocation.
3. Only a source/model/alias that the existing policy proves to be zero-cost and eligible may be sent. Paid inference is forbidden. If reservation fails, cost is not zero, or quota eligibility is not established by the ordinary guarded call, fail closed before provider send. Do not probe a provider outside the ordinary value-bearing cycle, use direct keys, rotate aliases, retry or fallback.
4. Reuse the already-tested native handler and candidate-content path from FIOO-002/003/004; change it only for a demonstrated Main placement defect with a specific regression. Use an ordinary eligible Main monitoring input; do not synthesize a positive post or bypass UR-025. One Main Notebook writer at a time; create a fresh task-specific handoff from latest `main`, never reuse the protected `src_c4564d75bd084a8e02435924` handoff.
5. If a change is required, pin exact source/Notebook SHA and metadata, add a distinguishing regression, test the exact candidate, then perform at most one justified value-bearing official Kaggle operation and read back the same-run output.

## Acceptance criteria

- One real hosted Gemma same-turn function call returns at least one actual latest-Dataset-backed passage with exact document/book/source IDs, printed-page locator, excerpt and provenance to that same Gemma turn.
- The same-turn record binds model/alias (redacted as required), request/turn ID, native function-call ID, CLI invocation ID, source/page result and terminal run receipt without inferring missing identifiers.
- The exact existing controller reports the normal reserve/call/finalize/usage path. The reservation proves zero-cost eligibility at send time; no paid inference is made.
- Main's ordinary monitoring cycle and checkpoint/outbox complete; exact source SHA, run ID, log/audit/output hashes and same-run readback are recorded.
- PostgreSQL is read-only; DB/Dataset/VK writes = 0; secrets are not logged; no alternate data plane/controller/transport is introduced.

## Non-acceptance / stop conditions

A mock handler test (already accepted as component evidence), PG Lab result, model catalogue entry, standalone provider probe, controller readiness receipt, provider `COMPLETE` without same-turn passage, or a call from a different kernel is not Main acceptance. Do not repeat the already-passed support suites unless the exact code changes. If no zero-cost ordinary route is eligible, do not send; retain DRAFT with the exact safe failure evidence.

## Lifecycle / integration

FIOO-011 depends on the independently accepted Main data-plane port and its own read-only topology qualification, but not on OpenCode or standard Gemini acceptance. When its own prerequisites pass, it receives its own task-specific executor and serialized Main writer slot; it does not wait for a broad integration parent. Merge every independently tested and verified source slice into canonical `main` as soon as integration-ready. After merge, verify the merge commit and relevant tests against the actual merged `main`; never merge incomplete or untested code.
