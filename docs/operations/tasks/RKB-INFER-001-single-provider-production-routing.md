## CURRENT OWNER CORRECTION — 2027-01-01 — OpenCode is a free-model pool, not one default model

OpenCode first means the eligible OpenCode free-text/tool-call pool, not repeated use of one hardcoded/default model. RKB-FIOO-020 now owns current catalogue eligibility, coverage across distinct eligible posts/ordinary runs, and cumulative per-model runtime telemetry. The dated nine-candidate baseline (including opencode/big-pickle) is recorded in FIOO-009 and expanded in FIOO-020; refresh current eligibility from supported evidence rather than treating the historical list as an immutable allowlist.

The selected OpenCode model must advance across eligible candidates by least-covered/fair rotation. If the free allowance is shared across models, distribute the permitted ordinary product requests across eligible model identities; if the allowance runs out, the next already-justified normal run resumes with the least-covered candidate rather than resetting to the same default. A run with one model only is not pool-wide availability evidence. Record exact model ID/variant, run, task type and physical outcome, then retain cumulative per-model results across runs.

This rotation is across different posts and normal runs. Production still uses exactly one selected model per post: no same-post fan-out, retry after a valid answer, quality cascade, duplicate uncertain send or synthetic provider probe. A failure from opencode/crux-alpha-free is evidence about that selected model/request only, not about Big Pickle or the OpenCode pool.

RKB-FIOO-020 is required for **final OpenCode pool coverage and routing acceptance**. It does not block initial independent caller qualification or the first real POST→COMMENT-DRAFT pair when another already-qualified runner is available. EXP-002/FQO must report output quality by exact OpenCode model ID/variant rather than aggregating the entire OpenCode provider into one score.

---

## CURRENT OWNER CORRECTION — 2027-01-01 — Live has no provider quota; app post budget and existing filters bound its use

This correction supersedes any lower wording that puts Gemini Live under the common cross-project limits framework or assigns Live a provider quota, controller admission, paid/free, alias/project, or per-post cost/time gate.

- Gemini Live 1 is unlimited at the provider-admission layer for this product and is outside the common cross-project limits framework. FIOO-019 covers standard Gemini and hosted Gemma only. Do not add Live to that framework or wait for FIOO-019 before Live can be selected.
- Live use is finite because the RKB application processes a bounded number of source posts. Reuse the existing Main per-cycle acquisition/workload envelope: at most 28 selected wall sources, no more than one post-level triage item per selected wall per normal cycle (new or pending/retry). This is an upper bound of 28 wall-post inference inputs before filtering; Live sessions are only for posts that pass the existing primary filter and are selected as Live by this router. Do not enlarge that envelope or introduce a separate Live call counter. Separate crawler discovery is not part of the Live-post budget: the current Main code separately caps discovery at 4 relation pages and 20 discovered-source samples, which use `triage_source` for source inclusion/review/exclusion, not Live post screening. The executable Main configuration/metrics (`wall_source_batch_limit` ≤28; `posts_per_source_limit` =1) are authoritative. The Notebook's introductory Markdown still says 20 sources and is stale; do not use that prose as the runtime cap.
- The existing recall-first deterministic prefilter is already an owned project stage; RKB-PIPE-001 identifies FQO as its owner and records keep / safely exclude / uncertain-pass-through outcomes. Run that existing filter before any inference. Safely excluded posts consume no inference capacity. Preserve uncertain pass-through and immutable UR-025. Do not create a filter task, duplicate its owner, or change thresholds in this routing task.
- The standard Gemini/Gemma callers use the common framework's ordinary admission decision. OpenCode keeps its existing allowance behavior. Live is exempt. Keep one selected backend per eligible post; never fan out.

# RKB-INFER-001 — Select one production inference backend per post

**Task ID:** RKB-INFER-001  
**Problem Key:** inference.production.single-runner-quota-fallback  
**Task type:** NOTEBOOK_CODE / P0  
**Priority:** P0  
**Status:** DRAFT — implement after MAIN-010, FIOO-010, FIOO-011 and FIOO-015/FIOO-018 have independently accepted their supported Main caller paths. One of the 20 complete source-native originals in SCREEN-002 v52 is sufficient to qualify each caller and seed the first operational pair; do **not** wait for SCREEN-002's separate 8-textless-row / protected-SQLite closure. That full recovery remains an independent G5 source-quality requirement and must not be reported DONE. Do not wait for this task to start laboratory debugging.  
**Role sponsor:** Global Driver; FIOO owns provider-specific implementation; FQO reviews quality/denominators  
**Dependencies:** one usable original from SCREEN-002 v52 (20 complete originals are already available; full SCREEN-002 8-textless-row / SQLite closure remains a parallel G5 data-quality requirement); RKB-MAIN-009; RKB-MAIN-010; RKB-FIOO-010; RKB-FIOO-011; RKB-FIOO-015; RKB-FIOO-018; RKB-FIOO-019 for standard Gemini/Gemma only; RKB-FIOO-020 for final OpenCode free-pool coverage/availability and cumulative model telemetry; the FQO-owned existing recall-first prefilter and current Main per-cycle wall-post budget. RKB-EXP-002 reports model-level quality and informs later tier ordering but is not a gate to the first live draft pairs. FIOO-020 likewise does not block the first pair when another accepted runner is available.  
**Target:** Main kernel `154177798`; existing monitor/candidate/audit/outbox/pair persistence and the existing four caller adapters. No new runtime or storage service.  
**Canonical repository:** `onedayonemasterpiece/rkb-comment`, default branch `main`.

## Outcome

For each genuine source-native original, production chooses one inference backend for that post's screening and optional supplemental comment draft. One post is not fanned out to all four models in production. Across different posts and runs, the system may use all four as OpenCode availability or standard Gemini/Gemma framework decisions change; Live has no provider quota gate and is bounded by the application's per-cycle post workload. Every draft/pair records the exact selected backend/model so the owner can see which inference prepared it.

The four-way same-original fan-out exists only in laboratory mode (EXP-002). It is isolated from operational routing, candidate decisions and comment publication. A lab result must not produce duplicate operational candidates or comment pairs.

## Initial priority and request budgets

1. **OpenCode first:** treat the currently eligible free text/tool-call models as a pool. Use least-covered/fair model selection across distinct eligible posts and ordinary runs, with per-model runtime/usage evidence from FIOO-020. Do not repeatedly select one configured default while other eligible candidates remain untested. If the allowance is shared, distribute permitted requests across candidates; after exhaustion, continue with the least-covered candidate on the next value-bearing normal run. Keep one selected model per post.
2. **Gemini Live second:** use one persistent Live interaction per post; it may call the existing RKB CLI repeatedly within that session.
3. **Standard Gemini and hosted Gemma third:** both are the reserve tier. Until EXP-002 yields real comparative evidence, use a deterministic provisional tie-break (Gemini before Gemma); this is not a claim that Gemini is better. The tie-break can be updated from measured yield, evidence fidelity, latency and accounted cost.

Initial standard-Gemini ceiling: **100 actual provider generation requests per Main run** (not 100 posts). Count real provider generations, including any supported follow-up generation or retry; do not count only logical posts. Enforce this ceiling only if the existing shared controller can reliably apply and receipt it. If that mechanism does not exist, do not add a local counter or second quota ledger: mark the Gemini tier's 100-request cap as unimplemented/UNKNOWN and keep the route within existing stricter admission policy until the owner resolves it. OpenCode availability remains governed by its existing allowance. Gemini Live has no provider quota/cost admission gate; its operational usage is bounded by the existing app-side post workload (≤20 wall-post inputs/cycle before prefilter) and FQO's existing primary filter.

## Safe fallback semantics

- Move to the next priority only on definitive controller pre-send denial, exhausted configured quota, or a terminal provider-unavailable result whose request/usage state is already known and accounted.
- If mark-sent/provider acceptance may have occurred and the result/charge is uncertain, do not immediately send to another model. Resolve the same request through the existing controller/provider ledger; never create duplicate billed inference merely to hide an unknown outcome.
- A valid `keep`, `review`, negative decision or abstention is a terminal response from the selected backend. Do not send the post to another model to seek a more positive verdict or better-sounding draft.
- A failed caller never discards the original. Preserve its audit outcome and continue to the next backend only under the safe semantics above.
- If no backend is admitted, retain the original and a truthful unavailable outcome in existing audit/outbox; do not invent a candidate or draft.
- A pre-send free-limit denial before the first required screening generation may route that original to the next admitted backend. A quota denial after the selected backend has already returned a valid screening result must not trigger a second provider on that same post; record the missing evidence/draft step honestly and route the next eligible post with the shared controller's current state.

## Main /57 quota evidence — routing behavior, not a new task

Main kernel `154177798/57` is terminal COMPLETE; its inner run `rkb-vk-monitor-20270101T073857Z` is PARTIAL. The same-run usage ledger records 32 attempts: 20 `inference_ok`, 10 `provider_free_limit` (one source-level and nine RKB-evidence attempts), and two `provider_rate_limit` source attempts. Both post-level screening generations that were actually sent returned `inference_ok`. After the OpenCode free-text pool was exhausted by source/RKB-evidence work, 26 subsequent posts were recorded as `triage_error/provider_free_limit`; these 26 rows are not 26 accepted provider sends or 26 billable failures. There were no Gemini, hosted-Gemma or Live calls. The two source-level `provider_rate_limit` events are a separate case already covered by MAIN-006.

This is evidence that the OpenCode free allowance can be exhausted during an ordinary run and that the next posts need a different admitted runner. It is not a reason to weaken UR-025, convert unavailable into a negative, or open a duplicate provider-error task.

Routing distinction required by this evidence:
- If the selected backend's **first required screening generation** is definitively denied before send because its existing free/quota allowance is exhausted, the router may select the next admitted backend for that same original, preserving the denied attempt and exact provenance.
- Once a backend has returned a valid screening generation for a post, it remains that post's selected backend. A later RKB-evidence or optional-draft substep that is denied before send is recorded as unavailable/abstention on the existing record; do not call a second provider solely to complete, improve or make that same post more positive. The router selects the next admitted backend for the next eligible post using the shared controller's current state.
- If send/acceptance or usage is uncertain, reconcile the existing controller/provider ledger before any fallback. Never replay a possibly billed model call.

## Per-post contract

The selected backend receives the unmodified original and the existing provider-neutral RKB CLI tool contract. It returns one strict result: screening decision/reason, exact RKB evidence references, uncertainty/abstention, and an optional supplemental comment draft only when useful evidence genuinely adds to the post. Every citation must be a strict subset of the actual CLI results for that selected post. No second inference backend authors the same post's draft.

Persist on the existing post/candidate/pair/audit record: selected provider and model ID; attempted provider/admission outcomes; actual provider/controller request/lease/usage IDs; for Live, interaction/session and each tool-call ID; each distinct CLI invocation UUID; exact evidence source/passage/page locators; and the resulting decision/draft or abstention. Reuse existing persistence; do not create a router registry or new table.

## Implementation boundaries

- One selected provider execution per post; fallback attempts that were rejected before send do not count as a second model execution.
- Use the existing common limits framework for standard Gemini and hosted Gemma admission, secret delivery and usage accounting. Gemini Live is explicitly outside that framework; preserve its final usage receipt as telemetry and use the application's existing post workload budget to bound how many posts are routed to it. Never call provider endpoints or use raw credentials outside the respective existing guarded paths.
- Reuse the existing OpenCode, standard Gemini, hosted Gemma and Live caller adapters. Do not introduce a generic agent framework or duplicate provider clients.
- OpenCode, standard Gemini and hosted Gemma retain their existing bounded one-shot caller/tool contract; do not add a multi-search agent loop to those paths. For Live only, preserve one WebSocket interaction across repeated model-originated tool calls; do not rebuild an outer client-side model loop that sends a new prompt per search.
- Keep the one Main kernel, one shared RKB CLI, latest mounted Dataset PostgreSQL read-only, DB/Dataset writes zero, VK writes zero until the one-time go-live gate.

## Acceptance

- Per-model raw attempt rows, grouped summaries and cumulative cross-run statistics for every currently eligible OpenCode model reconcile exactly to physical sends. One Crux Alpha failure or one Big Pickle success is never treated as pool-wide evidence; full OpenCode routing acceptance consumes FIOO-020, while first-pair generation may proceed on another already-qualified runner.
- A deterministic test demonstrates OpenCode allowance exhaustion selecting Live for the next eligible, prefilter-passing post without shared-framework admission or per-post Live quota; the test also proves the current per-cycle post budget prevents extra Live interactions beyond the eligible input set.
- A definitive pre-send denial of the first required screening generation may fall through for that original; a later RKB-evidence/draft quota denial after a valid screening generation does not invoke a second backend for that same post, while the next eligible post selects the next admitted backend.
- Further tests show Live is selected after OpenCode definitive unavailability without a provider-quota gate; standard Gemini/Gemma are admitted by the common framework (and standard Gemini's optional 100-actual-generation/Main-run ceiling remains distinct/UNKNOWN if not enforceable—no local counter); Gemma is selected only when higher tiers are unavailable/not admitted.
- The secondary Gemini/Gemma tie-break is recorded as provisional until EXP-002; after the experiment, the registry/packet records the evidence-based order. No quality ranking is inferred before measurements.
- A valid `review`/negative/abstain result stops routing for that post; an uncertain provider send/usage outcome does not trigger a second provider call; controller admission denial safely falls through.
- One real Main turn proves one selected provider handles the post and returns an evidence-backed screening result plus optional draft; original source identity/text/provenance remains durable; exact provider attribution is visible on the POST→COMMENT-DRAFT pair.
- Receipts prove no per-post multi-provider fan-out, no duplicate provider send, no direct-key path, no new queue/table/service, DB/Dataset writes=0 and VK writes=0.

## Closure

DONE only after focused tests and a changed real Main run prove single-provider per-post selection, safe fallback, quota accounting, truthful attribution and durable same-run readback. EXP-002 remains the separate four-caller lab comparison and quality input; it is not operational fan-out.

## Required executor report

Read and apply https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md. Name who observes the failure, the exact observed failure/root component, the one distinguishing test, the net production-line delta and what was deliberately not added. In the PR description include the required keep/delete table. No new retries, queues, workers, timers, registries, controllers or provider clients.


## Decision record — 2027-01-01 — existing controller has no per-Main-run generation ceiling

A bounded read-only source inspection for the 100-actual-generations-per-Main-run question found no such capability in the accepted RKB-owned shared-controller contract:

- Canonical `google_ai/client.py` blob `dba3f62b5441fefd5b61a6a83a2139daf1c61472`: `reserve_external_call` (lines 1331–1417) creates a lease for one provider POST and sends `p_request_uid`, `p_attempt_no`, `p_consumer`, `p_account_name`, `p_model`, `p_reserved_tpm`, and candidate key IDs to `google_ai_reserve`. The external lease retains request/attempt, consumer/account/model, token reservation, key alias and minute/day buckets; it has no Main-run identifier.
- The accepted controller contract is `google_ai_project_model_atomic_v1` with `rolling_60s_pacific_day_v2` buckets. Reservation returns/records provider quota dimensions `rpm`, `tpm`, and `rpd` scoped to Google Cloud project/model, not a specific Main kernel run. The ordinary finalizer `google_ai_finalize` records per-request usage tokens, duration and provider status; the external finalizer similarly records one provider interaction and usage.
- The existing client regression `tests/test_google_ai_client_rkb.py` blob `723579c1865b470b4ad35d7e956a971e975630b4` asserts the exact reserve RPC payload key set at lines 44–52; it contains no run ID or per-run count.
- The accepted RKB tool-turn helper `scripts/production/rkb_googleai_rkb_cli_tool_turn.py` blob `7c12c54298a26e13d8ed451b8b43e4c0c7f4d8ae` captures usage for each actual generation call (function-call and, when needed, final generation), but delegates admission/accounting to the shared client and introduces no run-scoped limiter.

**Decision:** the existing controller can account for each actual generation request and enforce its project/model rolling-minute and Pacific-day quotas, but cannot enforce or receipt the proposed 100-generation ceiling per Main run. Keep that optional ceiling explicitly **UNKNOWN / unimplemented** under the existing packet rule. Do not add a Notebook-local counter, second ledger, new controller field or other substitute. This is not a new dependency or owner gate: the selected-runner implementation must continue to use existing shared-controller admission/usage accounting and any stricter existing provider quota. The separate caller/runtime dependencies still govern when RKB-INFER-001 can move out of DRAFT.

No code, tests, provider calls, reservations, Kaggle/Notebook operations, credential reads, SQL/DB/Dataset writes or VK actions were performed by this investigation.
