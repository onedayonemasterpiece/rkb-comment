# RKB-FIOO-003 — Native Gemini/Gemma function-call loop to the shared RKB CLI

## CURRENT MAINLINE DELIVERY CORRECTION — 2026-12-31

FIOO-003 is the accepted mock-first handler contract, not the current source-delivery record. `RKB-FIOO-013` has now integrated the exact handler and focused test into canonical `rkb-comment/main` through PR #13, merge commit `38ec0bbd197aadef23064028075f8a27e6a91350`; accepted blobs are handler `7c12c54298a26e13d8ed451b8b43e4c0c7f4d8ae` and test `962495c2377c5a5f34e613bcca8f3dc07f06b8c7`. PR #8 remains OPEN/DRAFT/UNMERGED and is intentionally not the mainline delivery; do not merge, retarget or duplicate its contribution. FIOO-010/011 consume the exact handler/test files already on `main` from FIOO-013 and independently prove their Main runtime/provider results.

**Task ID:** RKB-FIOO-003  
**Problem Key:** inference.gemini-gemma.native-rkb-cli-tool-turn  
**Parent:** RKB-FIOO-001 — inference.gemini-gemma-shared-controller-rkb-tool  
**Task type:** SUPPORTING_CODE  
**Priority:** P0  
**Status:** DONE — mock-first adapter and bounded provider-generation budget accepted; live provider integration and Dataset-backed acceptance remain open  
**Role sponsor:** FIOO; the parent investigation sponsor retains acceptance  
**Product repository:** onedayonemasterpiece/rkb-comment

## CURRENT OWNER CORRECTION — RKB handler vs sibling provider-client reference

This is the RKB-specific Gemini/Gemma handler and JSONL bridge to the RKB-owned shared CLI. It belongs in `onedayonemasterpiece/rkb-comment`; the RKB code in PR #8 is separate from the generic provider client.

The historical statements below that `events-bot-new` PR #1168 was OPEN/UNMERGED describe the state at that time and are superseded: its external merge is recorded in RKB-FIOO-012 at `events-bot-new/main` commit `74db556851f7c8f88492f7671e9674fcb7de1305`. That merge provides a read-only structured-client/Content-preservation reference only. It does not prove that the module is packaged, importable or deployed in RKB Main. PR #8 itself remains OPEN/DRAFT/UNMERGED on the latest RKB read and this task's accepted result is mock/component acceptance only, not Main live acceptance.

Do not modify or continue work in `events-bot-new`. FIOO-010/011 must prove the exact provider-client import/package delivery path in the RKB-owned Main runtime before provider send. If absent, create the smallest linked supporting-code task in `rkb-comment`. Preserve the existing strict shared-controller and zero-cost-only policies.

---

## Person-level outcome, observed failure, root cause

A reader asks a factual question in a Gemini or Gemma turn that needs historical RKB evidence and should receive the resulting passage, source/document ID and locator in that same turn. The shared RKB CLI mock/process contract is now complete (19/19 tests), but there is no native Google function-call handler in the product repository that invokes that CLI and returns the evidence to the requesting model turn.

The root is a missing model-to-CLI-to-same-turn orchestration boundary, not a missing search engine and not a need for MCP. The owner architecture requires native Gemini/Gemma function handlers to call the one provider-neutral CLI directly, while provider inference continues through the existing GoogleAIClient/shared controller.

## Required architecture

- One native Gemini/Gemma function handler calls the existing provider-neutral RKB CLI directly as a persistent JSONL child process.
- Provider inference is injected through the existing GoogleAIClient structured GenerateContent interface. Do not construct another SDK client or bypass reservation, mark-sent, finalization, quota or accounting paths.
- Expose one function, rkb_search, with query and optional source_ids arguments only.
- Generate a fresh UUID invocation_id for each CLI request and send the exact provider-neutral three-field contract: query, source_ids, invocation_id. Do not reuse the provider function-call ID as invocation_id.
- Correlate the CLI response to that exact invocation_id and return actual passages/source IDs/locators/provenance as a function response to the same requesting model turn.
- Reuse one CLI child process for all JSONL requests within this turn. No MCP server, MCP stdio, HTTP server, second search implementation or protocol wrapper.
- Gemini and hosted Gemma 4 share the existing Developer API / GoogleAIClient path where the model is permitted by existing controller policy. This adapter does not infer a live model route or make a provider request.

## Provider-native content preservation — hard prerequisite

The structured GenerateContent response must expose the original candidate Content object containing the function-call parts. The caller must pass that same provider-native Content object back unchanged in the subsequent GenerateContent request, next to the function response(s). This preserves SDK content-part metadata including Gemini 3 thought signatures.

- At the original mock-first implementation point, events-bot-new PR #1168 did not expose the original response.candidates[0].content or its thought_signature metadata. A later separate PR #1168 update added the opaque candidate_content field to GenerateContentResult; that PR remains OPEN/UNMERGED and no live provider request was made. This provider-client work remains a separate integration prerequisite and is not part of this PR #8 handler change.
- FIOO sponsor was notified in the canonical Slack thread at 1798507641.480859. Do not edit events-bot-new, PR #1168, GoogleAIClient source, controller or the active executor's worktree from this task.
- The adapter must define an injected result contract with an opaque candidate_content field and fail closed before starting the CLI when it is absent. Do not reconstruct a model message from name/args/id, invent a signature, strip signature metadata or claim Gemini 3 same-turn acceptance.
- Keep candidate_content transient in memory solely for the immediate provider roundtrip. Never log, persist, print, emit into receipts or expose internal thought text/signature.

Official provider references:
- Google Gen AI SDK manual function-calling example retains response.candidates[0].content and resends it with the function response: https://googleapis.github.io/python-genai/ (Function Calling → Manually declare and invoke a function).
- Gemini thinking documentation requires preserving thought-signature metadata exactly across function-call turns: https://ai.google.dev/gemini-api/docs/thought-signatures.

## Exact source dependencies

- Shared CLI PR #6: repository onedayonemasterpiece/rkb-comment; branch chatgpt/rkb-pg-cli-source-main-20261229; exact head at packet creation 3f84d5f446c32bc1cc2349ec6ec74a4f5af80364.
- CLI file scripts/production/rkb_pg_search_cli.py, blob 6b3d8db338f70c4cfd0751d0ca2b935998d036ed.
- CLI tests tests/test_rkb_pg_search_cli.py, blob 2d491101098b1cc2ca8659d66ec6b375b1edf298; latest full mock receipt 19/19 PASS, Python 3.14.4 / pytest 9.0.2, 1.75 s, exit 0.
- Golden fixture tests/fixtures/rkb_search_model_cases.json, blob 8bf3b2c4290ee2d5ea81b5e9fda306a1e858bf73. Its positive case is historical upstream RKB search/fetch evidence at sequence 74618, not a latest-Dataset CLI query.
- Before mutation, re-read PR #6 head/base. Create an isolated adapter branch from the latest exact PR #6 head and stack the adapter proposal on PR #6; do not copy/fork the CLI.
- FIOO-002 / PR #1168 is a separate active prerequisite for the real candidate_content field. Its executor and sponsor own that repository/PR; do not modify it here.

## Minimal implementation scope

Production file: scripts/production/rkb_googleai_rkb_cli_tool_turn.py  
Focused test: tests/test_rkb_googleai_rkb_cli_tool_turn.py

Implement only:
1. A small dependency-injected client Protocol for generate_content_structured_async, requiring ordered function calls and opaque original candidate_content.
2. A single rkb_search function declaration and strict validation of query and optional source_ids.
3. Direct persistent JSONL CLI child-process invocation and exact invocation_id correlation.
4. A function-response Content appended to the model conversation while reusing the original candidate_content unchanged, including any thoughtSignature metadata. Continue until the model returns text or no further function calls, using the existing shared client for every model call.
5. A small typed return value containing final model text and actual CLI evidence/usage to the caller; no persisted conversation store.

## One distinguishing mock test

A single end-to-end mocked test must fail if any required link is removed:
- Fake GoogleAIClient returns a function call plus an opaque candidate_content object with a sentinel thought_signature.
- Fake CLI child receives exactly query/source_ids/invocation_id and returns a matching invocation_id plus the existing golden source-backed passage.
- The next GoogleAIClient call receives the exact original candidate_content object unchanged and the matching function response (same provider function-call ID when present).
- Final model text and actual passage/source ID/locator/provenance are returned to the adapter caller.
- A second assertion covers missing candidate_content: fail closed before CLI process creation.
- Assert no MCP import/server/stdio, no direct google.genai SDK/client construction, no credential/environment read and no second retrieval implementation.

## Simplicity and line budget

- Maximum 150 new production LOC across this task's handler/transport additions.
- Reuse the CLI JSONL protocol and existing GoogleAIClient/controller. No new controller, limiter, queue, retries, timers, registry, persisted turn state, MCP wrapper, HTTP server, plugin framework or fallback transport.
- One distinguishing integration test as above; do not add a generic provider framework.
- If the candidate-content interface cannot be obtained without conflicting with active PR #1168, stop before a conflicting edit and report the exact missing field/contract to the FIOO sponsor.

## Explicitly forbidden

- No changes to events-bot-new, PR #1168, GoogleAIClient files, provider controller, migrations, aliases, rate limits, secrets or environment.
- No direct provider SDK call, raw API key, .env, .env.production, credential read, provider inference or paid smoke request.
- No Kaggle, PostgreSQL, Dataset, Notebook, database, VK or production runtime mutation.
- No MCP, MCP server, MCP stdio or other protocol wrapper between Gemini/Gemma and the CLI.
- No CLI copy/fork, parallel retrieval engine, fabricated passages/source IDs/locators or synthetic thought signatures.
- No package installation, PR merge or deployment.

## Acceptance and handoff

The mock-first task is complete only when the handler directly calls the exact shared CLI contract, returns correlated fixture-backed passage/source evidence to the same model turn, preserves the original candidate_content object and thoughtSignature metadata exactly, fails closed when candidate_content is absent, passes the focused test, and has exact file hashes/test receipt recorded in a draft PR stacked on PR #6.

This is mock/contract acceptance only. It does not complete live Gemini/Gemma acceptance. Final product acceptance still requires approved runtime availability, active redacted controller eligibility, latest-Dataset-backed CLI search inside Kaggle and actual model-originated same-turn passages/source IDs/locators/provenance.

## Continuity and dispatch

- Parent RKB-FIOO-001 remains IN_PROGRESS. Child parser task RKB-FIOO-002 remains independently owned by FIOO sponsor/executor.
- Task executor is not automatically FIOO role holder. FIOO sponsor retains review and acceptance.
- Before mutation, read the current canonical task index, current Slack thread, current PR #6 branch and Devserver simplicity skill.
- Use an isolated branch from the exact current PR #6 head. Do not switch or dirty the canonical checkout or any existing worktree.
- Required skill: https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md
- No task-specific Launcher attempt exists yet.

## Dispatch record — 2026-12-29

- request_id: rkb-fioo003-native-gemini-cli-mayak-20261229-0130
- Launcher job_id: a9008540-7ceb-4999-9195-54e0d3dd6855
- Device: Маяк / desktop
- Initial exact status: QUEUED; model execution not_started; chat_id not yet available.
- Do not duplicate this attempt. Poll/reconcile this exact job; preserve DISPATCHED until delivery/start/claim evidence supports a lifecycle transition.


### Delivery readback — 2026-12-29T01:33Z

- Exact Launcher job a9008540-7ceb-4999-9195-54e0d3dd6855 is SENT.
- Chat ID: 6b330dd7-1de4-83eb-844d-89fcca6905b0; URL https://chatgpt.com/c/6b330dd7-1de4-83eb-844d-89fcca6905b0.
- model_started_at: 2026-12-29T01:33:23.705Z; model_status started; execution started.
- No task-specific Slack claim is present yet. Keep registry status DISPATCHED until the executor posts its exact task claim; do not infer FIOO role ownership from this job.
- PR #6 branch was synced after dispatch. Latest exact shared CLI head before any adapter branch creation is daddeae19ee4548c28427ccb52f0b16b901e64c0, with base main 941996ef769e1174eb86d2d6ef81fadd2f435f87, compare 15 ahead / 0 behind, exactly the three unchanged CLI/test/fixture blobs. New adapter branch must use daddeae... (or re-read a newer exact head immediately before branch creation), not the earlier dispatch-time snapshot.


## Sponsor acceptance — 2026-12-29

- Exact one-shot job `a9008540-7ceb-4999-9195-54e0d3dd6855` (Маяк/desktop) reports `model_status=done`, finished `2026-12-29T01:46:30.751Z`; its final Slack result is `1798508784.555429`.
- Exact draft PR #8 readback: branch `chatgpt/rkb-fioo003-googleai-cli-tool-turn-20261229`, base PR #6 head `9c8c9a4f1dcce21875135d67cdfe8fe6883e375b`, head `83e5184536d828758bdc6360aa5bb595f7078fa1`; OPEN / DRAFT / UNMERGED; exactly two added files. GitHub-read file blobs match executor receipts: production `b67195df1efc1fb8ef068f3f0e4d813dc14b4f89`, test `07faa2b220cda41d14b2020520d72bdb1f4eacc2`.
- Focused executor receipt: `python -m pytest -q tests/test_rkb_googleai_rkb_cli_tool_turn.py --disable-warnings` → 2 passed, exit 0; `py_compile` passed. No PR workflow/CI runs were returned. This is the exact scoped mock acceptance, not independent live-provider acceptance.
- Sponsor diff review confirms one native `rkb_search` tool, one persistent child, exact three-key CLI requests, fresh UUID correlation, fixture-backed passage/source/locator/provenance returned to the same turn, original `candidate_content` forwarded by object identity, and fail-closed before CLI creation when the field is absent. No second retriever, MCP, new controller, credential, provider request or persistence was added.
- No `[TASK CLAIM RKB-FIOO-003]` or pre-edit `[CHANGE START]` was found in the active Slack thread. This execution-evidence gap is recorded as-is; it is not fabricated. The delivered exact branch/PR/diff/test result is sufficient to accept this narrow mock-first code task; task ownership rules do not make the executor a FIOO role holder.
- **DONE boundary:** the adapter mock/contract task is complete. It intentionally does not complete live Gemini/Gemma. PR #1168's structured result lacks `candidate_content`; linked P0 follow-up `RKB-FIOO-004` is registered to add that provider contract before the handler can leave fail-closed mode. Parent `RKB-FIOO-001` remains IN_PROGRESS for controller eligibility and real same-turn Dataset-backed results.


## Owner-requested follow-up — bounded provider-generation budget (2026-12-29)

**Follow-up status:** READY. This reopens the same Problem Key for a narrowly scoped optimization; it does not invalidate the already accepted mock-first adapter work above.

### Observed inefficiency

The current adapter batches every `rkb_search` function call returned by one model generation into a single CLI process and one combined function-response message, but then loops without a bound. If the model requests more tools after seeing the first result batch, each additional round triggers another GoogleAIClient generation and spends another unit of the existing provider/controller budget.

### Required behavior

- Make the adapter's generation sequence finite and explicit; remove the unbounded `while True`.
- If the initial model generation returns ordinary text/no function calls, return immediately: one `generate_content_structured_async` invocation, no CLI child.
- If the initial generation returns one or more `rkb_search` calls, execute **all calls from that response** through the same persistent JSONL CLI child, preserving each exact query/source_ids/invocation_id correlation and function-call ID.
- Send one combined function-response message with the exact original opaque `candidate_content` object by identity.
- Make exactly one final `generate_content_structured_async` invocation. On that final generation set Google function-calling mode to `NONE` (the provider-native mode that prohibits further function calls), while retaining the existing tool declaration if needed for the response round-trip. Include a short system instruction on the initial generation that tells the model to batch all independent RKB searches in its first function-call response and synthesize after seeing their combined results.
- If the final response nevertheless contains function calls, fail closed with a specific exception; do not execute them and do not make a third generation request.
- The adapter-level ceiling is therefore **one generation when no search is required, at most two generations when search is required**. The first response may contain multiple local CLI calls; they do not each trigger a separate model generation.
- Preserve the original candidate Content identity/signature boundary, UUID invocation IDs, result evidence, usage collection, and single-child lifecycle.
- The handler continues using the injected GoogleAIClient/shared controller. Do not change controller retry/fallback/physical-attempt policy, add a second limiter, or claim that this handler-level ceiling overrides any internal retry the shared controller may make.

### Allowed implementation and distinguishing tests

Only these two existing PR #8 paths may change:

1. `scripts/production/rkb_googleai_rkb_cli_tool_turn.py`
2. `tests/test_rkb_googleai_rkb_cli_tool_turn.py`

Required offline mock coverage:

- For both `gemini-3.5-flash-lite` and `gemma-4-26b-a4b-it`, a first response with two function calls must produce exactly two adapter-level model-generation invocations total, two correlated CLI requests through one child, one combined function-response message, original candidate Content passed by identity, and a final request with function-calling mode `NONE`.
- A first response with no function calls must return after exactly one model-generation invocation and must not create a CLI child.
- A defensive fake final response containing function calls must raise the specific fail-closed exception after exactly two model-generation invocations; no third generation or extra CLI call is permitted.
- Missing `candidate_content` must continue to fail before CLI creation.
- Retain all existing source-backed fixture assertions, usage evidence, no-secret/no-MCP/no-second-retriever checks and exact three-field CLI request contract.

### Execution boundary

- Work only on existing PR #8 branch `chatgpt/rkb-fioo003-googleai-cli-tool-turn-20261229`, starting from freshly verified head `872f2f4e73ed305a4c2f7257da2cc769f20eb77c`, stacked on PR #6 head `09da12ccf41f67fffe9550505c9f4fe32f023d33`.
- Keep PR #8 OPEN / DRAFT / UNMERGED. Use a guarded non-force fast-forward update against the exact freshly observed branch head. No merge, ready-for-review transition, deployment or new PR.
- Focused validation command: `pytest -q tests/test_rkb_googleai_rkb_cli_tool_turn.py --disable-warnings`, run in a clean isolated source handoff at the exact proposed commit; read back the exact tested source blobs from GitHub after update.
- No changes to PR #6/shared CLI, `events-bot-new` / PR #1168, GoogleAIClient source, controller, credentials, aliases, limits, retries, Notebook, Kaggle, PostgreSQL, Dataset, VK or production runtime.
- No direct provider inference, raw credential access, new queues, persistent turn state, cache, retry loop, model-call loop, provider framework or alternative transport.

### Reopen/dispatch rule

This follow-up is the same `inference.gemini-gemma.native-rkb-cli-tool-turn` outcome, not a new problem. The original mock-first acceptance remains historically true. This section records the dispatch rule that applied before execution; it is superseded by the completed sponsor acceptance below. A task-specific one-shot on Маяк/desktop is required before source mutation. The FIOO role sponsor remains accountable; the executor is not automatically FIOO role holder.


### Follow-up dispatch record — 2026-12-29

- request_id: `rkb-fioo003-budget-2gen-mayak-20261229-1600-01`
- Launcher job_id: `91995039-2fd8-48b8-b902-79c07780c916`
- Device: Маяк / desktop
- Initial exact status at `2026-12-29T14:00:33.604Z`: `QUEUED`; execution `not_started`; `chat_id=null`.
- One task-specific attempt only. Poll/reconcile this exact job; do not duplicate it. Initial rule: require model start and task claim / CHANGE START before source mutation. The source branch was subsequently advanced under a guarded update to `20274794d2bd88f649a4f672c9a96680cc46d3dd`; the late-delivered executor was explicitly restricted to read-only reconciliation and must not mutate source.


## Sponsor acceptance — bounded provider-generation budget (2026-12-29)

**Follow-up status: DONE.** This is a mock-first adapter-level budget guarantee; it does not claim that provider/controller retries, live inference, or Dataset-backed product acceptance are complete.

### Implemented behavior

- Removed the unbounded model-generation loop.
- The initial generation exposes one `rkb_search` declaration, sets `automatic_continuation=False` in the Google Gen AI config, and asks the model to return all independent searches together in its first function-call response.
- When no function call is returned, the handler returns the model text immediately: one adapter-level generation and no CLI child.
- When one or more function calls are returned, all are validated first and executed through one persistent RKB CLI child. Each call retains the exact three-field JSONL protocol, fresh UUID and correlated response; provider function-call IDs remain attached.
- The original opaque `candidate_content` object is returned by identity with all function responses together in one Content message.
- Exactly one final generation is made with `tool_config.function_calling_config.mode=NONE` and `automatic_continuation=False`. If this final response nevertheless includes function calls, `UnexpectedFinalFunctionCall` is raised and no third generation or additional CLI execution occurs.

### Request budget

| Path | Adapter-level model generations | CLI process |
|---|---:|---|
| No RKB tool required | 1 | 0 |
| One or more independent RKB searches | 2 maximum | 1 |
| More than one independent search | Still 2 maximum | Same one process |

The cap is on calls initiated by this handler. Existing shared GoogleAIClient/controller reservation, retry, fallback, accounting and quota policy is unchanged; `automatic_continuation=False` additionally disables Google Gen AI SDK-managed continuation inside each generation call. It does not override retries/fallbacks performed by the shared controller.

### Exact source and validation

- Existing PR #8 branch: `chatgpt/rkb-fioo003-googleai-cli-tool-turn-20261229`.
- New commit: `20274794d2bd88f649a4f672c9a96680cc46d3dd`; parent: `872f2f4e73ed305a4c2f7257da2cc769f20eb77c`; tree: `4f890a4341a95508b006746e30ef0dba74cc2a57`.
- Exactly two file blobs changed:
  - `scripts/production/rkb_googleai_rkb_cli_tool_turn.py`: blob `51da6ff6059ce71b03be9263b40fa90c414fa41e`; SHA-256 `6e0afb4310c908e91d085c1c2710e030af8eeccf2048cc4fe58f461c93691b73`.
  - `tests/test_rkb_googleai_rkb_cli_tool_turn.py`: blob `c1241e4e79a93e27cf75fce7f11f308f12443cf7`; SHA-256 `3072319c9bf048e4d8f82146ff202a161079b4a52129619a15ef7295b0055b69`.
- Isolated exact-base handoff: `src_5763ef7fb966fda4470c7811`, HEAD `872f2f4e73ed305a4c2f7257da2cc769f20eb77c`. Test operation `op_3e486cb474e895d5a2be3ed4`; command `pytest -q tests/test_rkb_googleai_rkb_cli_tool_turn.py --disable-warnings`; executable `/usr/bin/python3`; **5 passed in 0.07 s, exit 0**. GitHub readback proves the two committed file blobs equal the exact file bytes tested in that isolated handoff.
- PR #8 compare against current shared CLI PR #6 branch head `09da12ccf41f67fffe9550505c9f4fe32f023d33`: **5 ahead / 0 behind**, exactly the two intended file paths. PR #8 remains **OPEN / DRAFT / UNMERGED**. PR #6 remains **OPEN / DRAFT / UNMERGED**. This repository has no CI workflow for this task; no CI run is claimed.
- No live provider request, direct credential access, controller/rate-limit change, Kaggle/Notebook/PostgreSQL/Dataset/VK mutation, PR merge, ready-for-review transition or deployment occurred.

### Late one-shot delivery reconciliation

- Task-specific one-shot request `rkb-fioo003-budget-2gen-mayak-20261229-1600-01`, job `91995039-2fd8-48b8-b902-79c07780c916`, was initially QUEUED / not_started / no chat at `2026-12-29T14:00:33.604Z`.
- It was delivered only after the direct owner-authorized implementation had committed: chat `6b33c035-065c-83eb-95ab-da676bd0b4dc`, model started `2026-12-29T14:14:32.510Z`. Its prompt pinned the old source head `872f2f4...`; Slack CHANGE RESULT `1798553732.535439` explicitly required read-only reconciliation only, no source mutation. The guarded branch update already moved the ref to `20274794...`.
- Direct executor-only TASK CLAIM / CHANGE START: Slack `1798553194.898589`. Result and exact evidence posted in the same canonical thread at `1798553732.535439`.

### Acceptance boundary

The bounded provider-generation mock task is complete. Parent RKB-FIOO-001 remains open for shared-controller/provider route and quota evidence, and final acceptance still requires actual Gemini/Gemma model-originated function calls through the shared CLI against the latest downloaded Kaggle Dataset with real passage/source/page locator/provenance in the same turn. PR #8 is deliberately left open/draft/unmerged pending its separate provider-client dependency and sponsor review.
