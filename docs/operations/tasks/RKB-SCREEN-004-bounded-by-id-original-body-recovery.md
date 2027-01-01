# RKB-SCREEN-004 — bounded by-ID recovery of eight missing original bodies

**Problem Key:** `screening.monitor.original_by_id_recovery_discriminator`  
**Status:** IN_PROGRESS  
**Type / priority:** RUNTIME_DELIVERY / P0  
**Role sponsor:** Global Driver (task/window scope only; no FQO, PG Steward or product-value role takeover)  
**Dependency:** RKB-SCREEN-003 (DONE; supplies the exact native identities and accepted audit comparison). This task is an independent producer feeding RKB-SCREEN-002; it does not depend on SCREEN-002's protected SQLite read.  
**Consumer:** RKB-SCREEN-002, then the independent caller tasks that need source-native originals.  
**Target:** Canonical RKB repo `onedayonemasterpiece/rkb-comment@main`; Main kernel `154177798`; Kaggle project `rkb-comment`; profile `zigomaro`.

## User-visible outcome

For the eight already-acquired Main audit rows whose `original_text` is empty, determine through the existing read-only `VKReader.wall_posts_by_ids()` path whether VK can return the original body by native ID. Deliver a same-run, independently readable output artifact containing the exact returned original text where available, exact native identities, bounded per-ID outcomes and source/run correlation. A terminal, fully read-back negative result is also a valid discriminator; it must not be presented as recovered content.

## Observed failure and root cause

SCREEN-003 accepted Main /50's audit export; SCREEN-002 compared /52 and /55. The /55 audit contains the same 28 native keys as the accepted /50 manifest, 20 byte-identical full bodies and eight rows with no `original_text`:

- `1981878:868`
- `833241615:48`
- `-222073295:11386`
- `225151:711`
- `-222537680:363`
- `-223215711:831`
- `2515139:6081`
- `2731822:394`

Three copy-history entries have identifiers/metadata but no body; four records have video-only attachments. The exact raw wall-item response was not retained, so it remains UNKNOWN whether the provider response itself lacked text or another acquisition detail explains the omission.

Current Main Notebook source blob `717292ba0b9aa360f39736bad91f6ccb665d63a1` already contains `VKReader.wall_posts_by_ids(owner_id, post_ids)`; it invokes allowlisted `wall.getById`, validates each returned owner/post identity and returns the mapped records. The existing collector uses it only for persisted pending IDs absent from the current wall page. These eight were first-seen page items, so that path did not run. The Main reader is constructed with existing `max_requests=80`; use that same budget and its live `request_count`, not a new limiter.

## Exact work

1. Re-read current canonical `main`, this packet, SCREEN-002/003's relevant latest evidence, the latest handoff override and the existing Slack thread. Verify exact repo, Main Notebook blob, current kernel status and that no other task owns the Main Notebook/kernel. Do not touch the protected SCREEN-002 SQLite path or any other task's handoff.
2. Stage one isolated task handoff from the exact latest-main base and save its selector in this registry row before Kaggle use. All source/test changes stay in this RKB repository/handoff. Preserve any pre-existing dirty or untracked workspace.
3. In the isolated candidate only, add a temporary probe after the normal `run_preview_cycle(...)` call while the existing `reader` is still live. For each of the eight exact owner/post pairs above, make at most one call to `reader.wall_posts_by_ids(owner_id, [post_id])`. Do not re-read wall pages or call any other VK method. Before any by-ID call, preflight the existing reader budget: if `reader.request_count + 8 > reader.max_requests`, make zero by-ID calls and report `skipped_budget` (no partial probe). Otherwise make the eight calls. No retry, fallback token rotation, alias change or second read attempt. Capture the full returned `text` verbatim when present plus the requested/returned native IDs, published timestamp, body length/SHA-256, per-ID result and request-count before/after. Record error code/type without raw secrets or unbounded exception payloads.
4. Write a separate `wall-post-by-id-recovery.json` in the same run's normal output directory. It must include the same inner `run_id` as `run-receipt.json`, the eight requested identities, exact outcomes, and no credentials. It must not update SQLite, PG, a Dataset or any other database. Preserve the normal run receipt and audit; do not modify their schema.
5. Run exactly one focused candidate regression: `pytest -q tests/test_rkb_screen_by_id_original_recovery_probe.py -p no:cacheprovider`. It must fail against the pre-probe candidate and pass after; prove exact eight identities/order, method calls are bounded to one per identity, returned owner/post IDs are matched, no more than eight requests are issued, the existing remaining-request budget prevents all calls before the probe when eight slots are unavailable, and no database/provider/VK-write path is invoked. Do not add a generic retry/fallback.
6. Use the official DevCoveer Kaggle CLI only: project `rkb-comment`, profile `zigomaro`, kernel `154177798`, and the saved task handoff path via `-p` / `--path`. Perform one changed candidate push/run; preserve exact request/operation/version/inner run IDs. Do not start a second run while any operation is active or outcome is unknown. Obtain terminal status and exact same-run readback of `wall-post-by-id-recovery.json` plus the minimal correlated receipt metadata. Do not read `vk-monitor.sqlite3`, use alternate file paths for the protected SQLite content, or claim checkpoint/DB acceptance.
7. After terminal readback, restore the published Main Notebook source to the exact canonical-main source using the same task handoff path and an official non-executing `kernels push` only. Verify the restored source is byte-identical to the canonical-main Notebook; do not run it. Do not overwrite another writer's later revision. If another Main writer appears or exact restore identity cannot be proven, stop before the restore and report the exact kernel source/version boundary; never overwrite it.
8. Append the actual chronological execution, source hashes, test receipt, official Kaggle receipts, output size/SHA-256/readback and any UNKNOWN to this packet, the existing registry row and the existing Slack TASK RESULT/HANDOFF. Do not mark SCREEN-002 complete from this child alone.

## Acceptance

- Exact eight native identities were attempted only through the existing `wall_posts_by_ids()` method; each call's provider result is identity-validated and classified as non-empty body, empty body, privacy/not-found, rate-limited/budget-exhausted or exact error. No result is fabricated.
- One focused regression passes on the exact candidate inputs.
- The one official Main run reaches a terminal state and its own output contains `wall-post-by-id-recovery.json` with the same inner run ID; file bytes/SHA-256 and exact content are independently read back.
- The Main kernel source is restored without another run to the exact canonical-main Notebook source, unless an intervening Main writer makes that restoration unsafe (in which case preserve and report the exact boundary).
- PostgreSQL remains read-only; no SQLite inspection or mutation, Dataset mutation, provider/model request, VK write, credential/secret retrieval or alternate controller/transport occurs.

## Simplicity / line budget

- User outcome: give the eight already-acquired posts their original source text where the existing VK API can provide it, so callers can assess genuine originals rather than blank audit rows.
- Concrete failure: eight persisted audit rows have no original body; the existing by-ID path does not run for first-seen page rows.
- Root: call-site scope, not a missing VK client, allowlist or new transport.
- Temporary candidate budget: at most +28 production lines in the Notebook cell and +45 test lines in one focused test. Net canonical-main production lines after restoration: 0. If the correct probe exceeds this budget, stop and report the exact deficit.
- One distinguishing test: the exact pytest command above.
- Explicit non-goals: no permanent by-ID fallback, no extra state/flags/modes/retries/polling/timers/watchdogs/queues/limiters/controllers/transports, no source-selection/cursor/filter/prompt change, no extra VK page fetch, no provider/model call, no PG/SQL/SQLite/Dataset write/read, no secrets, no VK post/comment/reply/reaction/delete, no sibling-repository changes, no merge/PR/deployment, no destructive cleanup, and no no-op Kaggle run.

## Required development prompt

Before any code planning or writing, read and obey:
https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md

Every development executor prompt must repeat that exact link, this user-visible outcome, observed failure and root cause above, the +28/+45 line budget, the one distinguishing test, the explicit non-goals, and the skill's pre-PR self-check table:

| added element | concrete failure it handles (observed) | existing mechanism checked (file:line) and why it is not enough | kept / deleted |

This is a temporary evidence-producing task, not a permanent product fallback. Do not merge the probe instrumentation; after same-run readback restore the canonical Main Notebook source as specified above.

## Current execution — 2027-01-01

- Status: IN_PROGRESS. Existing task claim Slack `1798786266.660729`; executor CHANGE START `1798786724.687019`. No duplicate claim and no role takeover.
- Launcher request `rkb-screen004-byid-main-20270101T0649Z-01`, job `67e6097d-0622-4fab-9b42-fb55fa87e4ac`, chat `6b374d1f-13e0-83eb-bc6d-b5bc70229472`; exact delivery/model-start receipt is recorded at Slack `1798786423.666319`.
- Exact current-main base: `0d16fbffbadd3aa380e14c47a6bb39117f691a93`; source handoff stage operation `op_20c864d4cc66bc8022bc462b`; selector `handoff:src_d9b13c859768954601f6fcbd`; clean, `baseOnly=true`, zero changed files, not reused. Empty patch SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
- Main kernel `154177798` was terminal COMPLETE at preflight. No Kaggle call has been made; this selector was recorded in the canonical registry before any Kaggle action.

## Candidate implementation and focused regression — 2027-01-01

- Candidate is isolated in `handoff:src_d9b13c859768954601f6fcbd`, based on exact canonical Main `0d16fbffbadd3aa380e14c47a6bb39117f691a93`. Canonical Main Notebook remains blob `717292ba0b9aa360f39736bad91f6ccb665d63a1`; canonical production delta is still 0.
- Changed candidate paths: `notebooks/main/rkb-vk-comments-monitor.ipynb` (+26 production lines, no deletions; SHA-256 `947c6ccbb46ce2e46c28690dda73616f72d106638fd01b7c67cfa0a13af0d523`, 652,083 bytes) and candidate-only `tests/test_rkb_screen_by_id_original_recovery_probe.py` (38 lines; SHA-256 `220f444125b6714bb512e9ae4aade8b0c0d10edb543c04b51269a7c00236a292`, 2,530 bytes). No branch/commit/PR was created.
- Required test: `pytest -q tests/test_rkb_screen_by_id_original_recovery_probe.py -p no:cacheprovider`; terminal local result `exit_code=0`, `1 passed in 0.36s`, DevCoveer operation `op_58dd81f58ad76207f5f7b1d6`. Earlier candidate-only failures were caught before any external call: first identified the nested cell-6 indentation boundary; second identified the test allowlist omission for local list.append. Both were corrected within existing line budgets; no VK/provider/DB/SQLite/Dataset action occurred in either failed test.

### Devserver-simplicity candidate review

| added element | concrete failure it handles (observed) | existing mechanism checked (file:line) and why it is not enough | kept / deleted |
|---|---|---|---|
| Temporary post-cycle by-ID probe | Eight existing first-seen audit rows have no original_text; the pending-only by-ID path did not run for them | `notebooks/main/rkb-vk-comments-monitor.ipynb`, cell 1 `VKReader.wall_posts_by_ids`; cell 6 immediately after `run_preview_cycle`. Method already validates the returned native owner/post identity but the first-seen call-site boundary did not invoke it | Temporary candidate only; must be absent from canonical source after restoration |
| Focused fake-reader regression | Need exact eight-ID mapping/order, one call per ID, all-or-zero request-budget preflight and no DB/provider/VK-write path proof before the live run | Existing helper validates response identity, but the test suite had no regression for this exact eight-ID probe contract | Keep only in task-owned candidate; do not make a permanent product test |

- Candidate self-check: production probe is 26 lines (limit +28); test is 38 lines (limit +45); one focused test only; no persistent state, fallback, retry, extra transport, new mode/flag, poll/timer/watchdog, controller/queue, source-selection/cursor/filter/prompt change, extra wall-page fetch, provider call or protected store read/write.
- Kaggle calls: 0 before this entry. Main `/55` remains terminal COMPLETE from preflight. The only approved runtime step remaining is one candidate push/run with the exact handoff path, then same-run sidecar plus `run-receipt.json` correlation/readback and canonical-source restoration without executing the restored source.

## Official Main version 56 — runtime queued, acceptance pending

- Exact official DevCoveer Kaggle CLI submission (only candidate push): project `rkb-comment`, profile/user `zigomaro`, kernel `zigomaro/rkb-vk-comments-monitor` / numeric ID `154177798`, path `/home/dev/.local/share/openai-codex-mcp/handoffs/src_d9b13c859768954601f6fcbd/worktree/notebooks/main`; command `kernels push -p <saved-path>`; exit 0; stdout `Kernel version 56 successfully pushed.` This is the one authorized candidate push/run; no separate `kernels run` was called.
- One subsequent exact `kernels status zigomaro/rkb-vk-comments-monitor` read returned `KernelWorkerStatus.QUEUED`, exit 0, project `rkb-comment`, profile `zigomaro`. The status command exposes no `-p/--path` option; the push used the saved path. No second status read, poll, cancel, or duplicate run was issued.
- Since version 56 is not terminal, its inner `run_id`, terminal receipt, sidecar bytes/SHA, and same-run output correlation are UNKNOWN. No output bundle or SQLite was fetched. No claim is made that any original body was recovered or that `skipped_budget` occurred.
- Source restoration is deliberately pending the exact version-56 terminal readback: do not overwrite a potentially active Kaggle run. After an authorized owner obtains terminal status and the exact same-run sidecar + minimal `run-receipt.json` metadata, restore canonical Main Notebook source using the same selector and one non-executing official push only; verify byte identity to canonical-main source and do not execute the restored source.
- Current canonical GitHub Main Notebook is still blob `717292ba0b9aa360f39736bad91f6ccb665d63a1`; the temporary candidate remains only in saved handoff `handoff:src_d9b13c859768954601f6fcbd`. Net canonical Git production delta remains 0. No VK write, provider/model request, PG/SQL/SQLite/DB/Dataset read or mutation occurred.
