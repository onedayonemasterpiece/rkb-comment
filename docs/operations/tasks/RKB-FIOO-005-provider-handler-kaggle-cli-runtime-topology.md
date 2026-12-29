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
