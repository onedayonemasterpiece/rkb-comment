# RKB-PG-008 — Expose existing fused-search stage timings in the shared CLI

**Task ID:** RKB-PG-008  
**Problem Key:** `pg.shared-cli-stage-timing-diagnostics`  
**Status:** DONE — PG Steward sponsor accepted the exact two-file diff, focused regression and OPEN/DRAFT/UNMERGED PR #10; PG Lab integration/runtime acceptance remains separate.
**Type / priority:** SUPPORTING_CODE / P0  
**Sponsor:** PG Steward (current window at registration: `cb56c615-2c6b-4b30-a878-194d03832433`)  
**Parent:** RKB-PG-001 (`pg.stagec.latest-mounted-dataset`)  
**Linked predecessor:** RKB-PG-007 (`pg.shared-cli.unfiltered-search-deadline`, SUPERSEDED after its 10-second hypothesis was disproven)


## CURRENT SPONSOR ACCEPTANCE — 2026-12-29 — DONE

- Sponsor window/job: `0ef8a04e-22f7-4683-9511-3e9f84bb59b8`; PG Steward-only claim in active Slack thread `1798579035.037739`. The erroneous intermediate Global Driver claim was explicitly corrected/relinquished in that same message; this window did not perform Main, Notebook, Kaggle or provider work.
- Executor request/job/chat: `rkb-pg008-stage-timings-mayak-20261229-2051-02` / `839d1403-bde4-4ef5-ba8f-e1715cfecf13` / `6b341d53-a0bc-83eb-a29b-0e5390ce80a6`; model started `2026-12-29T20:51:43.877Z`. Executor claim `1798577531.539789`, CHANGE START `1798577533.224729`, CHANGE RESULT `1798578039.116789`; independent sponsor verification `1798578280.821219`.
- Accepted source: `chatgpt/rkb-pg-stage-timings-diagnostic-20261229` @ `596d58f2b24615d92410dfb686065bf58f48ce32`, exact base `09da12ccf41f67fffe9550505c9f4fe32f023d33`. Only `scripts/production/rkb_pg_search_cli.py` (blob `236dd52263ee7f2faa41af77bc7b4e9696f7ca3f`) and `tests/test_rkb_pg_search_cli.py` (blob `dbc57d1838538b8346dc7a5f5f52b9e06da59c95`) changed; production net +6 LOC, within +8 budget; fixture unchanged SHA-256 `e4abbd29288aa7f319b5b415bbd6e49748c3d0cbf376ee1334eadde97b110d23`.
- Reviewed behavior: one request-local dictionary is passed to the existing `fused_search(stage_timings=...)`; upstream exact pinned source stores `encode_ms`, `lexical_ms`, `dense_ms`, `hydrate_ms` in milliseconds; the CLI adds `stage_timings_ms` to success, unavailable/timeout and oversized-result responses. The distinguishing test checks the unchanged `timeout_seconds == 2.0`, populated success timings, partial timeout timings, separate per-request maps, and passage/source identity. No algorithm, timeout, protocol, state, retry, fallback, telemetry or DB changes.
- Required exact command later independently passed on the final HEAD: `pytest tests/test_rkb_pg_search_cli.py -q -p no:cacheprovider` — exit 0, 20 passed (1.40 s), operation `op_4d3a314328bf2c98e9c6fe04`. The initial identical command had 19 passed/1 environment failure due /tmp quota; a bounded /dev/shm run also passed. PR #10 description was updated to preserve the failure and record the later successful exact rerun.
- PR #10 readback: `https://github.com/onedayonemasterpiece/rkb-comment/pull/10`, head `596d58f2b24615d92410dfb686065bf58f48ce32`, base branch PR #6 `chatgpt/rkb-pg-cli-source-main-20261229` @ `09da12ccf41f67fffe9550505c9f4fe32f023d33`; exactly two changed files, state OPEN / DRAFT / UNMERGED, mergeable=true. GitHub combined status and pull_request workflow-runs query returned no status entries/runs; no CI success is claimed or required by this packet. No merge/deploy.
- **Sponsor disposition: accept RKB-PG-008 child as DONE** against its packet criteria (exact diff, budget, focused regression and required draft PR). This closes only the supporting-code child. It does not claim PG Lab Notebook integration, latest-Dataset live query acceptance, any Gemini/Gemma/OpenCode same-turn runtime result, or completion of the persistent product goal; `goal_done=false`.

## Previous one-shot dispatch — 2026-12-29T20:48Z — BLOCKED before delivery

- Exact request_id: `rkb-pg008-stage-timings-mayak-20261229-2047-01`.
- Launcher job_id: `c53ab53a-8224-4c09-9cae-0b17791f8404`; device `desktop` / Маяк; effort high.
- Launcher status sequence: initial `QUEUED`, then exact final `BLOCKED`; `execution=not_started`, `chat_id=null`, no model start, no task claim and no delivery. Exact error: `The «Размышление» control was not found after a 12-second recheck; task was not sent`. The Launcher page state showed the prompt still in the composer, no user/assistant messages, and no send operation. This proves pre-delivery failure; no project/workspace action occurred.
- The prompt assigns only the exact DevCoveer project selector `handoff:src_d411afe52b1c1caa2334b269` (exact base/HEAD `09da12ccf41f67fffe9550505c9f4fe32f023d33`) and two allowed source/test paths. It includes the Devserver simplicity skill and the packet's acceptance/safety boundary.
- This task-specific job is disjoint from Global Driver's RKB-OPS-001 executor, whose workspace is in the separate repository `codex-devcoveer-mcp`.
- Require exact SENT/model-start plus Slack `[TASK CLAIM RKB-PG-008]` and `[CHANGE START]` before IN_PROGRESS. PG Steward sponsor retains acceptance and task closeout.

## Corrected one-shot dispatch — 2026-12-29T20:51Z — DISPATCHED

- Exact new request_id: `rkb-pg008-stage-timings-mayak-20261229-2051-02`.
- Launcher job_id: `839d1403-bde4-4ef5-ba8f-e1715cfecf13`; device `desktop` / Маяк; effort was left unset (Launcher selected default `auto`).
- Exact latest Launcher readback: `SENT`; model_status `started` at `2026-12-29T20:51:43.877Z`; execution `started`; chat_id `6b341d53-a0bc-83eb-a29b-0e5390ce80a6`; chat_url `https://chatgpt.com/c/6b341d53-a0bc-83eb-a29b-0e5390ce80a6`. Model progress: preflight of canonical packet, simplicity skill and exact exclusive handoff. Slack `[TASK CLAIM RKB-PG-008]` and `[CHANGE START]` are not yet observed, so task remains DISPATCHED (not IN_PROGRESS). Reconcile only this exact job; do not retry/duplicate.
- Corrective change: omit explicit `effort=high` because the prior attempt proved the localized `Размышление` control was not found and the prompt was never sent. Task prompt, target, request-bound scope, safety limits and `device_id=desktop` are otherwise unchanged.
- Previous pre-delivery attempt `c53ab53a-8224-4c09-9cae-0b17791f8404` remains BLOCKED with chat=null and no project/workspace access. Older attempt IDs remain preserved above.
- This remains one task-specific executor; require exact model start and Slack `[TASK CLAIM RKB-PG-008]` + `[CHANGE START]` before IN_PROGRESS. Sponsor acceptance only after the actual diff/tests/PR.

## PRE-DELIVERY FAILURE / CORRECTED RETRY — 2026-12-29T20:50Z

- Preserve the failed attempt: request `rkb-pg008-stage-timings-mayak-20261229-2047-01`; job `c53ab53a-8224-4c09-9cae-0b17791f8404`; status `BLOCKED`; `chat_id=null`; execution `not_started`; Launcher explicitly confirms nothing was sent.
- Exact failure was the explicit `effort=high` UI interaction: Launcher could not find the localized `Размышление` control after its 12-second recheck, and left the full prompt in the composer. This is a delivery-control failure, not a task capability or workspace failure.
- Corrective change for the one permitted retry: leave `effort` unset so ChatGPT retains its current reasoning level and the Launcher does not need to interact with that missing control. Keep the mandatory `device_id=desktop`; use the same assigned exclusive Source Handoff selector and exact prompt scope. Do not retry the same request; a new one-shot uses a new unique request_id.
- The previous job caused no delivery, source/worktree reads or writes, tests, branch, commit or PR. Preserve its IDs; no duplicate is active.

**Disposition:** return READY after this proven pre-delivery failure and dispatch exactly one corrected one-shot in the same window. Require fresh exact model start and task-specific Slack claim/CHANGE START before IN_PROGRESS.

## LATEST SPONSOR UNBLOCK — 2026-12-29T20:45Z — fresh exact-base Source Handoff selector verified

**Disposition: READY — the exact PR #6 base now has a fresh, clean, task-exclusive project-addressable handoff.** The previous blocker was the removed/inaccessible handoff selector, not the source change or the two-file scope.

- Existing task and Problem Key are reused: `RKB-PG-008` / `pg.shared-cli-stage-timing-diagnostics`; no duplicate packet or new Problem Key.
- GitHub PR #6 remains OPEN / DRAFT / UNMERGED. Its current head and the pinned task base are both `09da12ccf41f67fffe9550505c9f4fe32f023d33`; the allowed source/test blob SHAs and original fixture remain those recorded below.
- New Source Handoff operation: `op_121c727201fdf4def71c0c89`; `handoffId=src_d411afe52b1c1caa2334b269`; returned selector `handoff:src_d411afe52b1c1caa2334b269`; `baseOnly=true`; empty patch SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`; `reused=false`. The old handoff with this ID was absent from the immediately preceding complete handoff inventory; this is a newly staged workspace, not a reuse of the deleted path.
- Exact selector readback at `2026-12-29T20:45:28.982723Z`: cwd `/home/dev/.local/share/openai-codex-mcp/handoffs/src_d411afe52b1c1caa2334b269/worktree`; detached HEAD `09da12ccf41f67fffe9550505c9f4fe32f023d33`; staged/unstaged/untracked all empty; `clean=true`; tracked workspace digest `b9e89531aed5b37f0122c93f10a426293155861dab464bff0985d8a22d90188c`.
- Exact project `AGENTS.md` was read in this handoff: SHA-256 `6563c47884aeb5b5e38d96b26fd17060a327b81dff550ece43f6c8dacf544604`. The live Direct Ops action schema exposes `stage_source_handoff` but not `workspace_key`; therefore this base-only handoff is assigned exclusively to this one PG-008 task/executor and must not be shared. Existing dirty handoffs `src_23b6d85cdb8ee335ede94d4d` (two FIOO files) and the other PG/FIOO candidates were left untouched.
- The separate RKB-OPS-001 executor is working in `onedayonemasterpiece/codex-devcoveer-mcp`, selector `handoff:src_2dace778bbd5595255cff65b`; it does not share this repository, base, paths or handoff. No overlap with Main kernel `154177798`, PG Lab kernel `155273942`, provider/client writes, Dataset or DB.
- No RKB-PG-008 source edits, branch/commit, tests or PR were made by the sponsor. Product scope, 2-second search deadline and the two allowed source paths remain unchanged.

**Next action:** launch one new, distinct Mayak/desktop executor using the task-specific packet and this exact selector. It alone may write the two allowed paths, run the focused tests and create the specified OPEN/DRAFT/UNMERGED PR. Require its exact model start and `[TASK CLAIM RKB-PG-008]` before the lifecycle becomes IN_PROGRESS. Do not retry the old request or use the deleted/dirty workspaces.

## PRIOR SPONSOR DISPOSITION — 2026-12-29T16:54Z — exact existing handoff is not writable through an exposed safe selector

**Disposition: BLOCKED before source edits.** This supersedes the earlier DISPATCHED state for this attempt; the executor reached a terminal blocked result after delivery and did not change the source tree.

- Exact one-shot request `rkb-pg008-stage-timings-sponsor-window-185737e1-20261229T1636Z`, Launcher job `ae6a67e5-58c4-4396-a97a-a5f21bcdd469`, chat `6b33e550-7c64-83eb-863c-6cc62d8287f2`. Status: SENT; model started `2026-12-29T16:52:49.902Z`; terminal `model_status=blocked` at `2026-12-29T16:54:39.295Z`. Task claim Slack `1798563267.929639`; CHANGE START `1798563269.789149`; CHANGE RESULT BLOCKED `1798563271.865419`.
- Preflight re-read the required existing source handoff `src_d411afe52b1c1caa2334b269`: inactive, process scan complete, clean, `changedFiles=[]`; exact HEAD `09da12ccf41f67fffe9550505c9f4fe32f023d33`; all 33 tracked files match the required PR #6 base. Exact CLI/test/fixture blobs remain `6b3d8db338f70c4cfd0751d0ca2b935998d036ed`, `2d491101098b1cc2ca8659d66ec6b375b1edf298`, `8bf3b2c4290ee2d5ea81b5e9fda306a1e858bf73`; fixture SHA-256 `e4abbd29288aa7f319b5b415bbd6e49748c3d0cbf376ee1334eadde97b110d23`.
- The exact handoff ID does not resolve as a project in `find_projects` (`not_found`). The exposed writable project operations resolve to `/home/dev/projects/rkb-comment` and take project-root-relative paths; `worktree_compare` is read-only. The executor did not edit the root checkout, create/adopt another workspace, or mutate any other handoff.
- The apparent `worktree_reconcile` alternative is not a source-handoff writer. DevCoveer implementation `runtime/direct_ops2_worktrees.py` at blob `5affddc36bbb323c647da4b0590cb9515a349e0b`, `reconcile_worktree` lines 199–265, requires a separate full-capture receipt bound to an external detached runtime worktree and its unchanged captured overlay; it creates a guarded release commit and resets that runtime worktree. It does not expose write access to this source handoff. The source is not given as a full-capture runtime receipt.
- `managed_worktree(adopt)` is also not a valid substitute: DevCoveer docs `docs/managed-native-worktrees.md` blob `b7cc4e474291f266cc5eeb1e6067055a556139cf` require an exact native Codex thread UUID, the same durable `work_id`, and an approved Git-registered managed worktree. The Launcher chat ID is not a native Codex task reference, and the required existing source handoff is not such a managed-worktree receipt. Do not adopt it by guessing or use a new worktree to evade the specified scope.
- Result: zero changed files; no branch or commit; focused pytest not run; no PR. The previous unresolved `op_baf8652be4ebd667a67d49b1` was not replayed. Existing source handoff and all unrelated dirty PG/FIOO/Main workspaces remain untouched.
- **Next action / exact capability needed:** DevCoveer Direct Ops/tool owner must expose a first-class writable/test selector bound to this exact existing `src_d411afe52b1c1caa2334b269` handoff (same HEAD and two allowed paths), without moving, copying, recreating or replacing the workspace. Once this exact capability exists, the sponsor can re-open this same Problem Key and dispatch a fresh one-shot. Do not retry, self-execute, write the shared root, or create a substitute handoff before then.

## Product result

For each request, the existing provider-neutral RKB CLI exposes the upstream fused-search stage measurements that were already collected by `fused_search`. Both successful results and timeout/unavailable results must carry the partial timing map so the PG Steward can tell which stage exhausted the existing deadline. This is diagnostic metadata on the same JSONL response; it is not a second retrieval path or a telemetry store.

## Who notices, observed failure, and root component

- **Who notices / how often:** the PG Steward reading each response during the live three-query Kaggle PG acceptance run; the information is required on every request that succeeds or times out.
- **Observed defect:** on the exact PG Lab v22 run, the source-scoped Russian query returned 3 actual passages in 866.9 ms, while the unfiltered German and English requests returned `TimeoutError` at the 2-second limit. The current CLI error result includes `error_type` and reason but no per-stage timing data.
- **Root component:** the pinned upstream already exposes a `stage_timings` dictionary, but `scripts/production/rkb_pg_search_cli.py` does not pass one to `fused_search` and does not preserve the dictionary in its JSONL success/error results.
- **Exact upstream API:** `regional-knowledge-base@016bbfba7afe01b2767ca1416e902951b0a287c5`, source blob `bbb6b2ed5154836e51de86fa47c6fc5e5d88991a`. `fused_search(..., stage_timings: dict[str, float] | None = None)` writes existing keys `encode_ms`, `lexical_ms`, `dense_ms`, `hydrate_ms`. The same pinned `_search()` rejects any `timeout_seconds > 2` with `ValueError("deadline must be within 2 seconds")` before transaction/search work. Therefore increasing the CLI value to 10 seconds is invalid; PR #9 is expressly not accepted.

## Exact scope and source baseline

- Repository: `onedayonemasterpiece/rkb-comment`.
- Branch to create from exact PR #6 head: `chatgpt/rkb-pg-cli-source-main-20261229` @ `09da12ccf41f67fffe9550505c9f4fe32f023d33`.
- New branch: `chatgpt/rkb-pg-stage-timings-diagnostic-20261229`.
- Allowed write paths only:
  1. `scripts/production/rkb_pg_search_cli.py`, base blob `6b3d8db338f70c4cfd0751d0ca2b935998d036ed`.
  2. `tests/test_rkb_pg_search_cli.py`, base blob `2d491101098b1cc2ca8659d66ec6b375b1edf298`.
- The prior PR #9 branch `chatgpt/rkb-pg-unfiltered-search-deadline-20261229` at `5e52f2963f0138975367563ea15007d14e5c2cca` is a rejected, terminal candidate. Do not edit, rebase, merge, or copy it. Use the exact PR #6 source baseline.

## Minimal implementation target

- Create one per-request timing dictionary and pass it to the existing `search_impl(..., timeout_seconds=2.0, stage_timings=...)` call. Keep the 2-second deadline unchanged.
- Surface the same dictionary as an additive `stage_timings_ms` field in both the success serialization and the `unavailable` error response produced by the existing per-request exception handler. If a timeout occurs partway through search, retain only the keys the upstream implementation actually populated; do not fabricate missing stage values or reclassify the timeout as success.
- Keep the existing per-request lifetime: no module-global timing state, no cross-request accumulation, no persistent telemetry. Preserve all query parsing, filters, source IDs, top_k=3, candidate_budget=100, SQL, retrieval logic, result/error status, evidence fields and the shared JSONL process contract.
- The upstream contract itself already handles the global deadline; no wider timeout, retry, polling loop, parallel call, fallback mode or new deadline is permitted.

## Devserver simplicity

Read and apply [devserver-simplicity](https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md) before edits and in the PR description.

| added element | concrete failure it handles (observed) | existing mechanism checked and why it is not enough | kept / deleted |
|---|---|---|---|
| Per-request `stage_timings` pass-through and additive result field | Live German/English calls timed out; current CLI returns no stage breakdown | Upstream `fused_search` already records the four timings, but the CLI never asks for or serializes them | keep; no new storage |
| One focused success + timeout test | Existing fake test only verifies search arguments and cannot verify timings in error output | No existing CLI test exercises partial timing propagation through both response paths | keep; one distinguishing regression |

Target net production change: no more than 8 added lines, no algorithm changes; tests only as needed for the single distinguishing test. Report net additions/deletions and what was deliberately not added.

## Focused regression and acceptance

- Command: `pytest tests/test_rkb_pg_search_cli.py -q -p no:cacheprovider` in a clean full checkout at the exact final branch HEAD. Record exact repo HEAD, base, Python executable/version, pytest version, exit code and pass/fail/skip counts.
- The distinguishing test must prove:
  - the CLI keeps `timeout_seconds == 2.0`;
  - the existing `stage_timings` dict is passed to the injected search function;
  - a successful fake search exposes populated timings on the normal result;
  - a fake `TimeoutError` after populating a subset exposes the subset in the `unavailable` response, with `evidence=[]` and `error_type=TimeoutError`.
- The test must use the exact branch CLI/test source and the actual repository fixture bytes, not a copied/hand-reconstructed fixture. Run with the pinned upstream contract (or an exact contract check copied from its pinned source) to prove no value above 2 is passed. The previous PR #9 harness did not meet this.
- Open a new draft PR targeting PR #6 branch `chatgpt/rkb-pg-cli-source-main-20261229`; leave OPEN / DRAFT / UNMERGED. Do not merge or modify PR #6/#8/#9.
- Executor acceptance is the exact two-file diff and focused test only. PG Steward sponsor owns later Notebook integration and runtime proof; the task is not complete until sponsor accepts it.

## Explicit non-goals / safety

- No PostgreSQL/BGE or Dataset blob on DevCoveer; no Kaggle push/run from this executor; no DB/Dataset/VK mutation.
- No credentials/provider/controller/OAuth/ACL changes; no model-key or inference route changes.
- No timeout widening, SQL/search algorithm/filter/candidate change, retry, cache, queue, flag, mode, fallback, telemetry store, global state, or parallel retrieval path.
- No edit to PR #9; no merge/deployment. The primary PG Notebook remains sponsor-owned and is not in this executor's write scope.

## Dispatch and sponsor

- Created READY on default branch `main` by recurring window `cb56c615-2c6b-4b30-a878-194d03832433`; it must receive exactly one task-specific `chatgpt_start` in this same window.
- Sponsor will reconcile the exact one-shot and only transition READY → DISPATCHED after delivery; IN_PROGRESS requires a task-specific Slack claim after model start.


## Dispatch record — 2026-12-29T15:20Z — DISPATCHED

- Exact one-shot request: `rkb-pg008-stage-timings-mayak-20261229-1630-01`.
- Launcher job: `d7ed70a2-a3b4-429e-9f32-f30ffba5373b`; delivery status `SENT`; delivered `2026-12-29T15:20:08.611Z`; model started `2026-12-29T15:20:21.093Z`.
- Exact chat: `6b33cfa2-29b8-83eb-9c83-289fe2b2ea05`, https://chatgpt.com/c/6b33cfa2-29b8-83eb-9c83-289fe2b2ea05; device Маяк/desktop.
- At canonical Slack thread read through `1798557616.150579`, no `[TASK CLAIM RKB-PG-008]` or `[CHANGE START — RKB-PG-008]` has yet been observed. Therefore task lifecycle is DISPATCHED, not IN_PROGRESS. The next sponsor/window must reconcile this exact job and wait for its exact Slack claim before accepting source edits. Do not duplicate this one-shot.
- Creator/sponsor window `cb56c615-2c6b-4b30-a878-194d03832433` relinquished Global Driver and PG Steward at Slack `1798557616.150579`. Current PG Steward claim visible after the prior holder's five-minute expiry is window `c7a8b35a-3534-41ab-af3d-7b54ceed7d89` at Slack `1798557561.958749`; the later window `64dc8dcc-3252-4ff1-9b8d-e66878682af2` also posted a later PG START at `1798557578.225469`, and must follow first-live-claim (contributor/reviewer only while c7a8 remains live). Global Driver was relinquished with no successor and remains independently free unless a newer claim appears.


## Sponsor reconciliation — 2026-12-29T15:27Z

**Disposition: BLOCKED after exact executor preflight; no implementation accepted.**

The first task-specific one-shot was request `rkb-pg008-stage-timings-mayak-20261229-1630-01`, Launcher job `d7ed70a2-a3b4-429e-9f32-f30ffba5373b`, chat `6b33cfa2-29b8-83eb-9c83-289fe2b2ea05`. The executor posted [TASK CLAIM] Slack `1798557861.412569`, [CHANGE START] `1798557871.574919`, and [CHANGE RESULT — BLOCKED] `1798557907.765319`. Its exact-base detached handoff `src_23b6d85cdb8ee335ede94d4d` was at the correct commit but had two unrelated local-only modifications: `scripts/production/rkb_googleai_rkb_cli_tool_turn.py` and `tests/test_rkb_googleai_rkb_cli_tool_turn.py`. The shared root checkout belongs to another workstream and remains untouched. The actual repository fixture existed in the dirty handoff (blob `8bf3b2c4290ee2d5ea81b5e9fda306a1e858bf73`, SHA-256 `e4abbd29288aa7f319b5b415bbd6e49748c3d0cbf376ee1334eadde97b110d23`, 11,075 bytes). No source path was changed; no new branch, commit, test result or PR exists.

A second delivery was inadvertently started by the sponsor while the first job was still in the Launcher queue: request `rkb-pg008-stage-timings-mayak-20261229-1520-01`, job `99082f9a-603b-40e9-bdbd-e723fe016383`, chat `6b33d0f2-b9bc-83eb-8cf9-8e953a2f3651`. Its model started at `2026-12-29T15:25:55.492Z`; it is not the canonical task attempt and was explicitly withdrawn in Slack `1798558150.715699`. Launcher rejected a continuation/stop action because this second chat is still started/unconfirmed. It has not posted a task claim as of this reconciliation. Treat its no-write stop acknowledgement as UNKNOWN until independently observed; do not assign it the task or allow source changes.

**Next action:** sponsor must produce a genuinely clean isolated full checkout at exact base `09da12ccf41f67fffe9550505c9f4fe32f023d33`, preserving the real repository fixture and both existing dirty workspaces. Reconcile this clean handoff before returning the task to READY and dispatching a single successor. Do not copy the PR #9 10-second candidate, widen the 2s limit, self-execute, modify the Notebook, or run Kaggle/PG/Dataset/provider/VK operations from this task.


## Sponsor unblock — 2026-12-29T16:36Z — READY

**Disposition: READY — the exact clean base workspace now exists and was verified read-only.** The previous executor's blocker was specifically the absence of an eligible clean full checkout at the exact base. It is removed by reusing the already existing isolated source handoff; no new workspace/handoff operation was created.

- Existing handoff: `src_d411afe52b1c1caa2334b269`, path `/home/dev/.local/share/openai-codex-mcp/handoffs/src_d411afe52b1c1caa2334b269/worktree`. Source-handoff inventory observed 2026-12-29T16:31:41Z: `workspaceExists=true`, `active=false`, `processScanComplete=true`, `clean=true`, `changedFiles=[]`, `currentChangeCount=0`, `cleanupSafe=true`.
- Exact base: HEAD `09da12ccf41f67fffe9550505c9f4fe32f023d33`. Independent worktree compare found all 33 tracked paths `same_as_target`; only the two allowed source paths and original fixture were revalidated:
  - CLI `scripts/production/rkb_pg_search_cli.py`: blob `6b3d8db338f70c4cfd0751d0ca2b935998d036ed`.
  - Test `tests/test_rkb_pg_search_cli.py`: blob `2d491101098b1cc2ca8659d66ec6b375b1edf298`.
  - Actual repo fixture `tests/fixtures/rkb_search_model_cases.json`: blob `8bf3b2c4290ee2d5ea81b5e9fda306a1e858bf73`, SHA-256 `e4abbd29288aa7f319b5b415bbd6e49748c3d0cbf376ee1334eadde97b110d23`, 11,075 bytes.
- The previously dirty `src_23b6d85cdb8ee335ede94d4d` (two unrelated FIOO files), `src_b380...`, `src_6172...`, `src_ee2...` (PR #9 10-second candidate) and `src_402...` (two Gemini files) remain untouched. The shared root checkout remains on its Main-004 branch with all untracked evidence preserved.
- Historical handoff operation `op_baf8652be4ebd667a67d49b1` still reports `outcome_unknown/SourceHandoffError`; it was not replayed. That uncertainty is scoped to the old operation: the exact clean handoff needed for this task exists, is inactive and was inspected directly. No equivalent new handoff/workspace side effect is needed.
- First executor attempt `d7ed70a2-a3b4-429e-9f32-f30ffba5373b` ended with [CHANGE RESULT — BLOCKED] at Slack `1798557907.765319`, no source edits/branch/commit/test/PR. The accidental withdrawn delivery `99082f9a-603b-40e9-bdbd-e723fe016383` / chat `6b33d0f2-b9bc-83eb-8cf9-8e953a2f3651` still has no TASK CLAIM or CHANGE START; it remains UNKNOWN and is not counted as an implementation attempt.
- No task-specific writer is active on either allowed PG-008 file. Current PG Steward sponsor claim is this window, Slack `1798561742.830399`. Executor gets only the two allowed paths in the already verified clean exact-base handoff. No Notebook/Kaggle/PG/DB/Dataset/provider/controller/VK side effect.
- READY is a lifecycle transition only. The new one-shot executor must post its task-specific claim and CHANGE START before source edits. Preserve the exact timeout `2.0`, expose only the existing upstream stage timing map, and follow the packet's focused test and open/draft/unmerged PR acceptance.


## One-shot dispatch — 2026-12-29T16:40Z — DISPATCHED

- Exact request_id: `rkb-pg008-stage-timings-sponsor-window-185737e1-20261229T1636Z`.
- Launcher job: `ae6a67e5-58c4-4396-a97a-a5f21bcdd469`; device Маяк/`desktop`; effort high.
- Initial/current status at registry transition: `QUEUED`, `execution=not_started`, `chat_id=null`; no delivery or model start is claimed yet. The exact job will be reconciled; do not create a duplicate. After SENT/model start, require the task-specific Slack `[TASK CLAIM RKB-PG-008]` before IN_PROGRESS.
- The executor prompt names only the two allowed source paths, exact base/blobs/fixture, existing clean handoff `src_d411afe52b1c1caa2334b269`, required focused test, and OPEN/DRAFT/UNMERGED PR. It explicitly forbids PG-001 Notebook/kernel, Kaggle, DB/Dataset, provider/controller, credential, VK, merge or deployment actions.
- Sponsor retains PG Steward accountability and final integration/acceptance. This one-shot is not role ownership and does not complete the task.
