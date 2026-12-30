# RKB-EXP-006 — Prepare the 35-row synthetic wall-page fixture for Main pre-filter capture

**Task ID:** RKB-EXP-006  
**Problem Key:** screening.gold-corpus.main-prefilter-sequence-regression-fixture  
**Task type:** SUPPORTING_CODE  
**Priority:** P1  
**Status:** IN_PROGRESS — the isolated tests-only child was delivered and model-started; its exact task claim and Launcher/chat receipt are recorded below. Main Notebook/kernel/runtime write remains excluded.  
**Role sponsor:** FQO (corpus and measurement accountability; no FQO role takeover is implied).  
**Dependencies:** None.  
**Related task:** RKB-EXP-004 (the fixture is a prerequisite input to its one distinguishing behavioral test).  
**Canonical repository:** onedayonemasterpiece/rkb-comment, default branch main.

## Owner-visible result

A deterministic, reusable synthetic wall-page input that lets RKB-EXP-004's later behavioral regression exercise one native page of 35 ordered posts and mixed outcomes without a live VK request, model call, or quota change. The fixture is test data only; it is not a corpus sample, product output, or runtime acceptance.

## Observed failure and root cause

RKB-EXP-004 requires one distinguishing test over a 35-post source-native wall page. Current canonical `tests/` contains only `tests/test_rkb_opencode_mcp_server.py` and `tests/fixtures/rkb_search_konigsberg.json`; complete read/search of those two files found no `collect_wall`, `record_post_audit`, or monitor-page fixture. The existing Main source evidence in RKB-EXP-004 records a per-source full-text audit budget of one, ID-only `new_pending` rows after the budget, and no page/within-page position in current audit rows.

**Who notices / how often:** the owner and FQO reviewer, when the initial source-complete calibration corpus is built and its capture behavior is regression-tested.

**Root:** no reusable offline input currently represents the source-native page and expected per-row disposition contract needed by EXP-004's required 35-row test. This task supplies only that input; the parent task remains responsible for exercising the real Main `collect_wall`/audit path.

## Exact scope and targets

Create only:
- `tests/fixtures/rkb_main_prefilter_sequence_page_35.json` — one synthetic wall-page response with exactly 35 ordered posts, full synthetic text, native owner/post IDs, date and the attachment/repost fields the current source actually reads. Keep expected capture metadata and expected per-row dispositions in a separate fixture section, not mixed into source API items.
- `tests/test_rkb_main_prefilter_sequence_fixture.py` — one small pytest assertion that the fixture itself is structurally complete: 35 entries, 35 unique native post IDs, one source owner, contiguous fixture sequence positions 0–34, non-empty original text, and 35 explicit dispositions including deterministic prefilter outcomes, processed keep/review/exclude examples, and `NOT_PROCESSED` rows.

Before choosing raw API fields, inspect the pinned Main source read-only through the supported official Kaggle CLI route: `project="rkb-comment"`, profile `zigomaro`, source pull only for the already-terminal Main `/41` Notebook into this task's own handoff path using `-p`. The known reference pin is Notebook SHA-256 `eaed5dd1a888400b0d528c29bcfdee874d7f0bdde87924cb4d4194c7bf48d62e` (413,173 bytes); metadata SHA-256 `de298aec2a8ab3e1704556b12306fcc6c50aa87f8a6a0e66fd5a095f42a0a8ed`. These are schema-reference evidence only, not a claim that /41 is the current Main source. Do not query, pull, push, run, cancel or poll Main `/42`; it is a separate active operation. Re-read no other Notebook. If the raw source shape differs from this description, follow the source and record the precise shape; do not invent fields.

Use the existing pytest/JSON-fixture convention in `tests/test_rkb_opencode_mcp_server.py`. Keep source-page order as supplied; do not sort by post ID or predicted quality. Use only obviously synthetic post IDs/text. The fixture must not contain credentials, tokens, private URLs, real post text, or actual personal data.

## Acceptance

1. Both exact target paths above are the only changed paths.
2. Fixture contains exactly 35 synthetic source items with unique native IDs, source identity, original text and the actual raw fields used by the source.
3. Expected outcomes are a separate sidecar and account for all 35 rows exactly once, including at least one each of deterministic-prefilter exclusion, processed keep, processed review, processed exclude, and `NOT_PROCESSED`.
4. `pytest -q tests/test_rkb_main_prefilter_sequence_fixture.py` passes; report the exact command and output.
5. The task report explicitly says this validates fixture integrity only. It does **not** substitute for EXP-004's later distinguishing test that must execute the real Main capture path against the 35-row page and verify actual capture/disposition behavior.

## Line budget and development-simplicity requirement

Production-code budget: **0 lines**. Test-code budget: **100 lines maximum**. Keep the fixture compact and data-only. If the exact source contract requires a larger test, report the measured line deficit instead of silently exceeding the budget.

Before planning or writing code, read and obey:  
https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md

This task's person-level outcome, observed evidence and root cause are stated above. Reuse the existing test convention; add no import/runtime abstraction to production.

## Explicit non-goals and safety

- No Main Notebook edits, kernel push/run, Kaggle `/42` status read, retry, cancellation or output readback.
- No VK calls or writes; no provider/model requests; no inference spend or quota change.
- No PostgreSQL/SQL/SQLite/DB/Dataset writes; no source registry, crawler, filter, UR-025, monitor budget or checkpoint changes.
- No new production helper, capture path, service, queue, state, flag, retry, poll, timer, watchdog, controller, transport, MCP/HTTP bridge or cross-kernel mechanism.
- No reuse or entry into the Main-007 handoff; use only this task's own isolated Source Handoff.
- No PR merge, deployment, secret access, ACL change or destructive cleanup. Preserve all unrelated dirty/untracked work.

## Pre-PR self-check

| added element | concrete failure it handles (observed) | existing mechanism checked (file:line) and why it is not enough | kept / deleted |
|---|---|---|---|
| 35-row JSON fixture | EXP-004's required 35-post mixed-outcome input does not exist in current tests; the tests tree has no Main wall-page fixture | `tests/test_rkb_opencode_mcp_server.py` and `tests/fixtures/rkb_search_konigsberg.json` use the closest existing JSON-fixture convention but cover only CLI/MCP evidence, not Main wall capture | Keep one synthetic page only; no second data source |
| Fixture-integrity pytest | No test currently validates the 35-item fixture or a complete disposition sidecar | Existing tests exercise the OpenCode→CLI adapter, not source-native wall-page shape or capture expectations | Keep one bounded fixture-shape assertion; no production code |

Report net production lines (must be 0), test lines vs 100-line budget, the exact pytest result, what was deliberately not added, and the commit/diff identity. This task does not claim Main runtime acceptance or EXP-004 behavioral acceptance.


## Confirmed Launcher child start — 2026-12-30T19:41Z

- Exact task claim: Slack `1798659594.752829` in active root `C0C8RT9JB2P / 1798653918.246599`.
- Request/workspace key: `rkb-exp006-35row-fixture-20261230-1937z-01`; Launcher job `4fedffeb-b02c-40fd-a0d2-51539e3fa8b3`; created `2026-12-30T19:40:46.712Z`; model started `2026-12-30T19:41:39.777Z`; delivery `sent`; execution `started`; chat `6b355e68-479c-83eb-95c4-c92fc33ae633`; device `desktop` / Маяк.
- Isolated handoff `src_0ec0a642399467f5f21db224`, exact base `339f22dceba4e2d0d249bc34542c8e4c9835f737`; exclusive targets remain only `tests/fixtures/rkb_main_prefilter_sequence_page_35.json` and `tests/test_rkb_main_prefilter_sequence_fixture.py`.
- This is a confirmed task start, not code/test acceptance. No handoff inspection, file edit or test was performed by the sponsor in this window; preserve the child as sole writer until its CHANGE RESULT/relinquish.
