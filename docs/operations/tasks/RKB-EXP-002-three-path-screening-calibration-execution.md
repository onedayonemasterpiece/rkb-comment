# RKB-EXP-002 — Execute paired three-path screening calibration in Kaggle

**Task ID:** RKB-EXP-002  
**Problem Key:** screening.three-path-live-calibration  
**Task type:** RUNTIME_DELIVERY / P1  
**Status:** DRAFT — not dispatchable until EXP-001 freezes the corpus/label protocol and all three required live callers are accepted.  
**Role sponsor:** FQO  
**Dependencies:** EXP-001; FIOO-008; PG-001; PIPE-002 if the gold corpus must cross the Main/PG Lab boundary.

## Outcome

Choose the production post-screening route using paired evidence about candidate yield, recall, false negatives, abstention, evidence support, latency and controller-accounted cost on the same verified posts.

## Entry conditions

EXP-001 freezes a reproducible consecutive 30–50 verified-original-post corpus, labels/adjudication and request-count/stop rules. OpenCode, standard Gemini GenerateContent and hosted Gemma GenerateContent each have accepted native same-turn source-backed paths; FIOO-008 proves Gemini and Gemma. Existing controller policy permits measured calls; 50 actual generations per mode is an upper bound, not an entitlement. Any stricter limit wins. Corpus movement uses only the supported route established by PIPE-001/002.

## Execution and Kaggle debugging

Run each same post through all three callers with equivalent instructions, identical RKB evidence availability and common output schema. Count logical post×mode separately from physical model generations, tool follow-ups, retries, CLI calls and costs. Preserve positive/negative/uncertain/abstain decisions and immutable UR-025. Audit false negatives with stratified independent adjudication. Report precision/recall, false-negative rate, evidence fidelity, validity, abstention, latency, request count and controller usage/cost by mode. Inspect real Kaggle logs and outputs; distinguish model quota, malformed output, controller, CLI and PostgreSQL errors. Produce a defensible production-mode recommendation.

**Mandatory Kaggle:** Main 154177798 supplies the real monitor-produced corpus; PG Lab 155273942 executes provider handlers and mounted Dataset/CLI. Official changed Notebook push/run, real generations, logs, outputs and independent readback are required. Mock/offline replay is supporting evidence only.

## Acceptance

All three required modes compared on the same 30–50 posts (or fewer if stricter controller limits require it, with reason and adjusted denominators); all generations/retries/tool turns/CLI calls/usage/errors accounted; false negatives and uncertain candidates reviewed; UR-025 unchanged; exact Kaggle SHA/version/run and output hashes read back. An unavailable route is UNKNOWN, not a zero-quality score.

## Closure

DONE only with paired live results, complete denominators, false-negative review and a defensible selection rule.
