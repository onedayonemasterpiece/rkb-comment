# RKB-MAIN-011 — Integrate the accepted OpenCode adapter and attribution source into canonical main

**Task ID:** `RKB-MAIN-011`  
**Problem Key:** `main.opencode.native-tool-turn.accepted-source-mainline-integration`  
**Task type:** `SUPPORTING_CODE / P0`  
**Status:** `READY`  
**Role sponsor:** Global Driver  
**Target:** `onedayonemasterpiece/rkb-comment`, default branch `main`; existing PR #12 only.  
**Consumer:** RKB-MAIN-010 (separate Main runtime/callback/same-turn acceptance).

## User-visible outcome

The already accepted native OpenCode `rkb_search` adapter and exact tool-turn model-attribution extension are present on canonical `main`, with the existing offline attribution regression passing against the merged tree. RKB-MAIN-010 can then focus on the still-separate Main runtime/callback and ordinary same-turn retrieval proof.

This is source integration only. It does not claim that Main has an OpenCode callback runtime or that a live same-turn Main retrieval has passed.

## Observed gap and evidence

- RKB-MAIN-004 is DONE for the supporting adapter. Its exact source commit is `b30f61de30f94c252bd37225432c92ee47c5179f`; the accepted plugin/test/fixture blobs are preserved in its packet.
- RKB-MAIN-008 remains VERIFY for the separate runtime/callback acceptance. Its exact source candidate is commit `4599a96a5b490adf0c3464288b2220b2ca00b912`; the offline distinguishing regression already passed `1 passed, 2 deselected` (DevCoveer operation `op_3451d11a3be4b321940ba98f`). Do not mark MAIN-008 DONE from this merge.
- Current canonical `main` at selection: `f243f0a1cc517981d4d63e0af0899c4e6402cfdc`.
- Existing PR #12 is OPEN, non-draft, head `4599a96a5b490adf0c3464288b2220b2ca00b912`, base `main`, GitHub `mergeable=true` / `mergeable_state=clean`. Exact current-main compare was `diverged`, 2 commits ahead / 1059 behind, merge base `e75bf8796b817f437ee1410c4a46dfd6c89adfbc`, with exactly these three added paths and no other path:
  - `.opencode/plugins/rkb-search/index.ts` — blob `d13dd723d590716581aaddb0da46203a88920e74`
  - `tests/fixtures/rkb_search_konigsberg.json` — blob `5ac914f61375b57f5e99d53fb587db961ed3ed9e`
  - `tests/opencode/test_rkb_search_plugin_v2.py` — blob `86b2a3ea5032896b31f7d8894556d78f697429b2`
- The PR contains the two accepted commits (MAIN-004 adapter and MAIN-008 attribution extension). The plugin and test are the same paths across those commits; do not treat this as five independent files.
- Historical same-blob PG Lab v25 native suite: 2 passed / 0 skipped. The exact attribution-only offline regression passed on the MAIN-008 candidate. These are source/test evidence, not Main runtime acceptance.

## Root cause and task split

The accepted adapter/attribution source remained in PR #12 while MAIN-010 was DRAFT on a distinct live Main callback/runtime condition. Bundling source-only integration with the runtime delivery unnecessarily left an independently mergeable, already-tested code slice outside canonical `main`.

MAIN-011 owns only PR #12's exact source integration, merged-tree test and readback. MAIN-010 remains the consumer and owns the live Main callback/runtime/same-turn result. MAIN-008 remains VERIFY until its own required callback/runtime validation is satisfied. RKB-OPS-002 does not own this merge and must not merge, retarget or close PR #12.

## Required work

1. Refresh default `main`, PR #12 head/base/state, exact compare, PR reviews/statuses, and any configured branch-protection/required-check rules immediately before action. The prior SHAs above are evidence, not permission to merge a moved head.
2. Confirm the PR diff is still exactly the three listed paths and all three blobs exactly match the listed accepted values. Do not merge the 1059-behind source history wholesale as an independent branch update; use only the existing normal PR #12 merge path.
3. Run the existing no-provider-call distinguishing regression against the exact PR candidate before merge:
   `pytest tests/opencode/test_rkb_search_plugin_v2.py -k exact_tool_turn_model_attribution_without_provider_request -v`
   Expected: `1 passed`. Parse the fixture and run any lightweight syntax check required by the existing project instructions. Do not issue a provider/model request.
4. Merge PR #12 through GitHub's normal merge path only if current GitHub state and configured checks permit it. Supply the exact expected PR head SHA `4599a96a5b490adf0c3464288b2220b2ca00b912` (or its freshly confirmed replacement). If head, paths, mergeability or required checks differ, stop and report the exact new discriminator; never force-push, retarget, bypass checks or create another PR.
5. Fetch the resulting canonical `main` and independently read back the three exact paths/blobs and merge commit SHA. Run the same offline attribution regression against the merged `main` tree. Record the command and result, and distinguish the source merge from any runtime acceptance.
6. Mark this task DONE only when the normal merge succeeded, exact blob readback matches, and the post-merge regression passed. MAIN-010 then consumes the integrated source; MAIN-008 remains VERIFY.

## Acceptance criteria

- Existing PR #12 is merged normally with its exact reviewed head; the merge commit SHA is recorded.
- Canonical `main` contains exactly the three accepted paths with the three exact blob SHAs above.
- The no-provider-call attribution regression passes against the merged `main` tree.
- The existing accepted PG Lab v25 source/test evidence is reused; no redundant provider or Kaggle run is made.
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
