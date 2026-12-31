# RKB-MAIN-011 — Integrate the accepted OpenCode adapter and attribution source into canonical main

**Task ID:** `RKB-MAIN-011`  
**Problem Key:** `main.opencode.native-tool-turn.accepted-source-mainline-integration`  
**Task type:** `SUPPORTING_CODE / P0`  
**Status:** `BLOCKED` — source is merged; post-merge regression/readback verification remains.  
**Role sponsor:** Global Driver  
**Target:** `onedayonemasterpiece/rkb-comment`, default branch `main`; PR #12 is already merged. No new PR or second merge is in scope.  
**Consumer:** RKB-MAIN-010 (separate Main runtime/callback/same-turn acceptance).

## User-visible outcome

The already accepted native OpenCode `rkb_search` adapter and exact tool-turn model-attribution extension are present on canonical `main`, with the existing offline attribution regression passing against the merged tree. RKB-MAIN-010 can then focus on the still-separate Main runtime/callback and ordinary same-turn retrieval proof.

This is source integration only. It does not claim that Main has an OpenCode callback runtime or that a live same-turn Main retrieval has passed.

## Observed gap and evidence

- RKB-MAIN-004 is DONE for the supporting adapter. Its exact source commit is `b30f61de30f94c252bd37225432c92ee47c5179f`; the accepted plugin/test/fixture blobs are preserved in its packet.
- RKB-MAIN-008 remains VERIFY for the separate runtime/callback acceptance. Its exact source candidate is commit `4599a96a5b490adf0c3464288b2220b2ca00b912`; the offline distinguishing regression already passed `1 passed, 2 deselected` (DevCoveer operation `op_3451d11a3be4b321940ba98f`). Do not mark MAIN-008 DONE from this merge.
- PR #12 head was `4599a96a5b490adf0c3464288b2220b2ca00b912`; the normal GitHub merge completed at `2026-12-31T11:37:00Z` with merge commit `47be4e85fd6509bba42bf60a9dd989403e572732`, method `merge`, Direct Ops operation `op_e9019e13721c14407a4ba1fd`, result `status=ok`.
- Fresh canonical `origin/main` read after the merge: `c9cb53314312544be786db13b3195570fd9d4a13`; merge commit `47be4e85fd6509bba42bf60a9dd989403e572732` is in its history.
- Independently fetched current-main blobs match exactly:
  - `.opencode/plugins/rkb-search/index.ts` — `d13dd723d590716581aaddb0da46203a88920e74`
  - `tests/fixtures/rkb_search_konigsberg.json` — `5ac914f61375b57f5e99d53fb587db961ed3ed9e`
  - `tests/opencode/test_rkb_search_plugin_v2.py` — `86b2a3ea5032896b31f7d8894556d78f697429b2`
- The pre-merge attribution-only offline regression passed `1 passed, 2 deselected` (operation `op_3451d11a3be4b321940ba98f`). This is not the required post-merge test receipt.
- **Post-merge regression is NOT RUN / NOT VERIFIED.** No post-merge command, interpreter, exit code, count, duration or operation/job receipt has been found. The source merge is complete; task acceptance is not. No Main runtime acceptance is implied.

## Root cause and task split

The source integration was completed by the existing owner through PR #12. The remaining task is only the exact no-provider-call regression and final readback against merged canonical `main`. A stale child dispatch was queued after the merge and is superseded; no new implementation child, PR or merge is permitted for this task.

MAIN-011 owns only post-merge regression/readback. MAIN-010 remains the consumer and owns the distinct live Main callback/runtime/same-turn result. MAIN-008 remains VERIFY until its own required callback/runtime validation is satisfied. RKB-OPS-002 does not own this verification.

## Required work

1. Do not retry the merge, create a new PR, retarget PR #12, or dispatch another implementation child. The exact PR #12 source merge already succeeded and its merge commit is in current main.
2. Current recovery for concurrent Source Handoff failures reports `safe_to_start_new_side_effect=false`. Do not stage a new handoff or enter the dirty project-root checkout while that remains true. Reconcile only the exact unresolved operations and inspect complete handoff/worktree inventory; never replay an existing request key.
3. Once recovery explicitly permits a new isolated workspace (or a verified clean task-owned workspace is available), use the post-merge candidate directly:
   - fetch current `origin/main` through canonical project `rkb-comment` (fetch only; do not switch checkout);
   - verify exact current SHA and the three blobs above;
   - stage a clean Source Handoff at that exact main SHA with an empty patch and its exact empty-byte SHA-256, then run local tests using only the returned `handoff:<id>` selector.
   - never call `git_switch_ff` or `sync_ff` against a handoff selector; those operations are canonical-checkout-only.
4. Run exactly:
   `pytest tests/opencode/test_rkb_search_plugin_v2.py -k exact_tool_turn_model_attribution_without_provider_request -v`
   Capture interpreter, exit code, test count, duration and the exact operation/job receipt. No provider/model request.
5. Read back canonical `main` SHA and all three blobs after the test. Mark DONE only when the post-merge test passes and exact merged-main readback remains correct. If recovery remains unsafe, keep BLOCKED with the precise unresolved operation IDs and continue independent safe work.

## Acceptance criteria

- Merge receipt `op_e9019e13721c14407a4ba1fd` and merge commit `47be4e85fd6509bba42bf60a9dd989403e572732` remain recorded.
- Current canonical `main` contains the three exact accepted blobs above.
- The no-provider-call attribution regression passes against the merged `main` tree, with a new command/interpreter/exit/count/duration/operation receipt.
- No redundant provider or Kaggle run is made.
- MAIN-010's source-integration prerequisite is removed. No claim is made for live Main callback/runtime or same-turn retrieval.

## Line budget and simplicity

No new or modified source lines are authorized. Integrate the exact accepted blobs only: 274 production plugin lines, 71 fixture lines, 343 test lines (688 additions total; zero deletions). Do not alter source, fixture, test, protocol or product behavior.

Before any code/integration work, read and obey:
https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md

Who notices/how often: the Main OpenCode integration path cannot load the accepted native tool from canonical `main` on any applicable run while the source remains only in PR #12.  
Concrete failure/decision: the source/test blobs are absent from canonical `main` even though their supporting-code outcomes are accepted; owner architecture explicitly requires these components to be reused in Main.  
Root cause: accepted source integration remained bundled with the later runtime-delivery task and was not completed as an independent prerequisite.

One distinguishing regression:
`pytest tests/opencode/test_rkb_search_plugin_v2.py -k exact_tool_turn_model_attribution_without_provider_request -v`
The same test must pass against the merged mainline tree.

Explicit non-goals: no new feature or production code; no Notebook/Kaggle change; no OpenCode runtime install/register/start; no model/provider call or spend; no CLI/controller/transport/MCP/HTTP/socket/service; no new state, flags, modes, retries, timers, queues, gates or recovery paths; no PR #12 retarget/rebase/force-push; no merge bypass; no database/SQL/Dataset/VK mutation; no deployment; no workspace cleanup.

## Required pre-PR / integration self-check

Include this table in the existing PR #12 description or the task's merge record, and complete every row with the observed source evidence:

| added element | concrete failure it handles (observed) | existing mechanism checked (file:line) and why it is not enough | kept / deleted |
|---|---|---|---|
| Existing native plugin blob | Accepted `rkb_search` adapter is not yet on canonical `main` | Existing shared CLI is only the backend protocol; no native OpenCode plugin exists on main | Keep exact accepted blob; add no code |
| Existing attribution code in plugin blob | Main needs exact assistant/tool/model attribution for the same native turn | Existing plugin adapter alone does not attach same-message provider/model identity | Keep exact accepted blob; add no code |
| Existing fixture and tests | The exact plugin/attribution contract needs its already accepted offline/native regression | Existing PG Lab receipt is component evidence; merged-main test proves the integrated mainline copy | Keep exact accepted blobs; add no tests |

Also record: net production lines (+274 plugin / 0 new beyond accepted blobs), test/fixture lines (+414 / 0 new beyond accepted blobs), exact scope budget (no additional lines), what was deliberately not added, what was deleted (none), and that merge/CI does not mean the Main runtime is deployed or accepted. No new behavior or mechanism may be introduced in this task.
