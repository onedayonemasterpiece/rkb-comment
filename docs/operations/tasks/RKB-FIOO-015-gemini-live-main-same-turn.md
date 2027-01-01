## CURRENT OWNER CLARIFICATION — 2027-01-01 — Live is a multi-tool single-interaction production backend

FIOO-015 qualifies Gemini Live as one available production backend, not a mandatory caller for every operational post. Production uses one selected backend per post (RKB-INFER-001); four-way same-original execution is EXP-002 lab-only. Live's initial priority is immediately after OpenCode's existing free allowance and before the Gemini/Gemma reserve tier.

**The accepted Live behavior is one persistent interaction/WebSocket per post, not one function call per post.** Send the original text once. Keep the same Live Interactions v1beta session open while the model originates multiple result-dependent `rkb_search` calls. Execute each through the existing same-process RKB CLI; return a `function_result` correlated to the exact originating Live `call_id`; assign a distinct CLI `invocation_id` per tool call. Use the selected framework's supported sequential/blocking semantics for dependent calls and verify them, not assumptions. Do not complete/detach on intermediate idle/status updates or create a new Live session per search. Complete once only after the final structured answer and no pending calls; then receive `interaction.completed` and preserve full usage.

FIOO-018 owns the local deterministic multi-tool handler regression (at least three dependent CLI calls in one fake session). FIOO-015 consumes its accepted handler plus the current read-only framework compatibility discriminator and owns the real Main proof: supported initial-session handshake, explicit Live route authorization, shared-controller admission, complete modality/time/cost accounting (including any billable audio/transcript), same-process CLI + mounted Dataset access, and same-turn evidence. No provider send until every controller/route/cost gate is proven. The local mock test alone is not Live production acceptance.

No new session manager, session registry, queue, worker, daemon, alternate controller, provider client, transport, bridge or second CLI. Reuse the current Live handler, FIOO-017 usage producer, shared controller, one Main kernel and existing read-only RKB CLI. VK writes remain zero.

---

# RKB-FIOO-015 — Accept Gemini Live as the fourth Main inference caller

**Task ID:** RKB-FIOO-015  
**Problem Key:** inference.gemini-live.main.same-turn-rkb  
**Task type:** RUNTIME_DELIVERY / P0  
**Priority:** P0  
**Status:** DRAFT — FIOO-016's handler/test integration and FIOO-017's final usage receipt producer are merged on `main`; the remaining controller's full modality/time accounting contract and safe Main runtime path are not yet proven.  
**Role sponsor:** FIOO  
**Dependencies:** RKB-MAIN-009 (Main Dataset/PostgreSQL/shared CLI); RKB-FIOO-006 (selected Live architecture); RKB-FIOO-007 (accepted mock handler); RKB-FIOO-016 (handler/test integrated on main); RKB-FIOO-017 (validated final modality/time usage receipt producer); RKB-FIOO-005 (standard-provider topology; Live WebSocket path must be separately qualified).  
**Target:** Main Kaggle kernel `154177798`, latest attached Dataset; no separate Live runtime or bridge.  
**Canonical repository:** `onedayonemasterpiece/rkb-comment`, default branch `main`.

## Outcome

Gemini Live 1 is the fourth independently required screening inference caller, alongside OpenCode, standard Gemini GenerateContent and hosted Gemma GenerateContent.

For one genuine source-native original from the ordinary monitor/crawler feed (recoverable through SCREEN-002), Gemini Live receives the original as discrete text and independently screens it; it does not wait for OpenCode, standard Gemini or Gemma to return a positive result first. It originates the native `rkb_search` function call when evidence retrieval is needed, invokes the same Main-local provider-neutral RKB CLI against the latest mounted Dataset PostgreSQL read-only, receives the actual passages/source IDs/page locators/provenance in the same Live interaction and returns its own evidence-backed screening decision. The model path is native to Gemini Live; a standard GenerateContent call or a synthetic post cannot substitute.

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
5. Consume one complete real original from SCREEN-002 or the same existing monitor source record. A prior caller's `review`/`UNAVAILABLE` result does not suppress input; Gemini Live makes its own decision without a cross-caller positive gate. Run one Live interaction only if the existing shared controller's strict route/admission/accounting requirements are proven and the route is explicitly authorized; capture model/session/interaction/tool/call/invocation/run IDs, usage/cost and exact RKB passages. Preserve all Live-specific Paid-tier, zero-cost and modality/time accounting stop conditions above.
6. Independently read back same-run outputs and checkpoint; do not repeat a possibly-live external effect without reconciling its exact state.

## Acceptance

- Exact `gemini-live-1` and Live Interactions v1beta runtime are evidenced in Main.
- The ordinary shared controller authorizes this exact route and provides redacted reserve/call/finalize/usage accounting, including complete Live billing semantics.
- The model originates the native RKB function call for a real monitor-captured original, without waiting for another caller's positive decision; the same Main-local CLI queries the latest mounted Dataset read-only.
- Actual passages/source IDs/page locators/provenance return to the same Live turn and the final screening decision is correlated to that evidence.
- Exact model/session/interaction/tool-call/CLI UUID/run IDs, Notebook SHA, Dataset identity, operation/run IDs, output hashes and same-run readback are recorded.
- No synthetic input, direct API key, unapproved paid route, VK write, DB/Dataset write, raw secret exposure or duplicate call.

## Non-goals

This task accepts Gemini Live as a screening inference caller only. Draft generation is RKB-LIVE-001; pair-list persistence is DRAFT-002; owner debugging is DRAFT-003; VK publishing is VK-003. Do not collapse those into this task. No reply drafting.

## Closure

DONE only with a real, ordinary, Main/Kaggle Dataset-backed Gemini Live same-turn result and complete controller accounting. FIOO-007 mock PASS or an API capability page is not live acceptance.

## Read-only Live controller accounting discriminator — 2026-12-31

**Task-specific source investigation; no provider/runtime side effect.** The owner-required Live result now has a full final usage producer, but the currently integrated RKB controller client has no corresponding modality/time accounting input.

- Canonical RKB source pin: `rkb-comment/main` HEAD `404396bfa256585a83c19b9905ccd016df339832`; `google_ai/client.py` blob `dba3f62b5441fefd5b61a6a83a2139daf1c61472`. `UsageInfo` (lines 109–123) contains aggregate input/output/total tokens plus thought/reservation telemetry; it has no modality arrays or audio/time fields. `finalize_external_call` (lines 1470–1549) sends only `p_usage_input_tokens`, `p_usage_output_tokens`, `p_usage_total_tokens`, and `p_duration_ms` to `google_ai_finalize_interaction` (or the aggregate-only compatibility RPC). It cannot persist FIOO-017's modality/time values as currently written.
- The merged RKB Live result producer is present at handler blob `f551e0dbd278ebd560f937aebd0b316352faf51f`; it emits the validated final `interaction.completed.usage` object, including allowlisted aggregate, modality-array and time fields. That producer does not invoke or extend the shared controller.
- The RKB default-branch tree contains no migration or deployed RPC-definition source. Read-only sibling precedent at `events-bot-new/main` commit `74db556851f7c8f88492f7671e9674fcb7de1305` shows `migrations/007_google_ai_interaction_accounting.sql` and `supabase/migrations/20260731170000_google_ai_canonical_limiter_bootstrap.sql` defining the RPC with only the same three aggregate usage parameters plus duration; `20260731170723_google_ai_limiter_function_search_path.sql` alters only `search_path`. This is a source precedent, **not** proof of the currently deployed RPC signature and not an RKB code dependency.
- Supported host config lookup was checked without retrieving values: `host_probe.config_presence(source=project, keys=[DATABASE_URL, SUPABASE_DB_URL, SUPABASE_URL, SUPABASE_SERVICE_ROLE_KEY])` returned `target_denied: config presence source is not registered` at `2026-12-31T19:35:26.069Z`. The available project/host probe operation sets expose no SQL or deployed-RPC schema-read operation. No secret values were read.

**Decision / gate.** Do not add speculative RPC parameters or flatten the Live modality receipt into aggregate totals and call that full billing acceptance. The actual deployed `google_ai_finalize_interaction` signature and any existing modality-aware extension must be proven through an authorized read-only controller contract route. If it supports the required basis, the smallest RKB-owned adapter and one distinguishing unit test can be specified in this task. If the deployed boundary is aggregate-only, the missing capability belongs to the shared controller backend; no SQL write or sibling-repository change is permitted in this RKB task lane. Keep this task DRAFT, with provider sends and Main runtime work unstarted until that discriminator is resolved.

**Side-effect accounting:** RKB source changes 0; tests run 0; Kaggle/Main pushes/runs 0; controller reservations/provider sends 0; PostgreSQL/SQL/DB/Dataset writes 0; VK reads/writes 0.