## CURRENT ATTEMPT — 2027-01-02T16:14Z — same task attempt started

- Stable task: `RKB-FIOO-024`; CAS request: `rkb-fioo024-materialization-20270102-481175c9-r1`.
- Launcher job `b79aff75-1838-4297-8d25-b182b7ef9d7c`; exact status read: `sent`, `model_status=started`, `execution=started`; chat `6b392220-8df0-83eb-a44e-8c5716ca0b8f`; claimed `2027-01-02T16:12:45.999Z`; model started `2027-01-02T16:13:33.832Z`.
- Task claim Slack `1798906277.836199`; Source Handoff `src_725a14ea1121c75960caf6e3`; workspace key `RKB-FIOO-024/20270102-481175c9-r1`; stage operation `op_a33f5c5380c27dfd583f1496`; original base `481175c9464638be49fde17d0e95d3315bf15665`.
- Canonical main subsequently advanced through FIOO-023 PR #30 merge to `be8bd474e08817e493cb8a4681dff72b0365ea5c), and lifecycle records have since advanced it further. Before any edit, refresh the exact current default-branch SHA; preserve the predecessor. Use a same-task linked fresh workspace if replacing the old base is cheaper than migration. Do not duplicate the active chat/job or enter another task's checkout.
- No source diff, test, PR or runtime acceptance is claimed by this dispatcher. Required next executor action remains the regression-first sequence below.

---

# RKB-FIOO-024 — Refresh the embedded Main Gemini/Gemma handler materialization

- **Task ID:** `RKB-FIOO-024`
- **Problem Key:** `inference.gemini.main-notebook-handler-materialization-stale-pin`
- **Type / priority:** `SUPPORTING_CODE / P0`
- **Status:** IN_PROGRESS — exact ChatGPT Launcher attempt sent and model started; source/test acceptance pending.
- **Role sponsor:** FIOO.
- **Dependencies:** none for this narrow materializer correction. It is an independent prerequisite consumed by RKB-FIOO-010; it does not own or duplicate FIOO-023's async callback work.
- **Downstream consumer:** RKB-FIOO-010 (standard Gemini Main same-turn caller); FIOO-011 may consume the refreshed handler through the same Main bundle later.
- **Canonical repository:** `onedayonemasterpiece/rkb-comment`, default branch `main`.

## User-visible outcome

The normal Kaggle Main cell-4 source materializer installs and imports the current accepted RKB-owned Gemini/Gemma native tool-turn handler, including `rkb_googleai_rkb_cli_screening_turn`, rather than silently shipping an older handler copy. The existing factory remains unchanged and callable. This removes a concrete source-delivery defect before the standard-Gemini caller is wired.

## Exact observed failure and root cause

At the verified selection base `main=60d646d3d64e9b9f7750b281d7091193bae16609`:

- Main Notebook `notebooks/main/rkb-vk-comments-monitor.ipynb` is blob `0d8213027c959ade7d418bfd50beb0c1b89df5b8`.
- Its cell 4 `RKB_GOOGLEAI_SOURCE_PINS["scripts/production/rkb_googleai_rkb_cli_tool_turn.py"]` pins the old handler Git blob `7c12c54298a26e13d8ed451b8b43e4c0c7f4d8ae`; it materializes that embedded source to both `rkb_googleai_rkb_cli_tool_turn.py` and `scripts/production/rkb_googleai_rkb_cli_tool_turn.py`.
- The same cell's `RKB_GOOGLEAI_SOURCE_TEXT` contains an older 188-line copy. It does not define/export `rkb_googleai_rkb_cli_screening_turn`.
- Current canonical `scripts/production/rkb_googleai_rkb_cli_tool_turn.py` on main is blob `b39768f18f1a3497f56b575e0e8467fc31fe085e`, 209 lines. It preserves all 188 prior lines and adds 21 lines, including the required `async def rkb_googleai_rkb_cli_screening_turn(...)` at source line 190, which composes the existing `build_rkb_google_ai_client` factory.
- Existing `tests/test_rkb_google_ai_notebook_materialization.py` blob `bf283012b7c454379ac1b9e6e69ecf3b2769a38b` repeats the stale `7c12...` expected pin and verifies the old source can import, but does not assert that the imported handler exports `rkb_googleai_rkb_cli_screening_turn`. Therefore the current regression accepts the stale copy.

Root cause: the existing embedded materializer's handler pin and source text were not advanced when the accepted canonical handler gained the async screening entrypoint; the regression was updated to the same stale pin and omitted the required export assertion. The source helper is already present on canonical main; this is a materialization/test defect, not a missing package or owner-controlled input.

## Exact implementation scope

Only these two paths may be changed:

1. `notebooks/main/rkb-vk-comments-monitor.ipynb`
   - In existing cell 4 only, update the one handler entry in `RKB_GOOGLEAI_SOURCE_PINS` to exact Git blob `b39768f18f1a3497f56b575e0e8467fc31fe085e`.
   - Replace only the matching handler value in `RKB_GOOGLEAI_SOURCE_TEXT` with the exact current-main source bytes of `scripts/production/rkb_googleai_rkb_cli_tool_turn.py`.
   - Preserve both existing runtime destinations and all other source pins/text byte-for-byte. Preserve the existing `google_ai` factory and all existing materialization/import logic.
2. `tests/test_rkb_google_ai_notebook_materialization.py`
   - Update only this handler's `EXPECTED_PINS` blob to `b39768f18f1a3497f56b575e0e8467fc31fe085e`.
   - Add a direct assertion that the imported flat handler exposes `rkb_googleai_rkb_cli_screening_turn`. Keep the existing package-handler identity, factory composition, exact source hash, dependency, and secret/provider-negative assertions.

Do not create a new test file. Do not edit the embedded monitor callback, Notebook cells 1 or 6, the async call chain or any path owned by FIOO-023. FIOO-023 and FIOO-024 may update separate cells in task-owned branches; reconcile normal Git conflicts if needed, without entering another task's checkout.

## Mandatory regression-first order

Before editing Notebook cell 4, establish the defect on the unchanged exact base:

1. Edit **only** `tests/test_rkb_google_ai_notebook_materialization.py`: change the expected handler pin to the current canonical blob `b39768f18f1a3497f56b575e0e8467fc31fe085e` and add the direct assertion that the imported flat handler exports `rkb_googleai_rkb_cli_screening_turn`. Do not modify the Notebook in this first step.
2. Run `pytest -q tests/test_rkb_google_ai_notebook_materialization.py -p no:cacheprovider`. Record the exact failing output. The failure must distinguish the unchanged stale Notebook pin/source from the valid factory; a generic import/test-harness failure is not sufficient. If the test unexpectedly passes, stop before touching cell 4 and correct the regression so it detects the observed stale materialization.
3. Only after capturing that red result, update the one permitted cell-4 handler pin and embedded source to the exact current-main handler bytes.
4. Rerun the same command and require a green result on the final candidate/PR head.

This order is mandatory. A post-edit passing test alone does not satisfy the requested baseline regression.

## Line budget and distinguishing regression

- Embedded handler source: exactly the observed +21-line addition relative to the old 188-line copy; no removal or unrelated source rewrite.
- Notebook materializer control code: 0 new lines; change only the existing hash and corresponding embedded string value.
- Test: at most 2 net added lines plus the one expected-hash replacement; no unrelated test cleanup.
- One distinguishing regression: run the existing `test_exact_pins_materialize_and_import_without_provider_or_secret_calls` against the updated pin/source. It must prove the embedded source's Git-blob SHA matches current main, materialization writes exact bytes to both existing runtime paths, and the imported flat handler exports `rkb_googleai_rkb_cli_screening_turn`; existing assertions must continue proving the `google_ai` factory is constructed through the existing shared components. The same test must retain its no-provider-send, no-controller-reservation and no-secret-read guarantees.

Run exactly:

```bash
pytest -q tests/test_rkb_google_ai_notebook_materialization.py -p no:cacheprovider
```

All tests must pass on the exact PR head. Confirm Notebook JSON validity and that every other `RKB_GOOGLEAI_SOURCE_PINS` entry remains unchanged.

## Explicit non-goals

No new provider client, RKB CLI, handler, factory, controller/limiter, admission policy, retry, fallback, queue, transport, bridge, event loop, thread, timer, watchdog, flag or mode. No Gemini/Gemma caller wiring, async callback change, FQO/filter change, model ID/consumer/config selection, provider request, controller reservation, credential or secret read, dependency install, Kaggle push/run, Main kernel operation, DB/Dataset/SQLite/SQL/VK action, service action, deployment or merge bypass. Do not enter or modify FIOO-020's physical work item/workspace. Do not edit FIOO-023's callback files/cells.

## Integration and handoff

The implementation child owns a fresh attempt-keyed Source Handoff for stable task `RKB-FIOO-024`, its distinct workspace key, focused exact-head test, branch and SHA-pinned PR, normal merge to current `main`, and exact merged-main blob verification. Preserve all predecessor work. This source/test merge is not a Kaggle runtime acceptance and does not complete FIOO-010. Keep FIOO-010 DRAFT until both independent prerequisites FIOO-023 (awaitable Main callback) and FIOO-024 (current handler materialization) are merged and independently verified; then FIOO-010 starts fresh from current main and follows its existing official project-scoped Kaggle CLI/runtime acceptance path.

## Development instructions

Before any planning or code edit, read and obey [devserver-simplicity](https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md). The implementation prompt must include that exact link, the user-visible outcome, observed failure/root cause above, these line budgets, the single distinguishing regression, explicit non-goals, and the pre-PR self-check table below. Reuse the current cell-4 materializer; do not add another materialization mechanism.

## Devserver-simplicity pre-PR self-check

| added element | concrete failure it handles (observed) | existing mechanism checked (file:line) and why it is not enough | kept / deleted |
|---|---|---|---|
| Current handler pin + exact embedded source | Main cell 4 pins old blob `7c12...` and embeds a 188-line handler without the accepted async screening export; current main blob is `b397...` (209 lines) | Notebook cell 4 `RKB_GOOGLEAI_SOURCE_PINS` / `RKB_GOOGLEAI_SOURCE_TEXT` already materialize and hash-check both runtime paths; they currently materialize the stale source correctly, so no new loader is needed | Keep the existing materializer and two paths; update only the stale entry |
| Export assertion in the existing test | Current test passes with the old copy and does not assert the Main-consumed async helper exists | `tests/test_rkb_google_ai_notebook_materialization.py` imports the flat handler near line 295 but only checks its file path near line 301; the accepted helper test covers the canonical source, not the embedded copy | Keep one assertion in the existing regression; no new test file or new test harness |

Report the exact changed paths, commit/PR/head SHA, added/deleted line counts, exact pytest command/output, merged-main SHA and exact Notebook/test blob readbacks. State separately that no runtime operation occurred.
