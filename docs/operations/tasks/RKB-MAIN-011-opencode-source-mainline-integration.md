# RKB-MAIN-011 — Integrate the accepted OpenCode adapter and attribution source into canonical main

**Task ID:** `RKB-MAIN-011`  
**Problem Key:** `main.opencode.native-tool-turn.accepted-source-mainline-integration`  
**Task type:** `SUPPORTING_CODE / P0`  
**Status:** `DONE` — source integration and evidence-based verification complete. The post-merge test rerun is explicitly waived because the tested source/test blobs are byte-identical across the tested candidate, merge commit and latest canonical `main`.  
**Role sponsor:** Global Driver  
**Target:** `onedayonemasterpiece/rkb-comment`, default branch `main`; PR #12 is already merged. No new PR or second merge is in scope.  
**Consumer:** RKB-MAIN-010 (separate Main runtime/callback/same-turn acceptance).

## User-visible outcome

The already accepted native OpenCode `rkb_search` adapter and exact tool-turn model-attribution extension are present on canonical `main`. The offline attribution regression passed on the exact candidate before merge; a post-merge rerun is unnecessary because the production plugin and test blobs are unchanged in the merge commit and latest canonical `main`. RKB-MAIN-010 can then focus on the still-separate Main runtime/callback and ordinary same-turn retrieval proof.

This is source integration only. It does not claim that Main has an OpenCode callback runtime or that a live same-turn Main retrieval has passed.

## Observed gap and evidence

- RKB-MAIN-004 is DONE for the supporting adapter. Its exact source commit is `b30f61de30f94c252bd37225432c92ee47c5179f`; the accepted plugin/test/fixture blobs are preserved in its packet.
- RKB-MAIN-008 remains VERIFY for the separate runtime/callback acceptance. Its exact source candidate is commit `4599a96a5b490adf0c3464288b2220b2ca00b912`; the offline distinguishing regression already passed `1 passed, 2 deselected` (DevCoveer operation `op_3451d11a3be4b321940ba98f`). Do not mark MAIN-008 DONE from this merge.
- PR #12 head was `4599a96a5b490adf0c3464288b2220b2ca00b912`; the normal GitHub merge completed at `2026-12-31T11:37:00Z` with merge commit `47be4e85fd6509bba42bf60a9dd989403e572732`, method `merge`, Direct Ops operation `op_e9019e13721c14407a4ba1fd`, result `status=ok`.
- Canonical-main readback anchor immediately before closeout documentation updates: `d7f1f131844d246df35fd4097f59eba22b7ae221`; GitHub compare confirms merge commit `47be4e85fd6509bba42bf60a9dd989403e572732` is an ancestor (31 commits ahead, 0 behind). The subsequent closeout commits in this sequence modify only task/operations documentation, not the tested source, fixture or test files.
- Independently fetched current-main blobs match exactly:
  - `.opencode/plugins/rkb-search/index.ts` — `d13dd723d590716581aaddb0da46203a88920e74`
  - `tests/fixtures/rkb_search_konigsberg.json` — `5ac914f61375b57f5e99d53fb587db961ed3ed9e`
  - `tests/opencode/test_rkb_search_plugin_v2.py` — `86b2a3ea5032896b31f7d8894556d78f697429b2`
- The attribution-only offline regression passed on candidate `4599a96a5b490adf0c3464288b2220b2ca00b912`: `1 passed / 2 deselected`, operation `op_3451d11a3be4b321940ba98f`. This is the executed test receipt; it is not misrepresented as a post-merge execution.
- Post-merge test execution: **NOT RUN**. It is not required for this task's acceptance because the exact production plugin, fixture and test blobs were independently read from candidate, merge commit and latest canonical `main` and are identical at all three refs. The test's only production-source input is the plugin blob; its test code and fixture are also unchanged. This provides a direct artifact-equivalence proof for this offline unit regression. No new runtime or environment behavior is inferred.

## Root cause and task split

The source integration was completed by the existing owner through PR #12. Acceptance is established by the already-passing candidate regression, merge ancestry and exact blob equality at latest canonical `main`. A stale child dispatch was queued after the merge and is superseded; no new implementation child, PR, merge or duplicate test is required.

MAIN-011 owns only this source-integration acceptance. MAIN-010 remains the consumer and owns the distinct live Main callback/runtime/same-turn result. MAIN-008 remains VERIFY until its own required callback/runtime validation is satisfied. RKB-OPS-002 does not own this verification.

## Completed verification and disposition

1. PR #12 is merged normally. Receipt: operation `op_e9019e13721c14407a4ba1fd`, expected head `4599a96a5b490adf0c3464288b2220b2ca00b912`, merge commit `47be4e85fd6509bba42bf60a9dd989403e572732`, merged `2026-12-31T11:37:00Z`, status `ok`.
2. Canonical-main readback anchor is `d7f1f131844d246df35fd4097f59eba22b7ae221`. Compare `47be4e85fd6509bba42bf60a9dd989403e572732...d7f1f131844d246df35fd4097f59eba22b7ae221` reports `ahead_by=31`, `behind_by=0`; the merge commit is an ancestor. Later closeout commits alter only docs and do not touch the tested blob closure.
3. The pre-merge no-provider attribution regression passed `1 passed / 2 deselected` on candidate `4599a96a5b490adf0c3464288b2220b2ca00b912`, Direct Ops operation `op_3451d11a3be4b321940ba98f`.
4. Independent GitHub blob readback shows byte-identical files at candidate, merge commit and latest main:
   - `.opencode/plugins/rkb-search/index.ts`: `d13dd723d590716581aaddb0da46203a88920e74`
   - `tests/fixtures/rkb_search_konigsberg.json`: `5ac914f61375b57f5e99d53fb587db961ed3ed9e`
   - `tests/opencode/test_rkb_search_plugin_v2.py`: `86b2a3ea5032896b31f7d8894556d78f697429b2`
5. The post-merge test was not executed. It is waived, not reported as passed: the exact tested source and test inputs are unchanged in the integrated tree, so rerunning this deterministic offline unit test would provide no new code-level evidence. Re-run only if one of these blobs or a relevant test/runtime dependency changes.
6. No provider, Kaggle, Notebook, database, Dataset, VK or Main runtime action was performed. MAIN-008's runtime verification and MAIN-010's live Main callback/same-turn acceptance remain separate and are not completed by MAIN-011.

## Acceptance criteria

- PR #12 merge receipt `op_e9019e13721c14407a4ba1fd` and merge commit `47be4e85fd6509bba42bf60a9dd989403e572732` are retained.
- Current canonical `main` descends from the merge commit.
- The exact plugin, fixture and test blobs on latest `main` equal the blobs tested on candidate `4599a96a5b490adf0c3464288b2220b2ca00b912`.
- The no-provider attribution regression has a passing execution receipt on that exact candidate (`1 passed / 2 deselected`; `op_3451d11a3be4b321940ba98f`). A post-merge duplicate execution is not required absent a changed test input, relevant runtime dependency, conflict resolution or other integration delta.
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
