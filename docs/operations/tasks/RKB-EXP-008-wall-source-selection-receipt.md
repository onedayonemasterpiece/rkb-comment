## R8 DISPATCH RECEIPT — 2027-01-02 — per-task CAS verified; Launcher accepted queue entry

- Unique request_id: `rkb-exp008-wall-source-receipt-r8-main-15d7b997-01`.
- Per-task CAS: registry update committed `c9f33fc0b9de845b07054d8499511fc35780c5e4`; new registry blob `8b6374948f1d374438ea3cff62fd9e10be46622e`. Follow-up no-ref fetch read the exact row as `DISPATCHED` with this request_id and the r8 Source Handoff selector before send.
- Task-specific claim in active Slack root `C0C8RT9JB2P / 1798903212.713849`: message `1798911480.092769`.
- `chatgpt_start` accepted this request_id as Launcher job `5d936517-aa45-4243-bc7a-7e6309918fd4`, created `2027-01-02T17:38:36.080Z`; returned `status=queued`, `execution=not_started`, `chat_id=null`, `device=Маяк`. This is QUEUED only; model start/delivery has not yet been claimed or read back. Do not resend while queued/claimed/sent.
- Child prompt includes exact r8 handoff/workspace/base, skill URL, observed /59 and /62 output gap, root cause, exact two-path write set, +30 production-line cap, required distinguishing pytest, explicit non-goals and the mandatory pre-PR self-check table. Child owns source/test/PR/merge/main-blob acceptance; Main runtime is explicitly out of scope.

---
## CURRENT OVERRIDE — 2027-01-02 — RKB-EXP-008 r8 staged from latest main after doc-only advancement

The r7 base-only handoff was preserved, but canonical main advanced after it was staged. Before sending any child, this task now uses a fresh r8 handoff from the then-current main. No predecessor is migrated, copied, edited or cleaned.

**r7 predecessor retained**
- Workspace key: `RKB-EXP-008/attempt-r7-main-4558d049`; selector `handoff:src_1844161e4bfdde2ab1ec0098`; exact base `4558d049455b8f7bf57a0c8b55b1a118ccf03546`; stage operation `op_e6be20f6f675bb09290a2853`.
- It remains clean, inactive, process-scan complete, referenced, zero changes. It is not the selected executor workspace.

**Latest-main discriminator**
- GitHub `main` had advanced to `15d7b997dc7028464819a83da9e8920f649eb54b` (three commits beyond `4558d049`). GitHub compare showed exactly three changed paths: `docs/operations/IMPLEMENTATION_TASKS.md`, `docs/operations/task-goal-review/REVIEW_WORKLOG.md`, and this task packet. Neither Notebook nor focused test changed.
- The exact current target blobs were read: Notebook `13732c4e00529a49b756611dddc94dd9cb7a2501`; focused test `0f78f4c5fcec5ef64ab7e607a19952ba9566efb1`.
- A project-scoped `git_fetch(remote=origin, branch=main)` fetched `15d7b997dc7028464819a83da9e8920f649eb54b` without updating the checkout: operation `op_b16e39cc351a1e869555953e` (`checkout_updated=false`).

**Fresh r8 attempt — selected executor workspace**
- Stable Task ID: `RKB-EXP-008`; Problem Key: `screening.gold-corpus.wall-source-selection-receipt`.
- Workspace key: `RKB-EXP-008/attempt-r8-main-15d7b997`.
- Source Handoff: `handoff:src_814dd3b9c9a664594bbd2274`.
- Exact base: `15d7b997dc7028464819a83da9e8920f649eb54b`.
- Stage request key: `rkb-exp008-stage-r8-main-15d7b997`; operation `op_b78343bfc58dc6ad86f5c94e`. The initial client call returned an internal error, but `recovery_snapshot` found this exact operation completed and one `operation_get` read confirmed `status=ok`, `baseOnly=true`, `changedFiles=[]`, and empty-patch SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
- Exact `source_handoff_list` readback: `src_814dd3b9c9a664594bbd2274` exists, inactive, clean, process-scan complete, HEAD referenced, currentChangeCount=0. r7, r6 and the old dirty candidate remain separately preserved; in particular `src_b45c0e8df11149bdda54e62a` remains `cleanupSafe=false` and untouched.
- The selected child must use only this r8 handoff. Do not copy/migrate any previous patch; previous candidates remain unaccepted.

**Class-A implementation contract — unchanged**
The user-visible result is a truthful same-run ordered record of which configured wall sources were selected and what happened for each, so an absent target can be distinguished from a selected source whose first wall request failed or was never attempted.

Observed producer gap: Main /59 and /62 audits contain no selected owner IDs, original wall sequence/page position or per-owner request outcome. `Portfolio.sources()` already returns the selected list and `run_preview_cycle()` retains it, but the current export contains only aggregate per-kind counts/acquisition errors; the existing page audit callback is invoked only after a successful wall response. This prevents distinguishing “not selected” from “selected but request failed / stopped / not attempted.” This is a product-generated evidence gap, not an owner-export prerequisite.

Root cause: the existing acquisition path never exports the selected roster and its per-source terminal outcome into the existing same-run audit. Reuse that path; do not change source selection, rotation or request ordering.

Exact write scope remains only:
1. `notebooks/main/rkb-vk-comments-monitor.ipynb` — the existing `run_preview_cycle()` selected-source list / per-source wall acquisition / same-run `triage-audit.json` path.
2. `tests/test_rkb_main_prefilter_sequence_capture.py` — one focused regression using the existing fakes.

Persist a bounded ordered receipt in the same-run `triage-audit.json`. Each selected-source row records selection position, numeric owner ID, source kind and one finite truthful outcome: page returned, request error, blocked, budget/rate stop, triage stop or not attempted. Include page count only when a page was returned; include only an already-available safe numeric VK error code or exception class, never raw exception text. Preserve existing source order and rotation. Do not force the target source into the batch. Keep EXP-004's existing 35-row original-page capture callback and its acceptance semantics unchanged.

**One distinguishing regression / required command**
```bash
pytest -q tests/test_rkb_main_prefilter_sequence_capture.py -p no:cacheprovider -k wall_source_selection_receipt
```
The test must prove exact ordered selected owner IDs/kinds; page returned; a typed wall failure attached to the correct owner without raw error text; a later source after stop marked not attempted; and the receipt surviving the existing audit sanitizer/export path.

**Line budget:** at most +30 net nonblank production lines. Reuse existing helpers and the existing audit path. If the required behavior cannot fit, report the exact deficit; do not exceed the budget.

**Development skill (mandatory before planning or code):**
https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md

Executor prompt must include the user-visible outcome, observed /59 and /62 evidence gap, root cause above, +30 net production-line budget, the one distinguishing test, explicit non-goals and this pre-PR self-check table:

| added element | concrete failure it handles (observed) | existing mechanism checked and why it is not enough | kept / deleted |
|---|---|---|---|
| ordered per-source selection/acquisition rows in the existing same-run audit | /59 and /62 audits contain no selected owner IDs or per-owner wall outcomes, so they cannot distinguish target absent from first wall request failing | `Portfolio.sources()` already returns the selected list and `run_preview_cycle()` holds it, but only aggregate per-kind counts/errors are exported; `audit_page` runs only after a successful wall response | Keep only bounded rows in the existing audit; delete/omit raw exception text, new stores/state, source-selection changes, retries and extra readers |

**Explicit non-goals:** no second database reader, separate service/store/table/queue/registry, selector or rotation changes, forced target selection, retries, polling, timers, watchdogs, new transport, provider/model/controller calls, Kaggle push/run/cancel, SQL/DB/Dataset/SQLite access, VK read/write, secrets, or changes to EXP-004's 35-row callback. No Main runtime acceptance is claimed by this code slice; runtime remains a separate authorized operation.

The child owns its own SHA-pinned PR, exact-head checks, normal merge to current canonical main, and tested-main blob verification. Do not claim source/test acceptance until the required test and PR evidence exist; do not claim Main runtime acceptance from offline tests.

---
## CURRENT OVERRIDE — 2027-01-02 — RKB-EXP-008 r7 clean current-main restart after pre-edit delivery block

The previous r6 Launcher child is terminal and did not begin source editing. Preserve all prior task and attempt identities; this is a fresh physical attempt for the same stable Task ID and Problem Key, not a new task.

**r6 terminal disposition**
- request_id: `rkb-exp008-wall-source-receipt-20270102T1853EET-r6-e4b7aee`
- Launcher job/chat: `918e0d55-d27f-487f-a096-f7da9a44b1ff` / `6b392c7a-2aa8-83eb-a37d-9dd7adeac5e3`
- Launcher status: `sent`; `model_status=blocked`; `execution=blocked`; model finished `2027-01-02T17:03:58.451Z`.
- Child result/handoff: active Slack root `C0C8RT9JB2P / 1798903212.713849`, message `1798909433.049369`.
- No source edits, test executions, branch, PR, merge or runtime operation. Exact r6 handoff `src_be0b07f59a5fd165a289ca69` remains present, inactive, clean and unchanged at its old base `e4b7aee2c9a2ecaea89d1b08c82f87479b12cfcd`. Do not reuse, migrate, edit or clean it.
- Two earlier r6 `migrate_source_handoff` operations, `op_b3687e974baf3326833d0ff3` and `op_4f67ee2861766c679250af42`, remain recorded as `outcome_unknown` with error `source handoff is not bound to this project and task key`. Each was read once with `operation_get`; neither operation is replayed. The exact handoff listing still shows r6 unchanged and clean. Preserve these operation IDs and disposition.

**Fresh r7 attempt — exact current-main pin**
- Canonical GitHub `main` at staging: `4558d049455b8f7bf57a0c8b55b1a118ccf03546`.
- A project-scoped `git_fetch(remote=origin, branch=main)` made that exact commit available in the local repository without updating the canonical checkout: operation `op_666fdd4a6435a4c703b88522`, `checkout_updated=false`.
- Stable Task ID: `RKB-EXP-008`; Problem Key: `screening.gold-corpus.wall-source-selection-receipt`.
- New workspace key: `RKB-EXP-008/attempt-r7-main-4558d049`.
- New Source Handoff selector: `handoff:src_1844161e4bfdde2ab1ec0098`.
- Stage operation: `op_e6be20f6f675bb09290a2853`; empty patch SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`; `changedFiles=[]`; `baseOnly=true`.
- Exact readback from `source_handoff_list`: workspace exists, inactive, process scan complete, clean, HEAD referenced, zero current changes. The previous r6 handoff and old dirty candidate remain separate and preserved. No file was copied from an older candidate.
- This is a fresh current-main implementation attempt. The task lifecycle is READY for this code/test slice; no product/runtime acceptance is implied. A unique Launcher request ID will be written to the canonical registry only by the per-task CAS winner before `chatgpt_start`.

**Class-A implementation contract — unchanged**
The user-visible result is a truthful same-run ordered record of which configured wall sources were selected and what happened for each, so an absent target can be distinguished from a selected source whose first wall request failed or was never attempted.

Observed producer gap: Main /59 and /62 audits contain no selected owner IDs, original wall sequence/page position or per-owner request outcome. `Portfolio.sources()` already returns the selected list and `run_preview_cycle()` retains it, but the current export contains only aggregate per-kind counts/acquisition errors; the existing page audit callback is invoked only after a successful wall response. This prevents distinguishing “not selected” from “selected but request failed / stopped / not attempted.” This is a product-generated evidence gap, not an owner-export prerequisite.

Root cause: the existing acquisition path never exports the selected roster and its per-source terminal outcome into the existing same-run audit. Reuse that path; do not change source selection, rotation or request ordering.

Exact implementation scope remains only:
1. `notebooks/main/rkb-vk-comments-monitor.ipynb` — the existing `run_preview_cycle()` selected-source list / per-source wall acquisition / same-run `triage-audit.json` path.
2. `tests/test_rkb_main_prefilter_sequence_capture.py` — one focused regression using the existing fakes.

Persist a bounded ordered receipt in the same-run `triage-audit.json`. Each selected-source row records selection position, numeric owner ID, source kind and one finite truthful outcome: page returned, request error, blocked, budget/rate stop, triage stop or not attempted. Include page count only when a page was returned; include only an already-available safe numeric VK error code or exception class, never raw exception text. Preserve existing source order and rotation. Do not force the target source into the batch. Keep EXP-004's existing 35-row original-page capture callback and its acceptance semantics unchanged.

**One distinguishing regression / required command**
```bash
pytest -q tests/test_rkb_main_prefilter_sequence_capture.py -p no:cacheprovider -k wall_source_selection_receipt
```
The test must prove exact ordered selected owner IDs/kinds; page returned; a typed wall failure attached to the correct owner without raw error text; a later source after stop marked not attempted; and the receipt surviving the existing audit sanitizer/export path.

**Line budget:** at most +30 net nonblank production lines. Reuse existing helpers and the existing audit path. If the required behavior cannot fit, report the exact deficit; do not exceed the budget.

**Development skill (mandatory before planning or code):**
https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md

Executor prompt must include the user-visible outcome, observed /59 and /62 evidence gap, root cause above, +30 net production-line budget, the one distinguishing test, explicit non-goals and this pre-PR self-check table:

| added element | concrete failure it handles (observed) | existing mechanism checked and why it is not enough | kept / deleted |
|---|---|---|---|
| ordered per-source selection/acquisition rows in the existing same-run audit | /59 and /62 audits contain no selected owner IDs or per-owner wall outcomes, so they cannot distinguish target absent from first wall request failing | `Portfolio.sources()` already returns the selected list and `run_preview_cycle()` holds it, but only aggregate per-kind counts/errors are exported; `audit_page` runs only after a successful wall response | Keep only bounded rows in the existing audit; delete/omit raw exception text, new stores/state, source-selection changes, retries and extra readers |

**Explicit non-goals:** no second database reader, separate service/store/table/queue/registry, selector or rotation changes, forced target selection, retries, polling, timers, watchdogs, new transport, provider/model/controller calls, Kaggle push/run/cancel, SQL/DB/Dataset/SQLite access, VK read/write, secrets, or changes to EXP-004's 35-row callback. No Main runtime acceptance is claimed by this code slice; runtime remains a separate authorized operation.

The child owns its own SHA-pinned PR, exact-head checks, normal merge to current canonical main, and tested-main blob verification. Do not claim source/test acceptance until the required test and PR evidence exist; do not claim Main runtime acceptance from offline tests.

---

## CURRENT OVERRIDE — 2027-01-02 — fresh-main RKB-EXP-008 implementation attempt

The prior implementation candidate `handoff:src_b45c0e8df11149bdda54e62a` remains preserved and unaccepted. Its 668,001-byte Notebook diff is truncated/redacted (130,355 bytes returned, `complete=false`), so the embedded source hunk and the required +30 net production-line cap were not independently verified. Do not copy, migrate, merge, edit or clean that candidate. The earlier empty handoffs `src_9c7d09fa750e026038848f32` (base `df6edbcea2b3599a791477d2df50d59baa2e0f10`) and `src_04d04dc548f785c24c8a1385` (base `f3fa606a906a3ba25c5a9ccc48b3612e246efa0c`) are also preserved as base-only attempts; neither contains source changes.

A fresh clean attempt for this same stable Task ID is staged from current canonical `main`:
- request_id: `rkb-exp008-wall-source-receipt-20270102T1853EET-r6-e4b7aee`
- workspace_key: `RKB-EXP-008/20270102T1853EET-r6-e4b7aee`
- Source Handoff: `handoff:src_be0b07f59a5fd165a289ca69`
- base / main at staging: `e4b7aee2c9a2ecaea89d1b08c82f87479b12cfcd`
- stage operation: `op_13b60d76f5ccec8475a7c1f9`
- starting patch: empty; changed files: none.

This is a new physical attempt for the existing Problem Key `screening.gold-corpus.wall-source-selection-receipt`, not a new task. The previous child explicitly released this task at Slack `1798853420.000829`; no active EXP-008 child claim was found in the latest live-root read. FQO remains the role sponsor; this executor does not take the FQO role. Set lifecycle to READY for this fresh source/test attempt; do not claim product/runtime acceptance.

**Implementation contract for this attempt:** from the current `run_preview_cycle()` selected `sources` list and its existing per-source loop, persist a bounded ordered receipt in the same-run `triage-audit.json`. Each selected source row must record selection position, numeric owner ID, source kind and a finite truthful outcome (page returned, request error, blocked, budget/rate stop, triage stop, or not attempted); include page count when returned and only an already-available safe numeric VK error code or exception class. Preserve source order and current selection/rotation behavior. Do not force the target source into the batch. Keep the existing 35-row original-page capture callback and its acceptance semantics unchanged.

**Distinguishing regression:** in one bounded `run_preview_cycle` test using existing fakes, prove exact ordered selected owner IDs/kinds; a successful page is marked returned; a typed wall failure is attached to the right owner without its raw message; a later source after a stop is explicitly not attempted; and the receipt survives the existing audit sanitizer/export path. Exact command:

```bash
pytest -q tests/test_rkb_main_prefilter_sequence_capture.py -p no:cacheprovider -k wall_source_selection_receipt
```

**Line budget:** at most +30 net nonblank production lines. Reuse existing helpers and the existing audit path. If the required behavior cannot fit, report the exact deficit; do not exceed the budget.

**Development skill:** before planning or writing code, read and obey https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md. The executor prompt must repeat the user-visible outcome, observed /59 and /62 output gaps, the root cause in the selected-list/per-source exception path, this line budget, the one distinguishing test, and the explicit non-goals below. Include this pre-PR self-check table:

| added element | concrete failure it handles (observed) | existing mechanism checked and why it is not enough | kept / deleted |
|---|---|---|---|
| ordered per-source selection/acquisition rows in the existing same-run audit | /59 and /62 audits contain no selected owner IDs or per-owner wall outcomes, so they cannot distinguish target absent from first wall request failing | `Portfolio.sources()` already returns the selected list and `run_preview_cycle()` holds it, but only aggregate per-kind counts/errors are exported; `audit_page` runs only after a successful wall response | Keep only bounded rows in the existing audit; delete/omit raw exception text, new stores/state, source-selection changes, retries and extra readers |

**Non-goals:** no second database reader, separate service/store/table/queue/registry, selector or rotation changes, forced target selection, retries, polling, timers, watchdogs, new transport, provider/model/controller calls, Kaggle push/run/cancel, SQL/DB/Dataset/SQLite access, VK read/write, secrets, or changes to EXP-004's 35-row callback. The child owns only `notebooks/main/rkb-vk-comments-monitor.ipynb` and `tests/test_rkb_main_prefilter_sequence_capture.py` in this isolated handoff, focused tests, its own SHA-pinned PR, normal merge and tested-main blob verification. No Main runtime acceptance is claimed by this code slice; runtime remains a separate authorized operation.

---

## CURRENT CLASS-C RESULT — 2027-01-02T14:54Z — correct relative reader confirmed; Notebook diff remains truncated

Task-lane window/job `67c8445f-d789-4353-b906-343acc3b45fc`; task claim Slack `1798901669.800589`; canonical root `C0C8RT9JB2P / 1798653918.246599`.

This is a new bounded read attempt, not a repeat of the rejected absolute-path read:

- Canonical `source_handoff_list` identifies `src_b45c0e8df11149bdda54e62a` as present, inactive, process scan complete, unclean with exactly two unique changes, and `cleanupSafe=false`. Preserve the exact handoff; no cleanup or modification.
- The supported project-relative `read_text` now reaches `notebooks/main/rkb-vk-comments-monitor.ipynb`. Exact worktree file identity remains SHA-256 `8bc32695dbaf352fdb7f19d6e774e18ef1059b6fea0ebf250e3ee16949845fd1`, 668,001 bytes, base/HEAD `c9666a40e8245b720e1ec09245aee795b607f5e3`. The bounded line read reaches the large cell-1 JSON-escaped source line, but ends with `incomplete_reason=byte_limit`; no byte-offset continuation is exposed.
- `project_probe.diff(base=<exact base>, target=WORKTREE, path=<Notebook>)` identifies the correct changed path but returns 130,355 bytes with `complete=false`, `truncated=true`, `redacted=true`. The earlier `target=HEAD` form resolves base and target to the same SHA and is not a worktree diff.
- The same WORKTREE diff on `tests/test_rkb_main_prefilter_sequence_capture.py` is complete and unredacted: 166 added lines, zero removed, with the candidate test SHA-256 `e873348211a3221c132dd0c18dd756fb2c53be833c861d8ebe504d73c75ec3b7`. The 386-line test includes a deterministic three-source receipt case: page returned, VK rate-stop, and not-attempted; it asserts raw error text is excluded from exported audit. This is source/test review only, not a test execution.
- Bounded content search finds the audit callback in Notebook cell 6 at lines 879/898: `record_wall_source_selection` stores `wall_source_selection_receipt` and is passed as `audit_wall_source_selection`. It does not expose the full embedded `VK_MONITOR_SOURCE` body.

**Disposition:** retain `RKB-EXP-008=IN_PROGRESS`. The exact embedded-source hunk, full scope, and <=30 net nonblank production-line acceptance remain UNKNOWN because the supported diff/read responses truncate or redact the single large Notebook cell. Do not mark READY, merge, or dispatch a runtime operation from this partial review. No tests, source writes, PR changes, Kaggle/provider/DB/Dataset/SQLite/SQL/VK operations, or cleanup occurred.

**Next discriminator:** use an already-authorized bounded byte-stream or in-memory parser on this exact saved handoff and exact base/current Notebook to extract the complete embedded source, compare source-level nonblank lines, and confirm the only production change is the specified source-selection receipt. Do not repeat the absolute-path read or the same capped WORKTREE diff. If no supported byte-range/parser route exists, preserve UNKNOWN and leave the attempt untouched.

---

## CURRENT OVERRIDE — 2027-01-02T11:04Z — raw-diff reviewer released; embedded source hunk and production-line budget remain UNKNOWN

This supersedes only the prior instruction to await the raw-diff reviewer. Candidate contents, <=30 net production-line cap, task lifecycle and Main writer ownership are unchanged.

**Claim, release, exact disposition**
- Task-only reviewer job `2cec655d-b255-47a9-95cc-5c4f03c811b4`; claim Slack `1798887263.456399`; release/result `1798887509.556529` / `1798887756.982779`.
- Test-file diff and changed-path inventory verified: 166 additions, zero deletions. The full embedded `VK_MONITOR_SOURCE` raw hunk was not reviewed because the 668,001-byte Notebook serializes it on one JSON line and bounded text read truncates it. The inherited `+30 net production lines` was explicitly not independently revalidated. Raw-source scope and budget remain UNKNOWN; do not claim acceptance.
- Prior callback-contract review (runner lines around 879/898, same-run audit/export) is separate and does not substitute for the omitted raw hunk review.

**Preserved candidate**
- Selector `handoff:src_b45c0e8df11149bdda54e62a`; exact base `c9666a40e8245b720e1ec09245aee795b607f5e3`; path `/home/dev/.local/share/openai-codex-mcp/handoffs/src_b45c0e8df11149bdda54e62a/worktree`.
- `source_handoff_list` at `2027-01-02T11:00:36.737639Z`: workspace exists, inactive, process scan complete, unclean, head referenced, two unique changes, not subsumed, `cleanupSafe=false`.
- `worktree_compare` completed `11:01:33.580491Z`: candidate HEAD remains base; two modified files, no untracked. Notebook raw blob `2af2b8f141574115145792d1bf4d87923d632ca4`, SHA-256 `8bc32695dbaf352fdb7f19d6e774e18ef1059b6fea0ebf250e3ee16949845fd1`, 668,001 bytes. Test raw blob `6c8e63e194833999bff01cfcff06ac8f911ef988`, SHA-256 `e873348211a3221c132dd0c18dd756fb2c53be833c861d8ebe504d73c75ec3b7`, 14,776 bytes. Compare target was local observed `origin/main=e4e9921fdfa08c45cd39731cbe902c98e49681e9`, not a current GitHub-main full-source diff. Preserve unchanged.
 
**Next exact discriminator — same task, read-only**
- Make a new TASK-only claim against the same Problem Key and saved selector; no new candidate, implementation child, or project-role takeover.
- JSON-parse the exact candidate `.ipynb` in memory, extract the cell/source string containing `VK_MONITOR_SOURCE`, compare it with the same cell in the pinned base/current target Notebook, and emit bounded hunks plus exact added/deleted nonblank production-line counts and any out-of-scope paths. Do not rewrite/reserialize the Notebook, write temporary project files, run the product Notebook, call providers, or touch Kaggle/DB/Dataset/SQLite/SQL/VK.
- Keep the already-verified test diff (166 additions/0 deletions); no repeat test run solely for this review. A passing review must prove <=30 net production lines and specified source-roster/acquisition-receipt-only scope. If supported tools cannot read the exact saved worktree, report the exact access/tool limitation and preserve UNKNOWN. Do not mark READY.
- After this discriminator passes, Main integration still requires explicit release of original FIOO-020 work item `work_8588c74fb04618fcdfd2f696`, rev 6 / HEAD `ec405490f6459f2c4c757afde2d2d0ce1f6410b4`, reserving the Notebook and `tests/test_rkb_opencode_model_pool_history.py`. Role release is not work-item release.

**Main and FIOO-020 reconciliation**
- Global Driver RESULT `1798887534.944169`: kernel 154177798 returned `KernelWorkerStatus.COMPLETE`; lastRunTime `2027-01-01T20:08:07.500000`; last known /62 inner run `rkb-vk-monitor-20270101T201045Z`. Main is not RUN-READY only because the exact work item above remains reserved. No new run/push or product side effect.
- FIOO-020 remains BLOCKED: validator work `work_dbcb73a9c74152638932b35e` active/unverified; shared suites 45/647 passed and PR #205 merged, but serving runtime rejects `remote_finish`, loaded PR #204 identity and real concurrent two-work_id recovery remain UNKNOWN. No restart while Mayak persistent-goal and Fregat book-import work are active.
- FIOO role release `1798887193.309689` and Global Driver result/release `1798887534.944169` do not release the reserved Main work item.

---
## CURRENT OVERRIDE — 2027-01-02T10:47Z — source contract review complete; Main integration remains gated

This supersedes only the earlier statement that the candidate's source-content/callback review remained outstanding. It does not change the task lifecycle, the +30 net production-line budget, the one-writer rule, the EXP-004 denominator, or Main runtime acceptance.

**Bounded review and exact candidate.** Task-lane window/job `b39495c3-fcea-424c-aa1f-72e4f57b6b02`; [TASK CLAIM] Slack `1798885976.625239`; explicit read-only [TASK RELEASE] `1798886432.081969`; completed result `1798886434.288259`. The claim owned only the preserved inactive selector `handoff:src_b45c0e8df11149bdda54e62a`; it entered no Main writer, kernel, or runtime scope. The candidate contains exactly two modified paths versus its pinned base `c9666a40e8245b720e1ec09245aee795b607f5e3`, with 128 files same-as-target and zero untracked files. Candidate Notebook SHA-256 `8bc32695dbaf352fdb7f19d6e774e18ef1059b6fea0ebf250e3ee16949845fd1` (668,001 B); focused test SHA-256 `e873348211a3221c132dd0c18dd756fb2c53be833c861d8ebe504d73c75ec3b7` (14,776 B). The selector remains inactive and `cleanupSafe=false`; preserve it unchanged.

**Source/callback contract observed.** The exact 386-line test was read. The candidate Notebook's source was scanned at 668,001 B; the callback is defined at line 879 and wired at line 898. The wrapper's bounded runner region (lines 810–940) writes `wall_source_selection_receipt` into `triage_audit_rows` and passes it into the existing `run_preview_cycle` same-run audit/export path. The original accepted 35-row capture callback remains wired. The test loads the actual embedded Notebook module and calls its real `run_preview_cycle` using fakes; it asserts ordered owner IDs/source kinds, one page-returned outcome, a typed VK rate-stop code 6 without raw exception text, a later selected source marked not-attempted, and survival through the same-run sanitizer/export. This matches the packet's distinguishing behavioral contract without adding VK calls, persistence, retries, or a parallel store.

**Test and compatibility limits.** Prior child receipts remain inherited evidence only: full focused file `op_88a36bb4a434f37487566862` (2 passed, 2.83 s) and distinguishing case `op_7b2870c95165fd2fb4a5d568` (1 passed). This review ran zero tests. The embedded source's giant line 20 was truncated in the bounded read, and a raw Git patch/diff was not separately reviewed; do not claim a complete diff review. GitHub current Main `f411571fb4328069bdef5c26ed745076cb8fa50e` is 262 commits ahead / 0 behind the candidate base, with 17 changed paths; neither candidate path changed. Current no-ref target blobs remain Notebook `0d8213027c959ade7d418bfd50beb0c1b89df5b8` and test `0f78f4c5fcec5ef64ab7e607a19952ba9566efb1`. This is path-compatibility and source-contract evidence, not integration or runtime acceptance.

**Disposition / next executable action.** Keep `RKB-EXP-008=IN_PROGRESS`; do not promote to READY. The original Main work item `work_8588c74fb04618fcdfd2f696` rev 6 / HEAD `ec405490f6459f2c4c757afde2d2d0ce1f6410b4` remains reserved and unreleased. The current FIOO-only read owner is window/job `243f1085-745f-454c-af3d-c8599200275a`, task claim Slack `1798886673.473359`; its latest Launcher read is `sent / model_status=started / execution=started` (last model report `2027-01-02T10:42:59.781Z)). After that diagnostic resolves and the same original work item is explicitly completed/finished with a read-back release, the Main integrator can recheck fresh Main and ownership, integrate this exact two-file candidate, inspect the raw diff, rerun `pytest -q tests/test_rkb_main_prefilter_sequence_capture.py -p no:cacheprovider -k wall_source_selection_receipt`, and only then attach it to a justified ordinary Main cycle for same-run audit readback. No second implementation child or workspace is needed.

No source, test, Notebook, runtime, task status, PR, kernel, provider, DB/Dataset/SQLite/SQL, or VK mutation occurred in this review. No product acceptance is claimed. Preserve the current handoff and all prior attempt IDs.

---

## CURRENT OVERRIDE — 2027-01-02T09:52Z — exact canonical-main compatibility recheck

**Task-lane window / bounded ownership.** Launcher job `b80495a8-4602-4594-8f3f-348a731e5e89`; task-only [TASK CLAIM RKB-EXP-008] in active root `C0C8RT9JB2P / 1798653918.246599` at Slack `1798883773.305469`. This window claimed only a read-only comparison of the preserved candidate base against the latest GitHub default branch. The prior child explicitly released at Slack `1798853420.000829`; no later EXP-008 claim was present in the root before this bounded claim. No project role, Main Notebook writer, handoff or worktree was taken.

**Exact current-main discriminator.** GitHub `refs/heads/main` readback returned `13870e44d9e6e70d810827d1e001c31566160a23`. `compare_commits(base=c9666a40e8245b720e1ec09245aee795b607f5e3, head=13870e44d9e6e70d810827d1e001c31566160a23)` returned `status=ahead`, `ahead_by=227`, `behind_by=0`, `too_large=null`, with 17 changed paths. None is `notebooks/main/rkb-vk-comments-monitor.ipynb` or `tests/test_rkb_main_prefilter_sequence_capture.py`. A fresh no-ref fetch on the same default branch returned target blobs `0d8213027c959ade7d418bfd50beb0c1b89df5b8` (Notebook) and `0f78f4c5fcec5ef64ab7e607a19952ba9566efb1` (focused test), matching the candidate's recorded base-file pins. The only paths outside the comparison were documentation/registry/plan/worklog/task-packet updates. GitHub compare is the source for commit and changed-path facts; file fetch is the source for current blob identities.

**Decision / limitations.** The preserved two-path candidate remains path-compatible with current canonical main: the 227-commit advance did not modify either target file, so no target-path divergence is evidenced. This is not a raw candidate-diff review, rebase, merge, or runtime acceptance. The actual uncommitted candidate bytes remain in `handoff:src_b45c0e8df11149bdda54e62a`; this window did not enter or rewrite that workspace. Its previous candidate/test SHA-256 values and RED/GREEN/full-file receipts remain as recorded above. Preserve it unchanged; do not clean it.

**Ownership and next action.** The Main Notebook writer remains separately reserved by work item `work_8588c74fb04618fcdfd2f696`; this compatibility result does not authorize an overlapping write. Global Driver owns integration and the Main kernel/runtime acceptance. Keep `RKB-EXP-008` `IN_PROGRESS / NOTEBOOK_CODE / P1`; after an explicit writer release and fresh claim, integrate/rebase the exact two-file candidate on current main, inspect the resulting diff, rerun `pytest -q tests/test_rkb_main_prefilter_sequence_capture.py -p no:cacheprovider`, then attach it to the next justified changed Main cycle with same-run readback. Downstream chain remains EXP-004 capture → EXP-003 corpus validation → EXP-005 blind labels → EXP-002 calibration. No source/test code or candidate files changed in this window; no test ran, no child was dispatched, no PR/commit/merge was made, and no Kaggle/provider/DB/Dataset/SQLite/SQL/VK action occurred. Elapsed time: UNKNOWN (tool outputs do not expose an authoritative start/end duration for the GitHub compare).

---

## CURRENT OVERRIDE — 2027-01-02T09:02Z — candidate exists and has passed focused tests; Main integration remains open

This supersedes only the 2027-01-02T01:25Z statement below that no source diff/test result existed. It does not claim that Launcher execution is independently attested, that the candidate is merged, that Main ran it, or that product acceptance is complete.

**Child lifecycle and exact receipts**
- Exact saved selector: `handoff:src_b45c0e8df11149bdda54e62a`; stable Task ID/workspace key `RKB-EXP-008`; detached HEAD/base `c9666a40e8245b720e1ec09245aee795b607f5e3`; original stage op `op_81292b2f28a1de93b8e45e5a`.
- Child job `b81e1cd4-d67e-4627-a6c7-0c36d6229c62`, request `rkb-exp008-wall-source-receipt-20270102-0059Z-9b1432c3-r1`, chat `6b384da6-dfd8-83eb-a992-c9a20a2e39c3`. TASK CLAIM / CHANGE START: Slack `1798852610.913629`; CHANGE RESULT: `1798853415.333269`; explicit TASK RELEASE: `1798853420.000829`.
- Launcher status remains `sent / execution=unconfirmed / model_action_events=[]`; the child deliberately did not call `chatgpt_report`. Keep this Launcher attestation UNKNOWN. Separately, the child's exact DevCoveer operation receipts and Slack result evidence the candidate and tests below. Do not retry or create another child.
- Two authorized candidate paths only: `notebooks/main/rkb-vk-comments-monitor.ipynb` (668,001 B; SHA-256 `8bc32695dbaf352fdb7f19d6e774e18ef1059b6fea0ebf250e3ee16949845fd1`) and `tests/test_rkb_main_prefilter_sequence_capture.py` (14,776 B; SHA-256 `e873348211a3221c132dd0c18dd756fb2c53be833c861d8ebe504d73c75ec3b7`). Candidate tracked-workspace digest: `bcd0634dd4fdea363b7d0333570f2b2f285551e0056caea019ee3ef0bbe810f9`; staged/untracked/conflict lists empty; exactly these two unstaged paths.
- RED distinguishing test: operation `op_b84d5ca30380e1d049b510c6`, 1 failed / 1 deselected because the receipt key was absent. GREEN: operation `op_7b2870c95165fd2fb4a5d568`, 1 passed / 1 deselected. Full focused file: `op_88a36bb4a434f37487566862`, exit 0, 2 passed in 2.83s. Exact command for the full file: `pytest -q tests/test_rkb_main_prefilter_sequence_capture.py -p no:cacheprovider`.
- Writes: test `op_002f77464db6a09c8a0d635f`; Notebook `op_52243c892e7075fc62aa10ec`. Child reports exactly +30 net production lines (embedded source +26, runner +4), 0 production deletions, +167 test lines. The bounded receipt uses the existing selected `sources` order and existing `collect_wall()` result/error path; preserves page-returned, typed rate-stop (numeric code only), and not-attempted outcomes; survives same-run sanitizer/export. The test also asserts two actual fake wall requests and that raw error text is absent.
- Deliberately not added: persistent state/store/table, retries, extra VK requests, raw exception messages/params/text/payload, worker/queue/timer/gate/recovery, selection/rotation changes, forced target, UR-025 changes, fan-out or VK/DB/Dataset writes.

**Fresh preservation and compatibility readback — 2027-01-02T09:01:36Z**
- Exact selector was re-read through `project_probe`: detached HEAD remains `c9666a40e8245b720e1ec09245aee795b607f5e3`; digest remains `bcd0634dd4fdea363b7d0333570f2b2f285551e0056caea019ee3ef0bbe810f9`; `scan_complete=true`, `changed_during_read=false`; only the two allowed paths are unstaged, with no staged/untracked/conflict paths. Current raw file SHA-256 values match the child result above.
- Current canonical main HEAD: `a410223168e2202df0fd8f0f6abe650ccc6c68f3`; current main Notebook blob remains `0d8213027c959ade7d418bfd50beb0c1b89df5b8`, focused test blob remains `0f78f4c5fcec5ef64ab7e607a19952ba9566efb1`. GitHub compare from the prior compatibility base `ad150d1c0dbc8fe94a62c32f6a14b1dbec7ab97b` to this current head found no change to either EXP-008 target path. The earlier complete `worktree_compare` against `ad150...` showed the only modified-local paths were exactly these two allowed files; candidate remains path-compatible, not integrated.
- The current Notebook diff view was truncated/redacted by the bounded probe, so the full raw Notebook patch was not independently re-read in this sponsor window. Preserve child operation receipts, full focused regression and exact stable file hashes as the available evidence; do not overstate this as a fresh source-level review or Main acceptance.

**FQO role review — no separate task justified**
- Existing graph already covers the entire measurement chain: EXP-001 freezes the corpus/label/denominator and paired-analysis protocol; EXP-004 captures the consecutive pre-filter original-post sequence and attaches decisions/NOT_PROCESSED; EXP-008 adds selected wall-source order and per-source acquisition outcomes; EXP-003 validates/pins the 30–50 source-complete corpus; EXP-005 applies blind dual labels/adjudication; EXP-002 measures paired caller outcomes including stratified false negatives. EXP-006 is only a synthetic fixture; EXP-007 is a protocol extension. No distinct uncovered FQO producer/consumer was demonstrated, so do not create a duplicate task.
- Main /52 audit had 28 post-level records with `send_to_opencode=true` for all 28 (zero post-level prefilter exclusions); its 20 source-sample outcomes (3 exclude / 2 include / 15 review) are not post-level exclusion counts. The synthetic EXP-006 fixture's exclusions do not form a real-world denominator. Main /62 audit (`rkb-vk-monitor-20270101T201045Z`, 143,747 B, SHA-256 `a6a78f27dd006c5bb10a09af887e45d911529e2fbbe0c3efa21b96fec01f18a7`) still has no `original_wall_sequence`, `page_position`, target owner `-128773382`, `raw_wall_item_json` or `NOT_PROCESSED`; source-not-selected versus first-wall-request failure remains UNKNOWN.
- Admissible corpus remains 0/30–50. No precision, recall, false-negative rate, stratified exclusion quality or shortlist precision is estimable yet. No filter/score/threshold/hard-exclusion change is justified. UR-025 remains unchanged: keep / strong history / strong anchor / explicit-implicit-comparison regional relevance / high commentability / media_unverified=false.
- No `FILTER_QUALITY_ROLE.md` exists in the current repository tree (the EXP-001 protocol packet records this). The role contract in the current owner instruction is sufficient for this review; no role-document-only task was created.

**Status and next action**
- Keep `RKB-EXP-008` `IN_PROGRESS / NOTEBOOK_CODE / P1`: the source/test candidate exists and passed focused tests, but it is uncommitted/unmerged; no PR; no changed Main run or same-run audit readback. This is not DONE or filter-value acceptance.
- Global Driver owns review/integration/Main Notebook writer and Main kernel/runtime acceptance. After its fresh single-writer check, integrate the exact preserved candidate against refreshed main, run the focused test on integrated bytes, then one genuinely changed ordinary Main cycle and same-run receipt readback. Only then can EXP-004 produce the complete pre-filter sequence; EXP-003 validates/pins it; EXP-005 labels it; EXP-002 measures the paired outcomes/FNR.
- This FQO review made no Notebook/source/test edits, candidate cleanup, commit, PR, merge, Kaggle push/run/cancel, provider/controller/credential/secret call, SQL/DB/Dataset/SQLite action, VK request/write, deployment or publication. FQO role review does not take Global Driver or its writer scope.

---

## CURRENT OVERRIDE — 2027-01-02T01:25Z — EXP-008 child claimed; execution certainty remains unknown

This supersedes the older DRAFT/pre-dispatch status text below. It does not claim product code, test, Notebook, Main runtime, or acceptance completion.

- Canonical target: onedayonemasterpiece/rkb-comment@main; base main HEAD for this planning correction: ecbb6b888d20ded1e9ff10a6926abe6b4c4026cc; registry state is now IN_PROGRESS.
- Launcher job b81e1cd4-d67e-4627-a6c7-0c36d6229c62, request rkb-exp008-wall-source-receipt-20270102-0059Z-9b1432c3-r1, delivered chat 6b384da6-dfd8-83eb-a992-c9a20a2e39c3. Latest state: sent, execution=unconfirmed, model_action_events=[]; no model start/server receipt is claimed.
- Child-owned TASK CLAIM RKB-EXP-008 + CHANGE START confirmed in the active root at Slack 1798852610.913629. This explicit task claim supports IN_PROGRESS; Launcher execution certainty remains UNKNOWN.
- Stable Task ID/workspace key RKB-EXP-008; selector handoff:src_b45c0e8df11149bdda54e62a; base c9666a40e8245b720e1ec09245aee795b607f5e3; stage op op_81292b2f28a1de93b8e45e5a; tracked workspace digest 264a3862d4a0bc6b347544a3f28f842ca950f1293f8694c070a84c6d92c47ee6. No restage/reset/cleanup.
- Allowed paths only: notebooks/main/rkb-vk-comments-monitor.ipynb and tests/test_rkb_main_prefilter_sequence_capture.py. Preserve the existing source-selection receipt contract, +30 net production-line cap, 35-row capture callback and exact RED/GREEN pytest command. No VK request/target forcing/raw error, new storage/retry, DB/PG/Dataset/SQLite/SQL, provider/controller or secret access, or VK write.
- No source diff, test result, Notebook push/run, PR or acceptance is present. FIOO-015 owns disjoint source/test paths; Global Driver owns Main kernel/runtime integration. FQO sponsor role is not taken over by this planning window.
- Next: reconcile this exact child after its first substantive result and verify the two-path diff and focused regression before changing downstream readiness. No duplicate child or competing Notebook writer.

## CURRENT OVERRIDE — 2027-01-02T00:02:03Z — FIOO-020/Main operation released; FIOO-015 r4 remains unconfirmed

Canonical target: `onedayonemasterpiece/rkb-comment@main`; no-ref main HEAD at reconciliation: `dcc2253bbfb98bcac1c5cde9961abdd192ed22cc`. Registry blob `0575d47fe79aeb4135829a697a140277a5873f1f`; this packet's prior blob `4c433e7466d5292102509888ad82a668e38c12e5`; Main Notebook blob at source inspection `0d8213027c959ade7d418bfd50beb0c1b89df5b8`; focused test blob `0f78f4c5fcec5ef64ab7e607a19952ba9566efb1`. The two commits between the source inspection HEAD `23b77f72435f5898961889f3f2fefb2ab43d37f3` and this HEAD only updated task-goal review documents; no Notebook, test, registry, or this packet path changed. Active Slack root remains `C0C8RT9JB2P / 1798653918.246599`.

**Reconciled prerequisites.**
- The prior FIOO-020 source/result and operation gates are terminal. Its released candidate is Notebook SHA-256 `c364e69d0295eaae46bd14e14285dd9314e146debbf7bf97b2e2e9cefd1cb8c0` plus focused test SHA-256 `1d866c2589a7835ab53ad14de253f14433174961ad2498fa6dfdf2c3f0865444`; the old-base focused test passed 1/1. Global Driver explicitly released FIOO-020 at Slack `1798847806.166779`; the task is now BLOCKED only on stable-task-key migration to fresh main. No fresh-base test, merge, or runtime acceptance exists. Preserve both dirty FIOO-020 selectors.
- The exact Main operation cited by the dependency chain is terminal: Main kernel `154177798/62`, inner run `rkb-vk-monitor-20270101T201045Z`, `KernelWorkerStatus.COMPLETE` (same-run artifact evidence remains in the RKB-EXP-004 packet's 2027-01-01T21:00Z override). Do not repeat /62.
- FIOO-010's parent task claim was explicitly released at Slack `1798847950.991439`. Its fresh-main stage operation `op_863c31cc442034b5c344dcc3` failed before side effects with a task-key/base collision; recovery proved `side_effects_started=false`, rollback verified, and no new workspace/files. It is DRAFT with no child started. Preserve old selector `src_d1a1dbfc808de43ce87d514c`; do not retry under a new request key or enter it.

**Remaining single-Notebook writer gate.**
- The latest FIOO read-only investigation job `d1998f77-8b25-4021-993b-5b9aeba50006` completed and released only the FIOO role at Slack `1798848123.793659`. That role release is not a release of the separate FIOO-015 task executor.
- FIOO-015 r4 still has an unresolved task claim and [CHANGE START] at Slack `1798805197.257839` / `1798805199.271879`. Exact Launcher job `83d3eb52-a08c-463e-9a5b-03a2366a71c2` still reads `sent / model_status=started / execution=unconfirmed`, with zero model-action events and zero server receipts. Its last report was `2027-01-01T11:58:54.221Z`; age does not constitute a release. The related saved selector `handoff:src_9ab08bb3d36e4bf1a3bb3a43` is dirty and cleanupSafe=false; preserve it. A read-reply request `rkb-fioo015-r4-ownership-read-20270102T0202EET` / job `c662c718-6e6e-4610-b668-d0f4a406c1b4` was queued and returned no reply yet; it is read-only, not an implementation child, and must not be duplicated or polled in this window.
- Because r4 still has an unresolved task-specific claim on the same Main Notebook, this window did not infer a free writer slot. EXP-008 remains DRAFT; no EXP-008 claim, selector, child, or runtime operation was created.

**Current producer evidence.** The current 8-cell Notebook still holds the selected list in the ordinary `run_preview_cycle()` path and exports only aggregate community/profile counts plus aggregate acquisition errors. `record_wall_page_audit()` is invoked on successful target-page acquisition; the current Notebook and focused test contain no `wall_source_selection_receipt` / `selected_wall_sources` implementation or distinguishing test. Thus the product-generated producer gap remains real and the existing EXP-008 packet is still the correct task. Its outcome, ordered row contract, +30 net production-line budget, and exact pytest command below remain unchanged.

**Window disposition / next action.** This was bounded Class C readiness/ownership investigation, not implementation acceptance. FIOO-020 source result and Main /62 terminal conditions are now reconciled, but the exact FIOO-015 r4 task claim remains unconfirmed. Keep this task DRAFT and do not claim or dispatch against the shared Notebook. Re-evaluate only after the exact r4 Launcher/task scope is terminally released and a fresh complete process/selector check shows no Main Notebook writer; then refetch no-ref main, move this existing task to READY by guarded registry update, stage using stable Task ID `RKB-EXP-008`, and immediately dispatch one desktop implementation child. No source/test paths changed, no tests or Kaggle run were attempted, and there were no provider/controller, secret, SQL/DB/Dataset/SQLite, or VK effects.

---

# RKB-EXP-008 — Persist the selected wall-source roster and per-source acquisition outcome

**Task ID:** RKB-EXP-008  
**Problem Key:** screening.gold-corpus.wall-source-selection-receipt  
**Task type:** NOTEBOOK_CODE / P1  
**Status:** IN_PROGRESS — child TASK CLAIM + CHANGE START at Slack `1798852610.913629`; delivered chat `6b384da6-dfd8-83eb-a992-c9a20a2e39c3`, Launcher execution remains `unconfirmed`. The older DRAFT/pre-dispatch context below is superseded by this current override. The previous FIOO-015 r6 and Global Driver `78b466c5-1041-4f5a-8273-08fb3a76a3c1` ownership notes are historical. The current FIOO-020 child `136d5348-367e-4c2f-9810-f0cc03054558` has a fresh task claim + `[CHANGE START]` at Slack `1798832616.654349` for isolated Notebook/test source work; its exact handoff selector/HEAD/digest is not yet in the coordination thread. Separately, Global Driver window `4e6ad611-84e9-42c5-978b-fff44d1a4813` claimed RKB-MAIN-010 at Slack `1798831910.024469` and still reports `sent/model_status=started`; no explicit release or terminal Main operation is evidenced. Stale heartbeat means reconcile, not assume release. Keep DRAFT until those exact workspace and Main integration/runtime boundaries are reconciled; do not enter either writer's workspace or launch a competing Notebook edit.  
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

---
## CURRENT OVERRIDE — 2027-01-01T17:43:17Z — previous FIOO-015 reservation cleared; new Global Driver holds Main Notebook

Canonical source at this reconciliation: `onedayonemasterpiece/rkb-comment@main`, HEAD `2fb6b3d2551ecc3b6ba644502de6cd48c0ba3c91`; registry fetched without ref, blob `f7d10d14b2f049a7fafaecbc128a18c6940583dd`; this packet's prior blob `5328c7bcf35ab4fb5472d71e0b920f084fb33b3d`.

**Updated one-writer evidence.** The original DRAFT note's FIOO-015 r6 reservation is historical: Stage-B source/test is integrated on main, Main /61 is terminal, and the previous Global Driver explicitly released the Main writer at Slack `1798824689.718369`. A new Global Driver window `78b466c5-1041-4f5a-8273-08fb3a76a3c1` then claimed the Global Driver role at Slack `1798825397.540739`. Its same-thread START says it is handling the existing P0 FIOO-010 Main consumer slice, specifically the cell-4 package-pin/export/call-site regression. The exact Launcher read reports `sent / model_status=started / execution=started` (model started `2027-01-01T17:38:59.918Z`); no child task claim or CHANGE START has been observed yet. Because this work owns the same single Main Notebook, treat it as a fresh writer reservation. This window does not take Global Driver, enter either saved dirty selector, or claim/dispatch EXP-008.

**New EXP-004 same-run evidence.** The exact terminal Main /61 audit `.devcoveer/runtime-tmp/rkb-main010-v61-output-b5757190/triage-audit.json` was read through the canonical DevCoveer project: 145,138 bytes, SHA-256 `6216167db36e62134980967781855b2e9568f9f791d8fa2562561253a5f1508e`, `changed_during_read=false`. Complete bounded scans covered all 145,138 bytes with no skips/truncation and found no `original_wall_sequence`, target owner `-128773382`, or `source_page_position`. Thus /61 did not trigger the accepted EXP-004 capture callback. It still cannot distinguish target absent from the selected batch versus its first wall request failing before the callback. Do not force selection, add a separate diagnostic path, retry/fetch VK, or change UR-025.

**Disposition.** RKB-EXP-008 stays `DRAFT / NOTEBOOK_CODE / P1`; its exact producer contract, +30 net production-line budget, and distinguishing regression remain unchanged. The obsolete FIOO-015 r6 blocker text above is superseded by this current Global Driver reservation. No source/test paths changed, no test ran, no Kaggle/provider/controller/secret/SQL/DB/Dataset/VK action occurred, and no new task claim or Launcher child was created. Runtime acceptance remains open.

**Next executable producer.** After the current Global Driver/FIOO-010 Main Notebook writer explicitly releases and the exact main/selector state is reconciled, re-evaluate EXP-008 from current main. If free, move it through the existing guarded lifecycle and stage with stable Task ID `RKB-EXP-008`; implement only the specified per-source roster/acquisition audit rows and the exact existing focused regression. Preserve the ≤30 net production-line budget, same-run audit path, and all non-goals. Do not create a competing Notebook workspace while the current writer is active.


## CURRENT OVERRIDE — 2027-01-01T19:43:36Z — current Notebook overlap re-resolved

- Canonical target remains `onedayonemasterpiece/rkb-comment@main`; main HEAD at this update's planning read was `af4b6e62c1fecee41ad5e9f915edcc5891b7bafd`; current Main Notebook blob remains `fab21046c679345bd86962a189604cfa29ef8eca`. No EXP-008 source, test, selector, Launcher job or task claim is created by this update.
- The previously recorded Global Driver holder `78b466c5-1041-4f5a-8273-08fb3a76a3c1` (Slack `1798825397.540739`) is obsolete. The latest Global Driver / RKB-MAIN-010 claim found is window/job `4e6ad611-84e9-42c5-978b-fff44d1a4813`, task claim Slack `1798831910.024469`; its Launcher record last reads `sent / model_status=started / execution=started` (model-start report `2027-01-01T19:26:31.435Z`). The latest active-root messages through `1798832616.654349` contain no explicit release or terminal Main operation. Because the last positive owner heartbeat is older than five minutes, the correct state is reconciliation required—not an assumed release or permanent reservation.
- A separate FIOO-020 implementation child `136d5348-367e-4c2f-9810-f0cc03054558`, chat `6b3800bc-eff8-83eb-8383-20cf753fb31a`, posted task claim + `[CHANGE START]` at Slack `1798832616.654349`. It owns isolated Notebook/test source implementation only and explicitly excludes the Global Driver workspace, canonical root checkout and Main runtime. The exact handoff selector, base/HEAD and workspace digest are not yet visible in the coordination evidence. Preserve the child and do not stage or dispatch EXP-008 against the same Notebook until its candidate/release is reconciled.
- The /61 audit evidence remains the bounded discriminator: 28/28 post rows passed the prefilter; the source-selection record for designated owner `-128773382` is absent from the complete audit; target-not-selected versus first-wall-request-failed remains UNKNOWN. Do not change UR-025, force source selection, retry or re-fetch VK, or read protected SQLite bytes via an alternate route.
- **Disposition:** DRAFT remains correct. The obsolete writer references have been corrected; no false release/readiness was inferred. Next action is to read the FIOO-020 child’s exact workspace/CHANGE RESULT and reconcile the MAIN-010 Launcher/operation boundary; only after the Notebook source work and runtime boundary are safely released should EXP-008 be reconsidered for READY and mandatory one-shot dispatch. 
