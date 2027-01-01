# RKB-SCREEN-003 — Preserve original post text in the existing monitor audit

**Task ID:** RKB-SCREEN-003  
**Problem Key:** screening.monitor.original-text-export  
**Task type:** NOTEBOOK_CODE / P0  
**Priority:** P0  
**Status:** DONE — source/test candidate is integrated and the terminal Main v50 same-run audit readback satisfies original-text export acceptance; downstream caller execution remains separate and open.
**Role sponsor:** Global Driver; FQO quality review  
**Dependencies:** Existing accepted Main monitor/crawler source-acquisition baseline. This task is an upstream producer for RKB-SCREEN-002 and the four independent callers; it does not depend on the 30–50-post EXP-004 benchmark.  
**Downstream consumers:** RKB-SCREEN-002, RKB-MAIN-010, RKB-FIOO-010, RKB-FIOO-011, RKB-FIOO-015 and RKB-SCREEN-001.  
**Target:** `onedayonemasterpiece/rkb-comment@main`; Notebook `notebooks/main/rkb-vk-comments-monitor.ipynb`; existing same-run `triage-audit.json` output; one focused test under `tests/`. Main kernel `154177798`.  
**Canonical repository:** `onedayonemasterpiece/rkb-comment`, default branch `main`.

## Owner-visible result

The ordinary Main monitor output retains the exact, unmodified source-native body of every processed wall post in its existing `triage-audit.json` record, including posts whose screening outcome is `review`, `exclude` or unavailable. The same real original can then be read back and independently supplied to OpenCode, standard Gemini, hosted Gemma and Gemini Live without depending on an earlier caller's positive verdict.

This is only the raw-input producer. It does not implement any additional caller, make a screening decision, create a positive candidate, generate a comment or publish to VK.

## Observed failure and source-backed root cause

Canonical Main was `0b65ccb6e5a23d6f89b3616c5b7ef5568383bfa8`; Notebook blob `bce78a5fb68c39b1f71778196fe80459918e35c5`.

- Main v48 inner run `rkb-vk-monitor-20261231T192404Z` acquired 28 new posts and assessed 28; the audit contains 28 post rows, all `review`. Exact audit: 104,007 bytes, SHA-256 `757a13d8fa4e8d83d936bca41605fcef7c5e7092adf72b51e1e83e116ec11e3c`. The output has no full original-text field. The run receipt SHA-256 is `e6bb4d82004fb93dbabecb1154328715e1f0dd4d71ac0a99f87cfae2766f3063`.
- Notebook cell 6's existing `record_post_audit()` already captures `original_text = str(post.get("text") or "")` with the native owner/post IDs, permalink and publication time.
- Notebook cell 7's `sanitize_triage_audit_payload()` then removes `original_text` via its `raw_text_fields` set before writing the existing `triage-audit.json`. This is the first proven missing export link.
- The existing SQLite `posts` writer is not a general raw-ingestion store: embedded `Portfolio.save_wall_page()` writes `posts.text` only from the `high_confidence_comment_candidate()` branch. Other processed decisions are marked in `scan_marks` with identity/date/disposition, not full text. The v48 28 `review` rows therefore do not have a source-backed full-text persistence path through that candidate-only writer. The v48 SQLite artifact itself was denied by the existing `secret_path` guard; do not retry or bypass it. This task fixes the normal producer rather than reading that protected file through another route.

## Required implementation

Reuse the existing audit object and existing `triage-audit.json` writer. Make the smallest change that preserves the already-captured `original_text` field through sanitization for the `posts` rows.

Continue sanitizing `effective_text_with_reposts`, raw copy-history text, attachment descriptions/captions, OCR, transcripts and other media text. Do not copy secrets or credentials. Do not alter source selection, capture volume, triage, model calls, UR-025, candidate admission or the benchmark sequence path. Do not add a SQLite column/table, queue, sidecar, service, transport or second raw-post store.

## Development preflight — mandatory

Before planning or editing, read and obey [devserver-simplicity](https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md).

Record these three answers in the implementation plan and PR:

1. **Who notices / how often:** all four screening callers and the owner, on each normal monitor cycle, need the same actual post body even when the first caller returns `review` or unavailable.
2. **Concrete failure:** the v48 same-run audit has 28 acquired post records but no original-text values; current source explicitly removes `original_text` at export.
3. **Root:** `record_post_audit()` captures the body, while `sanitize_triage_audit_payload()` discards it immediately before the existing audit file is written.

**Line budget:** at most **+1 net production line**. Test lines are separate. If the correct minimal fix does not fit, report the exact deficit before exceeding the budget.

**One distinguishing test:** add one focused test that exercises the actual Notebook sanitizer and fails before the fix / passes after it. Assert that an exact `original_text` survives in a post audit row while `effective_text_with_reposts`, copy-history text and attachment text remain omitted. Do not add a broad new suite or use synthetic content as product acceptance.

## Explicit non-goals and safety

- No changes to the Main wall request, source selection, page/record budgets, callback timing, screening logic, model prompts, UR-025 or candidate queue.
- No change to EXP-004's 30–50 consecutive-original benchmark or its protected selector.
- No new table, column, queue, registry, persistent state, flag, mode, retry, polling, timer, watchdog, gate, transport, controller or recovery path.
- No direct SQLite access, no manual database writes, no SQL/PostgreSQL/Dataset writes, no provider send/reservation, no new VK read and no VK post/comment/reply/reaction/delete.
- No Main Notebook, kernel or runtime write while RKB-EXP-004 or another task owns the shared Notebook writer slot. Do not enter `handoff:src_14d45bf1d24bf8e332c8aadc`; preserve all dirty/untracked work.
- No sibling-repository implementation, no PR merge bypass, and no deployment claim from a local test.

## Verification and acceptance

1. Revalidate current `rkb-comment@main`, source/test base and task-specific writer release. Dispatch only when the task is READY and the Main writer is free.
2. Run the exact focused test; require the before/after distinguishing behavior.
3. Use official DevCoveer Kaggle CLI with `project=rkb-comment`, profile `zigomaro`, kernel `154177798`; push only the genuinely changed Notebook after the one-writer check. Follow that exact operation to terminal.
4. Independently read back the same-run `triage-audit.json` and verify that at least one natural source-native original with a non-positive/ `review` outcome retains exact `original_text`, native IDs and permalink. Also verify the media/copy-history text fields remain sanitized. Record exact version/run, output size/SHA and readback.
5. Keep VK writes, provider requests/reservations and PostgreSQL/SQL/DB/Dataset writes at zero for this task.

## Pre-PR self-check — mandatory

| added element | concrete failure it handles (observed) | existing mechanism checked (file:cell) and why it is not enough | kept / deleted |
|---|---|---|---|
| Preserve `original_text` in the existing audit sanitizer | v48 acquired 28 posts, all `review`, but same-run audit exported no original body; the four callers cannot replay the same raw input from that artifact | `notebooks/main/rkb-vk-comments-monitor.ipynb`, cell 6 `record_post_audit()` captures the body; cell 7 `sanitize_triage_audit_payload()` removes it. Candidate-only `save_wall_page()` does not persist the reviewed rows | Keep this one field in the current artifact; continue removing repost/media text and add no second store |

Before requesting review, report net production lines (+/−) against the +1 budget, what was deliberately not added, what was deleted, and how the owner can see the exact result live. A green local test or PR is not deployment.

## Closure

DONE only after the distinguishing test, the changed Notebook, official Main Kaggle run, terminal same-run audit readback, and all acceptance checks above pass. A local test, task dispatch, source inspection or prior v48 receipt is not acceptance.


## 2026-12-31 window result — exclusive Main writer slot reconciled

- Current recurring window/job: `d612f3c0-e889-4390-92d9-585a45db4c64`; Global Driver role START Slack `1798748571.829219`; SCREEN-003 task claim Slack `1798748643.861909`.
- Fresh DevCoveer remote-main read: `77f170e1195a8c4b95e2bde662b92880c444ece7`; canonical Notebook blob `bce78a5fb68c39b1f71778196fe80459918e35c5`; task index blob before this lifecycle update `0b83b086fce03ba8ac5fe004d5e9b89ffdbb3af2`.
- Exact old Main operation disposition: Launcher child `4282cf82-a125-4191-b9d4-087007fbb501` terminal at `2026-12-31T19:21:29.338Z`, 0 model-action events / 0 server-observed receipts, no task-specific `[TASK CLAIM RKB-EXP-004]`; Main official status read using `kaggle_cli(project=rkb-comment)`, profile `zigomaro`, exit 0 = `KernelWorkerStatus.COMPLETE`.
- Old EXP-004 saved workspace metadata only: `src_14d45bf1d24bf8e332c8aadc`, inactive, process scan complete, 57 unique changes, `cleanupSafe=false`. It was not opened, compared, cleaned, reset, restaged or shared. The separate current SCREEN-002 claim is read-only and does not overlap this Notebook write.
- Transition: DRAFT → READY based on stale-claim expiration plus exact terminal side-effect reconciliation. No source or Notebook edits yet. Next: stage one new clean exact-main handoff under stable Task ID RKB-SCREEN-003, claim its Launcher cell with a unique request ID, and immediately dispatch one desktop implementation child.


## 2026-12-31 window result — implementation child started

- Exact child Launcher job `c637ab84-67df-463e-852a-e2e69ac580dc`, request `rkb-screen003-impl-20261231-d612f3c0-01`, chat `6b36baed-34e8-83eb-b483-f1a2e3f29a62`; status `sent`, model `started` at `2026-12-31T20:28:42.207Z`, execution `started`.
- Executor-owned task claim Slack `1798748941.631409`; executor-owned `[CHANGE START]` Slack `1798748943.393749`. It claims only `handoff:src_9d7b5fb3b8e25724181a0d34`; candidate branch `chatgpt/rkb-screen003-original-text-audit-export-20261231-windowd612f3c0`.
- Dispatcher `[CHANGE START]` Slack `1798748843.030559`; parent Global Driver role START `1798748571.829219`. No second child/workspace was created. Task is now IN_PROGRESS; wait for its exact source/test result and inspect candidate before any Main push.


## 2026-12-31 window result — candidate integrated; Main v49 RUNNING

- Child Launcher job `c637ab84-67df-463e-852a-e2e69ac580dc` DONE at `2026-12-31T20:32:49.751Z`; child CHANGE RESULT Slack `1798749163.373619`; candidate branch `chatgpt/rkb-screen003-original-text-audit-export-20261231-windowd612f3c0`; commit `f891dd4f741da8938c8a7fffbb9f3d9da363731c`.
- Exactly two tested paths. Notebook blob `d37f2e4ed1a1951b63455dfd3c6ec2370460fe5e` / SHA-256 `cb42893da7d2559fc42e8954ba518c6f982652c62033ec13b920a7b859525b55`; focused test blob `56818ac8c3c2429c6e893b6e60a3ee4551dc872a` / SHA-256 `da7e0d29b43c270f9503da439cbb7d1cfae4662a16ca55870ea50ef848bb4710`. One conditional replacement allows only post-row original text. One AST-based test executes the actual cell-7 sanitizer and verifies original body preserved while repost/copy-history and attachment/media text remain dropped.
- Child failing pre-fix receipt `op_c9846842778154ac863fd26a` (KeyError original_text) and passing post-fix `op_97dbbc7091c93d482fecf5ac` (1 passed, 0.04s). Parent independent passing retest `op_86f0622006808f2f433c84ca` / job `job_c17888f23256b8ec72b419dc` (1 passed, 0.12s); workspace remained clean at candidate HEAD. Production delta 0 net lines.
- Base-current-main comparison proved only docs paths had advanced; neither candidate path changed. Exact candidate blobs were inserted into current-main tree `e2d5f1c027a28991dc12a2a7a4871866916be429`; main update used non-force fast-forward with `expected_sha=27e22db08b00e92112a15dc0d9ff3dbe464fb210`. Integrated commit `d5d4a7eafda3c3dcd0deb143a79af66b8c521940`; its diff exactly matches the two candidate paths and blobs.
- Official push: `kaggle kernels push -p /home/dev/.local/share/openai-codex-mcp/handoffs/src_9d7b5fb3b8e25724181a0d34/worktree/notebooks/main`, project `rkb-comment`, profile `zigomaro`, exit 0, stdout `Kernel version 49 successfully pushed`. No version-number prerequisite; output version recorded only because CLI supplied it.
- Status reads same target: QUEUED then RUNNING. Latest status remains `KernelWorkerStatus.RUNNING`; no repeat push or cancellation. Top-level CLI wrapper does not emit a separate operation UUID. No terminal output download or same-run audit proof yet. Next is to observe this exact version 49 to terminal and read ordinary run outputs / `triage-audit.json`; do not use alternate SQLite readers or treat a zero candidate_count as no acquired posts.
- Stable Task ID still maps to `handoff:src_9d7b5fb3b8e25724181a0d34`; a second handoff stage with a different base was correctly refused with `op_6c1a62155b76f3b6e823d488` (no side effects/residual state) and must not be replayed. Continue using the exact saved selector.

 
## 2027-01-01T00:45:44.528Z — SCREEN-003 DONE: terminal Main v50 proves original-text export

- Exact same-run input: Main kernel 154177798, official version 50 from the already accepted push; inner run rkb-vk-monitor-20270101T001829Z. Exact merged/pushed Main Notebook SHA-256 3c233e68486f68fb5d2db516b02963ab0da10a41af662c4f04e7185daee249f7. Provider status/readback was already terminal COMPLETE in the preceding Global Driver result; this window made no new push, run, cancel or download.
- Audit artifact: saved same-run file .devcoveer/runtime-tmp/rkb-main50-output-20270101T003420Z-1211d812/triage-audit.json, 148,991 bytes, SHA-256 d9786b9b43b6d12c801e71fc68d165bf24379082681250d79b401d175f3f501b. This window re-read the entire 3,725-line JSON in 24 bounded chunks and independently verified the file SHA; all chunks completed and the document parsed.
- Acceptance result: 28 natural post audit rows; 20 have non-empty original_text (eight are empty); every row's OpenCode disposition is review. All 28 have integer owner_id/post_id and a permalink exactly matching https://vk.com/wall{owner_id}_{post_id}; missing identity=0, permalink mismatches=0. Thus at least one and, in fact, 20 non-positive source-native originals are recoverable from the existing audit record without relying on a prior positive caller verdict.
- Sanitization readback: recursive inspection found no non-empty repost/effective-with-reposts, copy-history body, attachment description/caption, OCR, transcript or other media-text fields. The 83 attachment objects and four copy-history objects retain metadata/references only; media_unverified remains a boolean metadata flag, not media text. No raw post body was copied into a second store.
- Integrity / boundaries: file_sha256 reported changed_during_read=false; audit size and SHA match the version-50 Handoff/readback. SQLite remains a separate protected output: no direct SQLite read or alternate reader was attempted in this window; its manifest-declared SHA is not elevated to an independent rehash. No provider send/reservation, VK write, SQL/DB/Dataset write, source/Notebook edit, or workspace cleanup occurred.
- Inherited implementation evidence: exact Main Notebook blob d37f2e4ed1a1951b63455dfd3c6ec2370460fe5e; sanitizer regression blob 56818ac8c3c2429c6e893b6e60a3ee4551dc872a; exact focused test had already passed 1/1 on candidate and independent mainline bytes (op_86f0622006808f2f433c84ca / job_c17888f23256b8ec72b419dc). No test was rerun here.
- Disposition: SCREEN-003 acceptance is DONE. This only accepts original-text capture/export; it does not accept four caller executions, RKB evidence per model, positive candidates, comment drafts or publication. Downstream SCREEN-002 can now use these 20 real originals to create the requested replay/readback manifest; caller execution remains independently owned by MAIN-010/FIOO-010/011/015. Overall product goal remains open.
