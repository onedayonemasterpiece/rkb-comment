## CURRENT OWNER CORRECTION — 2027-01-01 — early paired Google model diagnostic in one Main run

Before the full 30–50-original benchmark corpus and blind labels are complete, EXP-002 may execute one **preliminary Google-only paired diagnostic** on one usable, SHA-pinned source-native original already recovered by SCREEN-002 (one of the existing complete originals). In one changed Main revision/run, invoke standard Gemini and Google Gemma separately on that same original through the one shared parameterized GenerateContent caller. Capture independent model-specific request/turn/function-call IDs, shared-controller reserve/call/finalize/usage receipts, CLI invocation IDs, returned RKB passage/source/page provenance, raw outputs and errors.

This is explicitly lab mode: same-original two-model execution is permitted here and nowhere in the operational production path. It can provide the independent runtime same-turn evidence consumed by FIOO-010 and FIOO-011 and allow common/model-specific defects to be debugged together. It does **not** close EXP-002, set Gemini/Gemma priority, produce a quality ranking, replace blind labels, or substitute for the later 30–50-original four-caller calibration. The full benchmark still evaluates all four caller families on its validated original set.

Treat both Google results independently. A valid review/abstention is terminal; errors/unavailable results are recorded per model; never seek a more positive verdict through a fallback. Only execute actual provider calls when the existing shared limits authority authorizes both selected model requests under the existing no-paid-inference policy. If the policy cannot establish eligibility, retain UNKNOWN and do not send. Do not create separate per-model Main runs or repeat a valid request.

---

## CURRENT OWNER CORRECTION — 2027-01-01 — report OpenCode quality per free model, not as one provider aggregate

The OpenCode arm in this experiment has a model dimension. Use the current eligible free text/tool-call candidate set from FIOO-020, with the nine-candidate historical baseline in FIOO-009/FIOO-020 (including Big Pickle) as the starting inventory. For each SHA-pinned benchmark original, assign exactly one eligible OpenCode model using balanced/least-covered allocation across the sample; retain exact model_id and variant on every result. The same original may still be evaluated by the four caller families under this lab-only protocol, but do not fan one original out to all nine OpenCode models. Production remains one selected backend/model per post.

The experiment must report screening and output-quality results separately for each OpenCode model identity, including explicit denominators and UNKNOWN where the sample is too small: yield, precision/recall/false negatives where labels permit, abstention, evidence fidelity/citation validity, factuality/usefulness, malformed outputs and latency. Do not merge the nine model cohorts into one OpenCode score or infer that one model's errors/successes apply to all others.

The benchmark contains a bounded 30–50 originals total, not a promise of 30–50 inferences per model. Balance the available originals across every currently eligible candidate; if the sample/shared allowance is insufficient for a stable ranking, publish the per-model sample counts and uncertainty and continue accumulating observations through already-justified ordinary product runs/FIOO-020. Do not create a repeat-only Kaggle run, add quota, use paid inference or claim full-pool quality coverage from a single model. FIOO-020 owns availability/physical-use telemetry; FQO/EXP-002 owns blinded outcome quality.

---

## CURRENT OWNER CORRECTION — 2027-01-01 — Live lab telemetry is not a framework gate

Gemini Live 1 is outside the common cross-project limits framework and is unlimited at the provider-admission layer for this product. Do not seek or require a shared-framework lease, reservation, paid/free eligibility or provider quota before a Live lab execution. The common framework applies to standard Gemini and Google Gemma only; OpenCode follows its existing allowance behavior.

For the Live lab result, retain provider-reported `interaction.completed.usage`, interaction/session/tool/call IDs, physical generation counts and CLI invocation evidence. Record actual cost only when authoritative usage/price telemetry exposes it; otherwise mark cost UNKNOWN. This is experimental reporting, not a request-admission gate. Do not add a framework controller receipt to a Live cell or treat its absence as a Live failure.

The 30–50-post experiment remains a separate fixed lab sample. The operational Live workload is bounded by the existing Main run envelope (≤28 selected wall sources, ≤1 post-level triage item per selected wall per cycle; new or pending/retry) after the existing FQO-owned recall-first prefilter. Do not create another filter or an operational Live quota in this lab task.

## CURRENT OWNER CLARIFICATION — 2027-01-01 — lab-only four-caller fan-out

EXP-002 is the laboratory comparison only. Run all four independently accepted callers on the same SHA-pinned genuine originals, with equivalent instructions and RKB evidence availability. This is the one place where one post is intentionally sent to all four modes. It must not be copied into operational Main routing: production uses one selected backend per post, with safe quota/availability fallback handled by RKB-INFER-001. A valid review/abstention is terminal and does not trigger a second model.

The lab records screening yield/recall/false negatives, evidence fidelity, abstention, malformed outputs, latency and actual generation/tool-call counts. Standard Gemini/Gemma use the shared framework's admission and usage/cost receipts; OpenCode retains its existing allowance telemetry. Gemini Live is one interaction with potentially several model-originated RKB CLI calls: count every actual tool invocation and preserve its provider-reported usage. Report Live cost only when authoritative telemetry exposes it; otherwise mark UNKNOWN, not a gate. Use EXP-002 evidence to set the relative Gemini/Gemma secondary-tier order; do not claim a winner before the measurements. The lab benchmark remains separate from the operational live POST→COMMENT-DRAFT corpus and does not block the first live draft pairs or commissioning.

---
## OWNER DIRECTIVE — 2026-12-31 — INT-001 retirement, single registry and one task per live caller

The paired calibration task is a separate four-caller screening benchmark, not an integration parent and not the operational owner-review pair corpus. It uses a bounded 30–50-post sample of actual fresh originals captured by the Main monitor/crawler and independently validated/labeled. The live POST→COMMENT-DRAFT list is a separate continuously growing product output; its first rows do not wait for this experiment. MAIN-010, FIOO-010, FIOO-011 and FIOO-015 remain independent caller deliverables and their receipts must not be collapsed. The calibration result is a quality gate before owner-enabled VK publication.

---

# RKB-EXP-002 — Execute paired four-caller screening calibration in Main

**Task ID:** RKB-EXP-002  
**Problem Key:** screening.four-path-live-calibration  
**Task type:** RUNTIME_DELIVERY / P1  
**Status:** DRAFT — not dispatchable until the bounded real-source benchmark sample is captured/validated, EXP-001/EXP-007 protocol and EXP-005 blind labels are pinned, the Main data plane is accepted and all four caller tasks MAIN-010/FIOO-010/FIOO-011/FIOO-015 have separate accepted same-turn results. This benchmark does not block the first live owner-review pairs. No INT-001 parent acceptance is required.  
**Role sponsor:** FQO  
**Dependencies:** RKB-EXP-004→RKB-EXP-003 bounded sample; RKB-EXP-001 and RKB-EXP-007 four-caller paired protocol; RKB-EXP-005 blind-label artifact; RKB-MAIN-009; RKB-MAIN-010; RKB-FIOO-010; RKB-FIOO-011; RKB-FIOO-015; RKB-FIOO-019 common limits integration for standard Gemini/Gemma; OpenCode's existing allowance. Live is explicitly outside that framework. No umbrella INT-001 or combined FIOO-008 dependency. The output is a screening benchmark only; DRAFT-003 owner-review pairs are not the calibration sample.

## Outcome

Measure the four independent screening callers on the same real-source sample in laboratory mode only: candidate yield, recall, false negatives, abstention, RKB evidence support/fidelity, validity, latency and controller-accounted cost. Preserve UR-025 and uncertainty semantics; calibration does not authorize hard-rejects or threshold changes without denominator-backed false-negative review. This is not the production routing policy. Comment-draft quality is evaluated on actual selected-runner pairs under DRAFT-003; no operational post is duplicated by this lab experiment.

## Entry conditions

- EXP-004 has produced the pre-filter sequence through the ordinary Main source acquisition path, and EXP-003 has independently validated/pinned its 30–50 consecutive original records, source-native continuity and complete later-decision join. A smaller corpus is allowed only when justified by the exact source's available consecutive sequence; an owner-supplied export is not a prerequisite.
- EXP-001's common protocol, admission rules, blind-review/adjudication method, paired request accounting, denominators and stop rules are frozen. EXP-005 has applied that method to the exact EXP-003-validated corpus SHA and sequence manifest; the two original blind labels per post, adjudication records, derived gold classes and complete denominator reconciliation are frozen and independently read back before any live calls.
- MAIN-009 has ported the already-accepted latest Dataset-backed read-only PostgreSQL/shared-CLI data plane into Main kernel `154177798` (the default target; no owner kernel vote is pending).
- MAIN-010 OpenCode, FIOO-010 standard Gemini, FIOO-011 Google Gemma and FIOO-015 Gemini Live each have accepted real same-turn Dataset-backed calls through the same shared CLI in Main `154177798`. Standard Gemini/Gemma use the common limits framework; OpenCode uses its existing allowance. Live is outside that framework and preserves provider-reported usage telemetry without a framework reservation. Each caller remains independently accepted. No umbrella parent or shared writer-release gate is required.
- The validated corpus artifact and its source/continuity receipt have an explicit supported input path into the selected runtime. Use that single-runtime input path; no Main→PG-Lab handoff, PIPE-002 or cross-kernel transport is a dependency.

## Execution and Kaggle debugging

Run each same post through all four callers with equivalent instructions, identical RKB evidence availability and a common output schema. Count logical post×mode separately from physical model generations, tool follow-ups, retries, CLI calls and costs. Preserve positive/negative/uncertain/abstain decisions and immutable UR-025. Audit false negatives with stratified independent adjudication. Report precision/recall, false-negative rate, evidence fidelity, validity, abstention, latency, request count and controller usage/cost by mode.

All four runs/paths execute in Main kernel `154177798` against the same SHA-pinned EXP-003 benchmark sample and latest Dataset. Inspect real Kaggle logs and outputs; distinguish standard Gemini/Gemma framework decisions, OpenCode availability, Live provider/session errors, malformed output, CLI and PostgreSQL errors. Produce a defensible screening-mode comparison. Debug only observed failures and read back the exact same-run receipts/outputs/checkpoints. Mock/offline replay is supporting evidence, not acceptance. Do not equate this sample with the live operational pair list.

## Acceptance

All four required screening modes are compared on the same 30–50 verified real originals (or fewer if the validated source sequence or caller availability justifies it, with adjusted denominators); exact EXP-003 benchmark SHA and EXP-005 blind-label SHA are independently read back; all generations/retries/tool turns/CLI calls/usage/errors are accounted; false negatives and uncertain candidates are reviewed; UR-025 remains unchanged; exact Main Notebook SHA, sample SHA, Dataset identity, operation/run IDs and output hashes are independently read back. An unavailable caller is UNKNOWN, not a zero-quality score. This result gates VK-003 publication but does not gate initial generation/review of the live POST→COMMENT-DRAFT corpus.

## Closure

DONE only with paired live results, complete denominators, false-negative review and a defensible selection rule. This task does not select or mutate the final kernel; INT-000 established Main `154177798` as the default, MAIN-009 owns its data-plane port and each caller task owns its own turn acceptance. No cross-kernel bridge, second runtime or transport may be introduced.


## 2026-12-30 — gold-label producer ownership

The frozen annotation method is owned by EXP-001; EXP-007 extends it to Gemini Live as caller four. EXP-005 applies the method to the exact SHA-pinned benchmark sample. EXP-002 owns the four-caller paired experiment and must not issue provider calls until the exact EXP-005 artifact is frozen/read back. This benchmark remains separate from the live owner-review pair corpus.
