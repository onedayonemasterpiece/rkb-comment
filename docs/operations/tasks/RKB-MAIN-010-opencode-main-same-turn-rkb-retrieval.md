# RKB-MAIN-010 — Reuse the accepted OpenCode adapter for one native same-turn Main retrieval

**Task ID:** `RKB-MAIN-010`  
**Problem Key:** `main.opencode.native-tool-turn.same-turn-rkb-retrieval`  
**Task type:** `RUNTIME_DELIVERY / P0`  
**Status:** `DRAFT` — only the real Main callback/runtime capability and ordinary eligible monitor input remain unproven.  
**Role sponsor:** Global Driver  
**Target:** Main Kaggle kernel `154177798`, after RKB-MAIN-009 has ported the accepted Dataset/PG/shared-CLI data plane.  
**Supporting accepted tasks:** MAIN-004 (native OpenCode `rkb_search` adapter, supporting-code DONE); MAIN-008 (exact tool-turn model-attribution source candidate; callback/runtime acceptance remains VERIFY); RKB-MAIN-011 (source-only integration of the exact accepted MAIN-004/008 blobs into canonical `main`); PG-001/006/008 (Dataset/PG/CLI baseline and timing source).  
**Canonical repository:** `onedayonemasterpiece/rkb-comment`, default branch `main`.

## Owner-visible result

One ordinary Main monitoring turn invokes the existing OpenCode native `rkb_search` tool. The already-integrated shared CLI returns real latest-Dataset-backed evidence, and that result returns to the same OpenCode model turn with exact source/document/book identity, printed-page locator and provenance. The native tool call, CLI invocation, assistant/model turn and monitor run have a correlated receipt.

## Reusable evidence — adapter already exists and was tested

- MAIN-004 is DONE as supporting code only. Exact accepted commit `b30f61de30f94c252bd37225432c92ee47c5179f`, three permitted blobs: plugin `b14b43d37b3e885f5b20e80c70c7809213786348`; test `5998bfa8f220d2a847abb308cde03be670aad2c9`; fixture `5ac914f61375b57f5e99d53fb587db961ed3ed9e`.
- Those exact three blobs passed the PG Lab v25 OpenCode v2.7.0 focused suite: `python -m unittest discover -s tests/opencode -p test_rkb_search_plugin_v2.py -v` — **2 passed / 0 skipped**. The live PG Lab receipt `d760c931c246312264b11ab1129bdd7532e93d0a98839ad71b82f17daf99876b` proves that this plugin source set invoked the shared CLI in the PG Lab and returned real Dataset-backed passage/source/page data.
- The accepted adapter consumes the existing shared CLI JSONL protocol `{query, source_ids, invocation_id}`, including the existing `ready` and `rkb.local-search-result.v1` frames. Do not copy or build another CLI/plugin.
- MAIN-008 adds exact tool-turn/provider/model attribution. Candidate commit `4599a96a5b490adf0c3464288b2220b2ca00b912`; exact plugin/test blobs and offline distinguishing test are preserved in MAIN-008. The matcher test passed `1 passed, 2 deselected`; it verifies same-assistant-message context identity and requires non-empty provider/model IDs. However, that test does **not** exercise the full `Plugin.define → setup → execute → ctx.session.context` route.
- The PR #12 adapter candidate and MAIN-008 extension were reported OPEN/unmerged in their respective packet evidence. Recheck exact current head and merge/base state before use; no stale branch tip may be substituted for the tested blobs.

## Exact remaining gap

PG Lab v25 proves the adapter plus CLI against the PG Lab runtime. It does not prove that the configured OpenCode v2.7.0 callback/context runtime is available to the ordinary Main monitoring path, or that Main delivers the native result back to the same live model turn. The current Main /44 monitor itself made zero RKB searches/native calls and had `candidate_count=0`. A separate signed-out/mock harness result is not normal model-turn acceptance.

The registered DevCoveer capability check previously returned `target_denied: runtime is not registered` for `opencode` in the canonical project. This establishes that this particular registered host route was unavailable at that check; it does not prove that the runtime is unavailable inside Kaggle Main. Verify only through already-supported Main/Kaggle evidence; do not install or invent another service.

## Required work — reuse, do not recreate

1. Require RKB-MAIN-009's exact Main data-plane acceptance and latest `main` readback first. Inspect the existing Main Notebook and current supported OpenCode launch/callback path.
2. Verify that RKB-MAIN-011 has merged the exact MAIN-004/008 accepted source blobs into canonical `main`, and reuse its merged-main readback/test evidence. Do not independently merge/rebase PR #12 or recreate these components. If MAIN-011 is not yet accepted, keep this runtime task DRAFT and continue only the independent runtime/callback qualification steps that can be performed without a Main Notebook writer. Do not create another plugin, CLI, transport, MCP server, HTTP/socket bridge or runtime.
3. Prove that the actual, already-supported OpenCode v2.7.0 route is available in the Main execution context and can expose the same-turn callback/context fields needed by MAIN-008. If unavailable, keep DRAFT and record the precise capability boundary. Do not install, register, start or invent a runtime; do not call a standalone/paid provider or model.
4. Use a naturally eligible original post from the ordinary monitor input. Do not manufacture a positive candidate, bypass UR-025, or generate a provider/model call just to force a callback.
5. Where a source change is genuinely needed, make the smallest tested delta on latest `main`, then perform one value-bearing ordinary Main run and read back the exact same-run tool invocation, returned passage and monitor outputs. One Main Notebook writer at a time; protected handoff `src_c4564d75bd084a8e02435924` remains untouched.

## Acceptance criteria

- The exact already-accepted adapter and attribution source/test changes are present on canonical `main` through RKB-MAIN-011; its merged-main blob/test evidence is consumed without repeating the source integration.
- One normal Main monitor turn contains a real OpenCode assistant turn, native `rkb_search` tool-call ID, CLI invocation ID and the same-turn returned tool result. Exact provider/model and assistant-message identities are recorded, not inferred.
- The result contains at least one actual latest-Dataset passage with source/document/book ID, printed-page locator, excerpt and provenance, and is returned to the same model turn.
- The same ordinary Main run completes existing checkpoint/outbox invariants; exact Notebook SHA/version, run ID, log/audit/output/receipt hashes and independent same-version readback are recorded.
- PostgreSQL remains read-only; DB/Dataset/VK writes = 0; no provider secret is exposed; no second CLI/controller/runtime or data plane is introduced.

## Explicit non-acceptance

PG Lab v25 receipt alone, offline matcher unit test alone, mock turn, signed-out harness, connected model catalogue, OpenCode process presence without a correlated native tool result, or terminal Kaggle status without same-turn passage/provenance does not close this task. Do not rerun PG Lab merely to reproduce an already accepted component result.

## Lifecycle / integration

MAIN-010 is a separate caller outcome after MAIN-009. It does not own Gemini/Gemma live calls, corpus capture, calibration or candidate persistence. RKB-MAIN-011 owns the source-only integration and its merge/readback of PR #12. MAIN-010 owns only the live Main callback/runtime/caller outcome after that source prerequisite and MAIN-009 are accepted. Do not hold proven adapter code in a long-lived PR while waiting for unrelated runtime evidence, and do not duplicate MAIN-011's merge.
