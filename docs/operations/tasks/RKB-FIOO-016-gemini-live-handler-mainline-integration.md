# RKB-FIOO-016 — Integrate the accepted Gemini Live handler into canonical main

**Task ID:** RKB-FIOO-016  
**Problem Key:** inference.gemini-live.rkb-cli-screening-handler.mainline-integration  
**Task type:** SUPPORTING_CODE / P0  
**Priority:** P0  
**Status:** READY — accepted mock implementation and focused tests already exist on PR #11; only the two Live-specific files must be ported and tested from current canonical main.  
**Role sponsor:** FIOO  
**Dependencies:** RKB-FIOO-006 (Live Interactions v1beta architecture) and RKB-FIOO-007 (mock-only adapter accepted); current canonical RKB shared CLI/provider helper.  
**Canonical repository:** `onedayonemasterpiece/rkb-comment`, default branch `main`.

## Exact source candidate and boundary

The accepted mock-only implementation is on PR #11, branch `chatgpt/rkb-fioo007-gemini-live-cli-screening-20261229`, exact reviewed head `6602f724800dd9b223e16c89f7430b9b7b348013`. Exact source blobs:

- `scripts/production/rkb_gemini_live_rkb_cli_screening.py`: `0c1f6ddcca2c2dce68c35db0629368717f353bd0`
- `tests/test_rkb_gemini_live_rkb_cli_screening.py`: `413010dc9d239fb8a99b7056b15a8fdc6fae5c06`

Canonical `main` already contains the identical shared GenerateContent helper/test blobs:
- `scripts/production/rkb_googleai_rkb_cli_tool_turn.py`: `7c12c54298a26e13d8ed451b8b43e4c0c7f4d8ae`
- `tests/test_rkb_googleai_rkb_cli_tool_turn.py`: `962495c2377c5a5f34e613bcca8f3dc07f06b8c7`

PR #11 is based on the old PR #8 source branch and its branch-local `rkb_pg_search_cli.py` differs from current main. **Do not merge or retarget PR #11 as a whole.** Create a clean branch/worktree from the latest default `main`; port only the two exact Live-specific files above. Do not copy the branch-local shared helper, CLI, fixtures or unrelated files.

## Outcome

The reviewed mock-only Live handler and its focused tests are present on canonical `main`, tested against the current main CLI/helper contract and ready for FIOO-015 runtime integration.

## Implementation and validation

1. Fetch current default `main` and create one isolated clean task worktree from that exact SHA.
2. Copy only the two exact Live-specific blobs; inspect their imports and runtime contract against the current-main helper and current CLI.
3. Run:
   `pytest -q tests/test_rkb_gemini_live_rkb_cli_screening.py -p no:cacheprovider`
   Require both tests to pass. If the current-main contract exposes a real incompatibility, fix only that demonstrated delta and retain the exact minimal diff.
4. Integrate the two tested files into canonical `main` through the normal guarded PR/merge path. Record tested head, merge commit, exact file blobs and clean-main readback; run the focused test against merged main.
5. Update the registry and FIOO-007 packet with the exact integration/merge evidence. FIOO-015, not this source task, owns live provider/controller/Kaggle acceptance.

## Devserver simplicity and non-goals

This task eliminates the exact gap that the only accepted Live handler/test pair is stranded on a PR based on an old branch while canonical main already has the shared helper. Reuse the already accepted shared helper and CLI. Do not redesign the handler, add a new SDK, provider client, controller, transport, service, queue, retry/session registry, or duplicate CLI. No Kaggle/Notebook/provider call, credentials, controller reservation, PostgreSQL/Dataset write, VK read/write, deployment or workspace cleanup beyond this exact task worktree.

## Acceptance

- The two exact Live-specific paths are present on canonical main.
- The focused two-test suite passes on the candidate and merged main.
- Merged-main readback proves the Live adapter uses current main's shared helper and shared CLI.
- Exact merge SHA, file blobs and test operation/job receipt are recorded.
- No live provider/controller/Kaggle/Dataset/VK activity occurred in this task.

## Closure

DONE only after the accepted Live handler/test are integrated into canonical `main` and the focused test passes on merged main. This accepts supporting code only; FIOO-015 still must prove the real Live model, controller accounting, same-process Main co-location and Dataset-backed same-turn result.
