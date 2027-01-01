## CURRENT OWNER CORRECTION — 2027-01-01 — owner-visible end-to-end funnel metrics are a final acceptance dependency

Final PROD-001 acceptance must consume RKB-METRIC-003 in addition to the existing metric-integrity work. Every accepted normal Main cycle must provide the owner-readable `pipeline-funnel.md` and machine-readable `pipeline-funnel.json`, tied to the exact run receipt/audit and showing the complete source→crawler→wall→filter→model→RKB evidence→shortlist→draft→publication funnel. It must expose source-roster before/after counts and community/profile growth deltas, per-model attempts/results, evidence provenance, denominators, and truthful `not_reached/not_implemented/unavailable/unknown` states. Raw counters in a large receipt without an owner-readable report do not satisfy this requirement.

Google Gemini and Google Gemma share one parameterized GenerateContent caller. Their acceptance remains separate, but when both are eligible they must be exercised in one changed Main revision/run; the paired same-original test is lab-only under EXP-002. No standalone per-model Main runs.

---

## CURRENT OWNER CLARIFICATION — 2027-01-01 — lab-only four-way fan-out, one production provider per post

All four inference options must be independently accepted and available as potential routes. A production post is processed by exactly one selected backend, which owns screening, shared RKB CLI research and the optional comment draft. OpenCode is first while its existing free allowance is admitted; Gemini Live is next; standard Gemini and Google Gemma form the reserve tier, with their relative order determined by EXP-002 evidence. Only the EXP-002 laboratory compares all four on the same post. Valid review/abstention is terminal; fallback is allowed only on definitive pre-send or terminal accounted unavailability, never an ambiguous potentially billed result. Gemini Live is one persistent interaction per post with repeated model-directed CLI calls and matching results in the same session.

---
## OWNER DIRECTIVE — 2026-12-31 — owner-directed retirement of INT-001 and single-registry atomic split — final acceptance consumes atomic task outcomes

RKB-PROD-001 remains the final P0 product acceptance; RKB-INT-001 is not active. The final gate consumes distinct outcomes: MAIN-009; independent provider capability results MAIN-010/FIOO-010/FIOO-011/FIOO-015; FIOO-018 Live multi-tool handler; RKB-INFER-001 one-provider-per-post routing; EXP-002 four-way lab calibration on its separate validated 30–50-post benchmark; SCREEN-001 routed positive registry; LIVE-001 draft from the selected runner; DRAFT-002 provider-attributed POST→COMMENT-DRAFT pairs; DRAFT-003 finite commissioning; VK-003 autonomous scheduled publication/link registry; and METRIC-001 revalidation. Lab fan-out does not imply production fan-out. EXP-004→003→005 supply the benchmark sample/labels for EXP-002. VK-001→VK-002 remain optional read-only comment/thread context, distinct from the product's own approved comment write.

Acceptance is two consecutive normal cycles in the single Main runtime over the expanding real source set. The accumulating post→draft pair list is the operational real corpus; it is not the fixed EXP-004 sample. After one-time pipeline acceptance and go-live enablement, VK-003 automatically writes each eligible comment under its exact post and stores actual comment IDs/verified URLs on the same pair records; no per-pair approval. Each atomic input must have its own task packet and evidence; no task can stand in for another.

---

# RKB-PROD-001 — Final end-to-end RKB Comments product acceptance

**Task ID:** RKB-PROD-001  
**Problem Key:** product.autonomous-historical-comment-pipeline  
**Task type:** RUNTIME_DELIVERY / P0  
**Status:** DRAFT — final acceptance gate; not dispatchable until upstream dependencies and operational evidence are accepted.  
**Role sponsor:** Global Driver / Product Value Owner  
**Core dependencies:** RKB-MAIN-009; RKB-MAIN-010; RKB-FIOO-010; RKB-FIOO-011; RKB-FIOO-015; RKB-FIOO-018 Live multi-tool same-session handler; RKB-INFER-001 per-post route; EXP-002 lab four-caller calibration (EXP-004→003→005 benchmark sample/labels; EXP-001/EXP-007 protocol); SCREEN-001 routed positive registry; LIVE-001 selected-runner draft; DRAFT-002 pair persistence; DRAFT-003 finite commissioning; VK-003 gated publication/link registry; METRIC-001 same-run revalidation. METRIC-002/TUNE-001 only if newly warranted. Optional read-only context: VK-001→VK-002. RKB-INT-000 target choice is closed (Main `154177798` is default); no owner kernel vote remains. RKB-RUN-001 and DRAFT-001 are not dependencies; DRAFT-002 is a required output dependency.  
**Target:** one integrated production runtime in Main kernel `154177798` by default; PG Lab `155273942` is a retrieval/debug component baseline only. Reconsider Main only on fresh technical infeasibility evidence or an explicit owner direction change.

## Outcome

During normal monitoring the crawler continuously acquires fresh originals from its expanding real public VK source set. For each production post, exactly one selected provider screens, researches through the shared RKB CLI and produces the optional draft; all four options are independently qualified, but the same operational post is not fanned out. EXP-002 alone performs four-way same-post laboratory comparison. Only posts with genuinely useful RKB context become POST→COMMENT-DRAFT pairs. That accumulating live pair list is the commissioning corpus. The owner checks overall pipeline quality across several real iterations and gives one explicit pipeline-level acceptance. After one-time go-live enablement, VK-003 publishes each eligible comment automatically under its exact post and updates the same pair record with the actual comment ID and verified clickable URL. No per-pair or per-run approval and no reply drafts. Read-only comment/nested-reply context remains optional and separate.

## Entry conditions

All core dependencies are accepted with exact source/runtime pins; the latest Dataset is queried read-only in Main `154177798`; OpenCode, standard Gemini, Google Gemma and Gemini Live each have independent real same-turn receipts; the crawler's live positive candidate registry is durable; the live post→draft pair list is populated and idempotent; DRAFT-003 records the one-time pipeline-level owner acceptance after several real commissioning iterations; EXP-002's separate four-caller benchmark and METRIC-001 revalidation plus RKB-METRIC-003 owner-visible full-funnel reporting are accepted; and VK-003 has published eligible comments autonomously under the production policy with exact persisted comment IDs/verified URLs. Any TUNE-001 experiment is completed or evidence-backed NO_CHANGE if a measured bottleneck warrants it. If the optional comment-context extension is enabled, VK-001's public read route must be authorized and VK-002 must prove positive-registry-only reads. Every Kaggle execution during development must accompany a value-bearing functional integration, instrumentation/debug fix or predeclared experiment, carrying forward previously accepted compatible components.

## Acceptance run

Every Kaggle execution in this acceptance is attached to a value-bearing integrated feature, metric/debug fix or predeclared controlled hypothesis. An unchanged control is allowed only as part of a named experiment, not as a standalone sampling run.

Pin Notebook SHA and Dataset identity for the selected kernel; push only a changed, reviewed candidate through official Kaggle. Execute at least two consecutive normal integrated cycles and capture:
- source polls, profile/community acquisition, wall pages/items, unique originals, duplicate/skipped counts, cursors and checkpoint changes;
- four independently accepted provider capabilities and their shared-controller accounting; exactly one selected production provider per post; safe pre-send fallback receipts; for Live-selected posts, repeated same-interaction tool calls with matching call IDs and CLI invocation IDs; actual passages/source IDs/pages/provenance;
- positive/negative/uncertain screening decisions with correct denominators and a persistent positive post-candidate registry;
- the commissioning POST→COMMENT-DRAFT list sourced from fresh originals in the expanding public feed, with exact RKB provenance and no duplicate pair identities;
- several real commissioning iterations, exact defect/fix evidence and one explicit DRAFT-003 pipeline-level acceptance;
- after one-time VK-003 go-live only: actual published comment IDs, verified canonical clickable comment URLs, published timestamps/content hashes and idempotent write receipts for each eligible published pair;
- evidence that the existing scheduler is configured for multiple source sweeps per day, with last/next cycle and actual unattended successful cycles read back; no new scheduler/daemon/queue is created;
- exact candidate identity, idempotent upsert and independent same-run output/checkpoint readback;
- if the optional comment-context extension is enabled: only-positive-post comment reads, exact comment/nested reply IDs and text, parent identity, page/cursor/total counts and completeness/partial semantics; otherwise verify comment reads remain zero;
- stage latency/failure isolation, output freshness, backlog deltas and validated metric consistency;
- proof that negative/uncertain/unavailable posts trigger zero comment reads, and that no duplicate candidates/threads are created.

For every value-bearing operation, preserve official push/run IDs, inner run ID, exact Notebook SHA, cumulative component set, logs, output names/bytes/SHA-256 and independent readback receipt. Debug actual failing stages inside the selected Kaggle runtime, fix only demonstrated causes and rerun the distinguishing case. A repeat with no source change is admissible only as a necessary named control/repeatability/variance check with a declared comparison and stop criterion; it is not a standalone work item.

## Explicitly out of scope

No reply text or reply-opportunity selection. Comment-draft generation and the commissioning POST→COMMENT-DRAFT list are required outputs. After one-time DRAFT-003 pipeline acceptance and go-live enablement, VK-003 automatically publishes eligible grounded comments without per-pair approval; store the actual VK comment ID and verified direct URL on the same pair record so the owner can inspect it live.

## Safety

DB/Dataset writes 0; VK comment writes 0 during commissioning, then authorized unattended eligible-comment writes only through VK-003 after one-time DRAFT-003 acceptance and enablement; no replies or unrelated VK writes; raw secrets exposed 0. No direct-key bypass, new controller, cross-kernel bridge, MCP/HTTP/socket transport, second CLI, queue, daemon or service. One PostgreSQL/CLI runtime is the PIPE-001-selected final kernel. UR-025 and provider budgets remain unchanged. Do not merge/deploy as substitute for Kaggle acceptance.

## Closure

DONE only when all core gates pass with exact Git, Notebook and Kaggle receipts and independent same-run readback; at least two sequential normal integrated cycles over the expanding real source set are repeatable; the positive registry and owner-review pair list are correct/idempotent; DRAFT-003 records one explicit pipeline-level owner acceptance after several real post→draft commissioning iterations; multiple unattended scheduled runs per day are demonstrated; and VK-003 has autonomously published eligible comments with actual comment IDs and verified clickable URLs independently read back, with no per-pair/per-run owner approvals. If the optional read-only comment-context extension is enabled, its positive-only gating/readback also passes. No reply writes.
