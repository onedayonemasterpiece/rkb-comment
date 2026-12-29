# RKB Comments — four model-to-CLI paths and value ownership

**Product Value Owner:** Global Driver (stable accountable role for the end-to-end user value and integrated acceptance). The temporary role holder is identified in `docs/operations/RKB_COMMENTS_HANDOFF.md`; a vacant/rotating window does not erase the value ownership.

**Component delivery owners:**
- **PG Steward:** latest Kaggle Dataset → read-only PostgreSQL/pgvector → the single provider-neutral shared RKB CLI; owns CLI contract and evidence fidelity.
- **Global Driver:** OpenCode native custom-tool adapter and integration of the four-path product outcome.
- **FIOO:** Gemini/Gemma native function-call adapters and their existing shared inference-controller route.
- The Value Owner resolves cross-component priorities and is accountable for all four acceptance cells. A component being DONE does not mean the overall product goal is DONE.

## Product outcome

OpenCode, Gemini and Gemma each initiate their own native tool/function call. Each caller invokes the same existing shared RKB CLI directly. The CLI queries the latest Kaggle-mounted PostgreSQL Dataset read-only and returns real passages, source/document IDs, page locators, source provenance, excerpts and bibliography to that same model turn.

The exact CLI request object has exactly three fields:
`{ "query": string, "source_ids": string[] | null, "invocation_id": UUID }`.

The adapter generates a fresh UUID for `invocation_id` (it is not the provider's tool-call ID), writes one JSONL request, correlates the matching response by that UUID, and preserves result codec `rkb.local-search-result.v1`. Existing retrieval implementation is reused; there is one CLI and no parallel search backend.

## Mandatory four-path acceptance matrix

| Path | Test/data boundary | Required proof | Current disposition |
|---|---|---|---|
| **1. OpenCode → RKB CLI (mock)** | Real installed OpenCode V2 runtime and native custom tool; fake only the CLI child-process boundary. No PostgreSQL or Dataset is needed. | OpenCode discovers `rkb_search`; a model-originated call sends the exact three-field JSONL request; the fake child returns the correlated golden fixture; passage ID, source ID, locator, provenance and verbatim excerpt reach the same OpenCode tool/model turn. | **OPEN.** Prior M004 local pre-edit attempt is historical. It did not test the already-working Kaggle OpenCode runtime. |
| **2. OpenCode → RKB CLI → PostgreSQL** | Same native OpenCode tool and the actual PG Lab Kaggle runtime with the latest Dataset mounted. No fake search result. | A real model-originated OpenCode call starts the existing shared CLI, runs read-only retrieval against PostgreSQL, and returns real passage/source IDs, locators and provenance to that same turn. Preserve per-query incompleteness honestly. | **OPEN.** The PG/CLI backend is proven; OpenCode is not yet connected to it in the same model turn. |
| **3. Gemini/Gemma → RKB CLI (mock)** | Native Gemini and hosted Gemma function-call handlers; fake only the CLI child-process boundary. No provider inference or PostgreSQL is needed for this mock test. | Both handler paths preserve the original provider function-call/candidate context, issue the exact three-field CLI request with UUID correlation, and return the fixture as the function response to the same turn. | **MOCK ADAPTER DONE, integration open.** RKB-FIOO-003 has a passing focused suite; PR #8 remains open/unmerged. |
| **4. Gemini/Gemma → RKB CLI → PostgreSQL** | Actual Gemini and hosted Gemma function calling through the existing shared controller; real shared CLI and latest Kaggle PG Dataset. | Each provider independently makes a model-originated function call and receives actual PostgreSQL-backed passages/source IDs/locators/provenance in that same turn. Record controller reservation/accounting and exact query/response receipts. | **OPEN.** RKB-FIOO-001 owns the provider/controller path; no live same-turn Dataset-backed calls are accepted yet. |

## Completion rule

The product outcome is accepted only when all four cells above pass on the same accepted shared-CLI contract and the live cells use the actual latest mounted Dataset. Mock success validates the adapter boundary only; it is not live retrieval acceptance. Backend PG/CLI success validates the data/search layer only; it is not model-originated tool-call acceptance. An outer process exit or response-line count cannot replace per-invocation status/evidence validation.

For every live result, retain the exact model/provider, kernel/version/run identity, request and response bytes/hashes, invocation UUID, passage IDs, source/document IDs, locators, provenance, excerpts and per-query completeness. Report `result_incomplete=true` when the shared CLI reports bounded/incomplete retrieval.

## Architecture and safety

- OpenCode uses its native V2 custom-tool/plugin API; Gemini and Gemma use their native function-calling APIs.
- All three invoke the same provider-neutral shared CLI directly.
- No MCP, MCP server, MCP stdio, HTTP/sidecar bridge, copied CLI, forked search engine, production mock flag, parallel limiter/controller, retry/cache/queue infrastructure or local PostgreSQL/BGE replica.
- Live PostgreSQL stays in Kaggle compute, opened directly from the attached Dataset. SQL remains read-only. Do not download the multi-gigabyte Dataset to DevCoveer.
- Gemini/Gemma inference must continue through the existing shared controller and its current quota/accounting policy. Do not inspect or disclose raw credential values, add keys, bypass limits, or route outside the approved controller.
- VK writes/posts/comments/replies remain zero. No PR merge, deployment or product-goal closure follows from a mock test.

## Verified baseline at this specification update

- **PG/CLI backend:** RKB-PG-001 is accepted for Dataset-direct read-only PostgreSQL/shared-CLI multi-query execution. PG Lab kernel `155273942`, v24 Notebook SHA-256 `ae67bab92984559443847bd0fa092ff5d3d81cc718c1bce8b80e8d919e227b6c`; 3 correlated RU/DE/EN queries returned 9 real passages, with request/response/aggregate receipts. Each per-query result still reports `result_incomplete=true` / `bounded_candidate_fusion_unverified`; this is not exhaustive-recall acceptance.
- **OpenCode runtime:** Main monitor v37 source SHA-256 `cc9b8d00e174528c46b0a880bee7ed18dcad01dff04ecd42dae30f12ec2d4e95` already installs OpenCode V2 inside Kaggle and runs it there. Historical v33 evidence records 39 real inference attempts: 37 `inference_ok`, one timeout, one invalid JSON. No native RKB custom tool result was recorded.
- **OpenCode source gap:** Main v37 defines an RKB search binder, but `RKB_LOCAL_SEARCH` remains `None`; its OpenCode runtime installs v2 and uses `opencode run --standalone`, but no native RKB custom tool is registered.
- **Gemini/Gemma mock:** RKB-FIOO-003 focused test `pytest -q tests/test_rkb_googleai_rkb_cli_tool_turn.py --disable-warnings` passed 5 tests; PR #8 is open/unmerged. This is mock-first adapter evidence, not live provider acceptance.
- **Correct Kaggle route:** use the official DevCoveer `kaggle_cli` in project `regional-knowledge-base`, profile/user `zigomaro`. Kaggle MCP `kernels.get` denial is unrelated and is not the execution route.

## Immediate execution sequence

1. Implement and fixture-test the OpenCode V2 native tool using the OpenCode runtime already installed by the Kaggle notebook. The V2 tool API is `Plugin.define({ id, setup(ctx) })` plus `ctx.tool.transform(editor => editor.add(...))`; do not copy the V1 tool-map API.
2. Run the native tool once with a fake CLI child process, proving discovery, exact request, UUID correlation and same-turn fixture response.
3. Run that same native tool against the actual shared CLI in the PG Lab Kaggle kernel and capture a real Dataset-backed same-turn result.
4. Complete Gemini and Gemma mock proof, then run each live function-call path through the existing shared controller against that same CLI/PG runtime.
5. The Global Driver Value Owner reviews the integrated receipts and accepts the whole outcome only after all four paths pass.
