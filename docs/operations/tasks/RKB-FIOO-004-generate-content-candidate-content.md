## CURRENT OWNER CORRECTION — RKB runtime/reference boundary

This DONE task records generic provider-native candidate-Content preservation in the separate sibling application `onedayonemasterpiece/events-bot-new`. It is a read-only behavioral/API reference for preserving opaque provider Content identity and thought-signature continuity. Its source, PR and tests are **not** RKB Comments code delivery, and this packet does not establish that the module is importable or installed in RKB Main. Do not select, dispatch, modify or merge the sibling repository from an RKB task. RKB downstream consumers must prove the exact package/import path in the RKB-owned Main runtime; absent that proof, create and test the smallest RKB-owned prerequisite in `onedayonemasterpiece/rkb-comment`.
## Historical sponsor reconciliation — 2026-12-29T02:42Z — code present in PR, CI/test acceptance missing

- Current temporary FIOO sponsor holder: persistent-goal window `6e77b794-8bb5-44cd-81b0-66ad7bf4e024`, role claim Slack `1798511894.006349` in current thread `C0C8RT9JB2P` / root `1798468236.395289`. Previous explicit FIOO relinquish was Slack `1798509866.952549`. The current holder is sponsor only; this does not transfer or overwrite the executor's branch-write scope.
- Current `events-bot-new` PR #1168 is OPEN, not merged, head `f4b3da1c322fa6e5e734f3986b7922263bcc31cd` (branch `fix/rkb-fioo002-google-function-call-20261229-mayak`), base `main@b4730f870f83738fe6d0d1d2ce00df1d21b52855`, 4 files changed / 321 additions / 4 deletions. The current diff extends `GenerateContentResult` with transient opaque `candidate_content`, captures the exact first candidate Content object by identity, omits it from repr, and includes the preferred-SDK identity / thought-signature non-leak regression. This is source progress, not acceptance. No PR reviews or review threads exist.
- PR CI workflow run `52430248738` (workflow `CI`) failed. The relevant `python-ci` job is `162187627145`; step 11 `Enforce shared Google AI limiter contracts` failed with `Google AI provider path audit: FAIL`. The returned audit lines identify nine hits in `google_ai/client.py` and `google_ai/interactions.py`, classified as central Google AI provider gateway paths. The subsequent test steps (including the focused `tests/test_google_ai_client.py` suite) were skipped; no focused test receipt exists. Do not infer the audit failure is caused by this candidate-content diff without comparing the baseline; no baseline delta is established here.
- Separate workflow run `52430248726` (`Static collections quality E2E`) also concluded failure, but it is not the focused FIOO adapter test and must not be used as evidence either for or against candidate Content preservation.
- Executor reconciliation remains UNKNOWN: original task job `7422dcca-5aa1-49b5-8de9-9dd5bcfe3fc4` status lookup returned Job not found; original chat `6b3312aa-d808-83eb-aaa6-ae528c0549be` could not be read (read job `5a472d79-090d-455e-8405-b237fad8d203` returned no conversation text). Last visible task-specific Slack claim is `1798509303.880179`, stale >5m. GitHub PR last updated `2026-12-29T02:05:00Z`; code is visible, but no terminal CHANGE RESULT is evidenced.
- Disposition: task remains `IN_PROGRESS`, not DONE/accepted. Do not duplicate the writer, edit PR #1168, merge or deploy. Reconcile only the exact existing executor/branch; obtain a focused test receipt and provider-path audit baseline/delta. Sponsor independently validates exact PR head, tests and no unintended paths before acceptance. No provider requests, raw keys, controller bypass, Notebook/PG/DB/Dataset/VK mutation were made by the sponsor window.

---

## Sponsor acceptance — 2026-12-29T23:51Z — supporting-code task DONE

- **Exact artifact:** `onedayonemasterpiece/events-bot-new`, existing PR #1168, branch `fix/rkb-fioo002-google-function-call-20261229-mayak`, head `f4b3da1c322fa6e5e734f3986b7922263bcc31cd`; PR remains OPEN / non-draft / UNMERGED. Exactly four permitted paths: `google_ai/client.py`, `tests/test_google_ai_client.py`, gateway README and `CHANGELOG.md`.
- **Isolated task diff / line budget:** FIOO-002's endpoint is `f4548cfddf9ab37faecd5c1fd12f46ea5e06dfe2`. Comparing that exact endpoint to FIOO-004's current endpoint `f4b3da1c322fa6e5e734f3986b7922263bcc31cd` gives `google_ai/client.py` 23 additions / 2 deletions = **+21 net**, within this task's +30 production-line cap. This is separate from FIOO-002's +59 net / +60 cap. The aggregate PR is +80 net (the two separately budgeted children); do not apply either child budget to the aggregate.
- **Code contract:** exact preferred-SDK candidate Content object is carried transiently by identity when function calls are returned; it is not reconstructed or serialized; `GenerateContentResult.__repr__` omits it; no-call responses return None. The same result keeps ordered function-call metadata and UsageInfo; legacy `generate_content_async` remains the exact two-item tuple. No function execution or provider call was introduced.
- **Regression:** independent exact-head `pytest -q tests/test_google_ai_client.py` receipt `op_f6b0f47297c48c6d73bfe567`: **87 passed**, exit 0, mock-only. The preferred-SDK test asserts the same original candidate Content object by identity, thought-signature sentinel does not leak through repr/log/output, original object remains unchanged, and legacy tuple behavior is preserved.
- **Docs/paths:** README and Unreleased changelog describe the transient structured result; GitHub changed-file readback reports exactly the four permitted paths. Commit range after the FIOO-002 endpoint contains five FIOO-004 commits: `7abd2f96fba41af20ee258476e7c0881fb5d7a45`, `9413163338a0c3cd649f41e18a80da98dbebb861`, `ead87cc64628fe8ace8cd45ced51bb7687b00b4c`, `b0bbd2483ef6812f73209d08b4ad9a68f9705e3a`, `f4b3da1c322fa6e5e734f3986b7922263bcc31cd`.
- **Audit disposition:** existing CI provider-path audit is RED (`unapproved=18`), but all 18 hits are in two unrelated notebook blobs unchanged across old base/current main/head. Audit script and notebook SHAs: `05bc9c0beeeda282eaaa18c1ec13f16b4037cf2a`, `4a6141c36a976a5d6882b9176526fc888db9ee27`, `bbb58d6db229fc3f524e5f809ef564d0a6b851c2`. This task introduced zero audit findings; it does not claim the repository-wide audit is green. No out-of-scope notebook/audit edits.
- **Executor evidence limitation:** original Launcher job `7422dcca-5aa1-49b5-8de9-9dd5bcfe3fc4` status lookup returned `Job not found`; that does not prove non-delivery or terminality. Sponsor acceptance is based on independent exact PR artifact/diff/test readback above. No second dispatch/read or branch write was performed.
- **Disposition:** `RKB-FIOO-004 = DONE` as supporting code only. PR remains open/unmerged and no deploy occurred. This does not prove live Gemini/Gemma inference or same-turn Dataset retrieval; parent `RKB-FIOO-001` remains IN_PROGRESS.

---

# RKB-FIOO-004 — Preserve the original provider Content in structured GenerateContent results

**Task ID:** `RKB-FIOO-004`  
**Problem Key:** `inference.googleai.generate-content-candidate-content-preservation`  
**Parent:** `RKB-FIOO-001` — `inference.gemini-gemma-shared-controller-rkb-tool`  
**Linked tasks:** `RKB-FIOO-002` (structured function-call result), `RKB-FIOO-003` (same-turn Gemini/Gemma CLI handler)  
**Task type:** `SUPPORTING_CODE`  
**Priority:** P0  
**Status:** `DONE` — FIOO sponsor accepted the supporting-code contract on the exact PR head  
**Role sponsor:** FIOO; sponsor retains integration and acceptance.  
**Canonical task source:** `onedayonemasterpiece/rkb-comment`, default branch `main`.

## Person-level outcome and observed defect

A reader requests historical RKB evidence through Gemini or hosted Gemma. The native handler in RKB-FIOO-003 must resend the exact provider-native model `Content` that contains the function calls before appending the correlated function response. Reconstructing that object from function name/arguments/call ID is not equivalent: it drops provider-native thought-signature metadata and can make the next model turn invalid.

Exact current evidence:
- `events-bot-new` PR #1168, head `f4548cfddf9ab37faecd5c1fd12f46ea5e06dfe2`, adds `GenerateContentResult(text, usage, function_calls)`.
- The PR parser reads `response.candidates[].content.parts[]` to extract calls but does not return the original `response.candidates[0].content` object.
- RKB Comments PR #8, head `83e5184536d828758bdc6360aa5bb595f7078fa1`, has a native same-turn handler that intentionally fails closed unless `candidate_content` exists. Its exact test asserts the original object is passed by identity and a missing field starts zero CLI children.
- Searches of the canonical RKB Comments default-branch task index/packets and the events-bot-new default-branch code search found no separate registered implementation for this response-content preservation contract.

**Concrete root component:** `onedayonemasterpiece/events-bot-new/google_ai/client.py`, the shared `GoogleAIClient.generate_content_structured_async` response contract and its preferred `google.genai` GenerateContent parser. The existing parser already has the provider response object at the extraction boundary; the original candidate Content is simply not exposed to the structured caller.

## Minimal change

Target repository: `onedayonemasterpiece/events-bot-new`. Continue the existing FIOO-002 branch/PR #1168 after reconciling its exact current head and confirming no active writer; keep one writer for the shared files. The last observed branch is `fix/rkb-fioo002-google-function-call-20261229-mayak`, head `f4548cfddf9ab37faecd5c1fd12f46ea5e06dfe2`. Refresh the remote PR head immediately before writing; if it moved, use the new exact head. Do not create a second competing PR or overwrite a moved head blindly.

Allowed paths only:
- `google_ai/client.py`
- `tests/test_google_ai_client.py`
- `docs/features/llm-gateway/README.md`
- `CHANGELOG.md` (`[Unreleased]`)

Add one opaque field (preferred name `candidate_content`) to the new structured result. For a tool-call response, it must be the exact original first candidate `Content` object from the preferred SDK response — same object identity, not a reconstruction, serialization or copy. No function is executed in this task. Keep that object transient in memory for the immediate model turn only; never log, persist, stringify, scrub, normalize or store its thought-signature parts. Keep the structured result's representation/loggable summary from exposing the opaque Content or its signature. When there is no candidate/tool-call response, return `None`.

Preserve the current ordered `function_calls` name/args/optional-ID behavior and `UsageInfo`. Preserve the legacy `generate_content_async` public signature and exact `(text, UsageInfo)` tuple behavior; do not attach the opaque Content to or change the legacy result. The normal Google request ledger remains unchanged: `google_ai_reserve → google_ai_mark_sent → provider → google_ai_finalize`.

## Required distinguishing regression

Use the preferred `google.genai.Client(...).aio.models.generate_content(...)` fake boundary (not only the legacy `_FakeGenAI`). Return a tool-call response whose first candidate has a concrete Content object containing a sentinel thought-signature attribute. Assert:
1. `generate_content_structured_async` returns the exact Content object by identity (`result.candidate_content is original_content`).
2. Its ordered function-call metadata and UsageInfo remain intact.
3. The sentinel thought-signature is not included in `repr(result)` or any new log/output; the Content object itself remains unchanged.
4. The legacy method still returns an exact two-item tuple and does not expose candidate Content.
5. The test makes no network/provider call and executes no function; use only the existing dummy fake credential and mocked ledger.

## Required verification

- Read current `AGENTS.md`, `docs/features/llm-gateway/README.md`, `docs/operations/repository-workflow.md` and the Devserver simplicity skill before edits. The skill is mandatory: https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md
- Post `[TASK CLAIM RKB-FIOO-004]` after delivery/model start and `[CHANGE START]` in the canonical Slack thread before the first source edit. CHANGE START must state the role, defect, distinguishing test, exact remote branch/head and four allowed paths.
- Create/update the existing PR #1168 branch by exact-SHA GitHub branch/Contents API operations. Refresh before every write; perform sequential same-path writes using the latest returned content SHA. Do not require a dirty local checkout or a managed worktree. No force-push.
- Run `pytest -q tests/test_google_ai_client.py` against the exact resulting head. Run the existing offline provider-path audit before/after and compare to the exact baseline; earlier PR #1168 CI showed 18 unapproved findings confined to the two unchanged Kaggle Notebook paths `kaggle/GuideExcursionsMonitor/guide_excursions_monitor.ipynb` and `kaggle/TelegramMonitor/telegram_monitor.ipynb`. Do not modify those files or widen scope to silence inherited findings. Report exact audit counts/delta and whether the focused suite ran independently; do not claim a green audit if it remains nonzero.
- Update the existing feature README and `[Unreleased]` changelog with the real structured-result contract.
- Record exact branch/HEAD, all changed paths, net production LOC, Git blob SHAs, local SHA-256, test command/result, audit baseline/result, PR URL and CI run/job IDs. Do not merge or deploy.

## Simplicity decision and line budget

Who notices/how often: every Gemini/Gemma model turn that asks the RKB CLI to execute a function call and then continue the same provider turn.

Observed behavior/root: PR #1168 returns parsed function names/arguments/IDs but drops the provider's original candidate Content. PR #8 consequently fails closed before CLI process creation.

Existing mechanism: the same GenerateContent response object already contains `candidates[0].content`; reuse it and return a transient reference alongside the existing structured result. Reuse the current Google client, SDK call, limiter ledger and existing test fake. Do not introduce a second client, request controller, transport, signature encoder or persistence layer.

**Production-code budget:** at most +30 net production lines. If the smallest correct implementation cannot fit, report the exact deficit before exceeding the budget.

## Explicitly forbidden

- No live Gemini/Gemma request, diagnostic SDK/HTTP request, provider spend, raw environment/credential reads or secret disclosure.
- No direct-key bypass, new limiter/controller, local fallback, retry/poll loop, key rotation, new flags, new state/mode or quota gate.
- No MCP, adapter/tool-loop/CLI executor changes, RKB Comments repository edits, Main or PG Notebook/kernel/Dataset changes, PostgreSQL access, DB writes or VK writes.
- Do not reconstruct or serialize candidate Content, log thought signatures, persist provider-native thought metadata, or fabricate an ID/signature.
- No dependency installation/upgrade, PR merge, deployment or any write outside the four allowed paths.

## Acceptance and dependency

The task is accepted when the preferred-SDK regression proves exact object-identity preservation while keeping opaque signature data out of representations/logs, legacy tuple compatibility remains exact, the focused suite passes, docs/changelog match the API, and the change is read back on the exact PR #1168 head with only allowed paths changed.

This unblocks the mock adapter contract in RKB-FIOO-003, but does **not** prove a live provider request. Final RKB-FIOO-001 acceptance still needs the latest Kaggle Dataset PostgreSQL shared-CLI path, approved live shared-controller model/key eligibility and actual Gemini and Gemma same-turn Dataset-backed passages/source IDs/locators/provenance.


## Dispatch record — 2026-12-29

- request_id: `rkb-fioo004-candidate-content-mayak-20261229T0152Z`
- Launcher job_id: `7422dcca-5aa1-49b5-8de9-9dd5bcfe3fc4`
- Device: Маяк / desktop
- Delivery: `SENT` at `2026-12-29T01:53:53.447Z`
- Chat ID: `6b3312aa-d808-83eb-aaa6-ae528c0549be`; URL: https://chatgpt.com/c/6b3312aa-d808-83eb-aaa6-ae528c0549be
- Model started: `2026-12-29T01:53:54.874Z`; initial model progress says it is verifying canonical docs, PR head/writer boundary and Slack thread before edits.
- The executor has not yet posted `[TASK CLAIM RKB-FIOO-004]` in the canonical Slack thread. Keep lifecycle `DISPATCHED` until that exact task claim appears; do not infer FIOO role ownership.
- One-shot dispatch request is idempotent and must not be duplicated.

- Task-specific Slack claim: `1798509303.880179`. Executor owns only the four permitted provider-client/docs/test paths on the existing PR #1168 branch; no source edits had begun at the time of claim. The FIOO sponsor retains integration and acceptance.
