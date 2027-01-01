## CURRENT OWNER CORRECTION — 2027-01-01 — current four-caller scope, Live exemption and existing FQO filter owner

The latest owner requirement supersedes all older three-caller/optional-Live wording below: four inference callers are required capabilities (OpenCode, standard Gemini, hosted Gemma and Gemini Live), with four-way execution only in EXP-002 laboratory mode. Production dispatches exactly one selected backend per eligible post.

Gemini Live 1 is unlimited at the provider-admission layer for this product and is outside the common cross-project limits framework. The shared framework applies to standard Gemini and hosted Gemma only. Live has no common-framework reservation, paid/free gate, alias/project check, provider quota or per-post cost/time admission cap. Its usage receipt is ordinary telemetry/provenance.

The RKB application's own workload is finite under the existing Main envelope: at most 28 selected wall sources and at most one post-level triage item per selected wall each normal cycle (new or pending/retry; ≤28 wall-post inference inputs pre-filter). The existing recall-first deterministic prefilter is already owned by FQO, with keep / safely exclude / uncertain-pass-through semantics. It runs before inference selection. Do not create another filter task, duplicate its owner, or change its thresholds here. Only eligible/pass-through posts selected by RKB-INFER-001 can use Live.

## CURRENT OWNER PRODUCT OVERRIDE — 2026-12-31 — four callers, historical comment writing, finite commissioning, autonomous production

This packet records an earlier accepted architecture decision; its older scope statements below are historical and are superseded for current product execution by `docs/operations/PRODUCT_COMPLETION_PLAN.md`, `docs/operations/RKB_COMMENTS_FOUR_PATHS_ACCEPTANCE.md`, and the task graph in `IMPLEMENTATION_TASKS.md`.

Current product requirements:
- Four required screening callers: OpenCode, standard Gemini GenerateContent, hosted Gemma GenerateContent and Gemini Live 1 (Live Interactions v1beta). Gemini Live is not optional.
- The expanding Main monitor/crawler acquires fresh originals from real public sources. Posts with useful, traceable RKB historical evidence proceed to Gemini Live comment generation.
- The product generates clear, well-written, specific, factually grounded, justified, useful comments that genuinely supplement the exact post. The live POST→COMMENT-DRAFT stream is the operational owner-review corpus; the fixed 30–50 EXP sample is a separate screening benchmark only.
- Owner review is finite commissioning across several real monitoring iterations. Fix demonstrated quality defects, obtain one explicit pipeline-level acceptance and enable production mode once. This is not an indefinite per-pair approval workflow.
- After go-live, the existing scheduler runs multiple source sweeps per day. The pipeline publishes eligible comments autonomously under its accepted automated policy and reports POST→PUBLISHED COMMENT pairs with actual VK comment IDs and verified clickable URLs. No per-pair or per-run approval.
- During commissioning VK writes=0. After the one-time owner acceptance/enablement, authorized unattended VK comment writes are expected. DB/Dataset writes remain zero. No reply generation.

## CURRENT OWNER SCOPE OVERRIDE — 2026-12-30 — candidate registry is the product result; drafting is out of scope

The owner clarified that the in-scope durable output is a registry of original VK **posts** that positively passed screening and have actual RKB evidence for later comment composition. Persist exact native post identity, permalink/full text, source/capture provenance, screening/model outcome, RKB passage/source/document/page locators, excerpts, uncertainty and idempotent persistence. Negative/uncertain/unavailable cases remain in the audit and are not positive registry entries.

Comment threads are read **only for parent posts already present in that positive candidate registry**. Preserve exact comment IDs, text, parent/reply chain, timestamps, pagination and completeness as read-only context attached to the parent post. The product does not select reply targets, generate comment or reply text, ask ChatGPT to process the registry, persist drafts, build an owner-review workflow/UI or publish to VK. A downstream ChatGPT authoring workflow is explicitly outside scope. This correction supersedes the older §10 Draft generation and §11 Owner-review output deliverables below; the original architecture investigation remains DONE and its historical notes are preserved.

A newly explicit empirical operations chain is required because a single stale monitor receipt is not a usable operating baseline: RKB-RUN-001 executes at least 10 distinct real Main diagnostic Kaggle runs across at least three operational windows; RKB-METRIC-001 reconciles stage counters/denominators to their raw outputs; RKB-TUNE-001 empirically compares existing operational settings. RUN-001 is a component-measurement task only and does not select Main as the final one-runtime kernel. No plan, status read or local mock substitutes for a real Kaggle run.

## CURRENT OWNER CORRECTION — 2026-12-30 — three required text callers; Gemini Live optional

The core end-to-end product has three required inference callers: OpenCode, standard Gemini GenerateContent and hosted Gemma GenerateContent. Gemini Live is an optional independent audio/transcription experiment, not part of mandatory text screening or a P0 prerequisite. This supersedes conflicting lower four-mode/Live-required wording in this packet. Post-qualified comment scan, RKB evidence, draft and owner-review requirements remain unchanged.

# RKB-PIPE-001 — End-to-end architecture from monitoring to positive post-candidate registry

**Task ID:** RKB-PIPE-001  
**Problem Key:** pipeline.postscreen-comment-reply-to-review  
**Normalized problem:** The product needs one integrated, evidence-backed architecture and implementation roadmap covering collection through post screening, comment-thread analysis and owner-reviewable comment/reply drafts.  
**Task type:** INVESTIGATION  
**Priority:** P1  
**Status:** DONE — sponsor accepted the complete architecture/investigation deliverable on 2026-12-30. Original Launcher attempts and their uncertainty are preserved below; they are attempt history, not task reservations. 
**Role sponsor:** Global Driver (Product Value Owner accountability)  
**Related tasks:** RKB-MAIN-002/004; RKB-PG-001; RKB-FIOO-001–006; RKB-EXP-001; RKB-VK-001; RKB-DRAFT-001; RKB-LIVE-001  
**Canonical repository:** onedayonemasterpiece/rkb-comment, default branch main

## Owner-relevant outcome

Produce one coherent stage-by-stage architecture and dependency-aware development roadmap for the full product result:

**monitor and crawl original posts → recall-first prefilter → three-required-path text screening → quality/reach-ranked post shortlist → read comments only for passed posts → identify specific reply opportunities → retrieve RKB evidence → generate post-comment and comment-reply drafts → owner review.**

This is a product delivery architecture, not a new coordination service. It must reuse existing components and receipts, clearly distinguish already accepted behavior from blocked/unknown behavior, and translate unresolved architectural decisions into bounded development tasks.

## One primary question

What is the smallest end-to-end design that continuously collects real original posts, preserves recall, compares the three required text inference routes during calibration (Gemini Live is optional and separately reported), ranks the best commentable posts, conditionally reads their comment threads, retrieves evidence for both posts and individual comments, and presents factual draft comments/replies to the owner without publishing?

## Person-level outcome, concrete gap and root

- **Who notices/how often:** the product owner, during each monitoring cycle and every review of the generated shortlist.
- **Concrete gap:** monitoring, filtering, inference modes, shared RKB retrieval, comment scanning and draft output have separate or incomplete design documents; there is no accepted integrated set of stage contracts, evidence handoffs, operating budgets and implementation dependencies.
- **Root component:** missing end-to-end system architecture and cross-stage acceptance model, not an absence of individual tools or a need for another runtime/queue.

## Inputs to reconcile

Use the current canonical documents and linked evidence, not stale historical assumptions:
- monitoring/MVP decision and current Main runtime evidence;
- corpus-schema and verified 30–50 consecutive original post requirement;
- recall-first filter rules and immutable UR-025;
- the one shared RKB CLI and accepted Dataset PostgreSQL/OpenCode v25 evidence;
- RKB-FIOO-005 standard Gemini/Gemma topology result when available;
- RKB-FIOO-006 Live post-screening findings when available;
- RKB-EXP-001 paired three-required-path text calibration plan;
- RKB-VK-001 post-qualified comment read/thread semantics;
- RKB-DRAFT-001 owner-facing review record/presentation;
- RKB-LIVE-001 optional Live drafting decision;
- USER_REQUIREMENTS.md and APPROACH_VARIANTS.md.

The active Main/PG/FIOO tasks remain their existing owners' responsibilities. Do not duplicate their task claims, write scopes, kernels or PRs.

## Required architecture outputs

1. **Stage map and responsibility:** identify the existing owner role and component for each stage; distinguish Monitor/Crawler, prefilter, inference, ranking, comments read, RKB retrieval, drafting and review.
2. **Stage contracts:** for each stage give input, output, stable IDs, provenance, failure semantics, deduplication basis, freshness, and the next-stage eligibility condition. Keep post ID and comment ID distinct.
3. **Monitor/crawler:** preserve the existing one-Notebook/private checkpoint/SQLite design as the MVP unless actual evidence justifies a change. Reconcile Main P0 rather than redesigning it. Keep source discovery, original post acquisition, and post triage separate.
4. **Prefilter:** preserve recall-first behavior and UR-025. State exactly what deterministic filters can exclude, what must pass through uncertain, and what is delegated to model judgment. Do not invent new thresholds without representative data.
5. **Three-required-path text screening:** define the calibration phase with all three required text paths on the same verified posts; Gemini Live is optional and separately reported and the proposed ceiling of up to 50 actual model-generation requests per mode, including retries and tool-result follow-up generations. Track logical post×mode invocations separately; reduce post count if a mode needs multiple generations. The controller's stricter configured policy prevails. Define how a selected mode is chosen only after measured evidence; model unavailability must not silently erase the post.
6. **Post shortlist and ranking:** quality/evidence eligibility first, then expected utility/reach, and diversity across communities when quality is comparable. Use exact original permalink/text, native ID, date, community, screen decision, reason, inference provenance and engagement fields when actually available. Do not rank weak candidates above strong evidence merely for reach. Respect existing project daily publication limit only as a future post-approval operation, not a reason to create a quota of drafts.
7. **Conditional comment scan:** do not fetch comment threads for raw/failed posts. Only after a post passes screening, retrieve its exact comments/threads through the verified read route. Preserve pagination, full text, parent/child IDs, access errors and retrieval completeness.
8. **Comment-level opportunities:** determine whether a specific existing comment asks a factual question or contains a relevant claim for which RKB can add non-duplicative value. A post-level positive result alone is not enough to reply to every comment.
9. **Shared RKB retrieval:** both post-level and individual-comment analysis must use the existing shared provider-neutral RKB CLI and same Dataset-backed PostgreSQL inside Kaggle. Return real passage/source IDs, book/document IDs, printed pages/locators, excerpts and provenance to the same model turn. No parallel search or MCP/HTTP wrapper.
10. **Draft generation:** define separate post-comment and reply-to-comment paths. Compare standard text generation with the optional Gemini Live drafting proposal; do not conflate this with Gemini Live post-screening. Abstain when evidence is weak or sources remain disputed.
11. **Owner review output:** show original post text + direct permalink + proposed comment. For a reply candidate additionally show the exact original comment text and comment permalink/ID. Place RKB sources, passage references, page locators, uncertainties and abstain reason next to the proposed wording. No publish action in the review path.
12. **No-publication boundary:** the entire current product outcome ends at owner-readable candidates. Publishing remains an independent future operation requiring a separate explicit owner command and exact post/comment target. No VK write from Kaggle or the screening/draft tasks.
13. **Metrics and operational budgets:** define post/candidate counts, per-stage drop/pass/unknown reasons, model attempts by mode, request and token/cost accounting, RKB evidence rate, false-negative audits, comment-read call volume, candidate utility, draft acceptance/rework and abstention. Separate calibration budget from permanent runtime limits.
14. **Acceptance matrix and rollout:** list mock, live read-only, real Dataset retrieval and owner-review acceptance separately. Make clear which parts are already accepted, blocked or UNKNOWN. Define sequential rollout: corpus and labels → experiment → architecture decision → bounded implementation children → integrated end-to-end proof.
15. **Main-to-PG-Lab execution boundary:** show exactly how original posts/candidate decisions from Main monitor/crawler kernel `154177798` reach the inference execution that invokes the shared CLI in PG Lab kernel `155273942`. Identify the actual existing cross-kernel artifact/handoff and its identity, freshness, completeness and failure semantics. Do not assume two Kaggle kernels share a process, filesystem, socket or local CLI child. Do not invent a bridge/transport. If no supported existing handoff is evidenced, record it as an explicit integration blocker and create only the justified follow-up after the architecture decision.

## Hypotheses, counterargument and cheapest discriminator

- **Hypothesis:** the current architecture can be extended by adding a conditional post-comment stage and a reviewable draft artifact while reusing the present monitor, CLI, corpus and controller boundaries.
- **Strongest counterargument:** current public-wall read permissions, thread pagination, current project output/shortlist handoff, or Google controller route may prevent one or more proposed stages without an existing implementation change.
- **Cheapest discriminator:** reconcile the existing acceptance/receipt and the four linked bounded investigations; for each stage compare the required contract with an exact existing source/API/runtime receipt. Record UNKNOWN where only docs or catalogue metadata exist.

## Deliverables

- An end-to-end architecture diagram and stage/owner/dependency table.
- Input/output and ID/provenance contracts at all stage boundaries.
- A test matrix covering unit/fixture/mock, source-backed read-only tests, model comparative tests, real Dataset-backed CLI, comment-thread read, and owner-facing draft review.
- A dependency-aware roadmap from analytics → architecture decisions → implementation task packets, with task IDs and acceptance tests.
- A concise list of decisions already made, options remaining open, and facts still UNKNOWN.
- New development tasks only for proven code/runtime deltas. Every implementation task must have its own canonical-main packet, READY registry row and one-shot executor dispatch in the creation window. Do not self-execute an implementation child as a substitute.

## Explicit non-goals and safety

- Do not merge or replace existing RKB-MAIN/PG/FIOO task ownership.
- No VK writes/comments/replies/posts, no publish, no database mutation, no secrets, no controller bypass and no ACL changes.
- No new scheduler/queue/lease/registry/service, no second controller, no MCP/HTTP bridge, no alternate RKB retrieval engine.
- Do not change UR-025 or launch broad filter tuning before the experiment provides denominator-backed evidence.
- Do not create a speculative pile of implementation tickets from unverified assumptions.

## Closure criteria

DONE only when the integrated architecture, stage contracts, metrics, test/acceptance matrix and evidence-backed implementation roadmap are complete. Every implementation child justified by the architecture must be registered and dispatched in its creation window; unsupported choices remain explicit UNKNOWNs/open decisions. If upstream tasks are still in progress at the scheduled synthesis, state precisely which decisions remain conditional instead of inventing their results.

## Devserver simplicity

The user-level outcome is a shortlist containing original posts and useful evidence-backed proposed comments/replies. Every stage must reuse the simplest existing mechanism that achieves it. Do not introduce new states, queues, retry loops, caches, modes or checks without an observed gap. Before any later implementation prompt, read:
https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md
and state the person-level need, concrete failure/root, one distinguishing test, net lines and what is deliberately not added.


## Launcher dispatch record — 2026-12-29

- request_id: rkb-pipe001-end-to-end-architecture-mayak-20261230-0030-01
- job_id: 45f253a2-22a3-490e-b218-bb7a54dfd1a7
- device: desktop / Маяк
- scheduled_at (Europe/Tallinn): 2026-12-30T00:30:00+02:00
- scheduled_at (UTC): 2026-12-29T22:30:00Z
- delivery at dispatch: QUEUED
- model_status: not_started
- chat_id / chat_url: not yet assigned; do not infer delivery or model start
- task-specific Slack claim: pending; remain DISPATCHED until model start and exact claim are observed
- Idempotency: never repeat this request with a new request_id; reconcile this exact job only


## Launcher reconciliation — 2026-12-30 — attempt-level delivery needs review

Exact original job `45f253a2-22a3-490e-b218-bb7a54dfd1a7` now returns delivery `needs_review`, execution `unknown`, chat_id `null`, with message “Browser delivery claim expired; no further submission permitted.” The browser diagnostic showed an empty composer and no user/assistant messages; that does not prove non-delivery. Do not resend, continue or create a new job blindly. Reconcile this exact attempt from available task/chat/report evidence first. The canonical registry preserves the exact request/job and needs_review state.


## Main-005 evidence added — cross-kernel handoff is the unresolved integration boundary (2026-12-30)

This is sponsor evidence for required architecture output 15; it does not change this task's existing `DISPATCHED` lifecycle or original Launcher attempt.

**Exact Main-side evidence.**
- Main kernel `154177798` is separate from PG Lab kernel `155273942`. Current pulled Main Notebook SHA-256: `cc9b8d00e174528c46b0a880bee7ed18dcad01dff04ecd42dae30f12ec2d4e95`; metadata SHA-256 `79a4104f2189ebebd902f9acf3a1e77b352c5017a29c550386a176da581818ea`.
- Main metadata has `kernel_sources=[]` and does not attach `zigomaro/rkb-pg-checkpoints`. Its existing OpenCode process runs from its own clean Kaggle HOME/workdir. The existing `run_opencode_rkb_screening()` checks `RKB_LOCAL_SEARCH` and returns `local_rkb_reader_not_bound` when the callable is absent; the Notebook has no native `rkb-search` plugin registration and no `RKB_PG_SEARCH_CLI` setting.
- The accepted PG Lab v25 result is on kernel `155273942`: latest Dataset mounted there, PostgreSQL 17.11 read-only, shared CLI produced 3 RU/DE/EN queries and 9 real passages; OpenCode v2.7.0 same-turn receipt `d760c931c246312264b11ab1129bdd7532e93d0a98839ad71b82f17daf99876b`. This is evidence for the PG Lab process only, not for Main.
- Main's current RKB Comments project source tree contains no `scripts/production/rkb_pg_search_cli.py`; the sole `scripts/production` file is the old `rkb_opencode_mcp_server.py` MCP prototype, which is not an allowed substitute. Main PR #12 (M004) remains supporting code only: OPEN/non-draft/unmerged at `b30f61de30f94c252bd37225432c92ee47c5179f`, exactly three native plugin/test/fixture paths. That plugin starts a local CLI child, so porting the plugin alone cannot reach the distinct PG-Lab process or its mounted Dataset.
- Main latest inner run still had 0 actual RKB CLI calls / 0 OpenCode RKB-evidence model attempts and 10 `local_rkb_reader_not_bound` rows. The latest output bundle remains 27-Dec; detailed per-error/crawler evidence is in RKB-MAIN-005.

**Architecture conclusion.** There is no evidenced same-process, shared filesystem or shared socket between these two Kaggle kernels. No supported existing cross-kernel artifact/handoff contract was found in the Main Notebook/metadata/project-source evidence inspected for this result. This is UNKNOWN about any other platform-native route until one is evidenced; it is not permission to invent one.

**Constraints preserved.** Do not assume process/filesystem/socket sharing; do not attach a second copy of the PostgreSQL Dataset or create a Main-local PostgreSQL consumer; do not copy/export a code bundle through `kernel_sources`; do not add MCP, HTTP, sidecar or another bridge; do not use DevCoveer as the DB runtime. The shared read-only CLI remains in the PG Lab data plane and returns real evidence to its own model turn.

**Next executable action for this investigation.** Reconcile only the exact original attempt `45f253a2-22a3-490e-b218-bb7a54dfd1a7` (request `rkb-pipe001-end-to-end-architecture-mayak-20261230-0030-01`), whose status is `needs_review` / execution UNKNOWN / no chat ID. Do not resend or blindly continue. Determine from current platform-native evidence whether an already supported artifact/handoff can carry the Main post/candidate identity to a model execution co-located with the PG Lab CLI; specify exact artifact identity, freshness/completeness and failure semantics. If none exists, preserve that as the explicit integration blocker and request a product architecture decision rather than implementing a new transport.

No source/Notebook/Kaggle/Dataset/DB/SQL/provider/controller/VK/PR mutation; no runtime acceptance or test pass claimed.

## Reverse-planned successor chain — 2026-12-30

The downstream implementation/runtime chain is indexed at docs/operations/PRODUCT_COMPLETION_PLAN.md. PIPE-002 (existing Main→PG-Lab artifact handoff only), FIOO-008 (live Gemini/Gemma same-turn Kaggle proof), EXP-002 (paired three-path calibration), SCREEN-001 (Main screening/shortlist), VK-002 (conditional comment/thread scan), DRAFT-002 (reviewable post/reply drafts) and PROD-001 (final dual-kernel acceptance) are registered as DRAFT. Do not promote PIPE-002 to READY without evidence of an already-supported route. All runtime children require actual Kaggle execution/debug/readback in their target kernels.



## SPONSOR-ACCEPTED END-TO-END ARCHITECTURE — 2026-12-30

**Disposition:** RKB-PIPE-001 = DONE for architecture/investigation only. This closes the stage-contract, metrics, acceptance/rollout and dependency-roadmap deliverable; it does not accept production runtime behavior. RKB-INT-001 remains DRAFT. The exact final Kaggle kernel is deliberately UNKNOWN / unselected: Main monitor kernel 154177798 is first candidate because it owns monitoring; PG Lab 155273942 is the proven Dataset/PG/CLI/OpenCode debug baseline and could be selected only if the entire monitor product is integrated there. Current receipts prove components in separate kernels, not together. Do not infer co-location.

The accepted topology is one cohesive production runtime: monitor/crawler + latest Dataset-backed read-only PostgreSQL + one existing provider-neutral RKB CLI/search implementation + three required native callers + conditional comment reads + draft/review artifacts. Gemini Live is optional. No Main-to-PG-Lab transport, cross-kernel bridge, code bundle, MCP/HTTP/socket/service, second DB/CLI/controller, or local Dataset blob download. Kernel selection is an open decision, not a reason to implement transport.

### 1. Stage map and accountability
| Stage | Existing component / result owner | Output |
|---|---|---|
| Source inventory/original-post monitor | Main monitor/crawler; Global Driver | Persisted per-source cursor/checkpoint and original posts |
| Recall-first prefilter | Existing deterministic prefilter; FQO | Keep / safely exclude / uncertain pass-through |
| Three-path screening | Native OpenCode, standard Gemini GenerateContent, hosted Gemma GenerateContent; FIOO route, FQO measurement | Per-post positive / negative / uncertain / unavailable result with request provenance |
| Shortlist ranking | Existing shortlist/outbox; Global Driver, FQO review | Ranked eligible posts with evidence/reach reasons |
| Conditional comment/thread read | Existing authorized VK read route; Global Driver | Exact post-qualified comments/replies and pagination completeness |
| Comment opportunity | Existing model/retrieval workflow; Global Driver, FIOO route | Exact factual question/claim selected or abstention |
| RKB retrieval | One shared RKB CLI/search; PG Steward data/CLI, FIOO callback | Correlated real passages/source IDs/pages/provenance |
| Draft generation | Existing persistence/output path; Global Driver, FIOO provider route | Separate post-comment and reply-to-exact-comment records |
| Owner review | Read-only preview/export; Global Driver/Product Value Owner | Source-adjacent review item with uncertainty and explicit disposition |

Roles are rotating result-owner accountabilities; task execution does not transfer role sponsorship. No coordination service is required.

### 2. Shared stage contracts
At every boundary preserve native identity, original text, capture/run provenance, model/contract version, actual request/usage receipt, uncertainty and freshness. A stage may be partial; never coerce unavailable/timeout/quota/malformed or incomplete input into a negative or an empty result. Downstream eligibility is explicit. Post ID and comment ID remain distinct.

| Contract | Identity / provenance | Failure / eligibility |
|---|---|---|
| Post | (vk_owner_id, vk_post_id), permalink, published/captured timestamps, community, source method/redacted receipt, exact text_original, attachments, inner run + Notebook/source SHA + cursor/checkpoint | Acquisition failure remains item/source-local; don't drop unresolved items or advance beyond source cursor |
| Screen attempt | Post key + caller + prompt/contract version; distinct attempt/request and usage receipt | Positive / negative / uncertain / unavailable; quota, timeout, malformed output or missing route is not hard negative |
| Ranked candidate | Post key + shortlist revision; screen decision, evidence quality and measured reach source | Missing reach is UNKNOWN, not synthetic zero; uncertainty remains visible |
| Comment | (vk_owner_id, vk_post_id, comment.id), post link, reply_to_comment, parents_stack, timestamp, page params/read receipt | Positive posts only; distinguish empty/deleted/disabled/inaccessible/transient/partial; count mismatch means incomplete |
| Retrieval | Existing CLI request query, source_ids, invocation_id; fresh UUID per invocation | Correlate request/result; zero/weak/disputed or result_incomplete=true may require abstention |
| Draft | Post key + post-comment, or post key + comment key + reply; evidence/prompt version and provider receipt | No post-only evidence for reply; weak/disputed/incomplete evidence abstains |
| Review | Stable candidate/revision reference with exact post and optional exact comment target | Read-only; owner approval never authorizes publication |

### 3. Monitor/crawler
Keep the existing single-Notebook/private checkpoint/SQLite design as MVP. Separate source discovery, original-post acquisition and post triage. Preserve source-specific cursors, exact VK post keys, text and attachments. Use native post identity + persisted source cursor for deduplication and existing checkpoint/outbox persistence. Errors remain item/source-local; unrelated work continues and unresolved items remain resumable. Acceptance requires a fresh changed Notebook in the chosen integrated runtime, real sequential intake and exact same-run output/checkpoint readback for at least two normal cycles. Latest evidence is still Main v37 from 2026-12-27; this is a requirement, not fresh acceptance.

### 4. Recall-first prefilter
UR-025 is immutable: decision=keep; history_relevance=strong; historical_anchor=strong; regional_relevance=explicit/implicit/comparison; commentability=high; media_unverified=false. Only already-proven deterministic exclusions may be hard exclusions. Ambiguous, attachment-only, media-unverified or weakly parsed records remain pass-through/uncertain. Model judgment handles semantic commentability and historical/regional value. No regex, score threshold or new hard reject without denominator-backed holdout, reviewed false negatives and live exclusion validation.

### 5. Three required text callers/calibration
Required callers: OpenCode native custom tool/plugin; standard Gemini GenerateContent native function calling; hosted Gemma GenerateContent native function calling. Each independently calls the same local RKB CLI and gets real results in its own model turn. Gemini/Gemma use the existing shared controller/accounting path and configured per-provider/project limits. Gemini Live is optional audio/transcription research, not a fourth required text caller.

Calibration uses the same chronological set of 30–50 verified_post records with exact permalink, native IDs, timestamp, capture/source receipt, verified community and unmodified full text. Compare paired decisions per post/caller; adjudicate labels and report precision, recall, false negatives, abstention, evidence rate, latency and cost. Proposed ceiling: up to 50 actual model generations per caller including retries and tool-result follow-up; any stricter existing controller/provider limit wins. Count logical post×caller separately from physical generations; count CLI calls separately. Model unavailability is uncertain/unavailable, never rejection. Current admissible denominator is 0/30–50; no live Gemini/Gemma same-turn Dataset proof is accepted. No provider generations before FIOO confirms existing controller eligibility for the selected runtime.

### 6. Ranking/shortlist
Eligibility and evidence quality precede expected utility/reach; diversify communities only when quality is comparable. Preserve exact permalink/text/native IDs/date/community, screen decision/reason, inference provenance and source metrics when present. Missing reach is UNKNOWN. Keep uncertainty visible; no synthetic zero or arbitrary draft quota. Deduplicate using existing native post key and shortlist revision; no new queue or ranking state machine.

### 7. Conditional comment/thread acquisition
Only a positive post with exact (owner_id, post_id), permalink and already-authorized public-read principal/receipt can trigger a read. Use the existing approved route; no admin/publish resolver or alternate API workaround. Preserve comment IDs/text, reply_to_comment, parents_stack, page parameters, totals and source receipt. Full text requires the documented full-text request setting. Distinguish known-empty, inaccessible, deleted, disabled, transient and pagination-incomplete. VK schema supports page counts up to 100 and embedded nested-thread count up to 10; do not claim longer-thread completeness until exact route semantics are verified. No bulk scan of unqualified posts. VK-001 remains BLOCKED: no approved identity-preserving route and exact verified_post target; schema alone is not authorization.

### 8. Comment-level opportunity
Treat each exact comment as a separate target: identify a substantive factual question/claim where RKB can add non-duplicative historical/regional value. A positive parent-post screen does not imply replying to every comment. Preserve exact parent post, comment ID/text, reply-to-comment and ancestor chain. Output selected claim + rationale or abstention (off-topic, no claim, duplicate value, weak/absent evidence, disputed source, incomplete thread). Never infer a parent comment from reply_to_user or aggregate counts.

### 9. Shared RKB retrieval
Post and comment claims both use the same provider-neutral CLI and existing search implementation against latest published Dataset PostgreSQL inside the final single Kaggle runtime. Request remains query, source_ids, invocation_id; correlated result is rkb.local-search-result.v1 with excerpt, book/document IDs, passage/source IDs, printed page/locator, bibliography/provenance and truthful incomplete status. No parallel retrieval engine or MCP/HTTP wrapper. SQL remains read-only. PG-001 accepted component baseline: PG Lab v23 SHA-256 aee1ce994ecf04452e6ef58784ad8f116ed335fb8a0ab6b26c9a11c4a8e85128; 3 RU/DE/EN queries returned 9 real passages. This is not final-runtime integration; bounded-candidate recall remains incomplete.

### 10. Draft generation
Keep post-comment and reply-to-comment outputs separate. Post draft inputs: exact post, positive screen/rank and post-claim RKB evidence. Reply draft additionally requires exact target comment ID/full text/parent chain and comment-specific RKB evidence. Use existing persistence and post fields. Minimal reply representation is a separate reply_candidates projection keyed by (vk_owner_id, vk_post_id, comment_id), linked to the parent post. Preserve draft_reply, strategy, RKB queries/sources, uncertainty/abstain reason and existing review status. Weak/disputed/incomplete/absent evidence abstains. No new DB table, queue or review state is justified.

### 11. Owner-review output
Show exact original post text, direct permalink and native IDs adjacent to proposed post-comment text, rationale and cited evidence. Reply additionally shows exact target comment text/ID, parent/thread link and completeness adjacent to proposed reply. Show real book/document/passage/source IDs, printed pages/locators, excerpts/provenance, selected provider/model, uncertainty and abstain reason. Reuse existing review labels/statuses and persistence. Owner can inspect, approve, revise or abstain without logs. Review is a read-only projection; no control can publish.

### 12. No-publication boundary
Current product ends at owner-readable review artifacts. No VK post/comment/reply action exists in screening, retrieval, drafting or review. Any future publication is a distinct product operation requiring separate explicit owner directive and exact target, outside this goal. Current and acceptance-path VK writes = 0; database writes = 0; secret values exposed = 0.

### 13. Metrics/operational budgets
Use existing receipts/counters; add no metrics service or queue:
- Monitor: source polls/pages, originals acquired, cursor/checkpoint advancement, backlog/output freshness, item/source errors by reason.
- Prefilter/screen: eligible denominator by stratum; pass/exclude/uncertain/unavailable counts; per-caller × model × task × contract × attempt status; tool success, same-turn evidence success, parse/quota/timeout categories.
- Calibration: paired post×caller denominator and labels; precision/recall/FN/abstention/evidence-support rate; model generations including retries/follow-ups; RKB CLI calls separately; token/cost/latency from controller receipts.
- Ranking: eligible count, evidence-quality reason, reach source/availability and community coverage.
- Comment scan: positive posts scanned, read calls/pages/items, total-vs-returned count, duplicates, nested-reply completeness and partial/error reasons.
- RKB: invocation counts, source-scope, passage/source/document/page coverage, zero-result/disputed/incomplete frequency.
- Draft/review: post drafts, reply drafts, abstentions, duplicate/revision behavior, owner approve/revise/abstain; publication invariant VK writes=0.
Use existing controller accounting, Notebook output receipts, SQLite/checkpoint and review fields only. ≤50-generation ceiling is experiment-only; controller limits take precedence. No new hard production quota is inferred.

### 14. Acceptance matrix/rollout
| Proof class | What it proves | Acceptance evidence / current state |
|---|---|---|
| Local fixture/contract tests | CLI correlation; OpenCode child-process boundary; Gemini and Gemma handler boundaries independently | Supporting only; tests do not prove live retrieval |
| Dataset-backed CLI | Latest Dataset mounted; PostgreSQL read-only; multiple RU/DE/EN queries return actual passages/source IDs/pages | PG-001 accepted in PG Lab; final runtime not accepted |
| OpenCode same-turn | Native custom tool calls same CLI and returns Dataset passages in same turn | PG Lab v25 baseline accepted; final integrated runtime not accepted |
| Gemini + Gemma same-turn | Each provider independently calls same CLI under shared controller/accounting | No accepted live result; FIOO-001/005 BLOCKED, FIOO-008 DRAFT |
| Gold-corpus calibration | Same 30–50 verified posts, adjudicated labels, paired three-caller metrics/FN audit | 0/30–50 eligible posts; EXP-001/003 BLOCKED |
| Comment/thread read | Exact positive verified post, authorized identity-preserving read, full IDs/parent chain/pagination | No accepted route/target; VK-001 BLOCKED |
| Draft/review | Real post and exact-comment reply drafts with real RKB evidence, persisted/read back | DRAFT-001 BLOCKED; DRAFT-002 DRAFT |
| Repeatability | ≥2 sequential normal cycles, fresh outputs/checkpoint, no duplicate loss, item-local errors, zero writes | PROD-001 DRAFT; no integrated runtime acceptance |

Rollout and existing ownership:
1. INT-001: select one final Kaggle kernel from supported runtime inputs, then converge Dataset/PostgreSQL/shared CLI/native OpenCode with monitor; stay DRAFT until target/source/input pins ready.
2. FIOO-001/005 sponsor confirms controller eligibility/co-location; FIOO-008 proves separate live Gemini and hosted Gemma same-turn calls.
3. EXP-003 owner-provided corpus → EXP-001 freeze/adjudicate → EXP-002 paired calibration.
4. SCREEN-001 integrates calibrated recall-first decisions and ranked shortlist.
5. VK-001 authorized route/target receipt → VK-002 conditional positive-post comment reads/thread completeness.
6. DRAFT-001 record/review contract → DRAFT-002 durable separate post/reply drafts and read-only review.
7. PROD-001 proves at least two sequential normal cycles and independent same-run output/checkpoint readback.

No implementation child is newly justified: the implementation children above already have canonical packets/registry rows, and their entry conditions remain unmet where listed. Do not dispatch merely because architecture is complete.

### 15. Runtime boundary and explicit UNKNOWNs
One final runtime is required; no Main-to-PG-Lab handoff is part of the product. Main 154177798 owns the monitor and is first candidate. PG Lab 155273942 proves Dataset/PostgreSQL/shared CLI/OpenCode but not monitor integration. Existing receipts do not prove either kernel hosts both sets. Exact final kernel remains UNKNOWN pending owner/runtime selection backed by supported inputs and in-Kaggle proof. This does not block the architecture decision that no cross-kernel service/transport is required.

Open/blocked inputs:
- Exact final kernel and compatible source revisions / Dataset attachment inputs for INT-001.
- FIOO-001/005: existing shared controller importability, aliases/policy/model eligibility and native handler topology in selected runtime.
- FIOO-008: live standard Gemini and hosted Gemma same-turn Dataset-backed receipts.
- EXP-003: one pre-existing owner-supplied 30–50 consecutive verified-post artifact; admissible denominator is 0/30–50.
- VK-001: one exact verified_post plus already-authorized identity-preserving comment/thread read receipt and completeness behavior.
- DRAFT-001: representative real post/comment/RKB evidence unavailable; Main v37 four unrelated candidates are not valid fixtures.
- Fresh integrated runtime output/checkpoint and two-cycle proof.
No credential value, new authorization, second reader, bridge, queue, retry controller, filter change or publication permission is inferred.

### Evidence references/status boundary
- Active claim/result/stage contract Slack: 1798624544.323539 / 1798624779.196959 / 1798624814.964459.
- Main v37 inner run rkb-vk-monitor-20261227T163630Z; Notebook SHA-256 cc9b8d00e174528c46b0a880bee7ed18dcad01dff04ecd42dae30f12ec2d4e95; metadata SHA-256 79a4104f2189ebebd902f9acf3a1e77b352c5017a29c550386a176da581818ea; 20 planned RKB calls / 0 actual / 10 local_rkb_reader_not_bound.
- PG-001 baseline Notebook v23 SHA-256 aee1ce994ecf04452e6ef58784ad8f116ed335fb8a0ab6b26c9a11c4a8e85128; OpenCode v25 live same-turn receipt d760c931c246312264b11ab1129bdd7532e93d0a98839ad71b82f17daf99876b; 3 RU/DE/EN queries → 9 passages; bounded-candidate result incomplete.
- Attempts preserved, not reservations: original PIPE job 45f253a2-22a3-490e-b218-bb7a54dfd1a7 (needs_review/no chat), retry 8ead04cb-26ec-4145-a996-27c9730b5f8b (Job not found), earlier attempt 3b2a4ae5-d34d-45bf-931f-53673745ebbc (last progress 09:50:53Z). No external operation was duplicated.

**Closure boundary:** RKB-PIPE-001 is DONE for the architecture/investigation deliverable, with final kernel and listed source/runtime/user inputs explicitly UNKNOWN or blocked. Product/runtime acceptance remains open and is not implied by this task disposition.
