## CURRENT OWNER ARCHITECTURE HOLD — 2026-12-30 — do not dispatch before PIPE-001 runtime selection

**Lifecycle: DRAFT / HELD / NOT READY.** The final product requires one integrated production runtime, but the PIPE-001 sponsor has not yet pinned the final kernel ID. Main 154177798 is the natural first candidate because it owns the monitor; PG Lab 155273942 is the proven retrieval/debug baseline. Do not dispatch or implement this old Main→PG-Lab transfer while the target remains unselected.

RKB-INT-001 (docs/operations/tasks/RKB-INT-001-single-runtime-main-dataset-cli-convergence.md) is the candidate implementation packet, but it also remains DRAFT until PIPE-001 sponsor records the selected kernel and integration plan. If the sponsor accepts a one-runtime topology, supersede PIPE-002 explicitly and move forward with INT-001. If the sponsor records a different supported topology, reconcile the dependency graph before any implementation.

No HTTP, MCP, socket, second DB, kernel_sources, remote CLI gateway or new queue is permitted. Preserve the historical packet below as attempt/evidence history; no existing cross-kernel route is accepted, and no final kernel choice is yet established. Do not dispatch, change code or start Kaggle work from this packet until PIPE-001 sponsor reconciliation.

---

# RKB-PIPE-002 — Implement the evidenced Main-to-PG-Lab artifact handoff

**Task ID:** RKB-PIPE-002  
**Problem Key:** main.pg-lab-evidence-handoff  
**Task type:** NOTEBOOK_CODE / P0  
**Status:** DRAFT / HELD — not READY; do not dispatch or implement unless PIPE-001 sponsor explicitly records a need for a supported cross-kernel route. If a single-runtime topology is accepted, supersede this packet.  
**Role sponsor:** Global Driver  
**Dependencies:** PIPE-001 architecture and supported-route decision; MAIN-005 monitor investigation (NO_CHANGE for code, not product acceptance); PG-001 accepted PG Lab data plane.  
**Targets:** Main kernel 154177798 and PG Lab kernel 155273942.

## Outcome

A qualifying original post selected by Main can reach the existing PG-Lab-native handler with exact original text, native VK IDs, permalink, timestamp, media references and source provenance; the PG-Lab handler can invoke its local shared CLI and correlate the evidence result to the same post.

## Hard entry condition

PIPE-001 must identify an existing supported artifact/handoff capability, exact source/runtime owners, operation, identity/freshness semantics and failure behavior. Do not implement an imagined channel. If none exists, keep this task DRAFT and return the product architecture constraint to the owner. No HTTP/MCP bridge, socket, second DB, kernel_sources, local Dataset copy or new queue.

## Execution

Pin the existing mechanism and its source/runtime contract. Define minimum payload: immutable batch/run ID, candidate ID, VK owner/post IDs, permalink, full original text, timestamp, source/community ID, available media references, acquisition receipt, screen eligibility/version and integrity digest. Specify duplicate, stale, partial, missing-artifact and receiver-ack semantics using only the existing mechanism. Implement only proven producer/consumer changes in existing Main/PG Lab source and Notebooks. Push changed Notebook candidates and run both kernels. Debug actual Kaggle producer artifact creation, transfer/availability, receiver visibility, checksum/identity match, stale/partial/duplicate cases, logs and final output readback. Verify each accepted post maps to exactly one receiving candidate.

## Mandatory Kaggle execution

Required in both kernels: changed Main 154177798 and receiving PG Lab 155273942, latest Dataset remains attached in PG Lab. Capture official push/version/run receipts and real debug logs. No DevCoveer data copy.

## Acceptance

One real eligible post batch crosses the pinned existing mechanism; exact original text/IDs/permalink/source receipt/batch ID/digest match at both ends; duplicate/stale/partial cases are distinguished; PG Lab queries the already-mounted Dataset with the existing CLI; zero DB/VK writes; official Kaggle readback proves the behavior. No new transport/service/queue.

## Closure

DONE only when the existing mechanism is pinned and changed runtime behavior is exercised and read back in both Kaggle kernels. If no supported path is found, this task is not executable and must not be forced into READY.
