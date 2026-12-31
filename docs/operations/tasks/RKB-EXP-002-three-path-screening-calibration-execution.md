## OWNER DIRECTIVE — 2026-12-31 — owner-directed retirement of the retired INT-001 and single-registry atomic split — one task per live caller

The paired calibration task is an experiment on the same validated corpus, not an integration parent. It begins only after the corpus/label artefacts are pinned, the accepted PG Lab data plane has been ported into Main by MAIN-009, and each independent caller task has already proved its own same-turn return. MAIN-010, FIOO-010 and FIOO-011 remain separate caller deliverables and their receipts must not be collapsed into a combined acceptance. This task does not dispatch, repair or hold those caller implementations.

---

# RKB-EXP-002 — Execute paired three-path screening calibration in the selected Kaggle runtime

**Task ID:** RKB-EXP-002  
**Problem Key:** screening.three-path-live-calibration  
**Task type:** RUNTIME_DELIVERY / P1  
**Status:** DRAFT — not dispatchable until the Main-produced corpus is captured and validated, EXP-001's protocol is frozen, EXP-005 has applied and independently read back blind gold labels on that exact corpus, and the Main data plane (MAIN-009) is accepted and all three individual caller tasks (MAIN-010, FIOO-010, FIOO-011) have separate accepted same-turn results. No INT-001 parent acceptance is required.  
**Role sponsor:** FQO  
**Dependencies:** RKB-EXP-004 → RKB-EXP-003 (source-complete Main capture and corpus/sequence validation); RKB-EXP-001 (frozen admission, label taxonomy/adjudication method and paired protocol); RKB-EXP-005 (two-reviewer gold-label artifact and third-review adjudication on the exact EXP-003 corpus); RKB-MAIN-009 (accepted Main Dataset/PG/shared-CLI port); RKB-MAIN-010 (accepted OpenCode same-turn Main result); RKB-FIOO-010 (accepted standard Gemini same-turn Main result); RKB-FIOO-011 (accepted hosted Gemma same-turn Main result); current controller policy and zero-cost budgets. No umbrella INT-001 or combined FIOO-008 dependency.

## Outcome

Choose the production post-screening route using paired evidence about candidate yield, recall, false negatives, abstention, evidence support, latency and controller-accounted cost on the same verified posts. Preserve UR-025 and uncertainty semantics; calibration does not authorize hard-rejects or threshold changes without denominator-backed false-negative review.

## Entry conditions

- EXP-004 has produced the pre-filter sequence through the ordinary Main source acquisition path, and EXP-003 has independently validated/pinned its 30–50 consecutive original records, source-native continuity and complete later-decision join. A smaller corpus is allowed only when justified by the exact source's available consecutive sequence; an owner-supplied export is not a prerequisite.
- EXP-001's common protocol, admission rules, blind-review/adjudication method, paired request accounting, denominators and stop rules are frozen. EXP-005 has applied that method to the exact EXP-003-validated corpus SHA and sequence manifest; the two original blind labels per post, adjudication records, derived gold classes and complete denominator reconciliation are frozen and independently read back before any live calls.
- MAIN-009 has ported the already-accepted latest Dataset-backed read-only PostgreSQL/shared-CLI data plane into Main kernel `154177798` (the default target; no owner kernel vote is pending).
- MAIN-010 OpenCode native tool, FIOO-010 standard Gemini GenerateContent and FIOO-011 hosted Gemma GenerateContent each have accepted real same-turn Dataset-backed calls through the same shared CLI in Main `154177798`. Gemini/Gemma use the existing shared controller; its stricter configured policy always overrides the proposed ceiling. FIOO-010 and FIOO-011 own the separate Gemini/Gemma live proof; once MAIN-009 has ported the Main data plane, they can advance in parallel with corpus capture. No umbrella parent or shared writer-release gate is required.
- The validated corpus artifact and its source/continuity receipt have an explicit supported input path into the selected runtime. Use that single-runtime input path; no Main→PG-Lab handoff, PIPE-002 or cross-kernel transport is a dependency.

## Execution and Kaggle debugging

Run each same post through all three callers with equivalent instructions, identical RKB evidence availability and a common output schema. Count logical post×mode separately from physical model generations, tool follow-ups, retries, CLI calls and costs. Preserve positive/negative/uncertain/abstain decisions and immutable UR-025. Audit false negatives with stratified independent adjudication. Report precision/recall, false-negative rate, evidence fidelity, validity, abstention, latency, request count and controller usage/cost by mode.

All three runs/paths execute in Main kernel `154177798` against the same SHA-pinned EXP-003 corpus and latest Dataset. Inspect real Kaggle logs and outputs; distinguish model quota, malformed output, controller, CLI and PostgreSQL errors. Produce a defensible production-mode recommendation. Debug only observed failures and read back the exact same-run receipts/outputs/checkpoints. Mock/offline replay is supporting evidence, not acceptance.

## Acceptance

All three required modes are compared on the same 30–50 verified posts (or fewer if stricter source/controller limits require it, with reason and adjusted denominators); the exact EXP-003 corpus SHA and EXP-005 gold-label artifact SHA are independently read back before calls; all generations/retries/tool turns/CLI calls/usage/errors are accounted; false negatives and uncertain candidates are reviewed; UR-025 remains unchanged; exact selected-kernel Notebook SHA, corpus SHA, Dataset identity, operation/run IDs and output hashes are independently read back. An unavailable route is UNKNOWN, not a zero-quality score.

## Closure

DONE only with paired live results, complete denominators, false-negative review and a defensible selection rule. This task does not select or mutate the final kernel; INT-000 established Main `154177798` as the default, MAIN-009 owns its data-plane port and each caller task owns its own turn acceptance. No cross-kernel bridge, second runtime or transport may be introduced.


## 2026-12-30 — gold-label producer ownership

The frozen annotation method is owned by EXP-001; its application to the exact SHA-pinned corpus is owned by EXP-005. EXP-005 is a distinct DRAFT INVESTIGATION prerequisite so gold labels can be completed/read back as soon as EXP-003 validates the corpus, without waiting for OpenCode/Gemini/Gemma live-call readiness. EXP-002 remains the owner of the subsequent paired live experiment and must not issue its first provider call until the exact EXP-005 artifact is frozen and read back.
