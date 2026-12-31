# RKB-FIOO-013 — Integrate the accepted Gemini/Gemma RKB CLI handler into canonical main

**Task ID:** `RKB-FIOO-013`  
**Problem Key:** `inference.gemini-gemma.native-rkb-cli-tool-turn.mainline-delivery`  
**Task type:** `SUPPORTING_CODE`  
**Priority:** P0  
**Status:** `DONE` (2026-12-31 — exact handler/test blobs merged to canonical main; focused regression passed on identical candidate tree).
**Role sponsor:** FIOO  
**Canonical repository:** `onedayonemasterpiece/rkb-comment`, default branch `main`.  
**DevCoveer project:** `rkb-comment` (must be passed explicitly; verify the returned project/repository identity).  
**Consumers:** `RKB-FIOO-010` (standard Gemini) and `RKB-FIOO-011` (hosted Gemma).  
**Dependency:** `RKB-FIOO-003` (DONE; mock-first handler contract and exact-head test accepted). The shared provider-neutral RKB CLI and fixture are already on canonical main via the completed PG-006/PG-008 integrations.

## User-visible outcome

The already accepted RKB-owned native Gemini/Gemma function-call handler becomes an importable, tested source component on canonical `rkb-comment/main`, rather than existing only in a stacked draft branch. FIOO-010/011 can then reuse the same handler contract when their separate RKB Main provider-client and runtime prerequisites are satisfied.

This task is a source-mainline delivery only. It does **not** make either live provider caller READY or accepted.

## Observed failure / exact evidence

At the selection snapshot:

- Canonical `rkb-comment/main` HEAD: `94910f4536805324574dc060b48dbb76f3e6aa76`.
- Its complete recursive tree contains the shared CLI `scripts/production/rkb_pg_search_cli.py` and fixture `tests/fixtures/rkb_search_model_cases.json`, but neither `scripts/production/rkb_googleai_rkb_cli_tool_turn.py` nor `tests/test_rkb_googleai_rkb_cli_tool_turn.py`.
- RKB PR #8 is OPEN / DRAFT / UNMERGED, base branch `chatgpt/rkb-pg-cli-source-main-20261229`, head `cd0c9384d60f316c5a47a7f4188ad3d590198951`.
- Comparing current `main` to that exact PR head reports `diverged`, 6 commits ahead / 1317 behind, with exactly two added files: the handler (+187 lines) and its focused test (+252 lines). The six-commit branch history must not be merged as a shortcut.
- The two exact source blobs at that head are:
  - `scripts/production/rkb_googleai_rkb_cli_tool_turn.py`: `7c12c54298a26e13d8ed451b8b43e4c0c7f4d8ae`
  - `tests/test_rkb_googleai_rkb_cli_tool_turn.py`: `962495c2377c5a5f34e613bcca8f3dc07f06b8c7`
- The exact-current-head mock regression was independently run and passed: operation `op_6865658b851c4b906ef0eb9c`, 5 passed / 0.42 s, as recorded in the current task thread. This is mock/component evidence, not live inference evidence.
- FIOO-003 is DONE for its mock-first code contract, not for canonical-main integration. No separate current task or fresh writer claim for this mainline-delivery Problem Key exists. PR #8 has no PR comments. MAIN-009's exclusive Notebook writer and MAIN-011's PR #12 source writer are disjoint from these two files.

## Root cause and decision

FIOO-003 completed the two-file handler and exact-head mock regression in a stacked draft PR, but its source was never delivered to canonical main after the shared CLI parent was integrated. The old PR branch is too far behind to merge wholesale. The lowest-risk route is to copy only the two exact, already tested file blobs into a new isolated branch based on a freshly fetched canonical `main`, then rerun the distinguishing test on that candidate.

The external `events-bot-new` GoogleAIClient source remains read-only reference only. This task does not copy it, instantiate a provider client, or create a second controller. The handler continues to receive its provider client by injection. FIOO-010/011 separately own the missing RKB Main client/package and live runtime proof.

## Exclusive scope and ownership

- The implementation child owns a new task-specific branch/PR in `onedayonemasterpiece/rkb-comment` only.
- Fetch the latest default `main` immediately before branch creation and record the exact starting SHA. Do not assume the selection snapshot SHA remains current.
- Copy only the two blobs listed above, byte-for-byte, from exact source commit `cd0c9384d60f316c5a47a7f4188ad3d590198951`.
- Do not merge, update, retarget, close, or otherwise mutate existing PR #8 or its branch.
- Do not enter the ordinary dirty checkout, switch/reset/clean an existing worktree, reuse another task's handoff, or overlap a writer. Use a new isolated workspace bound to the exact fresh main SHA. Preserve all unrelated dirty/untracked content.
- No Main Notebook, Kaggle kernel, Dataset, PostgreSQL, database/SQL, provider, secrets, controller, VK, deployment, or shared-runtime operation is in scope.

## Implementation requirements

1. Re-fetch the GitHub repository identity and default `main`; explicitly pass DevCoveer project `rkb-comment` for project operations and verify returned identity.
2. For uncommitted changes, create a unique keyed handoff from the freshly fetched `main` SHA and exact binary patch. For this already committed candidate, fetch the exact remote branch via canonical `rkb-comment` (fetch only; no checkout), verify commit `2145083e883714d353ce30fb0b86607abdd0f65f`, then create a clean detached handoff with `base_sha` equal to that candidate SHA, empty patch and SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`; run tests with the returned `handoff:<id>` selector. A handoff is not a branch checkout: never call `git_switch_ff` on it. Do not use the dirty project-root checkout or another task's worktree.
3. Add exactly the two RKB-owned files above, preserving their source bytes and blob contents. Do not bring in PR #8 ancestry or any other file.
4. Run the distinguishing focused regression on the candidate tree:
   `pytest -q tests/test_rkb_googleai_rkb_cli_tool_turn.py --disable-warnings`
   Capture exact command, interpreter, exit code, test count, duration and DevCoveer operation/job ID.
5. Confirm the diff contains exactly those two new paths, no existing-file modifications, no dependency changes and no notebook/runtime artifacts. Open a PR targeting canonical `main`; inspect its exact head and test evidence. Merge this task's own accepted PR into canonical `main` with an expected-head guard; do not merge PR #8. Fetch back the merged main tree and both file blobs, rerun or prove the focused test was run on the identical merged tree, and record the merge SHA and readback.
6. Keep FIOO-010/011 DRAFT. Do not claim provider-client availability, runtime delivery, live same-turn behavior, or end-to-end product acceptance from this source integration.

## Line budget and single distinguishing regression

- Production: add exactly the existing 187-line handler; no production edits to any existing path; maximum +187 production lines.
- Tests: add exactly the existing 252-line focused test; no edits to existing tests; maximum +252 test lines.
- Total permitted diff: exactly two added paths, +439 lines, 0 deletions. Any need to exceed this budget requires stopping and documenting the concrete discrepancy rather than expanding scope.
- One distinguishing test: `pytest -q tests/test_rkb_googleai_rkb_cli_tool_turn.py --disable-warnings`. It must prove the injected client receives the native function-call contract, the persistent shared CLI child returns correlated fixture-backed evidence, the original opaque candidate Content is forwarded by identity, and a final response cannot request a third generation.

## Explicit non-goals

- No merge or mutation of PR #8; no merging its stale branch history.
- No changes to `events-bot-new`; it is read-only reference material, not a runtime or implementation target.
- No Google SDK/client construction, provider HTTP call, secret lookup, key/config inventory, quota reservation, controller/limiter change, retry, fallback, polling, timeout, cache, queue, timer, watchdog, new state/flag/mode, transport or recovery mechanism.
- No Main Notebook/Kaggle push/run/debug, Dataset/DB/SQL write, VK action, deployment or unrelated task/branch changes.
- No broad refactor, packaging redesign or changes to the shared CLI/fixture.

## Development prompt and pre-PR self-check

Before planning or editing, read and obey the exact skill:
https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md

| Pre-PR self-check | Required evidence | Expected result |
|---|---|---|
| User-visible outcome | Both handler and test are on a branch based on current canonical RKB main | Mainline source availability, no live acceptance claim |
| Failure/root cause | Main lacks both files; PR #8's six-commit candidate is 1317 commits behind | Only two exact source blobs are transplanted |
| Scope / line budget | Git diff and path list | Exactly 2 added files, +187 production / +252 tests, 0 deletions |
| Existing mechanism reused | Handler-injected client and existing shared CLI; existing fixture | No provider client, controller, transport, dependency or state added |
| Distinguishing regression | Exact focused pytest command on candidate | Exit 0; record actual test count and operation |
| Safety / non-goals | Diff scan and test boundary | No provider, secret, DB, Dataset, Notebook, Kaggle, VK or sibling-repo activity |
| Final source proof | PR head, merge SHA, main tree and both fetched blobs | Exact bytes present on canonical main; test is for identical tree |

## Required execution report

Post the task-specific `[TASK CLAIM RKB-FIOO-013]` and chronological `[CHANGE START]` / `[CHANGE RESULT]` plus final `[RESULT / HANDOFF]` in the canonical task thread `C0C8RT9JB2P / 1798468236.395289`. Preserve the exact request ID, child Launcher job ID, workspace/operation IDs, timestamps, starting main SHA, source blobs, candidate/PR/merge SHAs, tests and final readback. Distinguish source reads, attempted writes, successful writes, candidate test, merged output and independent verification. If blocked by a genuinely missing capability, preserve the branch/diff and continue any disjoint safe diagnosis; do not claim acceptance from dispatch or documentation.

**Next action:** execute the READY SUPPORTING_CODE task by one immediate desktop/Mayak Launcher child, with an atomic guarded dispatch claim and unique request ID.

## Execution attempt — 2026-12-31 — source candidate preserved, focused test blocked

This child was confirmed started under Launcher job `277fa7f7-ff0f-4594-95a8-28a7e2ad8eb1`, request `rkb-fioo013-handler-mainline-mayak-20261231-window-cad7559c-01`. Its task-specific child claim and CHANGE START were posted in the required Slack thread at `1798716643.000719`. Direct Ops work record: `work_f520523c8e061a7f72dcde3f`.

The ordinary project-root checkout was observed on unrelated branch `chatgpt/rkb-main004-opencode-fixture-backed-adapter-20261229`, HEAD `fade449786267f5f3a89d6b2dc627755f3076991`, with many unrelated untracked runtime files. It was not entered, switched, cleaned, reset, adopted or modified.

The first fresh base was `a6ad012ba0beb77b9131b8c4554dab50ed077705`. A source-handoff staging attempt failed with `SourceHandoffError`; recovery snapshot identified operation `op_8b2dbe220a5a60d96be179d6`, request key `rkb-fioo013-native-handler-empty-workspace-20261231`, state `outcome_unknown`. Exact `operation_get` and `operation_result` readbacks returned only the same error. Follow-up `worktree_list` and `source_handoff_list` found no task-owned handoff or worktree. Do not retry this request key or duplicate the staging side effect.

The accepted source blobs were then placed by GitHub Git Data APIs on task-owned branch `chatgpt/rkb-fioo013-native-handler-mainline-20261231`, commit `41c101486094f4839d23a13ac2a53a17f1643a28`; its diff against its parent contained exactly the two permitted additions (+187/+252, 0 deletions). Before a test/PR, canonical `main` advanced to `7080119415cafc57527b265c8b7f9d9b17a66cb8`. The stale-base branch was not merged. The same two exact source blobs were rebuilt from that new main on branch `chatgpt/rkb-fioo013-native-handler-mainline-20261231-r2`, commit `2145083e883714d353ce30fb0b86607abdd0f65f`, tree `05f5e8e528554cec1d1932c63874cebbfe8801a2`. GitHub compare against the exact new base reports one commit ahead / zero behind, exactly the two permitted new paths: handler +187, focused test +252, no deletions.

The required pytest command has **NOT RUN** on this candidate. No interpreter, exit code, test count, duration or Direct Ops test operation/job receipt exists for this child. A push-event workflow lookup returned no runs and the candidate combined status returned no statuses. The typed `managed_worktree(create)` contract has no branch/base selector and was not used. Direct Ops recovery still reports this staging operation `outcome_unknown` with `safe_to_start_new_side_effect=false`; therefore no new staging attempt, PR or merge is permitted yet. This is an unresolved operation/recovery gate, not evidence that the regression failed.

**Next executable action:** first reconcile `op_8b2dbe220a5a60d96be179d6` and the complete Source Handoff/worktree inventory. Do not reuse its request key. While recovery reports `safe_to_start_new_side_effect=false`, do not stage another handoff or alter the candidate. Once recovery explicitly permits a new side effect, fetch the existing remote candidate branch (no checkout), verify exact HEAD `2145083e883714d353ce30fb0b86607abdd0f65f`, stage an empty-patch handoff at that SHA using a new unique workspace key, and run only the focused pytest command there. Record interpreter, exit, count, duration and operation/job receipt. Open/merge a PR only after the test passes and normal repo rules permit it. Keep FIOO-010/011 DRAFT; source commit alone is not acceptance.


## Runner-path discriminator — 2026-12-31 — no independent CI runner found

Recurring window/job: `10129b1a-edfc-4e5c-8bc7-535d383badba`. This was a bounded read-only check of whether an existing GitHub Actions runner could execute the exact focused regression without creating another Source Handoff side effect.

- Canonical `main` at readback: `cd1b2c9dd85a8a6bb17fad5770f180af0130bcbd`. Its complete recursive Git tree returned 102 entries and no `.github` directory, workflow definition or CI/test-runner configuration path. The candidate compare still shows only the two authorized new files; no workflow file exists in the candidate delta either.
- Candidate branch `chatgpt/rkb-fioo013-native-handler-mainline-20261231-r2` at `2145083e883714d353ce30fb0b86607abdd0f65f`: compare with current `main` is `diverged`, 1 ahead / 41 behind, merge base `7080119415cafc57527b265c8b7f9d9b17a66cb8`; exactly handler +187 and focused test +252, 0 deletions.
- GitHub `fetch_commit_workflow_runs(event=push)` returned an empty workflow-run list; the candidate combined commit status returned an empty status list. No GitHub Actions route or prior run can be used as the distinguishing-test receipt.
- DevCoveer `project_probe` with `project=rkb-comment` returned no local branch containing `fioo013` (complete branch-list result). The ordinary project root remains on unrelated branch `chatgpt/rkb-main004-opencode-fixture-backed-adapter-20261229` @ `fade449786267f5f3a89d6b2dc627755f3076991`, with untracked files; it was not entered or modified. Worktree inventory was incomplete, so absence of every possible detached worktree is UNKNOWN. No verified task-bound candidate workspace was identified.
- No pytest command, test runner operation, PR, merge, or new Source Handoff operation was started. This does not indicate a test failure; the exact candidate regression remains NOT RUN. The original staging operation `op_8b2dbe220a5a60d96be179d6` remains outcome-unknown and this window did not repeat its recovery reads or retry its request key.

**Disposition:** the GitHub Actions alternative is ruled out; it does not remove the workspace/safety gate. Keep `RKB-FIOO-013` BLOCKED. Resume only after a new authoritative recovery event/capability makes a fresh isolated Source Handoff safe; then stage an empty-patch handoff at the exact candidate SHA with a new unique workspace key and run only the packet's focused pytest.


## Current execution — candidate runner verified (2026-12-31)

Recurring task-goal window/job: `ae4f7b96-b6e1-4398-9110-7b8137c59a18`. Task-specific takeover claim posted to the canonical thread at Slack `1798723231.785059`.

**Ownership and candidate selection.** The previous child `277fa7f7-ff0f-4594-95a8-28a7e2ad8eb1` is terminal `blocked` and archived; Launcher readback reports model completion `2026-12-31T11:35:37.422Z`, zero model action events and zero server receipts. Its last progress record is Slack `1798721498.152539`; no later FIOO-013 claim/result appeared through the latest thread read at `1798723042.495349`. Preserve its work record `work_f520523c8e061a7f72dcde3f`, the prior unknown staging operation and every historical handoff; none was reused or edited.

**Current-main discriminator.** GitHub default `main` was `928405088f6fc767198aeadbc2a480f3d9c7d363`. The existing candidate commit `2145083e883714d353ce30fb0b86607abdd0f65f` compares as one commit ahead / 68 behind, with exactly the two authorized added paths: handler +187 and focused test +252; zero deletions. The shared merge base is `7080119415cafc57527b265c8b7f9d9b17a66cb8`. Thus the candidate passes its focused test, but must be transplanted onto the then-current `main` and retested before PR integration; do not merge its stale ancestry or PR #8.

**Isolated test workspace.** Direct Ops v2 staging returned operation `op_9aba5a077624438bb0892465`, selector `handoff:src_e7cf89537c98ce5a8d5bfd4b`, base SHA `2145083e883714d353ce30fb0b86607abdd0f65f`, empty patch SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`, `baseOnly=true`, `changedFiles=[]`, platform field `reused=true`. The authoritative handoff-list read at `2026-12-31T13:26:36.064418Z` showed this exact handoff present, created at Unix `1798723347`, process scan complete, inactive, clean and with zero changes. Its `git_state` at `2026-12-31T13:25:41.194644Z` confirmed detached HEAD exactly `2145083e883714d353ce30fb0b86607abdd0f65f`, no staged/unstaged/untracked paths, `clean=true`, tracked workspace digest `45198c7669976708e44dda0da8892614ae23870200cc534a1a285990a8b388a4`. No dirty canonical checkout or another task's changed handoff was touched.

**Distinguishing test — PASS on the exact candidate commit.** Command:
`pytest -q tests/test_rkb_googleai_rkb_cli_tool_turn.py --disable-warnings`
DevCoveer operation `op_7f894ae408164f0c19d5fdb3`; durable test job `job_a00b2b2216eb1491755738f1`; interpreter `/usr/bin/python3`; exit code `0`; result `5 passed in 0.40s`. Job started at `2026-12-31T13:28:24.026Z` and finished at `2026-12-31T13:28:27.828Z`. The job's same-run source readback confirms source remained clean at the same candidate HEAD, with empty tracked diff and `source_changed=false`.

**Disposition.** The precise missing runner/workspace prerequisite is removed; the task is READY for its remaining source-mainline delivery. This is a candidate test PASS, not current-main test, PR, merge, live-provider, Main Notebook or product acceptance. No source code was changed in this window; changed product paths are NONE, commit/diff NONE. No provider, secret, controller, Notebook, Kaggle, DB/Dataset/SQL, VK or sibling-repository action occurred.

**Next action.** One immediate desktop child must create a task-owned branch from a freshly fetched exact current `main`, transplant only the two accepted blobs listed above, rerun the same focused test on that new base, open a PR to `main`, and merge only after the normal exact-head/test checks. Then read back the merge SHA and both exact blobs from current `main`. Do not modify PR #8, use its stale ancestry, reuse this test handoff as a concurrent workspace, or infer FIOO-010/011 runtime acceptance.

## Child dispatch lifecycle reconciliation — 2026-12-31

The child Launcher job `49dff21c-fca9-4e70-bd14-a8e66431bb6e` is confirmed `sent / model_status=started / execution=started` under request_id `rkb-fioo013-mainline-child-ae4f7b96-20261231-r1`. Its task-specific child claim and CHANGE START are present in the canonical task thread at Slack `1798724226.996669`. This is the lifecycle transition from `DISPATCHED` to `IN_PROGRESS`; it does not establish a source change, test pass on current main, PR, merge or product acceptance. Preserve the active child's exclusive two-file source/test scope; do not duplicate or enter its workspace. The earlier queued state recorded in the registry has been superseded by this matching start + claim evidence.
