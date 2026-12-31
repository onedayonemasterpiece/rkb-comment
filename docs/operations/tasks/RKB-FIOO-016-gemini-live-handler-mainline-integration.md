# RKB-FIOO-016 — Integrate the accepted Gemini Live handler into canonical main

**Task ID:** RKB-FIOO-016  
**Problem Key:** inference.gemini-live.rkb-cli-screening-handler.mainline-integration  
**Task type:** SUPPORTING_CODE / P0  
**Priority:** P0  
**Status:** DONE — the two Live-specific files are integrated into canonical `main` and the focused two-test suite passes on a source-equivalent current-main snapshot. This closes supporting-code only; live provider/controller/Main acceptance remains in RKB-FIOO-015.  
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


## Verified integration and acceptance — 2026-12-31

**Disposition: DONE for the exact supporting-code scope in this packet.** No live provider, controller, Notebook, Kaggle, PostgreSQL, Dataset, SQL or VK operation was performed.

- Integrated commit: `f5863359cc2d838e24bd8d79c2b9a9c1fb062881` (message: `Integrate accepted Gemini Live RKB CLI screening handler`). It is an ancestor of canonical default `main` at acceptance, `bfb2f89bf70fecb0901fd17e743cc6297faa452c`. Compare reports 8 commits ahead on main, 0 behind; those later commits modify documentation only. There is no separate merge commit for this fast-forward integration.
- Canonical-main source blobs: `scripts/production/rkb_gemini_live_rkb_cli_screening.py` = `0c1f6ddcca2c2dce68c35db0629368717f353bd0`; `tests/test_rkb_gemini_live_rkb_cli_screening.py` = `413010dc9d239fb8a99b7056b15a8fdc6fae5c06`.
- Exact runtime/test inputs are identical between the integrated commit and current main: shared helper `7c12c54298a26e13d8ed451b8b43e4c0c7f4d8ae`; `rkb_pg_search_cli.py` `236dd52263ee7f2faa41af77bc7b4e9696f7ca3f`; fixture `8bf3b2c4290ee2d5ea81b5e9fda306a1e858bf73`. The 8 later main commits did not change these paths.
- Focused run: `pytest -q tests/test_rkb_gemini_live_rkb_cli_screening.py -p no:cacheprovider` → exit 0, `2 passed in 0.14s`; DirectOps operation `op_96e280397e37d2106fcf3f38`, job `job_2e0303e9a5155eee8a041794`. The exact saved selector `handoff:src_1e204bf4915d65f5aed4ed96` was clean at HEAD `f5863359cc2d838e24bd8d79c2b9a9c1fb062881`, digest `e9c32e84f83e1896b599d536d987a1ae692ee4bb3f67426f729ef471c0e98416`; before/after source pins match and no files changed. The selector was inactive with a complete process scan and zero changes; it was preserved.
- Prior child attempt remains in the audit trail: Launcher job `16e93f6d-232f-48cd-872c-55d39620b388`, request `f0161657-a106-4b79-a016-7e93ba27a46f`, last model report `2026-12-31T17:02:54.230Z`; reconciliation job `22e92c33-f790-4342-a41b-711d65eb07eb` returned `conversation unavailable; no completion proof`. Its source result is independently verified by the Git commit, current-main blobs and the focused test above; no duplicate source write was made.
- PR #11 remains OPEN / DRAFT / UNMERGED and was not merged or retargeted. The two-file integration is already present in main through commit `f5863359...`.

RKB-FIOO-016 is therefore DONE for its exact source/test acceptance. It does **not** prove the real Gemini Live Interactions v1beta caller, shared-controller admission or usage/cost accounting, same-process Main co-location, or a live Dataset-backed same-turn result. Those remain in the downstream Live runtime task(s), especially RKB-FIOO-015.