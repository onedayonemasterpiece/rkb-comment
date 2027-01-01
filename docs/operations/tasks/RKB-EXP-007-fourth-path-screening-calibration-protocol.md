## CURRENT OWNER CORRECTION — 2027-01-01 — Live is outside the shared limits framework

Gemini Live 1 is unlimited at the provider-admission layer for this product and is **not part of the common cross-project limits framework**. Do not require a shared-framework lease, reservation, paid/free or quota eligibility for Live in this laboratory protocol. Standard Gemini and hosted Gemma use the common framework; OpenCode retains its own existing availability/allowance behavior.

For Live, preserve raw provider `interaction.completed.usage`, interaction/session/tool/call IDs, and actual physical generation/tool-call counts as experiment evidence. If actual billable cost is exposed by authoritative telemetry, report it; if not, leave cost UNKNOWN. This is a measurement-quality statement, not an admission gate or a reason to block Live. Do not synthesize controller receipts for Live or label missing framework reservation as a failed/unauthorized Live route.

The finite operational Live workload belongs to RKB-INFER-001: existing Main post budget (≤28 wall-post inference inputs per normal cycle before filtering: ≤28 selected walls × ≤1 post-level triage item/wall, new or pending/retry) and the existing FQO-owned recall-first prefilter. EXP-002's fixed 30–50-post benchmark is a separate lab sample; it does not create an operational post quota or alter the prefilter.

# RKB-EXP-007 — Extend the frozen screening benchmark to Gemini Live caller four

**Task ID:** RKB-EXP-007  
**Problem Key:** screening.fourth-path-live-calibration-protocol  
**Task type:** INVESTIGATION  
**Priority:** P1  
**Status:** DRAFT — protocol addendum only; no provider call or Main writer.  
**Role sponsor:** FQO  
**Dependencies:** RKB-EXP-001 frozen three-text-caller method; RKB-FIOO-006 selected Gemini Live 1 / Live Interactions v1beta contract; RKB-FIOO-015 production caller evidence schema when accepted.  
**Canonical repository:** `onedayonemasterpiece/rkb-comment`, default branch `main`.

## Outcome

Extend the existing paired post-screening calibration method to four independent callers:
1. OpenCode native tool;
2. standard Gemini GenerateContent;
3. hosted Gemma GenerateContent;
4. Gemini Live 1 via Live Interactions v1beta.

This task is only about screening decision quality. It is not the operational POST→COMMENT-DRAFT corpus, not comment-writing quality evaluation and not an owner-review gate for each production item.

## Protocol addendum

- Run identical source-derived benchmark posts with equivalent decision instructions and the same RKB evidence availability across all four modes.
- Preserve the existing label taxonomy, adjudication, denominators, stop rules, UR-025 and treatment of uncertain, incomplete and abstained results.
- Add Gemini Live model/interaction/session/tool-call/call IDs and provider-reported final usage telemetry to the per-mode receipt schema. Shared-framework reservation/call/finalize receipts apply only to standard Gemini/Gemma; Live has no framework reservation or admission gate.
- Count logical post×caller separately from physical model generations, function calls, CLI invocations, retries, tool turns, tokens/audio billing and cost.
- Compare yield, precision/recall, false negatives, abstention, evidence support/fidelity, validity, latency and controller-accounted cost for each caller.
- Report actual Live execution failures as unavailable/UNKNOWN and missing provider usage fields as UNKNOWN telemetry, never as zero quality. Missing common-framework reservation evidence is not a Live route failure because Live is outside that framework.
- Keep the 30–50-post EXP-004/003 source-complete benchmark sample separate from the operational stream of live POST→COMMENT-DRAFT pairs produced from the expanding monitor/crawler feed.

## Boundary

No provider send, controller reservation, Notebook write/run, VK read/write, DB/Dataset write, credential/secret read, threshold change, new queue/service or new data plane. EXP-002 owns paired execution after all four callers and benchmark labels are separately accepted. LIVE-001/DRAFT-002/DRAFT-003 separately validate the downstream comment writer during commissioning.

## Acceptance

- A frozen protocol addendum covers Gemini Live as required fourth screening caller.
- Common input/output schema, labels, denominators, abstention, evidence fidelity, latency and controller cost treatment are explicit.
- The addendum preserves the existing EXP-001 method and does not change UR-025 or acceptance thresholds.
- Fetched-back document SHA is recorded in the single task registry.

## Closure

DONE only when the sponsor accepts the source-backed four-caller protocol addendum. No model run is part of this investigation.


## CURRENT PROTOCOL ADDENDUM — four-caller receipt schema and physical accounting (2026-12-31)

**Purpose.** Freeze the evidence shape EXP-002 must consume for Gemini Live. Live is unlimited at the provider-admission layer and is outside the common cross-project limits framework; there is no Paid-tier authorization or framework reservation to obtain for Live. The caller/runtime acceptance and availability of provider-reported usage fields remain separate evidence questions. This extends the accepted EXP-001 common decision record; it does not change model selection, product scope, UR-025, the sample, thresholds or execution authority.

**Source basis.**
- EXP-001 frozen common decision/benchmark method: `docs/operations/tasks/RKB-EXP-001-four-mode-post-screening-calibration.md`, blob `a7d4ab8d9970a1c1829ca68a82836543cdb80946`.
- Gemini Live caller contract: `docs/operations/tasks/RKB-FIOO-006-gemini-live-post-screening.md`, blob `950ec4ee79ba90e897387fc9a5d5ede4d64aabac`.
- Exact Main runtime acceptance and receipt requirements: `docs/operations/tasks/RKB-FIOO-015-gemini-live-main-same-turn.md`, blob `b3004b03af367930e509b2978309b495348dd9cc`.
- Latest FIOO-015 task result (Slack `C0C8RT9JB2P / 1798737300.152319`) reports the product-pinned `gemini-live-1` / Live Interactions `v1beta` route as Paid-tier only; `gemini-4-live` Free-tier support is a different API surface and is not a substitute. Its complete session-create/connect/finalize and billable-modality usage semantics remain UNKNOWN. No paid route was authorized and no provider request was made.

### 1. Common logical decision record

Reuse EXP-001's common decision record unchanged for every caller:
- `decision`, `commentability_assessment`, `rkb_supportability_assessment`, `reason`, `abstain_reason`;
- `rkb_queries` and corresponding UUID `invocation_id` values;
- returned document/book ID, passage ID, source ID, printed-page locator, excerpt and provenance;
- `completion_state`, caller/model identity, frozen prompt/schema version.

Add a caller-specific receipt reference, not a second decision schema. The caller-specific envelope links to the raw native model/tool receipt, the correlated CLI request/response, and the same-run Notebook/output/checkpoint receipt by stable IDs and content hashes. For standard Gemini/Gemma, also link the redacted shared-framework receipts. For Live, link the provider's interaction and final-usage receipts instead; do not invent or require a shared-framework lease. A model-authored citation never substitutes for the correlated tool response.

### 2. Required Live-specific identity and provenance fields

For a Live logical post×caller cell, retain the following fields when exposed by the corresponding authoritative receipt. Preserve original provider/controller field names and payload hashes; normalized labels below are the benchmark join keys, not instructions to invent provider fields.

| Evidence dimension | Required normalized evidence | Source / join rule |
|---|---|---|
| Caller identity | `caller=gemini_live`, `model_id=gemini-live-1`, `api_surface=Live Interactions`, `api_version=v1beta` | Exact product-pinned route. A different model/API is a different arm and cannot silently fill this cell. |
| Live lifecycle | provider-reported model/session/interaction identifiers, including `session_id` and `interaction_id` where surfaced; start/completion state and timestamps | Keep session and interaction distinct; do not derive one identifier from another. |
| Native tool call | exact Live `call_id` / function-call identifier, function name and matching function-result correlation | This is distinct from the RKB CLI `invocation_id`; never join them by position or proximity alone. |
| RKB CLI turn | UUID `invocation_id`, exact three-field request (`query`, `source_ids`, `invocation_id`), correlated response status/hash, and returned evidence IDs/locators | Reuse the shared CLI contract; one Live tool call may invoke the CLI only through its exact correlated invocation. |
| Main execution | kernel identity, official version/operation/run identifiers, Notebook SHA-256, Dataset identity, and output/checkpoint file hashes | All values must refer to the same accepted Main execution; a source pin or provider COMPLETE alone is insufficient. |
| Shared-framework lifecycle (standard Gemini/Gemma only) | redacted provider/project and model/alias mapping; allow/deny/limit outcome; reservation and finalization receipt/reference; usage fields and content hashes | Capture only what the existing framework actually emits. This row does not apply to Live. |
| Live provider lifecycle (no common-framework lease) | provider-reported model/session/interaction IDs; native call_id/function-call and matching function_result; provider submission/completion state when exposed; final `interaction.completed.usage` receipt/reference and content hash | Keep the provider's own identifiers and raw field names. Do not synthesize a reservation or controller receipt for Live. |
| Usage and cost | raw provider usage payload/reference; controller-accounted usage and cost receipt; currency/unit and pricing basis only when actually returned | Preserve modality-specific text/audio/transcription/speech usage when exposed. If a modality counter or cost is absent, mark it UNKNOWN / NOT_EXPOSED, never zero or an estimate. |

The Live envelope must also record whether the tested input/output was discrete text, whether any audio modality was present, and which usage modalities the provider's final usage receipt actually reports. Missing provider usage fields remain UNKNOWN telemetry; do not estimate cost from discarded audio bytes or elapsed time. This does not gate Live admission.


### 2.1 RKB-owned final usage producer conformance — 2026-12-31

The provider-reported Live usage producer referenced by this schema is now accepted on canonical `main` through FIOO-017: PR #17 merge `dce7452cca2d150bd01a9c88443b8666c829e5b9`. The current handler blob is `f551e0dbd278ebd560f937aebd0b316352faf51f`; the focused test blob is `7a2d23885204cd8131314788d7d19b44e90497bd`. The handler returns the final `interaction.completed.usage` snapshot separately as `result.usage`; it does not accumulate intermediate `usage_update` deltas.

The accepted RKB producer's native allowlist is:

- Aggregate integer counters: `initial_input_tokens`, `total_input_tokens`, `total_output_tokens`, `total_tokens`, `total_cached_tokens`, `total_thought_tokens`, `total_tool_use_tokens`.
- Modality arrays: `input_tokens_by_modality`, `output_tokens_by_modality`, `cached_tokens_by_modality`, `tool_use_tokens_by_modality`; each retained item contains only `modality` and `tokens`.
- Time counters: `total_audio_seconds`, `total_audio_video_seconds`, `total_standby_seconds`.

Absent optional fields are omitted, not zero-filled. Missing, empty or malformed final usage fails closed. The exact focused command, `pytest -q tests/test_rkb_gemini_live_rkb_cli_screening.py -p no:cacheprovider`, passed 2 tests on the exact candidate before merge; the regression verifies final-snapshot-only behavior, TEXT/AUDIO modality preservation, an audio-time field, omission of absent fields, non-leakage of unknown fields and failure when the final usage receipt is missing. This is source/test producer acceptance, not a Live provider run.

**Accounting boundary remains separate.** Preserve `result.usage` as provider-reported source evidence with its raw field names and content hash. Do not relabel it as controller-accounted usage or cost. Current-main `google_ai/client.py` remains blob `dba3f62b5441fefd5b61a6a83a2139daf1c61472`: `UsageInfo` exposes aggregate token fields/telemetry, while `finalize_external_call` sends `p_usage_input_tokens`, `p_usage_output_tokens`, `p_usage_total_tokens` and `p_duration_ms`; it has no Live modality arrays or audio/time parameters. The exact deployed `google_ai_finalize_interaction` signature and any modality-aware extension remain UNKNOWN; the latest FIOO-015 source review found no RKB migration/RPC definition and the authorized project config-presence lookup was denied. Therefore provider-reported Live modality usage or cost may remain `UNKNOWN / NOT_EXPOSED` when the final provider receipt does not expose it. This is a measurement limitation, not an admission gate or a reason to wait for a controller extension. Never infer zero or estimate cost; preserve the provider's modality fields as-is. Standard Gemini/Gemma controller accounting remains a separate shared-framework concern.

### 3. Logical versus physical accounting

For each caller report both the common logical denominator and its physical execution decomposition:
- logical post×caller cells planned, submitted and terminal;
- provider model-generation submissions/attempts;
- Live sessions and interactions;
- native Live function/tool calls and correlated function results;
- shared RKB CLI invocations;
- continuations, retries, quota/policy rejections and unavailable outcomes;
- input/output text units and any separately reported audio/transcription units;
- controller-accounted cost observations.

One logical post×caller cell may contain multiple physical model generations, Live interactions/tool calls or CLI invocations. Count each submitted model generation against that caller's experiment ceiling; count CLI calls and Live tool calls separately. A quota/policy rejection after provider submission remains a submitted generation. A local rejection before submission is not a generation. For the submission boundary, use the actual controller `mark_sent` event/receipt or an authoritative provider-submission receipt; a reservation alone is not submission. If neither source can disambiguate a local pre-submit rejection from a provider send, record `SUBMISSION_UNKNOWN` and leave physical accounting incomplete rather than infer from a client timeout or missing usage. Never infer physical calls from the number of logical rows, and never deduplicate distinct call/session IDs.

### 4. Explicit UNKNOWN and authorization semantics

Carry separate states for caller execution, provider/framework lifecycle (as applicable to that caller), usage completeness and cost observation. Standard Gemini/Gemma framework admission and Live provider submission are different evidence paths. The common semantic decision remains separate from transport/capability outcomes.

- No supported route, no authorized Paid-tier route, missing runtime, missing receipt, or missing usage/cost field is UNKNOWN / UNAVAILABLE for the relevant evidence dimension; it is not a semantic NEGATIVE, a zero-cost result, or a zero false-negative.
- A route that is not authorized is not submitted. Preserve it as NOT_AUTHORIZED / NOT_SUBMITTED; do not reserve, send, retry, rotate to another model, use a direct key, or substitute `gemini-4-live`.
- Provider submission without a complete controller finalization/usage receipt is an incomplete execution/accounting outcome, not a successful zero-cost call.
- Standard Gemini/Gemma cost is reportable from the common framework's actual redacted usage/cost receipt. Live cost is reportable only when an authoritative provider-side receipt exposes it; otherwise mark UNKNOWN. Do not calculate/guess a Live bill from public prices, token approximations, discarded audio, catalogue labels, or elapsed time.
- Standard Gemini/Gemma benchmark ceilings remain subordinate to their common framework policy. No provider quota or paid/free admission cap is imposed on Live; its experimental post count is defined by the fixed benchmark sample, not by a framework quota.

These distinctions preserve the experiment denominator: unavailable/unauthorized/incomplete cells remain visible and uncovered, not silently dropped and not coerced into negative model judgments.

### 5. Conformance checklist for EXP-002

Before the first paired model generation, independently verify:
1. the same SHA-pinned pre-filter original-post corpus, semantic instructions, captured context and RKB evidence availability are supplied to each caller;
2. every caller writes the same common decision record and a separate caller-specific native receipt envelope;
3. Live `call_id` and RKB CLI `invocation_id` are distinct and exactly correlated to their respective tool request/result;
4. every reported model/session/interaction/call/CLI/run/kernel/Notebook/Dataset/receipt ID resolves to an authoritative same-run artifact;
5. logical post×caller counts reconcile to per-caller physical generation, tool-call, CLI, continuation and retry counts;
6. usage and cost denominators are populated only from actual provider/controller receipts, with missing modality/cost values explicitly UNKNOWN;
7. standard Gemini/Gemma route authorization and redacted provider/project/model-alias mapping are proven through the ordinary shared framework before submission. Live is outside that framework; use the authoritative provider-side interaction/submission evidence available for physical-generation accounting, and record UNKNOWN when unavailable. No provider route or model substitution is inferred from a missing receipt;
8. the original EXP-001 labels, double-blind adjudication, determinate/indeterminate treatment, paired analysis, statistical decision/stop rules and UR-025 remain byte-for-byte unchanged in meaning.

**Boundary / status.** This addendum is a protocol artifact only. It adds no runtime state, database, table, queue, service, controller, transport, retry, timer, production flag or new data plane. It does not satisfy FIOO-015 runtime acceptance, authorize a provider request, or make EXP-002 executable. EXP-004→EXP-003→EXP-005 corpus production/validation/adjudication and all four independent caller acceptances remain separate prerequisites. Sponsor review of this exact fetched-back document is still required; no product or benchmark execution acceptance is claimed.


## FQO receipt-schema review — 2026-12-31

The FQO review compared this addendum against the frozen EXP-001 packet (blob `a7d4ab8d9970a1c1829ca68a82836543cdb80946`), the selected Gemini Live architecture packet FIOO-006 (blob `950ec4ee79ba90e897387fc9a5d5ede4d64aabac`), and the production Live acceptance contract FIOO-015 (blob `b3004b03af367930e509b2978309b495348dd9cc`).

- The addendum correctly treats Gemini Live as a distinct fourth caller under the later owner scope; it does not rewrite EXP-001's three text-caller method.
- It preserves EXP-001's two gold axes and derived classes, blind dual review and third adjudication, determinate/indeterminate treatment, planned-cell denominators, precision/recall/FNR, end-to-end useful-positive recall, paired post-level analysis, McNemar/Holm and bootstrap decision rule, generation ceiling and stop rule. UR-025 is unchanged.
- The review found one receipt-level ambiguity: FIOO-015 requires controller model mapping and the `mark_sent` boundary, while EXP-007 previously named reservation/external-call/finalization/usage receipts without an explicit submission event or fallback UNKNOWN state. The preceding clarification adds only those evidence fields and the `SUBMISSION_UNKNOWN` classification. It adds no runtime state or controller behavior.
- The task remains a protocol/measurement artifact only. This review does not satisfy FIOO-015 live Main acceptance, EXP-002 execution, corpus admission, a Paid-tier authorization, or any provider request. No Notebook, provider, controller, SQL/DB/Dataset, VK, PR, merge or deployment operation was made.


## FQO SPONSOR ACCEPTANCE — 2026-12-31T20:12:30.181Z — protocol deliverable DONE; live execution remains separate

**Decision:** FQO accepts this exact four-caller protocol addendum as complete for the bounded `RKB-EXP-007` INVESTIGATION deliverable. The task is DONE for protocol design only. This is not acceptance of any live caller, benchmark run, source corpus, controller route, comment draft or production pipeline.

**Independent acceptance checks on canonical `main`:**
- Current owner scope requires all four independent screeners: OpenCode native tool, standard Gemini GenerateContent, hosted Gemma GenerateContent and Gemini Live. FIOO-006's selected Live contract and this addendum agree on `gemini-live-1` / Live Interactions `v1beta`, with distinct Live `call_id` and RKB CLI `invocation_id`. The current EXP-002 consumer (blob `3625cdbdfb654536e1c871d89ad9409af8cd6451`) explicitly consumes EXP-007 and requires all four independent accepted caller results.
- The frozen EXP-001 method (blob `a7d4ab8d9970a1c1829ca68a82836543cdb80946`) remains unchanged: the two gold axes, derived classes, blind dual review and third adjudication, determinate/indeterminate treatment, planned-cell denominators, precision/recall/FNR, useful-positive recall, paired post-level analysis, McNemar/Holm, bootstrap interval, generation ceiling and stop rule are preserved. The older lower-priority EXP-001 prose calling Live optional is superseded by the 2026-12-31 current owner directive; this addendum extends the method rather than editing the frozen protocol. UR-025 is unchanged.
- Provider-usage producer conformance is independently source-verified against FIOO-017's accepted merged-main handler/test blobs `f551e0dbd278ebd560f937aebd0b316352faf51f` / `7a2d23885204cd8131314788d7d19b44e90497bd`. The producer emits the validated final `interaction.completed.usage` snapshot, keeps modality/time fields distinct, omits absent optional fields and ignores intermediate `usage_update` deltas.
- The latest FIOO-015 contract reviewed for this acceptance is blob `22857c3e9bf408d39d72725f6c74e0a0d2183b91`. Its hard admission/accounting boundary is preserved: the exact Live route remains unauthorized/NOT SUBMITTED absent ordinary controller proof; the integrated controller's modality/audio-time accounting is not proven. Provider-reported `result.usage` is not controller-accounted usage or cost. Missing modality, cost, submission or RPC-signature evidence remains UNKNOWN; `mark_sent`/provider submission or `SUBMISSION_UNKNOWN` is the physical-generation boundary. No flattening, cost inference, model substitution or controller bypass is permitted.
- EXP-002's four-caller input, denominator, false-negative and receipt requirements are consistent with this addendum. The separate 30–50-post benchmark remains product-generated and is not the operational POST→COMMENT-DRAFT corpus.

**Explicit boundary:** this acceptance closes protocol design only. It does not make EXP-002 executable, accept FIOO-015, authorize a Paid-tier route, prove zero-cost eligibility, establish a corpus, or accept any Main/Kaggle same-turn result. No provider request/reservation, Notebook or Main operation, VK action, SQL/DB/Dataset write, code change, PR, merge or deployment occurred in this review. All four live caller acceptances and the later benchmark remain independently open.

**Canonical review pins:** EXP-001 `a7d4ab8d9970a1c1829ca68a82836543cdb80946`; FIOO-006 `950ec4ee79ba90e897387fc9a5d5ede4d64aabac`; FIOO-015 `22857c3e9bf408d39d72725f6c74e0a0d2183b91`; FIOO-017 handler/test `f551e0dbd278ebd560f937aebd0b316352faf51f` / `7a2d23885204cd8131314788d7d19b44e90497bd`; EXP-002 `3625cdbdfb654536e1c871d89ad9409af8cd6451`.
