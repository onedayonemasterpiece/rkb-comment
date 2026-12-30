# RKB-MAIN-007 — isolate a failed post-triage inference from the Main cycle

**Task ID:** RKB-MAIN-007
**Problem Key:** `main.post-triage.provider-auth-error-isolation`
**Task type:** NOTEBOOK_CODE
**Priority:** P0 — one unavailable post decision currently terminates the entire Main monitor cycle before resumable progress/checkpoint output.
**Status:** IN_PROGRESS — the isolated child attempt is confirmed delivered/model-started and has posted its task-specific claim and `[CHANGE START]`. Launcher job `d982517e-737b-431c-9529-47ec4f1e3f14`; chat `6b3557cd-7da4-83eb-a8f8-a14322b64e02`; request/workspace key `rkb-main007-post-triage-error-20261230-1906z-01`; exclusive Source Handoff `src_943a9c14dfbc3fe08efdbc63` at base `b9551f7c829ff959d8db9f95f0cab7da88450ebe`. Read-only `/41` source and metadata pins are recorded in the registry and active Slack thread. At the latest thread read (2026-12-30 21:21:48 EET), the child still owned the Notebook candidate and focused regression; no source-edit/test receipt had been posted. Global Driver sponsor retains candidate review, integration, and all Main runtime/acceptance. Do not duplicate the child, enter its handoff, or repeat `/41`.
**Role sponsor:** Global Driver (Main Notebook integration, run ownership and acceptance).
**Canonical repository:** `onedayonemasterpiece/rkb-comment`, default branch `main`.

## Owner-relevant result

Keep the existing Main monitor/crawler cycle progressing when one post-level OpenCode decision is unavailable. The affected post must remain uncertain and visible as a conservative `review` in the existing post audit contract; it must not be included or excluded by default. The other posts/sources and normal checkpoint path must continue.

## Exact production evidence

- Main kernel: `154177798`, slug `zigomaro/rkb-vk-comments-monitor`.
- Exact latest changed operation: version `/41`, official DevCoveer Kaggle CLI status read, profile `zigomaro`, project `rkb-comment`, exit 0, `timed_out=false`; terminal output `KernelWorkerStatus.ERROR`. Do not repeat, cancel or re-push `/41`.
- Pushed Notebook pin: `rkb-vk-comments-monitor.ipynb`, 413,173 bytes, SHA-256 `eaed5dd1a888400b0d528c29bcfdee874d7f0bdde87924cb4d4194c7bf48d62e`. Metadata SHA-256 `de298aec2a8ab3e1704556b12306fcc6c50aa87f8a6a0e66fd5a095f42a0a8ed`.
- Same-run log: `.rkb-main006-output-41/rkb-vk-comments-monitor.log`, 29,355 bytes, SHA-256 `253e4681682692a3d32f3b5aa577a47c9224941e3f8589a83a26ae48458ff108`.
- Exact Papermill failure: `In [6]` at elapsed `692.99s`, call chain `run_preview_cycle → collect_wall → triage_post → run_opencode_post_triage → _run_opencode_json`, processing post ID `362951`. `_run_opencode_json` raised `RuntimeError` after OpenCode v2.7.0 / `opencode/big-pickle` returned HTTP 403 `provider.auth / RegionError` (`This model is not available in your country`). The exception escaped `triage_post` and Papermill terminated the Notebook.
- The current notebook has the separate `run_opencode_source_triage` provider-error guard from RKB-MAIN-006. The observed traceback is in `run_opencode_post_triage`; this is a distinct call site and the source-level guard does not catch it.
- Same-run PostgreSQL prerequisite succeeded: latest Dataset `zigomaro/rkb-pg-checkpoints` attached (9,315,246,080-byte blob); PostgreSQL 17.11, socket-only/TCP disabled, `default_transaction_read_only=true`; read-only SQL inventory exit 0 / 83 rows; `database_mutations=0`, `dataset_mutations=0`. `pg_direct_open_receipt.json` is 5,120 bytes, SHA-256 `e8d6a699793b3592e8a43c0b7b9a5ef8edb016885478ae126836aff3cb391764`.
- The extracted `/41` output inventory contains the run log, PG receipt, CLI source and model inventory. No completed inner cycle, monitor/backlog deltas, SQLite/checkpoint acceptance or `rkb.local-search-result` / real passage-source-page provenance was emitted. Exact SQLite/checkpoint output remains UNKNOWN; do not bypass protected-path restrictions.
- RKB-MAIN-005 is `NO_CHANGE` only for the earlier `/37` post-level `provider_free_limit` records (8 logical errors, 9 physical rejects among 48 calls); it did not test or accept this fresh `provider.auth` 403/RegionError case. RKB-MAIN-006's tested source callback guard also does not cover this post callback.

## Root cause and falsifiable hypothesis

- **Who notices / how often:** the operator and downstream consumers of the Main monitor/crawler notice on any cycle in which one wall post's model inference is rejected; the cycle then ends before remaining post/source work and resumable output can be confirmed.
- **Exact observed behavior:** one post-level provider 403 at post `362951` escaped the per-post callback and terminated Papermill `In [6]`.
- **Root component:** the post callback path `triage_post → run_opencode_post_triage → _run_opencode_json` has no matching narrow local mapping for the recognized provider-unavailability failure. Do not treat the source-level handler from MAIN-006 as proof that the post callback is guarded.
- **Strongest counterargument:** the post triage contract may intentionally surface some runtime errors, and a broad catch could hide malformed output, schema/programming defects or local runtime errors. Preserve those existing failures.
- **Cheapest distinguishing test:** invoke the exact existing post-inference boundary under a synthetic 403 `provider.auth / RegionError`; assert one attempt, conservative `review` with existing audit fields and fixed non-secret reason/model ID, no raw error body, and that a following post is still processed. Assert unrelated `RuntimeError` still propagates and success remains unchanged.

## Required implementation and acceptance

1. Use a fresh isolated Source Handoff based on the exact current canonical `main` SHA and this task's unique request/workspace key. Never reuse the MAIN-006 handoff or touch the protected shared checkout.
2. Before editing, re-read the exact current Kaggle Main `/41` Notebook source and metadata into this task's handoff through the official DevCoveer Kaggle CLI (`project=rkb-comment`, profile `zigomaro`, explicit `-p` destination). The `kaggle_cli.project` value must be the canonical ID `rkb-comment`, never `handoff:<id>`; the latter is only for local `project_probe`/`project_action` operations. Pass the absolute path of this task's exact handoff `worktree` through `-p` / `--path`. Pin their bytes/SHA and verify that the source call path is still the one in the traceback. Do not pull Dataset, DB or runtime-output files.
3. Read the current `AGENTS.md` and the Devserver simplicity skill before changes. Verify the current post callback return shape, post audit schema, model-attempt ledger, and the existing narrow MAIN-006 RegionError recognition/mapping before selecting the smallest edit.
4. Catch only the recognized provider-unavailability 403 / RegionError at the post-level model-decision boundary. Reuse the existing safe predicate/reason/model-ID convention where the current contracts permit. Return a conservative uncertain `review` through the existing post callback/audit contract and continue the normal cycle. Never turn unavailable inference into `include` or `exclude`; never persist raw provider body or post text beyond existing retention policy.
5. Add one deterministic offline regression at the existing mocked `_run_opencode_json` boundary: the exact synthetic provider error yields one conservative review and a fixed non-secret reason; the attempted model ID comes from the existing usage ledger when available; the raw response body is absent; the next post is still processed; unrelated runtime/programming/schema errors propagate unchanged; successful triage output is unchanged.
6. Run the focused regression, relevant existing tests, Notebook JSON/AST/cell checks and inspect the exact diff. Report changed paths, net production lines, test operation receipts and what was deliberately not added. Do not create a permanent mock mode or duplicate search/audit subsystem.
7. Return one tested candidate in this handoff. The Global Driver sponsor owns source integration and any future changed Main push/run/readback. No Kaggle push/run is part of this child task.

## Simplicity and change boundaries

Current existing mechanism: MAIN-006 maps the recognized unavailable-provider failure on source triage only; the `/41` traceback proves that it does not protect the separate post triage call. MAIN-005's accepted post-level handling was specific to provider quota exhaustion, not a 403 RegionError. Add only the missing narrow per-post handling required by this observed failure.

No retries, fallback, model rotation, controller/provider policy change, quota change, deadline change, new state/flag/mode/counter/cache/queue/recovery layer, second retriever, new audit schema, UR-025/filter change, credential/ACL change, PG/DB/Dataset mutation, local PostgreSQL/BGE, Dataset download, VK write, PR merge or deploy. Keep SQL read-only and preserve the existing one-runtime architecture.

## Lifecycle and ownership

This is a NOTEBOOK_CODE task. One-shot Launcher dispatch is mandatory after this READY row wins a compare-and-swap claim in the canonical registry. The child owns only this isolated Notebook candidate and focused regression. The Global Driver sponsor remains accountable for review, integration, and Main runtime acceptance; PG Steward, FIOO and FQO remain separate roles. The child must post a task-specific claim and `[CHANGE START]` before editing, then `[CHANGE RESULT]` with exact handoff, source pins, final diff, tests and relinquish.

Task completion is not inferred from a green offline test. The next sponsor-controlled changed Main run must demonstrate that an unavailable post inference is recorded as review and that the inner monitor cycle/checkpoint continues. Same-turn RKB retrieval/provider qualification remains separately owned by INT-001/FIOO and is not waived by this task.