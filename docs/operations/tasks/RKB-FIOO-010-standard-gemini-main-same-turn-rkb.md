## OWNER DIRECTIVE — 2026-12-31 — REUSE TESTED SUPPORTING CODE; ONLY MAIN INTEGRATION REMAINS

This is **not** a fresh Gemini-client or function-calling implementation task. The supporting code contracts have already been independently accepted and tested:

- FIOO-002 structured GenerateContent/function-call result: events-bot-new PR #1168; exact accepted FIOO-002 endpoint `031f01209aec17aece040649bc975f844946e3bb`; focused exact-head client suite **88 passed**. It preserves the legacy GenerateContent signature while exposing ordered structured function-call results and candidate Content.
- FIOO-004 candidate Content identity preservation: same PR #1168; exact FIOO-004 endpoint `f4b3da1c322fa6e5e734f3986b7922263bcc31cd`; focused exact-head suite **87 passed**. The original provider-native Content object is carried by identity; it is not reconstructed or leaked in repr/logging.
- FIOO-003 native Gemini/Gemma CLI handler contract: RKB PR #8; exact later verified branch head `cd0c9384d60f316c5a47a7f4188ad3d590198951`; focused mock-only regression **5 passed** at operation `op_6865658b851c4b906ef0eb9c`. It batches independent calls through one persistent CLI child, forwards original candidate Content unchanged and fails closed on an unexpected additional tool call.
- PG-001/006/008 provide the already-tested Dataset/PG/shared-CLI component and persistent CLI/timing contract. MAIN-009 ports this into the single Main Notebook; do not make a Gemini-specific CLI or DB path.

The shared FIOO-002/004 provider-client source integration in events-bot-new PR #1168 is owned exclusively by RKB-FIOO-012. Verify its exact merge SHA and accepted client/test blobs in events-bot-new/main; do not independently rebase, merge, cherry-pick or copy PR #1168. The RKB PR #8 native-handler integration remains separate from this shared provider-client task; refresh its exact task-owned status before caller execution and do not duplicate its implementation. The repository-wide provider-path audit has 18 inherited findings in two unchanged notebooks; do not edit those notebooks or misattribute those findings to the accepted client source. Record exact integrated-tree test and audit results.

The only product gap owned here is to place the existing supported Gemini handler/client/controller/CLI path in the Dataset-bearing Main runtime and obtain one ordinary, strictly guarded standard Gemini same-turn result. No test provider call or model catalogue probe substitutes for this.

---

# RKB-FIOO-010 — Deliver one standard Gemini same-turn RKB result in Main

**Task ID:** `RKB-FIOO-010`  
**Problem Key:** `inference.gemini.standard.generate-content.same-turn-rkb`  
**Task type:** `RUNTIME_DELIVERY / P0`  
**Status:** `DRAFT` — waits only for the exact existing Main topology/source pins and an available exclusive Main runtime writer.  
**Role sponsor:** FIOO  
**Target:** Main Kaggle kernel `154177798`; latest Dataset `zigomaro/rkb-pg-checkpoints`; existing shared RKB CLI and existing GoogleAIClient/SecretsProvider/shared-controller path.  
**Dependencies:** RKB-MAIN-009 (accepted PG Lab data-plane port into Main); RKB-FIOO-005 (read-only Main handler/client/controller topology); RKB-FIOO-012 (merged FIOO-002/004 provider-client source); accepted FIOO-002/003/004 supporting contracts; PG-001/006/008 component evidence. RKB-INT-001 and combined RKB-FIOO-008 are superseded and are NOT dependencies.  
**Canonical repository:** `onedayonemasterpiece/rkb-comment`, default branch `main`.

## Owner-visible result

One ordinary standard Gemini GenerateContent function-call turn in Main invokes the existing native RKB handler, runs the same shared CLI against the latest mounted Dataset and receives real source-backed passage evidence in that same Gemini turn. The same-run receipt records the guarded controller accounting. This single-provider result is independently useful and independently accepted; hosted Gemma is a separate task.

## Required work

1. Re-read latest RKB `main` and exact FIOO-002/003/004 source/test pins. Verify RKB-FIOO-012's exact merge SHA and the accepted FIOO-002/004 provider-client blobs on `events-bot-new/main`; do not integrate PR #1168 again here. Confirm the existing FIOO-003 native handler and its exact task-owned integration state without modifying/reimplementing it. Confirm the direct native handler, existing shared CLI, GoogleAIClient, SecretsProvider and shared controller execute in the intended Main process. No new transport, controller, limiter, MCP/HTTP/socket bridge, Dataset copy or second runtime.
2. Use only the existing strict shared controller. A normal `google_ai.reserve_ok` must occur before secret retrieval, mark-sent and provider send. Capture redacted reserve, call, finalize and usage/accounting events correlated to the Gemini turn and CLI invocation.
3. Only a source/model/alias that the existing policy proves to be zero-cost and eligible may be sent. Paid inference is forbidden. If reservation fails, cost is not zero, or quota eligibility is not established by the ordinary guarded call, fail closed before provider send. Do not probe a provider outside the ordinary value-bearing cycle, use direct keys, rotate aliases, retry or fallback.
4. Use an ordinary eligible Main monitoring input; do not synthesize a positive post or bypass UR-025. The native handler/client/controller is reused from FIOO-002/003/004; change it only for a demonstrated Main placement defect, with a specific regression. One Main Notebook writer at a time; create a fresh task-specific handoff from latest `main`, never reuse the protected `src_c4564d75bd084a8e02435924` handoff.
5. If a change is required, pin exact source/Notebook SHA and metadata, add a distinguishing regression, test the exact candidate, then perform at most one justified value-bearing official Kaggle operation and read back the same-run output.

## Acceptance criteria

- One real standard Gemini same-turn function call returns at least one actual latest-Dataset-backed passage with exact document/book/source IDs, printed-page locator, excerpt and provenance to that same Gemini turn.
- The same-turn record binds model/alias (redacted as required), request/turn ID, native function-call ID, CLI invocation ID, source/page result and terminal run receipt without inferring missing identifiers.
- The exact existing controller reports the normal reserve/call/finalize/usage path. The reservation proves zero-cost eligibility at send time; no paid inference is made.
- Main's ordinary monitoring cycle and checkpoint/outbox complete; exact source SHA, run ID, log/audit/output hashes and same-run readback are recorded.
- PostgreSQL is read-only; DB/Dataset/VK writes = 0; secrets are not logged; no alternate data plane/controller/transport is introduced.

## Non-acceptance / stop conditions

A mock handler test (already accepted as component evidence), PG Lab result, model catalogue entry, standalone provider probe, controller readiness receipt, provider `COMPLETE` without same-turn passage, or a call from a different kernel is not Main acceptance. Do not repeat the already-passed support suites unless the exact code changes. If no zero-cost ordinary route is eligible, do not send; retain DRAFT with the exact safe failure evidence.

## Lifecycle / integration

FIOO-010 depends on the independently accepted Main data-plane port and its own read-only topology qualification, but not on OpenCode or Gemma acceptance. When its own prerequisites pass, it receives its own task-specific executor and serialized Main writer slot; it does not wait for a broad integration parent. Merge every independently tested and verified source slice into canonical `main` as soon as integration-ready. After merge, verify the merge commit and relevant tests against the actual merged `main`; never merge incomplete or untested code.
