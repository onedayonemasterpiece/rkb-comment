## CURRENT OWNER CORRECTION — 2027-01-01 — Gemini Live is unlimited; no common-framework or per-post quota gate

This DONE investigation contains historical hypotheses and old acceptance questions. The owner has clarified that Gemini Live 1 is unlimited for this product at the provider-admission layer and is not included in the common cross-project limits framework. The historical statements below asking for Live controller authorization, quota/cost eligibility, an owner-set per-post budget, or one shared-controller lease across the Live session are superseded. Do not reopen this investigation or create a new framework extension for Live.

The application—not a provider limiter—bounds Live inference volume. Reuse the existing Main workload envelope of at most 28 selected wall sources and at most one post-level triage item per selected wall per normal cycle (new or pending/retry). The existing FQO-owned recall-first deterministic prefilter runs first; only its eligible/pass-through posts can reach the one-runner router. This means at most 28 wall-post inference inputs per cycle before filtering, and fewer Live sessions whenever the prefilter or routing selects another outcome. Do not create a new post quota, per-post spend cap, filter task, or duplicate filter owner.

Keep `interaction.completed.usage` as a normal result/provenance receipt. It is telemetry, not a Live admission gate. RKB-FIOO-015 owns the runtime Live caller/same-turn proof. FIOO-019 applies only to standard Gemini and hosted Gemma and does not gate Live.

---

# RKB-FIOO-006 — Gemini Live as the fourth inference mode for post screening

**Task ID:** RKB-FIOO-006  
**Problem Key:** inference.gemini-live.rkb-cli-post-screening  
**Task type:** INVESTIGATION  
**Priority:** P0  
**Status:** DONE — architecture/design investigation complete; mock-first implementation child RKB-FIOO-007 was registered and dispatched, then BLOCKED before edits by the missing native DevCoveer task-bound worktree capability. This closes only the investigation, not Gemini Live production acceptance.  
**Role sponsor:** FIOO  
**Parent:** RKB-FIOO-001 — existing shared Google controller and Gemini/Gemma RKB integration  
**Related task:** RKB-FIOO-005 — standard Gemini/Gemma handler-to-Kaggle CLI runtime topology (separate packet/executor; do not duplicate or edit it)  
**Product repository:** onedayonemasterpiece/rkb-comment, default branch main

## Owner-requested product outcome

Add Gemini Live as the **fourth distinct inference mode** alongside:
1. OpenCode native tool → shared RKB CLI;
2. standard Gemini GenerateContent function call → shared RKB CLI;
3. hosted Gemma GenerateContent function call → shared RKB CLI;
4. Gemini Live session/tool call → the same shared RKB CLI.

The Live model examines one candidate post and decides whether it has a substantive historical, regional or factual subject for which RKB material could support a useful evidence-backed comment. When knowledge retrieval is useful, the model must originate a native Live API function/tool call to the existing shared RKB CLI and receive the real result in the same model turn. It is an additional inference route, not a second triage engine or replacement of the existing three routes.

The user explicitly requested this fourth mode on 2026-12-29. This owner decision supersedes the older FIOO-001 sentence that described Gemini Live as an optional audio/transcription experiment outside required text acceptance.

## One primary question

What is the smallest supported Gemini Live API/session architecture that lets the Live model accept the candidate post, originate a native RKB search function call, invoke the existing provider-neutral CLI in the process that can read the Kaggle-mounted Dataset PostgreSQL, receive correlated real passages/source IDs in the same turn, and remain within the existing shared Google controller's credential, quota, cost and accounting policy?

## Person-level outcome, product gap and root component

- **Who notices/how often:** the comment-triage pipeline and its product owner, once for every candidate post routed through this fourth inference mode.
- **Concrete gap:** the owner explicitly requested a fourth model path using Gemini Live, but the canonical product currently describes only OpenCode plus standard Gemini/Gemma GenerateContent handlers. There is no accepted Gemini Live session/tool-call adapter, post-screening result contract or same-turn RKB evidence receipt.
- **Root component:** the missing integration boundary is a Live API session client plus native function-call event handler, connected to the existing shared controller and the same CLI execution context as the Dataset-backed PG path. It is not a missing audio file, a missing search engine or a reason to create a remote tool gateway.
- This is an explicit product-scope addition, not a claim that the existing three inference modes are malfunctioning.

## Official API evidence available at task creation

Current Google documentation:
- Live API overview: https://ai.google.dev/gemini-api/docs/live-api
- Live API tool/function calling: https://ai.google.dev/gemini-api/docs/live-api/tools

The documentation says:
- Gemini Live 1 (model ID gemini-live-1) is Stable / GA and is recommended for production voice agents and multi-step tool calling.
- The Live API accepts text input as well as audio. The official BidiGenerateContent example sends a plain text prompt using send_client_content / sendClientContent and then receives a native toolCall event.
- Function declarations are configured on the Live session. Function/tool responses must be handled manually; unlike GenerateContent, Live API does not automatically execute or handle tools.
- Gemini Live 1 supports synchronous and asynchronous function calling. In default/MINIMAL thinking mode it supports BLOCKING behavior; the API documents that LOW/MEDIUM/HIGH modes allow only NON_BLOCKING calls.
- Live output is audio (24 kHz PCM for BidiGenerateContent) with optional text transcriptions. Tool-call events are separate from generated audio data.
- The Live Interactions API has separate function_call/function_result JSON events. The BidiGenerateContent route uses the Live session's native function-call and send-tool-response events.

Consequences for the requested post-screening use case:
- Start with text input containing the post; do not fabricate microphone PCM merely to satisfy an assumed audio-only interface. The official API already accepts text.
- If the selected Live output configuration emits audio chunks, drain them into a discard sink for this non-voice screening workload; do not play, retain or publish generated audio. Capture the supported text transcript/tool-call events needed for the product decision.
- Only consider deterministic synthetic PCM input as a test fallback if an exact SDK/API incompatibility is experimentally demonstrated despite the documented text-input route. No continuous silent-audio loop, no fake VAD activity and no audio stream solely to keep a session open.
- Treat gemini-live-1 as the initial candidate, not an already approved production route. Compare BidiGenerateContent and Live Interactions only as needed to choose the smallest supported server-side SDK path. Do not select Gemini Live Duplex 1 by default; its full-duplex audiovisual capabilities are not required for one-post-at-a-time text screening.

## Required architecture and design outputs

Deliver an evidence-backed design containing:

1. **API/model choice.** Identify the exact Gemini Live model ID, API surface (BidiGenerateContent or Live Interactions), SDK version/runtime and supported text-input + function-call event path. Explain the chosen route against the alternative using official API capability evidence.
2. **Session sequence.** Show: create a bounded session for one candidate post; send post text; receive native function call; invoke the same RKB CLI directly; correlate by the existing three-field CLI request; send the function response into that Live session; receive the model's post-screening result in the same turn; close the session. Define which stream events indicate tool-call completion and turn completion.
3. **Audio handling.** Prove whether input audio is unnecessary. Describe the minimum output-audio receive/discard sink if the API requires AUDIO response modality. Do not add microphone capture, synthetic PCM production, VAD, speech-to-text, audio persistence or playback unless a distinguishing test proves it is necessary for the owner-requested behavior.
4. **RKB tool contract.** Reuse the exact provider-neutral request fields query, source_ids and invocation_id; invocation_id is a fresh UUID and is not the Live API function-call ID. Return actual passages, source/document IDs, passage/source IDs, pages/locators, excerpts and provenance to the same Live model turn. No MCP, HTTP sidecar, remote tool gateway, copied CLI, second search implementation or Python prefetch.
5. **Post-screening decision contract.** Specify the minimum returned decision needed by existing triage: whether a substantive subject exists, whether RKB evidence makes a useful comment supportable, a concise grounded reason, and the exact passage/source references. Preserve UR-025 unchanged; do not change filters, thresholds or exclusions in this task.
6. **Controller/cost/accounting fit.** Trace the existing Google shared controller path and determine whether it can authorize and account for a Live API session, including reservation, mark-sent, provider/session lifecycle, finalization, model mapping, usage metadata and quota/cost limits. Inspect model registry/capability evidence without reading raw keys or secret files. If the Live model lacks an approved alias/model/quota route, report the exact current-controller boundary and create only a scoped controller-owned follow-up; never make a direct-key provider call or register a second limiter.
7. **Runtime placement.** Coordinate read-only with RKB-FIOO-005's standard Gemini/Gemma handler-to-Kaggle CLI topology result. The Live handler and CLI must share an already-supported process/runtime that can access the mounted Dataset PostgreSQL inside Kaggle; do not invent an external bridge. State exactly where provider session creation, function callback, CLI call, PostgreSQL and result return execute.
8. **Implementation breakdown.** If the supported architecture is viable, create the smallest linked implementation packet(s) on canonical main: mock-first Live session/function-handler adapter and focused contract test; any separate Notebook/Kaggle delivery only if the architecture proves an executable changed Notebook is required; any controller support only if a concrete missing capability is evidenced. Every new implementation packet gets a READY row and its own distinct one-shot dispatch in the same creation window. Do not implement code inside this investigation.
9. **Acceptance matrix.** Define mock and live acceptance separately: mock only the Live SDK/session boundary and CLI child process, using recorded golden RKB fixture evidence; live acceptance uses the real Live model through the existing shared controller and the same CLI against latest Dataset PostgreSQL inside Kaggle. Require model-originated toolCall, exact UUID correlation, actual real passages/source IDs/locators/provenance and the final screening result in the same turn.

## Hypotheses, counterargument and cheapest discriminating tests

- **H1 — text-first Live path:** gemini-live-1 accepts post text through the documented Live text-input method, calls the RKB tool, and produces its final decision; audio output can be discarded. This is the preferred minimal hypothesis.
- **H2 — audio input is required by the chosen SDK/API route:** the particular existing SDK adapter may expose a narrower interface than the documented API. Counterargument: the official Live docs explicitly demonstrate text input; do not fabricate microphone audio without a reproducible SDK/API limitation.
- **H3 — Live API bypasses the common controller:** the existing controller may only cover GenerateContent and may not expose Live session/accounting. Counterargument: the same underlying Google project/API-key scopes could potentially be reserved and finalized by an existing controller-owned path. Prove with source and controller contract, not assumptions.
- **H4 — Live callback is outside Kaggle:** provider callback may execute on an external host while the CLI and mounted PostgreSQL are Kaggle-local. Use RKB-FIOO-005's traced process topology as an input; do not create an HTTP/MCP bridge.
- Cheapest discriminator 1: a mock Live SDK/session test that sends the post as text and receives a native functionCall, invokes the fake CLI child, sends the correlated function response, and returns a same-turn result. No network or provider call.
- Cheapest discriminator 2: read-only inspect the exact current controller model/route/accounting capability for gemini-live-1. No reservation probe, no provider send, no secret access.
- Cheapest discriminator 3: compare handler process placement with the completed RKB-FIOO-005 investigation and existing PG Lab Kaggle runtime; do not repeat PG v25 or start a duplicate kernel operation.

## Bounded scope and non-goals

- Read only canonical main registry/packets, first Handoff override, active Slack thread, current official Google Live docs, the existing RKB CLI, Gemini/Gemma adapter/controller contracts and FIOO-005 topology evidence.
- DevCoveer code/test development is mock-first only; use the existing recorded RKB Search fixture. No local PostgreSQL/BGE, no Dataset blob download, no scratch-storage investigation.
- Real database acceptance, if reached by a later implementation task, must execute inside Kaggle against the attached latest Dataset. SQL remains read-only.
- No raw key/secret/env reads or exposure. Do not ask for new keys. Do not bypass controller or alter alias/ACL/limit policy.
- No paid or live provider inference during this investigation. A provider smoke is a later separately scoped action after the existing controller's active eligibility and accounting contract are proven.
- No VK writes/comments/posts/replies; no DB/Dataset mutation; no Notebook push/run/cancel; no PR merge/deploy.
- No new queue, scheduler, lease, service, network listener, MCP server, HTTP wrapper, process proxy, retry loop, cache, persistent session registry, fake mic stream, audio recording/playback or production mock flag.
- Do not change the RKB CLI schema or search algorithm. Do not alter UR-025 or existing triage filter behavior.
- Do not edit RKB-FIOO-005's packet or the active provider-client PR scopes. The FIOO sponsor owns the cross-task registry integration and acceptance.

## Closure criteria

Close DONE only when the exact Live model/API/SDK path, text/audio behavior, native function-call roundtrip, direct CLI/process topology, controller policy/accounting, post-screening result contract and distinguishing mock/live acceptance plan are established from authoritative docs/source/receipts. If production controller or process placement is not yet provable, leave the exact blocker UNKNOWN and register only the justified implementation/controller follow-up(s) without claiming live acceptance. Any warranted implementation tasks must be registered and one-shot dispatched before this investigation closes.

## Devserver simplicity and execution rules

- This packet is architecture/design only; do not edit production source, Notebook, controller, credentials or runtime.
- The explicit owner decision is the user request to add Gemini Live as a fourth inference mode. Who notices/how often, concrete new capability gap and root component are stated above.
- One distinguishing test: text post → native Live function-call event → direct shared CLI request with exact invocation UUID → matching function response → same-turn result; fail when the function call or CLI correlation is absent.
- Do not add any state, feature flags, synthetic input-audio modes, retries, timer/polling/session registries, queues, controllers, gateways or extra gates without an independently demonstrated missing mechanism.
- Any implementation child prompt must include [CHANGE START] before edits, the exact base SHA/worktree, the observed behavior/root, the one distinguishing test, a small production LOC budget (target ≤120 net lines unless a concrete interface requires more), and the Devserver simplicity table.
- Mandatory prerequisite before writing implementation child prompts: read and obey https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md (already read by this sponsor window).
- Keep Gemini Live implementation independent from FIOO-002/004 Google GenerateContent client PR files unless source evidence proves a strictly necessary shared interface change. If shared client files need a change, coordinate with the FIOO sponsor and create one tightly scoped child task with explicit overlap resolution.

## Investigation result posting

- Post a task-specific [TASK CLAIM RKB-FIOO-006] before substantive execution.
- Post [INVESTIGATION RESULT RKB-FIOO-006] with the selected API/model/transport, text-vs-audio decision, exact session/tool event sequence, controller/runtime topology, acceptance matrix, counterargument and UNKNOWNs.
- If a linked implementation task is created, it must have its own READY row and task-specific one-shot Launcher job in the same creation window; record request/job/chat IDs. Never self-execute that implementation task as a substitute.

## Dispatch record — 2026-12-29T19:59Z

- Status: DISPATCHED; one-shot architecture/design investigator on Маяк/desktop.
- request_id: rkb-fioo006-gemini-live-post-screening-architecture-mayak-20261229-2035-01
- job_id: eedf5b9b-86aa-406b-b828-1373638c7df5
- Initial delivery readback: QUEUED / not_started at 2026-12-29T19:59:51.400Z. Reconciled same exact job to SENT/model_status=started at 2026-12-29T20:00:41.416Z, device Маяк, chat_id 6b34115b-1738-83eb-bcd0-8834cf4dbf41, chat_url https://chatgpt.com/c/6b34115b-1738-83eb-bcd0-8834cf4dbf41.
- Exact task-specific Slack claim: 1798574449.713589. Task status is IN_PROGRESS (model started + task claim); FIOO sponsor retains integration/acceptance.
- Slack thread: https://mira-projects.slack.com/archives/C0C8RT9JB2P/p1798468236395289
- Dispatch window: user-originated persistent-goal continuation; no recurring Launcher job_id was supplied to the sponsor window.
- Current state: model started and task-specific [TASK CLAIM RKB-FIOO-006] received at Slack ts 1798574449.713589; registry status IN_PROGRESS. Continue the bounded architecture/design; create and dispatch separately scoped implementation children only where source/API evidence justifies them. Do not duplicate this job.



---

# Investigation result — 2026-12-29

## Executive decision

**Protocol decision: VIABLE. Production integration decision: NOT YET AUTHORIZED / NOT PROVEN.**

Use **Gemini Live 1, exact model ID `gemini-live-1`, through Live Interactions API over WebSocket, API version `v1beta`**, not BidiGenerateContent for this new server-side handler. Live Interactions is explicitly the WebSocket path for server-to-server Python services; it exposes explicit `input`, `function_call`, `function_result`, status, usage and completion events. Gemini Live 1 also supports BidiGenerateContent, but Bidi is not the selected new implementation path because Live Interactions more directly matches the requested one-post JSON event exchange.

Separate the support claims:
- **Model:** Stable / GA.
- **Live Interactions endpoint and SDK public schema:** `v1beta`, subject to API evolution.
- **Minimum Python SDK for public typed Live Interactions schemas/events:** `google-genai >=3.11.0`. The current upstream Python SDK release visible on 2026-12-29 is `3.12.0` (released 2026-12-18).
- **Existing shared controller dependency:** its repository only declares `google-genai>=1.75.0`; that lower bound does not guarantee the Live Interactions typed API. Actual installed package in any Kaggle/runtime image was not inspected and remains UNKNOWN.

Google sources:
- [Live API overview/model and transport matrix](https://ai.google.dev/gemini-api/docs/live-api) — `gemini-live-1` Stable/GA and Live Interactions + Bidi support.
- [Live Interactions API](https://ai.google.dev/gemini-api/docs/live-api/live-interactions) — `v1beta`, SDK `>=3.11.0`, discrete text turns, server-side WebSocket, authentication and event protocol.
- [Live API tools](https://ai.google.dev/gemini-api/docs/live-api/tools) — native functions supported; client must manually execute and send function responses.
- [Gemini Live 1 model page and prices](https://ai.google.dev/gemini-api/docs/models/gemini-live-1).
- [Python SDK release history](https://github.com/googleapis/python-genai/releases).
- Exact Python SDK implementation of `session.send(str)`: [`_serialize_client_payload` lines 1634–1645](https://github.com/googleapis/python-genai/blob/main/google/genai/_interactions_websocket.py#L1634-L1645).

## Exact one-post session and function sequence

The session configuration contains one native custom function `rkb_search(query, source_ids?)`. The system instruction tells the model to first decide if the candidate is substantively historical/regional/factual; only when RKB retrieval can materially support a useful comment should it call `rkb_search`. This is a one-post interaction, not a conversational session.

1. **Controller admission, if and only if the owner first approves it.** Proposed sequence is to reserve one `gemini-live-1` interaction using the existing shared Google controller, resolve only the leased existing key, and mark the provider send before creating the interaction. This task did not call `reserve_external_call`, resolve a key or send a provider request.
2. **Create one interaction.** Python SDK shape:
   ```python
   interaction = await client.aio.interactions.create(
       model="gemini-live-1",
       store=False,
       system_instruction=POST_SCREENING_INSTRUCTIONS,
       tools=[RKB_SEARCH_DECLARATION],
       generation_config={"thinking_level": "minimal"},
       api_version="v1beta",
   )
   ```
   The model's Live Interactions session must use `store=False`.
3. **Attach one server-side WebSocket** with `client.aio.interactions.connect(interaction.id, api_version="v1beta")`. Server WebSocket authentication is `x-goog-api-key`; the current controller must approve the existing key/project for both the create and Live transport. This is not a new-key request.
4. **Send only text.** `await session.send(post_text)`. The current Python SDK serializes this exact string form to:
   ```json
   {"event_type":"input","content":[{"type":"text","text":"...post text..."}]}
   ```
   This is the documented Live Interactions discrete `input` turn. No audio bytes, PCM, microphone, VAD or synthetic audio loop is involved.
5. **Receive a model-originated `function_call`.** Accept only function name `rkb_search`; read the function's `call_id`, `name`, and `arguments.query` / optional `arguments.source_ids`. Reject unexpected function names or extra calls; do not start a second search/agent loop.
6. **Invoke the existing CLI directly in the same process environment.** Construct the exact JSONL request keys `query`, `source_ids`, `invocation_id`. Generate a fresh UUID for `invocation_id`; it is distinct from the Live `call_id`. The CLI echoes the UUID; verify exact equality before accepting the response. `source_ids` is present as a key even when null. Do not add a different retrieval path.
7. **Manually return the tool result to the same Live session:**
   ```json
   {
     "event_type": "function_result",
     "call_id": "<exact function_call.call_id>",
     "name": "rkb_search",
     "is_error": false,
     "result": { "...": "actual RKB CLI JSON response" }
   }
   ```
   The Live call ID correlates the model function event; the independent CLI UUID correlates the process request and response. Live does not automatically execute client functions.
8. **Receive the same-turn model decision.** Read only model-originated final transcript events (`output.transcript.delta` / `output.transcript.stop`, `source="model"`, `transcription_type="final"`). Ignore user/interim transcript events. If audio output events are emitted, drain `output.audio.append` without buffering, persisting, recording or playing the PCM. `output.audio.stop` marks an audio segment boundary, not the end of multi-step thinking.
9. **Turn/session completion.** After the model has returned its final decision and `interaction.status_update.status == "idle"`, send `session.complete()` (wire event `interaction.complete`) and keep receiving until terminal `interaction.completed`. Only then close/exit the session context. Do not mistake disconnect/detach for server-side completion.
10. **Finalize controller accounting** with the Live interaction ID, terminal state and total usage only after controller ownership defines how to aggregate all `usage_update` deltas and handle interrupted/lost usage. This is a design prerequisite, not implemented here.

The Live Interactions docs state that `function_call` includes `call_id/name/arguments`; `function_result` must match `call_id` and `name`; `interaction.status_update` reports `idle`; `interaction.complete` requires waiting for `interaction.completed`; `usage_update` emits incremental per-turn token usage on token-billed `gemini-live-1`. References:
- [Client/server event reference](https://ai.google.dev/gemini-api/docs/live-api/live-interactions#wire-events).
- [Function calling example and exact response matching](https://ai.google.dev/gemini-api/docs/live-api/live-interactions#tools).
- [Python SDK string serialization](https://github.com/googleapis/python-genai/blob/main/google/genai/_interactions_websocket.py#L1634-L1645).

## Audio and cost conclusion

- **Input audio is unnecessary and must not be fabricated.** `gemini-live-1` explicitly supports discrete text input. `gemini-live-duplex-1` does not accept mid-session discrete text; it is not the appropriate model for this task.
- **Output audio can be discarded operationally**, but discarding it does not make the audio generation free. The model page describes audio plus transcript output and lists paid output token rates of $12.00/1M audio tokens and $4.50/1M text tokens. Google support guidance on native-audio Live variants further says output transcription text is billed in addition to audio output; its model-specific examples discuss earlier Live models and identify `gemini-live-1` as the audio-only-response replacement. Therefore, treat audio/transcript billing as a material cost risk; do not quote an exact per-post cost until the Live `usage_update` payload and production pricing path are approved and measured.
- No audio file, output recording, playback or synthetic microphone input is warranted.

## Post-screening result contract

The Live model must return one strict JSON object, not draft a VK comment:

```json
{
  "substantive_subject": true,
  "rkb_evidence_supports_useful_comment": true,
  "reason": "Concise explanation grounded in the post and returned passages.",
  "evidence_refs": [
    {
      "source_id": "exact CLI source ID",
      "passage_id": "exact CLI passage ID",
      "locator": "exact CLI page/section/locator"
    }
  ]
}
```

Validation rules:
- Both booleans are mandatory.
- `reason` is non-empty and concise; it must explain the positive/negative screening decision without importing unsupported facts.
- Every `evidence_refs` triple must exactly match a passage/source/locator tuple in this invocation's CLI result. No inferred or fabricated page/source references.
- `rkb_evidence_supports_useful_comment=true` requires `substantive_subject=true` and at least one exact supporting CLI passage.
- No tool call, empty retrieval or no relevant passage means the evidence-support boolean is false and `evidence_refs=[]`.
- A non-substantive post cannot claim RKB-supported commentability.
- This is a screening result only; downstream comment generation/writes remain separate and are not authorized here.

**UR-025 and every current triage filter/exclusion remain unchanged.** This new decision does not relax UR-025, promote a candidate by itself, or bypass existing media, region, quality and commentability filters.

## Shared controller investigation — read-only source evidence

Inspected the separate shared controller repository `onedayonemasterpiece/events-bot-new`, default `main`, source HEAD `cb37b77d72b7c6f6d935bf9b63dfa0e515362c04`. Read source only; did not open `.env` / `.env.production`, read credential values, query the live limiter database, reserve quota, mark a send or call a provider.

| Component | Source evidence | What it proves / does not prove |
|---|---|---|
| Lease shape | `google_ai/client.py#L256-L315` | `ExternalCallLease` is explicitly for one strictly-accounted external provider POST. It stores env-var name/alias metadata, not the secret. Does not itself model a long-lived Live WebSocket. |
| Controller contract | `client.py#L393-L399` | Requires `google_ai_project_model_atomic_v1` and `rolling_60s_pacific_day_v2` capabilities; older ledger contract fails closed. |
| Model normalization | `client.py#L424-L438` | Normalizes a `models/` prefix and Gemma `-it`; `gemini-live-1` otherwise remains unchanged. This is not proof of registry eligibility. |
| Reserve / key / sent | `client.py#L1318-L1456` | Explicit allow-listed key env pool, project/model reservation, no default/emergency fallback; leased key is resolved only at send and `mark_external_call_sent` is required. No reserve was called as a probe. |
| Finalize / usage | `client.py#L1457-L1537` | `google_ai_finalize_interaction` records provider ID, terminal state, semantic state, input/output/total tokens, duration and error fields. Does not show how Live `usage_update` deltas should be aggregated or what to do when a stream terminates before final usage is observed. |
| Current standard Google provider path | `client.py#L2897-L3030` | Creates `gen_client.aio.models.generate_content(...)`; no Live Interactions `aio.interactions.create/connect` session handler exists in this client. |
| Existing Interactions class | `google_ai/interactions.py#L268-L400`, `#L548-L649` | `AntigravityInteractionsClient` is hard-coded to `antigravity-preview-05-2026`, REST create/get/poll and uses the same lease lifecycle. It is not Gemini Live Interactions and is not reusable as a Live WebSocket implementation without a separately designed adapter. |
| Other Live-named file | `google_ai/live_resources.py#L1-L50` | Separate Live resource/authorization control; not Gemini Live model-session support. |
| SDK floor | `requirements.txt#L31-L34` | Current declared `google-genai>=1.75.0` is below Live Interactions public typed-schema floor `>=3.11.0`; no lock/pin or actual runtime version evidence was read. |
| Model limit seed | `migrations/001_google_ai.sql#L1-L30`; `migrations/009_google_ai_project_scope_atomic_reserve.sql#L18-L31` | Checked-in migration history seeds Gemma/Gemini GenerateContent model IDs and later Gemma 4; search of migrations 001–010 found no `gemini-live-1` row. This is evidence only about repository migration history; it does not prove the current production DB lacks an out-of-band row. |

**Controller conclusion: UNKNOWN / not production-authorized.** The source code has a reusable reservation/key/sent/finalize pattern for one provider POST, but there is no Live session client or demonstrated model/quota row. A plausible design is one lease around the interaction-create POST and the corresponding WebSocket session, aggregating all Live token deltas and finalizing once at terminal completion; that is only a hypothesis. A function result is not a second provider reservation. The controller owner must explicitly approve the lease boundary, key/project scope, quota accounting, aggregation, terminal/error mapping and interrupted-session handling.

**Exact controller-owner capability needed:** a safe read-only, secret-free runtime report confirming (a) the intended Google Cloud project and existing key alias/quota_scope mapping, (b) `gemini-live-1` registration and its approved RPM/TPM/RPD/project caps, (c) Live API eligibility for the existing key/project, (d) actual deployed `google-genai` version, and (e) documented create → WebSocket → `usage_update` aggregation → finalize semantics including partial/failed/interrupted sessions. If registration or semantics are absent, the controller owner must propose the smallest existing-controller extension through the parent FIOO-001 process; this task did not create a controller ticket or modify controller code/metadata.

## Runtime placement and FIOO-005 boundary

The current product contract requires the Live function handler and the existing shared CLI child to run in a supported process/runtime that can access the Kaggle-attached Dataset PostgreSQL. There is no accepted evidence for that co-location yet.

| Runtime component | Evidence | Status |
|---|---|---|
| RKB CLI process protocol | PR #8 contains the provider-neutral CLI and GenerateContent process helper; CLI JSONL request is `query/source_ids/invocation_id`. PR #8 head at investigation: `cd0c9384d60f316c5a47a7f4188ad3d590198951`, OPEN/DRAFT/UNMERGED. | Source-level implementation exists on an unmerged PR branch; not a current-main/deployed runtime proof. |
| Actual Dataset PostgreSQL read path | Accepted PG-001 / PG v25 proves OpenCode in the separate PG Lab kernel can call its shared CLI and obtain real Dataset-backed passages/source IDs/locators/provenance. | Proven only for the OpenCode path in that PG Lab kernel. Do not rerun or touch kernel `155273942`. |
| Gemini/Gemma function handler process | FIOO-005 independently traces this standard provider route. Its job `2e569ced-f201-41a6-9fa3-f2f5a12a605d` remained `SENT / awaiting_confirmation`; no executor task-specific claim or result was visible in the current thread at this investigation close. | UNKNOWN. Do not infer Live placement from mocks or OpenCode proof. |
| Gemini Live handler + SDK deployment | No accepted Kaggle/process image readback or same-process proof. Controller repo minimum SDK is `>=1.75.0`, not enough to assert Live Interactions typed API. | UNKNOWN. |
| Shared controller connectivity from the process holding the Dataset | No traced callsite proves that the existing Google controller can authorize a Live session from inside that same process without an unsupported bridge. | UNKNOWN. |

No HTTP/MCP/sidecar bridge, copied CLI, local Dataset/PG, or remote call path is proposed. Production acceptance requires proving the handler and existing CLI child are directly co-located in the already-supported Kaggle process, with the Dataset mounted there. If FIOO-005 proves the standard provider process is elsewhere, this investigation does not authorize creating a bridge; the owner must identify an already-supported same-process execution path or report the capability gap.

## Component and runtime matrix

| Component | Selected design | Current state |
|---|---|---|
| Model | `gemini-live-1` | API Stable/GA; controller model/project eligibility UNKNOWN |
| API/transport | Live Interactions `v1beta`, WebSocket | Officially supported for server-side Python; API surface is beta |
| Python SDK | `google-genai>=3.11.0`; current release `3.12.0` | Existing controller floor `>=1.75.0`; deployed runtime version UNKNOWN |
| Post ingress | `session.send(post_text)` discrete text `input` event | Official SDK serialization verified; no PCM |
| Tool | One native `rkb_search` function, manual matching `function_result` | API capability verified; RKB Live event adapter absent on main |
| Search execution | Existing direct RKB CLI child, exact three-key request | PR #6/#8 source exists but PR #8 is unmerged; no Live handler integration |
| Evidence return | Same-turn final transcript JSON, exact source/passage/locator subset | Contract specified; no Live result receipt yet |
| Accounting | One controller-approved interaction lease, summed `usage_update` deltas, one terminal finalize | Existing single-POST methods only; Live lifecycle not implemented/approved |
| Runtime | Handler + CLI child in same Dataset-attached Kaggle process | UNKNOWN; FIOO-005 is separate and not yet complete |
| Triage | Preserve UR-025 and all existing filters | No changes made |

## Sequence diagram

```mermaid
sequenceDiagram
    participant T as Triage
    participant C as Shared Google Controller
    participant L as Live Interactions WebSocket
    participant H as Live function handler
    participant CLI as Existing RKB CLI child
    participant DB as Kaggle-mounted Dataset PostgreSQL

    T->>C: reserve one approved gemini-live-1 interaction (future, owner-gated)
    C-->>H: existing leased auth metadata (never expose key)
    H->>L: create interaction (store=false, v1beta, rkb_search tool)
    H->>L: connect(interaction.id), WebSocket
    H->>L: input {content:[{type:text,text:post}]}
    L-->>H: function_call(call_id, name, arguments)
    H->>CLI: JSONL {query, source_ids, invocation_id=fresh UUID}
    CLI->>DB: direct read-only RKB search
    DB-->>CLI: real passages/source IDs/locators/provenance
    CLI-->>H: JSON result + echoed invocation_id
    H->>L: function_result(matching call_id/name, result)
    L-->>H: final model transcript JSON + usage_update deltas
    H->>L: interaction.complete after status_update=idle
    L-->>H: interaction.completed
    H->>C: finalize once with aggregated usage + terminal state
    H-->>T: validated post-screening decision/evidence refs
```

This diagram distinguishes the **target architecture** from the **currently proven implementation**. Controller/session creation, runtime co-location and final accounting remain unimplemented/UNKNOWN. No line in the diagram is evidence of a provider call in this investigation.

## Capability and acceptance matrix

| Acceptance cell | Current result | Evidence required to change to PASS |
|---|---|---|
| Stable model selection | PASS | Model documentation identifies `gemini-live-1` Stable/GA. |
| Live Interactions WebSocket transport | PASS (API capability) | No production call needed for protocol claim; production still requires key/project approval. |
| Text-only post ingress | PASS (API/SDK capability) | Mock event test must assert exact SDK text serialization and absence of PCM. |
| Native tool call + manual result | PASS (API capability) | Mock test must verify exact `call_id/name` echo and same interaction. |
| Same-turn final screening response | DESIGN DEFINED; no product test | Mock session test plus later approved live provider test returning fixture-backed Dataset passages. |
| Existing controller authorization/model row | UNKNOWN / NOT ACCEPTED | Safe redacted project/key-alias/quota/model evidence; owner approval; no reserve probe. |
| Usage, pricing, quota and session finalization | UNKNOWN / NOT ACCEPTED | Controller owner documents one lease across create/WebSocket, delta aggregation, finalization and interrupted-session policy. |
| Handler and CLI in same Kaggle process | UNKNOWN / NOT ACCEPTED | FIOO-005 exact source/runtime trace and a real existing-runtime acceptance, without bridge. |
| Same-turn real Dataset passage/source IDs | NOT TESTED | After prerequisites, provider-approved test in the supported Kaggle process. |
| UR-025 and existing filters | PRESERVED | No change requested or made. |
| Live mode production-ready | NO | All unknown controller/runtime and real evidence cells must pass independently. |

## Hypotheses, counterarguments and cheapest discriminating tests

| Hypothesis | Strongest counterargument / dissent | Cheapest safe test |
|---|---|---|
| H1 — Live Interactions can perform the desired text → function → result → final decision without audio input. | BidiGenerateContent also supports the model; an existing SDK might expose a different interface or older deployed SDK may not contain the new schemas. | Single offline SDK/event mock verifying `session.send(str)` serializes to the exact `input` text event and one matched function_result; no provider call. |
| H2 — Existing controller can account for a Live session as one lease. | Current lease contract is explicitly one POST, and Live uses a create POST plus persistent WebSocket and incremental usage events. GenerateContent client has no Live path. | Controller-owner review of redacted metadata + pure fake usage_update aggregation against the existing finalize input type; do not call reserve or finalize against production. |
| H3 — Live handler can be colocated with CLI in Kaggle. | Google handlers may run in a different process than the Kaggle-mounted Dataset; OpenCode/PG v25 does not prove Gemini. | Complete only FIOO-005's source/runtime trace and identify the existing process callsites. Then, if supported, run the smallest mock child-process test in that exact Kaggle process; no bridge. |
| H4 — Text transcripts are an acceptable result surface despite native audio output. | Audio and transcript output have token costs; discarding audio does not discard its cost. Actual token breakdown and project pricing/caps are not visible in the repository. | Inspect redacted documented `usage_update` event payload under an approved test, calculate cost from the current official price table, and have owner set per-post budget before live acceptance. No provider send in this task. |

No dissenting owner instruction against the selected API/model was recorded in the read Slack thread. The strongest technical counterarguments are recorded above.

## Implementation child disposition

A separate, distinct implementation child is justified because the Live event handler is a new, testable component, while the existing shared CLI process protocol already exists on the PR #8 base.

- **RKB-FIOO-007** — Problem Key `inference.gemini-live.rkb-cli-screening-handler`; SUPPORTING_CODE / P0.
- Packet: [docs/operations/tasks/RKB-FIOO-007-gemini-live-cli-screening-handler.md](RKB-FIOO-007-gemini-live-cli-screening-handler.md).
- Canonical registry: `docs/operations/IMPLEMENTATION_TASKS.md`, status `BLOCKED`.
- Code branch: `chatgpt/rkb-fioo007-gemini-live-cli-screening-20261229`, created at exact PR #8 head `cd0c9384d60f316c5a47a7f4188ad3d590198951`.
- Launcher request `rkb-fioo007-gemini-live-cli-screening-mayak-20261229-2200-01`; job `3580d162-36f0-4696-9320-0fede1d43346`; explicit `device_id=desktop` / Маяк.
- Exact final Launcher readback: delivery `SENT`, `model_status=blocked`, `execution=blocked`, chat `6b34148a-5b90-83eb-947f-6ad7c584f881`, finished `2026-12-29T20:16:30.742Z`. The executor found no native DevCoveer task_ref/work_id task-bound clean worktree and correctly stopped before CHANGE START/edits. Exact capability needed from the DevCoveer project/worktree owner: expose native task-bound clean worktree allocation or equivalent task-bound writer selector. Registry is **BLOCKED**.
- Child scope is strictly mock-first: injected Live session only; existing CLI process helpers reused; one distinguishing test; target ≤120 net production LOC; no Google client/controller/session creation, provider call, runtime change or actual Kaggle data access. It cannot close controller/runtime UNKNOWNs.
- No controller or runtime child was created: controller ownership/capability evidence is not sufficient and FIOO-002/004 scopes are active; FIOO-005 is already separately dispatched and unfinished. Creating parallel guesses would violate the no-duplicate/simplicity boundary.

## Remaining owner actions / explicit UNKNOWNs

1. **FIOO sponsor + shared-controller owner (integration/acceptance accountable):** obtain the secret-free Live project/key-alias/model/quota and SDK-version evidence; decide the one-lease accounting model; do not use reserve as a test.
2. **FIOO-005 executor/sponsor:** finish the standard Gemini/Gemma runtime trace. Do not assume its result applies to Live unless the process placement, controller client and CLI callsites are the same.
3. **FIOO-007 executor:** complete the mock-first adapter only after its task-specific claim and CHANGE START in the prescribed clean task worktree. Sponsor reviews the focused test and output. Mock pass is not live/provider/Kaggle acceptance.
4. **Product owner:** accept the Live audio/transcript per-post cost exposure and budget based on verified model usage; no precise cost was estimated here.

UNKNOWNs intentionally left open: current production model-limit row and out-of-band updates; active Google project's Live API permission/tier/key alias; quota scope and precise caps; actual installed SDK version in the target runtime; Live session-to-controller lease lifecycle; aggregation/recovery of partial usage on abrupt disconnect; exact process/runtime that can host both the authorized Live session and CLI alongside the Kaggle-mounted Dataset; final same-turn evidence from a real Live model.

## Investigation safety and closeout

- No live provider request, Live session, key resolution, reserve, mark-sent or finalize operation.
- No raw `.env` / `.env.production` or credential-value reads.
- No controller/runtime/Notebook/Dataset/PostgreSQL/SQL/VK writes, Kaggle push/run/cancel, PR edit/merge or deployment.
- No changes to FIOO-005, FIOO-002, FIOO-004, PR #6, PR #8 or PR #1168.
- Devserver Simplicity was read before design work; no synthetic audio, second controller/limiter, bridge, queue, retry/poll/session registry or new process state was added.
- Slack task claim: `1798574449.713589`.
- Canonical implementation child dispatch: job `3580d162-36f0-4696-9320-0fede1d43346`, status SENT/model started, awaiting its task-specific claim.
- The architecture/design investigation is complete. **Overall product goal remains open; production acceptance is not claimed.**



## Child executor preflight correction — 2026-12-29

The initial FIOO-007 dispatch was subsequently reconciled against the exact Launcher job. Its final report is `model_status=blocked`, `execution=blocked` before edits (finished `2026-12-29T20:16:30.742Z`). The canonical child packet now records the exact blocker and required owner decision.

- No native DevCoveer task exists for RKB-FIOO-007 (`list_tasks(project="rkb-comment", search="RKB-FIOO-007")` returned 0).
- The supported managed-worktree API requires a native DevCoveer `task_ref` + `work_id`; the ChatGPT Launcher chat ID is not a native task_ref.
- The exact implementation branch exists at the intended PR #8 base, but a new task-bound clean worktree is not allocatable from the current Launcher chat.
- The protected/dirty root and a detached handoff belonging to another task were not touched. No [CHANGE START], code edit or test execution occurred.

**Required owner decision/capability:** DevCoveer project/worktree owner must expose a native task-bound clean-worktree allocation for this child (`task_ref` + `work_id`) or an equivalent supported task-bound writer selector. Do not synthesize a task_ref, enter the protected root or write through another task's handoff.

Canonical registry lifecycle for FIOO-007 is now **BLOCKED** pending that capability. The parent RKB-FIOO-006 architecture investigation remains **DONE**; this correction does not change its API/controller/runtime conclusions or imply product acceptance.
