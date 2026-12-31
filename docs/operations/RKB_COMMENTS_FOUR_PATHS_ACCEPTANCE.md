# RKB Comments — four required inference callers and owner-reviewed comment-draft acceptance

## CURRENT OWNER DIRECTIVE — 2026-12-31 — Gemini Live required; draft pairs in scope; VK publication gated

This contract supersedes the older three-caller / optional-Gemini-Live / no-comment-authoring statements in the historical material below.

RKB Comments has **four mandatory screening inference callers**:
1. OpenCode native custom tool.
2. Standard Gemini GenerateContent native function calling.
3. Hosted Gemma GenerateContent native function calling.
4. Gemini Live 1 through Live Interactions v1beta WebSocket.

Each caller independently initiates its own native tool/function call to the one provider-neutral RKB CLI when retrieval is needed. The CLI queries the latest Kaggle-mounted Dataset PostgreSQL read-only and returns real passages, source/document IDs, page locators, provenance and excerpts to that same model turn. No caller may substitute a separate retriever, mock evidence, MCP/HTTP/sidecar bridge or local database.

Gemini Live is required for **both** post screening and comment-draft generation. Selected route: exact model `gemini-live-1`, Live Interactions API `v1beta` over WebSocket, discrete text input, native `function_call` / `function_result`, final model transcript extraction, then `interaction.status_update=idle` → `session.complete()` → `interaction.completed`; detach the session through the supported SDK lifecycle. Do not synthesize microphone PCM. Discard output audio without recording or playback, but account for all billable audio/transcript usage. Live model/alias/project eligibility, controller admission, quota/cost limits, usage aggregation/finalization and co-location with the Main CLI/Dataset are mandatory gates. No direct-key or controller bypass.

## Product outputs and phases

**Output 1 — positive post-candidate registry.** SCREEN-001 persists only positive, evidence-backed original posts with exact native identity, full text, permalink, community, timestamps, capture provenance, model decision, real RKB source/passage/page evidence and uncertainty. Negative, uncertain, unavailable and abstained rows stay auditable outside the positive registry.

**Output 2 — owner-reviewable post→comment-draft list.** For each eligible positive candidate, Gemini Live generates one proposed *supplemental comment* using the original post and actual RKB evidence. DRAFT-002 persists a deterministic, durable list of **POST → COMMENT DRAFT** pairs. Each pair carries exact post identity/permalink/original text, proposed comment, exact source/passage/printed-page locators, source provenance, model/session/invocation IDs, usage/cost, rationale, uncertainty and abstention/review status. A draft must add grounded context, not merely repeat or paraphrase the post. No reply drafts.

**Next phase — owner-supervised debugging on the real corpus.** DRAFT-003 presents/reconciles the post→draft pairs against the validated real 30–50-post corpus. The owner inspects the actual pairs, records accept/revise/reject feedback, and the team fixes demonstrated prompt, model, grounding, citation, correlation or persistence defects and repeats the distinguishing checks. Closure requires explicit owner acceptance on the real corpus; a fixture/mock pass is not enough.

**VK publication is not enabled by these phases.** Current screening, drafting, pair-list and owner-debug work must retain `VK writes=0`. Only after DRAFT-003 owner acceptance may a later, separately scoped task be proposed and explicitly authorized to write comments under VK posts. No automatic posting, reply generation, publication or write permission is implied by a draft PASS.

## Required mock and live acceptance matrix

| Caller / phase | Test boundary | Required proof | Current disposition |
|---|---|---|---|
| OpenCode → RKB CLI (mock) | Real OpenCode V2 runtime; fake only CLI child. | Model-originated `rkb_search`, exact three-key request, UUID correlation, fixture passage/source/locator/provenance returned to the same turn. | Technical component pass recorded in PG Lab evidence; Main integration remains separate. |
| OpenCode → RKB CLI → Dataset (live) | Main `154177798`, latest attached Dataset, real native tool and real shared CLI. | Same-turn actual passages/source IDs/locators/provenance with correlated message/tool/CLI/run receipts. | Main /45 has a live ordinary-turn observation; MAIN-010 still owns the integrated acceptance and exact attribution/callback gaps. |
| Standard Gemini GenerateContent → CLI (mock) | RKB-native handler/client contract; fake CLI process only. | Preserve provider-native candidate Content, one bounded tool round, exact request and invocation UUID correlation, result returned in same model turn. | Component handler/client tests passed; Main import/delivery is separate. |
| Standard Gemini GenerateContent → CLI → Dataset (live) | Main runtime, existing shared controller, real Gemini native function call. | Actual Dataset-backed passages, per-call reservation/call/finalize/usage receipts, exact Main same-turn result. | FIOO-010 READY; no natural eligible post / zero-cost admission yet proven in latest Main receipt. |
| Hosted Gemma GenerateContent → CLI (mock) | Same shared native handler/client contract; fake CLI process only. | Same mock proof independently for Gemma, including provider-native candidate Content and exact invocation correlation. | Component tests passed; Main import/delivery is separate. |
| Hosted Gemma GenerateContent → CLI → Dataset (live) | Main runtime and existing controller. | Independent actual hosted-Gemma same-turn Dataset passages and controller usage/accounting. | FIOO-011 DRAFT; Main dependency delivery/runtime acceptance remains open. |
| Gemini Live screening → CLI (mock) | Injected Live Interactions session; fake only CLI child. | Post text → native Live `function_call` → exact three-key CLI JSONL request/UUID correlation → matching `function_result` with original Live `call_id` → strict evidence-backed screening decision → idle/complete/completed → SDK `detach()`. | FIOO-007 mock handler accepted: 2 focused tests passed on PR #11 head `6602f724800dd9b223e16c89f7430b9b7b348013`; PR remains OPEN/DRAFT/UNMERGED and is not in Main. |
| Gemini Live screening → CLI → Dataset (live) | Main kernel, one Live Interactions session, existing controller, same-process shared CLI, latest mounted Dataset PostgreSQL. | Natural ordinary post; model-originated native `rkb_search`; real passages/source IDs/page locators/provenance returned to same Live turn; final decision; exact model/session/call/CLI UUID/run IDs and complete controller usage/cost receipts. | Required P0 outcome RKB-FIOO-015; not accepted yet. Controller Live eligibility and Main co-location remain UNKNOWN until source-backed proof. |
| Gemini Live draft generation (mock) | Injected Live session and fake CLI child only. | Candidate post + exact fixture evidence → optional/needed native `rkb_search` through the same shared CLI → one structured supplemental-comment draft with citations limited to supplied/returned evidence; reject unsupported or duplicate/empty drafts. | Required P1 outcome RKB-LIVE-001; implementation not started. |
| Gemini Live draft generation → durable pair list (live) | Positive SCREEN-001 candidate, real RKB passages, Main Live route/controller, existing persistence. | One draft per positive candidate; deterministic `post_id → comment_draft` pair; exact post and evidence provenance; no draft for negative/uncertain/unavailable/unsupported rows; idempotent readback. | RKB-LIVE-001 → RKB-DRAFT-002; not accepted. |
| Owner-supervised real-corpus debugging | Validated EXP-003 corpus plus EXP-005 blind labels, owner inspects the actual persisted draft-pair list. | Real post→draft pairs, factual/citation/complementarity checks, logged owner dispositions and demonstrated defect fixes; explicit owner acceptance. | RKB-DRAFT-003; required next phase, not started. |

## Shared CLI and evidence contract

Every CLI request object has exactly three fields:
`{ "query": string, "source_ids": string[] | null, "invocation_id": UUID }`.

The adapter creates a fresh UUID for `invocation_id` (never the provider's tool-call ID), writes one JSONL request, correlates the exact response by UUID and preserves result codec `rkb.local-search-result.v1`. Every displayed citation in a screening decision or draft must be an exact subset of the actual CLI evidence returned for that invocation/candidate. Report `result_incomplete=true` or abstain when retrieval is bounded, incomplete or unsupported; do not silently upgrade incomplete evidence to positive certainty.

## Draft-pair record contract

The minimum persisted record binds:
- exact stable positive candidate ID and native `owner_id/post_id`, permalink, community, published/captured timestamps, full original text and its content hash;
- one supplemental `comment_draft` string, or explicit abstention (never a fabricated placeholder);
- exact RKB query/CLI invocation, document/book/source/passage IDs, printed page/locator, excerpt and provenance used by the draft;
- provider/model, Live interaction/session/tool-call IDs, invocation UUID, controller usage/cost and output provenance;
- concise grounded rationale, uncertainty/partial-retrieval flags and `needs_owner_review` disposition.

One positive parent post maps to at most one current draft pair in the list. Re-observation must be idempotent. No reply text, reply-opportunity selection, VK publication or automatic posting is part of this acceptance.

## Main-runtime, calibration and safety gates

- One production runtime: Kaggle Main `154177798` by default; PG Lab `155273942` remains a component/debug baseline. Latest attached Dataset PostgreSQL is queried read-only by the existing shared CLI.
- EXP-004 → EXP-003 → EXP-005 produce, validate and label the 30–50 original-post corpus. EXP-001 remains the frozen original three-text-caller protocol; EXP-007 extends it to required fourth caller Gemini Live; EXP-002 performs paired four-caller screening calibration on the same verified corpus.
- SCREEN-001, LIVE-001, DRAFT-002 and DRAFT-003 each own distinct outputs/acceptance. Do not collapse caller proof, candidate persistence, draft generation, pair-list persistence or owner acceptance into one status.
- Gemini, Gemma and Gemini Live use the existing shared inference controller and its configured quota/accounting policy. No direct keys, secret output, new limiter/controller, unapproved paid route or reservation probes.
- Read-only DB/Dataset: DB/SQL writes = 0. VK post/comment/reply writes = 0 throughout current draft and owner-debug phase. Audio is not stored or played. No merge/deploy or mock PASS is a substitute for same-turn Main/Kaggle evidence.
- Preserve UR-025 exactly: `decision=keep`; `history_relevance=strong`; `historical_anchor=strong`; `regional_relevance=explicit/implicit/comparison`; `commentability=high`; `media_unverified=false`.

## Completion rule

Current core product acceptance requires: all four independent Main screening callers with their separate mock/live evidence; validated 30–50-post corpus and blind labels; four-caller paired calibration; positive candidate registry; durable owner-reviewable post→comment-draft pairs; DRAFT-003 owner-supervised debugging on that actual corpus and explicit owner acceptance; at least two consecutive normal integrated Main cycles with same-run outputs/checkpoints, correct denominators and idempotent outputs. VK writes remain zero. Any later real VK comment publication requires a new separately authorized phase after owner acceptance.

## Historical component receipts (evidence only; older scope text below does not define current requirements)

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
