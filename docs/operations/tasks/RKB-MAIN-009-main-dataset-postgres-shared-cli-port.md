# RKB-MAIN-009 — Port the accepted PG Lab data plane into the Main Notebook

**Task ID:** `RKB-MAIN-009`  
**Problem Key:** `main.dataset-postgres-shared-cli.main-notebook-port`  
**Task type:** `NOTEBOOK_CODE / P0`  
**Status:** `IN_PROGRESS` — the prior keyed Source Handoff attempt remains attempt-level `outcome_unknown`; preserve it and never replay its request key. It does not freeze the task or unrelated work. A separate isolated workspace attempt with a new request/workspace identity may proceed from a freshly fetched current `main`; the aggregate `safe_to_start_new_side_effect=false` value is not a task-wide admission gate. The earlier attempt had no child dispatch, so the new workspace will have its own explicit selector and one writer.  
**Role sponsor:** Global Driver  
**Target:** Main Kaggle kernel `zigomaro/rkb-vk-comments-monitor` / `154177798`; attached Dataset `zigomaro/rkb-pg-checkpoints`; PostgreSQL read-only; existing shared RKB CLI.  
**Supporting accepted tasks:** PG-001 (live Dataset→PostgreSQL→CLI baseline), PG-006 (shared CLI source/test set), PG-008 (persistent process + stage timing source/test set).  
**Canonical repository:** `onedayonemasterpiece/rkb-comment`, default branch `main`.


## CURRENT EXECUTION — 2026-12-31

The task-specific executor claim is confirmed in the canonical Slack thread at `1798723610.957499` for Launcher job `7e90b2ab-6b31-4bf1-a6f0-475e5d3bad78`, chat `6b365597-10bc-83eb-b03a-a3937c2db276`, request/workspace key `rkb-main009-port-mayak-20261231-1513-6dba93f6-r2`, exact selector `handoff:src_7282ae4aca3067193a6dd12e`, base `4c1219e6402bcf512ee918f587cf1ac669094a98`. This executor owns the single Main Notebook writer. Global Driver sponsor window `0aaf65ff-1ee1-43a3-b3f7-46912968bb6e` handles disjoint driver/lifecycle oversight and does not enter the writer workspace. Launcher readback remains `sent / model_status=started / execution=started`; no implementation or product acceptance is inferred from model start alone. All acceptance criteria below remain unchanged.

## HISTORICAL READY PRECHECK — 2026-12-31

The prior DRAFT gates are satisfied; this is READY for one implementation executor. This is a task-local readiness update, not product acceptance.

- Canonical GitHub `main` was observed at `97ac87052371cf57b4481052e8f78a6cae3b2de0` during exact PR compares. All three PG-006 paths are absent from this `main` snapshot (GitHub Contents API returned 404): `scripts/production/rkb_pg_search_cli.py`, `tests/fixtures/rkb_search_model_cases.json`, and `tests/test_rkb_pg_search_cli.py`.
- PR #6 is OPEN / DRAFT / UNMERGED, GitHub `mergeable=true`; current head is `09da12ccf41f67fffe9550505c9f4fe32f023d33`. The current-`main` compare is 20 commits ahead / 1222 behind, with exactly the three PG-006 paths above added. The branch includes historical main ancestry; do not treat the old PR `base.sha` or raw PR files-list as the current diff. Re-read `main`, PR head and exact compare immediately before any mutation.
- PR #10 is OPEN / DRAFT / UNMERGED, GitHub `mergeable=true`; head `596d58f2b24615d92410dfb686065bf58f48ce32`, base branch `chatgpt/rkb-pg-cli-source-main-20261229` at `09da12ccf41f67fffe9550505c9f4fe32f023d33`. The exact PR #6-head → PR #10-head compare is 1 commit ahead / 0 behind and contains only the two allowed PG-008 paths (`scripts/production/rkb_pg_search_cli.py`, `tests/test_rkb_pg_search_cli.py`). Integrate PG-006 first, then refresh/rebase the stacked PG-008 base as specified below. Both branch test receipts remain supporting evidence only; rerun the focused suite on merged `main`.
- Latest Main read-only pull evidence in the current task thread: kernel `154177798`, Notebook SHA-256 `f221cbbe8a1e2f5e521bac337b07748e96fdd173a716b01f17d3cbb3e551856b` (413,740 bytes), metadata SHA-256 `de298aec2a8ab3e1704556b12306fcc6c50aa87f8a6a0e66fd5a095f42a0a8ed` (770 bytes), status `KernelWorkerStatus.COMPLETE`; Dataset source includes `zigomaro/rkb-pg-checkpoints`. This is a source/status preflight, not a value-bearing Main CLI run.
- Ownership check in Slack thread `C0C8RT9JB2P / 1798468236.395289`: no current `RKB-MAIN-009` task claim or active Main Notebook writer claim was present at the read. The live `RKB-OPS-002` child expressly excludes Kaggle/Notebook/runtime work; the current FQO update concerns its own packet and read-only source inspection, not a Notebook write. The implementation executor must re-read the thread and preserve one-writer serialization immediately before any Main Notebook write/run.
- Exact sources, dependency acceptance receipts, target, acceptance criteria, and distinguishing integration delta are specified below. No owner-controlled input, payment, additional credential, or product decision remains outstanding. The child must not merge or deploy through this selector lane; it owns its implementation through task acceptance and merge to canonical `main`.


## Owner-visible result

The one production Main Notebook contains and uses the already-tested Dataset→read-only PostgreSQL→persistent shared CLI path. From that same Main runtime and attached latest Dataset, three source-scoped RU/DE/EN requests return the same class of real passages, source/document/book IDs, printed-page locators and provenance that were already accepted in PG Lab.

This is the missing *port/co-location* outcome. It is not a request to redesign PostgreSQL startup, rebuild the search CLI, create a second retriever, or repeat the PG Lab component experiment.

## Reusable evidence — already accepted; do not redo

1. **PG-001 live component result:** PG Lab kernel `155273942`, Notebook v23 SHA-256 `aee1ce994ecf04452e6ef58784ad8f116ed335fb8a0ab6b26c9a11c4a8e85128` (72,567 B), metadata SHA-256 `96ba55989bbff5b5431dacf2ebb7947b345a9578062649493e8f61814a6e6f37`. One read-only PostgreSQL session against latest Dataset `zigomaro/rkb-pg-checkpoints`, PostgreSQL 17.11, TCP disabled, `rkb_reader`, read-only default true; read-only SQL inventory 83 rows; DB/Dataset mutations zero.
2. **PG-001 actual retrieval result:** three real source-scoped queries (Russian, German, English), all three request invocation IDs correlated to responses; 3 real evidence items per query, **9 real passages total**, correct document/book/source IDs, page locators, excerpts and provenance; zero parse errors; CLI exit 0. The output's `status=partial` and every `result_incomplete=true` are intentional and truthful: `bounded_candidate_fusion_unverified`. Preserve this limitation; do not force `complete` or change the search algorithm.
3. **PG-006 accepted shared CLI source:** exact PR #6 branch head `f69e8e7fe39e637e801ef6026f216ec6687a6cd3`; original source blobs CLI `6b3d8db338f70c4cfd0751d0ca2b935998d036ed`, fixture `8bf3b2c4290ee2d5ea81b5e9fda306a1e858bf73`, tests `2d491101098b1cc2ca8659d66ec6b375b1edf298`; exact focused suite `pytest tests/test_rkb_pg_search_cli.py -q -p no:cacheprovider` = **19 passed**. PR #6 was reported OPEN/DRAFT/UNMERGED at its acceptance. These exact blobs are an accepted contribution, not a suggestion to rewrite the CLI.
4. **PG-008 accepted timing/persistent-process increment:** PR #10 exact source head `596d58f2b24615d92410dfb686065bf58f48ce32`; CLI blob `236dd52263ee7f2faa41af77bc7b4e9696f7ca3f`, test blob `dbc57d1838538b8346dc7a5f5f52b9e06da59c95`; exact suite **20 passed**. It passes a request-local `stage_timings_ms` through the existing persistent CLI process; preserves the existing 2.0-second search deadline and existing algorithm/protocol. PR #10 was reported OPEN/DRAFT/UNMERGED and stacked on the PR #6 branch.
5. **Existing Main progress:** the already-observed Main /44 Notebook is SHA-256 `f221cbbe8a1e2f5e521bac337b07748e96fdd173a716b01f17d3cbb3e551856b`. Its same inner run successfully attached the Dataset and opened read-only PostgreSQL 17.11 (83-row inventory, 1,739 extracted files / approximately 9.31 GB, zero DB/Dataset mutations), but produced 0 planned RKB queries, 0 native calls and 0 candidates. Therefore do not repeat or rebuild the already-proven PG startup; inspect the exact current Main cells and add only the absent shared-CLI path/call sites.

The exact PG-006 paths `scripts/production/rkb_pg_search_cli.py` and `tests/test_rkb_pg_search_cli.py`, and the OpenCode plugin paths from MAIN-004, were absent from the last checked default `main` (Contents API 404). Thus accepted source exists on contribution branches/PG Lab evidence but had not accumulated on the canonical `main` baseline at that readback. Recheck latest default `main` before acting.

## Required work — reuse first, integrate second

1. Fetch latest default `main`; inspect its actual Main Notebook, exact /44 source pin, metadata and existing Dataset/PostgreSQL setup. Do not start from a stale branch or assume /44 is current.
2. Reconcile exact PG-006/PG-008 PR heads, changed paths and dependency order. Integrate the exact already-accepted PG-006 source into canonical `main` first; then integrate PG-008 after refreshing/rebasing its stacked base. Keep the existing tests. Do not duplicate or rewrite these components. Any contribution PR that remains integration-ready must be merged to `main` under the mandatory CI policy, not kept as a permanent side baseline.
3. Before editing the Main Notebook, compare it with PG-001 v23 and the latest accepted CLI blobs. Reuse the known-good PG startup/environment cells and CLI implementation. Since Main /44 already opened the Dataset read-only, avoid duplicate PostgreSQL bootstrap, duplicate DB consumer, copied Dataset, second CLI/controller, new service, MCP/HTTP/socket bridge or another runtime.
4. Make the smallest Main Notebook change that exposes the existing persistent shared CLI in the existing Main process and connects its request/response artifact path. Preserve the Main monitor, SQLite/checkpoint/outbox, retry, quota, candidate and UR-025 semantics. One task-specific Main Notebook writer at a time. Never enter, reuse or clean protected handoff `src_c4564d75bd084a8e02435924` (62 unique changes; cleanupSafe=false).
5. Reuse the PG-006/008 distinguishing unit tests. Run them against the exact post-merge `main` tree; do not reconstruct an equivalent second suite. Add only a small Notebook/source regression for the specific Main wiring delta.
6. Only after a genuinely changed and locally tested Notebook candidate exists, do one value-bearing official Kaggle push/run. In the same Main runtime, issue the **same three PG-001 source-scoped RU/DE/EN query fixtures** against the same source ID and read back the same-version output bundle. Preserve the nine-passage/evidence/source/page/provenance shape and truthful partial status. Capture exact Notebook SHA, kernel version, run ID, invocation IDs, receipt/output hashes, `stage_timings_ms`, and read-only SQL evidence.

## Acceptance criteria

- The accepted PG-006 and PG-008 source/test blobs are present on canonical `main`; relevant tests pass against the actual merged `main`. Record merge SHAs and test results. No duplicate/rewritten CLI implementation exists.
- One changed Main Notebook SHA/version contains the already-accepted read-only Dataset/PostgreSQL path plus the same persistent shared CLI in the same process. Main uses the existing mounted Dataset and read-only `rkb_reader`; DB/Dataset writes = 0.
- Three same-run RU/DE/EN invocations and responses are correlated by invocation ID. Actual latest-Dataset-backed evidence is returned for all three: source/document/book identity, printed-page locator, excerpt and provenance; nine passages total is the reference component result. Keep `result_incomplete=true` / `bounded_candidate_fusion_unverified` if returned by the accepted search contract.
- Request-local stage timings are exposed by the already-accepted PG-008 source; 2.0-second deadline and original search algorithm remain unchanged.
- Exact Notebook SHA, metadata SHA, official version/operation, terminal run ID/status, output/log/receipt hashes and independent same-version readback are recorded.
- No OpenCode/Gemini/Gemma provider call is required to close this port task. Those are independent caller outcomes in MAIN-010, FIOO-010 and FIOO-011.

## Explicit non-acceptance

PG Lab v23 by itself is not Main acceptance. Re-running PG Lab, repeating its unit tests without a source change, opening PostgreSQL again without exercising the CLI, copying a mock response, or getting Kaggle `COMPLETE` without three same-run real passage responses is not acceptance. Conversely, do not reopen PG-001/006/008 or re-implement their already accepted components merely because Main co-location has not yet been proved.

## Lifecycle / integration

This task is the first bounded Main data-plane port. It does not own OpenCode, Gemini, Gemma, the 30–50-post corpus, calibration or the positive registry. The exact accepted implementation slice must be merged into canonical `main` as soon as its focused tests and review establish integration readiness; after merge record the merge SHA and run relevant tests against the merged `main`. A Main Notebook writer reservation is serialized execution control only, not a dependency on INT-001 or another umbrella task.


## DISPATCH-SCOPE ADDENDUM — 2026-12-31T10:09Z

The task remains READY after the following fresh source/workspace discriminator:

- Current canonical `main` after the readiness record is `e0d0fd0e756ca80518e3825da95a2cf1815f44b4`. Its three PG CLI paths remain absent; a fresh compare of PR #6 against this exact `main` shows 20 commits ahead / 1223 behind and exactly the three PG-006 additions (CLI, fixture, focused test), with no overlapping changed path. PR #10 versus the actual current PR #6 head `09da12ccf41f67fffe9550505c9f4fe32f023d33` is exactly one commit ahead / zero behind and only the two PG-008 allowed file changes.
- PR #6 remains OPEN / DRAFT / UNMERGED, head `09da12ccf41f67fffe9550505c9f4fe32f023d33`; two GitHub read surfaces disagreed on `mergeable` (one metadata read false, subsequent raw PR read true). Treat mergeability as UNKNOWN until the executor refreshes exact refs and invokes the normal non-bypass PR merge path. Do not force-update or infer a required-check/ruleset outcome from the stale PR body.
- The complete safe-handoff probe returned one clean, inactive, process-scan-complete workspace `src_68bd3f364c933be62ff20e15`; local git state is detached `f5a613b449ff41a63fa6167542b1191141963996`, clean, no staged/unstaged/untracked paths, tracked digest `56d4cf0c580c6f21e0981f65d0720db14c20785b2ee53833c0ad3fa4d3126c04`. Its HEAD is 61 commits behind current `main`, so it is only a potentially reusable clean directory, not an accepted source base. The child must either fetch current `origin/main` then create a task branch from the exact latest-main SHA in that workspace using the supported local action, or stop if that exact-base transition cannot be proven. Never use the dirty canonical root or the protected/FQO/OPS handoffs.
- RKB-OPS-002 packet explicitly reserves PG-006/PG-008 integration to this MAIN-009 packet and must mark those refs KEEP ACTIVE rather than merge/retarget/close/delete them. Its current child scope does not own this source slice. FQO's active EXP-004 work is a separate read-only source inspection at its own handoff; there was no Main Notebook writer claim in the current thread snapshot. Re-read the canonical task thread immediately before any Main Notebook edit/push/run and preserve one-writer serialization.
- Runtime source pins remain Main Notebook SHA-256 `f221cbbe8a1e2f5e521bac337b07748e96fdd173a716b01f17d3cbb3e551856b` (413,740 bytes), metadata SHA-256 `de298aec2a8ab3e1704556b12306fcc6c50aa87f8a6a0e66fd5a095f42a0a8ed` (770 bytes), kernel `154177798`, readback status `KernelWorkerStatus.COMPLETE`. No value-bearing Main CLI run is yet accepted.



## CURRENT BLOCKER UPDATE — 2026-12-31T12:06:31Z

This update records the current attempt-level staging failure and does not change the product acceptance contract above.

- Recurring window/job: `73299695-208f-41c1-8993-51edd2bd76f8`; role Global Driver; task takeover and CHANGE START in Slack `C0C8RT9JB2P / 1798468236.395289`, message `1798718574.727399`.
- Stale previous child attempt preserved: job `26e4209a-77e9-423a-824d-8d1473c32a80`, request `rkb-main009-port-mayak-20261231-1014-01`, chat `6b362ade-cbac-83eb-9e91-1bf273d5031c`; Launcher still reports `sent/started/unconfirmed`, last model report `2026-12-31T10:14:52.656Z`. The chat read returned no readable assistant/user messages, `reply_generating=false`, zero model action events and zero server receipts. Its old handoff `src_68bd3f364c933be62ff20e15` remains inactive but contains unique untracked Notebook/helper files; preserve it without switching, cleanup or reuse.
- Fresh attempt request/workspace key: `rkb-main009-main-three-query-mayak-20261231-window-73299695-01`; exact base used: `48d82f267d1e852b5c3b10612e7e300aca1fd9ad`. DirectOps v2 staging operation `op_04fdb8d81f7938059a55e837`, request key `auto:17507bffe60940b03a9ff9b94b54bdc3`, operation `stage_source_handoff`, returned `SourceHandoffError/outcome_unknown`; exact `operation_get` and complete `operation_result` retained that outcome. No `handoff:<id>` selector or local workspace path was returned. The operation has not been retried.
- Post-error recovery snapshot: `safe_to_start_new_side_effect=false`; uncertain SourceHandoff operations include `op_04fdb8d81f7938059a55e837`, `op_6e152f9dcbc43361593b4077` and `op_8b2dbe220a5a60d96be179d6`. Complete Source Handoff inventory: 26 entries, `hasMore=false`, `complete=true`, `processScanComplete=true`, no new matching handoff. The separate worktree inventory returned 30 entries with `complete=false`; it cannot prove the absence of an orphan. Registered service inventory exposes only `codex-devserver-tunnel.service` and no application log; its available journal did not expose a matching operation detail.
- Canonical project root remains on historical branch `chatgpt/rkb-main004-opencode-fixture-backed-adapter-20261229` at `fade449786267f5f3a89d6b2dc627755f3076991`, with 181 untracked files. Do not write there. No new Launcher child was started; no Kaggle pull/push/run, Dataset/DB mutation, provider request or VK write occurred.
- Main product evidence remains unchanged: inner run `rkb-vk-monitor-20261231T003719Z` is terminal COMPLETE; it opened Dataset PostgreSQL 17.11 read-only, inventoried 83 lines and made zero DB/Dataset mutations, but had zero planned RKB queries, zero CLI searches, zero native calls and zero candidates. Therefore the three same-run RU/DE/EN real-passage acceptance is still outstanding.

**Historical next action at the time of this blocker update:** reconcile `op_04fdb8d81f7938059a55e837` through the supported DirectOps recovery path and determine the exact workspace/Git side effect. This reflected the earlier broad reading of SIG-011 and is superseded by the `CURRENT UNBLOCKING DECISION` below. The current task is `READY`; follow the distinct-workspace route from freshly fetched default `main`, without replaying the old key or reusing the old handoff. The full product goal remains OPEN.


## CURRENT UNBLOCKING DECISION — 2026-12-31

This decision supersedes the earlier task-wide BLOCKED interpretation; it does not rewrite the recorded attempt history or change product acceptance.

- Preserve stage operation `op_04fdb8d81f7938059a55e837` / request key `auto:17507bffe60940b03a9ff9b94b54bdc3` as `SourceHandoffError/outcome_unknown`. Never replay this key or claim the operation definitely created no workspace.
- The unknown effect is scoped to that stage request and any workspace it may have created. The source-handoff inventory found no matching entry, while the independent worktree inventory was incomplete; preserve the possibility of an orphan and all historical handoffs. This does not establish a conflict with a separately identified workspace.
- `safe_to_start_new_side_effect=false` is a conservative aggregate recovery summary, not a project/task-wide lock or a candidate-specific authorization decision. It must not be used to hold MAIN-009 in BLOCKED when a distinct isolated route exists.
- No child was started from the unresolved stage operation. A new attempt is therefore a distinct workspace action, not a retry: refresh GitHub's default `main`, fetch `origin/main` read-only so the exact base exists locally, then stage with a new unique request key and workspace key. Use only the newly returned selector; do not reference or reuse the old key or old handoff.
- Require the new staging receipt, selector, exact base SHA and workspace readback before dispatching one desktop implementation child. Preserve the old and any newly discovered orphaned workspace without cleanup. Once that child is active, keep one writer for its exact workspace and Main Notebook target.
- If the new stage itself becomes outcome-unknown, preserve and reconcile that new operation by its own identity. Do not repeat unchanged recovery reads; continue disjoint product work while the affected staging target is reconciled.
- Product acceptance is unchanged: focused source/Notebook regression, one genuinely changed Main Notebook push/run, same-run three RU/DE/EN real CLI queries, and exact same-version output/checkpoint readback remain required.

