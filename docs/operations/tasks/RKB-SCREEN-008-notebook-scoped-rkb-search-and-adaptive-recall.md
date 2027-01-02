# RKB-SCREEN-008 — Notebook-scoped RKB worker and recall-first adaptive search

**Task ID:** RKB-SCREEN-008  
**Problem Key:** `screening.notebook-scoped-rkb-search-worker-and-adaptive-recall`  
**Type / priority:** NOTEBOOK_CODE / P0  
**Status:** DISPATCHED — source/test implementation only. Runtime acceptance remains with the existing RKB-MAIN-010 Main owner; quality/recall calibration remains with the existing RKB-EXP-002 benchmark.  
**Active attempt:** request_id `rkb-screen008-notebook-worker-adaptive-20270102T1711Z-r2`; workspace_key `RKB-SCREEN-008/20270102T1711Z-r2`; Source Handoff `src_4cb42dc6adc0aa16b55a4bed`; base `0eaecc5364e5579699668877bcaaab7c09e7b493`; stage op `op_c81cc9f9e032d9722b6579df`; Launcher job `ff14659c-41f2-497d-afab-f5f50e31c5e0`. Latest exact Launcher status read: `queued / execution=not_started / chat_id=null`; preserve this one job and do not duplicate.  
**Parent / consumer:** RKB-SCREEN-001 (positive evidence-backed candidate registry; remains DRAFT until its other dependencies and live acceptance are met).  
**Dependencies:** RKB-SCREEN-005 DONE; RKB-SCREEN-006 DONE. SCREEN-007 remains a separate strict positive-admission source/test task and must not be duplicated or taken over.  
**Target runtime:** Main kernel `154177798`, project `rkb-comment`, attached Dataset `zigomaro/rkb-pg-checkpoints`.

## User-visible outcome

Each normal Notebook execution owns one resident RKB search worker: one BGE encoder load and one read-only PostgreSQL connection for the Notebook execution, reused across posts and all RKB searches, and closed with that Notebook execution. RKB screening is recall-first and adaptive: the model can issue additional native `rkb_search` calls when returned evidence leaves useful historical questions unresolved. The system retains all actual, correlated returned passages needed for assessment; it must not turn a fixed two-query/ six-passage implementation limit into an apparent lack of historical evidence.

This is not permission for unlimited model generations or provider fan-out. Production still uses the existing selected single backend per post, existing provider admission, existing model/tool execution envelope and existing Notebook/cycle lifecycle. Do not create a new queue, scheduler, daemon, custom listener, transport, controller, database, or second search implementation.

## Observed failure and exact root

Canonical Main Notebook blob at dispatch review: `13732c4e00529a49b756611dddc94dd9cb7a2501`. Standalone screening module blob: `1be7559d6d6a3e7f5e26f5c26e48b3f813c0f942`.

1. The embedded and standalone screening code hard-codes `MAX_QUERIES = 2`. `validate_query_plan()` rejects a model-authored plan with more than two queries, and `summarize_search_results()` processes only `results[:MAX_QUERIES]`.
2. The same module caps aggregate evidence at `MAX_EVIDENCE_TOTAL = 6`; `validate_assessment()` rejects more than six supporting passage IDs. The normalizer and CLI also have per-query result-depth controls. These are implementation caps, not measured recall/quality tradeoffs.
3. Main cell 5 `_run_opencode_json()` invokes `subprocess.run([OPENCODE_BIN, "run", "--standalone", ...])` for each model call. The per-post path calls `run_opencode_post_triage()` and then separately `run_opencode_rkb_screening()`.
4. The embedded OpenCode plugin constructs `new RkbCliClient()` inside `Plugin.setup()`. That client lazily spawns `rkb_pg_search_cli.py`; that Python process calls `load_encoder()` once and then reuses that encoder and its PostgreSQL connection for all JSONL requests until the child exits. Plugin cleanup closes the child. Because Main starts a new standalone OpenCode process for each RKB screening call, the current lifetime is one BGE load per post-level screening OpenCode process — **not one load for the whole Notebook execution**.

The original 2-query rationale was to avoid loading BGE for each query. The existing CLI worker already reuses one encoder across all queries in its process, so a per-query cap is not a valid solution. The actual missing property is a worker/plugin lifetime spanning the Notebook execution.

## Three-line problem statement

1. **Who notices / how often:** every owner reading post-screening output, and every normal Main cycle processing multiple posts, is affected when an otherwise promising post is searched with only two phrases and when BGE is restarted for each post-level screening process.
2. **Concrete failure:** the source rejects query plans above two, truncates evidence at six passages, and starts a fresh standalone OpenCode process for each screening call; the plugin then starts a fresh Python/BGE worker.
3. **Root cause:** arbitrary fixed query/evidence caps and a per-invocation process boundary place the search worker at the wrong lifecycle level. The existing persistent JSONL CLI only achieves reuse within one plugin/OpenCode process.

## Required implementation

### A. Move the worker lifetime to the Notebook execution

- Inspect the exact OpenCode version and its existing supported persistent server/session or attach mechanism. Prefer the native OpenCode lifecycle already shipped in the pinned runtime (for example its supported server/attach mode) so one plugin instance and one `RkbCliClient` remain alive while Main submits separate post-screening sessions.
- Start/own that native runtime once from the existing Notebook setup path. Reuse it for each post-level OpenCode triage/evidence interaction. Close it in the existing Notebook shutdown/finalization path; the Python CLI child must terminate with it.
- Prove one `RkbCliClient`/Python CLI process and exactly one BGE encoder load across multiple distinct post screening calls and multiple tool calls, with one normal shutdown. Preserve read-only PostgreSQL access and per-invocation UUID correlation.
- Do not silently settle for one worker per OpenCode `run` or per post. Do not introduce a custom HTTP/TCP/Unix-socket server, background daemon, service unit, queue, worker registry, supervisor, or another transport. If the pinned OpenCode runtime has no supported persistent/attach mechanism that can keep the plugin instance resident, stop before inventing one; report the exact capability evidence and the smallest supported design correction to the Planner.

### B. Replace fixed two-query screening with adaptive evidence acquisition

- Remove the arbitrary `MAX_QUERIES = 2` product ceiling and every corresponding consumer/validator/aggregator assumption, including `results[:MAX_QUERIES]`.
- Remove the arbitrary six-passage aggregate ceiling and its dependent assessment rejection. Retain all unique, valid passages returned by the real tool calls and make all of their valid passage IDs available to assessment. Do not silently drop evidence after the sixth result.
- Let the same model screening interaction expand its search from actual tool results: issue focused follow-up `rkb_search` calls when a result reveals unresolved names, alternate spellings, historical toponyms, periods, institutions, related people/places or other useful lines of inquiry. The initial search plan is a starting point, not the complete search.
- Capture every actual tool call and result, including adaptive follow-ups. Preserve exact OpenCode session/message/tool-call attribution, CLI invocation UUID, query hash, source ID, passage ID, document/book identity, printed-page locator, excerpt and provenance. Never infer a call from a model-authored plan and never accept model-authored passage IDs that were not returned by the CLI.
- Continue to distinguish complete evidence, partial coverage, failed/unavailable searches and an actual absence within the queries checked. Incomplete retrieval can never become a corpus-wide absence claim or a positive candidate.
- Inspect every remaining fixed per-query retrieval-depth/result cap (including CLI `top_k` and evidence normalizers). Keep a cap only where the underlying search contract or an observed measured constraint requires it; document the concrete reason and prove it does not truncate returned evidence in a later aggregation layer. Do not lower existing retrieval depth.
- Reuse the one existing fused-search/CLI path, one existing BGE encoder, one read-only PG connection and the current native `rkb_search` tool. No Python prefetch alternative or second retrieval path.

### C. Tests and measured behavior

The focused regressions must demonstrate:
- a plan with at least three distinct queries is accepted and all corresponding calls are issued/collected;
- adaptive follow-up calls occur after inspection of earlier returned evidence, in the same screening interaction;
- more than six distinct valid passages are retained and can be referenced by assessment;
- an unavailable/failed query remains visible and makes retrieval incomplete rather than creating a negative finding;
- all call IDs, invocation UUIDs, query hashes and source/passage/page provenance remain exactly correlated;
- two or more different posts and multiple queries use one plugin/CLI worker and one BGE load, then the worker closes with Notebook shutdown;
- the existing 35-row capture fixture, UR-025 semantics, positive evidence predicate and native-tool adapter contract remain unchanged.

Run the existing screening and native plugin tests plus the new focused regressions. Use the existing source-derived fixtures/question bank and report before/after recall-relevant outcomes and explicit denominators; unit tests alone do not establish improved recall. If the existing fixtures lack gold labels for recall, state that precisely and leave empirical recall UNKNOWN for RKB-EXP-002 rather than inventing a score.

## Exact source/test scope

Start from exact current `origin/main` in a fresh task-owned Source Handoff bound to project `rkb-comment`, stable task `RKB-SCREEN-008`, and this attempt's unique `workspace_key`. Do not enter or reuse any prior SCREEN-007, FIOO, MAIN or EXP workspace.

Expected source ownership is the existing screening module and its exact embedded Notebook copy, the existing embedded OpenCode plugin/runner lifecycle and screening call path, plus focused tests for the module, Notebook wiring and worker lifecycle. The executor must refresh current `main`, inspect every consumer of changed limits, and report the exact changed path list before editing. Do not modify the separate SCREEN-007 positive-admission callsites, FIOO caller/controller code, prefilter semantics, candidate persistence schema, EXP-004 35-row capture behavior, or any database/VK path.

Keep the implementation to the smallest existing mechanism. Suggested change budget: no more than 160 net production lines and 220 focused test lines unless the PR shows a concrete reason and a smaller alternative cannot satisfy the stated behavior. Prefer deletion of obsolete caps/dead code over introducing new modes or policy layers.

## Acceptance and downstream sequence

1. Offline/source acceptance: exact focused tests pass on the tested SHA; Notebook embedded source matches the standalone module and plugin source; no stale query/evidence caps remain in any consumer; PR is SHA-pinned, exact-head verified, normally merged to current main, and exact merged-main blobs are read back.
2. Main runtime acceptance remains the existing RKB-MAIN-010 owner’s responsibility: one genuinely changed current-main Notebook run on kernel `154177798`; a run-level receipt proves one BGE load/worker for multiple posts and normal close; ordinary post-originated same-turn OpenCode → native `rkb_search` → existing CLI → latest Dataset passage/source/printed-page/provenance succeeds and is read back from that same run. No provider, database, Dataset or VK mutation is part of this source child.
3. RKB-EXP-002 remains the existing quality/recall benchmark. Use its validated source-derived originals and blind-label protocol to measure recall/false negatives and evidence fidelity; do not create another benchmark or provider fan-out.
4. RKB-SCREEN-001 consumes this task together with SCREEN-007 and its other existing dependencies before candidate-registry integration. Keep the existing single selected production backend per post; four-caller fan-out remains lab-only.

## Explicit non-goals

No new daemon/service, custom socket/listener/HTTP transport, worker registry, queue, scheduler, retry/poll loop, timer, watchdog, controller, quota or model fallback; no paid/provider probe; no Kaggle push/run/cancel by this source/test child; no VK reads/writes; no DB/Dataset/SQLite/SQL mutation or protected SQLite read; no secret/credential handling; no changes to UR-025 or the deterministic prefilter; no candidate schema/queue/table changes; no duplicate implementation of fused search; no runtime acceptance claim from offline tests.

## Development instructions

Read and obey before planning or editing:
https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md

Before editing, report the exact OpenCode persistent-lifecycle capability and the three-line problem statement above. If the supported lifecycle route is unavailable, stop before introducing a new transport and return the exact evidence to the Planner.

Before PR, include the required self-check table:

| added element | concrete observed failure handled | existing mechanism checked and why insufficient | kept / deleted |
|---|---|---|---|
| Notebook-run OpenCode/plugin/CLI lifetime | current per-post `opencode run --standalone` creates a new plugin client and BGE process for each RKB screening | existing `RkbCliClient` reuses one child only within one plugin instance; its plugin setup/cleanup ends with each standalone process | Keep only native persistent OpenCode lifecycle; add no custom daemon/transport |
| Remove fixed query/evidence ceilings and adaptive same-turn search | query plan >2 is rejected and aggregate evidence >6 is discarded even though the same worker accepts multiple JSONL calls | current constants/validators/aggregator impose product caps unsupported by measured recall or worker capability | Delete the arbitrary ceilings and all stale consumers |
| Focused lifecycle/retrieval regressions | no regression proves >2 queries, >6 passages, adaptive call attribution and one BGE load across posts | existing plugin tests cover one tool call/turn, not Main's per-post process lifetime or adaptive multi-call result aggregation | Keep only distinguishing fake-backed tests and existing source-derived fixtures |

Report exact paths, tested diff/commit SHA, production/test line deltas, focused test output, PR/check status, merge commit, exact merged-main blob readback, and the measured worker load count. Do not claim Kaggle/runtime acceptance from offline tests.
