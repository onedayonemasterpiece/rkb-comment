## ACCEPTED IMPLEMENTATION — 2027-01-02T16:16:50Z — PR #30 merged

- Tested PR head: `c3887bcd8bfa2f39ac0796669aa086a593ca7fc0`; normal merge commit/current main at acceptance: `be8bd474e08817e493cb8a4681dff72b0365ea5c`.
- Exact changed paths: `notebooks/main/rkb-vk-comments-monitor.ipynb`, `tests/test_rkb_main_source_triage_provider_rate_limit.py`, `tests/test_rkb_main_async_monitor_callback.py`.
- Focused command: `pytest -q tests/test_rkb_main_async_monitor_callback.py tests/test_rkb_main_source_triage_provider_rate_limit.py -p no:cacheprovider`; result: 8 passed in 1.85s on the exact tested head.
- Merged-main readback blobs match the tested PR: Notebook `c6c8b90fcf9fb79d52c8ef9832a3da5cb29c3c6f`; compile test `ebdc52401f5ea8c81e548617c2115550e30cf1c6`; async regression `3d48fe9e6e25674addc1451093fa86f43085dc52`.
- Task result/attempt trace: Slack `1798906666.366819`; Source Handoff `src_8e7fc9f3cb6f993c1f3178bd`; workspace `RKB-FIOO-023/20270102-async-monitor-r1-52507147`; request `rkb-fioo023-async-monitor-20270102T1750EET-r1-9cc1d2`.
- Runtime acceptance: NOT RUN. No Kaggle/Main operation, provider/controller call, secret read, DB/Dataset/SQLite/SQL write, or VK action. Consumer RKB-FIOO-010 remains open until FIOO-024 is independently merged and a real same-run outcome is accepted.

---

# RKB-FIOO-023 — Awaitable post-triage callback in the Main monitor

- **Task ID:** `RKB-FIOO-023`
- **Problem Key:** `main.monitor.async-post-triage-callback-execution`
- **Type / priority:** `SUPPORTING_CODE / P0`
- **Status:** DONE — source/test implementation merged and verified on current main; Main runtime acceptance remains open.
- **Sponsor:** FIOO; downstream integration consumer RKB-FIOO-010 (standard Gemini) and then RKB-FIOO-011 (Google Gemma).
- **Dependencies:** none for this isolated source/test slice. It does not take over either caller task.
- **Canonical repository:** `onedayonemasterpiece/rkb-comment`, default branch `main`.
- **Target:** Main kernel `154177798`; Notebook source + offline regression only.

## User-visible outcome

The existing Main monitor can invoke a future asynchronous post-level inference callback from its normal wall-acquisition cycle, await its result before audit/persistence, and preserve the current synchronous callback behavior. This is the minimum execution capability required for the already-accepted asynchronous GoogleAI same-turn helper to run from the ordinary monitor without introducing a second event loop, worker thread, or bridge.

## Exact observed failure and root cause

Canonical Main Notebook `notebooks/main/rkb-vk-comments-monitor.ipynb` is blob `0d8213027c959ade7d418bfd50beb0c1b89df5b8`.

- Notebook cell 1 embeds `VK_MONITOR_SOURCE`. The complete decoded source defines synchronous `collect_wall` (embedded source line 2001) and synchronous `run_preview_cycle` (line 2281). Its only post-triage invocation is `dict(triage_post(item, source, prefilter))` (line 2193), with no await.
- Notebook cell 6 supplies the only Main callsite: synchronous `triage_post` at lines 129–164 and a direct synchronous `run_preview_cycle(...)` at lines 259–273.
- The accepted `scripts/production/rkb_googleai_rkb_cli_tool_turn.py` helper (current main blob `b39768f18f1a3497f56b575e0e8467fc31fe085e`) exports `async def rkb_googleai_rkb_cli_screening_turn(...)`; the existing `GoogleAIClient` exposes `async def generate_content_structured_async` (current main blob `1513ad564752cdcfa4d44645dce4f96bc3017ac6`, line 1613), with no synchronous structured-generation method.
- FIOO-010 attempt job `2452fb3f-02c4-48ba-b61c-f63dcf32b430` / chat `6b3917d6-5104-83eb-8716-a32877173e43` terminated `model_status=blocked` at `2027-01-02T15:43:36.016Z` before edits. The executor confirmed the call chain is synchronous and no existing instantiated async bridge is available to the Main callback.
- `AsyncSearchBridge` exists only as a class inside the embedded screening source (Notebook cell 1); a complete scan of Main cells 1, 4, 5, 6 and 7 found no instance or callsite. Its constructor creates its own event loop and thread, so instantiating it here would add the forbidden bridge rather than reuse an existing active seam.

This is an internal product capability defect, not an owner input, permission denial, or reason to stop the FIOO-010 product chain.

## Exact implementation scope

Only these paths may be changed:

1. `notebooks/main/rkb-vk-comments-monitor.ipynb`
   - In embedded `VK_MONITOR_SOURCE`, add one small async-compatible callback invoker that accepts either a normal mapping or an awaitable result; make `collect_wall` and `run_preview_cycle` async and await the callback/collect-wall chain.
   - Change the single cell-6 top-level call to `await run_preview_cycle(...)`. Use the Jupyter/IPython kernel's existing top-level-await support; do not call `asyncio.run`, construct a loop, start a thread, or instantiate `AsyncSearchBridge`.
   - Keep all existing synchronous callbacks/results compatible. Do not add the Gemini/Gemma invocation in this task; FIOO-010 consumes the newly enabled async seam.
2. `tests/test_rkb_main_source_triage_provider_rate_limit.py`
   - Keep the existing Notebook-cell syntax/compile validation, extending it to the Python top-level-await compile flag required for a valid Notebook cell. Do not weaken other syntax checks.
3. New `tests/test_rkb_main_async_monitor_callback.py`
   - Test that an async callback is actually awaited and its mapping is returned before the caller proceeds; verify synchronous callback compatibility and the Notebook call-chain awaits. Use local fakes only.

Do not change any other path. The current embedded source has one `collect_wall` definition/call path and one Main `run_preview_cycle` callsite; re-confirm those counts on the exact branch before editing.

## Line budget and distinguishing regression

- Maximum 40 net added Notebook source lines across the two edited cells; no new Notebook cells.
- Maximum 30 changed lines in the existing compile-validation test.
- Maximum 120 lines in the new focused test.
- Distinguishing regression: an async fake callback records completion only after an awaited yield; the callback invoker returns its mapping only after that completion. The same test suite must prove that a synchronous callback still returns its mapping unchanged, and source/AST assertions verify `collect_wall → callback`, `run_preview_cycle → collect_wall`, and the one Main callsite are awaited.

Run exactly:
`pytest -q tests/test_rkb_main_async_monitor_callback.py tests/test_rkb_main_source_triage_provider_rate_limit.py -p no:cacheprovider`

All tests must pass on the exact PR head. Preserve Notebook JSON validity and compile all ordinary code cells; the Main cell with top-level await must be compiled using `ast.PyCF_ALLOW_TOP_LEVEL_AWAIT`, not exempted from validation.

## Explicit non-goals

No provider request, GoogleAI client invocation, model ID/consumer selection, config change, client/controller change, helper materialization, quota/admission modification, fallback/retry, event loop/thread/bridge/transport, queue, timer, watchdog, flag, mode, database/SQLite/SQL/Dataset write, VK read/write, Kaggle push/run, service restart, or change to FIOO-020's work item/handoff. No access-scope expansion, no raw secret/config output, no merge bypass, and no deployment. This task does not accept FIOO-010/011 runtime delivery.

## Integration and handoff

The executor owns its own attempt-keyed clean Source Handoff, focused tests, source SHA-pinned PR, exact-head checks, normal merge to current `main`, and verified merged-main blobs. Different task-owned branches may edit the same Notebook path; never enter another task's physical workspace or handoff. Do not run the Main kernel or a provider request. After merge, RKB-FIOO-010 must start a fresh task attempt from current `main`, use the ordinary shared GoogleAIClient admission (ALLOW sends; DENY/LIMIT blocks), and continue to prove the exact existing model/consumer config source through an authorized route without printing secrets.

## Development instructions

Before any planning or code edit, read and obey [devserver-simplicity](https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md). The executor prompt must repeat that exact link, the user-visible outcome, observed failure/root cause, line budgets, this one distinguishing regression, and explicit non-goals. Keep the fix in the existing Main monitor execution path; do not add another async runtime mechanism.

Before PR, provide this self-check table:

| added element | concrete failure it handles (observed) | existing mechanism checked (file:line) and why it is not enough | kept / deleted |
|---|---|---|---|
| Awaitable post-triage path | Main `collect_wall` synchronously calls `dict(triage_post(...))`, while the accepted provider tool-turn is async | Notebook cell 1 embedded `VK_MONITOR_SOURCE`: `collect_wall` line 2001, direct callback line 2193, `run_preview_cycle` line 2281; current Notebook has no instantiated bridge/caller. The helper is async and the GoogleAIClient's structured method is async. | Keep one async path through these existing functions; add no loop/thread/bridge |
| Notebook top-level await | Main cell 6 currently calls the synchronous cycle directly | Notebook cell 6 lines 129 and 259; the existing callback is the only ordinary post entrypoint. | Keep one awaited callsite; no new cell |
| Focused callback regression + compile flag | No regression currently verifies an async callback is awaited from this embedded monitor path; current compile test does not allow top-level await | `tests/test_rkb_main_source_triage_provider_rate_limit.py` compiles every cell without `PyCF_ALLOW_TOP_LEVEL_AWAIT`; helper tests cover the tool-turn but not the Main monitor's callback path. | Keep focused offline coverage; retain all existing syntax checks |

Report exact changed paths, commit/PR/head SHA, added/deleted line counts, the exact pytest output, merged-main SHA/blob readbacks, and confirm no runtime operation occurred.
