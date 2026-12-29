# RKB-FIOO-005 — Define the provider-handler to Kaggle CLI runtime topology

**Task type:** INVESTIGATION  
**Priority:** P0  
**Role sponsor:** FIOO  
**Parent:** RKB-FIOO-001  
**Problem Key:** inference.gemini-gemma-shared-controller-rkb-tool  
**Normalized problem statement:** The product requires Gemini and Gemma native function-call handlers to invoke the same provider-neutral RKB CLI that reads the latest PostgreSQL Dataset inside Kaggle, while provider inference and key accounting remain on the existing shared controller. Current owner architecture overrides specify the direct CLI boundary and the three-field request contract, but the currently accepted evidence does not establish one deployable process/runtime topology joining these components. Local subprocess/SDK mocks prove adapter contracts; PG v25 proves OpenCode→CLI→Dataset inside Kaggle. Neither proves where Gemini/Gemma handlers execute or how they reach the Kaggle-local CLI without a second transport or a local Dataset copy.

## One primary question

What exact supported runtime topology allows Gemini and Gemma to originate a native function call, have its handler invoke the existing RKB CLI in the same execution context that can read the mounted Dataset PostgreSQL files inside Kaggle, use the existing shared controller for model inference/accounting, and return the actual correlated CLI result to that same model turn?

This is a design/verification task, not authorization to introduce a transport. Preserve the owner contract unless concrete source/runtime evidence proves it cannot be deployed.

## Evidence already accepted (starting baseline)

- RKB-PG-001 is DONE for Dataset-direct, read-only PostgreSQL access and multiple shared-CLI queries in PG Lab kernel 155273942.
- PG Lab v25 has a real same-turn OpenCode→shared CLI→latest Dataset PostgreSQL result; its receipt is recorded in the active Slack thread and Handoff. It proves the OpenCode path only.
- OpenCode Main integration is separately tracked by RKB-MAIN-002 / RKB-MAIN-004; Main kernel 154177798 has an earlier receipt with 20 planned queries, 0 RKB requests and 10 local_rkb_reader_not_bound. Do not change or duplicate those tasks.
- RKB-FIOO-001 investigates the six existing .env-backed aliases, existing controller issuance/accounting and live Gemini/Gemma calls; RKB-FIOO-003 is DONE for mock-first native function-call adapter behavior only. Neither mock acceptance nor provider catalogue metadata is live same-turn acceptance.
- The owner architecture override requires direct native handlers calling one shared CLI (request fields query, source_ids, invocation_id), no MCP or other protocol wrapper, DB read-only, no Dataset blob on DevCoveer, and the existing shared controller for inference.

## Bounded scope

Read only the current canonical rkb-comment/main registry, this packet, current Handoff override and active Slack thread, plus exact relevant source/runtime contracts in the existing RKB Comments CLI, PG Lab Notebook, FIOO adapter/controller integration and supported Google SDK. Reconcile only evidence that distinguishes process placement or call routing; do not repeat already-accepted PG v25/CLI checks.

Produce:
1. A component/runtime placement matrix for OpenCode, Gemini, Gemma, the existing shared controller, function-call handlers, RKB CLI, mounted Dataset files and PostgreSQL process.
2. A concise sequence diagram for each required model path showing (a) model generation, (b) native tool/function-call dispatch, (c) direct CLI invocation, (d) correlated response back into the same model turn, and (e) existing controller reservation/accounting boundaries.
3. An explicit deployment decision with citations to exact source paths/lines or authoritative runtime receipts. Identify which processes must be co-located and which may remain remote; state whether the existing controller is used as an inference service/client library and how the handler can remain in Kaggle.
4. A compatibility/acceptance matrix: native function calling, available SDK/runtime, direct CLI invocation, real Dataset-backed passage/source result, same-turn correlation, provenance/locator return, controller accounting and cost-policy compliance.
5. Every remaining UNKNOWN and the cheapest discriminating check. If a necessary capability is outside the currently supported surface, name the exact owner and requested existing capability; do not design a speculative service.
6. If the selected topology requires code changes, search the registry and active packets by Problem Key/component/symptoms first. Reuse an existing task or create linked, narrowly scoped implementation packets with a READY row on main and one task-specific Launcher job per new implementation task. The FIOO sponsor reviews every child and retains integration/acceptance accountability.

## Competing hypotheses

- H1 — Kaggle co-location: Gemini/Gemma generation is initiated from a handler running in the PG Lab/Kaggle process; its native function-call callback directly executes the existing local CLI against the mounted Dataset. The existing shared controller is used only through its already-supported outbound inference/accounting route. This needs no CLI transport.
- H2 — external handler: the native handler currently runs on the external controller/application host while the CLI and Dataset are Kaggle-local. This cannot satisfy the direct-local-CLI requirement unless an already-supported in-scope execution path exists; do not invent HTTP, MCP, a remote tool gateway or a database copy.
- H3 — existing shared execution host: an already-supported controller/client arrangement places the provider callback and CLI in a common runtime that can read the Kaggle-mounted Dataset. Verify from executable source and runtime receipts; do not infer from architecture diagrams or mocks.

The investigation must not assume any hypothesis. The strongest counterargument to H2 is that the provider handler may be intentionally embedded in Kaggle while only outbound inference uses the external controller. The cheapest discriminator is to trace the actual GenerateContent/function-call loop and CLI subprocess call site in the supported execution environment, then match it to the real Dataset mount/process boundary.

## Non-goals and safety

- No changes to the PG Lab Notebook, Dataset, PostgreSQL contents or search algorithm.
- No local download/copy of the PostgreSQL Dataset blob; no local PostgreSQL/BGE.
- No VK writes, raw provider credential values, .env or production-secret reads.
- No live provider request/spend unless the existing controller's active policy and route are already proven by RKB-FIOO-001 and the sponsor authorizes the smoke within that policy.
- No new controller, limiter, queue, service, network listener, HTTP/MCP wrapper, protocol layer, retry/cache/state/gate or production mock flag.
- No PR merge, deployment, Kaggle push/run/cancel or worktree mutation.
- DevCoveer is mock-first code/test only; real DB acceptance remains inside Kaggle.

## Closure criteria

Close DONE only when the exact execution topology is supported by source and/or same-runtime evidence, every required model-to-CLI-to-same-turn edge is assigned to a concrete existing process/API, and the compatibility matrix distinguishes proven facts from UNKNOWN. If evidence shows the current design cannot be implemented without a new prohibited transport or unavailable authority, close with the exact capability boundary and owner action; do not convert the boundary into a speculative implementation. Register and dispatch any warranted implementation child task(s) before closing this investigation. Link the final design decision and child task IDs in the parent RKB-FIOO-001 packet.

## Execution and simplicity

- FIOO sponsor owns the product decision; a delegated investigator owns only this read-only analysis.
- Do not claim Global Driver, PG Steward or FQO; do not write Main/PG/provider-client implementation paths.
- Before any future executor prompt or code change, read and obey [Devserver simplicity](https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md).
- No implementation in this investigation. If a future implementation task is justified, its prompt must include who notices/how often, the exact observed failure/root component, a single distinguishing test, a small line budget and explicit exclusions.
- Post [TASK CLAIM RKB-FIOO-005] before substantive execution and [INVESTIGATION RESULT] with the decision, evidence, dissent/UNKNOWNs and child-task disposition.

## Dispatch record — 2026-12-29T19:43Z

- Status: DISPATCHED; one-shot investigation executor, Маяк/desktop.
- request_id: `rkb-fioo005-provider-runtime-topology-20261229-2139-01`
- job_id: `2e569ced-f201-41a6-9fa3-f2f5a12a605d`
- delivery: SENT; exact chat `6b340d64-66d4-83eb-9e56-1ba9dca2972f`; URL https://chatgpt.com/c/6b340d64-66d4-83eb-9e56-1ba9dca2972f
- Last delivery readback: execution awaiting_confirmation; task-specific Slack claim not yet observed. Do not mark IN_PROGRESS before `[TASK CLAIM RKB-FIOO-005]` appears in the active thread. Reconcile this exact job only; no duplicate.
- Sponsor claim: current FIOO role holder/window `6c5faf13-f62a-46fe-a3b0-8842bb87bd39`, Slack `1798573323.974949`.


## Sponsor reconciliation — 2026-12-29T22:15Z — executor delivery UNKNOWN; local CLI co-location confirmed, controller placement unresolved

**Sponsor window:** recurring comments job `9f97877c-7811-4e54-b636-e8bd9e1f207d`, FIOO-only role claim Slack `1798582332.390219`, heartbeat `1798582375.972769`. This is a sponsor evidence update, not an executor task claim and not a task status transition.

### Exact existing dispatch reconciliation

- Original request `rkb-fioo005-provider-runtime-topology-20261229-2139-01`, Launcher job `2e569ced-f201-41a6-9fa3-f2f5a12a605d`, chat `6b340d64-66d4-83eb-9e56-1ba9dca2972f`; most recent exact status remains SENT / execution unconfirmed. Current compact Slack root contained sponsor claim `1798573323.974949`, but no executor-owned `[TASK CLAIM RKB-FIOO-005]` or investigation result.
- One read-only reconcile of that exact job: request `rkb-fioo005-reconcile-20261230-window-9f97877`, job `95c6f45d-109b-4a21-8035-e121a7fae52e`; result `reconcile_status=sent`, `reconcile_evidence=unconfirmed`, message “Exact conversation is not uniquely available; no tab was opened or focused.”
- One read-only open of its exact chat ID: request `rkb-fioo005-open-20261230-window-9f97877`, job `7e2cf930-2065-459f-9fcb-71342a8b2a54`; state OPENED; message explicitly says no prompt submitted and no model response read.
- One read-only reply read: request `rkb-fioo005-read-20261230-window-9f97877`, job `14d475da-fc78-46ac-9320-979b85492b34`; terminal `needs_review`, `reply_text=null`, `last_user_text=null`, error “Frame with ID 0 was removed; tab unavailable.” No original prompt resend, no continuation and no duplicate child.
- **Disposition:** preserve row as DISPATCHED. Delivery is SENT; actual model execution, executor claim and investigation answer remain UNKNOWN. Do not mark IN_PROGRESS/DONE or clear the intent from sponsor evidence alone.

### Additional source-level topology evidence (read-only)

1. RKB-FIOO-003 is DONE only for mock-first adapter behavior. RKB Comments PR #8 is OPEN/DRAFT/UNMERGED, current head `cd0c9384d60f316c5a47a7f4188ad3d590198951`, base shared CLI PR #6 head `9c8c9a4f1dcce21875135d67cdfe8fe6883e375b`, mergeable=true. The handler is dependency-injected with `GoogleAIClient.generate_content_structured_async`; it does not instantiate an SDK client or controller. It starts the adjacent shared `rkb_pg_search_cli.py` via `subprocess.Popen`, sends the exact JSONL request fields `query/source_ids/invocation_id`, matches the returned invocation UUID, and feeds the actual CLI result into the same model turn. Mock focused suite: 5 passed; no provider request, Dataset/Kaggle runtime, CI or deployment is proven.
2. `events-bot-new/main/google_ai/client.py` blob `93307d8ccc74fb278dc65f4bb7b862590fb2f156` defines `GoogleAIClient` as an in-process Python client initialized with an injected `supabase_client` and `secrets_provider`. Its standard request/accounting lifecycle is `google_ai_reserve → google_ai_mark_sent → provider → google_ai_finalize`. The legacy `generate_content_async` contract returns `(text, UsageInfo)`. This source read establishes no network callback service or remote CLI executor. PR #1168 on events-bot-new is OPEN/non-draft/unmerged at head `f4b3da1c322fa6e5e734f3986b7922263bcc31cd`; only four approved paths changed. Sponsor review reports exact-head mocked client suite 87 passed, operation `op_f6b0f47297c48c6d73bfe567`; provider-path audit CI run `52430248738` failed with `unapproved=18` confined to two unchanged Kaggle notebook paths outside the PR diff, and separate job `162187626767` failed at final-ingestion contract. Exact-base audit baseline is absent; the workflow is not green and this is not a live request.
3. **Runtime inference:** a direct local subprocess call means the Google/Gemma native handler and CLI executable need to be co-located in the Kaggle runtime/filesystem that can open the mounted Dataset, unless an already-supported in-scope execution path proves otherwise. The injected GoogleAIClient must also be constructible in that runtime with existing shared controller and secret-provider context. This is a placement requirement from the existing code path, not authorization for a new bridge.

### Remaining UNKNOWNs and cheapest discriminator

- Does the existing PG Lab Kaggle runtime contain/import the supported `GoogleAIClient` / structured GenerateContent client and its existing Supabase + secret-provider setup? Does it see the six owner-confirmed key aliases through the current secure issuance route and its configured project/model quotas? No raw env inspection and no direct-key checks.
- Can that client issue Gemini and hosted Gemma standard GenerateContent requests from inside the Kaggle-side handler while preserving the original native candidate Content and returning the CLI function result into that same turn?
- Cheapest safe discriminator: locate an existing, already-authorized Kaggle-side client construction/runtime receipt or exact supported deployment source; correlate it to the same PG Lab runtime and alias-only controller metadata. Do not send live inference until eligibility/accounting is actually established. If the code/runtime has no existing surface, report the exact capability owner and boundary; do not design HTTP/MCP/remote CLI/sidecar, copy the Dataset, or add a new controller.
- Gemini Live is optional under the latest owner correction; no RKB-FIOO-007/PR #11 action is needed to satisfy standard Gemini/Gemma text acceptance.

No source edits, provider calls/spend, secret reads, controller changes, Notebook/Kaggle operation, SQL/DB/Dataset/VK mutation, PR merge or deployment occurred in this sponsor reconciliation. Overall product remains `goal_done=false`.
