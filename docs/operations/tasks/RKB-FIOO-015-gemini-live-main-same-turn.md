# RKB-FIOO-015 — Accept Gemini Live as the fourth Main inference caller

**Task ID:** RKB-FIOO-015  
**Problem Key:** inference.gemini-live.main.same-turn-rkb  
**Task type:** RUNTIME_DELIVERY / P0  
**Priority:** P0  
**Status:** DRAFT — wait for FIOO-016's two-file handler integration and a source-backed safe Live controller/Main runtime path.  
**Role sponsor:** FIOO  
**Dependencies:** RKB-MAIN-009 (Main Dataset/PostgreSQL/shared CLI); RKB-FIOO-006 (selected Live architecture); RKB-FIOO-007 (accepted mock handler); RKB-FIOO-016 (handler/test integrated on main); RKB-FIOO-017 (validated final modality/time usage receipt producer); RKB-FIOO-005 (standard-provider topology; Live WebSocket path must be separately qualified).  
**Target:** Main Kaggle kernel `154177798`, latest attached Dataset; no separate Live runtime or bridge.  
**Canonical repository:** `onedayonemasterpiece/rkb-comment`, default branch `main`.

## Outcome

Gemini Live 1 is the fourth independently required screening inference caller, alongside OpenCode, standard Gemini GenerateContent and hosted Gemma GenerateContent.

For one natural fresh post from the ordinary monitor/crawler feed, Gemini Live accepts the post as discrete text, originates the native `rkb_search` function call when evidence retrieval is needed, invokes the same Main-local provider-neutral RKB CLI against the latest mounted Dataset PostgreSQL read-only, receives the actual passages/source IDs/page locators/provenance in the same Live interaction and returns a strict evidence-backed screening decision. The model path is native to Gemini Live; a standard GenerateContent call or a synthetic post cannot substitute.

## Selected session contract

Use the selected `gemini-live-1` model through Live Interactions API `v1beta` over WebSocket. Use discrete text input, native `function_call` / matching `function_result`, final model transcript extraction, `interaction.status_update=idle` → `session.complete()` → `interaction.completed`, then the SDK-supported `detach()` lifecycle. No microphone PCM. Discard audio output without recording/playing it, while accounting for actual billed audio/transcription usage.

Every RKB CLI call uses the exact three-field JSONL object `query`, `source_ids`, `invocation_id`; the generated invocation UUID is distinct from the Live `call_id`. Preserve exact matching responses and evidence tuples. A screening decision cannot cite a source/passage/locator absent from the returned CLI result.

The FIOO-017 helper exposes the final cumulative `interaction.completed.usage` fields for this task's exact interaction. Consume that receipt without adding `usage_update` deltas. FIOO-015 still owns proof that the existing shared controller can account the complete reported modality/time billing basis; the supporting helper does not establish eligibility, cost or controller acceptance. Missing usage or unaccounted billable dimensions remain UNKNOWN and must not be coerced to zero.

## Hard admission and runtime gates

Before any provider send, prove from the existing shared inference controller (not a probe or direct-key path) that the exact Live model/alias/project route is eligible, reservation is admitted, quota/cost policy is respected, and usage/call/finalize semantics account for the whole Live interaction, including billable output audio/transcript. If the route is not eligible or controller support is unproven, fail closed before secret retrieval/mark-sent/provider send; retain the exact blocker as UNKNOWN or BLOCKED. Do not spend or route around it.

Prove the Live session, handler, shared CLI child and mounted Dataset/PostgreSQL reader can coexist in the same Main process/runtime. No HTTP/MCP/sidecar bridge, second CLI, second DB, local Dataset copy or cross-kernel transport.

## Execution

1. Re-read canonical main and the accepted FIOO-016 merge/source/test receipts.
2. Source-inspect the current shared controller to establish whether Live Interactions WebSocket/session lifecycle is supported and accounted. Do not reveal raw secrets or inspect key values.
3. Prove package/SDK versions and the Live handler can import and run inside the target Main kernel without starting a provider call.
4. Prove the existing controller's normal reservation/admission path for a natural eligible model turn; do not make a standalone reservation/provider probe.
5. On one naturally acquired fresh post that passes the ordinary monitor admission rules, run one controller-authorized Live interaction; capture model/session/interaction/tool/call/invocation/run IDs, usage/cost and exact RKB passages.
6. Independently read back same-run outputs and checkpoint; do not repeat a possibly-live external effect without reconciling its exact state.

## Acceptance

- Exact `gemini-live-1` and Live Interactions v1beta runtime are evidenced in Main.
- The ordinary shared controller authorizes this exact route and provides redacted reserve/call/finalize/usage accounting, including complete Live billing semantics.
- The model originates the native RKB function call for a natural post; the same Main-local CLI queries the latest mounted Dataset read-only.
- Actual passages/source IDs/page locators/provenance return to the same Live turn and the final screening decision is correlated to that evidence.
- Exact model/session/interaction/tool-call/CLI UUID/run IDs, Notebook SHA, Dataset identity, operation/run IDs, output hashes and same-run readback are recorded.
- No synthetic input, direct API key, unapproved paid route, VK write, DB/Dataset write, raw secret exposure or duplicate call.

## Non-goals

This task accepts Gemini Live as a screening inference caller only. Draft generation is RKB-LIVE-001; pair-list persistence is DRAFT-002; owner debugging is DRAFT-003; VK publishing is VK-003. Do not collapse those into this task. No reply drafting.

## Closure

DONE only with a real, ordinary, Main/Kaggle Dataset-backed Gemini Live same-turn result and complete controller accounting. FIOO-007 mock PASS or an API capability page is not live acceptance.
