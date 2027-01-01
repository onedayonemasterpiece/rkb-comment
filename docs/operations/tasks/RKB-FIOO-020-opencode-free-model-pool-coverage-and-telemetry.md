# RKB-FIOO-020 — Cover the free OpenCode model pool and accumulate per-model inference evidence

**Task ID:** RKB-FIOO-020  
**Problem Key:** inference.opencode.free-model-pool-coverage-and-cumulative-telemetry  
**Task type:** RUNTIME_DELIVERY / P0  
**Status:** DRAFT — prepare/read existing evidence now; Main Notebook/runtime writes wait until the current MAIN-010 single-writer reservation is released and the exact latest Main source/receipts are reconciled. This does not block unrelated first-run caller qualification or a first real draft pair using another already-qualified runner.  
**Role sponsor:** FIOO  
**Implementation coordination:** Global Driver owns the exclusive Main Notebook/runtime writer; FQO owns per-model quality interpretation through EXP-002. FIOO owns the OpenCode free-pool inventory, provider/model outcomes and telemetry contract.  
**Dependencies:** existing OpenCode native same-turn evidence from FIOO-009 / MAIN-008; Main ordinary-run source and usage receipts; current Main writer release before any Notebook edit; EXP-002 for per-model quality evaluation.  
**Downstream consumers:** RKB-INFER-001 final OpenCode model selection/coverage acceptance; RKB-EXP-002 model-level quality scorecard; product commissioning/POST→COMMENT-DRAFT evidence.  
**Target:** Main kernel 154177798, existing OpenCode caller, existing model inventory/usage ledger, run receipt and checkpoint persistence.  
**Canonical repository:** onedayonemasterpiece/rkb-comment, default branch main.

## Owner-visible outcome

RKB must use the currently eligible free OpenCode text/tool-call model pool across different eligible posts and ordinary product runs, not repeatedly send every post to one configured/default model and infer that the whole pool is unavailable or qualified from its result. The product must build an accumulating, model-specific operating record: which models are actually free and eligible, which were selected, which requests were sent/accepted/rejected, whether native tool calling and RKB passage retrieval succeeded, and how useful/accurate their outputs are. Big Pickle must remain in the candidate set when it is currently eligible; it must not disappear merely because a different model was selected by default.

This is coverage across different posts and runs, not multi-model fan-out for one production post. Each production post still has exactly one selected backend/model. A valid review/negative/abstention is terminal for that post. Do not retry the same post with another model to seek a more positive result.

## Existing candidate baseline — dated, not a permanent allowlist

The prior FIOO-009 catalogue snapshot (96 model entries) recorded nine entries with free=true, capabilities.toolcall=true, active catalogue status and connected routing metadata. Preserve these exact identifiers as the historical candidate baseline:

1. opencode/big-pickle (Big Pickle)
2. opencode/deepseek-v4.1-flash-free
3. opencode/flint-v1.1-free
4. opencode/hy4-flash-free
5. opencode/iceman-free
6. opencode/mimo-v2.6-flash-free
7. opencode/muse-ember-1.1-free
8. opencode/nemotron-3.5-lightning-free
9. opencode/nemotron-3.5-super-vl-free

This is a dated inventory from the existing RKB evidence, not a claim that all nine remain free/available today or that the list is exhaustive forever. Refresh the connected live catalogue through the existing supported inventory path when an ordinary value-bearing Main cycle runs. Include every currently eligible zero-cost text model with the required tool-call capability; add/remove candidates only from exact current catalogue/pricing evidence. Do not silently conflate opencode/crux-alpha-free, another configured default, or an alias with one of these exact IDs. Catalogue presence, free=true, connected flags or advertised tool-call capability alone do not prove a successful Main inference.

Eligibility must follow the existing FIOO zero-cost contract, including all applicable input/output/variant pricing and multipliers; do not admit a model as free merely because one base price field is zero. Preserve unknown price/capability/alias fields as UNKNOWN. Do not issue a catalogue-triggered inference probe, paid request, direct-key request or synthetic provider call.

## Required behavior

1. **Per-model coverage, not single-model repetition.** On each already-justified normal product cycle, allocate eligible distinct posts among the current eligible OpenCode candidates using least-covered/fair rotation over exact (model_id, variant) identities. The next ordinary eligible post/run must move to the least-covered eligible candidate rather than continually selecting only the same configured default. When work or the shared allowance is insufficient to cover all candidates in one cycle, continue coverage in later normal cycles; do not treat a successful batch against one model as pool coverage.
2. **Respect a shared allowance without collapsing the sample.** If the provider applies one shared free-request pool (for example, 30 successful requests across all aliases/models), distribute those permitted requests across eligible model identities so multiple candidates receive real observations. Pool-wide quota exhaustion stops further sends for that cycle, but the next already-justified value-bearing cycle must resume with the least-covered not-yet-tested eligible model, not reset to the same default. Do not exceed the actual shared allowance or create per-model quotas that the provider does not expose.
3. **Record each model's actual outcomes.** For every physical attempt, preserve exact model ID, variant, task type (source/post/RKB evidence/draft), Main kernel version, inner run ID, post/source identity where already permitted, request/invocation correlation, timestamp, outcome/status, safe error category, provider acceptance/definitive pre-send rejection/uncertain-send state, latency/duration, tool-call stage, CLI invocation and same-turn passage/provenance result. Include authoritative token/cost fields only when exposed. Do not infer request counts from logical posts or catalogue counters.
4. **Accumulate across runs.** Maintain raw rows and cumulative per-model totals/rates across normal runs, separately by model/variant and task type. At minimum report eligible/catalogue count, selected count, physical sends, accepted responses, provider/free-limit/rate-limit/auth/region/timeout/other errors, native tool calls, RKB CLI invocations, same-turn passage successes, latency distribution and authoritative usage/cost where available. Keep raw rows inspectable and ensure grouped totals reconcile exactly to raw physical rows. Reuse the existing model-usage ledger and accepted checkpoint/audit persistence; do not add a parallel service, queue, daemon, timer, controller or duplicate database. If the present persistence cannot retain cross-run totals, identify the exact gap and propose the smallest extension to an existing accepted persistence path before implementation.
5. **Keep availability and quality distinct.** FIOO-020 owns catalogue eligibility and per-model runtime/provider/tool-call/retrieval availability evidence. FQO/EXP-002 owns model-level output quality: label each output with exact model ID/variant and report per-model screening yield, precision/recall/false negatives where denominator permits, abstention, evidence fidelity/citation validity, factuality/usefulness of drafts and latency. Do not collapse all OpenCode outcomes into one aggregate row. Missing or underpowered quality evidence remains UNKNOWN, not a ranking.
6. **Preserve production safety.** One model per post. Do not fan out one operational post to multiple OpenCode models, seek a better verdict after a valid answer, replay an uncertain potentially billed request, or turn a provider failure into a negative. Use existing safe pre-send/terminal-failure semantics and reconcile uncertain sends before any allowed fallback. Rotate across distinct eligible posts/normal cycles, not through an unbounded same-post fallback loop.
7. **No synthetic volume.** Gather evidence from existing receipts and ordinary value-bearing Main cycles only. No no-op/unchanged Kaggle run, repeat-only test series, standalone provider probe, extra quota request or paid inference just to fill a matrix. Do not enlarge Main's post/source workload or bypass the existing FQO-owned prefilter. Do not change UR-025.

## Immediate execution sequence

- First reconcile the existing FIOO-009 candidate list and the already-produced Main /45, /57 and /61 model ledgers. Explicitly separate historical Big Pickle success from current /61 Crux Alpha failures; a Crux-only failure is not pool-wide evidence. Do not repeat catalogue exploration already present in FIOO-009.
- Inspect the existing model-selection and usage-recording path in current Main source. Determine why successive normal runs keep selecting opencode/crux-alpha-free and where per-run usage rows/counters are reset or retained. MAIN-010 owns the current selected-model continuity change; do not compete with its active writer or overwrite its handoff. Reconcile with that owner before taking any overlapping Notebook scope.
- Define the minimal balanced candidate-selection rule using the existing state/persistence, then add focused regressions proving a sequence of distinct eligible posts covers the least-covered candidates, shared-pool exhaustion does not reset selection to the same default next run, and a valid post result is never re-run through another OpenCode model.
- Add a raw and cumulative per-model ledger whose grouped totals reconcile to the raw attempts, with explicit UNKNOWN for unexposed provider/cost fields. Test old receipts and cross-run restore/continuation so history is not reset when a new Main cycle starts.
- Run the changed, exact-SHA-pinned Notebook only through the existing official Main workflow after the sole Notebook writer is released; debug the actual Main result and independently read back the same-version output/checkpoint. Catalogue or local fixture tests alone do not qualify a model.
- Supply the per-model cohort output to EXP-002/FQO. Keep the first operational pair path moving on any already-qualified runner; do not make first-pair generation wait for the full nine-model quality study.

## Acceptance

- A dated, source-backed catalogue matrix lists all current free zero-cost text/tool-call candidates; the nine historical IDs above are reconciled one by one as currently eligible, unavailable, removed, changed alias or UNKNOWN.
- Normal value-bearing Main runs show actual physical inference attempts for multiple eligible OpenCode model IDs, including Big Pickle whenever it remains eligible; each attempt is tied to exact Main version/run and post/task type. The selection sequence demonstrates least-covered rotation across distinct posts/runs rather than one-model-only repetition.
- If the allowance is shared, receipts prove the permitted total was not exceeded and that subsequent normal runs advance model coverage instead of restarting with the same model.
- Per-model raw attempt rows, grouped summaries and cumulative cross-run statistics reconcile exactly; persistence survives the existing checkpoint/restart boundary. No fabricated zero, inferred success, hidden retry, or loss of prior model history.
- Per-model same-turn/tool/CLI/passage success rates are distinguishable from provider-only availability. EXP-002/FQO returns a separate model-level quality comparison with explicit denominators and UNKNOWNs.
- At least one real Main-originated provider/runtime observation exists for every model that remains currently eligible before declaring full-pool coverage. A candidate may be marked unavailable only on exact evidence scoped to its model and run; a failure from another model cannot close it.
- One selected backend/model per production post, no same-post fan-out/quality cascade, no duplicate uncertain send, no paid inference, no direct-key/controller bypass, DB/Dataset writes=0 and VK writes=0 during commissioning.
- The task is DONE only after code/tests are integrated into canonical main, the changed Main run reaches terminal state, and independent same-run receipt/checkpoint readback verifies the coverage and cumulative-ledger criteria. A prepared candidate, task dispatch, catalog snapshot or provider COMPLETE alone is not DONE.

## Explicit non-goals

No new provider client, model registry service, scheduler, queue, worker, timer, watchdog, per-model synthetic quota, shared-pool bypass, local retry/fallback framework, second database, telemetry service, raw IP capture, raw secrets, model fan-out in production, same-post quality cascade, or unrelated filter/UR-025 change. Reuse existing OpenCode inventory, usage ledger, model-selection path, Main receipt and checkpoint. Keep the existing FQO prefilter and Main workload limits unchanged.

## Current evidence at registration — 2027-01-01

- FIOO-009's existing packet already has the nine-model inventory. The catalogue snapshot is historical and did not verify live inference for every candidate.
- Main /45 previously recorded 9 inference_ok source attempts including opencode/big-pickle, and one separate provider_rate_limit on opencode/crux-alpha-free. The real OpenCode same-turn rkb_search test returned Dataset-backed passage/source/page/provenance for Big Pickle. This establishes that Big Pickle must not be forgotten; it does not qualify every other candidate or every future runtime context.
- Main /61 processed 28 posts and selected only opencode/crux-alpha-free; all 28 post-level attempts ended inference_error, with 0 native RKB calls and 0 candidates/drafts. This is a Crux-specific observed failure set, not evidence that the whole free OpenCode pool is unavailable.
- The exact error/billing/pre-send disposition for /61 remained UNKNOWN in the current Handoff; do not duplicate any potentially accepted request based on the error label alone.
- No new model inference, provider send, Kaggle operation, Notebook edit, code/test write, SQL/DB/Dataset mutation or VK write was performed to register this task.

## Required executor report

Report the exact current eligible model count and IDs, dated inventory source, per-model coverage/denominators, shared-vs-model-specific allowance evidence, raw-ledger reconciliation, cumulative persistence mechanism, changed source/test/Notebook SHAs, one distinguishing test, exact Main push/run IDs and same-run output/checkpoint readback. Explicitly separate catalogue eligibility, physical send, provider response, native tool call, CLI result, evidence quality and draft quality. Preserve every UNKNOWN; no global OpenCode conclusion from a single model.
