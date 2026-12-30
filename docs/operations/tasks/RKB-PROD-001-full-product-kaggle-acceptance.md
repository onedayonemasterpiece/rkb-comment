# RKB-PROD-001 — Final end-to-end RKB Comments product acceptance

**Task ID:** RKB-PROD-001  
**Problem Key:** product.monitor-to-owner-reviewable-draft  
**Task type:** RUNTIME_DELIVERY / P0  
**Status:** DRAFT — final acceptance gate; not dispatchable until upstream dependencies are accepted.  
**Role sponsor:** Global Driver / Product Value Owner  
**Dependencies:** RKB-INT-001; FIOO-008; EXP-002; SCREEN-001; VK-002; DRAFT-001/002; all supporting code present in exact tested revisions. PG-001 is a temporary baseline. PIPE-002 is superseded.  
**Target:** one integrated production runtime, with exact kernel ID pinned by PIPE-001 sponsor before PROD-001 becomes READY. Main kernel 154177798 is the natural first candidate; PG Lab 155273942 is the current retrieval/debug baseline. Do not assume either is the final target.

## Outcome

During normal monitoring the owner receives a fresh shortlist and can review a complete evidence-backed comment for a suitable post or a reply to one exact existing comment. The chain is traceable to original VK IDs, real RKB passage/source IDs and run receipts. The system never publishes to VK automatically.

## Entry conditions

All dependencies are DONE with exact source/runtime pins; latest Dataset is attached and queried read-only inside the PIPE-001-selected final kernel; OpenCode, standard Gemini and hosted Gemma each have independent live same-turn receipts from that same selected runtime; no cross-kernel handoff is used; public comment read is authorized through the existing identity-preserving route; output schema and no-publication behavior are implemented.

## Acceptance run

Pin the Notebook SHA and Dataset input identity for the PIPE-001-selected final kernel; push only a changed reviewed candidate through official Kaggle. In the PIPE-001-selected kernel, open Dataset PostgreSQL read-only; run several real RU/DE/EN shared-CLI queries; prove independent OpenCode, Gemini and Gemma same-turn calls with controller accounting and real passages/source IDs/pages; collect a fresh monitor/crawler cycle and persist original IDs/checkpoints; screen the same real posts under the calibrated rule; read comments on one positively screened post through the authorized read-only route and verify exact thread/comment identity and pagination; persist one actual post-comment draft and one reply draft targeting one exact comment; expose both to owner review without a VK write. In a separate official operation read back outputs/checkpoint and verify idempotency, review status, partial semantics and recovery. Complete at least two consecutive normal monitoring cycles proving freshness, no duplicates and crawler progress under item-level errors. Debug failures inside the same Main Kaggle runtime, preserve logs/inner status/output, fix only demonstrated causes and rerun the distinguishing case.

## Mandatory Kaggle execution

Required across both real kernels. Preserve exact Notebook SHA-256, Kaggle version/run ID, kernel ID, inner status, logs, output names/bytes/SHA-256, Dataset identity, request/response IDs, controller accounting and passages/source IDs. Actual debugging happens inside Kaggle; local tests are supplementary.

## Safety

DB/SQL writes 0; VK post/comment/reply writes 0; raw secrets exposed 0. No direct-key bypass, new controller, cross-kernel bridge, MCP/HTTP/socket transport, second CLI, queue, daemon or service. The single PostgreSQL/CLI runtime is the PIPE-001-selected final kernel; Main 154177798 is only the first candidate to assess. UR-025 and provider budgets remain unchanged. Do not merge/deploy as substitute for Kaggle acceptance.

## Closure

DONE only when all gates pass with exact Git, Notebook and Kaggle receipts, logs, hashes and independent readback.
