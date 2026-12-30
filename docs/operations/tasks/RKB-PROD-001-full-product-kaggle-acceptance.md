# RKB-PROD-001 — Final end-to-end RKB Comments product acceptance

**Task ID:** RKB-PROD-001  
**Problem Key:** product.monitor-to-positive-candidate-registry  
**Task type:** RUNTIME_DELIVERY / P0  
**Status:** DRAFT — final acceptance gate; not dispatchable until upstream dependencies and operational evidence are accepted.  
**Role sponsor:** Global Driver / Product Value Owner  
**Core dependencies:** RKB-INT-000 (owner-approved runtime selection); RKB-INT-001; FIOO-008; EXP-002; SCREEN-001; METRIC-001; and TUNE-001 only when a measured parameter hypothesis warrants it (otherwise evidence-backed NO_CHANGE); all exact source/runtime revisions. **Optional extension:** VK-001 → VK-002 only when positive-post comment/thread context is enabled; it is not a blocker for core positive-candidate-registry acceptance. RKB-RUN-001's repeat-only run series is SUPERSEDED and is not a dependency. DRAFT-001 and DRAFT-002 are SUPERSEDED and are not dependencies.  
**Target:** one integrated production runtime, with exact kernel ID pinned by PIPE-001 sponsor. Main 154177798 remains the first candidate to assess; PG Lab 155273942 is the retrieval/debug baseline only.

## Outcome

During normal monitoring the product produces a fresh, durable registry of original VK posts that passed the positive screen and have auditable RKB support. For each such positive post, the product may attach a bounded read-only snapshot of its exact comments/nested replies. The owner or a separate downstream workflow can inspect/use the registry; ChatGPT comment authoring and draft/reply generation are not part of this product.

## Entry conditions

All core dependencies are accepted with exact source/runtime pins; the latest Dataset is attached and queried read-only inside the INT-000-selected kernel; OpenCode, standard Gemini and hosted Gemma each have independent live same-turn receipts from that same runtime; the positive candidate registry is persisted and idempotent; METRIC-001's counter/denominator contract is accepted; and any TUNE-001 experiment is completed or evidence-backed NO_CHANGE where a measured parameter bottleneck exists. If the optional comment-context extension is enabled, VK-001's public read route must be authorized and VK-002 must prove positive-registry-only reads. Every Kaggle execution during development must accompany a value-bearing functional integration, instrumentation/debug fix or predeclared experiment, carrying forward previously accepted compatible components.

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
