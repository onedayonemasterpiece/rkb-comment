# RKB retrieval model lab — result-owner charter

> **Scope boundary — external model inference vs local PG retrieval.** Provider authentication, controller enrollment, consumer identity and resource-authority requirements in this document govern external model-provider API calls. They do not apply to the isolated PostgreSQL/pgvector snapshot lookup used by the PG/OpenCode Lab. That local consumer uses snapshot + manifest/hash + generation/sequence/coverage and a local `rkb_reader` connection in `REPEATABLE READ READ ONLY`; it does not call public RKB QUERY, user OAuth/bearer, `ReadAuthority`, `SharedReadAdmission`, user ACLs or controller mount-attestation flow. Do not reuse this model-provider policy as a gate for local SQL.

> **STRICT LAB / PRODUCTION SEPARATION — READ BEFORE IMPLEMENTING**
>
> Nothing in this document's experimental defaults, artificial budgets, benchmark sample size, model ranking, Kaggle wrapper, or temporary output limits is approved as a production retrieval policy. In particular, `candidate_budget=100`, `top_k=3`, three returned passages, five tool calls per post and five passages per tool call are **lab/prototype parameters only**. They must not be copied into production config, runtime defaults, database functions, prompts or release manifests by inheritance. A production proposal must independently justify its retrieval breadth and stopping policy with recall/coverage evidence, remote-RKB parity checks and an explicit owner decision. If the experiment hits a lab cap before adequate evidence is found, the outcome is **INCOMPLETE**, never a negative match.


Prepared: 27 December 2026  
Goal/lane: rkb-comments/comments  
Status: **PG Stage B passed; model/API preflight may proceed; end-to-end comparison awaits the real local CLI → OpenCode → PG passage path and verified provider admission.**  
Scope: read-only historical retrieval from the restored RKB PostgreSQL snapshot. No VK publication or write actions.

## 1. Temporary role and outcome

**Temporary role: RKB Retrieval Model Lab — Result Owner.**

This is a temporary result-driving responsibility inside the existing rkb-comments goal, not a permanent department, a new service, or a new coordination system. The holder owns the comparative result and its handoff. The role may be carried by a current PG Steward/OC→PG lab window or explicitly taken by a subsequent window in the canonical Slack thread. It does not silently take over an active PG Steward's exact kernel, operation, or write surface.

The Result Owner must:
1. Preserve the PG Steward's current work and reconcile the existing kernel/run before any Kaggle side effect.
2. Finish preflight now: model/API capability, exact model IDs, provider authentication route, canonical quota/admission eligibility, safe credential transport, and a reproducible test plan.
3. Once the PG tool path is available, run a paired, evidence-led comparison across the eligible model families below, while retaining OpenCode as a baseline on a defined slice of every comparison round.
4. Publish raw receipts and a compact result matrix. Select a model only from measured evidence; otherwise report that no winner is established.
5. Keep the work resumable through the existing Worklog/Handoff and this document. Do not add a queue, service, registry, lease store, or another controller.

The objective is not merely to write a plausible comment. It is to decide which model most reliably discovers genuinely relevant material in RKB for a given VK post by operating the existing retrieval tools iteratively, returning exact passage/source provenance, and stopping when evidence is sufficient or search is demonstrably exhausted.

## 2. PG dependency and current checkpoint

### PG Stage B is accepted

The current canonical Slack thread records the fresh, version-qualified v12 result at message 1798366191.543289:

- Kernel: zigomaro/rkb-pg-opencode-lab, kernel ID 155273942, notebook version **12**.
- Input: zigomaro/rkb-pg-checkpoints@1188; database generation rkb-v4-587309a3-a972-4084-89c3-f0f7ef54fe50; base/snapshot sequence 66843.
- Backup archive: 8,666,624,000 bytes; SHA-256 1e450aa26ae2079f14bbec019fbc297cec895eb718604890f9c5df7cc0bb863e.
- pg_verifybackup: exit 0; stdout "backup successfully verified".
- Native runtime: PostgreSQL 17.11 and pgvector 0.8.4 verified; package pins 85 / 93,187,570 bytes.
- PostgreSQL started with transaction default read-only and TCP disabled; the rkb database query succeeded as rkb_reader, pgvector 0.8.4 and schema 49 were observed; five rows were reported. The PostgreSQL process then stopped cleanly.
- The separate metadata probe against database postgres failed because that database does not contain rkb_v4.schema_migrations. This is a database-target diagnostic limitation, not a failure of the successful rkb read-only query.

This accepts the restore/native-runtime Stage B gate. It does **not** prove a permanently live PostgreSQL server, a working external tool adapter, or end-to-end agent retrieval. Do not report those as accepted.

### Remaining Stage C gate

The PG Steward is continuing the existing work and must not be displaced or asked to repeat v12. The next acceptance is a real, attributable sequence:

**OpenCode model → declared RKB tool call → existing local RKB CLI → fused_search / read-only SQL against the restored rkb DB → hydrated passage(s) with exact source_id/document_id/page → tool result returned to the same model turn.**

The call must originate from the model being tested. Python-prefetched passages, a synthetic tool-call fixture, direct PG queries made outside the declared tool, or an external MCP substitute do not prove this chain. Stage C can reuse the existing kaggle_search.fused_search and the established CLI/worker contract; do not create an alternate retrieval backend.

The model comparison may progress in parallel with Stage C only on non-overlapping work: documentation, endpoint/capability preflight, approved controller enrollment review, test-set curation, and adapter design. Actual model-to-PG tool trials require the restored DB to be available to the exact test process and the complete Stage C call path.

## 3. Candidate model families and verified API capabilities

The following are candidate routes, not claims that the current Google project/account has access or quota. Each exact route still needs a non-billable/read-only access preflight and verified central admission policy before inference.

| Candidate | Exact route / model ID | Capability confirmed in current Google documentation | Lab status |
|---|---|---|---|
| Gemini Flash-Lite | gemini-3.5-flash-lite | GenerateContent and Interactions APIs; streaming; function calling; 1,048,576-token context window and up to 65,536 output tokens | Primary Google candidate; verify project access and current quota/policy |
| Gemma 4 hosted MaaS | gemma-4-26b-a4b-it-maas | Managed Google model, global region; server-sent-event streaming; Gemma 4 26B A4B IT appears in Google's supported function-calling model list | Candidate; verify GCP project, endpoint, billing scope, and admission policy |
| OpenCode pool | Exact model IDs must come from the live OpenCode catalogue and runtime receipts | Existing OpenCode path; catalogue flags alone are not runtime/tool/JSON proof | Required baseline slice; FIOO remains NOT GRADUATED until runtime evidence |
| Gemini Live fallback | gemini-3.8-live (or another currently enabled conversational Live model after exact verification) | Function calling is supported; conversational Live response modality is AUDIO, with optional text transcription; session context compression is configurable | Separate optional arm; not a text-only replacement |

### Important Gemini Live correction

Do not configure conversational Gemini Live with response_modalities=["TEXT"]: current Google documentation says that this returns INVALID_ARGUMENT for gemini-3.8-live and gemini-live-2.5-flash-native-audio. Those conversational models use AUDIO output; input and output transcription can be enabled separately. Thus Live can only serve this text-centric workflow if the audio-output + transcription behavior is acceptable and is measured as a separate arm. It is not equivalent to the text GenerateContent/Interactions route.

The documented Live context-window compression range is configurable up to 128,000 tokens for both the trigger and target settings. This does not guarantee every model/account has a 128K usable context in every configuration. The remembered 64K ceiling should not be hard-coded. For a post-by-post workload, prefer one bounded session per post and close/release it after the result; do not depend on an undocumented "clear memory" operation. If sessions are reused, explicitly configure and measure sliding-window compression and test cross-post contamination.

Live is **not quota-free**. It has separate session/lease and token/rate limits. Never skip controller admission because it is Live, or transfer ordinary request quotas to Live.

### Exact access checks required

For every candidate record:
- exact provider, endpoint/API, model ID, project/account scope, and region;
- successful model-list/model-card lookup or an owner-approved availability receipt;
- enabled billing/access state, current per-project/model limits, and cost semantics;
- function-calling support for the exact route, structured argument/result compatibility, and stream support;
- whether the current RKB-comments consumer is enrolled in the canonical controller for that route.

Do not infer runtime availability from a documentation page, catalogue free=true, catalogue toolcall=true, a model alias, or an API key merely existing in .env.

## 4. Unified admission, quota, and API-key handling

### Mandatory controller boundary

All provider calls must pass through the existing canonical resource authority/SDK. Do not build a local limiter, key rotation loop, quota counter, fallback gateway, or new credential authority.

For ordinary Google model requests, use the existing ordinary request accounting path (the established reserve → mark_sent → provider → finalize lifecycle) under the canonical Google AI registry. For Gemini Live, use its separate binding-scoped Live lease lifecycle. These are distinct accounting modes within the same resource-control system, not permission to bypass it.

The shared ai-resource-control contract currently lists consumers such as KenigEvents and other applications; it does not yet prove that rkb-comments is an enrolled consumer. Before sending any provider request:
1. verify the exact RKB-comments consumer identity/binding with the controller owner;
2. verify that the exact model/provider/account scope and purpose/modality are enabled with current numeric admission limits and cost semantics;
3. verify the runtime has the pinned private SDK / approved trusted-host integration;
4. verify the actual acquired lease/admission is recorded and reconciled with provider result/usage.

The existing ai-resource-control workload-admission draft is not an installed production policy and is not an authorization to add a model route. In particular, do not invent or enroll a Gemma MaaS policy, another provider scope, or a Gemini Live limit from example numbers. Refresh current provider limits in the owner-approved Google AI Studio / Google Cloud project. Limits are project-scoped rather than multiplied by API-key aliases; rate and spend limits remain in force. Unknown/unavailable limits fail closed.

Never borrow another consumer's GOOGLE_API_KEY / GOOGLE_API_KEY2 / GOOGLE_API_KEY3 / GOOGLE_API_KEY4 assignment. Keys 5–6 are not a consumer fallback. The existence of credentials in DevCoveer or RunCoveer .env is a source-location fact, not authorization to send those raw values to Kaggle or to bypass the controller.

### Trusted secret transport

The private events-bot-new example kaggle/execute_gemma_key2_probe.py was inspected as a transport reference:
- it reads an env value without logging the secret;
- encrypts the payload with Fernet;
- creates two per-run private Kaggle datasets: a config + ciphertext dataset, and a separate Fernet-key dataset;
- attaches both datasets to the target kernel;
- calls delete for both in a finally block.

That sample is **not** the unified quota controller and does not prove that the RKB consumer is authorized. The two datasets are both mounted into the same kernel; separating them at rest is not a substitute for a controller-issued lease or a secure runtime trust boundary. The current helper also catches and logs cleanup failures without verifying deletion. Do not copy that cleanup weakness.

For RKB:
- prefer controller-issued, short-lived, run-bound credentials/envelopes delivered by the trusted host; the controller service key and control-plane secrets must never enter the notebook;
- never write raw provider keys into notebooks, notebook metadata, Git, logs, receipts, output artifacts, model prompts, or plaintext Dataset files;
- if an owner-approved design still requires ephemeral Kaggle Dataset transport, use unique private per-run slugs, encrypt the payload, keep the decryption material separate, bind both datasets to the exact run/kernel/version, and never enable keep-datasets;
- after the provider job is terminal, delete **every** temporary secret/config Dataset and perform an authenticated readback proving each slug is absent (or an authoritative not-found result). Record slug identifiers, delete result, readback time and final state, but never key material;
- cleanup attempted but not verified = CLEANUP_UNKNOWN, not PASS. No next model run and no successful lab result until cleanup is reconciled. A delete error must remain visible and be retried only through exact idempotent reconciliation, not silently swallowed;
- preserve the existing Kaggle launch-intent/run identity discipline; never duplicate an uncertain kernel push.

The owner may inspect the existing .env locations through the protected host environment, but must not print or copy the raw values into tool output. No secret access is needed for the preflight/documentation phase.

### Confirmed CLI retrieval implementation: lexical + BGE dense (27 December 2026 source review)

The PG Stage C candidate at the separate RKB worktree `/home/dev/projects/mira-rkb-local-binding-20261206`, branch `chatgpt/rkb-pg-opencode-stage-c-20261227`, HEAD `b2fad8dc0ae90043463631a7a281c2c9ddb9a73e`, contains the following **untracked/uncommitted** wrapper files. They are source-review evidence only, not a merged release or accepted live tool path:

- `scripts/production/rkb_pg_search_cli.py` — SHA-256 `64e0e4147a201dc4af178c1e6b5c834b2d71f1bd6355b8239fa17b428d3149fe`.
- `.opencode/tools/rkb_search.ts` — SHA-256 `c11a914bfe999175bb3d6a03ffe1800f431053a988de694af5deee273954b972`.
- Existing search implementation `src/regional_knowledge/kaggle_search.py` — SHA-256 `d713a6d9ac7315882c3a85ffa81bab344b6422b75bc3b4ce3743bf664ca7da58`.
- Existing immutable PG search migration `sql/kaggle/001_search.sql` — SHA-256 `f51faff7d728f57ab4ae915d990175f0fceb3f368a0e974f13f81e19ec8a7a8e`.

The CLI delegates to the existing `kaggle_search.fused_search`; it does not implement a second search engine. That function executes **both independent retrieval branches** in the same read-only repeatable-read transaction:

1. **Lexical / PostgreSQL FTS:** `rkb_v4.lexical_candidates` (or its scoped variant) uses `websearch_to_tsquery` over Russian, German and simple configurations, stored generated `tsvector` and a GIN index.
2. **Dense semantic / BGE-M3:** the query is encoded by the existing pinned `BAAI/bge-m3` worker, exact revision `5617a9f61b028005a4858fdac845db406aefb181`, 1024-dimensional FP32 CLS embedding with L2 normalization. The database executes cosine-distance retrieval through pgvector `<=>` and the existing HNSW index.
3. **Fusion and hydration:** lexical and dense candidate ranks are combined with Reciprocal Rank Fusion (RRF, constant 60); the selected passages are hydrated with the actual body, bibliography and provenance. The two retrieval branches are not alternatives: both contribute to the fused result.

The current Stage C **prototype** wrapper sets a candidate budget of 100 and `top_k=3`, then serializes at most three hydrated passages with passage ID, source ID, revision, locator, body, bibliography and available source provenance. The OpenCode tool invokes this CLI and binds the response to OpenCode session/message IDs and a unique invocation ID. SQL trace receipts retain statement text/hash and parameter hash without storing the query parameter value.

**These values are not production defaults.** The `top_k=3`, candidate budget 100 and three-passage serialization are a minimal first integration probe. They are not an endorsed quality/recall setting, not a desired ceiling, and not an acceptance target. The current search implementation accepts `top_k` up to 10 and candidate budget up to 200; those are current implementation bounds, not evidence that 10/200 is sufficient. The lab must measure the effect of at least `top_k=3,5,10` and candidate budgets `100,200` on the same adjudicated cases. If relevant material is still missed, the result is a retrieval/implementation limitation to investigate and widen—not a reason to lower the quality expectation or call the post unsupported.

**Scope and limitations:** this confirms the user-requested lexical + BGE semantic retrieval path. It does not yet prove the complete feature surface of the remote MCP RKB (for example, separate entity/alias-resolution tools or every remote query/filter mode). The current CLI exposes one text query and an optional exact source-ID scope (1–32 IDs). The prototype returns at most three passages per call. Existing `fused_search` deliberately reports `result.incomplete=true` with `bounded_ann_recall_unverified` for unscoped ANN search, or `bounded_candidate_fusion_unverified` for scoped fusion; neither is full-corpus recall proof. A bounded candidate list must never be treated as exhaustive. Models should iterate materially different queries, and the evaluation must distinguish a retrieval miss from a model reasoning miss.

Existing Stage C contributor handoff reports the focused CLI/scope tests as **20 passed, 1 skipped** (the skipped test requires an explicitly guarded disposable/live PG fixture). This is test evidence, not actual OpenCode-originated tool invocation or live PostgreSQL retrieval acceptance. Stage C remains NOT ACCEPTED until a same-run, same-turn receipt demonstrates actual lexical and dense SQL, BGE query encoding, passage/source IDs and the returned model tool result.

## 5. Iterative RKB tool-use contract

The model receives the post and a small set of typed read-only RKB tools. Python/Kaggle executes each tool call by invoking the existing RKB CLI. The model never receives SQL access, shell access, a database password, or permission to write to PG.

Expose only the minimal functions supported by the existing CLI. Suggested logical contract (adapt names and JSON schemas to the exact current CLI; do not create parallel operations):

- rkb_search_passages(query, source_ids?, top_k?): bounded hybrid retrieval; return only hydrated excerpts plus exact provenance and retrieval status.
- rkb_get_passage(passage_id): fetch one already-authorized passage by ID.
- rkb_search_by_entity(name, entity_type?, region?, period?): resolve names, aliases, institutions and historical spellings using the existing entity/search CLI path if present.
- rkb_get_document_metadata(document_id): retrieve only metadata already exposed by the read-only CLI.

A full tool loop:
1. Model analyses the post: topic, named entities, aliases, place, time period, claims and likely historical anchors.
2. Model chooses one or more focused RKB tool calls.
3. Trusted Python calls the exact RKB CLI; CLI executes read-only search in the restored PostgreSQL snapshot.
4. Return a bounded result set (normally no more than five passages per call), each with passage/source/document IDs, page/locator, excerpt, rank/score and explicit truncation/recall status.
5. Model judges the evidence, identifies gaps, and if useful formulates a materially different query (alias, entity, place, period, broader/narrower phrase).
6. Repeat until supported evidence is sufficient, queries cease adding useful evidence, or the per-post call/time budget is reached.
7. Model returns a structured conclusion with claims mapped to exact passage IDs, or a qualified no-match/incomplete result.

Initial *controlled-comparison* budget: at most **5 tool calls per post** and at most **5 hydrated passages per call**, with a bounded total deadline and output-token allowance set by the owner after controller policy is verified. This is solely an experimental cost-control point, not a production ceiling or a preferred retrieval depth. Run a budget-sensitivity comparison (for example 1/3/5 calls and several passage depths); if useful evidence is still arriving at the cap, extend the lab or mark that case incomplete rather than treating the cap as a successful stop. Production call budgets, candidate counts, passage depth, pagination and stopping criteria require a separate recall/coverage decision and must not inherit these values.

Record each model turn, exact function name/arguments, tool result digest, passage IDs, and whether the next iteration changed the search meaningfully.

Never collapse these outcomes:
- supported: a real returned passage directly supports the relevant post subject/claim;
- context_only: related historical context, but no direct support for the post's specific point;
- incidental_or_unrelated: lexical overlap without subject relevance;
- not_found_in_checked_queries: the bounded successful search completed but these queries found no suitable material; not proof that the corpus contains none;
- partial_or_unavailable: tool failure, timeout, incomplete retrieval, missing PG, or failed admission; never represent this as not-found.

A claim of support requires a real returned passage ID. Preserve source IDs and locators through the entire model loop. Search success and social suitability are separate decisions; the existing social-fit and UR-025 gates remain unchanged.

## 6. Comparative experiment design

### Frozen evaluation set

Start from the existing v18 gold-set examples and add a compact stratified set of approximately 30 posts. Freeze post text/IDs, gold labels, source snapshot/generation/sequence, source document revisions, and the tool schema before the first comparison. Include examples across:
- direct same-subject support;
- contextual-only material;
- aliases, transliteration, historical spelling and entity disambiguation;
- ambiguous or multiple-entity posts;
- genuine no-match cases;
- incidental lexical overlap / unrelated material.

Gold labels must be checked against actual source passages and provenance, not inferred from prior model answers. Keep a small holdout not shown in prompts or tuning. All candidates see identical post text, PG snapshot, tool schema, system instructions, call limit, result limit and stop criteria.

### Candidate allocation

Every round must include:
- Gemini 3.5 Flash-Lite;
- Gemma 4 26B A4B IT MaaS, only if its separate endpoint/admission policy is verified;
- the OpenCode baseline, on the same paired posts where eligible, plus a predeclared slice of each round (target at least 20% when the verified free pool and available capacity permit; otherwise record the actual slice and reason);
- Gemini Live only as a separate AUDIO + transcription arm, if explicitly enabled and admitted by its own Live lease.

For OpenCode, use only exact runtime-verified, text-capable, function/tool-compatible, schema-compatible candidates whose actual route is eligible under the existing strict cost policy. A free=true or toolcall=true catalogue bit alone is not enough. FIOO remains NOT GRADUATED until a real ordinary workload provides runtime receipts. Do not make paid calls as an implicit fallback.

Randomize model order within each round where practical. Run the same paired post subset through every candidate to preserve comparability. If quotas prevent equal-size runs, report the unmatched denominator; never compare rates without sample counts.

### Measures

Record per model × exact model version × task:
- direct-support precision and recall on the frozen gold set;
- contextual-only vs direct-support classification accuracy;
- source/document/page attribution accuracy and passage-ID validity;
- unsupported-claim / fabricated-citation count (target: zero);
- tool argument/schema validity and tool execution success;
- useful search iterations, repeated/redundant queries, calls per post and stop correctness;
- post-level outcome and confusion matrix;
- input/output tokens, estimated/actual cost, admission result and quota/429 failures;
- end-to-end latency and model-only latency (p50/p95), total tool/SQL latency, timeout rate;
- provider/model runtime, SDK/API versions, generation settings and tool-schema digest;
- secret Dataset cleanup state with successful deletion readback;
- exact PG source snapshot and restore/runtime receipts.

There is **no requirement to select one universal winner**. The output may be a qualified multi-model operating portfolio: one model for strong entity/history reasoning, another for fast low-cost routine triage, a third as overflow when a genuinely independent quota scope has capacity, and OpenCode as a retained tool-compatible baseline. A model may qualify for one task class and fail another. A model with the highest standalone score is not automatically the best system-wide choice.

First apply hard quality gates: evidence correctness, provenance validity, no fabricated passage references, safe tool/JSON execution, and calibrated abstention. Then compare each qualifying model by task class for precision/recall, latency, request cost and operational constraints. Recommend a portfolio and routing rules, or NO_WINNER / NO_QUALIFIED_PORTFOLIO if evidence is insufficient. Include the strongest counterexample and the strongest dissent/runner-up argument for each material routing decision.

### Multi-model capacity and quota portfolio

- Treat every exact provider/model/account-scope route as its own measured candidate. Build a capacity table from real controller/provider evidence: allowed consumer, account scope, model ID, RPM/TPM/RPD or session limits, cost/billing semantics, concurrency, observed throttling and shared parent limits.
- Different model names or API-key aliases do **not** necessarily imply independent quota. Quotas may be project-, account-, provider-family- or shared-scope-bound. Count a second model as extra capacity only when the canonical controller/provider evidence proves the quota scope is independent. A shared scope uses the most restrictive applicable limit; never sum overlapping ceilings.
- Once routes are proven independent, distribute **different logical posts/tasks** across their admitted capacity, and route by measured task suitability and current admission availability. This can increase aggregate throughput without requiring one model to handle everything. Keep concurrency and cost bounded by the existing canonical controller.
- Prefer one model call per logical task. Do not fan out every post to all models merely to exploit quota, and do not send duplicate paid requests after timeout/unknown outcomes. A definitive pre-send admission denial may be routed to another separately admitted scope only when the controller returns an unambiguous no-provider-transmission outcome and the same logical request remains idempotently tracked. An unknown acquire/send/provider result is reconciliation-only, not an automatic fallback trigger.
- Model assignment can be task-class aware: for example, routine high-volume posts can use a fast high-throughput qualified route; ambiguous history/entity cases can use the stronger qualified route; an independent provider scope can absorb overflow; OpenCode remains a baseline and/or a production route where its custom-tool compatibility is proven.
- Report both **quality per model/task** and **system throughput**: completed logical posts/hour, useful tool calls per post, accepted/denied/unknown admissions, provider errors, aggregate and per-scope RPM/TPM, p50/p95 latency, cost and unprocessed backlog. Aggregate throughput is limited by the sum of truly independent scopes and any shared parent/controller ceilings—not by the number of aliases or model labels.
- Rebalance only from current controller receipts and verified remaining capacity, never from guessed quota. Respect each provider's terms and data-use conditions; a free tier with materially different data handling is not automatically an acceptable production route.

### OpenCode contribution

OpenCode is not being removed or replaced. FIOO keeps its own strict-pool/runtime eligibility work; the Lab Result Owner integrates its receipts into the same result matrix. Each round should preserve a comparable OpenCode portion. When OpenCode is unavailable due to verified quota exhaustion, mark that item unavailable/partial and preserve the denominator; do not label it a negative retrieval result.

## 7. Execution stages and gates

| Stage | Work | Pass condition |
|---|---|---|
| A. Preflight (now) | Verify API docs, exact model endpoints, project/account scope, controller enrollment/policy, SDK/runtime compatibility, no-secret logging, secure transfer plan; freeze gold set and prompt/tool schemas | Candidate has a verified route, or a precise BLOCKED reason; no unmetered request |
| B. PG restore/runtime | Existing v12 receipt set | **PASSED** for backup verification, PG17.11/pgvector 0.8.4 startup, read-only rkb query, clean stop |
| C. Native tool path | OpenCode itself invokes the declared local RKB tool; real CLI → SQL → passage/source IDs → same model turn | One attributable end-to-end receipt with exact post, run, tool call, PG generation, passage and source IDs |
| D. Model tournament | Paired candidate runs including OpenCode; all tool calls iterative; capture metrics and cleanup receipts | Comparable sample counts and complete evidence for each route |
| E. Lab decision | Error analysis, retrieval-quality sweeps, holdout, per-task model quality and verified independent quota scopes | Evidence-backed candidate portfolio; every cap hit and retrieval miss remains visible |
| F. Production-quality gate | Remote-RKB parity, recall/coverage thresholds, full failure-state behavior, production resource envelope | Separate owner-approved production acceptance record; no inheritance from lab settings |
| G. Production proposal | Recommend a bounded integration only after independent review | No production routing or schedule change without the existing owner decision/release gates |

Because Stage B is passed but PostgreSQL stopped cleanly at the end of the validation run, each trial must show how it obtains the exact restored rkb database: either the same controlled run keeps PG ready for the model loop, or a new exact-version-qualified restore/start stage is part of that trial. Do not assume Kaggle state remains live between runs. Reconcile any active/unknown kernel before retrying it.

## 8. Production quality firewall — no lab-default inheritance

This section is a release blocker, not optional advice.

1. **Separate retrieval quality from model quality.** Before comparing model reasoning, establish what the retrieval layer can find. A model cannot cite or reason over a relevant source that the retrieval layer never returned. Every model score must therefore be accompanied by retrieval recall/coverage for the same query and candidate set. Do not attribute a retrieval omission to the model.
2. **Compare against the real remote RKB baseline.** On the same frozen, adjudicated queries and the same corpus snapshot, record remote MCP RKB relevant passage/source IDs and the local CLI's lexical, BGE dense and fused result sets. Run lexical-only and dense-only ablations for diagnosis, then fused retrieval. Measure overlap and missing relevant sources. A change in the local CLI is not production-equivalent merely because both branches execute.
3. **Measure retrieval breadth, not just tool correctness.** Report Recall@K, Precision@K, MRR/nDCG where labels support them, source/document/page coverage, multilingual and alias/entity slices, long-tail relevant sources, genuine no-match cases, and the share of cases marked incomplete. Report exact denominators and confidence/uncertainty; a 30-post pilot is exploratory, not proof of acceptable production recall.
4. **Sweep, do not canonize, prototype settings.** At minimum compare prototype `top_k=3,5,10` and candidate budgets `100,200`, multiple tool-iteration budgets and passage-depth settings. If quality is still rising at the current maximum, record that the tested implementation ceiling is insufficient and propose the smallest tested expansion. Do not select the smallest/cheapest setting simply because it passed a smoke test.
5. **No production inheritance.** The following values are explicitly prohibited from becoming production defaults by copy/paste or omission: candidate budget 100; top_k 3; three returned passages; five calls/post; five passages/call; 30-post gold-set size; current model ordering; any lab timeout or output limit. A production proposal must state new values (or why a value is unset/unbounded), cite the quality/capacity evidence for each, and explain what happens when the budget is exhausted.
6. **Production no-match requires completed search.** If the configured production breadth/iterations/deadline is exhausted, a required retrieval branch fails, the ANN recall status is unverified, or the tool returns a truncated/incomplete response, the result is `partial/incomplete`, not `not_found` and not "no RKB material". Keep these result states distinct in metrics and downstream triage.
7. **Independent production acceptance.** Before any merge, deploy or routing change, publish a separate acceptance record with: the approved corpus/generation; remote-RKB comparison; predeclared owner-approved quality thresholds; per-slice retrieval and final-decision metrics; failure/timeout behavior; production resource/cost envelope; exact configuration; and a named decision accepting any remaining quality trade-offs. Lab success does not authorize promotion.
8. **No quiet degradation.** Preserve retrieval depth, number of queries/iterations, branch-level hit counts and incomplete flags in production telemetry. Alert/report when these fall below the accepted envelope. If quality is lower than the remote baseline or the accepted holdout threshold, block rollout or revert; do not silently reduce the search breadth to fit the model budget.

Quota optimization and retrieval quality are orthogonal. Multiple admitted models may improve request throughput, but they do not justify reducing the number of sources/passage candidates searched or weakening the evidence threshold. Choose task routing separately from retrieval breadth.

## Deferred future responsibility — Retrieval Quality Steward (NOT ACTIVE)

A separate retrieval-quality owner is expected to be useful after the native RKB CLI path is accepted. This is a **future role design only**: it is not activated, assigned, or a blocker for the current PG Stage C work.

**Mission:** improve the quality of material surfaced by RKB CLI for a given post/query. Own retrieval quality independently from the model's ability to reason over the passages it receives. The Model Lab Result Owner compares model/route portfolios; the future Retrieval Quality Steward owns the retrieval layer's query strategy, evidence coverage and regression quality.

**Activation prerequisites:**
- Stage C accepted with a real same-run OpenCode → local CLI → PostgreSQL → passage/source-ID round trip.
- A fixed corpus snapshot/generation and reproducible CLI version/config.
- An adjudicated query set with expected relevant passage/source IDs, including a held-out set not used for query tuning.
- A measured baseline (remote RKB where available; otherwise clearly labelled local baseline) and agreed precision/recall reporting.

**Responsibilities:**
1. Triage each miss/false positive before changing prompts: query wording or language; lexical analyzer/tokenization; BGE semantic retrieval; candidate truncation/ANN recall; RRF/ranking; entity/alias/transliteration handling; corpus/index/metadata coverage; or CLI/tool/runtime failure.
2. Tune the *sequence of CLI queries* and tool-use strategy: focused vs broader formulations, synonyms, historical spelling, aliases, transliteration, language variants, named entities, place/time qualifiers, and justified follow-up queries. Preserve the exact request, query variant, filter/scope, retrieved passage/source IDs and outcome for each iteration.
3. Improve precision **without silently sacrificing recall**. Measure Precision@K, Recall@K, MRR/nDCG where labels support them, relevant-source/document/page coverage, false-positive and missed-source rates, incomplete/truncation rate, and per-slice results (languages, aliases, entities, periods, places, long-tail cases). Report denominators and compare against the baseline.
4. Maintain a regression set and holdout discipline. Do not tune against the final holdout, redefine relevance labels to fit a model, or count a query cap / missing retrieval branch as a successful no-match.
5. Separate caller-side query improvements from retrieval-engine defects. If relevant material is absent due to candidate budget, ANN limitations, analyzer/index behavior, missing filter/entity capabilities or corpus coverage, file a source-backed implementation proposal instead of endlessly paraphrasing the query.
6. Report quality together with cost/latency and query/tool-call efficiency, but never trade away an agreed recall or evidence threshold solely to reduce calls or tokens.

**Authority boundary:** this role may run approved read-only retrieval evaluations and propose query/CLI changes. It does not unilaterally change production defaults, corpus contents, schema/indexes, search backend, model routing or quality thresholds. Any production setting change remains subject to the separate production-quality gate and owner-approved acceptance. Do not create a new queue, registry, controller or service for this role.

## 9. Safety, non-goals and reporting

- Read-only RKB and PG only. Production database writes = 0; VK posts/comments/replies = 0.
- No new public MCP server, retrieval backend, SQL endpoint, quota controller, secret store, queue, key pool, or scheduler.
- No merge, deployment, monitor scheduling change, UR-025 modification, or social-fit alteration is authorized by this lab charter.
- No raw API keys, controller service keys, encrypted payloads, Fernet keys, prompts containing credentials, or resumable Live handles in logs or Git.
- No API request before the model's exact controller policy and consumer binding are verified. No "Live is free of quota" assumption.
- A lost provider response or ambiguous acquire is UNKNOWN; reconcile the same request/lease, never issue a second paid request to guess.
- Every run closes its Live lease/session where applicable and proves cleanup of ephemeral secret datasets.
- Each [HEARTBEAT] reports concrete progress, exact receipt IDs, what is now known, and next action. Each [HANDOFF] records exact branch/head, work/run/kernel/version, receipts, remaining blockers, owner and next step. Do not invent job IDs.

The final deliverable is a short per-task model/route portfolio table plus system-throughput estimates and raw evidence references. A single-model winner is optional, not mandatory. A candidate is not "available", "free", "working", "independent capacity", or "best" unless the corresponding route, runtime, quota-scope, cost and quality claim has its own receipt.

## 10. External capability references checked 27 December 2026

- [Gemini 3.5 Flash-Lite model card](https://docs.cloud.google.com/gemini/platform/models/gemini/3-5-flash-lite): exact model ID, context/output limits, GenerateContent/Interactions APIs and function calling.
- [Google Cloud function calling guide](https://docs.cloud.google.com/gemini/platform/models/tools/function-calling): function calling is the model→application tool-call→tool-result→model loop; lists Gemini 3.5 Flash-Lite, Gemini 3.8 Live and Gemma 4 26B A4B IT as supported models; Gemini 3+ function-call argument streaming is supported.
- [Google managed Gemma models](https://docs.cloud.google.com/gemini/platform/models/maas/google): managed model ID gemma-4-26b-a4b-it-maas, global region and SSE streaming.
- [Gemini Live session/context documentation](https://docs.cloud.google.com/gemini/platform/models/live-api/start-manage-session): audio-only conversational response modality, optional transcription, and configurable sliding context window up to 128,000 tokens.
- [Gemini API rate limits](https://aistudio.google.com/docs/rate-limits): rate limits are project-scoped; RPM, TPM, RPD and spend limits apply, and current values must be checked for the exact project/model.

Prepared from current provider documentation and read-only repository/controller inspection. This document does not itself grant provider access, establish quota, create credentials, launch a model request, or accept Stage C.
