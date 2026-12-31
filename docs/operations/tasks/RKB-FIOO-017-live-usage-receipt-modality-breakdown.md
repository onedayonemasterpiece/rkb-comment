# RKB-FIOO-017 — preserve authoritative Gemini Live final usage receipt

**Task ID:** RKB-FIOO-017  
**Problem Key:** inference.gemini-live.final-usage-receipt  
**Task type:** SUPPORTING_CODE  
**Priority:** P0  
**Status:** DONE — source/test acceptance merged to canonical main at dce7452cca2d150bd01a9c88443b8666c829e5b9; exact-head focused regression passed (2 tests). Live controller/runtime/cost acceptance remains the separate FIOO-015 task.  
**Role sponsor:** FIOO  
**Dependencies:** RKB-FIOO-016 (accepted Mainline Live handler/test); RKB-EXP-007 (accepted Live caller receipt schema).  
**Consumer:** RKB-FIOO-015 (real Main/controller/Live acceptance).  
**Canonical repository:** `onedayonemasterpiece/rkb-comment`, default branch `main`.

## User-visible outcome

Every successful Gemini Live screening result carries an auditable, JSON-safe copy of the authoritative final usage receipt. The FIOO sponsor can distinguish text, audio and other reported modality usage on the exact completed interaction rather than treating discarded audio bytes or an aggregate token count as proof of zero audio/transcription cost.

This is a supporting-code producer only. It makes provider-reported usage available to the consumer; it does not calculate price, authorize a Paid-tier route, or claim that the shared controller can account for the entire bill.

## Concrete failure and root cause

**Who notices / how often:** the FIOO sponsor and owner need the usage basis for each ordinary Live screening interaction and for each corresponding EXP-007 caller receipt. The missing data otherwise recurs on every Live result.

**Observed defect:** `scripts/production/rkb_gemini_live_rkb_cli_screening.py` handles `interaction.completed` by setting `completed = True` and breaking, then returns only the model decision. It discards the completion event's `usage` object. The focused fake event stream models completion without the SDK's usage payload, so the existing regression cannot catch this loss.

**Root cause:** the accepted Live event adapter consumes only the completion discriminator and final transcript. The official Python SDK schema `google/genai/_gaos/types/interactions/liveinteractioncompletedevent.py` defines top-level `usage: Optional[Usage]`; `Usage` exposes aggregate counts, modality breakdowns and (where supplied) audio/video/standby seconds. `google_ai/client.py`'s current `UsageInfo` / `finalize_external_call` represent aggregate input/output/total tokens, not the Live modality/time receipt. The product contract in FIOO-015 and the accepted EXP-007 protocol require modality-specific usage to remain UNKNOWN when not exposed, never silently zero.

Read-only source evidence:
- RKB Main handler blob `0c1f6ddcca2c2dce68c35db0629368717f353bd0`, `interaction.completed` branch.
- RKB Main handler test blob `413010dc9d239fb8a99b7056b15a8fdc6fae5c06`.
- RKB provider client blob `dba3f62b5441fefd5b61a6a83a2139daf1c61472`, `UsageInfo` and `finalize_external_call`.
- Official read-only SDK schema: `googleapis/python-genai` `google/genai/_gaos/types/interactions/liveinteractioncompletedevent.py`, `usage.py`, and `modalitytokens.py`; SDK tree read at `bbd1aae3a03a89c1aa1e3aaf3db0f2d30a68cf1e`.
- FIOO-015 explicitly requires billing evidence for the entire Live interaction. EXP-007's current schema requires modality-specific usage and says absent counters must remain UNKNOWN / NOT_EXPOSED.

## Implementation scope

Modify only these two existing RKB files:
1. `scripts/production/rkb_gemini_live_rkb_cli_screening.py`
2. `tests/test_rkb_gemini_live_rkb_cli_screening.py`

Reuse the current injected Live session protocol, `cli._field`, existing CLI child helpers, event loop and validation flow. Do not fork the handler or change the Live function-call / CLI correlation protocol.

At `interaction.completed`, read the event's top-level `usage` and attach a JSON-safe, allowlisted `usage` object to the existing returned result, alongside (not inside or instead of) the unchanged screening decision fields.

Preserve only these native SDK fields when present:
- Aggregate counts: `initial_input_tokens`, `total_input_tokens`, `total_output_tokens`, `total_tokens`, `total_cached_tokens`, `total_thought_tokens`, `total_tool_use_tokens`.
- Modality arrays: `input_tokens_by_modality`, `output_tokens_by_modality`, `cached_tokens_by_modality`, `tool_use_tokens_by_modality`; each item contains only `modality` and `tokens`.
- Time fields: `total_audio_seconds`, `total_audio_video_seconds`, `total_standby_seconds`.

Validation and provenance:
- Counts and seconds must be non-negative integers (reject booleans); modality names must be non-empty strings and modality token counts non-negative integers.
- Keep the SDK field names. Convert SDK objects/enums only as needed to produce JSON-safe strings, integers, lists and dictionaries.
- Omit absent optional fields. Never synthesize zero for missing usage, modality or time fields; omission means the consumer must record UNKNOWN / NOT_EXPOSED.
- Fail closed with a specific error when the completed event has no usage object or contains malformed allowlisted values. A Live interaction without its final usage receipt must not be returned as a successful accepted screening result.
- Use the final cumulative `interaction.completed.usage` snapshot. Do not sum, replay or double-count intermediate `usage_update` deltas; the final event is the authoritative source for the completed interaction.
- Do not return raw event objects, transcript/audio payloads, SDK internals, credentials or other unneeded fields.

## One distinguishing regression

Extend the existing end-to-end mocked Live handler regression (one test case) so its stream contains an intermediate `usage_update` and a final `interaction.completed` carrying a typed/SDK-shaped usage object with distinct TEXT and AUDIO modality counts and an audio-time field. Assert that:
- the result includes only the final cumulative usage values under a separate `usage` key;
- intermediate deltas are not added to the final counts;
- absent optional fields are omitted rather than zero-filled;
- unknown sentinel fields do not leak into the receipt;
- the existing native function-call → exact CLI UUID/call-id correlation → function-result → final decision → idle → complete → completed → detach flow remains unchanged;
- the no-usage completion variant fails closed rather than returning an accepted decision.

Command: `pytest -q tests/test_rkb_gemini_live_rkb_cli_screening.py -p no:cacheprovider`.

## Line budget and development prompt requirements

- Net production delta: **at most +40 lines** in the existing handler.
- Net test delta: **at most +45 lines** in the existing focused test.
- No new runtime dependency and no new files.
- Before planning or changing code, read and obey: https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md
- The development executor prompt must state the user-visible outcome, observed failure/evidence, root cause, line budget, the one distinguishing test, and explicit non-goals, and must include the pre-PR self-check table below.
- Work only in this exact RKB repository. Use a unique task-owned Source Handoff selector derived from the exact current Main base and this task's request ID. Do not enter the protected canonical checkout or another task's workspace. The child owns its branch/PR, exact-head test, integration and merge to canonical `main`; it does not own any Kaggle/Main Notebook or provider operation.

### Devserver-simplicity pre-PR self-check

| added element | concrete failure it handles (observed) | existing mechanism checked (file:line) and why it is not enough | kept / deleted |
|---|---|---|---|
| Final usage extraction + allowlist validation | The handler drops the top-level `usage` on `interaction.completed`; downstream receipts cannot distinguish reported text/audio/modality usage. | Existing `interaction.completed` branch records only a boolean; `google_ai/client.py` `UsageInfo` / `finalize_external_call` have aggregate token fields and do not capture the Live final event's modality/time arrays. | Keep one small serializer at the existing event boundary; no second usage/accounting subsystem. |

The PR description must also report net production LOC against budget, what was deliberately not added, what was deleted (write "nothing" if none), and how the sponsor sees the result live after merge. Do not treat source merge or mock PASS as Live runtime/accounting acceptance.

## Explicit non-goals

- No changes to `google_ai/client.py`, controller RPCs, SQL, database, schema, quotas, pricing tables or cost calculations.
- No direct-key path, new controller/client/transport, credentials or secret reads.
- No provider request, Paid-tier authorization, reservation, mark-sent, finalize call or other spend.
- No Kaggle push/run/debug, Main Notebook edit, Dataset/PG read/write, or attempt to acquire the Main writer.
- No VK reads or writes; absolutely no posts, comments, replies, reactions or deletes.
- No `usage_update` accumulation, retries, polling, timers, queues, flags, session registry, recovery path, audio buffering/playback/recording or model fallback.
- No changes outside the two named RKB files.

## Acceptance and closure

- The final completion event's native cumulative usage is returned as a validated JSON-safe allowlisted receipt, preserving available modality and time fields without inventing absent values.
- The distinguishing focused test passes on the exact candidate SHA and the code change remains within the two-file/LOC budgets.
- The existing decision and exact CLI evidence validation remain unchanged.
- The child integrates the accepted change into canonical RKB `main` and records merge SHA and fetched-back blobs.
- This task's DONE scope is only the usage receipt producer. FIOO-015 still must independently prove that the existing shared controller authorizes the selected Live route and accounts for complete modality/time cost, then obtain one natural Main/Dataset-backed same-turn result. No Live production acceptance is inferred from this task.


## Completion record — 2026-12-31

- Executor claim and CHANGE START: active Slack thread C0C8RT9JB2P / 1798468236.395289, message 1798744082.602039; task-only scope, no FIOO role or Main/provider/Kaggle/DB/Dataset/SQL/VK scope.
- Launcher attempt: request rkb-fioo017-live-usage-20261231T1850Z-142f01fa, job c2a5ba08-0a26-4cbe-9203-71320f649636; model finished 2026-12-31T19:13:22.572Z. Prior attempt rkb-fioo017-live-usage-20261231T1819Z-4ef0f8b1 / job 4f51408e-9fef-4d0a-aacf-5aa1cdf766b6 remains preserved as expired/unconfirmed.
- Exact selector: handoff:src_f9501099524cf2e78800f8e8, base 58fb501b25f9350b14e4fc620204fa18bd02e39c; executor reports final selector clean.
- PR #17 head e3afefa971d3d3bec7a26440bf689e8c455fbc4d; merged commit dce7452cca2d150bd01a9c88443b8666c829e5b9. Default-main fetched-back blobs: handler f551e0dbd278ebd560f937aebd0b316352faf51f; test 7a2d23885204cd8131314788d7d19b44e90497bd.
- Diff: only the two packet paths; handler 41 additions / 1 deletion (net +40), test 38 additions / 2 deletions (net +36); no new file or dependency.
- Exact-head command: pytest -q tests/test_rkb_gemini_live_rkb_cli_screening.py -p no:cacheprovider; PR exact-head receipt reports 2 passed in 0.09s.
- Verification boundary: PR #17 is merged and exact source/test bytes are on current default main. PR review submissions = 0; workflow runs/check-runs = 0; commit status has no status contexts and is pending; repository rulesets list is empty; branch-protection read returned 403 Resource not accessible by integration. Therefore required-check policy is UNKNOWN, not PASS. This task's source/test acceptance is DONE; do not infer Live controller eligibility, complete billing, provider success, same-turn Main retrieval or product acceptance.
- Runtime side effects: provider calls 0; Main/Kaggle pushes/runs 0; SQL/DB/Dataset writes 0; VK reads/writes 0.