## OWNER DIRECTIVE — 2026-12-31 — owner-directed retirement of INT-001 and single-registry atomic split — final acceptance consumes atomic task outcomes

RKB-PROD-001 remains the final P0 product acceptance, but **RKB-INT-001 is not an active task or dependency**. The final gate consumes distinct accepted outcomes: MAIN-009 (port of the accepted PG Lab data plane into the Main Notebook), MAIN-010 (OpenCode native same-turn Main result), FIOO-010 (standard Gemini same-turn result), FIOO-011 (hosted Gemma same-turn result), EXP-002 paired calibration, SCREEN-001 positive evidence-backed registry and METRIC-001 same-run revalidation. EXP-004 → EXP-003 → EXP-005 provide the actual benchmark corpus and blinded labels that feed EXP-002. METRIC-002/TUNE-001 remain conditional only on a newly demonstrated field-level defect/bottleneck. VK-001 → VK-002 remain optional, never a core dependency unless the owner explicitly enables comment context.

Acceptance remains two consecutive normal cycles in the single Main runtime, each with same-run outputs/checkpoints, correct denominators, durable positive candidates, real latest-Dataset provenance and zero writes. Every atomic input must be accepted from its own task packet and exact evidence; no task can stand in for another. There is no umbrella task status or writer-release condition.

---

# RKB-PROD-001 — Final end-to-end RKB Comments product acceptance

**Task ID:** RKB-PROD-001  
**Problem Key:** product.monitor-to-positive-candidate-registry  
**Task type:** RUNTIME_DELIVERY / P0  
**Status:** DRAFT — final acceptance gate; not dispatchable until upstream dependencies and operational evidence are accepted.  
**Role sponsor:** Global Driver / Product Value Owner  
**Core dependencies:** RKB-MAIN-009 (accepted Main Dataset/PG/shared-CLI data-plane port); RKB-MAIN-010 (OpenCode native same-turn Main result); RKB-FIOO-010 (standard Gemini same-turn Main result); RKB-FIOO-011 (hosted Gemma same-turn Main result); EXP-002 (EXP-004 capture → EXP-003 source/continuity validation; EXP-001 protocol; EXP-005 blinded labels); SCREEN-001 positive evidence-backed registry; METRIC-001 component metric contract revalidated in same-run Main evidence; and METRIC-002/TUNE-001 only if new measured defects or bottlenecks warrant them (otherwise evidence-backed NO_CHANGE). **Optional extension:** VK-001 → VK-002 only when positive-post comment/thread context is enabled; it is not a blocker for core product acceptance. RKB-INT-000 target choice is closed (Main `154177798` is default); no owner kernel vote remains. RKB-RUN-001, DRAFT-001 and DRAFT-002 are not dependencies.  
**Target:** one integrated production runtime in Main kernel `154177798` by default; PG Lab `155273942` is a retrieval/debug component baseline only. Reconsider Main only on fresh technical infeasibility evidence or an explicit owner direction change.

## Outcome

During normal monitoring the product produces a fresh, durable registry of original VK posts that passed the positive screen and have auditable RKB support. For each such positive post, the product may attach a bounded read-only snapshot of its exact comments/nested replies. The owner or a separate downstream workflow can inspect/use the registry; ChatGPT comment authoring and draft/reply generation are not part of this product.

## Entry conditions

All core dependencies are accepted with exact source/runtime pins; the latest Dataset is attached and queried read-only inside Main kernel `154177798` through MAIN-009; OpenCode (MAIN-010), standard Gemini (FIOO-010) and hosted Gemma (FIOO-011) each have independent live same-turn receipts from that same runtime; the positive candidate registry is persisted and idempotent; METRIC-001's counter/denominator contract is accepted; and any TUNE-001 experiment is completed or evidence-backed NO_CHANGE where a measured parameter bottleneck exists. If the optional comment-context extension is enabled, VK-001's public read route must be authorized and VK-002 must prove positive-registry-only reads. Every Kaggle execution during development must accompany a value-bearing functional integration, instrumentation/debug fix or predeclared experiment, carrying forward previously accepted compatible components.

## Acceptance run

Every Kaggle execution in this acceptance is attached to a value-bearing integrated feature, metric/debug fix or predeclared controlled hypothesis. An unchanged control is allowed only as part of a named experiment, not as a standalone sampling run.

Pin Notebook SHA and Dataset identity for the selected kernel; push only a changed, reviewed candidate through official Kaggle. Execute at least two consecutive normal integrated cycles and capture:
- source polls, profile/community acquisition, wall pages/items, unique originals, duplicate/skipped counts, cursors and checkpoint changes;
- three required native caller outcomes and shared-controller accounting, real RKB CLI invocation counts and actual passages/source IDs/pages/provenance;
- positive/negative/uncertain screening decisions with correct denominators and a persistent positive post-candidate registry;
- exact candidate identity, idempotent upsert and independent same-run output/checkpoint readback;
- if the optional comment-context extension is enabled: only-positive-post comment reads, exact comment/nested reply IDs and text, parent identity, page/cursor/total counts and completeness/partial semantics; otherwise verify comment reads remain zero;
- stage latency/failure isolation, output freshness, backlog deltas and validated metric consistency;
- proof that negative/uncertain/unavailable posts trigger zero comment reads, and that no duplicate candidates/threads are created.

For every value-bearing operation, preserve official push/run IDs, inner run ID, exact Notebook SHA, cumulative component set, logs, output names/bytes/SHA-256 and independent readback receipt. Debug actual failing stages inside the selected Kaggle runtime, fix only demonstrated causes and rerun the distinguishing case. A repeat with no source change is admissible only as a necessary named control/repeatability/variance check with a declared comparison and stop criterion; it is not a standalone work item.

## Explicitly out of scope

No automatic or assisted ChatGPT reading of the candidate registry; no generated comment text, reply text, post/comment draft records, model selection of reply targets, owner-review UI/workflow or VK publication. The registry is a product output, not a queue for ChatGPT authoring.

## Safety

DB/SQL writes 0; VK post/comment/reply writes 0; raw secrets exposed 0. No direct-key bypass, new controller, cross-kernel bridge, MCP/HTTP/socket transport, second CLI, queue, daemon or service. One PostgreSQL/CLI runtime is the PIPE-001-selected final kernel. UR-025 and provider budgets remain unchanged. Do not merge/deploy as substitute for Kaggle acceptance.

## Closure

DONE only when all core gates pass with exact Git, Notebook and Kaggle receipts, logs, hashes and independent same-run readback; at least two sequential normal integrated cycles are repeatable and the positive candidate registry is correct. If the optional comment-context extension is enabled, its positive-only gating and complete readback must also pass; otherwise no comment reads are part of core closure.
