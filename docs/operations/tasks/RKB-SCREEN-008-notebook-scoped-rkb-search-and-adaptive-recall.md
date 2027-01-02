# RKB-SCREEN-008 — Shared provider-neutral RKB search runtime and fused lexical-semantic retrieval

**Task ID:** RKB-SCREEN-008  
**Problem Key:** `screening.shared.rkb-search-runtime-and-fused-retrieval`  
**Type / priority:** NOTEBOOK_CODE / P0 — architecture audit plus implementation  
**Status:** IN_PROGRESS — one child is already started; the owner correction below supersedes the earlier OpenCode-centred framing in this packet and in the original Launcher prompt. Runtime acceptance and measured quality remain separate from source/test delivery.  
**Active attempt:** request_id `rkb-screen008-notebook-worker-adaptive-20270102T1711Z-r2`; workspace_key `RKB-SCREEN-008/20270102T1711Z-r2`; Source Handoff `src_4cb42dc6adc0aa16b55a4bed`; dispatch base `0eaecc5364e5579699668877bcaaab7c09e7b493`; successful stage op `op_c81cc9f9e032d9722b6579df`; Launcher job `ff14659c-41f2-497d-afab-f5f50e31c5e0`; current chat `6b392ff8-b410-83eb-a417-b192abc682c6`. Latest exact Launcher read: `sent / model_status=started / execution=started`, model progress says it is reading the simplicity skill and verifying the staged task source. Preserve this job and handoff; do not dispatch a duplicate.  
**Parent / consumer:** RKB-SCREEN-001 (positive evidence-backed candidate registry; remains DRAFT until all existing dependencies and live acceptance are met).  
**Dependencies:** RKB-SCREEN-005 DONE; RKB-SCREEN-006 DONE. SCREEN-007 remains the separate strict positive-admission child and must not be duplicated or taken over.  
**Target runtime:** Main kernel `154177798`, project `rkb-comment`, attached Dataset `zigomaro/rkb-pg-checkpoints`.

## OWNER ARCHITECTURE CORRECTION — THIS SECTION IS AUTHORITATIVE

BGE is **not part of OpenCode and is not an inference backend**. It is the shared embedding component of the RKB semantic retrieval implementation. All inference engines must use the same provider-neutral RKB search capability. Any selected inference engine may request RKB evidence while working on a post; when it makes a search call, that single query must run **both lexical retrieval and semantic/dense retrieval using BGE**, then fuse their results through the existing RKB search implementation.

Do not design or describe BGE as an OpenCode plugin asset. Do not make the OpenCode server/session lifecycle the owner or prerequisite of BGE. OpenCode, standard Gemini/Gemma and Gemini Live are clients/adapters of the shared RKB search runtime. Model/provider selection remains separate from search-engine ownership.

The required lifetime is one shared RKB search runtime for the whole Main Notebook execution, independent of which inference engine calls it. That runtime owns one BGE encoder instance and the existing read-only PostgreSQL connection. All backend adapters submit their query/filter requests to the same runtime and receive correlated results. The runtime closes with the Notebook execution. No backend may start its own BGE/PG search worker.

A canonical backend-neutral implementation already exists and must be reused:
- `scripts/production/rkb_pg_search_cli.py` blob `236dd52263ee7f2faa41af77bc7b4e9696f7ca3f`: its provider-neutral JSONL request handler imports `regional_knowledge.kaggle_search.fused_search`; `serve()` calls `bge_kaggle_worker.load_encoder()` once, opens the read-only reader connection once, and loops over JSONL requests.
- Upstream `regional_knowledge.kaggle_search.fused_search()`, current upstream main commit `91ec52e901b7130d64a37043f5dbc8265e892bfe`, blob `bbb6b2ed5154836e51de86fa47c6fc5e5d88991a`, is explicitly provider-neutral. For each query it starts BGE encoding, executes the lexical candidate SQL branch and the dense candidate SQL branch, fuses their ranks (RRF), then hydrates evidence. The two branches are part of one fused query; do not implement separate lexical/semantic tool calls in model prompts.
- One invocation currently has `top_k=3`, `candidate_budget=100`, `timeout_seconds=2.0` in the RKB comment CLI adapter. `top_k` is a result-count cap, while candidate_budget bounds each retrieval branch. Review their actual rationale/recall consequences against existing benchmark evidence; do not conflate them with BGE loading or silently discard additional fused evidence downstream.

### Confirmed lifecycle defect in current adapters

Main Notebook blob `13732c4e00529a49b756611dddc94dd9cb7a2501` and current-main helper source prove that the *same* provider-neutral CLI is independently started and stopped by each adapter:
1. **OpenCode:** plugin source blob `d13dd723d590716581aaddb0da46203a88920e74` creates `new RkbCliClient()` in `Plugin.setup()`; that client lazily spawns `rkb_pg_search_cli.py` and closes it on plugin cleanup. Main `_run_opencode_json()` invokes `opencode run --standalone` per model interaction, so a separate plugin/client/CLI/BGE instance can be created for each post-level screening interaction.
2. **Standard Gemini/Gemma:** helper `scripts/production/rkb_googleai_rkb_cli_tool_turn.py`, blob `b39768f18f1a3497f56b575e0e8467fc31fe085e`, calls `_start_cli()` inside each `rkb_googleai_rkb_cli_tool_turn()` and `_close_cli()` in `finally`. This is a separate BGE/PG process per Google tool turn. It currently executes one batch of tool calls then disables further tool calls for the final generation.
3. **Gemini Live:** helper `scripts/production/rkb_gemini_live_rkb_cli_screening.py`, blob `3577d5661a8a479a4755b34ea1394644108c8a4e`, starts the same CLI on the first `rkb_search` call, reuses it for multiple function calls inside that one Live screening session, then closes it when the session finishes. It does not share the process with other backends or later posts.
4. The Python CLI's encoder and reader are persistent only within that independently spawned CLI process. Thus the current design has per-adapter/per-turn workers, not one Notebook-scoped shared BGE runtime.

### Correct three-line problem statement

1. **Who notices / how often:** every selected inference backend and every normal Main cycle that requests historical evidence; backend choice must not affect retrieval availability, lifecycle, lexical+dense behavior or BGE startup cost.
2. **Concrete failure:** OpenCode, Google GenerateContent and Gemini Live independently start/stop the same provider-neutral CLI; BGE and the read-only PG connection are consequently recreated at adapter/turn boundaries. Standard Gemini currently has a one-batch tool path that cannot request additional evidence after inspecting the first results.
3. **Root cause:** the shared retrieval worker is owned by individual inference adapters instead of by the Notebook-run RKB retrieval layer. The provider-neutral JSONL CLI and fused search function exist, but lifecycle and tool-call loops are duplicated at each provider edge.

## Required outcome

Build one Notebook-run-owned, provider-neutral RKB search runtime and make every available inference adapter a thin client of the same runtime. The shared runtime must:
- load BGE exactly once for the Notebook execution;
- hold one existing read-only PostgreSQL reader connection for that execution;
- serve search requests from OpenCode, standard Gemini/Gemma and Gemini Live through one canonical request/result contract;
- call the existing `fused_search` once for every valid RKB search request; each request must execute both lexical and dense/BGE retrieval and fuse them before returning results;
- preserve invocation UUIDs and the full passage/source/book/page/provenance result schema across every adapter;
- allow a selected inference backend to issue further `rkb_search` calls after inspecting previous actual results, subject to the existing per-post/turn and overall Notebook time budgets;
- shut down the single shared retrieval runtime and close the one PG reader connection with the Notebook execution.

A valid post still uses exactly one selected production inference backend. This task does not authorize multi-provider fan-out, fallback after a valid answer, paid probes or a second inference opinion. It means **whichever backend is selected gets the same RKB search capability**, and any actual search call uses the same shared fused search engine.

## Required implementation

### A. Architecture audit before choosing the wiring

- Read the current Main Notebook, exact plugin/helper source pins, upstream fused search source and all current backend adapters.
- Map each existing request route from backend function/tool call through RKB adapter, Python CLI, BGE `encode(query)`, lexical SQL, dense SQL, RRF, hydration and result back to the model.
- Identify the simplest already-supported mechanism to let all backend adapters share one Notebook-owned CLI/runtime. Reuse an existing project/runtime mechanism where available; do not assume persistent OpenCode is the shared layer.
- Do not prematurely choose a new socket, HTTP listener, MCP server, daemon or background service. If a new cross-process IPC seam is genuinely required because existing mechanisms cannot share the process, present the smallest viable design and its lifecycle/failure/security implications in the task result before introducing it. No custom transport is accepted merely to work around an OpenCode per-run process.
- Confirm that every inference backend has the same `rkb_search(query, source_ids?)` capability and that it cannot override its own lexical-vs-semantic strategy.

### B. One shared Notebook-run retrieval runtime

- Move ownership of the persistent RKB CLI/reader/BGE instance to the Notebook execution layer, not to an inference provider/plugin/turn.
- Keep the existing provider-neutral CLI and fused search implementation as the canonical search engine. All adapters must call the same runtime/client instance and must not create their own `rkb_pg_search_cli.py` child.
- Prove exactly one BGE `load_encoder()` call and one reader-connection open over multiple posts and search calls initiated from different inference adapters, followed by one normal close at Notebook shutdown.
- Preserve the same Dataset snapshot, current read-only PG guarantees, JSONL/request validation, invocation UUID correlation, timeout/failure handling and evidence serialization.
- Runtime unavailability must be visible to every backend as the same search-unavailable result; do not silently fall back to lexical-only or local ad-hoc retrieval. A valid query must not bypass either fused branch.

### C. Adaptive model-initiated evidence acquisition

- Remove the arbitrary `MAX_QUERIES = 2` limit in the shared screening module and every dependent validator/consumer/aggregator assumption, including `results[:MAX_QUERIES]`.
- Remove the arbitrary `MAX_EVIDENCE_TOTAL = 6` ceiling and its dependent assessment rejection; retain all unique valid evidence actually returned and make its IDs available to assessment. Preserve real request/result size limits and fail closed explicitly if they are reached; never silently truncate.
- Inspect `MAX_EVIDENCE_PER_QUERY`, CLI `top_k=3`, `candidate_budget=100`, timeout and output-byte limits. Keep a bound only where the existing underlying contract or measured resource/quality evidence supports it. Document every retained cap and ensure no later aggregation layer discards results below it.
- Allow the selected model to inspect returned evidence and make focused additional `rkb_search` calls in the same post-screening interaction. OpenCode and Gemini Live already expose iterative/tool-call patterns; update standard Gemini/Gemma's one-batch/final-tools-disabled path to support additional model-requested tool turns if the existing GenerateContent API contract supports it. Maintain the exact provider-native tool-call/candidate-content IDs and the same shared search runtime across these calls.
- Query planning is a starting point, not a hard-coded count. The model may stop when evidence is sufficient or the existing turn/Notebook deadline is reached. Do not add a new arbitrary search-call counter or retry loop.
- Preserve completeness semantics: a failed/incomplete call cannot be reported as a successful negative; a negative means absence only within the actually completed checked queries. Do not claim corpus-wide absence.
- Keep strict positive admission and immutable UR-025 untouched.

### D. Retrieval regression and measurable quality

Tests must prove:
- each query goes through both lexical and dense branches and their fused rank result is returned;
- all adapters route to one shared RKB runtime rather than constructing their own CLI children;
- at least two posts and all currently available backend adapters reuse one BGE load and one PG reader connection, then shut down once;
- any selected backend can make more than two search calls based on earlier returned evidence within its supported same-turn interaction;
- a result set with more than six valid passage IDs stays intact and any real returned passage may be referenced in assessment;
- invocation IDs, provider-native tool call IDs, query hashes, source IDs, passage IDs, document/book identity, printed-page locators, excerpts and provenance remain correctly correlated;
- unavailable, incomplete, duplicate, mismatched and model-invented passage IDs remain fail-closed and correctly labelled;
- existing source-native fixtures, native adapter tests, 35-row capture test, SCREEN-007 admission regression and UR-025 contract are not weakened.

Run the existing relevant suites plus the focused tests. Use the existing EXP-002 benchmark corpus/protocol for measured recall, false-negative and evidence-fidelity comparisons. Do not invent gold labels or a recall score; where blind labels are absent, state UNKNOWN and leave measured benchmark acceptance to EXP-002.

## Scope and ownership

- The task is registered in `onedayonemasterpiece/rkb-comment`. Expected implementation paths include the Main Notebook and the already-existing provider adapters/CLI/screening module and focused tests in that repository. Inspect the exact current-main dependency graph before finalizing the changed-path allowlist.
- The upstream `regional-knowledge-base` fused search implementation is currently already provider-neutral and executes lexical+dense branches. Do not modify that repository unless the audit demonstrates a concrete defect there; if one exists, report the exact independent source scope and use the owning repo's task/process, not an unreviewed opportunistic edit.
- Do not edit SCREEN-007's strict positive-admission callsites/test, FIOO provider admission/controller, existing model selection/least-covered rotation, UR-025, deterministic prefilter, candidate registry schema, production VK/DB data, or any separate FIOO/MAIN/EXP workspace.
- Keep exact task attempt/handoff identity; refresh current `main` through the supported route and preserve the original handoff. The prior staging operation `op_0d739393fe1328aef456b0c0` failed at preflight with no side effects; the successful stage op is `op_c81cc9f9e032d9722b6579df`. Do not replay either request key.

## Acceptance and downstream sequence

1. Offline/source acceptance: a focused test proves one shared runtime and fused lexical+dense routing for all backend adapters; all current query/evidence consumers are updated; exact source/test SHA is pinned, focused suites pass, PR checks complete, normal merge to current canonical main, and exact merged-main blobs are read back.
2. Main runtime acceptance must use one genuinely changed current-main Notebook run on kernel `154177798` and prove one BGE load/reader connection across multiple post requests, including more than one inference adapter in that execution when those adapters are part of the accepted product configuration. Each observed search call must show both lexical+dense stage receipts and fused evidence/provenance. This runtime acceptance must be coordinated with existing MAIN/FIOO per-backend owners, not claimed by this offline child.
3. Existing RKB-EXP-002 remains the recall/false-negative/evidence-fidelity benchmark; do not create a duplicate benchmark.
4. RKB-SCREEN-001 consumes SCREEN-007 (strict positive gate), SCREEN-008 (shared retrieval architecture/adaptive search), and its other existing selected-runner/Main acceptance dependencies. It remains DRAFT until all are met.

## Explicit non-goals

No second retrieval implementation, per-provider BGE worker, per-turn CLI worker, local lexical-only fallback, model/provider fan-out, duplicate inference, paid/provider probe, new DB/Dataset/SQLite/SQL schema or writes, VK reads/writes, credential/secret changes, new candidate queue/table, retry scheduler, timer, watchdog, per-model search implementation, or any new transport/service before the architecture audit justifies it. No Kaggle push/run/cancel by this source/test child.

## Development instructions

Read and obey before planning or editing:
https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md

Read the exact current-main source and this packet before editing. The following correction supersedes the earlier Launcher-prompt statement that the OpenCode plugin/server must own BGE lifetime: **BGE is a shared RKB search runtime owned by the Notebook execution, independent of OpenCode/Gemini/Gemini Live.**

Before PR, include this simplicity self-check:

| added element | concrete observed failure handled | existing mechanism checked and why insufficient | kept / deleted |
|---|---|---|---|
| Notebook-owned provider-neutral RKB runtime | OpenCode, Gemini/Gemma and Gemini Live currently each instantiate/close their own CLI child and therefore reload BGE | the CLI is already provider-neutral, but ownership is still independently inside each adapter | Keep one shared lifecycle; remove adapter-owned process creation |
| Same `rkb_search` contract for all adapters | provider choice currently changes process ownership and iteration behavior | existing duplicated adapters have different lifetimes; standard Gemini also stops after one tool batch | Keep one backend-neutral search client; delete duplicated CLI lifetimes |
| Adaptive search and removal/review of fixed query/evidence caps | two-query/six-passage screening limit and one-batch Gemini path can stop before useful supporting evidence is found | existing fused search handles one query correctly; query orchestration/aggregation and Gemini turn loop impose unrelated product caps | Keep only evidence-backed runtime/query/output bounds; delete arbitrary two/six ceiling |
| Focused architectural regressions | no regression proves cross-backend reuse or that each request executes lexical and dense retrieval | current tests validate individual adapters/tool correlation, not shared Notebook-run lifecycle | Keep only distinguishing fake-backed tests and existing source-native fixtures |

Report exact routes and source refs, exact paths, tested diff/commit SHA, line deltas, focused test output, PR/check status, merge commit and exact merged-main blobs. Clearly distinguish offline architecture/test evidence from real Notebook runtime acceptance.
