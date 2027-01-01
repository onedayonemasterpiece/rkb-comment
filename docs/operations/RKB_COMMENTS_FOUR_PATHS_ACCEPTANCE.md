## CURRENT OWNER CORRECTION — 2027-01-01 — Live provider exemption and existing application post budget

This correction supersedes the older Live-controller requirements below.

- **Gemini Live 1 is unlimited at the provider-admission layer for this RKB product and is outside the common cross-project limits framework.** Do not require a shared-framework lease/reservation, provider-quota check, paid/free eligibility check, alias→project mapping, model/project admission proof, per-post spend/time cap, or controller approval before a Live interaction. Do not add a Live consumer/model to the common framework. Preserve the final provider `interaction.completed.usage` snapshot as telemetry/provenance only; missing usage/cost fields are measurement UNKNOWNs, not Live admission denials.
- **The shared cross-project limits framework applies to standard Gemini GenerateContent and hosted Gemma GenerateContent only.** FIOO-019 integrates these callers. Its outcome is not a dependency or admission condition for Gemini Live/FIOO-015. OpenCode retains its existing allowance/availability behavior.
- **The operational Live volume is bounded by the RKB application, not by a Live provider quota.** Reuse the existing Main run envelope: at most 28 selected wall sources and at most one post-level triage item per selected wall per normal cycle (new or pending/retry; at most 28 wall-post inference inputs before filtering). The existing recall-first deterministic prefilter runs first; FQO owns that already-existing stage and its keep / safely-exclude / uncertain-pass-through semantics. Only eligible/pass-through posts selected by RKB-INFER-001 can start a Live interaction. Do not create a new filter, duplicate FQO ownership, change its thresholds, enlarge the post envelope, or add a Live counter. Separate crawler discovery is not part of the Live-post budget: the current Main code separately caps discovery at 4 relation pages and 20 discovered-source samples, which use `triage_source` for source inclusion/review/exclusion, not Live post screening. The executable Main configuration/metrics (`wall_source_batch_limit` ≤28; `posts_per_source_limit` =1) are authoritative. The Notebook's introductory Markdown still says 20 sources and is stale; do not use that prose as the runtime cap.
- One selected backend per eligible production post remains mandatory. One Live post uses one persistent Live interaction, which may contain multiple result-dependent RKB CLI calls; the application post budget limits the number of such interactions, not the number of tool calls within one interaction.
- In EXP-002/EXP-007, count Live interactions, tool calls and actual provider-reported usage as experimental telemetry. Report cost only if authoritative telemetry exposes it; otherwise mark UNKNOWN. No shared-framework reservation is needed to count a Live experiment cell.

---

# RKB Comments — four required inference callers and owner-reviewed comment-draft acceptance

## CURRENT OWNER CLARIFICATION — 2026-12-31 — finite commissioning and unattended scheduled production

This directive supersedes any wording below that turns owner review into an indefinite per-pair approval workflow or treats every generated comment as requiring a human click.

The product is an autonomous historical-post reading and comment-writing pipeline. During commissioning only, the owner inspects real POST→COMMENT-DRAFT pairs across several monitoring iterations to verify that the machine creates comments that are clear, well-written, specific, factually grounded, justified by RKB sources, useful and genuinely complementary to the original post. Demonstrated defects are fixed and the real cases are repeated. The owner gives **one explicit acceptance of the pipeline as a whole** and enables production mode once; this is not permanent moderation.

After go-live, the existing monitor/crawler scheduler runs source sweeps several times per day against the configured, expanding public VK source set. The pipeline automatically filters fresh posts, screens them through the four required callers, verifies useful RKB evidence, generates the historical-context comment with Gemini Live, applies automated quality/grounding/idempotency guards, publishes eligible comments under their exact posts, and writes the actual comment IDs and verified clickable URLs into the same POST→PUBLISHED COMMENT report. No per-pair, per-comment or per-run owner approval is required.

The operational corpus is the accumulating stream of real source-derived pairs. The separate 30–50-post EXP-004/003 benchmark sample and EXP-002 calibration do not define or cap the operational corpus. Before the single go-live gate, VK writes = 0. After go-live, authorized unattended writes are expected; DB/Dataset writes remain zero. No reply generation.



## CURRENT OWNER DIRECTIVE — 2026-12-31 — Gemini Live required; draft pairs in scope; VK publication gated

This contract supersedes the older three-caller / optional-Gemini-Live / no-comment-authoring statements in the historical material below.

RKB Comments has **four mandatory screening inference callers**:
1. OpenCode native custom tool.
2. Standard Gemini GenerateContent native function calling.
3. Hosted Gemma GenerateContent native function calling.
4. Gemini Live 1 through Live Interactions v1beta WebSocket.

Each caller independently initiates its own native tool/function call to the one provider-neutral RKB CLI when retrieval is needed. The CLI queries the latest Kaggle-mounted Dataset PostgreSQL read-only and returns real passages, source/document IDs, page locators, provenance and excerpts to that same model turn. No caller may substitute a separate retriever, mock evidence, MCP/HTTP/sidecar bridge or local database.

Gemini Live is required for **both** post screening and comment-draft generation. Selected route: exact model `gemini-live-1`, Live Interactions API `v1beta` over WebSocket, discrete text input, native `function_call` / `function_result`, final model transcript extraction, then `interaction.status_update=idle` → `session.complete()` → `interaction.completed`; detach the session through the supported SDK lifecycle. Do not synthesize microphone PCM. Discard output audio without recording or playback; preserve the final provider usage receipt as telemetry. Live is unlimited at the provider-admission layer and is outside the common cross-project limits framework. No shared-framework lease/reservation, paid/free/alias/project/quota/cost admission gate applies. The application post budget and FQO-owned prefilter bound the number of Live interactions. The SDK/caller lifecycle, Main co-location and Dataset-backed same-turn result remain required technical acceptance.

## Product outputs and phases

**Output 1 — positive post-candidate registry.** SCREEN-001 persists only positive, evidence-backed original posts with exact native identity, full text, permalink, community, timestamps, capture provenance, model decision, real RKB source/passage/page evidence and uncertainty. Negative, uncertain, unavailable and abstained rows stay auditable outside the positive registry.

**Output 2 — owner-reviewable post→comment-draft list.** For each eligible positive candidate, Gemini Live generates one proposed *supplemental comment* using the original post and actual RKB evidence. DRAFT-002 persists a deterministic, durable list of **POST → COMMENT DRAFT** pairs. Each pair carries exact post identity/permalink/original text, proposed comment, exact source/passage/printed-page locators, source provenance, model/session/invocation IDs, provider usage telemetry for Live or shared-framework usage/cost receipt for Gemini/Gemma, rationale, uncertainty and abstention/review status. A draft must add grounded context, not merely repeat or paraphrase the post. No reply drafts.

**The operational real corpus is the live pair stream.** The existing Main monitor/crawler continuously acquires fresh posts from its expanding configured set of real public VK profiles and communities. Each original is filtered and screened; only posts for which RKB contains useful, traceable information that genuinely supplements the post become eligible for a draft. The owner-facing POST→COMMENT-DRAFT list grows from these actual fresh posts over successive monitoring cycles. This live pair list itself is the real corpus for review—not a fixed 30–50-post calibration batch.

**Finite commissioning — validate the machine, not every future comment.** DRAFT-003 presents actual POST→COMMENT-DRAFT pairs generated by normal monitoring from the expanding real source set. The owner inspects representative real pairs across several cycles for clarity, writing quality, specificity, factuality, source justification, usefulness and complementarity. The team fixes demonstrated defects and repeats the distinguishing real cases. Closure is one explicit owner acceptance that the pipeline works successfully and one-time enablement of production mode.

**Autonomous production — no per-pair approvals.** After that one-time gate, VK-003 publishes each eligible comment automatically under its exact post during scheduled cycles several times per day. The output report becomes POST→PUBLISHED COMMENT pairs with actual VK comment IDs and verified clickable URLs. Automated quality/evidence/idempotency/rate-limit guards decide each candidate; unsupported or uncertain content abstains and is reported. The owner is not asked to approve each generated comment or run.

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
| Gemini Live screening → CLI → Dataset (live) | Main kernel, one Live Interactions session, same-process shared CLI, latest mounted Dataset PostgreSQL; application wall-post budget after FQO prefilter. | Eligible natural post; model-originated native `rkb_search`; real passages/source IDs/page locators/provenance returned to same Live turn; final decision; exact model/session/call/CLI UUID/run IDs and provider final-usage telemetry. No common-framework reservation. | Required P0 outcome RKB-FIOO-015; not accepted yet. SDK/caller/Main co-location and same-turn Dataset proof remain outstanding; Live admission is not a framework gate. |
| Gemini Live draft generation (mock) | Injected Live session and fake CLI child only. | Candidate post + exact fixture evidence → optional/needed native `rkb_search` through the same shared CLI → one structured supplemental-comment draft with citations limited to supplied/returned evidence; reject unsupported or duplicate/empty drafts. | Required P1 outcome RKB-LIVE-001; implementation not started. |
| Gemini Live draft generation → durable pair list (live) | Positive SCREEN-001 candidate, real RKB passages, Main Live route/controller, existing persistence. | One draft per positive candidate; deterministic `post_id → comment_draft` pair; exact post and evidence provenance; no draft for negative/uncertain/unavailable/unsupported rows; idempotent readback. | RKB-LIVE-001 → RKB-DRAFT-002; not accepted. |
| Pipeline commissioning | Actual POST→COMMENT-DRAFT pairs from fresh posts across the expanding public-source set; this live pair stream is the real review corpus, separate from EXP-003's fixed benchmark sample. | Across several iterations, owner checks clear/well-written/specific/factual/justified/useful/complementary comments; demonstrated defects are fixed and retested on real posts; one explicit pipeline-level acceptance and one-time production enablement. No future per-pair approvals. | RKB-DRAFT-003; one-time finite gate. |
| Autonomous VK publication | Normal scheduled runs after DRAFT-003's one-time acceptance and go-live enablement. | Publish eligible comments automatically under exact posts, with automated evidence/quality/rate/idempotency checks; persist actual comment ID, verified clickable URL, timestamp, text hash and write receipt on the same pair. | RKB-VK-003; production operation, no per-pair approvals. |
| Scheduled unattended operation | Existing monitor/crawler scheduler, multiple normal sweeps per day over the configured expanding source set. | Multiple daily cycles resume from checkpoint, create new post/comment pairs, publish eligible comments, avoid duplicates and emit an accumulating POST→PUBLISHED COMMENT report with direct links and operational counters. | RKB-VK-003 + RKB-PROD-001; current scheduler reused, no new service. |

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
- concise grounded rationale, uncertainty/partial-retrieval flags and `needs_owner_review` disposition;
- after the one-time DRAFT-003 go-live gate: publication state, actual VK comment ID, clickable comment URL/permalink, published timestamp, exact text/content hash, write/operation receipt and idempotency key. Production does not require per-pair approval.

One positive parent post maps to at most one current pair. Re-observation must be idempotent. During commissioning the pair is shown as a draft; after one-time production enablement, the same pair is published automatically when it passes the configured guards and gains a publication record/direct link. Repeated cycles reuse the existing publication result and never create duplicates. No reply text or reply-opportunity selection is required.

## Main-runtime, calibration and safety gates

- One production runtime: Kaggle Main `154177798` by default; PG Lab `155273942` remains a component/debug baseline. Latest attached Dataset PostgreSQL is queried read-only by the existing shared CLI.
- EXP-004 → EXP-003 → EXP-005 produce, validate and label a bounded 30–50-post real-source benchmark sample for four-caller screening calibration. That sample is separate from the operational corpus and does not block the first POST→COMMENT-DRAFT pairs. EXP-001 is the frozen baseline protocol; EXP-007 extends the comparison to required caller four; EXP-002 measures the four screening callers on the bounded sample.
- SCREEN-001, LIVE-001, DRAFT-002 and DRAFT-003 each own distinct outputs/acceptance. Do not collapse caller proof, candidate persistence, draft generation, pair-list persistence or owner acceptance into one status.
- Standard Gemini and hosted Gemma use the common cross-project limits framework and its configured admission/accounting policy. Gemini Live is outside that framework and is bounded by the existing application wall-post workload after the FQO-owned prefilter; retain provider usage telemetry, not a framework reservation. No direct keys, secret output, new limiter/controller, duplicate filter, unapproved paid route or reservation probes.
- Read-only DB/Dataset: DB/SQL writes = 0. VK post/comment/reply writes = 0 during screening and finite commissioning. After one-time DRAFT-003 acceptance/enablement, VK-003 performs unattended comment writes only under the accepted production policy and automated per-candidate guards. Audio is not stored or played. No merge/deploy or mock PASS is a substitute for same-turn Main/Kaggle evidence.
- Preserve UR-025 exactly: `decision=keep`; `history_relevance=strong`; `historical_anchor=strong`; `regional_relevance=explicit/implicit/comparison`; `commentability=high`; `media_unverified=false`.

## Completion rule

Production product acceptance requires: all four independent Main screening callers; fresh source intake from the expanding real crawler set; positive candidates backed by useful RKB evidence; a durable real POST→COMMENT-DRAFT stream; several successful commissioning iterations satisfying the comment-quality rubric and one explicit pipeline-level owner acceptance; four-caller screening calibration on its separate 30–50-post benchmark sample; and multiple scheduled unattended Main cycles per day. After the one-time go-live gate, VK-003 must automatically publish each eligible grounded comment and persist actual VK comment IDs/verified clickable URLs on the same pairs. The owner receives an accumulating POST→PUBLISHED COMMENT report and operational counters; per-pair and per-run owner approvals are not required. Before go-live VK writes remain zero; after go-live authorized automated writes are expected under the accepted policy.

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
