## CURRENT PLANNING CORRECTION — 2027-01-02 — FIOO-021 is the private Live SDK factory prerequisite

This changes only the technical dependency edge; it does not change the accepted product outcome or add a runtime/admission gate. Canonical main contains the RKB-owned GoogleAIClient and existing `_get_api_key()` / injected SecretsProvider boundary (FIOO-014), but does not contain a private Live SDK client factory or its focused regression. The planner therefore split that independently testable source outcome into **RKB-FIOO-021** (`inference.gemini-live.sdk-client-secret-boundary`): a private helper in `google_ai/client.py` plus one offline fake-backed test in `tests/test_google_ai_live_sdk_client.py`. The direction is **RKB-FIOO-015 depends on RKB-FIOO-021**. The executor must reuse the existing secret-provider path, return only the SDK-client object, and keep the raw key inside SDK construction. No new key route, cache, controller, quota, provider admission, dependency pin, Notebook edit or service is authorized. FIOO-021 is supporting source code only; FIOO-015 still owns the actual Main Live Interactions v1beta same-turn result and all existing runtime acceptance. Gemini Live remains outside the common Gemini/Gemma limits framework and bounded by the existing application post budget. The task registry and exact lifecycle/status remain only in `docs/operations/IMPLEMENTATION_TASKS.md`.

## CURRENT OWNER CORRECTION — 2027-01-02 — shared limits ALLOW/DENY is the sole Gemini/Gemma send gate

For standard Gemini and Google Gemma, the existing shared cross-project limits framework is the sole admission authority. This supersedes every lower/historical statement in this plan or its task packets that requires a separate zero-cost entitlement, free-tier, billing-project, alias/project mapping, price field, additional controller receipt, owner approval, or policy investigation after the framework response.

The normal RKB GoogleAIClient GenerateContent call owns exactly one ordinary reserve/admission → mark-sent → provider request → usage/finalize sequence. If that ordinary framework admission returns ALLOW (ReserveResult.ok=true, represented in the existing receipt/event stream as google_ai.reserve_ok), proceed with that exact request. If it returns DENY/LIMIT, do not send; preserve the controller's rejection and let the existing router handle only a definitive pre-send denial. Do not perform a second/manual preflight reservation, speculative probe, local cost check, alias rotation, direct-key path, or retry of an uncertain send.

The absence of a separate price, free_tier, billing_project, or zero_cost field in ReserveResult is not a blocker and must not be turned into another dependency. Do not infer price from a key alias or model name; use the shared framework's configured ALLOW/DENY decision as owner-directed policy. The no-paid-inference constraint remains in force through this existing authority. Source-code work, mock tests, caller wiring, and other no-send validation are allowed before a provider request; a real provider request occurs only as part of an ordinary value-bearing Main turn after ALLOW. Gemini Live remains explicitly outside this standard GenerateContent admission path.

---

## CURRENT OWNER CORRECTION — 2027-01-01 — Google caller reuse and owner-visible funnel metrics

Standard Gemini and Google Gemma use one parameterized RKB Google GenerateContent caller. Their model IDs and acceptance evidence remain separate, but the code path, native RKB handler, CLI and common limits/controller integration are shared. FIOO-010 owns the shared caller implementation and Gemini result; FIOO-011 consumes it for the Google Gemma model-specific result. When both cases are eligible, validate them in one changed Main revision/run; same-original pairing is laboratory-only under the preliminary stage in EXP-002. Do not create a separate "Google Gemma" implementation or a Kaggle run per model. The legacy FIOO-011 Problem Key is retained only for continuity.

The owner-visible full-funnel report is a required product-health output, not merely a raw JSON detail. RKB-METRIC-003 adds a per-run human-readable `pipeline-funnel.md` and machine-readable `pipeline-funnel.json` over the existing receipts/history, with community/profile source-roster deltas, crawler additions/promotions, wall acquisition, prefilter, per-model inference, RKB evidence, shortlist/pairs/drafts and publication stages. It must preserve denominators and distinguish zero, unavailable, not reached, not implemented and unknown. It adds no DB table, queue, dashboard service or controller. Final PROD-001 acceptance requires METRIC-003's owner-visible report in addition to METRIC-001/002 metric semantics.

## CURRENT OWNER CORRECTION — 2027-01-01 — Gemini Live is unlimited at provider layer; app workload remains bounded

This correction supersedes every lower paragraph that places Gemini Live under the common cross-project limits framework, asks for Live framework admission/reservation, or says that a Live provider quota/cost cap must be established before use.

- **Gemini Live 1 is unlimited for this product at the provider-admission layer.** It is outside the common cross-project limits framework used by Events Bot. Do not add a Live consumer/model to that framework, do not make a shared-framework reservation for Live, and do not require paid/free, alias→project, provider-quota, cost, or controller-eligibility evidence for a Live request. Preserve the final `interaction.completed.usage` receipt as ordinary usage telemetry/provenance, not as an admission gate.
- **The RKB application still has a finite workload.** Reuse the existing Main run envelope: select no more than 28 wall sources per normal cycle and process at most one post-level triage item per selected wall (new or pending/retry). That means at most 28 wall-post inference inputs per cycle before filtering; actual Live interactions are only for posts that survive the existing primary filter and are selected by the one-runner router. Do not expand this envelope or create a separate Live call quota/counter. The cap is on how many posts the product admits for work in a cycle, not on the number of Live tool calls inside one interaction. Separate crawler discovery is not part of the Live-post budget: the current Main code separately caps discovery at 4 relation pages and 20 discovered-source samples, which use `triage_source` for source inclusion/review/exclusion, not Live post screening. The executable Main configuration/metrics (`wall_source_batch_limit` ≤28; `posts_per_source_limit` =1) are authoritative. The Notebook's introductory Markdown still says 20 sources and is stale; do not use that prose as the runtime cap.
- **Existing recall-first deterministic prefilter is already an owned stage.** Its owner is FQO (see the existing stage map in RKB-PIPE-001). Preserve its current keep / safely-exclude / uncertain-pass-through semantics and immutable UR-025. Run it before inference selection. Do not create another filter task, change its thresholds, or transfer ownership. Safely excluded posts do not consume inference capacity; only eligible/pass-through posts enter the bounded one-runner path.
- **Shared framework scope:** the common cross-project limits framework applies to standard Gemini and Google Gemma. OpenCode retains its own existing availability/allowance behavior. Gemini Live is explicitly exempt. RKB-FIOO-019 integrates only standard Gemini/Gemma and must not be a prerequisite for FIOO-015.
- Production remains one selected backend per post. There is no fan-out and no infinite model loop across posts. One Live post uses one persistent Live interaction, which may make multiple result-dependent RKB CLI calls in that same session.


## CURRENT OWNER CORRECTION — 2027-01-01 — cover every eligible free OpenCode model and retain per-model evidence

OpenCode first means the current eligible free text/tool-call model pool, not one configured/default model repeatedly handling every post. FIOO-009 already contains the historic nine-candidate inventory, including Big Pickle; that inventory is a dated starting point, not a claim that every model remains currently eligible. RKB-FIOO-020 now owns refreshing the eligible pool, fair/least-covered allocation across distinct eligible posts and ordinary runs, and cumulative per-model usage/availability telemetry. Do not treat a Crux Alpha-only failure or a Big Pickle-only success as evidence about the entire pool.

Use the allowed ordinary product requests across eligible model identities. If the allowance is shared across models, distribute the permitted requests across the eligible candidates; after exhaustion, the next already-justified normal run must continue with the least-covered candidate rather than resetting to one default. Do not add a per-model quota or exceed the actual provider allowance. Track exact model ID/variant, task type, run, physical outcome, native tool-call/RKB result, latency and authoritative usage fields; preserve raw rows and cumulative per-model totals across runs using existing persistence.

Production remains exactly one selected backend/model per post. Model coverage/rotation is across distinct posts and normal runs, not same-post fan-out, retry after a valid answer or quality cascade. FIOO-020 is required for final OpenCode pool coverage/routing acceptance, but does not block initial independent caller qualification or the first real POST→COMMENT-DRAFT pair when another already-qualified runner is available. RKB-EXP-002/FQO must report quality by exact OpenCode model ID/variant with explicit denominators and UNKNOWNs, rather than one aggregate OpenCode quality score.

## CURRENT OWNER CLARIFICATION — 2027-01-01 — lab fan-out, single-runner production, Live multi-tool session

This clarification supersedes earlier wording below that implies all four inference callers must screen every operational post, or that Gemini Live performs only one RKB search per post. The current provider-admission exemption and application post-budget rules are defined in the preceding 2027-01-01 owner correction.

**Two modes, deliberately different:**

- **Laboratory mode:** for the same SHA-pinned original, OpenCode, standard Gemini GenerateContent, Google Gemma GenerateContent and Gemini Live each run independently. Compare all four; one caller's review, abstention, error or UNAVAILABLE does not gate another. This is the purpose of the paired four-caller experiment (EXP-002), not the operational production topology.
- **Production mode:** one selected inference backend processes a given post. There is no four-way fan-out and no quality cascade. Across the stream, different posts may use different backends as quotas and availability change. A selected backend returns the screening decision and, when positive evidence supports a useful supplement, the optional comment draft for that same post. The pair records the actual backend/model and its invocation provenance.

**Initial provider priority:**
1. OpenCode first; consume its existing free allowance while the ordinary runtime/controller says it is available.
2. Gemini Live next; it is the high-priority fallback and preferred multi-step research path, with no provider quota gate. The existing app post budget and FQO filter bound how many posts are sent to it.
3. Standard Gemini and Google Gemma are the secondary reserve tier. Their relative order is not a measured conclusion yet; use a deterministic provisional tie-break only until EXP-002 supplies comparative evidence. The proposed standard-Gemini ceiling is 100 actual provider generation requests per Main run (not 100 posts); every actual generation/follow-up/retry counts. Keep this optional ceiling separate from Live's app-side post budget; do not infer a Live provider cap or add local counters. Any stricter standard Gemini/Gemma shared-framework decision wins.

**Fallback safety:** move to the next backend only when the existing controller or provider gives a definitive pre-send denial/unavailability, or a terminal failure whose usage/lease outcome is known and accounted. If a request may have been accepted or billed and its outcome is uncertain, do not send a second provider request until the existing ledger resolves it. A valid review, negative decision or abstention is a terminal result for that post, not a reason to ask another model for a more positive answer. Preserve the original and the failed/admission-denied attempt evidence. Do not retry around controller policy or use direct keys.

**Observed Main /57 quota implication:** the run recorded 32 attempts (20 `inference_ok`, 10 `provider_free_limit` = one source + nine RKB-evidence, and two source-level `provider_rate_limit`). Both post-level screening generations actually sent returned `inference_ok`; after source/RKB-evidence work exhausted the OpenCode free-text pool, 26 subsequent posts were `triage_error/provider_free_limit`. No Gemini, Gemma or Live generation occurred. These 26 records are not 26 billable failures or model-backed negatives. They are evidence for the existing RKB-INFER-001 routing task. A definitive pre-send denial of the **first screening generation** may route that original to another admitted backend; once a valid screening generation has returned for a post, a later RKB-evidence/draft denial must not trigger a second provider for the same post. Record that substep as unavailable/abstention, then route the next eligible post using the shared controller's current state. Reconcile uncertain accepted/billed calls first. UR-025 is unchanged.

**Gemini Live is one persistent interaction per post, not one tool call.** OpenCode, standard Gemini GenerateContent and Google Gemma retain their existing bounded one-shot caller/tool contracts; do not extend them into repeated research loops. For Live, send the original text once, keep one Live Interactions v1beta WebSocket/session attached, execute each model-originated rkb_search call through the existing shared CLI, and return a function_result correlated to that exact Live call_id. The model may request further searches based on earlier results; every CLI call has its own invocation UUID, and all results remain available for final evidence validation. For dependent searches, use and test the protocol's blocking/sequential tool behavior where the selected model/SDK supports it; asynchronous calls must not let the model act as though a result has already arrived. Continue listening on the same session until the final structured answer and the protocol's terminal sequence. Do not create a new Live session per tool call, resend the post, or complete/detach on an intermediate event. Complete once after the final model output with no pending tool call, then receive interaction.completed and preserve the provider-reported usage receipt as telemetry. Verify the Live Interactions SDK/event contract before Main deployment; no shared-framework admission is used for Live.

**Simplicity and storage:** reuse the four existing caller adapters, the existing shared limits framework for standard Gemini/Gemma only, one Main kernel, the one shared RKB CLI and existing audit/outbox/checkpoint/pair persistence. Persist provider/model attribution, Gemini/Gemma admission outcomes, Live interaction/tool IDs where applicable, each CLI invocation, RKB evidence and Live usage telemetry on existing records. No new queue, worker, daemon, session registry, DB table, second controller, key-rotation scheme, second CLI, local quota counter or cross-kernel transport.

**Debugging and acceptance:** locally test the Live event sequence and repeated dependent CLI calls with a mock Live session and a fake child speaking the existing CLI JSONL contract before any provider send. Then test the same handler in Main under the application's existing per-cycle post budget and FQO-owned prefilter; no common-framework reservation is used for Live. Separately test standard Gemini/Gemma through the shared limits framework. EXP-002 compares all four independent callers on the same benchmark; this laboratory fan-out is separate from production routing and does not block the first live draft pairs. DRAFT-003 reviews real POST→COMMENT-DRAFT pairs across several cycles; each pair identifies the production backend used. VK writes remain zero until one-time pipeline acceptance and go-live.

**Dependency path, with the input gate split:** SCREEN-002 v52 already supplies a usable seed of 20 complete source-native originals (20/28, exact full-body hash continuity from v50); one of these is sufficient for each independent caller's initial qualification and the first real selected-runner screening/draft-pair path. Use that seed for MAIN-010 / FIOO-010 / FIOO-011 / FIOO-015. Do **not** make those initial caller tests or first pairs wait for SCREEN-002's remaining eight textless rows or protected SQLite byte/integrity readback. Keep that remaining SCREEN-002 work as a parallel G5/final source-quality requirement; SCREEN-002 remains BLOCKED until its own acceptance is met.

Independent caller qualification → FIOO-015 Live SDK/caller discriminator → FIOO-018 local multi-tool Live regression → FIOO-015 Main Live same-turn proof under the existing app post budget (no common-framework admission). In parallel, FIOO-019 integrates the shared limits framework for standard Gemini/Gemma, consumed by FIOO-010/011. Once the callers are accepted, RKB-INFER-001 selects one backend per eligible post → SCREEN-001 persists positive evidence-backed results → LIVE-001 supplies the same runner's optional draft → DRAFT-002 persists the pair → DRAFT-003 performs finite commissioning → VK-003 publishes only after one-time enablement. EXP-002 is the separate four-caller lab comparison and quality input; it informs Gemini/Gemma reserve-tier order and publication quality, but does not add a Live admission gate or block the first operational pairs.

---
# RKB Comments — product completion plan

## CURRENT OWNER CLARIFICATION — 2026-12-31 — one-time commissioning, then autonomous scheduled production

This directive supersedes any wording below that turns owner review into an indefinite per-pair approval workflow or treats every generated comment as requiring a human click.

**The product is an autonomous historical-post reading and comment-writing pipeline.** During commissioning only, the live POST→COMMENT-DRAFT pairs are shown to the owner to validate quality and debug the machine. The owner checks that comments are clear, well-written, specific, factually grounded, useful, and genuinely add historical context to each post. The team fixes demonstrated defects over several real monitoring iterations. This is a finite system-level acceptance phase, not permanent moderation.

After one explicit owner acceptance that the pipeline works successfully and one-time enablement of production mode, the product runs unattended on the existing schedule several times per day. Each run acquires fresh posts from the configured and expanding set of real public VK sources, screens them, queries the shared RKB evidence path, writes a useful grounded comment under each eligible post, and persists the resulting **POST→PUBLISHED COMMENT** pair. The report includes the actual VK comment ID and a verified direct clickable URL. The owner receives operational reports; the owner does not approve each post/comment or each run.

The 30–50-post EXP-004/003 sample and EXP-002 four-caller calibration are a separate screening benchmark and do not define or cap the operational pair corpus. The operational corpus is the continuously accumulating stream from the real crawler. Before the one-time go-live gate, VK writes remain zero. After enablement, unattended writes are permitted only under the accepted automated quality/grounding/idempotency/rate-limit policy. No reply generation is required.



## CURRENT OWNER DIRECTIVE — 2027-01-01 — four caller capabilities, single production runner

All four inference callers are required capabilities: OpenCode native tool, standard Gemini GenerateContent, Google Gemma GenerateContent and Gemini Live 1. Each must be independently qualified against the same source-native input and shared RKB CLI. **Sending one post to all four is laboratory-only (EXP-002).** The lab preserves per-caller review/abstention/unavailable/error and compares evidence fidelity, recall, quality, latency and accounted cost.

**Production selects exactly one inference backend per post.** Different posts may use different backends as quotas/availability change; do not fan out or run a model cascade seeking a more positive verdict. The selected backend handles that post's screening and optional supplemental comment draft, and the POST→COMMENT-DRAFT record names the actual provider/model. Initial priority: OpenCode while its existing free allowance is available → Gemini Live → standard Gemini/Gemma reserve tier. Gemini/Gemma relative order is provisional until EXP-002 measures it. The proposed standard-Gemini 100-actual-generation ceiling remains separate and subordinate to the shared framework's own policy. Gemini Live has no provider quota gate; its maximum post workload is bounded by the current application run envelope and the FQO-owned prefilter. Fallback only follows a definitive pre-send denial or terminal accounted unavailability. Valid review/negative/abstention is terminal. An ambiguous possibly billed send must be reconciled via the existing controller before another provider attempt.

Gemini Live is one persistent Live Interactions v1beta WebSocket interaction per selected post. Send the original text once; allow multiple result-dependent native RKB CLI tool calls in that same session; return each function_result to the matching Live call_id, with a unique CLI invocation UUID. Verify sequential/blocking semantics for dependent searches. Complete only after the final structured answer and no pending calls; then receive interaction.completed and preserve final usage telemetry. FIOO-018 owns the local multi-tool regression; FIOO-015 owns Main Live same-turn acceptance. Live is outside the common shared-limits framework. No new session per search, queue, worker, daemon, session registry, DB table, provider client, controller or transport.

During commissioning, the selected runner produces live POST→COMMENT-DRAFT pairs across several normal iterations; fix demonstrated quality/grounding/provenance defects and obtain one explicit pipeline-level acceptance. After one-time go-live, the existing scheduler publishes autonomously and reports actual VK comment IDs and verified clickable URLs. No per-pair approval. The separate 30–50-post EXP sample is a lab benchmark, not the live pair corpus. Before go-live VK writes=0; after enablement authorized unattended writes are expected. No reply generation.

## CURRENT OWNER CORRECTION — 2026-12-31 — RKB provider implementation boundary

RKB Comments is implemented in `onedayonemasterpiece/rkb-comment`; sibling applications are not implementation targets. `events-bot-new` contains a generic GoogleAIClient provider client and is a read-only technical reference only. FIOO-002/004/012 record work performed in that sibling application; their completion is not RKB code delivery, not proof that the client package is available in Kaggle Main, and not a dependency that may trigger further work in that repository. FIOO-003 defines the RKB-native Gemini/Gemma handler contract. RKB-FIOO-013 has delivered the exact handler and focused test blobs to canonical `rkb-comment/main` through PR #13 (merge commit `38ec0bbd197aadef23064028075f8a27e6a91350`); PR #8 remains OPEN/DRAFT/UNMERGED and is not the accepted mainline delivery. RKB-FIOO-014 owns the missing RKB-native structured GoogleAIClient package source. FIOO-010/011 consume both accepted source deliveries, then independently prove exact package import/dependency delivery and live same-turn behavior in the RKB-owned Main runtime before any provider send. All RKB source, tests and PRs stay in `rkb-comment`. Preserve the existing common limits framework for standard Gemini/Gemma; Gemini Live remains outside it and is bounded by the application's existing post workload and prefilter.

## OWNER DIRECTIVE — 2026-12-31 — atomic product outcomes, one task registry, continuous integration

RKB-INT-001 has been retired as an active task. Its broad outcome is **not** an umbrella status or release gate. Reuse-first outcomes now separate the remaining work: MAIN-009 ports the already accepted PG-001/006/008 Dataset→read-only PostgreSQL→persistent shared CLI component into the Main Notebook; MAIN-010 uses the already accepted MAIN-004 OpenCode adapter and MAIN-008 attribution support for the remaining ordinary same-turn Main caller proof; FIOO-010 and FIOO-011 independently verify standard Gemini and Google Gemma in Main, consuming the FIOO-003 handler contract, FIOO-013's accepted handler source-mainline delivery, FIOO-014's RKB-owned structured provider-client package and FIOO-019's common limits integration. FIOO-015 separately proves Gemini Live, which is exempt from that framework. FIOO-002/004 provider-client code in `events-bot-new` remains read-only reference, not a delivery dependency. EXP-004 → EXP-003 → EXP-005 produce, validate and label the separate 30–50-post benchmark; EXP-002 calibrates the independent callers against that benchmark. SCREEN-002 recovers monitor-captured originals from existing audit/outbox/checkpoint state and exposes a common input contract usable by all four lab callers; production dispatches each original to one backend through RKB-INFER-001; SCREEN-001 promotes only positive selected-runner posts with useful RKB evidence; LIVE-001/DRAFT-002 and PROD-001 deliver the real comment-pair stream and repeatable autonomous product. FIOO-005 is a read-only topology investigation independent of Main Notebook writing. Existing MAIN-008 and FIOO-009 remain separate bounded tasks.

This plan is the product outcome/architecture/acceptance contract only. **All active task IDs, Problem Keys, statuses, owners, dependencies, task selection and next actions are held in one place only:** `docs/operations/IMPLEMENTATION_TASKS.md` on default `main`. Do not use the historical decomposition snapshot or this plan as a parallel task register. Task packets define their own deliverables and evidence; the registry links them.

`main` is the canonical continuously integrated product baseline. Every independently useful slice that passes its focused tests and is integration-ready must be merged into `main` during the same work window or immediately after its exact blocker clears; do not hold complete, tested work in long-lived branches, PRs or handoffs while waiting for unrelated tasks. Never merge incomplete or untested work. After each merge, verify the merge commit and run relevant tests against the merged `main`; next work starts from the latest `main`. A branch-local PASS is not delivery. This is continuous integration, not permission to merge a broken candidate.

The latest observed Main `/43` and `/44` still resolve to one inner run, not two. That run opened Dataset/PostgreSQL read-only but made zero monitor-native RKB calls and produced zero candidates. No full caller acceptance or two-cycle product acceptance is claimed by this decomposition. Do not start a no-op Main run, use provider probes, or touch protected handoffs merely to change a task status.

---

**Updated:** 2026-12-31 — owner scope correction, value-bearing delivery and FQO lifecycle reconciliation. Canonical repository: `onedayonemasterpiece/rkb-comment`, default branch `main`. This is a static product/dependency plan, not a scheduler, queue, lease, role registry or service.

## HISTORICAL LIFECYCLE NOTE — 2026-12-31T02:45Z — superseded by owner directive above

RKB-EXP-003 is DRAFT: the 30–50-post corpus is a product output from EXP-004, which has its own exclusive Main Notebook writer slot and does not wait for an umbrella integration task or any model caller. The current corpus is 0/30–50, so validation is not READY yet. RKB-EXP-001 is DONE for its frozen protocol/measurement-method deliverable; corpus, gold labels and paired live calibration remain separate downstream work. Preserve the historical FQO sponsor evidence in the EXP-003 packet and Worklog.

## HISTORICAL OWNER DECISION — 2026-12-31T01:12Z — Main default; superseded task graph

Main kernel zigomaro/rkb-vk-comments-monitor / 154177798 remains the owner-directed default integration target because it owns the monitor/crawler and resumable SQLite/checkpoint/outbox state. PG Lab 155273942 remains a component/debug baseline only. No further owner target-selection vote is required.

The exact Main /43 ERROR and /44 COMPLETE outer versions resolve to one inner run `rkb-vk-monitor-20261231T003719Z`, not two cycles. Same-run Dataset/PostgreSQL read-only open passed (Dataset `zigomaro/rkb-pg-checkpoints`, PostgreSQL 17.11, read-only default true, TCP disabled, 83-row inventory, 1,739 extracted files / approximately 9.31 GB, zero DB/Dataset mutations). The standalone OpenCode test returned a passage in its harness but lacks authenticated model/tool-turn correlation; it is not ordinary monitor-turn acceptance. The monitor itself made zero RKB searches/native calls and produced zero candidates. Notebook SHA-to-original-provider-push correlation remains UNKNOWN.

The broad RKB-INT-001 parent has since been retired as SUPERSEDED. RKB-INT-002 is NO_CHANGE only for internal PG/shared-CLI repair. MAIN-009 is the bounded port of already-tested PG Lab data-plane components into Main; MAIN-010 is the separate OpenCode same-turn caller; FIOO-010 and FIOO-011 are separate standard Gemini and Google Gemma callers. FIOO-005 is their independent read-only topology investigation. The separate corpus path is EXP-004 → EXP-003 → EXP-005; EXP-002 then performs paired calibration. FIOO-009 remains ordinary-run provider availability evidence. This plan no longer defines a task register or second decomposition inventory; only `IMPLEMENTATION_TASKS.md` on default `main` carries active task state and selection.

## HISTORICAL PRODUCER-FIRST PROVIDER-EVIDENCE NOTE — 2026-12-30 — provider tasks since split

Main-specific controller eligibility, alias selection and usage/accounting evidence are product-generated by the ordinary standard Gemini and Google Gemma turns in RKB-FIOO-010 / RKB-FIOO-011. They are not owner-supplied inputs and do not require a separate readiness receipt, preflight reservation, credential inventory, `get_secret_pool()` call or PG-Lab output-read route. The existing GoogleAIClient uses the strict shared controller and reserves before secret retrieval, mark-sent and provider send; a successful `google_ai.reserve_ok` is the authoritative safe evidence for that request's selected alias/model, quota scope/buckets/limits and post-reservation usage, followed by redacted call/finalize/usage evidence. A strict initialization or reservation failure must fail closed before provider send.

Dependency interpretation: FIOO-001 supplies source/controller contract evidence; FIOO-005 independently qualifies the native handler/CLI same-process topology in Main; FIOO-003 defines the handler contract; FIOO-013 delivers that exact handler/test source to canonical RKB `main`; FIOO-014 delivers the RKB-owned structured provider-client package. FIOO-010 owns standard Gemini's live same-turn proof and FIOO-011 owns Google Gemma's separate live same-turn proof. They depend on FIOO-005, FIOO-003, FIOO-013, FIOO-014 and PG-001/006/008 component evidence. FIOO-014 is source delivery only: each runtime task must independently prove actual package import/version delivery in Main, strict zero-cost controller eligibility, and its own ordinary same-turn result. FIOO-001's Main-specific eligibility evidence is read from those ordinary turns and is not a separate pre-call gate; neither caller depends on an INT-001 parent acceptance. This does not relax controller policy, provider cost limits, source/runtime acceptance or safety.

---

---

## Final product result

For every normal monitoring cycle, the product produces a fresh, durable, machine-readable **registry of original VK posts that passed positive screening and are suitable for later comment composition**. Each record is independently traceable to exact native post identity, permalink, full original text, attachments/references, community and timestamps, capture provenance, screening decision/reason/model path, actual RKB document/book/passage/source IDs, printed-page locators, excerpts, uncertainty and incomplete/abstention semantics. Candidate records are idempotently persisted and survive subsequent cycles.

The product may also acquire and attach exact comments/nested replies to a candidate post, but **only after that parent post passed the positive screen and entered the candidate registry**. It preserves exact comment IDs, full text, parent/reply identity, timestamps, pagination and completeness/error metadata.

The positive registry is the screening output. On every normal monitoring cycle, the existing crawler/source-expansion flow acquires fresh posts from the configured and expanding set of real public VK communities/profiles. Each post is filtered, screened and checked against actual RKB evidence. A positive candidate is eligible for a draft only when the returned RKB material adds useful context; the operational real corpus is the resulting live stream of exact **original post → proposed supplemental comment** pairs. The list is durable, grows across cycles and is the artifact the owner reviews. This is not ChatGPT list-processing or reply drafting. After successful iterative owner review, the same pair registry is updated with actual published-comment IDs and links by the separately gated VK-003 phase.

The product requires four independently qualified inference callers: OpenCode native tool, standard Gemini GenerateContent, Google Gemma GenerateContent and Gemini Live 1 through Live Interactions v1beta. Their same-post independent comparison is laboratory-only (EXP-002). Production uses exactly one selected backend per original, chosen by RKB-INFER-001; it calls the shared provider-neutral RKB CLI and returns the decision plus optional draft. Standard Gemini and Google Gemma use the existing shared limits framework. Gemini Live is exempt from that framework and has no provider quota/admission gate; FIOO-015 proves its direct Live session and same-turn Main behavior, while RKB-INFER-001 bounds the number of posts routed to it.

## Architecture decision: one runtime; Main is the default integration target

The final product must converge the monitor/crawler, latest Dataset-backed read-only PostgreSQL, one shared RKB CLI and all required native model callers into **one cohesive Kaggle runtime**. The one-runtime topology is accepted. Under the current owner instruction, Main kernel 154177798 is the default integration target; this is a target-selection direction, not same-run runtime acceptance.

Two candidates have non-overlapping accepted evidence:
- Main kernel 154177798 owns the monitor/crawler and has five current monitor outputs. A fresh official CLI read on 2026-12-30 returned `KernelWorkerStatus.COMPLETE`; its output listing is the monitor bundle only.
- PG Lab kernel 155273942 proves the Dataset→read-only PostgreSQL→shared CLI→OpenCode path: PG-001 v23 Notebook SHA-256 `aee1ce994ecf04452e6ef58784ad8f116ed335fb8a0ab6b26c9a11c4a8e85128`, three RU/DE/EN queries and nine real passages. A fresh official CLI read on 2026-12-30 returned `KernelWorkerStatus.COMPLETE`; its output listing is the PG/CLI/OpenCode bundle only.

Neither status nor either output listing proves that one kernel already hosts both sets of components plus live Gemini/Gemma. Main is the default integration target because it owns the monitor; PG Lab is the strongest retrieval baseline. The target direction is explicit, but the integrated runtime remains unproven.

**Historical decision record:** RKB-PIPE-001 is DONE for architecture; RKB-INT-000 is DONE / INVESTIGATION / P0 for the source-backed Main-first target comparison. The former INT-001 parent and `/39` execution references below are historical only; INT-001 is now SUPERSEDED. Current Main caller outcomes and their status/dependencies are defined only by MAIN-009, FIOO-010 and FIOO-011 rows in `IMPLEMENTATION_TASKS.md`.

RKB-PIPE-002 is SUPERSEDED. No Main-to-PG-Lab transfer, cross-kernel bridge, second DB/CLI/controller, MCP/HTTP/socket service, kernel_sources code bundle, local Dataset copy, queue, daemon or service is required or permitted. PG Lab remains a temporary debug baseline; reconsider the production target only if fresh technical evidence proves Main infeasible, and choose the least-risk supported single-runtime alternative autonomously under the same product contract.


## Product acceptance gates

| Gate | Required evidence | Work |
|---|---|---|
| G0 — Value-bearing runtime delivery | Every real Kaggle run carries a functional integration/fix, a concrete instrumentation change, or a predeclared controlled experiment; accepted components are carried forward; affected stages are debugged; same-run outputs/checkpoints are independently read back | Existing NOTEBOOK_CODE / RUNTIME_DELIVERY tasks |
| G1 — Metric integrity | Stage counters reconcile to raw same-run evidence; logical/physical denominators and partial/missing semantics are validated; unresolved protected-checkpoint facts remain UNKNOWN | METRIC-001; METRIC-002 is NO_CHANGE on the accepted component evidence and reactivates only for a newly proven integrated-Main field-level defect |
| G2 — Effective operating settings | Existing operational parameters are compared under a named measured hypothesis, or evidence proves NO_CHANGE | TUNE-001 only when a real measured bottleneck warrants it |
| G3 — Main data-plane port | Reuse PG-001 v23 and exact PG-006/008 source/test evidence; place the same Dataset/read-only PostgreSQL/shared-CLI path in Main 154177798. Run the three already-proven RU/DE/EN queries in Main and read back actual passages/source/pages. Preserve the truthful partial-recall flag. | PG-001 + PG-006 + PG-008 → MAIN-009; no reimplementation of the accepted components |
| G4 — Four qualified inference callers | Independently qualify OpenCode, standard Gemini, Google Gemma and Gemini Live against the same input/CLI contract. The 20 complete source-native originals already recovered in SCREEN-002 v52 are sufficient to start one-input qualification for each caller; do not wait for the full 8-textless-row/SQLite closure. Only EXP-002 fans the same benchmark post out to all four. Their per-caller review/UNAVAILABLE remains auditable. Production routes one backend per post through RKB-INFER-001. Reuse MAIN-004/008; FIOO-003/013/014; FIOO-006/016/017/018. FIOO-010/011 prove Main same-turn results through the shared Gemini/Gemma limits framework; FIOO-015 proves Live Main same-turn behavior without that framework. | v52 originals → MAIN-010/FIOO-010/FIOO-011/FIOO-015; FIOO-018 proves the local Live multi-tool handler; full SCREEN-002 closure stays parallel; EXP-002 is lab-only. |
| G5 — Original acquisition and selected-runner screening | Every normal run polls the expanding public VK source set. Capture full original text/native identity/permalink/time/source provenance before filtering in existing SQLite/audit/outbox/checkpoint. The current v52 seed has 20/28 full original bodies; eight textless rows and SQLite independent byte/integrity/provenance remain unresolved under SCREEN-002. This full source-quality closure remains required for final G5/PROD acceptance but does not block initial caller qualification or the first real pairs from usable originals. Production's one selected caller handles each post; EXP-002 separately compares all four on benchmark originals. `candidate_count=0` never means `posts_seen=0`; retain per-attempt decision, useful RKB evidence, availability and provenance. | Main monitor/crawler → SCREEN-002 (20-input seed now; remaining 8/SQLite closure in parallel) → RKB-INFER-001 → SCREEN-001; lab comparison is EXP-002. |
| G6 — Selected-runner comment generation | The same selected backend for a post returns a grounded screening decision and, when RKB evidence adds useful context, one supplemental draft. When Live is selected, its one persistent interaction may make multiple RKB CLI calls before drafting. Persist exact POST→COMMENT-DRAFT pairs with provider/evidence receipts. | SCREEN-001 + RKB-INFER-001 → LIVE-001 → DRAFT-002; Live path uses FIOO-015/FIOO-018. |
| G7 — Finite pipeline commissioning | Across several real monitoring iterations, the owner evaluates clarity, writing quality, specificity, factual grounding, usefulness and complementarity. Fix demonstrated prompt/model/grounding/correlation/persistence defects. One explicit pipeline-level owner acceptance enables production mode; no per-pair approvals continue after go-live. | LIVE-001 + DRAFT-002 → DRAFT-003; this is a finite commissioning gate, not a permanent manual workflow. |
| G8 — Autonomous scheduled publication | After the one-time DRAFT-003 go-live gate, each eligible comment is automatically written under its exact post during normal scheduled runs. Store confirmed comment ID, verified clickable URL, timestamp, text hash and idempotent write receipt on the same pair record. | DRAFT-003 + EXP-002 quality gate + one-time owner enablement → VK-003. |
| G9 — Scheduled unattended operation and reporting | **Schedule configuration is currently UNKNOWN.** Qualify the selected platform's supported scheduling capability and current Main configuration; reuse an existing schedule or apply the smallest native schedule configuration for multiple source sweeps per day. Each cycle resumes from checkpoint, publishes eligible comments autonomously, and emits POST→PUBLISHED COMMENT links plus counts, abstentions, failures, latency and usage/cost. No custom queue/daemon/service and no owner approval per item/run. | VK-003 scheduler qualification/configuration + Main checkpoint → PROD-001. |
| G10 — Optional read-only comment-context extension | Only when separately enabled, positive registry rows may trigger authorized reads of existing comments/nested replies. This is not required for writing the pipeline's own supplemental comments. | VK-001 → VK-002; optional. |
| G11 — Repeatable autonomous product | At least two sequential normal Main cycles on the expanding source set; four independently accepted caller capabilities (four-way execution is lab-only); useful-evidence screening; single-selected-runner comment generation; one-time commissioning/go-live receipt; multiple scheduled runs per day; durable POST→PUBLISHED COMMENT reports with real clickable URLs; accurate metrics and no duplicate comments. | PROD-001 consumes RKB-INFER-001, SCREEN-001, LIVE-001, DRAFT-002/003, VK-003 and existing scheduler evidence. |



## Reverse plan from unattended production acceptance

Work backward from the only terminal result that counts as product completion:

1. **PROD-001 — repeatable autonomous product:** at least two normal Main cycles, several source sweeps per day, persistent/idempotent POST→PUBLISHED COMMENT pairs, correct metrics/uncertainty, one selected backend per post, actual VK comment IDs and verified clickable URLs. All earlier product gates must be accepted; before the one-time go-live, VK writes stay zero.
2. **VK-003 — autonomous publication and scheduler:** prove/reuse the native Main schedule (currently UNKNOWN), then publish only after DRAFT-003's one-time owner acceptance/enablement. Confirm actual comment ID, URL, idempotency and write receipt; no reply path.
3. **DRAFT-003 — finite commissioning:** inspect real POST→COMMENT-DRAFT pairs across several normal iterations; fix only demonstrated quality, grounding, provenance and persistence defects; obtain one explicit pipeline-level go-live acceptance, not per-pair approvals.
4. **DRAFT-002 + LIVE-001 — pair generation:** one selected provider for a post screens and, when RKB evidence helps, creates the supplemental draft in that same per-post path; persist one durable POST→COMMENT-DRAFT pair with exact provider/model, tool/CLI, passage/page and controller provenance.
5. **SCREEN-001 + INFER-001 — production selection and persistence:** establish safe single-runner routing and fallback first; persist only positive UR-025-compliant posts with useful real RKB evidence. `review`, negative, unavailable, incomplete and abstention remain auditable and never become positive by default.
6. **Independent caller capability gates:** MAIN-010 (OpenCode), FIOO-010 (standard Gemini), FIOO-011 (Google Gemma), and FIOO-015/FIOO-018 (Gemini Live) each qualify independently. One of the 20 complete v52 originals is enough to start each one-input acceptance. Keep the one Main Notebook writer serialized; Standard Gemini/Gemma sends use the existing framework's admission decision and their existing provider policies. Gemini Live is exempt from that framework; it is bounded only by the existing application post budget after the FQO-owned primary filters, with the final usage receipt retained for telemetry. A catalogue listing or mock test is not Main acceptance.
7. **Parallel data-quality and lab tracks:** SCREEN-002 must still resolve its eight textless rows and the protected SQLite byte/integrity/per-post-provenance contract for final G5/PROD acceptance; do not bypass `secret_path`. Independently, EXP-004 → EXP-003 → EXP-005 plus EXP-001/EXP-007 → EXP-002 builds/labels the 30–50-post benchmark and compares all four callers. This lab track informs quality and Gemini/Gemma ordering and gates publication, but does not block the first real operational caller results or draft pairs.

This split prevents an unrelated protected SQLite read from idling caller work while preserving full source integrity as a final product requirement. The live operational pair corpus is the crawler stream, not the fixed EXP benchmark sample.
## Product execution dependencies (conceptual; task state is registry-only)

```text
ALREADY ACCEPTED COMPONENTS — REUSE, DO NOT REBUILD
  PG-001: PG Lab v23: latest Dataset -> read-only PostgreSQL -> shared CLI;
          3 source-scoped RU/DE/EN queries -> 9 actual passages
  PG-006: shared CLI source + focused regression; 19 passed on accepted head
  PG-008: persistent CLI process + request-local stage timings; 20 passed
  MAIN-004: native OpenCode rkb_search adapter; same three source blobs
          passed PG Lab v25 native suite (2 passed / 0 skipped)
  MAIN-008: tool-turn attribution candidate; offline matcher regression passed
  FIOO-002 / 004: sibling-app structured GenerateContent + candidate Content reference; not RKB implementation until Main import/package path is proven;
          exact-head client suites 88 passed and 87 passed
  FIOO-003: bounded native Gemini/Gemma CLI handler contract; 5 mock tests passed
  These are component/source contracts, not same-process Main acceptance.
  The corresponding PRs were reported open/unmerged; recheck current heads and
  integrate tested sources into their owning main branches before port/use.

MAIN RUNTIME INTEGRATION
  PG-001 + PG-006 + PG-008
       -> MAIN-009: port exact accepted data plane into ONE Main Notebook;
          inspect and reuse existing /44 Dataset + read-only PG startup;
          add only absent CLI wiring; run the same 3 RU/DE/EN queries in Main
          -> 9 real passage responses (reference), source/page/provenance,
             invocation receipts, request-local stage timings
             Preserve result_incomplete=true / bounded_candidate_fusion_unverified.

  MAIN-009 + MAIN-004 + MAIN-008
       -> MAIN-010: one normal OpenCode native same-turn Main result;
          reuse existing adapter/attribution, prove only live callback/runtime
          and ordinary monitor-caller integration.

  MAIN-009 + FIOO-005 + FIOO-003 handler contract
       + FIOO-013 accepted handler source delivery
       + FIOO-014 RKB-owned structured provider-client package
       -> FIOO-010: one ordinary standard Gemini same-turn Main result
       -> FIOO-011: one separate ordinary Google Gemma same-turn Main result
  FIOO-002/004/012 in events-bot-new remain read-only source references only.
          each uses existing client/handler/controller and shared CLI;
          zero-cost guarded send only; no provider probes or paid inference.

LIVE AUTONOMOUS PRODUCT PATH — FRESH REAL SOURCES
  Supported Main/platform scheduler (configuration currently UNKNOWN; qualify/reuse
  or apply the smallest native schedule) triggers multiple source sweeps per day.
  Existing Main monitor/crawler + expanding source registry then acquires fresh
  originals, preserving source/page/wall/post identity.
       -> RKB-INFER-001: choose one admitted production backend for this post
       -> SCREEN-001: qualify/persist only useful evidence-backed results
          (four-way same-original fan-out exists only in EXP-002 lab mode)
       -> LIVE-001: the selected backend returns a clear, specific, grounded,
          useful supplemental historical comment or explicit abstention
          (when Live is selected, retain its one session across multiple CLI calls)
       -> DRAFT-002: persist commissioning POST -> COMMENT-DRAFT pairs
       -> DRAFT-003: finite multi-iteration owner validation of the pipeline
          (system-level quality acceptance, not per-pair approval)
       -> one-time owner acceptance + production-mode enablement
       -> VK-003: unattended scheduled comment publication under accepted
          quality/grounding/idempotency/rate-limit policy
       -> DRAFT-002/PROD-001 report POST -> PUBLISHED COMMENT pairs with
          actual comment IDs and verified clickable URLs
       -> continue scheduled source sweeps several times per day without
          waiting for owner approval of individual items or runs

PARALLEL SCREENING BENCHMARK — SEPARATE FROM THE OPERATIONAL PAIR STREAM
  EXP-004: bounded 30–50 real originals from ordinary monitor acquisition
       -> EXP-003: validate native identity, text, sequence and dispositions
       -> EXP-005: independent blind labels and adjudication
  EXP-001 + EXP-007: four-caller paired evaluation protocol
       -> EXP-002: compare all four screening callers on that benchmark sample
  This benchmark provides screening-quality evidence. It does not cap or
  block the live operational POST→COMMENT-DRAFT stream or scheduled operation.

OPTIONAL ONLY
  VK-001 -> VK-002: authorized read-only comment/thread context for positive posts;
                    separate from the product's own comment writes
  METRIC-002 / TUNE-001: only on newly demonstrated field-level defect / bottleneck```

The arrows above express only technical prerequisites between deliverables. They are not a second task index. The active status, owner, priority, task packet, exact dependency row and selection order for every task are held only in `IMPLEMENTATION_TASKS.md`. Independent caller and corpus tasks do not wait for an umbrella integration status. The Main Notebook is a shared write resource and must be serialized: one task-specific writer at a time, without converting serialization into a product dependency on another task's acceptance.

## Existing evidence and current limitations

- PG-001 is DONE for its scoped baseline: latest Dataset PostgreSQL was opened read-only in PG Lab kernel 155273942; three RU/DE/EN shared-CLI queries returned nine real passages. Bounded-candidate recall remains explicitly incomplete.
- SCREEN-002 v52 is a partial but usable input seed: 20/28 audit rows contain full source-native original text with body-hash continuity from v50; eight rows remain textless. The protected SQLite output could not be independently statted/hashed or integrity/row-provenance checked through the supported route (`secret_path`); do not bypass it. This is a separate final G5 quality gap, not a reason to delay one-input caller qualification from the 20 usable originals.
- Main /57 is terminal provider COMPLETE but the inner monitor run is PARTIAL. The 32-attempt ledger records 20 inference_ok, 10 provider_free_limit (one source + nine RKB evidence), and two provider_rate_limit; both post-screen generations that were sent succeeded, followed by 26 later post-stage triage_error/provider_free_limit after the OpenCode allowance was exhausted. No Gemini/Gemma/Live calls occurred. RKB-INFER-001 owns safe routing implications; no new error task or UR-025/filter change is warranted.
- Fresh official DevCoveer Kaggle CLI reads on 2026-12-30 used project `rkb-comment`, profile `zigomaro`, cwd `/home/dev/projects/rkb-comment`: Main 154177798 and PG Lab 155273942 both returned `KernelWorkerStatus.COMPLETE`. Main listed five monitor outputs dated 30-Dec 10:58 UTC; PG Lab listed thirteen PG/CLI/OpenCode outputs dated 29-Dec 18:48 UTC. These are separate component output sets, not co-location evidence.
- The current published Dataset still lists the exact PostgreSQL blob consumed by PG Lab v23: `pg-3eb13d3d20de2115a8c14f0034abea4d6a3ff592baaf6e7c1abb241bee0f6ada.blob`, 9,315,246,080 B. Dataset freshness is not the current integration blocker.
- Main's accepted v37 run had 20 RKB searches planned / 0 actual and ten `local_rkb_reader_not_bound` audit rows. Current monitor output and PG Lab output remain separate; no same-kernel integrated runtime is accepted.
- Main PR #12 and provider/CLI support PRs remain candidates where not merged/deployed. Supporting task DONE means scoped code/tests are accepted, not that those sources are present in the final Notebook/runtime.
- RKB-INT-001 has been retired as a live task; its history remains in its packet. The /44 correlation closes a source-to-bundle-to-inner-run uncertainty only; it does not prove a monitor-native call or two independent cycles.
- FIOO-005 is an independently executable read-only topology investigation. FIOO-013 has completed delivery of the accepted handler/test blobs to RKB `main`; FIOO-014 supplies the separate RKB-owned structured provider-client package. Standard Gemini and Google Gemma remain separate outcomes FIOO-010 and FIOO-011; each must prove its own Main import/dependency delivery, same-turn result and strict zero-cost controller accounting. FIOO-009 remains a separate ordinary-run provider-availability investigation; do not use it as a blanket gate.
- EXP-004→EXP-003→EXP-005 is a separate, bounded real-post benchmark/sample path for four-caller screening calibration, not the operational comment-pair corpus and not a prerequisite for the first owner-review pair. The operational corpus is the live, accumulating stream of POST→COMMENT-DRAFT pairs generated from fresh originals in the expanding Main monitor/crawler source set.
- VK-001 remains blocked on exact eligible positive post and authorized identity-preserving read receipt, but that branch is optional and does not block the core candidate registry unless enabled.
- FQO denominator review for METRIC-001 is complete: accepted v37/v38 outboxes contain 11 rows but only nine distinct native identities, all RKB-unavailable; precision/recall/FNR and exclusion safety are not estimable at a 0/30–50 verified-post denominator. UR-025 remains unchanged. METRIC-001 is NO_CHANGE after sponsor acceptance: the bounded metric contract is reconciled, with protected row-level queue/checkpoint identities explicitly UNKNOWN. No metric fix or TUNE hypothesis is inferred.
- RKB-LIVE-001, DRAFT-002 and DRAFT-003 define the required owner-review flow. The real review corpus is generated by ordinary monitoring: fresh posts → filter → RKB usefulness/evidence check → post→draft pair list. It is not the fixed EXP-004 sample. VK-003 is the autonomous publication phase after the one-time pipeline acceptance; its output is the actual comment ID and verified clickable VK URL stored on the same pair. None of these outputs has yet been accepted.


## Task state and selection authority

There is no task register in this plan. The single canonical task registry is [`docs/operations/IMPLEMENTATION_TASKS.md`](IMPLEMENTATION_TASKS.md) on default `main`. Read it for all task IDs, Problem Keys, current status, sponsor, priority, exact dependencies, packet paths, execution reservations and next actions. Do not duplicate its rows here or create another task-inventory/decomposition document. This plan records product outcomes, architecture, acceptance gates, and technical dependency meaning only.

## Mandatory Kaggle execution and real-debug policy

- **No standalone replay series:** RUN-001 is superseded. The already-started Main version `/38` used the unchanged v37 Notebook SHA and had no functional delta or metric-debug hypothesis; it may be read to terminal for audit but does not count as a value-bearing iteration. No further unchanged-source launch is authorized merely to accumulate run IDs. A no-change run is admissible only as a necessary matched control/repeatability/variance observation inside a named experiment, with a specific comparison and stop criterion.
- **Final product:** one integrated runtime, currently targeted at Main kernel 154177798 under the owner's default-target instruction; PG Lab 155273942 remains a retrieval/debug baseline only. MAIN-009, FIOO-010, FIOO-011, EXP-002, SCREEN-001 and PROD-001 must target Main wherever runtime behavior is changed or accepted, unless fresh technical evidence proves Main infeasible or the owner explicitly changes direction. VK-002 uses the same runtime only if the optional comment-context extension is enabled.
- For each runtime-delivery change: use a genuinely changed exact-SHA-pinned Notebook, official DevCoveer/Kaggle push receipt, follow that operation to terminal, debug the actual failing stage inside Kaggle, and independently read back the same-run outputs/checkpoint. Capture Notebook SHA-256, Dataset identity, kernel/run/operation IDs, logs, output names/bytes/SHA-256, request/invocation IDs, actual passage/source IDs/pages and controller usage/accounting. Do not require a numeric Kaggle version metadata field.
- DevCoveer mock/fixture tests are supporting evidence only; they never replace actual Kaggle runtime behavior and readback.
- Respect configured VK/API rate limits, existing zero-cost/shared-controller policy, no DB/Dataset writes and no raw-secret exposure. VK writes remain zero during commissioning; after one-time owner acceptance/enablement, authorized unattended comment writes are expected under VK-003's automated guardrails. Never fabricate an observation or convert inaccessible output into zero.

## Invariants

One final production runtime, default target Main kernel 154177798; one Dataset-backed read-only PostgreSQL data plane; one provider-neutral RKB CLI; four independently qualified inference callers: OpenCode, standard Gemini GenerateContent, Google Gemma GenerateContent and Gemini Live. The same-post four-way run is lab-only; production selects one backend per post (OpenCode → Live → Gemini/Gemma reserve) and records its provider/model. The selected runner screens and writes a grounded supplemental comment only when real RKB evidence adds useful historical context; Live may refine its answer through multiple tool calls in one persistent interaction. Commissioning initially demonstrates live POST→COMMENT-DRAFT pairs; several real iterations and one explicit pipeline-level owner acceptance transition the system to autonomous production. After go-live, the system writes eligible comments without per-pair/per-cycle approval and reports POST→PUBLISHED COMMENT pairs with actual VK comment IDs and verified clickable URLs. The 30–50 EXP sample is a separate screening benchmark. No reply generation. DB/Dataset writes=0, raw secrets exposed=0. Existing rate limits, idempotency, exact post association and uncertain-write reconciliation are mandatory. No permanent second data plane, bridge, MCP/HTTP/socket transport, second DB/CLI/controller, queue, daemon or service.

## Dispatch and completion

- RKB-RUN-001 is SUPERSEDED. Preserve the already-started Main version `/38` as a legacy observation; observe it to terminal once if needed, but do not launch another unchanged Notebook run.
- METRIC-001 is NO_CHANGE: accepted v37 raw JSON and Notebook source were directly re-read/hash-verified, v38 terminal evidence is supplementary, and the candidate→audit join plus logical/physical denominators are reconciled. Exact expired-claim row identities remain UNKNOWN under the protected `secret_path` boundary; G1 explicitly preserves such protected facts as UNKNOWN. No unchanged Kaggle run is authorized.
- TUNE-001 remains DRAFT: METRIC-001 found no demonstrated parameter bottleneck. Reopen only if new measured evidence supports a falsifiable treatment/control hypothesis.
- When TUNE-001 or another implementation packet becomes READY, use the mandatory immediate task-specific Launcher start on desktop/Маяк in that same window. No future-dated preclaims or self-execution substitution.
- Product completion requires PROD-001's actual two-cycle Main acceptance, four independently accepted caller capabilities (with four-way same-post results only in the EXP-002 lab), one selected production backend per post, real monitor-derived POST→COMMENT pairs with exact provider attribution, one-time owner acceptance after several commissioning iterations, autonomous scheduled runs multiple times per day, and VK-003's idempotent POST→PUBLISHED COMMENT report with exact comment IDs/verified clickable URLs. There is no per-pair or per-run owner approval in the production operating model. Task count, stale output, mocks, PRs or provider status are not completion.


## 2026-12-30 — explicit blind gold-label producer in G5

The previous graph described protocol design and paired live calibration but did not assign a task to create the adjudicated gold-label artifact that EXP-002 explicitly requires before provider calls. `RKB-EXP-005` now owns that bounded pre-call deliverable. It depends only on the frozen EXP-001 method and the actual EXP-003 validated corpus, allowing annotation to proceed as soon as the corpus is ready even if one of the three live callers remains unqualified. No new runtime or data service is introduced.
