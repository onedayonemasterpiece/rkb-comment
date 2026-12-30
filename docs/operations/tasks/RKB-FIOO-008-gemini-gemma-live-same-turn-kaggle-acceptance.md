# RKB-FIOO-008 — Standard Gemini and hosted Gemma same-turn Dataset acceptance

**Task ID:** `RKB-FIOO-008`  
**Problem Key:** `inference.gemini-gemma-shared-controller-rkb-tool`  
**Task type:** `RUNTIME_DELIVERY / P0`  
**Status:** DRAFT — not dispatchable until RKB-INT-001 pins and integrates the Main default runtime, and FIOO-001 / FIOO-005 confirm the existing controller route and handler/CLI topology there. No Product Value Owner kernel choice is required.  
**Role sponsor:** FIOO  
**Dependencies:** RKB-INT-001 Main-default runtime integration and compatible source/input pins; FIOO-001 controller/runtime eligibility in Main; FIOO-005 Main same-runtime topology; FIOO-002 structured Google client; FIOO-003 mock handler contract; PG-001 Dataset-direct CLI component baseline.

## Current target rule

All live Gemini/Gemma acceptance runs target the one integrated Main kernel `154177798` by default, after INT-001 pins compatible source/Notebook/Dataset inputs and establishes the shared CLI/data plane there. Main is the owner-directed technical default under INT-000's evidence-backed recommendation; no additional owner selection is required. Re-evaluate only if fresh technical evidence proves Main infeasible.

PG Lab 155273942 is an accepted retrieval/debug component baseline only. Do not run production Gemini/Gemma acceptance there or treat it as a final runtime; reuse its evidence and validate the fully integrated path in Main.

## Outcome

Standard Gemini GenerateContent and hosted Gemma GenerateContent each originate a native function call, invoke the one provider-neutral RKB CLI against the latest Dataset-backed read-only PostgreSQL in integrated Main, and receive actual passages/source IDs/locators/provenance in their own same model turn. Both calls retain the existing shared controller and accounting path.

## Entry conditions

1. RKB-INT-000's source-backed comparison is complete and Main is the default technical target under the owner's current direction; no owner approval step remains.
2. RKB-INT-001 has pinned compatible Notebook/source/latest-Dataset inputs and integrated the Dataset, read-only PostgreSQL, shared CLI and monitor into Main; the same-runtime CLI/data-plane path is available for provider handler co-location.
3. FIOO-001 has confirmed the existing shared GoogleAIClient/controller/SecretsProvider route, alias presence (names and booleans only), configured Gemini Developer API vs hosted Gemma model route, normal policy/quota eligibility and accounting in Main. Use the existing six owner-confirmed aliases opaquely; no raw values, direct-key bypass or new credentials.
4. FIOO-005 has confirmed that the native Gemini/Gemma handler and adjacent RKB CLI execute in the same Dataset-bearing runtime/process and return the correlated result to the same turn. No MCP, HTTP, socket, network listener or other transport.
5. Exact handler, Google client and CLI source revisions are pinned and reviewed against the current RKB PR #8 and events-bot PR #1168 candidates. Preserve public API compatibility, original candidate Content, the generation budget and the three-field CLI request contract (`query`, `source_ids`, `invocation_id`). PRs/CI are candidates/evidence only; do not call them merged, deployed or CI-green.
6. PG-001's latest-Dataset read-only PostgreSQL + shared CLI result remains a component baseline. Main must independently mount/open its Dataset and return real passages; PG Lab outputs are not substituted for integrated-runtime evidence.

## Execution

Pin exact handler/client/CLI commits and blobs that are present in the Main Notebook/runtime. Use the existing native GenerateContent function-call handlers and the existing GoogleAIClient, SecretsProvider, shared controller, limiter and accounting. Execute two independent provider turns in integrated Main: standard Gemini, then hosted Gemma. Each handler calls the adjacent shared RKB CLI with `query`, optional `source_ids` and `invocation_id`, correlates the result, and returns real passages/source IDs/locators/provenance to that same model turn.

Run only a genuinely changed, SHA-pinned Notebook in integrated Main through the official authenticated Kaggle route. Debug an observed target-runtime failure at its actual stage: import/init, existing controller reservation/finalization, provider response, function callback, CLI exit/stderr, PostgreSQL search or output serialization. Read back the exact same-run inner result and output artifacts. Capture for each provider the native function call, model/turn correlation, CLI invocation, actual excerpt, book/document/source/passage IDs, printed-page locator, provenance, provider usage and controller accounting. Credentials remain opaque. SQL is read-only; VK writes remain zero.

No PR merge/deploy, controller or ACL mutation is part of this task. No duplicate provider request while the exact same paid operation may be live.

## Mandatory Kaggle run

Required in the INT-001-integrated Main runtime, with the latest Dataset attached and opened read-only in that same runtime. PG Lab 155273942 is component baseline only, not a production acceptance target. Local mocks are supplementary and never substitute for live acceptance. Do not download the PostgreSQL Dataset blob to DevCoveer.

## Acceptance

Two independent exact-source, same-runtime live receipts: one standard Gemini and one hosted Gemma. Each proves:
- a model-originated native function call;
- use of the existing shared controller and accounting path without bypass;
- invocation of the one shared RKB CLI in the Main Dataset-bearing runtime;
- real latest-Dataset-backed PostgreSQL passages, source/document/book IDs, page locators, excerpts and provenance returned to that same model turn;
- exact Notebook/source pins, kernel identity, provider/run/operation receipts, redacted logs, output names/bytes/SHA-256 and independent same-run readback;
- usage/cost reconciled under configured policy; SQL/DB/Dataset writes=0, VK writes=0, raw secrets exposed=0.

A mock pass, source review, PG Lab component receipt, PR status or provider `COMPLETE` alone is not live acceptance. Preserve one provider's proven success if the other fails; the task remains open until both pass.

## Closure

Set DONE only after both provider-specific live receipts satisfy all criteria above in the same integrated Main runtime. Do not dispatch while entry conditions are unmet.
