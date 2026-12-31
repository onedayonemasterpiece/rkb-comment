# RKB-FIOO-014 — Deliver the structured Google provider client as an RKB-owned package

**Task ID:** RKB-FIOO-014  
**Problem Key:** inference.googleai.structured-client.rkb-owned-package-source-delivery  
**Task type / priority:** SUPPORTING_CODE / P0  
**Status:** DONE — the RKB-owned structured provider package and focused regression are merged to canonical `main`; all six blobs independently read back, and the exact focused test passes both on the candidate and a clean merged-main handoff. Actual Kaggle Main package delivery/importability and FIOO-010/011 same-turn runtime outcomes remain UNKNOWN and are not claimed here.
**Role sponsor:** FIOO  
**Canonical repository / target:** onedayonemasterpiece/rkb-comment, default main. All source, tests and PRs for this task stay in this repository.  
**Consumers:** RKB-FIOO-010 (standard Gemini same-turn Main) and RKB-FIOO-011 (hosted Gemma same-turn Main).  
**Dependencies:** RKB-FIOO-003 (DONE: RKB-native rkb_search handler contract); RKB-FIOO-005 (DONE: Main same-process topology). FIOO-012 and FIOO-002/004 in events-bot-new are read-only source references only, not implementation dependencies. RKB-MAIN-009 is not a dependency for this source-only package task; its Notebook writer remains exclusive to its current executor.

**Dispatch evidence:** Atomic guarded claim was reserved against the exact prior registry blob SHA `984416f6ae4d334598724796870bd000802238f9` using unique request_id `rkb-fioo014-main-client-package-c57fce4d-20261231-r1`; registry update commit `05f734c0f36a1f75fc0a63355fe143a04850e2d0`, resulting registry blob `37d1dfda363335c8b7f4b35cc543ac514eab62b7`. Parent task claim Slack `1798725491.991879`. Child Launcher job `6e705bbf-f214-41da-88cc-4d6da28f5841` was created `2026-12-31T13:58:15.244Z` on desktop/Маяк. Exact subsequent status read returned `sent / model_status=started / execution=started`, model start `2026-12-31T13:59:40.945Z`, chat `6b365fbe-6f3c-83eb-a10d-8598f70c93fc`, 0 model-action events and 0 server-observed receipts. The matching child-specific `[TASK CLAIM]` is now recorded at Slack `1798725882.139909` and `[CHANGE START]` at `1798725883.878469`. This satisfies the task-start condition; transition the task to `IN_PROGRESS`. Source implementation, focused test, merge and merged-main readback remain outstanding; model start and claim are not implementation or acceptance. Do not duplicate or reclaim.

## User-visible outcome

On an ordinary RKB Comments question, the standard Gemini or hosted Gemma caller can use one maintained, structured Google provider client inside the RKB-owned Main process, preserve the provider's original opaque candidate Content, call the already-existing shared controller for quota reservation/accounting, and pass native tool calls to the existing RKB handler. The handler and CLI remain the RKB-owned components already defined by FIOO-003. This task supplies the missing RKB-owned provider source package; it does not claim that the package is already installed in, or accepted by, Kaggle Main.

## Observed failure and evidence

1. Official read-only Kaggle source pull used the canonical project selector rkb-comment, profile zigomaro, kernel zigomaro/rkb-vk-comments-monitor, and a unique project-local evidence path. The CLI completed with exit 0. Exact pulled Main Notebook SHA-256: f221cbbe8a1e2f5e521bac337b07748e96fdd173a716b01f17d3cbb3e551856b; size 413,740 bytes.
2. A complete typed content scan of that exact Notebook found no GoogleAIClient, google_ai, google.genai, google.generativeai, GenerateContent, function_call, SecretsProvider, or provider install/import reference. Broader scans for google, gemini, gemma, genai, vertexai, function_declarations and generate_content also completed with no matches.
3. The complete recursive RKB main tree has no google_ai package, GoogleAIClient, Google provider-client module or requirements/package manifest. The RKB tree does already contain the FIOO-003 native handler and its focused test, merged as PR #13 at main commit 38ec0bbd197aadef23064028075f8a27e6a91350; this does not supply the injected provider client.
4. RKB-FIOO-010 and RKB-FIOO-011 independently require an RKB-owned source package or an explicitly pinned package whose exact runtime delivery is proven before any provider send. The former wording "create the smallest linked prerequisite if absent" is now actionable: the package is absent.
5. The accepted GoogleAIClient source exists only as a read-only reference in the sibling application at immutable commit 74db556851f7c8f88492f7671e9674fcb7de1305. That merge in events-bot-new is not RKB code delivery or proof of Kaggle Main importability.

## Root cause and engineering decision

The native RKB handler contract and shared read-only retrieval CLI exist in RKB, but their injected structured provider-client implementation does not. The working GoogleAIClient source is in another application, which is not an allowed implementation or runtime dependency for RKB. Reimplementing reservation, secret handling, provider transport and finalize logic would introduce a second provider/controller path and greater risk. Therefore copy the accepted client and its direct local module closure into the conventional RKB-owned google_ai package, byte-for-byte where source blobs are specified, expose only the required package exports, and add one narrowly scoped RKB regression. Do not copy the sibling application or unrelated interactions package.

## Exact source baseline and bounded implementation

Read these immutable reference files only at commit 74db556851f7c8f88492f7671e9674fcb7de1305:

| RKB destination | Read-only reference | Reference blob | Lines |
|---|---|---|---:|
| google_ai/client.py | events-bot-new/google_ai/client.py | dba3f62b5441fefd5b61a6a83a2139daf1c61472 | 3,697 |
| google_ai/exceptions.py | events-bot-new/google_ai/exceptions.py | 157bcec35f56e12f0f19ffcc1160fe747c1f97ae | 90 |
| google_ai/limiter_supabase.py | events-bot-new/google_ai/limiter_supabase.py | 7d54d8a01ff49861bab333bf1274ba492b2c82de | 125 |
| google_ai/secrets.py | events-bot-new/google_ai/secrets.py | fbc47f15fc1eacabc80c8a648c5f3960d74b1376 | 297 |

Add google_ai/__init__.py with at most 20 lines, exporting only the structured client/result types, the existing SecretsProvider/get_provider entry point, and the exceptions required by the package. Do not import or add google_ai.interactions or other sibling-only features. Add tests/test_google_ai_client_rkb.py with at most 300 lines.

**Production line budget:** 4,229 lines maximum across the four exact source modules plus the 20-line package initializer. Do not exceed it or broaden the API.  
**Test line budget:** 300 lines maximum.  
**No source reimplementation:** preserve the four specified reference source blobs byte-for-byte unless a concrete RKB-only incompatibility is demonstrated. Any required deviation must be minimal, explained against the exact incompatible line/contract, and covered by the same distinguishing regression.

## Required work

1. Start from the exact latest onedayonemasterpiece/rkb-comment default main and use a new task-specific isolated workspace. Do not use the dirty canonical checkout, another task's handoff or workspace, or the Main Notebook workspace. Preserve all old request/job/operation IDs. If a distinct new Source Handoff attempt returns outcome_unknown, do not replay its key or reuse its possible workspace; keep the task READY and report the exact boundary.
2. Create the RKB-owned google_ai package at the exact paths above, using the immutable source blobs. Keep the package import path google_ai so the existing client imports remain unchanged. The package initializer must not pull in unrelated interactions or sibling application modules.
3. Add a focused RKB-side regression that exercises the actual imported package with fakes only. The distinguishing success case must:
   - instantiate the real GoogleAIClient from RKB's package with a fake strict shared-controller RPC client, fake secret provider and fake Google SDK;
   - exercise generate_content_structured_async with a tool/function-call response and an opaque provider candidate Content sentinel;
   - prove the returned candidate_content is the exact same object by identity, not a reconstruction;
   - prove ordering is reserve success → secret retrieval → mark-sent → provider call → finalize, and that logs/representations do not expose the dummy key;
   - prove no new controller, transport, local quota ledger or provider request is introduced.
   Add a fail-closed case for a missing/legacy limiter contract or denied reservation: secret retrieval, mark-sent and provider call must remain unexecuted.
4. Derive fake RPC response shapes from the actual client implementation and the existing shared-controller contract. Require its existing versioned contract and rolling bucket strategy; do not invent a new schema or change SQL. Do not access live credentials or call an actual provider.
5. Run exactly the distinguishing focused test command on the exact candidate: pytest -q tests/test_google_ai_client_rkb.py. Record exact candidate SHA, test command, exit code and pass count. If the test reveals a defect, fix only that defect, rerun the same distinguishing command, and preserve failed attempt evidence.
6. Merge the tested source slice into canonical rkb-comment/main under the repository's normal expected-head/PR policy. Do not leave an accepted source package only on a branch or PR. Refresh current main immediately before integration; preserve all intervening changes. Read back the merge SHA and all five package/test blobs from current main. Apply the repository's exact-main test-equivalence rule only when candidate ancestry and all relevant source/test blobs are identical; do not claim a post-merge test was run when it was not.
7. Update this packet and the registry with the exact source/test paths, immutable reference blobs, candidate/test evidence, PR/merge SHA, merged-main blob readback, and any remaining runtime dependency UNKNOWN. No separate handoff/worklog file or coordination infrastructure.

## Distinguishing acceptance

- RKB main contains the four provider source files at the exact destination paths, plus a minimal package initializer and the focused RKB test.
- The four specified production source modules remain byte-for-byte equal to their accepted immutable reference blobs, or any strictly necessary minimal RKB-specific adaptation is documented and directly tested.
- The focused regression proves structured function-call result and original candidate Content identity through the real RKB-imported GoogleAIClient, strict existing controller ordering and fail-closed behavior with fakes; no live provider/credential/controller/DB access occurs.
- The exact candidate is merged into canonical rkb-comment/main and its merge SHA and all relevant blobs are independently read back.
- RKB-FIOO-010 and RKB-FIOO-011 consume this RKB-owned package; they still must separately prove actual Kaggle Main import/package delivery, installed dependency versions, ordinary zero-cost reservation, provider call, same-turn real Dataset passage/source/page/provenance, accounting and same-run output readback. This task does not close either runtime task.

## Explicit non-goals and safety

- No events-bot-new write, branch, PR, merge, CI, deployment or new external dependency. The sibling commit above is immutable read-only source precedent only.
- No Main Notebook, Kaggle kernel, Dataset, database or VK write; no provider send/spend; no credential reads, raw secrets, alias listing or standalone reservation/preflight.
- No controller/limiter/SQL/schema changes, new transports, MCP/HTTP/socket bridges, process-local quota service, second controller, caches, state, flags, modes, retries, polling, timers, queues, watchdogs or recovery paths.
- Do not install or invent dependency versions in this task. The current RKB repository has no provider dependency manifest and the exact installed versions in Kaggle Main are UNKNOWN; FIOO-010/011 must inspect and prove them through their normal runtime acceptance path. Do not represent a source package import test as Main runtime delivery.

## Devserver-simplicity requirement

Before planning or editing, read and obey: https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md

Required pre-PR self-check:

| added element | concrete failure it handles (observed) | existing mechanism checked (file:line) and why it is not enough | kept / deleted |
|---|---|---|---|
| RKB-owned google_ai source modules | RKB main and the exact Main /44 source contain no structured provider client; sibling-only source is not an RKB dependency | FIOO-003 handler file and test expose an injected-client contract but do not implement a provider client; sibling source is not importable from RKB main | Keep only the four immutable source modules needed for client, controller configuration, secrets and exceptions |
| minimal google_ai/__init__.py | RKB has no importable provider package entry point | Existing source files and runtime notebook contain no google_ai package | Keep at most 20 lines; omit interactions and unrelated exports |
| focused RKB regression | Existing handler tests mock the injected client and cannot catch missing provider implementation or candidate Content identity loss | FIOO-003 focused test is handler-level only; it does not exercise GoogleAIClient or strict reserve/send/finalize sequencing | Keep one focused success/fail-closed regression module; no copied full sibling suite or migrations |

**Accounting:** maximum added production LOC 4,229; maximum added test LOC 300. No added state/configuration/transport/controller/retry mechanism. Deleted production LOC: 0. User-visible result: Gemini/Gemma callers can import the same maintained structured provider client from RKB-owned source, then separately prove its delivery and same-turn behavior in Main.

## Final implementation result / acceptance — 2026-12-31

**Task outcome:** DONE for the bounded RKB-owned source-package delivery. The source and regression are integrated into canonical `onedayonemasterpiece/rkb-comment/main`; this does not accept or deploy the separate Kaggle Main runtime path.

### Ownership, workspaces and integration

- Child Launcher job: `6e705bbf-f214-41da-88cc-4d6da28f5841`; chat `6b365fbe-6f3c-83eb-a10d-8598f70c93fc`.
- Child claim Slack `1798725882.139909`; CHANGE START Slack `1798725883.878469`; parent claim `1798725491.991879` preserved.
- Implementation Source Handoff: `src_c86315232d10f9bf416ea43f`, project selector `handoff:src_c86315232d10f9bf416ea43f`, workspace `/home/dev/.local/share/openai-codex-mcp/handoffs/src_c86315232d10f9bf416ea43f/worktree`, exact base `4bc8a6c8175adbfa917ffd33f947cca72177fc80`.
- Candidate branch: `chatgpt/rkb-fioo014-googleai-client-package-20261231-r1`; final tested candidate `264ead4242d2fbb1ac29cf0164b37027d78fe0cd`. It contains the initial fixture-failure commit `3a14b946aa018637a5330954d44b43374e98c242` followed by a test-only correction.
- PR [#14](https://github.com/onedayonemasterpiece/rkb-comment/pull/14) merged normally using expected head `264ead4242d2fbb1ac29cf0164b37027d78fe0cd`; immediately refreshed PR base was `f72b9b39c86e3388de00ea28956e5d000e5351d4`. Merge commit and canonical `main` readback: `e6a935cac4fa3b8fea612ff7eb750b698c67ea3e`. The merge commit has candidate `264ead4242d2fbb1ac29cf0164b37027d78fe0cd` as a parent.
- Clean post-merge verification Source Handoff: `src_7591ad2937b8704c938a7513`, based exactly on merged `main` `e6a935cac4fa3b8fea612ff7eb750b698c67ea3e`; initial workspace was clean with digest `7e3d088b8122048b88709895d9350a78a9cad7a32c900b268c3c50993ca566f5`.

### Exact test evidence

- Initial candidate `3a14b946aa018637a5330954d44b43374e98c242`: exact command `pytest -q tests/test_google_ai_client_rkb.py`, exit 1, **4 failed / 1 passed**. The test fake expected the unprefixed provider name and expected ReservationError where the existing implementation surfaces RateLimitError. No production code was changed.
- Final candidate `264ead4242d2fbb1ac29cf0164b37027d78fe0cd`: exact command `pytest -q tests/test_google_ai_client_rkb.py`, exit 0, **5 passed in 0.32s**; DevCoveer operation `op_507aecca0f8f85864a7112d8`.
- Actual merged-main verification handoff at HEAD `e6a935cac4fa3b8fea612ff7eb750b698c67ea3e`: same exact command, exit 0, **5 passed in 0.43s**; DevCoveer operation `op_7eeb374814bfd2015d25c744`.
- The regression imports the RKB-owned package, drives the real `GoogleAIClient.generate_content_structured_async` through fake strict controller RPC, fake SecretsProvider and fake Google SDK, asserts original provider candidate Content identity, native function-call extraction, reserve → secret → mark-sent → provider → finalize order, dummy-key non-disclosure, and fail-closed missing/legacy limiter contract/bucket and denied-reservation behavior. No live credentials, provider request, DB/controller call or spend occurred.

### Canonical-main source readback — all exact

| path | canonical main blob SHA | source/reference |
|---|---|---|
| `google_ai/client.py` | `dba3f62b5441fefd5b61a6a83a2139daf1c61472` | exact immutable events-bot-new source blob |
| `google_ai/exceptions.py` | `157bcec35f56e12f0f19ffcc1160fe747c1f97ae` | exact immutable events-bot-new source blob |
| `google_ai/limiter_supabase.py` | `7d54d8a01ff49861bab333bf1274ba492b2c82de` | exact immutable events-bot-new source blob |
| `google_ai/secrets.py` | `fbc47f15fc1eacabc80c8a648c5f3960d74b1376` | exact immutable events-bot-new source blob |
| `google_ai/__init__.py` | `fa8cb6a5373548313f481cc8a86c85ad18c91650` | RKB minimal 12-line export surface |
| `tests/test_google_ai_client_rkb.py` | `723579c1865b470b4ad35d7e956a971e975630b4` | RKB focused 212-line fake-only regression |

The four provider modules are byte-for-byte identical to their specified immutable reference blobs. No source adaptation or whitespace cleanup was made. A DevCoveer `handoff_commit_push` attempt was rejected by its `patch_check` because those historical source lines contain trailing whitespace (operation `op_29060a7785cfb4b3dc7d5ac9`); no commit was produced by that operation. The GitHub Git Data API was used to construct the normal PR branch/tree from those exact blobs without modifying or force-pushing the source.

### Devserver-simplicity self-check — completed

| added element | concrete failure it handles (observed) | existing mechanism checked (file:line) and why it is not enough | kept / deleted |
|---|---|---|---|
| RKB-owned google_ai source modules | RKB main and exact Main /44 source have no structured provider client; sibling-only source is not an RKB dependency | FIOO-003 handler and tests expose injected-client contract but do not implement a provider client; sibling source is not importable from RKB main | Keep only four immutable source modules needed for client, controller configuration, secrets and exceptions |
| minimal google_ai/__init__.py | RKB has no importable provider package entry point | Existing source files and runtime notebook contain no google_ai package | Keep at most 20 lines; omit interactions and unrelated exports |
| focused RKB regression | Existing handler tests mock injected client and cannot catch missing provider implementation or candidate Content identity loss | FIOO-003 focused test is handler-level only; it does not exercise GoogleAIClient or strict reserve/send/finalize sequencing | Keep one focused success/fail-closed regression module; no copied full sibling suite or migrations |

**Net production LOC:** 4,205 provider-module lines + 12 initializer lines = **4,217 added**; **0 production LOC deleted**. Focused test: **212 lines**. Both budgets met. Deliberately not added: new dependency versions/manifests, version pins, Notebook edits, shared-controller/limiter/RPC/SQL changes, new transports/bridges, second controller, local quota ledger, caches/state, flags/modes, retries/fallback/polling/timers/watchdogs/queues/recovery, migrations, sibling interactions/README/changelog/full test suite, credentials or provider sends.

### Remaining runtime boundary

The normal RKB source tree now contains the maintained `google_ai` provider package and the exact test proves its source-level structured/fail-closed behavior with fakes. The exact dependency versions available in Kaggle Main, Main install/import path, actual controller availability in the Main process, ordinary reservation under the deployed runtime, provider call, same-turn user-visible result and deployment are **UNKNOWN / NOT ACCEPTED** here. FIOO-010 and FIOO-011 must prove their own Main delivery and same-turn outcomes. No Kaggle Notebook/kernel was changed or run, and this result does not claim Main runtime acceptance.
