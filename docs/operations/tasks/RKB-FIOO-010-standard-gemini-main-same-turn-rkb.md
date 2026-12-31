# RKB-FIOO-010 — Deliver one standard Gemini same-turn RKB result in Main

**Task ID:** `RKB-FIOO-010`  
**Problem Key:** `inference.gemini.standard.generate-content.same-turn-rkb`  
**Task type:** `RUNTIME_DELIVERY / P0`  
**Status:** `DRAFT` — waits only for the exact existing Main topology/source pins and an available exclusive Main runtime writer.  
**Role sponsor:** FIOO  
**Target:** Main Kaggle kernel `154177798`; latest Dataset `zigomaro/rkb-pg-checkpoints`; existing shared RKB CLI and existing GoogleAIClient/SecretsProvider/shared-controller path.  
**Dependencies:** RKB-FIOO-005 (Main same-process handler/CLI/controller topology, read-only qualification); RKB-FIOO-002 (structured GoogleAIClient contract); RKB-FIOO-003 (native handler mock contract); RKB-PG-001 (Dataset-direct CLI component baseline). RKB-INT-001 and combined RKB-FIOO-008 are superseded and are NOT dependencies.  
**Canonical repository:** `onedayonemasterpiece/rkb-comment`, default branch `main`.

## Owner-visible result

One ordinary standard Gemini GenerateContent function-call turn in Main invokes the existing native RKB handler, runs the same shared CLI against the latest mounted Dataset and receives real source-backed passage evidence in that same Gemini turn. The same-run receipt records the guarded controller accounting. This single-provider result is independently useful and independently accepted; hosted Gemma is a separate task.

## Required work

1. Re-read latest `main` and the exact FIOO-002/003/005 source/test pins. Confirm the direct native handler, existing shared CLI, GoogleAIClient, SecretsProvider and shared controller execute in the intended Main process. No new transport, controller, limiter, MCP/HTTP/socket bridge, Dataset copy or second runtime.
2. Use only the existing strict shared controller. A normal `google_ai.reserve_ok` must occur before secret retrieval, mark-sent and provider send. Capture redacted reserve, call, finalize and usage/accounting events correlated to the Gemini turn and CLI invocation.
3. Only a source/model/alias that the existing policy proves to be zero-cost and eligible may be sent. Paid inference is forbidden. If reservation fails, cost is not zero, or quota eligibility is not established by the ordinary guarded call, fail closed before provider send. Do not probe a provider outside the ordinary value-bearing cycle, use direct keys, rotate aliases, retry or fallback.
4. Use an ordinary eligible Main monitoring input; do not synthesize a positive post or bypass UR-025. One Main Notebook writer at a time; create a fresh task-specific handoff from latest `main`, never reuse the protected `src_c4564d75bd084a8e02435924` handoff.
5. If a change is required, pin exact source/Notebook SHA and metadata, add a distinguishing regression, test the exact candidate, then perform at most one justified value-bearing official Kaggle operation and read back the same-run output.

## Acceptance criteria

- One real standard Gemini same-turn function call returns at least one actual latest-Dataset-backed passage with exact document/book/source IDs, printed-page locator, excerpt and provenance to that same Gemini turn.
- The same-turn record binds model/alias (redacted as required), request/turn ID, native function-call ID, CLI invocation ID, source/page result and terminal run receipt without inferring missing identifiers.
- The exact existing controller reports the normal reserve/call/finalize/usage path. The reservation proves zero-cost eligibility at send time; no paid inference is made.
- Main's ordinary monitoring cycle and checkpoint/outbox complete; exact source SHA, run ID, log/audit/output hashes and same-run readback are recorded.
- PostgreSQL is read-only; DB/Dataset/VK writes = 0; secrets are not logged; no alternate data plane/controller/transport is introduced.

## Non-acceptance / stop conditions

A mock handler test, PG Lab result, model catalogue entry, standalone provider probe, controller readiness receipt, provider `COMPLETE` without same-turn passage, or a call from a different kernel is not acceptance. If no zero-cost ordinary route is eligible, do not send; retain DRAFT with the exact safe failure evidence.

## Lifecycle / integration

FIOO-010 is independent from the OpenCode and Gemma task outcomes. When its own prerequisites pass, it receives its own task-specific executor and serialized Main writer slot; it does not wait for a broad integration parent. Merge every independently tested and verified source slice into canonical `main` as soon as integration-ready. After merge, verify the merge commit and relevant tests against the actual merged `main`; never merge incomplete or untested code.
