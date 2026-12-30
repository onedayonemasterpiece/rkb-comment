# RKB-FIOO-008 — Live Gemini and hosted Gemma same-turn Dataset acceptance

**Task ID:** RKB-FIOO-008  
**Problem Key:** inference.gemini-gemma-shared-controller-rkb-tool  
**Task type:** RUNTIME_DELIVERY / P0  
**Status:** DRAFT — not dispatchable until FIOO-001 and FIOO-005 establish a permitted runtime route and exact co-location topology.  
**Role sponsor:** FIOO  
**Dependencies:** PG-001 DONE; FIOO-002 supporting client; FIOO-003 mock handler; FIOO-005 topology; FIOO-001 controller/runtime eligibility.

## Outcome

Standard Gemini GenerateContent and hosted Gemma GenerateContent each originate a native function call, invoke the one provider-neutral RKB CLI against latest Dataset PostgreSQL inside Kaggle, and receive actual passages/source IDs/locators/provenance in their own same model turn.

## Entry conditions

1. Safe redacted PG Lab runtime/controller evidence proves Google AI importability, secure-input and alias presence, dedicated limiter readiness, model route and active policy/quota eligibility. No raw secret values.
2. FIOO-005 proves the supported handler/CLI co-location and exact callback sequence. Do not retry its old closed read/reconcile attempts.
3. Exact handler and Google client source revisions are pinned and reviewed against PR #8 and PR #1168. Preserve public API compatibility, candidate-Content behavior and generation budget. The red CI audit remains visible; do not call it green.
4. PG-001 Dataset-direct read-only CLI acceptance remains the baseline.

## Execution

Pin exact handler/client/CLI commits and blobs; preserve CLI request fields query, source_ids and invocation_id. Run the native handler in the already-supported PG Lab Kaggle context that can open the mounted Dataset. No new bridge, transport, CLI fork, second controller or local Dataset copy. Reuse GoogleAIClient, SecretsProvider, existing controller, limiter and accounting. Credentials remain opaque. Push a changed SHA-pinned PG Lab Notebook through official Kaggle and run kernel 155273942. Execute Gemini and Gemma separately. Capture native function call, local CLI invocation, correlated result in the same model turn and full request/response evidence. Debug real Kaggle failures by stage: import/init, controller reservation/finalization, provider response, function callback, CLI exit/stderr, PostgreSQL and output serialization. Preserve redacted logs and exact error. Independently read back outputs and capture real passages, source/document IDs, printed page/locators, excerpts/provenance and truthful incomplete status.

## Mandatory Kaggle run

Required. PG Lab kernel 155273942, latest Dataset attached and opened read-only. Local mocks are supplementary only. Do not download the PostgreSQL blob to DevCoveer.

## Acceptance

Two independent exact-head live receipts, one Gemini and one Gemma. Each proves same-turn model-originated function calling through existing controller/accounting and local shared CLI, with real latest-Dataset passages/source IDs/locators/provenance. Notebook SHA, Kaggle version/run IDs, kernel ID, logs, output names/bytes/SHA-256 and independent readback retained. Usage/cost reconciled under configured policy; no bypass. DB writes 0, VK writes 0, raw secrets exposed 0.

## Closure

DONE only when both provider-specific live receipts satisfy all criteria. Preserve one provider's success independently if the other is unavailable. Do not start before entry conditions pass.
