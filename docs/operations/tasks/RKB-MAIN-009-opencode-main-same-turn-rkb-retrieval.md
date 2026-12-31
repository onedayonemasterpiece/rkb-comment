# RKB-MAIN-009 — Deliver one real OpenCode-to-RKB result in the Main monitoring turn

**Task ID:** `RKB-MAIN-009`  
**Problem Key:** `main.opencode.main-runtime.same-turn-rkb-retrieval`  
**Task type:** `RUNTIME_DELIVERY / P0`  
**Status:** `DRAFT` — do not dispatch until the exact existing OpenCode callback/runtime route and a genuinely eligible source input are available.  
**Role sponsor:** Global Driver  
**Target:** Main Kaggle kernel `zigomaro/rkb-vk-comments-monitor` / `154177798`; latest Dataset `zigomaro/rkb-pg-checkpoints`; PostgreSQL read-only; existing shared RKB CLI.  
**Supporting tasks/evidence:** RKB-MAIN-008 (native tool-turn attribution candidate, sponsor VERIFY); RKB-PG-001 (Dataset/PG/shared-CLI component acceptance); RKB-PG-008 (request-local search-stage diagnostics). RKB-INT-001 is retired and is NOT a dependency.  
**Canonical repository:** `onedayonemasterpiece/rkb-comment`, default branch `main`.

## Owner-visible result

During one ordinary Main monitoring cycle, an eligible original post causes the configured OpenCode model turn to invoke the existing native `rkb_search` tool. The same turn receives one or more real latest-Dataset-backed passages with exact source/document/book identity, printed-page locator and provenance. The monitor records a durable, correlated native-call receipt and the existing checkpoint/outbox completes without loss or duplicate processing.

This is one independently valuable caller outcome. It does not wait for Gemini, Gemma, corpus calibration or the final multi-cycle product gate.

## Current evidence and exact gap

- Main `154177798` is the owner-directed target and the latest accepted exact output is the single inner run `rkb-vk-monitor-20261231T003719Z`; outer versions `/43` and `/44` are not two cycles.
- The /44 Notebook bytes are pinned at SHA-256 `f221cbbe8a1e2f5e521bac337b07748e96fdd173a716b01f17d3cbb3e551856b`. The version-specific output receipt SHA-256 is `0d544adb0f048b5abcd2ac0d8e1106b829933336f3de1c2518474022665cd3e6`; it identifies the same inner run but does not embed the Notebook SHA or original push/request ID.
- That run opened the latest Dataset/PostgreSQL read-only (PostgreSQL 17.11, 83-row inventory, 1,739 extracted files / approximately 9.31 GB), but produced `candidate_count=0`, `rkb_queries_planned=0`, zero monitor-native calls and zero native receipts. This is not caller acceptance.
- A separate PG Lab component path returned actual Dataset-backed passages, but it does not prove a normal OpenCode call from Main. A standalone Main fixture returned a passage with `mock_turn_status=passed` and a signed-out model context; it is not acceptance either.
- RKB-MAIN-008's offline callback-attribution regression passed, but the canonical `rkb-comment` DevCoveer project did not expose a registered OpenCode v2.7.0 callback runtime. Do not infer the callback runtime from a connected model catalogue or unrelated OpenCode service.

## Required work

1. Re-read the current `main` source and this packet's supporting task packets. Do not assume historical candidate code is present in `main`.
2. Verify an already-supported OpenCode native callback/runtime route in the receiving execution context. Do not install, start, register or invent a runtime; do not make a standalone provider/model probe or rotate the configured model.
3. Identify an actually eligible original post from the ordinary monitor input. Do not manufacture a positive candidate, bypass UR-025, or weaken filtering to force a call. If no eligible post or supported model turn naturally exists, leave the task DRAFT and report the exact missing product input/capability.
4. Where a source change is genuinely required, make the smallest reviewed change in an isolated task-specific handoff based on latest `main`; pin the exact Notebook/source and metadata. One Main Notebook writer at a time. Never enter, reuse or clean the protected handoff `src_c4564d75bd084a8e02435924` (62 unique changes; cleanupSafe=false).
5. Run distinguishing focused regressions against the exact candidate before any Kaggle operation. A local fixture/mock is supporting evidence only.
6. Only with a changed, tested and reviewed candidate plus an eligible value-bearing input, perform one official `kaggle_cli(project="rkb-comment")` push/run; follow the exact operation to terminal and read back the same-version output bundle. No unchanged/no-op reruns.

## Acceptance criteria

All of the following must be evidenced in the same ordinary Main run:

- Exact Notebook SHA-256, kernel/version selector, push/request/operation identifiers where the provider exposes them, and terminal inner `run_id`; distinguish source-byte equality from provider request correlation.
- Exact OpenCode model/turn identity, assistant message ID, native tool-call ID, CLI invocation ID and `rkb_search` result all correlate to the same turn. Missing identifiers remain UNKNOWN; do not infer them.
- At least one real passage from the latest attached Dataset, with source/document/book ID, printed-page locator, excerpt and provenance; the tool result is delivered back to that same model turn.
- The ordinary monitor cycle completes with existing checkpoint/outbox invariants and idempotent post identity preserved; same-run log, triage audit, receipt and output hashes are independently read back.
- PostgreSQL remains read-only; DB/Dataset/VK writes = 0; paid inference = 0; no secrets are exposed; no retry/fallback/model rotation, alternate search algorithm, second CLI/controller, transport bridge or second runtime is introduced.

## Explicit non-acceptance

A PG Lab result, standalone fixture, synthetic tool callback, mock-turn status, provider catalogue row, OpenCode service process, zero-query Main run, or source SHA equality alone does not close this task. A terminal Kaggle status without correlated same-run passages and output readback does not close it.

## Lifecycle / integration

This task remains DRAFT until the existing callback runtime and natural eligible input pass preflight. When READY, it requires its own one-shot executor and one exclusive Main writer reservation. Task lifecycle is not a permanent parent gate: Gemini/Gemma and FQO corpus work proceed under their own tasks when their independent prerequisites are met.

Any independently passing source/test slice that is ready to integrate must be merged into canonical `main` in the same work window or as soon as its exact integration blocker clears. Never keep a verified independent slice in a long-lived branch/handoff. After merge, verify the merge commit and run the relevant tests against the merged `main`. Do not merge untested or incomplete code.
