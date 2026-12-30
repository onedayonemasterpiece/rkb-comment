# RKB-SCREEN-001 — Integrate recall-first post screening and ranked shortlist

**Task ID:** RKB-SCREEN-001  
**Problem Key:** screening.monitor-to-ranked-shortlist  
**Task type:** NOTEBOOK_CODE / P0  
**Status:** DRAFT — not READY until RKB-INT-001, live provider proof and paired calibration pin executable contracts.  
**Role sponsor:** Global Driver; FQO quality review  
**Dependencies:** MAIN-001 locator baseline; RKB-INT-001 single Main runtime; FIOO-008 live Gemini/Gemma; EXP-002 calibrated decision rule; EXP-001/EXP-003 corpus and labels. PIPE-002 is superseded and is not a dependency.  
**Target:** the single final runtime selected and pinned by the PIPE-001 sponsor. Main kernel 154177798 is the natural first candidate because it owns the monitor; PG Lab 155273942 is the current retrieval/debug baseline. Do not treat either as selected until PIPE-001 records the decision.

## Outcome

Each monitoring cycle yields a fresh, auditable shortlist of original VK posts for which useful comments are supportable by RKB evidence, with original identity, screening result/reason, uncertainty, selected model route and source provenance.

## Implementation

Reuse Main's existing candidate, SQLite/checkpoint and outbox schema before adding fields. Integrate the accepted recall-first and calibrated three-caller decision contract; preserve uncertain cases and immutable UR-025 (decision=keep, history_relevance=strong, historical_anchor=strong, regional_relevance=explicit/implicit/comparison, commentability=high, media_unverified=false). Store exact original text/permalink/native IDs/capture receipt, inference model/mode, reason/abstention, RKB invocation and passage/source references. Rank only after eligibility/evidence quality; use reach/diversity secondarily, never invented hard thresholds. Keep crawler progressing when one provider errors; failures remain item-local. Add tests for IDs/dedup, partial inference, unavailable provider, evidence absent/present, UR-025 and checkpoint continuity.

**Mandatory Kaggle:** push a changed Notebook and run the exact PIPE-001-selected kernel against real monitor inputs and the latest attached Dataset. The provider handlers and shared CLI must execute in this same selected runtime. Capture the exact Notebook SHA, official push/run receipt, inner status, in-Kaggle logs/tracebacks, checkpoint/SQLite/output bytes and hashes, actual model/tool/CLI invocations and independent readback. Debug the actual failing stage inside Main Kaggle; PG Lab 155273942 is only a comparison fixture/runtime, never a substitute. DevCoveer tests alone are insufficient.

## Acceptance

Fresh run in the PIPE-001-selected final kernel advances monitor/crawler and produces persisted screening decisions for positive, negative, uncertain and unavailable-provider cases; every decision links to exact source, real RKB passages or explicit abstain/error; deterministic ranking; UR-025 unchanged; item-level failure isolation; output readback proves freshness/correlation; DB/VK writes 0.

## Closure

DONE only after focused tests and a changed real Kaggle run in the PIPE-001-selected kernel prove integrated screening, retrieval evidence and persistence in the single production runtime.
