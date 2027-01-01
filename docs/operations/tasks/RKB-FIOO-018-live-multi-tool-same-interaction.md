# RKB-FIOO-018 — Multi-tool Gemini Live interaction and local CLI protocol test

**Task ID:** RKB-FIOO-018  
**Problem Key:** inference.gemini-live.multi-tool-same-interaction  
**Task type:** SUPPORTING_CODE / P0  
**Priority:** P0  
**Status:** DONE — local Live multi-tool handler and focused regression integrated on canonical main; provider/Main Stage B remains separate.  
**Role sponsor:** FIOO  
**Dependencies:** RKB-FIOO-015 Stage A only — its bounded read-only framework/SDK compatibility discriminator (not completion of FIOO-015); RKB-FIOO-016 accepted handler/mainline integration; RKB-FIOO-017 final usage receipt producer; existing shared RKB CLI helper. After this local task is accepted, FIOO-015 resumes Stage B: real Main/shared-controller provider acceptance.  
**Target:** `scripts/production/rkb_gemini_live_rkb_cli_screening.py` and its existing focused test module; no Notebook or provider send.  
**Canonical repository:** `onedayonemasterpiece/rkb-comment`, default branch `main`.

## Concrete failure and owner outcome

The current integrated handler has a one-call guard (`tool_called`): the first `rkb_search` sets it, and any second model-originated function call fails as `unsupported_or_additional_function_call`. The handler therefore cannot let Gemini Live refine its retrieval from the first CLI result. This directly contradicts the owner's requirement that Live can make several evidence-dependent tool calls for one post.

The product caller must keep one Live interaction/session and its WebSocket attached while the model reasons, invokes the existing RKB CLI repeatedly, receives each corresponding result and decides whether another search is needed. It must not create one session per search or turn the interaction into repeated independent model requests. The ordinary OpenCode, standard Gemini and hosted Gemma paths retain their existing bounded one-shot caller/tool contract; only Live gets this repeated same-session research behavior.

## Required behavior

1. Send the original post text once to the already-open Live interaction.
2. Accept repeated model-originated `rkb_search` function calls on that same session. For every call, validate the tool name and arguments, preserve the model's exact Live `call_id`, create a distinct CLI `invocation_id`, run the existing shared CLI helper, and return the actual result to that same session with the matching `call_id` and `name`.
3. Continue receiving events after each `function_result`. The model may request another search using facts/gaps from the previous result. Support a sequential chain of at least three dependent searches in the distinguishing test; do not hardcode a maximum of one or two.
4. Use the selected Live API/framework's documented blocking/sequential tool behavior for result-dependent research where supported. Verify the exact `gemini-live-1` + Live Interactions v1beta SDK contract; do not assume BidiGenerateContent semantics or rely on undocumented default behavior. Do not start a parallel second search unless the protocol and CLI contract explicitly support it.
5. Treat intermediate tool events and intermediate idle/status updates according to the selected protocol; the first `idle` alone is not proof that the post is finished. Never send `session.complete()` while a function call is outstanding or before the final structured model answer. After final output with no pending tool calls, complete once, receive `interaction.completed`, validate the final usage receipt and detach. A disconnect/detach is not completion.
6. Preserve each call_id → function_result and CLI invocation_id → exact JSONL result mapping for the whole interaction. Retain prior CLI results for the post; validate every final citation against the union of actual results from those calls (and preserve which call supplied each item), not only the last search result. Aggregate Live usage through the existing FIOO-017 producer.

## Local debugging boundary

Before any real provider send, run the exact handler locally against a deterministic fake LiveSession and a fake child that speaks the existing RKB CLI JSONL request/response contract. The test must exercise the production event handler and CLI helper boundary, not a second toy implementation. It must prove: one original input send; one session/socket; multiple dependent function calls; unique CLI invocation UUIDs; each function result matched to its originating Live call ID; final answer only after the last result; one completion; full usage readback. Also prove malformed/unknown calls and missing usage fail closed.

This is the local protocol/CLI integration test. Actual provider authorization, shared-controller lease and usage/cost acceptance, Main process co-location and Dataset-backed same-turn acceptance remain exclusively in RKB-FIOO-015. Do not use a raw key, local alternate database, Dataset copy, standalone provider probe or paid call for this task.

## Simplicity constraints

- Reuse the current `LiveSession` interface, RKB CLI helper, usage receipt producer and tests; remove the obsolete one-call guard rather than adding a second execution framework.
- No new session manager, session registry, queue, worker, daemon, timer, retry, bridge, transport, DB table, provider client, controller or duplicate CLI.
- No microphone/audio input. Discard audio output as already specified, while preserving actual usage accounting.
- Keep one interaction for one post; no new session per tool call.
- Target production net change: no more than +80 lines in the handler. If the correct minimal patch exceeds this, report the exact reason before broadening.

## One distinguishing regression

`pytest -q tests/test_rkb_gemini_live_rkb_cli_screening.py --disable-warnings` must contain a sequence with at least three model-originated `rkb_search` calls, where call 2's query depends on CLI result 1 and call 3 depends on result 2. It must fail against the current one-call guard and pass with one session, correct call/result correlation and a final receipt. Existing focused tests remain green.

## Closure

DONE only when the handler supports the multi-tool single-interaction sequence locally and the exact-main focused tests pass. This is supporting code only. It does not prove a real Live provider send, shared-controller authorization/accounting, Main co-location, comment quality or product go-live; those remain in FIOO-015 / LIVE-001 / PROD-001.

## Required executor report

Read and apply https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md. Report the exact source/test blobs, command/exit/count/duration, net production LOC, and this table:

| added element | concrete failure it handles | existing mechanism checked and why insufficient | kept/deleted |
|---|---|---|---|
| repeated Live function-call handling | current handler rejects the second `rkb_search` on the same interaction | current one-call `tool_called` guard prevents the model using prior CLI results; existing CLI helper already supports separate invocations | remove one-call guard; reuse helpers |
| terminal completion discipline | current handler completes on first idle without tracking pending tool calls/final output | existing Live event stream provides call/result/completed events; tests currently do not cover a multi-call chain | keep only the minimal pending/final tracking required by protocol |

Do not add speculative flags, retries, queues, states, session registries or infrastructure. State what was deliberately not added and how the owner can see the real result live.


## Stage A prerequisite satisfied (2027-01-01)

FIOO-015 Stage A is complete and recorded in its packet (GitHub blob `2230f8c9f65690690da75cd732abc5bf0739e502`). The mandatory shared `onedayonemasterpiece/live-interaction@main` implementation is BidiGenerateContent-only and is incompatible with the required Live Interactions v1beta wire contract; do not extend or use that Bidi transport. The official Google `google-genai >= 3.7.0` SDK route for `gemini-live-1` / `client.interactions.create(store=False)` / `client.aio.interactions.connect(api_version="v1beta")` is documented, with the discrete `input`, correlated `function_call` / `function_result`, `session.complete()`, `interaction.completed` and `session.detach()` protocol. RKB's existing abstract handler matches that event contract but does not yet prove an RKB-owned SDK adapter or Main dependency availability. Those are FIOO-015 Stage B, not this task.

This task now owns only the current local handler defect and focused regression. Use the existing abstract `LiveSession`, existing CLI helper, current fake session/child boundaries, and existing usage receipt producer. Do not add a provider client, package/dependency, SDK transport, controller path, Main/Notebook/Kaggle change, real provider send, or new framework. Use a single session; run at least three dependent sequential searches and preserve all call/result/invocation/result-provenance correlations and final receipt. The exact acceptance and simplicity limits above remain unchanged.


## Accepted local-code delivery — 2027-01-01T01:20:54.822Z

**Lifecycle:** DONE for this packet's supporting-code scope only.

**Canonical delivery:** direct fast-forward to `main`, commit `756dff8ca31fec5aa64f9ebed3cfdabee024ba3c`, parent `634e29055fa3c05fcc0e61741c7dbac03d68551d`; no feature branch or PR. The commit changes exactly:
- `scripts/production/rkb_gemini_live_rkb_cli_screening.py` — Git blob `3577d5661a8a479a4755b34ea1394644108c8a4e`, 8,356 bytes, SHA-256 `1d4d88f1ea1b5660b9ee24a1bd61b4c7f1ccba3750e54667545ffbe2409ed0b5`.
- `tests/test_rkb_gemini_live_rkb_cli_screening.py` — Git blob `e9746df197f78e4bb27ffe9380e8d62e31b2cc1f`, 15,039 bytes, SHA-256 `212c17b1257875e1b1a33867b2c6287695633caf072786052c4917c07f81b083`.

Both candidate files were extracted from the task-owned workspace as raw bytes and independently SHA-256 checked before blob creation. The final `main` branch and both file blobs were read back and matched. The commit diff contains exactly those two paths. The original task workspace remains preserved at detached base `34a0d97cab3ca82c6d763a9c78e0d8222f0d8ac3`; its only tracked dirty paths are those two intended candidate files, with no staged or untracked paths and the saved tracked digest unchanged. The temporary exact-byte export helper was removed and readback confirms no untracked helper remains.

**Focused validation:** child command `pytest -q tests/test_rkb_gemini_live_rkb_cli_screening.py --disable-warnings`, exit 0, **3 passed**, duration 0.32 s; task-specific child job `3e7da3d0-49eb-4c2a-b9df-385ddff7faba`; exact test operation/job receipt `job_669ae76ce567cb27fc96cbda`. No post-integration pytest replay was made. This PASS is inherited for the integrated `main` bytes: candidate production and test file SHA-256 values match exactly, and the commit comparison from the candidate base to integration contains only documentation changes before the two delivery paths; the CLI helper, shared fixture and other test-input/runtime dependency paths are unchanged. This distinction is explicit: the focused regression was executed on the byte-identical task candidate and accepted for main under unchanged-input evidence, not re-executed after the ref update.

**Behavior delivered:** one original post is sent once into one already-open Live session; the handler now accepts repeated sequential model-originated `rkb_search` calls, preserves each Live `call_id` and matching `function_result`, gives each shared-CLI request a distinct invocation UUID, accumulates evidence across results for final citation validation, waits for final model output with no pending call before one completion, then reads `interaction.completed` and its final usage receipt. The new fake-session regression proves a three-search dependent chain, unique invocation UUIDs, one session/receive loop, result/call correlation, union evidence, one completion and final usage; malformed/unsupported calls and missing usage fail closed.

**Change size / simplicity:** production handler diff is 35 additions and 12 deletions, net **+23 LOC** (within +80). The concrete observer is the current Live handler whenever a model requests a second or later RKB search for one post. The exact observed defect was the existing `tool_called` one-call guard rejecting the second search and validation limited to the last CLI result. The root component is this existing handler. Reused the current `LiveSession` receive/send contract, CLI child/helper, existing invocation UUID generation, final decision validator, usage receipt producer and fake process/session boundary. Kept only pending-call/final-answer tracking required to prevent premature completion and the call/result/invocation correlations required by the protocol. Deliberately did not add queues, retries, flags, modes, session registry/manager, workers, daemon, provider client, SDK dependency, transport, controller, database path, Notebook change or any runtime bridge.

The branch-policy readback before integration showed `main protected=false`, classic protection disabled, required checks off, and the GitHub repository-rulesets inventory empty. The commit used an expected-parent guarded non-force ref update; there was no branch-policy bypass or merge-policy override.

**Explicit non-acceptance boundary:** this packet's local supporting-code acceptance is DONE. It is not a real provider call and does not prove a concrete RKB-owned SDK adapter, shared-controller eligibility/usage, Main 154177798 co-location, latest-Dataset-backed retrieval, or a pipeline-level POST→COMMENT-DRAFT cycle. Those remain in FIOO-015 Stage B and the integrated pipeline acceptance chain. Provider requests/reservations in this window = 0; Main/Notebook/Kaggle/PG/Dataset/DB/SQL actions = 0; VK writes = 0. Overall product acceptance remains FALSE; `goal_done=false`.
