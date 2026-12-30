# RKB-SCREEN-001 — Integrate recall-first post screening and ranked shortlist

**Task ID:** RKB-SCREEN-001  
**Problem Key:** screening.monitor-to-ranked-shortlist  
**Task type:** NOTEBOOK_CODE / P0  
**Status:** DRAFT — not READY until runtime handoff, live provider proof and paired calibration pin executable contracts.  
**Role sponsor:** Global Driver; FQO quality review  
**Dependencies:** MAIN-001 locator baseline; existing Main monitor; PG-001 shared CLI; FIOO-008 live Gemini/Gemma; PIPE-002 supported handoff; EXP-002 calibrated decision rule; EXP-001 corpus/labels.  
**Targets:** Main 154177798; PG Lab 155273942 only through the supported, evidenced handoff.

## Outcome

Each monitoring cycle yields a fresh, auditable shortlist of original VK posts for which useful comments are supportable by RKB evidence, with original identity, screening result/reason, uncertainty, selected model route and source provenance.

## Implementation

Reuse Main's existing candidate, SQLite/checkpoint and outbox schema before adding fields. Integrate the accepted recall-first and calibrated three-caller decision contract; preserve uncertain cases and immutable UR-025 (decision=keep, history_relevance=strong, historical_anchor=strong, regional_relevance=explicit/implicit/comparison, commentability=high, media_unverified=false). Store exact original text/permalink/native IDs/capture receipt, inference model/mode, reason/abstention, RKB invocation and passage/source references. Rank only after eligibility/evidence quality; use reach/diversity secondarily, never invented hard thresholds. Keep crawler progressing when one provider errors; failures remain item-local. Add tests for IDs/dedup, partial inference, unavailable provider, evidence absent/present, UR-025 and checkpoint continuity.

**Mandatory Kaggle:** push a changed Main Notebook and run kernel 154177798 against real monitor inputs; also run PG Lab 155273942 where provider/CLI executes. Capture SHA/version/run, inner status, logs, checkpoint/SQLite/output hashes and independent readback. Debug actual provider/controller/CLI failures in the relevant Kaggle runtime; DevCoveer tests alone are insufficient.

## Acceptance

Fresh Main run advances monitor/crawler and produces persisted screening decisions for positive, negative, uncertain and unavailable-provider cases; every decision links to exact source, real RKB passages or explicit abstain/error; deterministic ranking; UR-025 unchanged; item-level failure isolation; output readback proves freshness/correlation; DB/VK writes 0.

## Closure

DONE only after focused tests and a changed real Kaggle Main run (plus PG Lab when applicable) prove integrated screening and persistence.
