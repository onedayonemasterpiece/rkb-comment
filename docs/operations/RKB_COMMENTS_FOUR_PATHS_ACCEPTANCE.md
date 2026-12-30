## CURRENT OWNER CORRECTION — 2026-12-30 — three required callers; Gemini Live optional

The core product requires OpenCode native tool, standard Gemini GenerateContent native function calling and hosted Gemma GenerateContent native function calling. Each caller must independently call the single shared RKB CLI and receive actual latest-Dataset-backed PostgreSQL evidence in its own same model turn. Gemini Live is an optional audio/transcription experiment; its separate mock/live cells do not gate the core P0 or mandatory text calibration. This correction supersedes the older four-required-mode wording below.

# RKB Comments — three required callers, four mandatory acceptance cells and optional Gemini Live

**Product Value Owner:** Global Driver (stable accountable role for the end-to-end user value and integrated acceptance). The temporary role holder is identified in `docs/operations/RKB_COMMENTS_HANDOFF.md`; a vacant/rotating window does not erase the value ownership.

**Component delivery owners:**
- **PG Steward:** latest Kaggle Dataset → read-only PostgreSQL/pgvector → the single provider-neutral shared RKB CLI; owns CLI contract and evidence fidelity.
- **Global Driver:** OpenCode native custom-tool adapter and integration of the three-required-path product outcome.
- **FIOO:** standard Gemini/Gemma native function-call adapters through the existing shared inference-controller route. Gemini Live is optional experimental work, not a P0 text-path dependency.
- The Value Owner resolves cross-component priorities and is accountable for all four mandatory acceptance cells. A component being DONE does not mean the overall product goal is DONE.

## Product outcome

There are three required inference callers—OpenCode, standard Gemini GenerateContent and hosted Gemma GenerateContent—with four mandatory proof classes: mock and live Dataset-backed same-turn proof for OpenCode, plus independent mock and live Dataset-backed same-turn proof for each of Gemini and Gemma. Gemini Live has a distinct session/tool-call lifecycle and remains an optional experiment with two additional proof cells; neither Live cell gates P0 product acceptance.

OpenCode, standard Gemini GenerateContent and hosted Gemma GenerateContent must each initiate their own native tool/function call. Each caller invokes the same existing shared RKB CLI directly. The CLI queries the latest Kaggle-mounted PostgreSQL Dataset read-only and returns real passages, source/document IDs, page locators, source provenance, excerpts and bibliography to that same model turn. Gemini Live may exercise the same contract as a separate optional experiment, but it is not required for the core product.

The exact CLI request object has exactly three fields:
`{ "query": string, "source_ids": string[] | null, "invocation_id": UUID }`.

The adapter generates a fresh UUID for `invocation_id` (it is not the provider's tool-call ID), writes one JSONL request, correlates the matching response by that UUID, and preserves result codec `rkb.local-search-result.v1`. Existing retrieval implementation is reused; there is one CLI and no parallel search backend.

## Acceptance matrix — four mandatory proof classes plus two optional Gemini Live cells

| Path | Test/data boundary | Required proof | Current disposition |
|---|---|---|---|
| **1. OpenCode → RKB CLI (mock)** | Real OpenCode V2 runtime and native custom tool; fake only the CLI child-process boundary. No PostgreSQL or Dataset is needed. | OpenCode discovers `rkb_search`; a model-originated call sends the exact three-field JSONL request; the fake child returns the correlated golden fixture; passage ID, source ID, locator, provenance and verbatim excerpt reach the same OpenCode tool/model turn. | **TECHNICAL PASS — Kaggle PG Lab v25.** Two real OpenCode model turns executed; the mock turn asserted exactly `query`, `source_ids`, `invocation_id` and returned the fixture in the same turn. Global Driver sponsor readback/integration acceptance pending. |
| **2. OpenCode → RKB CLI → PostgreSQL** | Same native OpenCode tool and the actual PG Lab Kaggle runtime with the latest Dataset mounted. No fake search result. | A real model-originated OpenCode call starts the existing shared CLI, runs read-only retrieval against PostgreSQL, and returns real passage/source IDs, locators and provenance to that same turn. Preserve per-query incompleteness honestly. | **TECHNICAL PASS — Kaggle PG Lab v25.** Live same-turn OpenCode call returned 3 real passages from `zigomaro/rkb-pg-checkpoints` / PostgreSQL 17.11 / pgvector. Global Driver sponsor readback/integration acceptance pending; `result_incomplete=true` / bounded-recall limitation remains. |
| **3. Gemini/Gemma → RKB CLI (mock)** | Native Gemini and hosted Gemma function-call handlers; fake only the CLI child-process boundary. No provider inference or PostgreSQL is needed for this mock test. | Both handler paths preserve the original provider function-call/candidate context, issue the exact three-field CLI request with UUID correlation, and return the fixture as the function response to the same turn. | **MOCK ADAPTER DONE, integration open.** RKB-FIOO-003 has a passing focused suite; PR #8 remains open/unmerged. |
| **4. Gemini/Gemma → RKB CLI → PostgreSQL** | Actual Gemini and hosted Gemma function calling through the existing shared controller; real shared CLI and latest Kaggle PG Dataset. | Each provider independently makes a model-originated function call and receives actual PostgreSQL-backed passages/source IDs/locators/provenance in that same turn. Record controller reservation/accounting and exact query/response receipts. | **OPEN.** RKB-FIOO-001 owns the provider/controller path; no live same-turn Dataset-backed calls are accepted yet. |
| **5. OPTIONAL — Gemini Live → RKB CLI (mock)** | Mock only the Live SDK/session boundary and fake only the CLI child; send the post as text, not synthetic mic audio. Drain generated audio chunks into a discard sink. | A Live model/session toolCall is captured; the handler sends the exact three-field CLI request with fresh UUID correlation, returns the fixture as the matching Live function response, and the final decision/evidence returns to the same Live turn. No real provider/network or PostgreSQL. | **OPEN — architecture/design investigation RKB-FIOO-006.** Official docs support text input and manual function calling; product adapter/test is not yet implemented. |
| **6. OPTIONAL — Gemini Live → RKB CLI → PostgreSQL/Dataset (live)** | Actual gemini-live-1 Live session through the existing shared controller, same native handler/CLI context, and latest Dataset-mounted PostgreSQL inside Kaggle. No fake search result or local DB. | The Live model independently originates the RKB function call for a candidate post; the same CLI queries the mounted Dataset read-only; actual passage/source IDs, locators, excerpts and provenance return in the same Live turn. Capture model/session/tool/invocation IDs and controller usage/accounting. Audio output is drained/discarded, not recorded or played. | **OPEN.** Requires FIOO-006 design, mock adapter, live controller eligibility/accounting and actual Dataset-backed same-turn proof. No provider send until the existing controller authorizes this exact model route. |

## Completion rule

The core product outcome is accepted only when the four mandatory proof classes above pass across the three required callers on the same accepted shared-CLI contract, with live calls using the actual latest mounted Dataset. Gemini and Gemma live receipts must be independent and provider-specific. Optional Gemini Live cells 5–6 may be completed separately and do not gate core acceptance. Mock success validates the adapter boundary only; it is not live retrieval acceptance. Backend PG/CLI success validates the data/search layer only; it is not model-originated tool-call acceptance. An outer process exit or response-line count cannot replace per-invocation status/evidence validation.

For every live result, retain the exact model/provider, kernel/version/run identity, request and response bytes/hashes, invocation UUID, passage IDs, source/document IDs, locators, provenance, excerpts and per-query completeness. Report `result_incomplete=true` when the shared CLI reports bounded/incomplete retrieval.

## Architecture and safety

- Gemini Live is an optional additional experiment, initially targeting gemini-live-1. It is not a required text-path caller or P0 prerequisite. If run, its official API accepts text input and native function calling; send each post as text. Do not synthesize microphone PCM unless a reproducible SDK/API incompatibility defeats the documented text-input path. If AUDIO output is configured, drain it to a discard sink rather than recording or playing it.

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
- **Correct Kaggle route:** Use the official DevCoveer `kaggle_cli` with project selector `rkb-comment` and profile/user `zigomaro`; do not use `regional-knowledge-base` as the selector for RKB Comments operations. Kaggle MCP `kernels.get` denial is unrelated and is not the execution route.

## Immediate execution sequence

1. **Done technically in PG Lab v25:** native OpenCode V2 tool implementation and fixture-backed fake-child same-turn test. Exact V2 API: `Plugin.define({ id, setup(ctx) })` plus `ctx.tool.transform(editor => editor.add(...))`; no V1 tool-map API.
2. **Done technically in PG Lab v25:** same native tool against the actual shared CLI and latest Dataset-mounted PostgreSQL, with real same-turn passages and correlated invocation UUID.
3. **Existing mock proof:** Gemini/Gemma focused adapter suite passed 5 tests; FIOO owns the live integration and common controller route.
4. **Remaining:** execute standard Gemini and Gemma live native function-call paths through the existing shared controller against the same CLI/PG runtime, with separate per-provider invocation/accounting receipts.
5. **Optional Gemini Live experiment:** only after the three required paths work, optionally implement/mock the native Live session/tool-call handler and run a separately eligible gemini-live-1 Dataset-backed same-turn call through the existing controller and same CLI. FIOO-006/007 and RKB-LIVE-001 are optional and do not gate the core product.
6. The Global Driver Value Owner independently reviews all required inference evidence and accepts the core outcome only after the four mandatory proof classes pass. Main monitor/crawler freshness remains a separate Global Driver responsibility tracked by RKB-MAIN-005.


## Additional execution evidence — 2026-12-29 — PG Lab kernel v25

**Provider terminal:** official DevCoveer Kaggle CLI, project selector `rkb-comment`, profile `zigomaro`; kernel ID `155273942`, exact version `25`, `KernelWorkerStatus.COMPLETE`. Version-qualified outputs were downloaded from `zigomaro/rkb-pg-opencode-lab/25` only.

**Native OpenCode runtime:** `opencode v2.7.0`, model `opencode/big-pickle`, `clean_signed_out`, no pre-existing auth file, declared `zero_text_cost`, provider_cost=0. The official V2 runtime was installed only inside the Kaggle PG Lab execution under `/tmp`; no local DevCoveer OpenCode upgrade or Node/npm installation was performed.

**Exact distinguishing invocation:** `python -m unittest discover -s tests/opencode -p test_rkb_search_plugin_v2.py -v` → exit 0, **2 passed, 0 skipped**, 43.294 seconds. Aggregate receipt SHA-256 `1aba4f291bfcb0567e0652a275892185866c4cfc19af31bc352c5ef86b243b40`. It includes separate mock and live same-turn receipts.

- Mock same-turn receipt: `opencode_rkb_mock_turn.json`, SHA-256 `ba25bfcd35235d9a69cb6ccbd4db8794f5b20ae2132bf5775d4bc5564600dae9`; invocation UUID `2c0717c8-b787-4350-a311-fedbbfc67a84`; exact request keys `invocation_id, query, source_ids`; returned fixture passage `c44b4edc-c544-5fe9-9d42-ad578af43485`, source `3b415103-a921-4008-b5d6-b0d418b06588`, locators pp. 309/317 (physical indexes 324/332), provenance and verbatim excerpt.
- Live same-turn receipt: `opencode_rkb_pg_live_turn.json`, SHA-256 `d760c931c246312264b11ab1129bdd7532e93d0a98839ad71b82f17daf99876b`; invocation UUID `b61904b4-30a7-4ef3-92f6-7dcb71253d34`; codec `rkb.local-search-result.v1`; 3 real passages from the mounted Dataset, including `c44b4edc-c544-5fe9-9d42-ad578af43485` / source `3b415103-a921-4008-b5d6-b0d418b06588` / pages 309, 317; also passages `99720685-b3e5-5e5a-b5cc-4d2a3cf34bc6` and `5b688153-dc90-56ab-8a18-281d7b911622`. Result snapshot confirms PostgreSQL `170011` (17.11), pgvector available, Dataset `zigomaro/rkb-pg-checkpoints`.
- The live result correctly preserves `result_incomplete=true` and `bounded_candidate_fusion_unverified`; this does not assert exhaustive recall.
- Shared CLI SHA-256 `f817f36a0be4e9727758c56cc7cf1ce3410c2d8bdaa64e4762158734e844fb23`, source commit `9c8c9a4f1dcce21875135d67cdfe8fe6883e375b`; unchanged. PG receipt records read-only role `rkb_reader`, TCP disabled, parse_errors=[], CLI exit 0, and 3 correlated RU/DE/EN queries/9 passages from the same Dataset.
- Safety counters: database_mutations=0, dataset_mutations=0, vk_writes=0, provider_cost=0.

**Source pins:** tested plugin SHA-256 `4569a4422151df1b8caa471bcedd84c400d303badc734424363a9c4e11682046`; focused test SHA-256 `ca7e06ab2d232819c392e90fb81ba6a7bc1c83ea9f9920829e68bc1fa81fc2c3`; executed fixture SHA-256 `b21d938834d28478946f7c5f6510ecb1a2d0f8b04e09dc4988e8df210b18a8bc`. The branch fixture was subsequently corrected to match the original fixture byte-for-byte (SHA-256 `984aa3235dee8a1367fa6c0fb8ecf76c05de30466dfa68987bbca08d8e6081ae`, 3,693 B); the only difference in the executed v25 copy was the omitted final LF, with JSON values unchanged. Formatting-only correction commit: `651c6f46b4d8a9a1ae581b0047c80224d24f863c`.

**Integration boundary:** the source candidate branch `chatgpt/rkb-opencode-native-v2-kaggle-20261229` is not merged and no PR/deployment was performed. Global Driver remains the Product Value Owner and must review the source pins/receipts and integrate the accepted OpenCode tool into the canonical Main runtime. This proves technical cells 1 and 2, not the whole four-path product goal. Gemini/Gemma live function-call cells remain with FIOO; overall `goal_done=false`.
