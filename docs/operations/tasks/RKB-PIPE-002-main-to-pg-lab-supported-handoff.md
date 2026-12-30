## CURRENT OWNER ARCHITECTURE CORRECTION — 2026-12-30 — SUPERSEDED by single-runtime convergence

**Lifecycle: SUPERSEDED.** The final product target is one integrated production runtime in Main kernel 154177798. PG Lab 155273942 is a temporary development/debug baseline, not a permanent PostgreSQL/CLI endpoint. A Main→PG-Lab transfer is therefore not a required product capability and this implementation must not be made READY, dispatched, or implemented.

The successor convergence task is RKB-INT-001 (docs/operations/tasks/RKB-INT-001-single-runtime-main-dataset-cli-convergence.md). It attaches the latest Dataset, opens PostgreSQL read-only and runs the existing shared CLI in the same Main Kaggle runtime as the monitor and native callers. RKB-PIPE-001 remains an active read-only architecture synthesis; use any relevant findings as evidence, but do not add a cross-kernel bridge or keep PIPE-002 as a dependency.

No HTTP, MCP, socket, second DB, kernel_sources, remote CLI gateway or new queue is permitted. Preserve the historical packet below as attempt/evidence history; this supersession does not claim that a supported cross-kernel artifact route was found or that the integrated Main runtime is accepted. Actual acceptance is owned by RKB-INT-001 and then RKB-PROD-001, with real Kaggle push/run/debug/readback in Main 154177798.

---

# RKB-PIPE-002 — Implement the evidenced Main-to-PG-Lab artifact handoff

**Task ID:** RKB-PIPE-002  
**Problem Key:** main.pg-lab-evidence-handoff  
**Task type:** NOTEBOOK_CODE / P0  
**Status:** DRAFT — conditional; not READY until PIPE-001 proves and pins an existing supported handoff contract.  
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
