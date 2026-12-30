# RKB-PROD-001 — Final end-to-end RKB Comments product acceptance

**Task ID:** RKB-PROD-001  
**Problem Key:** product.monitor-to-owner-reviewable-draft  
**Task type:** RUNTIME_DELIVERY / P0  
**Status:** DRAFT — final acceptance gate; not dispatchable until upstream dependencies are accepted.  
**Role sponsor:** Global Driver / Product Value Owner  
**Dependencies:** PG-001; FIOO-008; PIPE-002; EXP-002; SCREEN-001; VK-002; DRAFT-002; all supporting code present in exact tested revisions.  
**Targets:** Main kernel 154177798; PG Lab kernel 155273942.

## Outcome

During normal monitoring the owner receives a fresh shortlist and can review a complete evidence-backed comment for a suitable post or a reply to one exact existing comment. The chain is traceable to original VK IDs, real RKB passage/source IDs and run receipts. The system never publishes to VK automatically.

## Entry conditions

All dependencies are DONE with exact source/runtime pins; latest Dataset is mounted and queried read-only in PG Lab; OpenCode/Gemini/Gemma each has an independent live same-turn Dataset-backed receipt; only the existing supported Main-to-PG-Lab handoff is used; public comment read is authorized through the existing route; output schema and no-publication behavior are implemented.

## Acceptance run

Pin Main/PG Lab Notebook SHAs and Dataset input versions; push only changed reviewed candidates through official Kaggle. Run PG Lab 155273942: several real RU/DE/EN CLI queries plus independent OpenCode, Gemini and Gemma same-turn calls, controller accounting, source/passage evidence. Run Main 154177798: fresh monitor/crawler and persisted IDs/checkpoints. Pass one eligible post through the existing supported Main-to-PG-Lab handoff and verify payload identity/digest. Apply calibrated screening. Read comments on a positive post through the authorized read-only route, verify thread pagination/identity and select a useful comment. Persist one actual post-comment draft and one actual reply draft with real Dataset evidence. In a separate official operation read back outputs/checkpoints and verify idempotency, review status, partial semantics and recovery. Complete at least two consecutive controlled/natural monitoring cycles proving freshness, no duplicates and crawler progress under item-level errors. Debug failures inside Kaggle, preserve logs/inner status/output, fix only demonstrated causes and rerun the distinguishing case.

## Mandatory Kaggle execution

Required across both real kernels. Preserve exact Notebook SHA-256, Kaggle version/run ID, kernel ID, inner status, logs, output names/bytes/SHA-256, Dataset identity, request/response IDs, controller accounting and passages/source IDs. Actual debugging happens inside Kaggle; local tests are supplementary.

## Safety

DB/SQL writes 0; VK post/comment/reply writes 0; raw secrets exposed 0. No direct-key bypass, new controller, local Dataset copy, Main-local PG, MCP/HTTP bridge, second CLI, queue, daemon or service. UR-025 and provider budgets remain unchanged. Do not merge/deploy as substitute for Kaggle acceptance.

## Closure

DONE only when all gates pass with exact Git, Notebook and Kaggle receipts, logs, hashes and independent readback.
