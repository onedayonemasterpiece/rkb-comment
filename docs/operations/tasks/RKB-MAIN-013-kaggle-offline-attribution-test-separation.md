# RKB-MAIN-013 — Keep the offline attribution regression on the supported test runtime

**Task ID:** RKB-MAIN-013  
**Problem Key:** main.opencode.kaggle-offline-attribution-regression-runtime-separation  
**Type / priority / status:** NOTEBOOK_CODE / P0 / READY  
**Parent consumer:** RKB-MAIN-010 — main.opencode.native-tool-turn.same-turn-rkb-retrieval.  
**Role sponsor:** Global Driver.  
**Canonical repository:** onedayonemasterpiece/rkb-comment@main.  
**DevCoveer project:** rkb-comment; the task's isolated code selector must remain a local handoff under this canonical project.

## User-visible outcome

Main's Kaggle-run native integration suite must run only tests requiring the Kaggle OpenCode/PG runtime. The exact offline TypeScript attribution regression remains fully implemented and must pass against the same pinned plugin source in the ordinary DevCoveer test environment, where Node is available. The split removes the false Kaggle-only environment failure without installing Node, weakening an assertion, skipping/xfailing the regression, or substituting a duplicate Python implementation.

This task does not make MAIN-010's same-turn runtime product acceptance true. The provider/accounting gate and a future authorized Main runtime/readback remain separate.

## Observed failure and decisive evidence

Main /62, inner run rkb-vk-monitor-20270101T201045Z, official kernel status COMPLETE; exact source Notebook blob fab21046c679345bd86962a189604cfa29ef8eca. Same-run native suite failed 1 of 3 tests in 68.144s: the two OpenCode native discovery/mock-result and same-turn Dataset integration tests passed; the offline attribution unit test failed at tests/opencode/test_rkb_search_plugin_v2.py:317 because shutil.which("node") returned None in Kaggle.

The test at lines 315–339 extracts the actual findToolAttribution TypeScript function from .opencode/plugins/rkb-search/index.ts and runs it under node --experimental-strip-types with node:assert/strict. The function itself is pure and makes no provider request. Replacing it with a Python duplicate would stop testing the shipped TS helper.

Discriminating current-main evidence from the exact clean handoff handoff:src_78de47e9901391a1b67b8946 (base 95bdf4a19eaf4d789f5c45ee31679943b2a616b1; clean, no changes):
- Offline command pytest -q tests/opencode/test_rkb_search_plugin_v2.py -k exact_tool_turn_model_attribution_without_provider_request -p no:cacheprovider: exit 0, 1 passed in 2.92s. DevCoveer runner job job_ad460e51b2d154bdec21c9f5, operation op_1ddaedeafc3d7be44165ab82; tracked diff unchanged (empty SHA-256).
- Candidate Kaggle-selection command python -m unittest discover -s tests/opencode -p test_rkb_search_plugin_v2.py -k test_native_tool -v: selected exactly the two methods test_native_tool_discovery_exact_request_and_same_turn_mock_result and test_native_tool_same_turn_live_dataset_cli_result; both were skipped in this no-OpenCode-env dry run, and the attribution method was not selected. Exit 0. DevCoveer operation op_1968afa7f6f4b58ed48541ee. This was a selector check, not an OpenCode/Kaggle runtime pass.
- Exact plugin source and test files in the clean handoff were byte-identical to their fetched current-main versions; no file changes were made by either test.

The ordinary DevCoveer runtime therefore can execute the exact Node-backed source regression. Kaggle's Node absence is an execution-environment boundary for this offline unit test, not a defect in the attribution function or a reason to install Node in the production notebook.

## Exact implementation scope

Only edit notebooks/main/rkb-vk-comments-monitor.ipynb, cell 7, in these three semantically linked places:

1. In RKB_NATIVE_TEST_COMMAND, retain unittest discovery and the same test file, adding -k test_native_tool so Kaggle executes only the two runtime integration test methods.
2. Update the emitted test_command receipt string to the exact filtered command.
3. Replace the stale "tests": "3 passed, 0 skipped" description with an accurate statement that this Kaggle result covers the two runtime integration tests; add a concise test_scope field that says the offline attribution unit regression remains a separate DevCoveer acceptance.

Do not alter cell 4's embedded RKB_PLUGIN_TEST_SOURCE; preserve the full offline attribution test verbatim in the repository source. Do not edit the plugin implementation or the test body. The separate offline regression must still be run and passed against the exact task source before this task is accepted.

## Acceptance

- The offline regression remains intact and passes in DevCoveer:
  pytest -q tests/opencode/test_rkb_search_plugin_v2.py -k exact_tool_turn_model_attribution_without_provider_request -p no:cacheprovider
  Expected: 1 passed. No provider, Kaggle, DB, or VK call.
- The Kaggle unittest command contains -k test_native_tool. This selects the two runtime tests and not test_exact_tool_turn_model_attribution_without_provider_request. With OpenCode environment absent in a DevCoveer selector dry-run, exactly two tests should be selected and skipped by their existing runtime-environment guard; this is only selection verification, not runtime acceptance.
- Notebook result metadata records the exact filtered command and accurately describes its two-test scope; never claim three Kaggle tests passed.
- A standard focused JSON/source check validates the updated cell-7 command and receipt metadata. Record exact command, exit, duration, and output.
- No Kaggle push or rerun is part of this task. Parent MAIN-010 owns later authorized Main runtime delivery and same-run readback after provider accounting is resolved.
- Child must not touch the live Main kernel or its prior /62 operation.

## Line budget and development prerequisite

Maximum 8 changed semantic source lines in cell 7, counting the command, receipt string, summary count, and test-scope field. Keep the diff minimal; no other cell may change.

Before planning or writing code, read and obey:

https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md

Every development executor prompt must repeat that exact link, user-visible outcome, observed /62 evidence, root cause, 8-line budget, distinguishing tests, non-goals and the self-check table below.

## Explicit non-goals

No Node installation, npm/package installation, runtime download, new runtime or dependency; no skip/xfail/conditional pass for the offline test; no weakening or deleting assertions; no duplicated Python implementation; no provider/OpenCode model sends, retry/fallback/fan-out; no Kaggle push/run/output retrieval; no new RKB native call, DB/SQLite/PostgreSQL/Dataset/SQL operation, VK action, credential/secret/config read, dashboard/service/store/queue/controller or transport; no change to cell 4, plugin source, test source, source filtering/routing or other Notebook cell; no edits to FIOO-010/015/020 selectors, METRIC-004 paths, or any other task's worktree/handoff.

## Ownership and integration

The child owns only the one Main Notebook file in an isolated clean selector based on the exact current main. Re-check the canonical Slack root and all Notebook writers immediately before claiming. FIOO-010's current source implementation is a separate scope; do not enter its selector. If any fresh task-specific Main Notebook writer exists, park this task without entering their workspace and advance another independent branch.

Use the existing repo branch/PR rules. Run the exact offline test and the filtered unittest selection check in the child selector. Do not stage a Kaggle operation. Integrate the accepted one-file change into canonical main, record commit and blob SHA, and rerun the offline attribution test on exact merged main. Preserve all prior /62 evidence and Launcher/request IDs.

## Required PR self-check

| added element | concrete failure it handles (observed) | existing mechanism checked (file:line) and why it is not enough | kept / deleted |
|---|---|---|---|
| Kaggle unittest filter -k test_native_tool | Main /62 Kaggle runtime lacks Node; offline attribution unit fails even though the exact source regression passes on DevCoveer | Existing Notebook cell 7 uses unrestricted unittest discovery at notebooks/main/rkb-vk-comments-monitor.ipynb cell 7, lines 248–250; runtime tests and Node-only offline unit are mixed | kept |
| Accurate test receipt metadata | Current Notebook reports a three-test suite while the filtered Kaggle suite will contain two runtime tests | Existing cell 7 lines 280–285 reports 3 passed, 0 skipped; after separation this would be false | kept |

In the PR description report net source lines (+/−), changed semantic line count against the 8-line budget, exact tests/operations and results, deliberate non-additions, and explain that offline attribution acceptance remains mandatory in DevCoveer while Kaggle runs the two runtime integration tests.

## Readiness

READY — exact fix, one-file scope, line budget and distinguishing tests are established by current-main source and a passing exact Node-backed DevCoveer test. The next window must recheck the active Notebook writer boundary; no writer is authorized by this packet alone.