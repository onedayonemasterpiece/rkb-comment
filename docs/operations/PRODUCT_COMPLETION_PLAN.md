## CURRENT OWNER CLARIFICATION — 2027-01-01 — lab fan-out, single-runner production, Live multi-tool session

This clarification supersedes earlier wording below that implies all four inference callers must screen every operational post, or that Gemini Live performs only one RKB search per post.

**Two modes, deliberately different:**

- **Laboratory mode:** for the same SHA-pinned original, OpenCode, standard Gemini GenerateContent, hosted Gemma GenerateContent and Gemini Live each run independently. Compare all four; one caller's review, abstention, error or UNAVAILABLE does not gate another. This is the purpose of the paired four-caller experiment (EXP-002), not the operational production topology.
- **Production mode:** one selected inference backend processes a given post. There is no four-way fan-out and no quality cascade. Across the stream, different posts may use different backends as quotas and availability change. A selected backend returns the screening decision and, when positive evidence supports a useful supplement, the optional comment draft for that same post. The pair records the actual backend/model and its invocation provenance.

**Initial provider priority:**
1. OpenCode first; consume its existing free allowance while the ordinary runtime/controller says it is available.
2. Gemini Live next; it is the high-priority fallback and the preferred multi-step research path.
3. Standard Gemini and hosted Gemma are the secondary reserve tier. Their relative order is not a measured conclusion yet; use a deterministic provisional tie-break only until EXP-002 supplies comparative evidence. The proposed standard-Gemini ceiling is 100 actual provider generation requests per Main run (not 100 posts); any stricter shared-controller/provider limit wins. Every billed generation/follow-up/retry counts against that ceiling.

**Fallback safety:** move to the next backend only when the existing controller or provider gives a definitive pre-send denial/unavailability, or a terminal failure whose usage/lease outcome is known and accounted. If a request may have been accepted or billed and its outcome is uncertain, do not send a second provider request until the existing ledger resolves it. A valid review, negative decision or abstention is a terminal result for that post, not a reason to ask another model for a more positive answer. Preserve the original and the failed/admission-denied attempt evidence. Do not retry around controller policy or use direct keys.

**Gemini Live is one persistent interaction per post, not one tool call.** Send the original text once, keep one Live Interactions v1beta WebSocket/session open, execute each model-originated rkb_search call through the existing shared CLI, and return a function_result correlated to that exact Live call_id. The model may request further searches based on earlier results; every CLI call has its own invocation UUID. For dependent searches, use and test the protocol's blocking/sequential tool behavior where the selected model/SDK supports it; asynchronous calls must not let the model act as though a result has already arrived. Continue listening on the same session until the final structured answer and the protocol's terminal sequence. Do not create a new Live session per tool call, resend the post, or complete/detach on an intermediate event. Complete once after the final model output with no pending tool call, then receive interaction.completed and preserve the full usage receipt. The exact framework/SDK event contract is verified before Main deployment.

**Simplicity and storage:** reuse the four existing caller adapters, the existing shared controller, one Main kernel, the one shared RKB CLI and existing audit/outbox/checkpoint/pair persistence. Persist provider/model attribution, fallback/admission outcomes, Live interaction/tool IDs where applicable, each CLI invocation, RKB evidence and controller usage on the existing record. No new queue, worker, daemon, session registry, DB table, second controller, key-rotation scheme, second CLI or cross-kernel transport.

**Debugging and acceptance:** locally test the Live event sequence and repeated dependent CLI calls with a mock Live session and a fake child speaking the existing CLI JSONL contract before any provider send. Then test the same handler through the explicitly authorized shared-controller path and Main runtime. EXP-002 compares all four independent callers on the same benchmark; this laboratory fan-out is separate from production routing and does not block the first live draft pairs. DRAFT-003 reviews real POST→COMMENT-DRAFT pairs across several cycles; each pair identifies the production backend used. VK writes remain zero until one-time pipeline acceptance and go-live.

**Dependency path:** SCREEN-002 supplies genuine source-native originals → MAIN-010 / FIOO-010 / FIOO-011 / FIOO-015 independently qualify their caller paths; FIOO-018 corrects and locally tests multi-tool Live behavior → RKB-INFER-001 selects one production backend per post → SCREEN-001 records only positive evidence-backed results → LIVE-001 creates the selected runner's supplemental draft → DRAFT-002 persists the pair → DRAFT-003 performs finite commissioning → VK-003 publishes only after one-time enablement. EXP-002 is the separate four-caller lab comparison and informs the secondary-tier ordering/quality gate.

---
# RKB Comments — product completion plan

## CURRENT OWNER CLARIFICATION — 2026-12-31 — one-time commissioning, then autonomous scheduled production

This directive supersedes any wording below that turns owner review into an indefinite per-pair approval workflow or treats every generated comment as requiring a human click.

**The product is an autonomous historical-post reading and comment-writing pipeline.** During commissioning only, the live POST→COMMENT-DRAFT pairs are shown to the owner to validate quality and debug the machine. The owner checks that comments are clear, well-written, specific, factually grounded, useful, and genuinely add historical context to each post. The team fixes demonstrated defects over several real monitoring iterations. This is a finite system-level acceptance phase, not permanent moderation.

After one explicit owner acceptance that the pipeline works successfully and one-time enablement of production mode, the product runs unattended on the existing schedule several times per day. Each run acquires fresh posts from the configured and expanding set of real public VK sources, screens them, queries the shared RKB evidence path, writes a useful grounded comment under each eligible post, and persists the resulting **POST→PUBLISHED COMMENT** pair. The report includes the actual VK comment ID and a verified direct clickable URL. The owner receives operational reports; the owner does not approve each post/comment or each run.

The 30–50-post EXP-004/003 sample and EXP-002 four-caller calibration are a separate screening benchmark and do not define or cap the operational pair corpus. The operational corpus is the continuously accumulating stream from the real crawler. Before the one-time go-live gate, VK writes remain zero. After enablement, unattended writes are permitted only under the accepted automated quality/grounding/idempotency/rate-limit policy. No reply generation is required.



## CURRENT OWNER DIRECTIVE — 2026-12-31 — four inference callers and owner-reviewed draft-pair phase

This directive supersedes every older statement below that describes only three required screening callers, makes Gemini Live optional, or excludes comment-draft generation from RKB Comments.

**Four required screening callers:** OpenCode native tool, standard Gemini GenerateContent, hosted Gemma GenerateContent, and Gemini Live 1. Each independently receives the same genuine source-native original post captured by the Main monitor; none requires another caller's positive verdict as an admission prerequisite. Each may originate its own native `rkb_search` call to the one shared RKB CLI and must receive real Dataset-backed passages/source IDs/locators/provenance in the same model turn. The original remains available when an individual caller returns `review`, an error or `UNAVAILABLE`; per-caller failure must not discard the shared source input. Only that caller's own decision plus useful real RKB evidence can qualify a positive result under UR-025. Gemini Live uses the already selected `gemini-live-1` / Live Interactions v1beta WebSocket / discrete-text-input / native `function_call` + `function_result` contract. Its controller authorization, usage accounting, cost limits and Main co-location are mandatory production gates; discarding audio does not make audio output free. Never synthesize microphone input or bypass the existing shared controller.

**Drafting is in scope, publishing is not yet enabled.** After a post enters SCREEN-001's positive evidence-backed registry, Gemini Live also generates one proposed supplemental comment for that original post using the original text and the actual RKB evidence. The RKB output is a deterministic, durable list of **post → comment-draft pairs** for the owner to inspect. Each draft preserves exact post identity/permalink, original text, model/session/invocation provenance, exact RKB source/passage/page references, rationale, uncertainty and abstention. No reply drafts. No draft for a negative, uncertain, unavailable or unsupported post. A comment must add grounded context rather than merely repeat the post.

**The operational real corpus is the live pair stream, not a fixed 30–50-post batch.** The monitor/crawler continuously acquires fresh posts from the real public communities/profiles in its expanding configured source set. Each original is captured before positive filtering with exact source/native identity, full text, permalink, timestamps and acquisition provenance; the same captured original is independently exposed to all four callers. A caller's `review`/`UNAVAILABLE` result is a per-caller outcome, not a reason to drop the original or prevent the other callers from screening it. Only a post for which the relevant screening outcomes and actual RKB evidence show genuinely useful information that can supplement the post becomes eligible for one **post → comment-draft** pair. The owner-facing list grows from these actual fresh posts and is the real corpus for review. Rejected, uncertain, unavailable, duplicate and unsupported posts remain auditable but do not get a publishable draft.

**Mandatory next phase: iterative owner-supervised debugging on that live pair corpus.** The owner inspects real pairs across successive monitoring cycles to judge the pipeline's overall clarity, writing quality, specificity, factuality, source justification, usefulness and complementarity. Concrete findings may cite the exact pair(s) that demonstrate a defect; there is no per-pair approve/reject workflow or permanent moderation status. The team fixes demonstrated screening, grounding, factuality, relevance, duplication, citation, formatting, latency/cost and persistence defects before the next iteration. Acceptance is based on the real source-derived pair stream, not synthetic fixtures or a fixed sample count. After one explicit pipeline-level owner acceptance, the system transitions from commissioning to autonomous production mode: it writes each eligible comment under its corresponding VK post and extends the same pair registry with the actual VK comment ID and verified clickable URL. Until that gate is passed, **VK writes = 0**; after go-live there is no per-pair or per-run approval.

The positive candidate registry and the draft-pair list are distinct product outputs. SCREEN-001 owns screening and candidate persistence; LIVE-001 owns Gemini Live draft generation; DRAFT-002 owns durable post→draft pair persistence/list output; DRAFT-003 owns owner-supervised debugging on the actual corpus. EXP-002 calibrates four screening callers, not the draft-authoring quality gate. All source, tests, packets and PRs remain in `onedayonemasterpiece/rkb-comment`; the one Main runtime, shared CLI, read-only Dataset/PostgreSQL and current security/cost invariants remain unchanged.


## CURRENT OWNER CORRECTION — 2026-12-31 — RKB provider implementation boundary

RKB Comments is implemented in `onedayonemasterpiece/rkb-comment`; sibling applications are not implementation targets. `events-bot-new` contains a generic GoogleAIClient provider client and is a read-only technical reference only. FIOO-002/004/012 record work performed in that sibling application; their completion is not RKB code delivery, not proof that the client package is available in Kaggle Main, and not a dependency that may trigger further work in that repository. FIOO-003 defines the RKB-native Gemini/Gemma handler contract. RKB-FIOO-013 has delivered the exact handler and focused test blobs to canonical `rkb-comment/main` through PR #13 (merge commit `38ec0bbd197aadef23064028075f8a27e6a91350`); PR #8 remains OPEN/DRAFT/UNMERGED and is not the accepted mainline delivery. RKB-FIOO-014 owns the missing RKB-native structured GoogleAIClient package source. FIOO-010/011 consume both accepted source deliveries, then independently prove exact package import/dependency delivery and live same-turn behavior in the RKB-owned Main runtime before any provider send. All RKB source, tests and PRs stay in `rkb-comment`. Preserve the existing shared-controller reservation/cost policy.

## OWNER DIRECTIVE — 2026-12-31 — atomic product outcomes, one task registry, continuous integration

RKB-INT-001 has been retired as an active task. Its broad outcome is **not** an umbrella status or release gate. Reuse-first outcomes now separate the remaining work: MAIN-009 ports the already accepted PG-001/006/008 Dataset→read-only PostgreSQL→persistent shared CLI component into the Main Notebook; MAIN-010 uses the already accepted MAIN-004 OpenCode adapter and MAIN-008 attribution support for the remaining ordinary same-turn Main caller proof; FIOO-010 and FIOO-011 independently verify standard Gemini and hosted Gemma in Main, consuming the FIOO-003 handler contract, FIOO-013's accepted handler source-mainline delivery, FIOO-014's RKB-owned structured provider-client package and the existing shared-controller contract. FIOO-002/004 provider-client code in `events-bot-new` remains read-only reference, not a delivery dependency. EXP-004 → EXP-003 → EXP-005 produce, validate and label the separate 30–50-post benchmark; EXP-002 calibrates the independent callers against that benchmark. SCREEN-002 recovers monitor-captured operational originals from existing SQLite/audit/outbox/checkpoint state and establishes the shared independent-caller input contract; SCREEN-001 promotes only positive posts with useful RKB evidence; LIVE-001/DRAFT-002 and PROD-001 deliver the real comment-pair stream and repeatable autonomous product. FIOO-005 is a read-only topology investigation independent of Main Notebook writing. Existing MAIN-008 and FIOO-009 remain separate bounded tasks.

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

The broad RKB-INT-001 parent has since been retired as SUPERSEDED. RKB-INT-002 is NO_CHANGE only for internal PG/shared-CLI repair. MAIN-009 is the bounded port of already-tested PG Lab data-plane components into Main; MAIN-010 is the separate OpenCode same-turn caller; FIOO-010 and FIOO-011 are separate standard Gemini and hosted Gemma callers. FIOO-005 is their independent read-only topology investigation. The separate corpus path is EXP-004 → EXP-003 → EXP-005; EXP-002 then performs paired calibration. FIOO-009 remains ordinary-run provider availability evidence. This plan no longer defines a task register or second decomposition inventory; only `IMPLEMENTATION_TASKS.md` on default `main` carries active task state and selection.

## HISTORICAL PRODUCER-FIRST PROVIDER-EVIDENCE NOTE — 2026-12-30 — provider tasks since split

Main-specific controller eligibility, alias selection and usage/accounting evidence are product-generated by the ordinary standard Gemini and hosted Gemma turns in RKB-FIOO-010 / RKB-FIOO-011. They are not owner-supplied inputs and do not require a separate readiness receipt, preflight reservation, credential inventory, `get_secret_pool()` call or PG-Lab output-read route. The existing GoogleAIClient uses the strict shared controller and reserves before secret retrieval, mark-sent and provider send; a successful `google_ai.reserve_ok` is the authoritative safe evidence for that request's selected alias/model, quota scope/buckets/limits and post-reservation usage, followed by redacted call/finalize/usage evidence. A strict initialization or reservation failure must fail closed before provider send.

Dependency interpretation: FIOO-001 supplies source/controller contract evidence; FIOO-005 independently qualifies the native handler/CLI same-process topology in Main; FIOO-003 defines the handler contract; FIOO-013 delivers that exact handler/test source to canonical RKB `main`; FIOO-014 delivers the RKB-owned structured provider-client package. FIOO-010 owns standard Gemini's live same-turn proof and FIOO-011 owns hosted Gemma's separate live same-turn proof. They depend on FIOO-005, FIOO-003, FIOO-013, FIOO-014 and PG-001/006/008 component evidence. FIOO-014 is source delivery only: each runtime task must independently prove actual package import/version delivery in Main, strict zero-cost controller eligibility, and its own ordinary same-turn result. FIOO-001's Main-specific eligibility evidence is read from those ordinary turns and is not a separate pre-call gate; neither caller depends on an INT-001 parent acceptance. This does not relax controller policy, provider cost limits, source/runtime acceptance or safety.

---

---

## Final product result

For every normal monitoring cycle, the product produces a fresh, durable, machine-readable **registry of original VK posts that passed positive screening and are suitable for later comment composition**. Each record is independently traceable to exact native post identity, permalink, full original text, attachments/references, community and timestamps, capture provenance, screening decision/reason/model path, actual RKB document/book/passage/source IDs, printed-page locators, excerpts, uncertainty and incomplete/abstention semantics. Candidate records are idempotently persisted and survive subsequent cycles.

The product may also acquire and attach exact comments/nested replies to a candidate post, but **only after that parent post passed the positive screen and entered the candidate registry**. It preserves exact comment IDs, full text, parent/reply identity, timestamps, pagination and completeness/error metadata.

The positive registry is the screening output. On every normal monitoring cycle, the existing crawler/source-expansion flow acquires fresh posts from the configured and expanding set of real public VK communities/profiles. Each post is filtered, screened and checked against actual RKB evidence. A positive candidate is eligible for a draft only when the returned RKB material adds useful context; the operational real corpus is the resulting live stream of exact **original post → proposed supplemental comment** pairs. The list is durable, grows across cycles and is the artifact the owner reviews. This is not ChatGPT list-processing or reply drafting. After successful iterative owner review, the same pair registry is updated with actual published-comment IDs and links by the separately gated VK-003 phase.

The required inference callers for post screening are exactly four: OpenCode native tool, standard Gemini GenerateContent function calling, hosted Gemma GenerateContent function calling, and Gemini Live 1 through Live Interactions v1beta. Each independently initiates the same provider-neutral RKB CLI when evidence retrieval is needed and receives real results in that same model turn. Gemini, Gemma and Gemini Live use the existing shared controller/accounting path; Live-specific model/alias/quota/usage accounting and same-process Main topology must be proven before provider send.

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
| G4 — Four native screening inference turns | OpenCode, standard Gemini GenerateContent, hosted Gemma GenerateContent and Gemini Live each independently receive the same real monitor-captured source-native original and use the same Main-local CLI when evidence retrieval is needed. No caller waits for another caller's positive decision; per-caller `review`/`UNAVAILABLE` is preserved without dropping the original. Reuse MAIN-004/008 for OpenCode; FIOO-003/013/014 for standard Gemini/Gemma; FIOO-006/007 for Live. FIOO-010/011/015 separately prove their own Main import, same-turn route and controller authorization/accounting (including zero-cost where required). | SCREEN-002 supplies raw originals; MAIN-009 → MAIN-010; MAIN-009 + FIOO-005/013/014 → FIOO-010 and FIOO-011; MAIN-009 + FIOO-006/007 → FIOO-015. All four callers have separate receipts. |
| G5 — Live source acquisition and screening | Every normal run polls the configured, expanding set of real public VK profiles/communities. Original posts are captured with full text/native identity/source/page/permalink/time/provenance before positive screening and remain replayable from existing SQLite/audit/outbox/checkpoint state. All four callers can independently evaluate the same raw original. Acquisition, text persistence, per-caller decision, useful RKB evidence, positive candidate and controller eligibility are separate measured stages; `candidate_count=0` never means `posts_seen=0`. The stream continues across runs and is not capped at one community or 30–50 posts. | Existing Main monitor/crawler/source-expansion → SCREEN-002 input recovery → MAIN-009 + MAIN-010/FIOO-010/FIOO-011/FIOO-015 → SCREEN-001. |
| G6 — Comment generation and commissioning demonstration | Gemini Live generates grounded, useful, genuinely complementary historical comments for eligible posts. During commissioning, persist/display exact POST→COMMENT-DRAFT pairs and quality/evidence receipts for the owner to inspect. | SCREEN-001 + FIOO-015 → LIVE-001 → DRAFT-002. |
| G7 — Finite pipeline commissioning | Across several real monitoring iterations, the owner evaluates clarity, writing quality, specificity, factual grounding, usefulness and complementarity. Fix demonstrated prompt/model/grounding/correlation/persistence defects. One explicit pipeline-level owner acceptance enables production mode; no per-pair approvals continue after go-live. | LIVE-001 + DRAFT-002 → DRAFT-003; this is a finite commissioning gate, not a permanent manual workflow. |
| G8 — Autonomous scheduled publication | After the one-time DRAFT-003 go-live gate, each eligible comment is automatically written under its exact post during normal scheduled runs. Store confirmed comment ID, verified clickable URL, timestamp, text hash and idempotent write receipt on the same pair record. | DRAFT-003 + EXP-002 quality gate + one-time owner enablement → VK-003. |
| G9 — Scheduled unattended operation and reporting | **Schedule configuration is currently UNKNOWN.** Qualify the selected platform's supported scheduling capability and current Main configuration; reuse an existing schedule or apply the smallest native schedule configuration for multiple source sweeps per day. Each cycle resumes from checkpoint, publishes eligible comments autonomously, and emits POST→PUBLISHED COMMENT links plus counts, abstentions, failures, latency and usage/cost. No custom queue/daemon/service and no owner approval per item/run. | VK-003 scheduler qualification/configuration + Main checkpoint → PROD-001. |
| G10 — Optional read-only comment-context extension | Only when separately enabled, positive registry rows may trigger authorized reads of existing comments/nested replies. This is not required for writing the pipeline's own supplemental comments. | VK-001 → VK-002; optional. |
| G11 — Repeatable autonomous product | At least two sequential normal Main cycles on the expanding source set; four accepted screening callers; useful-evidence screening; quality-accepted comment generation; one-time commissioning/go-live receipt; multiple scheduled runs per day; durable POST→PUBLISHED COMMENT reports with real clickable URLs; accurate metrics and no duplicate comments. | PROD-001 consumes SCREEN-001, LIVE-001, DRAFT-002/003, VK-003 and existing scheduler evidence. |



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
       -> FIOO-011: one separate ordinary hosted Gemma same-turn Main result
  FIOO-002/004/012 in events-bot-new remain read-only source references only.
          each uses existing client/handler/controller and shared CLI;
          zero-cost guarded send only; no provider probes or paid inference.

LIVE AUTONOMOUS PRODUCT PATH — FRESH REAL SOURCES
  Supported Main/platform scheduler (configuration currently UNKNOWN; qualify/reuse
  or apply the smallest native schedule) triggers multiple source sweeps per day.
  Existing Main monitor/crawler + expanding source registry then acquires fresh
  originals, preserving source/page/wall/post identity.
       -> SCREEN-001: filter + four independent screening callers
       -> only posts with real, useful RKB historical evidence qualify
       -> LIVE-001: Gemini Live writes a clear, specific, grounded, useful
          supplementary historical comment for each eligible post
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
- Fresh official DevCoveer Kaggle CLI reads on 2026-12-30 used project `rkb-comment`, profile `zigomaro`, cwd `/home/dev/projects/rkb-comment`: Main 154177798 and PG Lab 155273942 both returned `KernelWorkerStatus.COMPLETE`. Main listed five monitor outputs dated 30-Dec 10:58 UTC; PG Lab listed thirteen PG/CLI/OpenCode outputs dated 29-Dec 18:48 UTC. These are separate component output sets, not co-location evidence.
- The current published Dataset still lists the exact PostgreSQL blob consumed by PG Lab v23: `pg-3eb13d3d20de2115a8c14f0034abea4d6a3ff592baaf6e7c1abb241bee0f6ada.blob`, 9,315,246,080 B. Dataset freshness is not the current integration blocker.
- Main's accepted v37 run had 20 RKB searches planned / 0 actual and ten `local_rkb_reader_not_bound` audit rows. Current monitor output and PG Lab output remain separate; no same-kernel integrated runtime is accepted.
- Main PR #12 and provider/CLI support PRs remain candidates where not merged/deployed. Supporting task DONE means scoped code/tests are accepted, not that those sources are present in the final Notebook/runtime.
- RKB-INT-001 has been retired as a live task; its history remains in its packet. The /44 correlation closes a source-to-bundle-to-inner-run uncertainty only; it does not prove a monitor-native call or two independent cycles.
- FIOO-005 is an independently executable read-only topology investigation. FIOO-013 has completed delivery of the accepted handler/test blobs to RKB `main`; FIOO-014 supplies the separate RKB-owned structured provider-client package. Standard Gemini and hosted Gemma remain separate outcomes FIOO-010 and FIOO-011; each must prove its own Main import/dependency delivery, same-turn result and strict zero-cost controller accounting. FIOO-009 remains a separate ordinary-run provider-availability investigation; do not use it as a blanket gate.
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

One final production runtime, default target Main kernel 154177798; one Dataset-backed read-only PostgreSQL data plane; one provider-neutral RKB CLI; four mandatory screening callers: OpenCode, standard Gemini GenerateContent, hosted Gemma GenerateContent and Gemini Live. The crawler acquires fresh posts from the configured and expanding set of real public VK sources on the existing schedule several times per day. Positive posts qualify for a comment only when actual RKB evidence contains useful historical information that can supplement the exact post. Gemini Live produces a clear, well-written, specific, factual, justified, useful and complementary comment. Commissioning initially demonstrates live POST→COMMENT-DRAFT pairs; several real iterations and one explicit pipeline-level owner acceptance transition the system to autonomous production. After go-live, the system writes eligible comments without per-pair/per-cycle approval and reports POST→PUBLISHED COMMENT pairs with actual VK comment IDs and verified clickable URLs. The 30–50 EXP sample is a separate screening benchmark. No reply generation. DB/Dataset writes=0, raw secrets exposed=0. Existing rate limits, idempotency, exact post association and uncertain-write reconciliation are mandatory. No permanent second data plane, bridge, MCP/HTTP/socket transport, second DB/CLI/controller, queue, daemon or service.

## Dispatch and completion

- RKB-RUN-001 is SUPERSEDED. Preserve the already-started Main version `/38` as a legacy observation; observe it to terminal once if needed, but do not launch another unchanged Notebook run.
- METRIC-001 is NO_CHANGE: accepted v37 raw JSON and Notebook source were directly re-read/hash-verified, v38 terminal evidence is supplementary, and the candidate→audit join plus logical/physical denominators are reconciled. Exact expired-claim row identities remain UNKNOWN under the protected `secret_path` boundary; G1 explicitly preserves such protected facts as UNKNOWN. No unchanged Kaggle run is authorized.
- TUNE-001 remains DRAFT: METRIC-001 found no demonstrated parameter bottleneck. Reopen only if new measured evidence supports a falsifiable treatment/control hypothesis.
- When TUNE-001 or another implementation packet becomes READY, use the mandatory immediate task-specific Launcher start on desktop/Маяк in that same window. No future-dated preclaims or self-execution substitution.
- Product completion requires PROD-001's actual two-cycle Main acceptance, all four screening callers, real monitor-derived POST→COMMENT pairs, one-time owner acceptance of the pipeline after several commissioning iterations, autonomous scheduled runs multiple times per day, and VK-003's idempotent POST→PUBLISHED COMMENT report with exact comment IDs/verified clickable URLs. There is no per-pair or per-run owner approval in the production operating model. Task count, stale output, mocks, PRs or provider status are not completion.


## 2026-12-30 — explicit blind gold-label producer in G5

The previous graph described protocol design and paired live calibration but did not assign a task to create the adjudicated gold-label artifact that EXP-002 explicitly requires before provider calls. `RKB-EXP-005` now owns that bounded pre-call deliverable. It depends only on the frozen EXP-001 method and the actual EXP-003 validated corpus, allowing annotation to proceed as soon as the corpus is ready even if one of the three live callers remains unqualified. No new runtime or data service is introduced.
