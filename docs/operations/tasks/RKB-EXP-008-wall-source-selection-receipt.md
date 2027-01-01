# RKB-EXP-008 — Persist the selected wall-source roster and per-source acquisition outcome

**Task ID:** RKB-EXP-008  
**Problem Key:** screening.gold-corpus.wall-source-selection-receipt  
**Task type:** NOTEBOOK_CODE / P1  
**Status:** DRAFT — the producer is specified and independently testable, but the Main Notebook is currently held by the fresh FIOO-015 r6 one-writer reservation. Do not stage a competing Notebook workspace or claim this task until that writer releases.  
**Role sponsor:** FQO  
**Dependency:** RKB-EXP-004's accepted Main page-capture contract (PR #20, merge `05a96119ba35067c8172e27068a37b7c4a0d4345`; focused 35-row regression already passed). This task produces the missing selection/acquisition provenance consumed by RKB-EXP-004; it does not replace or supersede that task.  
**Target:** `onedayonemasterpiece/rkb-comment@main`; Main kernel `154177798`; `notebooks/main/rkb-vk-comments-monitor.ipynb`; existing `triage-audit.json`; focused regression in `tests/test_rkb_main_prefilter_sequence_capture.py`.

## User-visible outcome

The FQO benchmark owner can determine from an ordinary Main run whether its designated source was in the actual selected wall-source batch, whether that source's first wall request returned a page, failed, or was never attempted, and why the existing 30–50-original sequence callback did or did not run. The information is part of the same-run audit, not a separate operator export.

## Observed failure and root cause

The exact ordinary Main /59 audit was already read from the existing project output: 153,590 bytes, SHA-256 `844028549d19fbbb1d0b4b3c3571ef7aafd71f2e04728a7933224a49a0dc7619`, stable read. Complete bounded searches found no `original_wall_sequence`, `source_sequence`, target owner `-128773382`, or `page_position`. The current EXP-004 packet therefore correctly preserves UNKNOWN: the target might not have been selected, or its first wall request might not have returned a page.

Canonical Main Notebook blob at current main: `f73ecad10c49a241b93d4467fb34ef4cb98d3b78`. Static source trace found:
- `Portfolio.sources(limit)` queries included source rows, sorts by `last_checked`/absolute owner ID, alternates community and profile rows, and returns the selected list.
- `run_preview_cycle()` holds that exact list in local `sources`, but exports only aggregate `monitor_communities_selected` / `monitor_profiles_selected` counts.
- The per-source loop calls `collect_wall()`, while its VK exceptions are reduced to aggregate `errors`, `blocked`, or stop metrics. It does not preserve the owner-specific acquisition outcome.
- `record_wall_page_audit()` is called only after a successful first `wall.get` page and only for the designated owner. Thus the absence of `original_wall_sequence` is not enough to distinguish “not selected” from “selected but no page returned”.

The selected roster and outcome already exist in memory during the ordinary cycle. This is a product-generated evidence gap, not an owner input. No second database reader, separate service, extra VK call, or external source export is needed.

## Minimal implementation

Add a bounded, ordered per-source selection/acquisition record to the existing same-run `triage-audit.json`, built from the existing `sources` list and the existing per-source loop result. Each row should preserve only:
- selection position, numeric `owner_id`, and source `kind`;
- a finite outcome such as page returned, request error, blocked, budget/rate stop, triage stop, or not attempted;
- page count when returned and a safe numeric VK error code / exception class only when already available.

Rows not reached because the current run stopped early must remain visible as not attempted. The target owner must not be forced into the batch. Do not record raw exception messages, request parameters, access tokens, private config values, full source payloads, or unrelated source text. Preserve existing source order and all current selection/rotation behavior.

Use the existing triage audit and same-run output path. Do not introduce a new file, table, queue, registry, persistent operational state, retry, polling, timer, watchdog, selector change, or alternate transport. Keep the existing 35-row original-page capture callback and its acceptance semantics unchanged.

## Distinguishing regression and acceptance

One focused regression, extending the existing test file and reusing its fakes, must demonstrate all of the following in one bounded `run_preview_cycle` case:
1. the returned audit contains the exact ordered selected owner IDs and source kinds;
2. one successful page is marked as returned;
3. a simulated typed wall request failure is attached to the correct owner without preserving its raw message;
4. a later selected row is explicitly not attempted after a stop condition;
5. the source-selection record remains in the same-run audit through the existing sanitizer/export path.

The distinguishing command is:

```bash
pytest -q tests/test_rkb_main_prefilter_sequence_capture.py -p no:cacheprovider -k wall_source_selection_receipt
```

**Line budget:** at most +30 net production lines. Keep the single focused test as small as possible by reusing existing helpers; no new harness or fixture corpus. If the correct minimal behavior does not fit, report the exact deficit rather than exceeding the budget.

## Runtime acceptance

After the code/test change is integrated into canonical main, use only the authorized Main kernel and ordinary cycle. Do not start a duplicate run if an operation is already active. For one terminal ordinary run, read back its exact same-run `triage-audit.json` and confirm:
- the selection list agrees with the actual wall batch used in that run;
- each selected source has one truthful outcome;
- unattempted sources are not represented as fetched;
- the designated owner is either explicitly selected with its request outcome, or explicitly absent from that selected batch;
- no new VK action, database write, or secret exposure occurred.

This task does not itself satisfy EXP-004's 30–50-original denominator; it makes the next EXP-004 decision evidence-based.

## Ownership and dispatch gate

At window start, FIOO-015 r6 had a fresh task claim at Slack `1798814627.059469` and `[CHANGE START]` at `1798814632.282149`, owning the Main Notebook and `tests/test_rkb_google_ai_notebook_materialization.py` scope. The Main Notebook is a single-writer resource even though the intended cell/test diff is separate. This task remains DRAFT until that writer releases and a fresh main/ownership check confirms the Notebook is free. No task claim, Launcher child, selector, source handoff, or runtime action has been started for EXP-007.

## Development executor prompt

Before planning or writing code, read and obey:
https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md

Every executor prompt must repeat the user-visible outcome, observed /59 evidence above, the root cause in `run_preview_cycle()`'s lost per-owner selection/acquisition result, the +30 net production-line budget, the one distinguishing test and exact command, and the non-goals above. It must include the skill's pre-PR self-check table:

| added element | concrete failure it handles (observed) | existing mechanism checked (file:line) and why it is not enough | kept / deleted |
|---|---|---|---|
| per-source selection/acquisition audit rows | Main /59 audit has no selected owner IDs or per-owner wall outcome, so EXP-004 cannot distinguish selection absence from a failed first wall request | `Portfolio.sources()` returns the exact list, but `run_preview_cycle()` records only per-kind totals and aggregate errors; page callback runs only after a successful target wall response | Keep only the bounded same-run audit output; delete/omit raw messages, new state, retries, source-selection changes and separate stores |

The PR description must also report the exact net production-line delta versus the +30 budget, what was deliberately not added, what was deleted, and how the FQO owner sees the result in a real Main same-run audit. No PR is authorized until the task is READY and its writer gate is clear.
