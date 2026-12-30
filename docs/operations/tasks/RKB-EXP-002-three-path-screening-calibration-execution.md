# RKB-EXP-002 — Execute paired three-path screening calibration in the selected Kaggle runtime

**Task ID:** RKB-EXP-002  
**Problem Key:** screening.three-path-live-calibration  
**Task type:** RUNTIME_DELIVERY / P1  
**Status:** DRAFT — not dispatchable until EXP-001 freezes the corpus/label protocol, INT-001 integrates the one selected runtime, and all three required live callers have accepted same-turn paths.  
**Role sponsor:** FQO  
**Dependencies:** EXP-001; EXP-003; INT-001; FIOO-008; accepted OpenCode same-turn path; current shared-controller policy and budgets.

## Outcome

Choose the production post-screening route using paired evidence about candidate yield, recall, false negatives, abstention, evidence support, latency and controller-accounted cost on the same verified posts. Preserve UR-025 and uncertainty semantics; calibration does not authorize hard-rejects or threshold changes without denominator-backed false-negative review.

## Entry conditions

- EXP-003 has validated and committed 30–50 consecutive original posts as `verified_post`, or a smaller corpus is explicitly justified by the exact source's available consecutive sequence.
- EXP-001 has frozen the exact corpus SHA, sequence manifest, label/adjudication procedure, request-count/stop rules and denominators.
- INT-001 has integrated the latest Dataset-backed read-only PostgreSQL, shared CLI and monitor in the single INT-000-selected runtime.
- OpenCode native tool, standard Gemini GenerateContent and hosted Gemma GenerateContent each have accepted real same-turn Dataset-backed calls through the same shared CLI. Gemini/Gemma must use the existing shared controller; the controller's stricter configured policy always overrides the proposed ceiling.
- The validated corpus artifact and its source/continuity receipt have an explicit supported input path into the selected runtime. Use that single-runtime input path; no Main→PG-Lab handoff, PIPE-002 or cross-kernel transport is a dependency.

## Execution and Kaggle debugging

Run each same post through all three callers with equivalent instructions, identical RKB evidence availability and a common output schema. Count logical post×mode separately from physical model generations, tool follow-ups, retries, CLI calls and costs. Preserve positive/negative/uncertain/abstain decisions and immutable UR-025. Audit false negatives with stratified independent adjudication. Report precision/recall, false-negative rate, evidence fidelity, validity, abstention, latency, request count and controller usage/cost by mode.

All three runs/paths execute in the same INT-000-selected final runtime against the same SHA-pinned corpus and latest Dataset. Inspect real Kaggle logs and outputs; distinguish model quota, malformed output, controller, CLI and PostgreSQL errors. Produce a defensible production-mode recommendation. Debug only observed failures and read back the exact same-run receipts/outputs/checkpoints. Mock/offline replay is supporting evidence, not acceptance.

## Acceptance

All three required modes are compared on the same 30–50 verified posts (or fewer if stricter source/controller limits require it, with reason and adjusted denominators); all generations/retries/tool turns/CLI calls/usage/errors are accounted; false negatives and uncertain candidates are reviewed; UR-025 remains unchanged; exact selected-kernel Notebook SHA, corpus SHA, Dataset identity, operation/run IDs and output hashes are independently read back. An unavailable route is UNKNOWN, not a zero-quality score.

## Closure

DONE only with paired live results, complete denominators, false-negative review and a defensible selection rule. This task does not select or mutate the final kernel; INT-000/INT-001 own that target decision/integration. No cross-kernel bridge, second runtime or transport may be introduced.
