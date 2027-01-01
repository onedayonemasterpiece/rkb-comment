# RKB-INFER-001 — Select one production inference backend per post

**Task ID:** RKB-INFER-001  
**Problem Key:** inference.production.single-runner-quota-fallback  
**Task type:** NOTEBOOK_CODE / P0  
**Priority:** P0  
**Status:** DRAFT — implement after SCREEN-002 has a source-native original manifest and MAIN-010, FIOO-010, FIOO-011, FIOO-015/FIOO-018 have independently accepted their supported Main caller paths. Do not wait for this task to start laboratory debugging.  
**Role sponsor:** Global Driver; FIOO owns provider-specific implementation; FQO reviews quality/denominators  
**Dependencies:** RKB-SCREEN-002; RKB-MAIN-009; RKB-MAIN-010; RKB-FIOO-010; RKB-FIOO-011; RKB-FIOO-015; RKB-FIOO-018; existing shared-controller reservation/usage contract. RKB-EXP-002 informs later secondary-tier ordering but is not a gate to the first live draft pairs.  
**Target:** Main kernel `154177798`; existing monitor/candidate/audit/outbox/pair persistence and the existing four caller adapters. No new runtime or storage service.  
**Canonical repository:** `onedayonemasterpiece/rkb-comment`, default branch `main`.

## Outcome

For each genuine source-native original, production chooses one inference backend for that post's screening and optional supplemental comment draft. One post is not fanned out to all four models in production. Across different posts and runs, the system may use all four as quota/availability changes. Every draft/pair records the exact selected backend/model so the owner can see which inference prepared it.

The four-way same-original fan-out exists only in laboratory mode (EXP-002). It is isolated from operational routing, candidate decisions and comment publication. A lab result must not produce duplicate operational candidates or comment pairs.

## Initial priority and request budgets

1. **OpenCode first:** use its existing free allowance while the ordinary provider/runtime state says it is available.
2. **Gemini Live second:** use one persistent Live interaction per post; it may call the existing RKB CLI repeatedly within that session.
3. **Standard Gemini and hosted Gemma third:** both are the reserve tier. Until EXP-002 yields real comparative evidence, use a deterministic provisional tie-break (Gemini before Gemma); this is not a claim that Gemini is better. The tie-break can be updated from measured yield, evidence fidelity, latency and accounted cost.

Initial standard-Gemini ceiling: **100 actual provider generation requests per Main run** (not 100 posts). Count real provider generations, including any supported follow-up generation or retry; do not count only logical posts. Enforce this ceiling only if the existing shared controller can reliably apply and receipt it. If that mechanism does not exist, do not add a local counter or second quota ledger: mark the Gemini tier's 100-request cap as unimplemented/UNKNOWN and keep the route within existing stricter admission policy until the owner resolves it. OpenCode free-quota and Live cost/time limits remain owned by their current admission/controller mechanisms.

## Safe fallback semantics

- Move to the next priority only on definitive controller pre-send denial, exhausted configured quota, or a terminal provider-unavailable result whose request/usage state is already known and accounted.
- If mark-sent/provider acceptance may have occurred and the result/charge is uncertain, do not immediately send to another model. Resolve the same request through the existing controller/provider ledger; never create duplicate billed inference merely to hide an unknown outcome.
- A valid `keep`, `review`, negative decision or abstention is a terminal response from the selected backend. Do not send the post to another model to seek a more positive verdict or better-sounding draft.
- A failed caller never discards the original. Preserve its audit outcome and continue to the next backend only under the safe semantics above.
- If no backend is admitted, retain the original and a truthful unavailable outcome in existing audit/outbox; do not invent a candidate or draft.

## Per-post contract

The selected backend receives the unmodified original and the existing provider-neutral RKB CLI tool contract. It returns one strict result: screening decision/reason, exact RKB evidence references, uncertainty/abstention, and an optional supplemental comment draft only when useful evidence genuinely adds to the post. Every citation must be a strict subset of the actual CLI results for that selected post. No second inference backend authors the same post's draft.

Persist on the existing post/candidate/pair/audit record: selected provider and model ID; attempted provider/admission outcomes; actual provider/controller request/lease/usage IDs; for Live, interaction/session and each tool-call ID; each distinct CLI invocation UUID; exact evidence source/passage/page locators; and the resulting decision/draft or abstention. Reuse existing persistence; do not create a router registry or new table.

## Implementation boundaries

- One selected provider execution per post; fallback attempts that were rejected before send do not count as a second model execution.
- Use the existing shared controller for all Gemini/Gemma/Live admission, secret delivery and usage accounting. Never call provider endpoints or use raw credentials outside it.
- Reuse the existing OpenCode, standard Gemini, hosted Gemma and Live caller adapters. Do not introduce a generic agent framework or duplicate provider clients.
- OpenCode, standard Gemini and hosted Gemma retain their existing bounded one-shot caller/tool contract; do not add a multi-search agent loop to those paths. For Live only, preserve one WebSocket interaction across repeated model-originated tool calls; do not rebuild an outer client-side model loop that sends a new prompt per search.
- Keep the one Main kernel, one shared RKB CLI, latest mounted Dataset PostgreSQL read-only, DB/Dataset writes zero, VK writes zero until the one-time go-live gate.

## Acceptance

- A deterministic test demonstrates OpenCode admission and quota exhaustion selecting Live for the next eligible post without fan-out.
- Further tests show Live is selected after OpenCode definitive unavailability; standard Gemini's 100 actual generation/Main-run ceiling is enforced and receipted by the existing shared controller, or explicitly remains UNKNOWN/BLOCKED when no such control exists (no local counter); Gemma is selected only when higher tiers are unavailable/not admitted.
- The secondary Gemini/Gemma tie-break is recorded as provisional until EXP-002; after the experiment, the registry/packet records the evidence-based order. No quality ranking is inferred before measurements.
- A valid `review`/negative/abstain result stops routing for that post; an uncertain provider send/usage outcome does not trigger a second provider call; controller admission denial safely falls through.
- One real Main turn proves one selected provider handles the post and returns an evidence-backed screening result plus optional draft; original source identity/text/provenance remains durable; exact provider attribution is visible on the POST→COMMENT-DRAFT pair.
- Receipts prove no per-post multi-provider fan-out, no duplicate provider send, no direct-key path, no new queue/table/service, DB/Dataset writes=0 and VK writes=0.

## Closure

DONE only after focused tests and a changed real Main run prove single-provider per-post selection, safe fallback, quota accounting, truthful attribution and durable same-run readback. EXP-002 remains the separate four-caller lab comparison and quality input; it is not operational fan-out.

## Required executor report

Read and apply https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md. Name who observes the failure, the exact observed failure/root component, the one distinguishing test, the net production-line delta and what was deliberately not added. In the PR description include the required keep/delete table. No new retries, queues, workers, timers, registries, controllers or provider clients.
