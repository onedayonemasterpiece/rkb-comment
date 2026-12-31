## CURRENT OVERRIDE — 2026-12-31T19:19Z — candidate regression PASS; Kaggle v48 queued, acceptance pending

- Existing selector remains `handoff:src_14d45bf1d24bf8e332c8aadc` / detached base `51eaa3adfeaca6903dd9810caa4a67f372c8481e`; no branch/second workspace, no reset/cleanup/stash/stage, no merge/deploy.
- Candidate: `notebooks/main/rkb-vk-comments-monitor.ipynb`, SHA-256 `a99ac2d0c85ccc2133bc0eda08fed7b631a52e0ae655d4ff13a34673d8b348c2`, 425,189 bytes. Production delta calculated by guarded helper: cell 1 +0, cell 6 +48, cell 7 +11; total **+59 net lines / +60 max**. Official pull `rkb-vk-comments-monitor.ipynb` remains unchanged, SHA-256 `bf07d414ce4d78f38b11d1a5e27b405098fdb339f983642e0a0375a4a9ce0384`.
- Behavior regression: existing file `tests/test_rkb_main_prefilter_sequence_capture.py`, SHA-256 `217661f5e3125b2d3daa36286a606ea058b5fc6830cb1ee50b5bcf805271aa9b`; fixture `tests/fixtures/rkb_main_prefilter_sequence_page_35.json`, SHA-256 `97da15d597ead2f8792088dc5833149432e6c86a6dc7aa41d4edac46fe7a02f0`. Exact command `pytest -q tests/test_rkb_main_prefilter_sequence_capture.py -p no:cacheprovider`; operation `op_e3f18b77db4138b342d1a262`; result exit 0 / `1 passed in 0.53s`. Fixture owner `-190000006` remains explicitly distinct from production target `-128773382`.
- Single authorized official push: project `rkb-comment`, profile `zigomaro`, kernel `154177798`, argv `kernels push --path /home/dev/.local/share/openai-codex-mcp/handoffs/src_14d45bf1d24bf8e332c8aadc/worktree/notebooks/main`; CLI exit 0, stdout `Kernel version 48 successfully pushed`. The push wrapper did not expose a separate operation ID; do not infer one.
- Exact post-push status read: `KernelWorkerStatus.QUEUED`; same-run logs read exit 0 but empty, with provider text that queued/running sessions have no saved logs yet. No terminal run ID, same-run receipt, triage-audit artifact or checkpoint readback is available yet. **This is not product acceptance.**
- Do not push another version, invoke a second run, use `kernels logs -f`, or treat the queued state as completion. Continue only read-only status/readback of this exact v48 operation when it becomes terminal; preserve all evidence. VK writes=0, provider calls=0 from the regression, DB/Dataset writes=0. Registry task remains open.

---

## Pre-edit design answer — 2026-12-31T19:11Z

- **Who notices / how often:** the owner and FQO need the complete benchmark denominator and original sequence once for initial screening calibration, then again only when reproducing that benchmark.
- **Concrete failure:** the ordinary Main runner clamps `posts_per_source_per_run` to 1 (Main Notebook cell 4, line 210), although embedded `collect_wall` already receives a `PAGE_SIZE=100` source page before `remaining_budget=max_new_posts` limits processing (embedded source line 2049). Rows beyond that budget were retained as ID-only `new_pending`, without their original text or page position. On the task-owned candidate, the same-response `record_wall_page_audit` now exists in `notebooks/main/rkb-vk-comments-monitor.ipynb`, cell index 6, lines 215–233, but line 233 filters non-`Mapping` response items and therefore can still drop an original page position. The processed-row `record_post_audit` callback is in the same cell, lines 165–198; it only attaches decisions to rows already processed.
- **Root cause:** historically, full-text audit capture ran through the per-row processed callback rather than preserving the selected wall response before deterministic screening. The current candidate has introduced the correct same-response hook before `deterministic_post_prefilter`; the remaining minimal correction is to retain every response position in that existing audit artifact, including a non-`Mapping` item as its raw JSON value, rather than filtering the page. No second reader, provider call, or parallel pipeline is warranted.

---

## CURRENT OVERRIDE — 2026-12-31T18:50:36Z — same-chat continuation queued; no active child execution confirmed

- **Lifecycle:** `DISPATCHED / NOTEBOOK_CODE / P1`. The previous child `d6e37cd3-fc8b-43cd-9006-7870927501b9` / chat `6b369701-1e0c-83eb-9863-46869c6b121d` is terminal `model_status=blocked / execution=blocked`, finished `2026-12-31T18:17:40.470Z`. Preserve its full attempt history.
- **New attempt:** same-chat continuation job `19e69efe-1b07-4be1-bb0f-c37d2a23cfff`, request `rkb-exp004-continue-20261231-window-518b50fc`, created `2026-12-31T18:50:36.739Z`, device desktop/Маяк. One exact status read returned `queued / execution=not_started`; no confirmed model start, action events or child task-specific claim. Do not resend, poll repeatedly, or change lifecycle to IN_PROGRESS until model start and the executor's own `[TASK CLAIM RKB-EXP-004]` are evidenced.
- **Ownership:** recurring window/job `518b50fc-4ce3-47e9-a0d3-22617943558e` posted a task takeover claim at Slack `1798743011.754329`, then relinquished its parent-window claim in the RESULT because the continuation had not started. The queued continuation remains the only outstanding executor attempt; this window did not edit the Notebook or enter the selector.
- **Workspace:** retain only `handoff:src_14d45bf1d24bf8e332c8aadc` / base `51eaa3adfeaca6903dd9810caa4a67f372c8481e`. Latest complete Source Handoff inventory at `2026-12-31T18:47:31.550258Z` showed it inactive, process scan complete, 30 unique changes and `cleanupSafe=false`; do not clean, reset, restage or enter from another window.
- **Task evidence:** existing same-page capture path and the three previously identified defects remain the actionable code target; required regression is the single 35-row capture-behavior test, production budget +60 lines. Mandatory `devserver-simplicity` skill was read this window (blob `dbc6271eecf2ba12a261bdcf6f009424cc432412`); the continuation prompt includes its exact URL and required pre-PR self-check table.
- **No acceptance:** no source paths changed, no commit/diff, no tests, no Kaggle push/run, no same-run readback and no product acceptance occurred in this window. Main's last known accepted run remains v46; this continuation will re-check Main ownership before any runtime side effect.

---

## CURRENT OVERRIDE — 2026-12-31 — EXP-004 takeover IN_PROGRESS; exact Main capture path confirmed

The task crossed the dispatch gate: the replacement child has an explicit task claim and a confirmed model start. Its existing task-owned selector remains the only Main Notebook writer. This section supersedes the older packet status that described only the predecessor Launcher attempt as queued/started.

- **Lifecycle:** `IN_PROGRESS / NOTEBOOK_CODE / P1`. Task claim: Slack `1798739747.570439`. Current Launcher job `d6e37cd3-fc8b-43cd-9006-7870927501b9`, request `rkb-exp004-takeover-20261231T1753Z-42b9e58a`, chat `6b369701-1e0c-83eb-9863-46869c6b121d`, confirmed `model_started_at=2026-12-31T17:55:33.163Z`. The predecessor attempt `3af32060-7c19-4530-bc10-e27dce930f53` and its request remain preserved; it is not the current executor.
- **Workspace:** exact saved selector `handoff:src_14d45bf1d24bf8e332c8aadc`, detached base `51eaa3adfeaca6903dd9810caa4a67f372c8481e`, initial verified clean readback/digest `e072b44f54561f46900b5c489fee0538199dc9f48eeeec6510d86f3e7064c442`. Do not re-stage, switch, clean, reset, stash or enter it from another window. Existing unknown operations `op_abed94e43393ef49d5fd228d` and `op_a8d9370feaf46bffcda4d34d`, plus stale unkeyed handoff `src_9658f7194e6db9f2af4b14ab`, remain untouched.
- **Main classification:** official DevCoveer Kaggle CLI, project `rkb-comment`, profile `zigomaro`, command `kernels status zigomaro/rkb-vk-comments-monitor` returned exit 0 / `KernelWorkerStatus.COMPLETE`; Main `154177798` is `RUN-READY`, not active. Last accepted run remains v46 / inner `rkb-vk-monitor-20261231T150647Z`, receipt SHA-256 `27e4bdd459f2eb446a2bf1afb710ddd9473b0d7166446a7e2e8d4ea52fd5cfd1`, with `candidate_count=0` and `new_posts_seen=0`. No no-op run.
- **Newly verified narrow implementation path:** exact Notebook blob at the task base is `bce78a5fb68c39b1f71778196fe80459918e35c5`. It defines `PAGE_SIZE=100`; ordinary `collect_wall` already requests `reader.wall(..., count=page_size)` and receives `items` before the processing queue. `remaining_budget=max_new_posts` only limits later processing; the runner clamps `posts_per_source_per_run` to 1. The intended 30–50 originals can be copied from this same existing wall response before screening, without another VK request or an increased model/provider budget. This is source inspection only, not a corpus result.
- **Test contract:** fixture blob `2b9eb1ee9f3ce3ff4e332aa215843431e9f7f876` has 35 unique ordered rows at positions 0–34, with 2 deterministic-prefilter exclusions, 2 keep, 2 review, 2 exclude and 27 `NOT_PROCESSED`. Synthetic fixture source owner is `-190000006`; production target is `-128773382`, and the test must not conflate them. Existing fixture-only test blob `52e3fba80941f92c7cd1b58fa164e77108479707` validates fixture shape only; it is not behavior acceptance. Require one capture-behavior regression against the existing transformation/path and the ≤60 net production-line budget.
- **Current execution update:** The child posted [RKB-EXP-004 progress] at Slack `1798740454.350499`. The existing candidate already contains the target-owner first-page hook in `collect_wall`, the 35-row `record_wall_page_audit`, callback forwarding/registration and `triage-audit.json` sequence summary. The saved transformer is stale; its exact-match guard stopped before any Notebook write (child says the operation receipt confirms this). Three concrete defects are being corrected: (1) `record_post_audit` matches only owner/post and updates the first match regardless of prior disposition; (2) generated labels are uppercase `PREFILTER_EXCLUDED` instead of fixture labels `deterministic_prefilter_excluded` and `processed_keep|review|exclude`; (3) capture filters non-Mapping items and converts non-integer native IDs to null, which can break positional completeness. No additional VK/page/provider call or budget change is needed. The child Launcher job remains `d6e37cd3-fc8b-43cd-9006-7870927501b9`, model status `progress`, latest model report `2026-12-31T18:07:30.636Z`; keep it as sole writer. Next acceptance remains a focused 35-row capture behavior test PASS, exact Notebook/test SHA, ≤60 net production lines, then only one authorized value-bearing Main push/run followed by same-run corpus/audit/checkpoint readback.
- **Safety:** Main/VK/provider/SQL/DB/Dataset writes have not occurred in this window. No synthetic production posts, no extra VK request, no changes to UR-025, no controller bypass, no replies, no deployment/go-live. Keep `goal_done=false`.

---
## CURRENT OVERRIDE — 2026-12-31 — fresh keyed handoff created; implementation child queued

The earlier staging uncertainty remains preserved as attempt history, but it no longer blocks a **distinct keyed workspace**: Source Handoff uses the digest of `workspace_key` in the handoff identity, and a different key is a different workspace. This is not a replay of either unknown operation.

- **Old attempts remain UNKNOWN / untouched:** `op_abed94e43393ef49d5fd228d` (EXP-004 preflight), `op_a8d9370feaf46bffcda4d34d` (separate project-level attempt; ownership UNKNOWN / also referenced by OPS-002), and stale unkeyed handoff `src_9658f7194e6db9f2af4b14ab`. Do not replay old request keys or enter/reassign those workspaces.
- **Fresh base:** fetched `origin/main` via `op_a9c1f6401c671d0fb2dd6109`; exact remote HEAD `51eaa3adfeaca6903dd9810caa4a67f372c8481e`.
- **Fresh handoff:** `workspace_key=request_id=rkb-exp004-workspace-20261231T1626Z-51eaa3ad`; stage operation `op_086d17bb609289589549b6b4`; selector `handoff:src_14d45bf1d24bf8e332c8aadc`; `reused=false`, `baseOnly=true`, no changed files; base SHA equals the fresh default-main head. Exact selector readback reports detached HEAD `51eaa3adfeaca6903dd9810caa4a67f372c8481e`, `clean=true`, staged/unstaged/untracked all empty, workspace digest `e072b44f54561f46900b5c489fee0538199dc9f48eeeec6510d86f3e7064c442`.
- **Automatic cleanup side effect:** the successful stage response reported its built-in `source_handoff_gc` removed exactly `src_9099d6bfca70a4d975cf7698`; the preceding complete inventory had classified it as inactive, clean and `cleanupSafe=true`. No dirty or unique-change handoff was removed; all unknown/dirty handoffs named above were preserved.
- ****Launcher attempt:** request_id `rkb-exp004-workspace-20261231T1626Z-51eaa3ad`; job `3af32060-7c19-4530-bc10-e27dce930f53`; device desktop / Маяк; created `2026-12-31T16:27:36.829Z`. Exact latest status: `sent`, chat `6b36833b-7d90-83eb-9e24-e44a68fe043d`, `model_status=started` at `2026-12-31T16:31:01.683Z`; initial model progress confirms it started in this handoff and is verifying canonical ownership/Main kernel before edits. Its own task-specific Slack claim is not yet visible. Keep lifecycle DISPATCHED (not IN_PROGRESS) until that claim; no duplicate. No Notebook edit, Kaggle push/run or product acceptance exists yet.
- **Main writer availability:** the latest Main-009 child `a91d66f7-7640-49fb-8cb6-6223a225f702` and FIOO-010 child `6676654e-9225-4d58-93dc-03df59c3a12e` have exact Launcher `model_status=done`; older Main-009 attempt `26e4209a-77e9-423a-824d-8d1473c32a80` is terminal `blocked`. Canonical Handoff records Main v46 acceptance and explicit FIOO-010 writer release. The new child must still independently recheck the active root and exact Main state before taking the exclusive writer.
- **Next action:** allow this exact queued Launcher job to deliver; require model start and the child's own `RKB-EXP-004` task claim before IN_PROGRESS / Main Notebook writes. Preserve the keyed selector unchanged. If this job is proven blocked/expired before delivery, preserve its attempt and use the bounded lifecycle rule for one new isolated request; never replay the old operation keys. All original corpus contract, 60-production-line budget, 35-row focused test and no-VK-write/no-provider-for-capture/read-only-DB constraints remain unchanged.

---

## OWNER DIRECTIVE — 2026-12-31 — owner-directed retirement of INT-001 and single-registry atomic split — independent corpus producer

RKB-EXP-004 is an independently valuable `NOTEBOOK_CODE / P1` task. It does **not** depend on RKB-INT-001 or on acceptance of OpenCode, Gemini or Gemma callers. Its output is one Main-produced, source-complete sequence of 30–50 consecutive original wall posts captured before filtering, including exact source-native identity, full original text, permalink, source/page sequence positions, provenance and an explicit screening disposition or `NOT_PROCESSED` for every row. This is the data product needed by EXP-003, not another coordination structure.

It still requires one exclusive Main Notebook writer slot. Serialize it against MAIN-009/FIOO-010/FIOO-011 or any other Main Notebook change; do not overlap writers and do not wait for a broad parent acceptance. Keep the existing EXP-006 35-row fixture as the focused local regression, then require a genuinely changed exact-SHA candidate, test, one value-bearing official Main run and same-run triage-audit/corpus/checkpoint readback. Do not manufacture posts, alter UR-025, call providers solely for this capture, write DB/Dataset/VK, or reuse protected handoff `src_c4564d75bd084a8e02435924`.

---

## CURRENT EXECUTABILITY CORRECTION — 2026-12-31 — MAIN-009 done; staging uncertainty remains

The historical sections below preserve the original staging incidents and their evidence; do not read their older Main-writer statements as current ownership.

- RKB-MAIN-009 is DONE from official Main version 46 same-run acceptance. Its executor posted RESULT/HANDOFF at Slack `1798730708.175829`, and the FIOO-010 read-only executor later explicitly released the Main Notebook writer at Slack `1798732735.678539`.
- EXP-004 is independently valuable and depends only on the accepted EXP-006 fixture for its local regression. It does not depend on INT-001 or on OpenCode/Gemini/Gemma same-turn acceptance.
- The remaining block is target-specific reconciliation of exact staging operations `op_abed94e43393ef49d5fd228d` and `op_a8d9370feaf46bffcda4d34d`; neither returned a selector. The second operation is not attributed to EXP-004. An aggregate recovery snapshot is not a substitute. Keep both operation IDs and stale unkeyed handoff `src_9658f7194e6db9f2af4b14ab` preserved. Do not replay either request key, create a fresh handoff over a potentially residual target, or touch a workspace without an exact selector.
- After those exact operation outcomes are authoritatively reconciled, use the then-current default `main`, obtain one fresh uniquely keyed handoff with clean selector/base readback, and dispatch one immediate desktop executor. The latest coordination-thread read found no active task-specific Main writer, but that does not remove the staging uncertainty.

---

# RKB-EXP-004 — Capture a Main-produced pre-filter original-post sequence

**Task ID:** RKB-EXP-004  
**Problem Key:** screening.gold-corpus.main-prefilter-sequence-capture  
**Task type:** NOTEBOOK_CODE  
**Priority:** P1  
**Status:** DISPATCHED — fresh unique keyed handoff `handoff:src_14d45bf1d24bf8e332c8aadc` is clean at current main `51eaa3adfeaca6903dd9810caa4a67f372c8481e`; Launcher job `3af32060-7c19-4530-bc10-e27dce930f53` / request `rkb-exp004-workspace-20261231T1626Z-51eaa3ad` is queued and not yet delivered. Old operations remain preserved UNKNOWN but are not replayed or used as this attempt's workspace. No child claim, implementation or Kaggle run yet.  
**Role sponsor:** FQO (corpus/measurement accountability; no FQO role takeover is implied)  
**Dependencies:** RKB-EXP-006 offline 35-row source-page fixture only. It must reserve its own exclusive Main Notebook writer slot.  
**Related tasks:** RKB-EXP-003 (post-capture validation), RKB-EXP-001 (three-path calibration), RKB-EXP-002 (paired live execution).  
**Canonical repository:** onedayonemasterpiece/rkb-comment, default branch main.

## Owner-visible result

The normal Main monitor produces one auditable sample of 30–50 consecutive original wall posts from «Это Кёниг, детка!» before deterministic pre-filtering or model screening. The existing per-run triage audit contains every captured original, exact source-native identity/text and sequence continuity evidence. Screening results are attached to the same records when the ordinary monitor processes them; any row not screened in that cycle is explicitly `NOT_PROCESSED`, never silently omitted or counted as a negative. This gives EXP-003 a product-generated source artifact rather than requiring an owner-supplied export.

**Who notices / how often:** the owner and FQO reviewer, once for the initial calibration corpus and whenever the benchmark corpus must be reproduced.

## Observed failure and root

The current Main Notebook source is SHA-256 `cc9b8d00e174528c46b0a880bee7ed18dcad01dff04ecd42dae30f12ec2d4e95` (282,422 bytes), read from the exact Main source pull. In its current source:

- Main runner cell 4 clamps `posts_per_source_per_run` to **1** (cell 4, line 210).
- Embedded `collect_wall` validates `max_new_posts` up to 20 (embedded source line 2018), but initializes `remaining_budget = max_new_posts` (line 2049); the caller currently supplies one.
- The audit callback records full original text, native owner/post IDs, permalink, publication time, attachments and pre-filter decision for processed posts (`record_post_audit`, cell 4 lines 147–182). It is called for processed `prefilter_excluded` posts before that branch continues (embedded source lines 2177–2184), and after model triage for other processed posts (lines 2204–2205).
- Rows not reached because the per-source budget is exhausted are retained by ID as `new_pending` (embedded source lines 2236–2254); they are not sent through the full-text audit callback. The audit row does not carry the wall page offset/sequence position needed to prove continuity.
- The existing output is initialized per run; there is no cumulative cross-run raw sequence in the current triage-audit artifact.

A read-only SQLite inspection of the v38 output checkpoint found the exact target community already present and included: owner_id `-128773382`, title `Это Кёниг, детка!`, kind `community`, source_origin `manual`, state `included`. It is selectable through the existing included-source monitor path; it is not one of the guide_registry rows. The target had no wall cursor in that readback, one `kept` scan mark, and 21 rows in the already-screened `posts` table. Those 21 rows are not a consecutive pre-filter corpus. In the 243-row included-source ordering, the target was rank 10; the run output did not record source IDs for every selected wall, so the exact v38 target-selection outcome remains UNKNOWN.

Two accepted v37/v38 audit artifacts had 28 post rows each and no `original_text` field. They predate or do not prove execution of the currently read source that contains `original_text`; they are not acceptance evidence for this task. Three bounded source searches found no existing dedicated test for this capture/sequence path (155 files scanned, 9 skipped; all three searches completed with zero matches).

**Root cause:** the ordinary monitor only invokes its full-text audit callback for the small subset of wall rows processed within the per-source screening budget. The remaining page rows are retained as ID-only pending work. The existing audit callback is already pre-filter for processed rows; the missing behavior is a bounded, complete pre-filter page capture with source-native sequence metadata and per-row screening disposition.



## 2026-12-31 — exact Source Handoff dispatch blocker

- The active execution contract requires a unique Launcher `request_id` and a Source Handoff created with `workspace_key=request_id`, then all child-local actions through the returned `handoff:<id>`.
- The live DirectOps schema digest `46bca1e5b9259fc33ae87529ae43673dd5a73393a53b441920f845f9db996546` lists `stage_source_handoff`, but its strict action payload exposes only `base_sha`, `patch` and `patch_sha256`; the top-level `mcp__Codex_DevCoveer__stage_source_handoff` contract likewise exposes only `project`, `base_sha`, `patch` and `patch_sha256`. Neither exposes the required `workspace_key`. The `direct_ops_v2` envelope has only `project/plane/operation/payload`; it does not add a request-key field.
- The EXP-004 preflight Source Handoff operation `op_abed94e43393ef49d5fd228d` remains `SourceHandoffError / outcome_unknown`. A separate project-level Source Handoff operation `op_a8d9370feaf46bffcda4d34d` has the same exact readback; its task ownership is UNKNOWN and is not attributed to EXP-004. Fresh `operation_get` plus complete `operation_result` reads still return `outcome_unknown` for both, with no selector. The latest aggregate recovery snapshot separately reports `uncertain_operations=[]` and `safe_to_start_new_side_effect=true`; this aggregate flag is not an authoritative reconciliation of either exact operation and is not a project-wide lock. Neither request key was replayed; no additional stage attempt was made.
- This window's successful handoff `src_9658f7194e6db9f2af4b14ab` was created without `workspace_key`, at base `08cff6eee869ac3ec7a2c6714f0a691e789a033e`. It is not a valid keyed child workspace and is not to be reused. It remains preserved (`cleanupSafe=false`, 3 unique/untracked preflight files). Current default-main head at block time is `e0d0fd0e756ca80518e3825da95a2cf1815f44b4`, 24 commits ahead of that base; do not dispatch from the stale base.
- Main kernel `154177798` was read as terminal `KernelWorkerStatus.COMPLETE`; no active same-kernel run was duplicated. The current Kaggle Notebook SHA remains `f221cbbe8a1e2f5e521bac337b07748e96fdd173a716b01f17d3cbb3e551856b`; the code defect and 35-row EXP-006 fixture are already inspected above. No Notebook write, push, run, provider request, DB/Dataset or VK mutation occurred.
- **Next executable condition:** after MAIN-009 releases the exclusive Main Notebook writer, fetch the then-current `main` and use one fresh, uniquely keyed request/workspace for an isolated EXP-004 handoff; accept only an explicit successful selector/base/clean readback, then dispatch the implementation child immediately. Preserve both prior `outcome_unknown` attempts and the unkeyed handoff `src_9658f7194e6db9f2af4b14ab`; do not replay either old request, claim either possible workspace is absent, or touch a workspace without an exact selector. The aggregate recovery flag does not replace these target-specific rules.

## Implementation contract

1. After this task claims its own exclusive Main Notebook writer slot, use Main kernel `zigomaro/rkb-vk-comments-monitor` / `154177798` as the target. Re-read the current Notebook and metadata from the official Kaggle source before editing; do not assume the historical source SHA above is still current. `RKB-INT-001` is SUPERSEDED and has no writer-release role in this task.
2. Reuse the ordinary monitor's existing source selection and wall response for the existing included target source. Capture 30–50 consecutive rows from one source-native wall page/sequence **before** deterministic pre-filtering or OpenCode screening. Do not fetch a separate alternate export or invoke a new provider/API route.
3. Extend the existing per-run triage-audit artifact/path rather than adding a second corpus service. Preserve, without rewriting: verified community identity; native owner_id/post_id; exact wall permalink; published_at; capture time; unmodified original text; attachments/repost context where present; source receipt/run identity; source-native page offset, page size and within-page sequence position (or an explicit, evidence-backed statement that a cursor/field is not exposed). Keep provider/native order and do not cherry-pick by predicted quality.
4. Attach each row's actual deterministic pre-filter and screening result when the normal monitor reaches it. For captured rows not processed by the ordinary per-source budget, record the explicit outcome `NOT_PROCESSED`; do not increase the shared model/inference budget or imply a model decision. Preserve negative, uncertain, unavailable, media-unverified and error outcomes without dropping their original posts.
5. The artifact must reconcile sequence count, unique native post IDs, sequence positions, duplicates/gaps, raw-text presence, and per-row screening disposition. Do not infer IDs, missing text or continuity from snippets, summaries or model output.
6. Keep the existing source selection, VK request pacing, monitor checkpoint/cursor behavior, deterministic filters, UR-025 and shared inference quotas unchanged. Do not create a new state table, persisted mode/flag, queue, retry, polling loop, timer, watchdog, controller, transport, MCP/HTTP bridge or cross-kernel mechanism.
7. Push and run only a genuinely changed Notebook through the official Kaggle CLI with project=`rkb-comment`, profile=`zigomaro`, kernel=`154177798`. Debug the actual Main run, then read back the exact same-run receipt, audit artifact, logs and checkpoint. Record Notebook SHA, official operation/run identity, terminal status, output names/bytes/SHA-256 and exact readback. A local fixture, code diff, task status, provider COMPLETE or old v37/v38 output is not acceptance.

## One distinguishing test

One focused test using `tests/fixtures/rkb_main_prefilter_sequence_page_35.json` with a single fake source-native wall page containing 35 ordered posts and mixed deterministic-prefilter/screening dispositions must prove that all 35 originals are captured before filtering, exact text/native IDs/permalinks are preserved, sequence positions are contiguous and unique, processed rows receive their actual outcomes, and unprocessed rows remain present as `NOT_PROCESSED`. The test must not issue VK/provider calls or change quotas. Reuse the closest existing test convention; do not create a broad test suite.

## Line budget and development-simplicity requirement

Maximum net production change: **60 lines**. If the correct minimal implementation cannot fit, report the exact additional lines and reason before exceeding the budget. Test lines are reported separately.

Before planning or writing code, read and obey:  
https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md

This task's person-level outcome, observed failure and root cause are stated above. Prefer the existing `collect_wall` page and existing triage-audit artifact; do not build a parallel pipeline.

## Explicit non-goals and safety

- No owner-provided export prerequisite; no Library re-inventory; no public URL search or VK discovery route.
- No extra VK request beyond the ordinary Main monitor's existing wall acquisition for the selected source.
- No increase to per-run or shared model/provider generation budgets; captured but unscreened rows are `NOT_PROCESSED`.
- No changes to deterministic prefilters, screening prompts, UR-025, ranking, candidate acceptance or comment/reply behavior.
- No direct/manual SQLite or database edits; no SQL/PostgreSQL writes; preserve only the existing normal monitor checkpoint behavior.
- No VK posts/comments/replies/reactions/deletes, no raw credential/secret values, no shared-controller bypass, no owner approval gate, no second runtime, no destructive cleanup, no overwriting dirty/untracked work, no PR merge or deployment.
- No Main Notebook, kernel or runtime write while a different task-specific Main writer is active; serialize this task's own slot against every other Main writer. `RKB-INT-001` is SUPERSEDED and reserves no Main writer.

## Pre-PR self-check (mandatory)

| added element | concrete failure it handles (observed) | existing mechanism checked (file:line) and why it is not enough | kept / deleted |
|---|---|---|---|
| Capture all rows from the selected page in the existing audit | The current per-source budget is 1 and rows left in the page are retained only as `new_pending` IDs, not originals | Main Notebook cell 4 line 210; embedded `collect_wall` lines 2049 and 2236–2254. Existing `audit_post` handles only processed rows | Keep only the smallest in-memory capture of the one selected source page; no second pipeline |
| Sequence-position/source-page fields in existing audit rows | Existing audit rows lack page offset/within-page position, so continuity cannot be independently established | `record_post_audit`, cell 4 lines 147–182, records identity/text/triage but not page position | Keep only fields needed to identify the native page slice; add no persisted state |
| One distinguishing fixture | No matching dedicated capture/continuity test was found in the complete bounded source searches | Existing search completed across 155 files with 9 skipped and zero matching tests; confirm the current test layout before coding | Keep one focused 35-row test; delete no unrelated test suite |

Before PR, report net production lines (+/−) against the 60-line budget, what was deliberately not added, what was deleted, and how the owner can see the real result live. PR, merge and green CI do not mean Kaggle deployment. No PR merge or deployment is allowed in this task.

## Closure

DONE only after the distinguishing test passes, one genuinely changed Main Notebook is pushed/run/debugged via the official Kaggle CLI, and exact same-run output readback proves 30–50 consecutive original pre-filter rows plus complete disposition accounting and source-native sequence continuity. EXP-003 then independently validates/pins the corpus. Keep this task DRAFT only until its own fresh-main source/test preflight and exclusive Main writer availability are established; no INT-001 acceptance or release is required.



## CURRENT OVERRIDE — 2026-12-31 — keyed handoff exists through DirectOps v2

This corrects the earlier statement in “exact Source Handoff dispatch blocker” that neither the live DirectOps schema nor its envelope can carry `workspace_key`. The dedicated top-level `mcp__Codex_DevCoveer__stage_source_handoff` wrapper still does not expose this argument, but that is not the only supported route.

- **Live schema evidence:** `direct_ops_v2(project="rkb-comment", plane="project_action", operation="describe", payload={operation:"stage_source_handoff"})` returned schema digest `46bca1e5b9259fc33ae87529ae43673dd5a73393a53b441920f845f9db996546`. Its exact `payload_schema` includes optional `workspace_key` (string, 1–128 characters, non-whitespace), requires `base_sha`, `patch`, and `patch_sha256`, and sets `additionalProperties=false`. The key belongs inside `payload`, not in the stable DirectOps envelope.
- **Source implementation evidence:** `onedayonemasterpiece/codex-devcoveer-mcp`, `runtime/direct_actions.py`, blob `6ce81d2b0fa130779c6ccb1542cbfa5a2722e79a`: the `stage_source_handoff` action schema declares `workspace_key` at lines 145–150; its handler forwards `workspace_key=action.get("workspace_key")` at lines 1226–1234. `runtime/source_handoff.py`, blob `e7796625e6a731c0c9d4d11a1c6891f34dea72f2`, accepts the keyword at lines 576–594 and incorporates its digest into the handoff identity at lines 613–623. This is an existing implementation; no wrapper/code change is justified.
- **Important distinction:** `runtime/direct_ops2.py::capture_handoff` is a different legacy capture operation and does not forward the key. Do not use it as a substitute for the explicit `stage_source_handoff` project action. Use `direct_ops_v2` with `plane="project_action"`, `operation="stage_source_handoff"`, and `payload.workspace_key=request_id`; after it returns, use `handoff:<id>` only as the local project selector for probes/actions. For any Kaggle CLI call, keep `project="rkb-comment"`, profile `zigomaro`, and pass the exact handoff path via `--path`.
- **Unresolved safety state:** the previous operations `op_abed94e43393ef49d5fd228d` and `op_a8d9370feaf46bffcda4d34d` remain `outcome_unknown`; the last recorded recovery snapshot says `safe_to_start_new_side_effect=false`. The unkeyed handoff `src_9658f7194e6db9f2af4b14ab` remains stale and must not be reused. No new stage call, operation retry, handoff creation, child dispatch, or cleanup occurred in this window.
- **One-writer boundary:** `RKB-MAIN-009` has an already-sent child job `26e4209a-77e9-423a-824d-8d1473c32a80`, with model start at `2026-12-31T10:14:01.947Z`; no EXP-004 Main Notebook edit is permitted while that integration attempt owns the shared Notebook writer slot. These tasks are not product dependencies; this is only serialized access to one runtime.

**Next executable action:** after an authoritative recovery result permits a new side effect and the MAIN-009 child releases the Main Notebook writer slot, fetch the then-current default-main SHA, create exactly one new keyed handoff through DirectOps v2 using that child’s unique `chatgpt_start.request_id`, and immediately start the implementation child on desktop. Do not replay either unknown operation or use the stale unkeyed handoff.
## Main `/39` same-run negative corpus baseline — 2026-12-30

This is an additional **artifact-level validation** from the independent RKB-EXP-003 readback; it does not replace the source-level root-cause analysis above or change task lifecycle. It is historical negative-output evidence, not an INT-001 dependency.

- **Source and provenance:** RKB-EXP-003 RESULT/HANDOFF in the canonical Slack thread at `1798644481.316539` records a read-only, complete parse of the same-run Main `154177798` `/39` output `.devcoveer/runtime-tmp/rkb-int001-v39-output-global-f84066d2/triage-audit.json`. Readback: 110,761 bytes, SHA-256 `8755fefa35c25f916bb2c017c256d250daed22dbad58b63b892a8ecc46ed29c0`, 3,684 lines; read was stable (`changed_during_read=false`). The output directory was inventoried at `2026-12-30T15:22:23.379668Z`; full-file field/value scans ended at `2026-12-30T15:26:49.736252Z`.
- **Observed output:** 28 post rows and 20 source samples; summary counts 1 `keep` and 27 `triage_error`. Each post row contains owner_id, post_id, permalink, published_at, source_title, deterministic_prefilter and opencode. None contains original text (`original_text`, `text_original` or `text`), capture time, source_id, sequence, wall/page offset or within-page index. Target owner_id `-128773382` and title `Это Кёниг, детка!` are absent from the complete artifact.
- **Conclusion:** this specific `/39` output contributes **0 of the required 30–50 target originals** and cannot prove a source-native consecutive sequence, continuity, corpus denominator or recall. The 28 decision rows must not be reclassified as a corpus or used as a positive-only substitute. This is a negative observation about one run's artifact, not proof that the product lacks an authorized producer.
- **Producer implication:** retain the existing producer-first implementation contract above. The measured source defect remains the per-source processing budget of one and ID-only `new_pending` rows beyond that budget, combined with missing page-position fields in the audit. Capture must reuse the ordinary selected-source wall response and existing audit, preserve every original in native order, and attach actual screening dispositions or `NOT_PROCESSED`.
- **Disposition:** no new owner input, Library inventory, VK/provider request or alternate acquisition route is required. Keep RKB-EXP-004 `DRAFT / NOTEBOOK_CODE / P1` only until its own latest-main source pin, focused regression scope and exclusive Main writer availability are confirmed. Then claim and dispatch this task independently; do not wait for INT-001 or another caller.

No implementation, Notebook, Kaggle, VK/provider, SQL/DB/Dataset or registry lifecycle change was made by the EXP-003 readback or this packet append. The source of this section is the canonical Slack RESULT/HANDOFF and its exact same-run output readback, not an owner statement or a new test.
