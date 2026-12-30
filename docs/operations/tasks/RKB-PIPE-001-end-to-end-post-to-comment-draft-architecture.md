## CURRENT OWNER CORRECTION — 2026-12-30 — three required text callers; Gemini Live optional

The core end-to-end product has three required inference callers: OpenCode, standard Gemini GenerateContent and hosted Gemma GenerateContent. Gemini Live is an optional independent audio/transcription experiment, not part of mandatory text screening or a P0 prerequisite. This supersedes conflicting lower four-mode/Live-required wording in this packet. Post-qualified comment scan, RKB evidence, draft and owner-review requirements remain unchanged.

# RKB-PIPE-001 — End-to-end architecture from monitoring to reviewable comment drafts

**Task ID:** RKB-PIPE-001  
**Problem Key:** pipeline.postscreen-comment-reply-to-review  
**Normalized problem:** The product needs one integrated, evidence-backed architecture and implementation roadmap covering collection through post screening, comment-thread analysis and owner-reviewable comment/reply drafts.  
**Task type:** INVESTIGATION  
**Priority:** P1  
**Status:** DISPATCHED — original Launcher attempt is `needs_review`; delivery/execution UNKNOWN; chat_id is null; reconcile this exact attempt before any restart; no further submission is permitted. 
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
