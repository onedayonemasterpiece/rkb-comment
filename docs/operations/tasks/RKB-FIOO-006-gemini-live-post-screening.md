# RKB-FIOO-006 — Gemini Live as the fourth inference mode for post screening

**Task ID:** RKB-FIOO-006  
**Problem Key:** inference.gemini-live.rkb-cli-post-screening  
**Task type:** INVESTIGATION  
**Priority:** P0  
**Status:** IN_PROGRESS — one-shot delivered, model started, and task-specific Slack claim received  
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
