# RKB-PG-007 — Increase the shared CLI fused-search deadline for unfiltered queries

**Task ID:** `RKB-PG-007`  
**Problem Key:** `pg.shared-cli.unfiltered-search-deadline`  
**Parent:** `RKB-PG-001` (`pg.stagec.latest-mounted-dataset`)  
**Task type:** `SUPPORTING_CODE`  
**Priority:** P0 (the live Dataset-backed CLI currently fails two of three ordinary searches)  
**Status:** SUPERSEDED  
**Role sponsor:** PG Steward (current recurring-goal window)  
**Canonical task source:** `onedayonemasterpiece/rkb-comment`, default branch `main`.



## Current executor claim — 2026-12-29T15:06Z — IN_PROGRESS

- Exact one-shot request: `rkb-pg007-fused-search-timeout-mayak-20261229-1628-01`; Launcher job `d70dc705-14a3-40f7-84e4-b37a1bf5b4f4`; chat `6b33cc13-efb0-83eb-ae5c-2b42564ef7c0`; device Маяк/desktop.
- Launcher read: `SENT`, `model_status=started`, `model_started_at=2026-12-29T15:05:06.034Z`; task-specific Slack `[TASK CLAIM RKB-PG-007]` at `1798556756.503049` and `[CHANGE START — RKB-PG-007]` at `1798556768.437709`.
- This satisfies the exact transition condition from DISPATCHED to IN_PROGRESS. Executor owns only the two paths already defined above. PG Steward sponsor remains `cb56c615-2c6b-4b30-a878-194d03832433`; sponsor observes this exact job and accepts source/test/PR evidence before returning to Kaggle.
- No retry or duplicate dispatch. No Notebook/Kaggle/DB/provider/credential/VK/ACL/merge/deployment scope is transferred to this executor.

## Product outcome and observed defect

Make a normal, unfiltered shared RKB CLI query complete through the existing PostgreSQL search path, so the PG-001 sponsor can repeat the same current-Dataset Russian/German/English searches and receive actual passages/source IDs/page locators rather than `TimeoutError`.

The exact current Kaggle run for `zigomaro/rkb-pg-opencode-lab`, kernel `155273942`, successfully opened attached Dataset `zigomaro/rkb-pg-checkpoints` in Kaggle compute and used the pinned shared CLI. It completed with process exit 0 and three response records:
- Russian query with a source filter: 3 real passages from Karl Faber, source/document `3b415103-a921-4008-b5d6-b0d418b06588`; passage IDs `c44b4edc-c544-5fe9-9d42-ad578af43485`, `99720685-b3e5-5e5a-b5cc-4d2a3cf34bc6`, `5b688153-dc90-56ab-8a18-281d7b911622`.
- Unfiltered German query: `TimeoutError`.
- Unfiltered English query: `TimeoutError`.

Exact evidence:
- Notebook SHA256: `b8b480bfca5c013c498a4a0354a6f23861ab57498035054391ba9ca2a715cf25`.
- Official Kaggle push: exit 0, provider said version 22; same kernel reached `KernelWorkerStatus.COMPLETE`.
- Search receipt SHA256: `3705babd9f232e1a7e8741efd8ee520e835d446ed0e3f5405d4caa5ce2cd1835`.
- Response JSONL SHA256: `71dc85df4025e88c2d0e7557b0c00e8b375952cf963f124a1634feece3d80cfd`.
- CLI source: `scripts/production/rkb_pg_search_cli.py`, exact commit `9c8c9a4f1dcce21875135d67cdfe8fe6883e375b`, blob `6b3d8db338f70c4cfd0751d0ca2b935998d036ed`.

## Root cause and hypothesis

In `search_request()`, the CLI hardcodes `timeout_seconds=2.0` when calling the existing `regional_knowledge.kaggle_search.fused_search`. The pinned upstream implementation `regional-knowledge-base@016bbfba7afe01b2767ca1416e902951b0a287c5` uses that value as an absolute deadline over encoder execution, lexical candidates, dense candidates and hydration. This is not a PostgreSQL connection/startup error.

**Hypothesis:** a fixed `timeout_seconds=10.0` passed through the same existing `fused_search` call gives unfiltered queries enough time while preserving the existing retrieval algorithm and bounded candidate budget.

**Strongest counterargument:** unfiltered candidate retrieval on this Dataset may still exceed ten seconds; the source-scoped request's 866.9 ms is not a valid proxy for unfiltered search latency.

**Cheapest distinguishing test:** an existing `search_request` unit test injects a fake `search_impl` and captures kwargs. Extend it to assert `timeout_seconds == 10.0`, while retaining `top_k=3`, `candidate_budget=100`, source filters and result serialization. Then the sponsor will rerun the same three queries on the latest Dataset in Kaggle.

## Exact implementation scope

Target repository: `onedayonemasterpiece/rkb-comment`.  
Base: exact PR #6 branch head `09da12ccf41f67fffe9550505c9f4fe32f023d33`, branch `chatgpt/rkb-pg-cli-source-main-20261229`.  
New branch: `chatgpt/rkb-pg-unfiltered-search-deadline-20261229`.  
Existing PR #6 remains its parent; create a new PR targeting the PR #6 branch, not main.

Only these two paths may change:
1. `scripts/production/rkb_pg_search_cli.py` — change only the existing `timeout_seconds=2.0` argument to `timeout_seconds=10.0`. Do not modify the search algorithm, SQL, query filters, encoder, top_k, candidate budget or output shape.
2. `tests/test_rkb_pg_search_cli.py` — add an assertion to an existing injected-`search_impl` test that the fixed timeout is forwarded as 10.0. Preserve all existing assertions. No new runtime mode or production abstraction.

Exact starting blobs:
- CLI: `6b3d8db338f70c4cfd0751d0ca2b935998d036ed`.
- Test: `2d491101098b1cc2ca8659d66ec6b375b1edf298`.

Use an exact-SHA GitHub branch and sequential Contents API writes, refreshing the content SHA after each file update. Do not use the dirty local project checkout or any existing task worktree. Do not change PR #6, #7 or #8. PR for this task must remain OPEN / DRAFT / UNMERGED; no merge or deployment.

## Required execution

1. Before source mutation, read and obey `https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md`.
2. Post `[CHANGE START — RKB-PG-007]` in canonical Slack thread `C0C8RT9JB2P` / root `1798468236.395289`, including exact branch/base, the observed timeout symptom, the two allowed paths, the single-call hypothesis and focused test.
3. Create the new branch from exact base SHA above, verify its head and only then edit files sequentially. Keep the diff minimal.
4. Run on the exact new branch HEAD in an isolated test checkout/environment: `pytest tests/test_rkb_pg_search_cli.py -q -p no:cacheprovider`. Record interpreter, exact HEAD, command, exit code and passed/failed/skipped counts. The current base test receipt is 19 passed in 1.74s at PR #6 accepted source head; no Kaggle/PostgreSQL/BGE is needed for this isolated contract test.
5. Open one draft PR targeting `chatgpt/rkb-pg-cli-source-main-20261229`. Do not modify PR #6 or dependent PR #8. Record PR/head and exact path diff. Do not merge.
6. Post `[CHANGE RESULT — RKB-PG-007]` with commit/head, exact changed paths and net lines, test receipt, PR state and unresolved live-runtime UNKNOWNs.

## Safety and explicit non-goals

- No local PostgreSQL/BGE, no Dataset blob download, no Kaggle push/run, no DB/Dataset write, no credentials/controller/provider calls, no VK writes, no OAuth/ACL changes.
- No retries, retry loops, caches, new flags, new modes, queues, gates, telemetry stores or parallel retrieval engines. Preserve `fused_search` as the single algorithm.
- No Notebook or metadata write in this supporting-code task; PG Steward sponsor owns the primary Notebook and will update its pinned CLI source and correct the batch receipt separately after this task is accepted.
- Do not claim live retrieval acceptance from the unit test or PR alone. Parent `RKB-PG-001` remains IN_PROGRESS until multiple real same-run latest-Dataset searches return passages/source IDs/locators/provenance.
- Report the net production-line delta; target is one production-line replacement plus the smallest necessary test assertion.

## Acceptance

- Exact new branch/PR contains only the two allowed paths and is based on the exact PR #6 head.
- CLI uses the fixed 10-second budget only on the existing `fused_search` call; all current query, filter, candidate and serialization behavior is unchanged.
- Exact focused CLI test exits 0 with counts and logs; exact tested HEAD equals PR head.
- PR remains OPEN / DRAFT / UNMERGED.
- No external runtime/database/provider side effect.
- PG Steward sponsor reads back exact source/test blobs, diff and test evidence before marking this supporting task DONE.


## Dispatch record — 2026-12-29T15:05Z

- Canonical READY packet and index row were committed to default `main` before dispatch. Packet add commit: `16aedef98993b9c0ada96d0a372b3aa134dac8e3`; canonical index update commit: `18944126d21c2f9d35e835ae77dbe7823915ace1`; latest main HEAD at dispatch readback: `af8eccb79ec11f6437acde90edd14f4ab803e4f4`.
- One-shot `request_id`: `rkb-pg007-fused-search-timeout-mayak-20261229-1628-01`.
- Launcher `job_id`: `d70dc705-14a3-40f7-84e4-b37a1bf5b4f4`.
- Device: Маяк / desktop.
- Exact status: SENT; `model_started_at=2026-12-29T15:05:06.034Z`; chat `6b33cc13-efb0-83eb-ae5c-2b42564ef7c0`; URL: https://chatgpt.com/c/6b33cc13-efb0-83eb-ae5c-2b42564ef7c0.
- Current task lifecycle: DISPATCHED, not IN_PROGRESS. A task-specific `[TASK CLAIM RKB-PG-007]` in the canonical Slack thread has not yet been observed. Keep the status DISPATCHED until that exact claim appears; do not infer liveness from model_status or Launcher delivery.
- The current PG Steward role sponsor is the later valid holder in window `cb56c615-2c6b-4b30-a878-194d03832433`, role takeover Slack `1798556101.286469`; the dispatching window `b8e869d9-0715-40fa-8a54-57181b2dea49` handed off its sponsor accountability at Slack `1798556705.641559`.
- One-shot must not be duplicated. Sponsor reconciles this exact job and only takes over after evidence-based stale/failed delivery conditions.


## Sponsor disposition — 2026-12-29T15:17Z — candidate rejected; superseded by RKB-PG-008

- Exact child job `d70dc705-14a3-40f7-84e4-b37a1bf5b4f4` reached terminal `model_status=blocked` at `2026-12-29T15:12:08.641Z`. Its CHANGE RESULT is Slack `1798557118.329859`; PR #9 is `OPEN / DRAFT / UNMERGED`, branch head `5e52f2963f0138975367563ea15007d14e5c2cca`. The branch changes exactly the two scoped files: production `timeout_seconds=2.0 → 10.0`, test asserts 10.0. The isolated test was 19 passed but used a non-identical fixture; it is not an exact full-checkout receipt.
- **Deterministic counterexample:** pinned upstream `regional-knowledge-base@016bbfba7afe01b2767ca1416e902951b0a287c5`, blob `bbb6b2ed5154836e51de86fa47c6fc5e5d88991a`, `_search()` validates `timeout_seconds` and raises `ValueError("deadline must be within 2 seconds")` for any value above 2, before entering the transaction/search path. This makes the PR #9 value fail all queries, including the previously successful source-scoped request. Its fake `search_impl` test cannot detect the upstream contract. The task hypothesis “widen to 10 seconds” is therefore rejected and this task is **SUPERSEDED**, not accepted.
- Sponsor posted a non-acceptance comment on PR #9 (GitHub issue comment ID `8190139288`); the PR stays open/draft/unmerged and must not be copied into the PG Lab Notebook. We could not submit REQUEST_CHANGES review because the authenticated account owns the PR; the top-level comment records the rejection.
- The exact upstream function already supports optional `stage_timings: dict[str, float] | None` and writes `encode_ms`, `lexical_ms`, `dense_ms`, `hydrate_ms`. The shared CLI does not pass or expose this existing dictionary. A distinct Problem Key and linked diagnostic task, `RKB-PG-008 / pg.shared-cli-stage-timing-diagnostics`, is registered to expose these timings for success and timeout responses while retaining `timeout_seconds=2.0`. It must not add retries, widen the deadline, change retrieval, or add a new telemetry store.
- Parent PG-001 remains IN_PROGRESS with real Kaggle evidence 1/3 queries successful; it is not accepted. 
