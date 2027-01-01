## CURRENT OVERRIDE — 2027-01-01T09:24Z — Main /57 SDK importability readback: installed version below Live minimum

**Evidence source.** At `2027-01-01T09:24:35.931807Z`, DevCoveer `project_probe` for `rkb-comment` read only line 31 from the already-downloaded terminal-run artifact `.devcoveer/runtime-tmp/rkb-main012-v57-output-627efd3d/rkb-vk-comments-monitor.log`. The output-file readback reports 27,170 bytes, SHA-256 `46857a1fa534c27281038e1c4cf258afb5ef98cda81ea75d0039ad38c3fe339c`; this exactly matches PG Steward's full same-run log scan (47 lines, 0 skipped). Runtime identity from the accepted PG Steward readback: Main kernel `154177798/57`, inner run `rkb-vk-monitor-20270101T073857Z`, terminal COMPLETE. No Kaggle operation was started in this FIOO window.

**Observed dependency/importability values.**
- `google-genai` distribution version is `2.12.1`; `google.genai` is importable (`module_available=true`). The pinned official Google Live Interactions skill `google-gemini/gemini-skills/skills/gemini-live-api-dev/SKILL.md`, blob `c7c19e6256748a5981fd96235f92c10bbbf2a63d`, requires Python `google-genai >= 3.7.0` for the `v1beta` Live Interactions API and documents `client.interactions.create` / `client.aio.interactions.connect`. Therefore Main's observed `2.12.1` is below the documented minimum and does not qualify the Live Interactions route.
- The same report lists the embedded `google_ai` package and standard `rkb_googleai_rkb_cli_tool_turn` module as importable; the latter's source pin is `7c12c54298a26e13d8ed451b8b43e4c0c7f4d8ae`. This is the standard GenerateContent handler, not the Live screening handler. The report does not evidence the Live handler, Live caller, or Interactions create/connect methods in Main.
- Other redacted report values: cryptography `50.0.2` importable; Supabase module unavailable; Kaggle Secrets module available. The report explicitly records `provider_send=false`, `controller_reservation=false`, and `secret_retrieval=false`. These flags are diagnostic boundaries, not controller admission proof.

**Canonical Main source comparison.** Current no-ref Main Notebook blob `717292ba0b9aa360f39736bad91f6ccb665d63a1` has the cell-4 dependency metadata producer, but the Notebook contains no `pip install`, `requirements` pin, Live handler import/materialization, `interactions.create`, `interactions.connect`, or Live caller invocation. The existing report only observes the inherited runtime version; it does not upgrade the SDK. No Live handler importability was established by the /57 output.

**Decision / task disposition.** The previous UNKNOWN about the installed Main Google SDK is now replaced by an exact incompatibility: `google-genai==2.12.1` is present but below the official Live minimum `>=3.7.0`. Keep `RKB-FIOO-015=DRAFT`; do not create a child or a separate probe because the existing FIOO-015 packet already owns Stage-B SDK/package and caller delivery. After the active Global Driver releases the MAIN-010 Notebook writer/review boundary, the next FIOO-015 implementation step is to add the smallest Main dependency-delivery step that guarantees `google-genai>=3.7.0`, materialize/import the accepted RKB Live handler, and extend the same-run import-only receipt to prove the SDK floor plus the Live Interactions create/connect surface and handler import. This proof must keep provider send, controller reservation and secret retrieval false. Then separately establish the ordinary shared-controller Live route/admission and complete modality/time billing contract before any provider send. Do not invent RPC fields, flatten modality usage, use direct keys, or bypass the controller.

**Ownership and accounting.** Global Driver currently owns the exact MAIN-010 candidate review (Slack START `1798795360.905589`; selector `handoff:src_e2752107767a25331acb65ab`); this FIOO window did not enter it or write the Main Notebook/kernel. FIOO task claim: Slack `1798795509.576689`. This was a targeted read of one existing output line plus canonical source/reference reads; code/source paths changed 0, tests run 0, Kaggle push/run 0, provider sends/reservations 0, secret reads 0, SQL/DB/Dataset writes 0, VK actions 0. No runtime or product acceptance is claimed.

---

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

For initial same-turn qualification, one of the 20 complete source-native original bodies already present in SCREEN-002 v52 is sufficient; do not wait for the eight textless rows or protected SQLite integrity closure. Gemini Live receives that original as discrete text and independently screens it; it does not wait for OpenCode, standard Gemini or Gemma to return a positive result first. Full SCREEN-002 source-completeness remains a separate G5/final-production requirement. It originates the native `rkb_search` function call when evidence retrieval is needed, invokes the same Main-local provider-neutral RKB CLI against the latest mounted Dataset PostgreSQL read-only, receives the actual passages/source IDs/page locators/provenance in the same Live interaction and returns its own evidence-backed screening decision. The model path is native to Gemini Live; a standard GenerateContent call or a synthetic post cannot substitute.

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

## Stage A — shared-framework compatibility and supported SDK route (2027-01-01)

**Disposition: Stage A discriminator complete; Stage B remains unstarted / UNKNOWN.** This section records source/API compatibility only. No provider request, controller reservation, credential read, WebSocket session, Main Notebook/kernel operation, Kaggle push/run, SQL/DB/Dataset action or VK action occurred.

### Shared framework is not the selected Live Interactions transport

Canonical read-only reference `onedayonemasterpiece/live-interaction@main` was inspected at HEAD `e710e8e8143a3724d16250a6e439ccd178c279ca` (latest release observed: prerelease `v0.4.0-rc.18`, 2026-10-21; stable `v0.3.28`, 2026-10-11):

- `python/live_interaction/provider.py`, blob `975c6fa02d24cf8acf8fa36ceae6d84d6ea2bd0c`, hardcodes the BidiGenerateContent v1beta WebSocket and allowlists `gemini-3.8-live` / `gemini-3.8-live-extended-thinking`; its `run()` rejects other models. Discrete text is translated to legacy `clientContent`; tool results to `toolResponse.functionResponses`.
- `python/live_interaction/session_host.py`, blob `8757528bb183e87b3592a2635de40952e4d7fb75`, repeats the 3.8-only model set. The provider tests blob is `44bc220eb08eb1539874d2b4bec3fe8aa14bb532`; it tests the legacy Bidi messages, not Live Interactions.
- This is a material wire-protocol mismatch, not a missing model allowlist entry. Do not route the required `gemini-live-1` Live Interactions contract through this Bidi framework, and do not modify this sibling framework as an RKB implementation target.

### Supported official SDK surface exists; Main caller integration remains UNKNOWN

The official Google Gemini Live skill `google-gemini/gemini-skills/skills/gemini-live-api-dev/SKILL.md`, blob `c7c19e6256748a5981fd96235f92c10bbbf2a63d`, documents the supported Python route: `google-genai >= 3.7.0`, API `v1beta`, `client.interactions.create(model="gemini-live-1", store=False, ...)`, and `client.aio.interactions.connect(interaction.id, api_version="v1beta")`. It documents discrete `input`, model-originated `function_call`, matching `function_result` with the original `call_id`, `session.complete()`, `interaction.completed` and `session.detach()`. This differs from BidiGenerateContent.

RKB's current `scripts/production/rkb_gemini_live_rkb_cli_screening.py` blob `f551e0dbd278ebd560f937aebd0b316352faf51f` exposes the `LiveSession.send/receive/complete/detach` contract. Its focused test blob `7a2d23885204cd8131314788d7d19b44e90497bd` correctly keeps provider SDK construction outside the handler. The subsequent official SDK source discriminator recorded below establishes that the SDK connection itself implements these four methods, so no additional RKB session-wrapper class is needed. This does **not** establish Main's caller import/create/connect path, installed SDK version, controller admission, model eligibility, usage/cost accounting, same-process co-location, or a real Dataset-backed result.

### Stage A handoff to FIOO-018

This bounded discriminator resolves the exact Stage A dependency for FIOO-018. FIOO-018 may now implement and test only the repeated-call behavior against the existing abstract LiveSession and fake CLI boundaries. It must not add the provider SDK adapter, call a provider, or claim Main/controller acceptance. Once FIOO-018 local acceptance is complete, this task resumes Stage B: prove SDK package/version availability and the authorized Main caller's create/connect path, then the controller/accounting/Main gates through the existing authorized path.


## Stage B session-interface discriminator — 2027-01-01

**Decision-changing source/API result; read-only.** The official Python SDK's concrete Live WebSocket connection already implements the RKB handler's required session interface. A separate RKB wrapper/session-adapter class is unnecessary; the SDK connection can be passed directly to the existing handler once an authorized caller path creates and connects it.

- Official Google reference pin: `google-gemini/gemini-skills/skills/gemini-live-api-dev/SKILL.md`, blob `c7c19e6256748a5981fd96235f92c10bbbf2a63d`. It documents `google-genai >= 3.7.0`, API `v1beta`, `client.interactions.create(model="gemini-live-1", store=False, ...)` and `client.aio.interactions.connect(interaction.id, api_version="v1beta")`.
- Read-only official SDK source pin: `googleapis/python-genai`, `google/genai/_interactions_websocket.py`, blob `753d70a4e41962585586cd6bec0262650cf18a5f`. `InteractionWebSocketConnection` at lines 238 onward implements `send` (320–338), async-iterator `receive` (383–416), `complete` (419–425) and `detach` (445–458). `google/genai/_gaos/google_genai.py`, blob `ff2024093c6371220820b27a4ca92d76d4ab6239`, `AsyncInteractions.connect` at lines 748–775 returns the awaitable/context-managed connection context. The connection is marked experimental by the SDK source; preserve the pinned package/version in any later runtime proof.
- RKB consumer pin: `scripts/production/rkb_gemini_live_rkb_cli_screening.py`, blob `3577d5661a8a479a4755b34ea1394644108c8a4e`; its `LiveSession` protocol is the same four-method structural boundary. Focused test blob `e9746df197f78e4bb27ffe9380e8d62e31b2cc1f` correctly keeps provider SDK construction outside the handler. No handler change or wrapper is justified by the interface.
- This finding does **not** solve caller integration: an authorized Main caller still has to create the interaction using the existing shared-controller/secret/admission path, connect the SDK object, and pass that object to the existing handler. The canonical Main Notebook blob `8a9c703c518abe8066271dfc9e8b01bd51f759ff` contains no `google_ai`, `google.genai`, `google-genai` install/import or Live call site. This is a source declaration result only; actual `google-genai` availability in Kaggle kernel `154177798` remains UNKNOWN. The DevCoveer quality inventory at `2027-01-01T01:42:10Z` likewise reports dependency declaration, installed, served and acceptance states UNKNOWN; the project requirements manifest is not configured. Do not infer the base image's package contents from the Notebook source scan.
- The full billing/accounting gate remains open. RKB `google_ai/client.py` blob `dba3f62b5441fefd5b61a6a83a2139daf1c61472` exposes aggregate token usage in `UsageInfo`; `finalize_external_call` passes aggregate input/output/total tokens and duration, not Live modality arrays/time. FIOO-017's final `interaction.completed.usage` producer emits those additional fields. RKB main contains no deployed RPC definition/migration or authorized read-only schema route proving the deployed `google_ai_finalize_interaction` signature. No speculative RPC parameters, aggregate coercion, SQL write or sibling-repository change is warranted.

**Updated implementation decision.** Remove “build a custom Live session adapter” as a prerequisite. Reuse the official SDK connection object directly; keep the handler provider-neutral. Remaining Stage-B producers are (1) establish the SDK package/version and caller import in the actual Main process, (2) establish the shared-controller Live create/connect/admission path without bypassing reservation or secrets, and (3) prove the full modality/time billing basis through an authorized controller contract. The task remains DRAFT; no provider send or Main runtime attempt is authorized by this source-only finding. No new child task is created because the missing call-site/controller contract is part of the existing FIOO-015 runtime acceptance and its safe delivery depends on the active Main integration boundary.

**Window accounting:** code/source paths changed 0; tests run 0; Kaggle/Main pushes/runs 0; controller reservations/provider sends 0; credential reads 0; SQL/DB/Dataset writes 0; VK reads/writes 0.

## Current canonical Main delivery-probe producer — 2027-01-01

**New source evidence (not runtime acceptance).** The latest no-ref canonical `main` read is commit `26218ab6acad8088b4dadb1de749fbf74d64b831`; its Main Notebook is blob `717292ba0b9aa360f39736bad91f6ccb665d63a1`. This is newer than the earlier Notebook pin `8a9c703c518abe8066271dfc9e8b01bd51f759ff` cited in the Stage-B source scan.

- Cell 4 already contains an ordinary-run dependency evidence producer, `rkb_google_ai_dependency_metadata()`. It checks `importlib.metadata.version("google-genai")` and `importlib.util.find_spec("google.genai")` (along with the existing Supabase/cryptography dependencies), and includes distribution version plus module availability in `RKB_GOOGLEAI_DELIVERY_REPORT`.
- The same cell emits the marker `RKB_GOOGLEAI_DELIVERY_IMPORTABILITY` with that report. It explicitly records `provider_send=false`, `controller_reservation=false`, and `secret_retrieval=false`. This is suitable to establish the installed SDK distribution/version and importability from a normal Main same-run output; no additional dependency-inventory producer, standalone probe, or no-op Kaggle run is needed.
- This window inspected source only. The report's actual runtime values were **not** read back here; `google-genai` version/module availability therefore remain UNKNOWN until the ordinary Main run that executes this cell is terminal and its same-run output is read. Reuse that report from the current Main writer's normal integration/run/readback rather than scheduling an overlapping or repeat-only run.
- The current Notebook source scan found no `gemini-live`, `LiveSession`, `interactions.create`, `interactions.connect`, or Live caller invocation. The `rkb_googleai_rkb_cli_tool_turn` occurrence is the embedded standard GenerateContent handler definition, not an invocation from the monitor path. Thus the new report closes only the *evidence-producer* question; it does not establish the Live SDK session path, Live handler integration, controller authorization, modality/time accounting, or a same-turn result.

**Selection consequence.** Do not create a child task or separate runtime probe for installed `google-genai` evidence. Consume `RKB_GOOGLEAI_DELIVERY_IMPORTABILITY` from the exact ordinary Main run output when available. The next Live-specific implementation/acceptance remains inside this task: reuse the official SDK connection directly with the existing Live handler, but do not add/dispatch the Main Live caller or send a provider request until an authorized existing shared-controller route proves Live create/connect/admission and the complete modality/time billing basis. No guessed RPC fields, aggregate coercion, secret access, controller bypass, sibling-repository implementation, or new transport.

**Ownership and window accounting.** At source selection, Main Notebook/runtime writer was held by Global Driver Launcher job `5f977034-2cdb-4ca1-8c88-80a5f575d46c` (task-specific Slack START `1798793178.039309`); this window did not enter or write that scope. FIOO's separate active read-only investigation `82ed79b5-c678-4fc7-978e-66adb41ee4a6` is investigating standard-Gemini controller admission; no duplicate controller investigation was performed here. Source paths/tests changed: 0; tests: 0; Kaggle push/run/readback: 0; controller reservations/provider sends: 0; credentials: 0; SQL/DB/Dataset/VK actions: 0.


## Stage B Main materialization/import-path discriminator — 2027-01-01

**Purpose.** Resolve one implementation detail inside this existing FIOO-015 packet: what the accepted Live handler actually imports, and whether the current Main cell-4 materializer can make that import resolvable without a second transport/helper.

**Canonical source evidence.** Current no-ref main at inspection: c67cba6a7847cef02835620bd973728552381cd1. Main Notebook blob: f73ecad10c49a241b93d4467fb34ef4cb98d3b78. Accepted Live handler blob: 3577d5661a8a479a4755b34ea1394644108c8a4e; focused handler test blob: e9746df197f78e4bb27ffe9380e8d62e31b2cc1f. Existing standard-Google materializer test blob: 1a54eb18cb5473aa457a26914b76dee234edd9f8.

- Main cell 4 already has pip_install() (lines 28–39) and conditional install blocks (lines 41–89), but the current block installs the existing Pydantic/psycopg/upstream/BGE dependencies; it does not install google-genai or enforce its Live minimum version. The embedded RKB_GOOGLEAI_SOURCE_PINS / RKB_GOOGLEAI_SOURCE_TEXT contain the standard GenerateContent helper and google_ai package files, not the Live screening handler.
- The current dependency metadata/marker reads the installed google-genai version and google.genai module availability, but does not assert >=3.7.0 or prove Live Interactions methods/handler importability. The existing materialization regression tests the standard helper's flat runtime path and intentionally avoids importing provider/secret packages; it does not test the Live handler's import context.
- The accepted Live handler's first import is: from scripts.production import rkb_googleai_rkb_cli_tool_turn as cli. The current Main materializer places the standard helper at the flat /kaggle/working/rkb_googleai_rkb_cli_tool_turn.py path. Merely adding the Live handler file at a flat path would therefore not satisfy the handler's declared scripts.production import. The Stage-B implementation must make the existing helper resolvable under that declared package namespace (or use an equally small, explicitly tested import-equivalent arrangement); it must not copy in a second CLI or fork the helper.
- The existing Main /57 same-run marker previously recorded google-genai==2.12.1, importable but below the official Live minimum >=3.7.0; log SHA-256 46857a1fa534c27281038e1c4cf258afb5ef98cda81ea75d0039ad38c3fe339c. This remains exact prior runtime evidence. In this task window, the official DevCoveer Kaggle CLI read of Main 154177798/58 returned KernelWorkerStatus.COMPLETE (exit 0, no timeout). That read established terminal state only: this task window did not read /58 output files or claim any SDK/handler/importability result from it. Its task-specific output/checkpoint readback remains with the Global Driver owner recorded in the existing Slack handoff.

**Implementation consequence.** FIOO-015 itself (no child or separate probe) owns the next Stage-B code delta: use the existing conditional dependency installer to guarantee the documented SDK floor; materialize the accepted Live handler and its existing helper at a path consistent with the handler's scripts.production import; extend the existing delivery marker and focused materialization test to distinguish (1) SDK version/floor, (2) Live Interactions create/connect surface availability, and (3) actual Live handler importability, while keeping provider_send=false, controller_reservation=false, and secret_retrieval=false. Test the exact import path and do not instantiate a client or open a session in this proof. No new service, transport, provider client, controller, task, CLI, queue, retry or runtime probe is justified.

**Safety/acceptance boundary.** The current shared-controller source evidence still does not establish a Live-compatible full billing basis: its existing usage/finalize shape is aggregate-only, while FIOO-017's accepted final receipt contains modality/time fields. The deployed accounting contract and ordinary shared-controller Live admission remain UNKNOWN. Therefore this source finding does not authorize a provider send, reservation, secret read, or Main run that could invoke an unqualified provider route. Keep FIOO-015 DRAFT; no task promotion, child dispatch, code edit, test run, Notebook push/run, provider/controller call, secret access, SQL/DB/Dataset write, or VK action occurred in this window. Consume /58's allowlisted output only through the already assigned Main output-readback owner.
