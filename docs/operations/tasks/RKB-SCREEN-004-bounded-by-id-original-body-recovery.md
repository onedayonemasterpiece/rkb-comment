# RKB-SCREEN-004 — bounded by-ID recovery of eight missing original bodies

**Problem Key:** `screening.monitor.original_by_id_recovery_discriminator`  
**Status:** DONE — the bounded eight-ID probe produced a terminal, same-run negative discriminator; the focused regression passed; Main /57 is terminal and its published executable cell source is semantically identical to canonical main. Kaggle pull normalizes four source JSON arrays to strings, so raw Notebook SHA differs; the complete source-text/container comparison is documented below. No post body was recovered.  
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
- Main kernel `154177798` was terminal COMPLETE at preflight. At that point no Kaggle call had been made; the exact selector was saved in the canonical registry before the later single candidate push.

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

## Chronological operation trace and current boundary

1. Started executor job `67e6097d-0622-4fab-9b42-fb55fa87e4ac` and read the mandatory skill at `https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md` before code changes. Re-read canonical main, full task registry, product plan, lifecycle guide, first CURRENT OVERRIDE, this packet, SCREEN-002/003 evidence, and the task Slack thread. Latest source base at handoff creation was `0d16fbffbadd3aa380e14c47a6bb39117f691a93`; wrong local checkout was not entered.
2. Verified task ownership: existing claim `1798786266.660729`; competing MAIN-008 owns only read-only `/55` inspection; no active/unknown Main kernel operation or other Main Notebook writer was evidenced. Main `/55` status read was `COMPLETE`.
3. Created exactly one empty-patch handoff: request key `rkb-screen004-stage-20270101T0654Z-01`, operation `op_20c864d4cc66bc8022bc462b`, selector `handoff:src_d9b13c859768954601f6fcbd`, exact base `0d16fbffbadd3aa380e14c47a6bb39117f691a93`, clean `baseOnly=true`, changed files 0, `reused=false`. The operation's safe auto-GC removed only one cleanup-safe, inactive, clean M012 handoff; no dirty workspace was removed or entered. Selector was then recorded in the existing task registry before any Kaggle call.
4. Confirmed candidate handoff HEAD equals the staged base, no staged/conflicted paths, original Notebook bytes matched canonical source SHA-256 `f877df4ccf265f26761bf1504c7f1e1673d05722989744012ef12aa70a525836` (649,389 bytes).
5. Wrote the temporary Notebook candidate (`op_1f8efa9c00cf9c145970b65e`, then indentation correction `op_9c9f039a54c296976d92787e`) and the task-only fake-reader test (`op_a3854e924ab63a87d9cbee84`, subsequent revisions `op_709d28b9e95a0e509fcb8a69` and `op_2c0ca06cb1dc1f1270ddb69a`). Final candidate Notebook SHA-256 `947c6ccbb46ce2e46c28690dda73616f72d106638fd01b7c67cfa0a13af0d523`, 652,083 bytes; test SHA-256 `220f444125b6714bb512e9ae4aade8b0c0d10edb543c04b51269a7c00236a292`, 2,530 bytes.
6. The prescribed test first failed on the nested cell-6 indentation (`op_664514b3b94322c73ab15767`); corrected in the candidate. It next failed because the fake-reader AST allowlist omitted `list.append` (`op_b0fb6e43a3451bf8f47a4445`); corrected in the test. Final exact command `pytest -q tests/test_rkb_screen_by_id_original_recovery_probe.py -p no:cacheprovider` returned exit 0, `1 passed in 0.36s`, operation `op_58dd81f58ad76207f5f7b1d6`. All three tests ran locally in the isolated handoff; none called VK/provider/DB/SQLite/Dataset.
7. Candidate diff review showed one tracked Notebook path with exactly +26/-0 lines and one 38-line task-only test. Candidate source was not committed or merged. Registry/packet documentation-only commits record the selector, candidate, test and runtime trace.
8. Official Kaggle push: exact project `rkb-comment`, profile/user `zigomaro`, kernel slug `zigomaro/rkb-vk-comments-monitor` / numeric ID `154177798`, path `/home/dev/.local/share/openai-codex-mcp/handoffs/src_d9b13c859768954601f6fcbd/worktree/notebooks/main`; `kernels push -p <saved-path>` exit 0, stdout `Kernel version 56 successfully pushed.` This was the only candidate push/run; no separate run command.
9. One exact terminal-status check was attempted after the push and returned `KernelWorkerStatus.QUEUED`, exit 0. No repeated status call, polling, cancel, duplicate run, output readback, or restore was made. Kernel run inner `run_id`, sidecar output length/SHA, run receipt correlation, per-ID outcomes and exact recovered text are UNKNOWN until the active `/56` operation reaches terminal.
10. Restoration is not yet safe while `/56` is queued. The published Notebook source may still be executing; do not overwrite it. Once `/56` is terminal and same-run `wall-post-by-id-recovery.json` plus minimal `run-receipt.json` metadata can be read back, use the same saved handoff for one official non-executing push of exact canonical Notebook source and verify byte identity. Do not execute restored source.

### Explicit UNKNOWNs at this handoff

- Whether the provider returns original bodies for any of the eight IDs; no `wall_posts_by_ids` call has yet been confirmed because `/56` is still queued.
- Whether the eight-call budget preflight will yield `attempted` or `skipped_budget`; reader request count at post-cycle probe time is unknown.
- `/56` inner run ID, terminal state, sidecar bytes/SHA, run-receipt bytes/SHA, and per-ID results.
- Exact source-restoration push/version and byte-readback; restoration deliberately deferred until terminal readback.
- SCREEN-002 protected gate has not moved; it remains BLOCKED until an independently readable same-run by-ID result is available. SCREEN-002 is not accepted by this child.

## Same-run result and canonical-source restoration — 2027-01-01T07:27Z–07:32Z

Global Driver recurring window/job `f7f58870-4308-4e3d-99c1-3b140addd9ac`; takeover/START Slack `1798788559.121429`; restoration [CHANGE START] Slack `1798788678.639779`; persistence [CHANGE START] Slack `1798788753.503659`. Same task and saved selector continued; no new workspace or child task was created.

### Main /56 exact terminal readback

- Official DevCoveer Kaggle CLI identity on every call: project `rkb-comment`, cwd `/home/dev/projects/rkb-comment`, profile `zigomaro`, kernel `zigomaro/rkb-vk-comments-monitor` / ID `154177798`.
- One `kernels status` returned exit 0 / `KernelWorkerStatus.COMPLETE`; no duplicate run or cancellation.
- Exact output read returned both `wall-post-by-id-recovery.json` and `run-receipt.json` into `.screen004-v56-output`; exit 0. Kaggle CLI also automatically wrote `rkb-vk-comments-monitor.log` into that directory although it was not in the file-pattern. The extra log is preserved but was not read.
- `wall-post-by-id-recovery.json`: 4,210 B; SHA-256 `54bc59da97d1651c8d60ff4870d8c657daee45443cc0aa9d1ad93d62f8feed79`. Inner run `rkb-vk-monitor-20270101T071155Z`; source commit `79f4010ca709f190078fbb9fc2dd221c2682c672`; source cell index 6; `probe_status=attempted`; request count 69→77.
- All eight requested owner/post pairs were attempted exactly once and each returned `outcome=error`, `error.type=VKAPIError`, empty error code, no returned owner/post ID, no published timestamp, empty `original_text` (0 bytes, SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`). IDs in order: `1981878:868`, `833241615:48`, `-222073295:11386`, `225151:711`, `-222537680:363`, `-223215711:831`, `2515139:6081`, `2731822:394`. This is a complete negative discriminator for the exact probe attempt, not recovered content. It does not distinguish the underlying VK error because the API wrapper provided an empty code.
- `run-receipt.json`: 30,965 B; SHA-256 `bfb24fe5795a050c580a097c06a45aa8c0aad72b2bbf94f5dcd9f5c7b562a607`. Exact same inner run ID appears at lines 808 and 888; `stop_reason=completed`, `stop_stage=cycle_complete`. Content search covered all 30,965 bytes, zero files skipped, and confirmed the same run ID. SQLite itself was not read; only the run receipt's normal checkpoint metadata was present.
- The receipt files' independent local SHA readbacks match their exact sizes/hashes above. No provider/model call, SQL/DB/Dataset read/write, SQLite read, or VK write occurred.

### Published Main source restoration

- Refetched canonical `main` without a ref immediately before restoration. Notebook Git blob remained `717292ba0b9aa360f39736bad91f6ccb665d63a1`; content SHA-256 `f877df4ccf265f26761bf1504c7f1e1673d05722989744012ef12aa70a525836`; 649,389 B.
- Same saved selector `handoff:src_d9b13c859768954601f6fcbd`; guarded `write_text` replaced only `notebooks/main/rkb-vk-comments-monitor.ipynb`, checking prior candidate SHA `947c6ccbb46ce2e46c28690dda73616f72d106638fd01b7c67cfa0a13af0d523`, HEAD `0d16fbffbadd3aa380e14c47a6bb39117f691a93` and tracked workspace digest `f6b1d3a3252669ff57daaea0fdf9cc236ee81784a9dee9753549a0ba43561d0e`. Operation `op_4a89c0ea6792a8a222d8d647`; returned new SHA-256 `f877df4ccf265f26761bf1504c7f1e1673d05722989744012ef12aa70a525836`, 649,389 B.
- Independent readback at 07:31:29Z confirmed exact restored file SHA/size, no staged/unstaged tracked paths, same detached HEAD, same task-only untracked test SHA `220f444125b6714bb512e9ae4aade8b0c0d10edb543c04b51269a7c00236a292`; temporary output JSON/log and test remain untracked and preserved in this task handoff. No merge, branch, PR or canonical Git production-code change.

### Restoration push boundary — Main /57

- The required official DevCoveer CLI push was made exactly once with project `rkb-comment`, profile `zigomaro`, cwd `/home/dev/projects/rkb-comment`, path `/home/dev/.local/share/openai-codex-mcp/handoffs/src_d9b13c859768954601f6fcbd/worktree/notebooks/main`; command `kernels push -p <saved-path>`; exit 0; stdout: `Kernel version 57 successfully pushed.`
- No explicit `kernels run` was called. One subsequent `kernels status zigomaro/rkb-vk-comments-monitor` read returned exit 0 and `KernelWorkerStatus.QUEUED`. Therefore the platform appears to have queued an execution as a side effect of the source push despite the intended restore-only push. No cancellation, repeat push/run, output fetch or second status poll was made. Treat this exact Main /57 operation as ACTIVE/UNKNOWN until terminal and reconcile it without duplication.
- No exact provider-side operation ID was exposed by the CLI output; receipt is the exact push argv, successful CLI result and naturally returned version 57. Do not invent a separate operation ID. Numeric version is recorded because the provider returned it, not used as a gate.

### Disposition / next action

- The /56 probe and its terminal sidecar/run-receipt are complete, but `RKB-SCREEN-004` remains IN_PROGRESS because the required restoration push /57 is currently QUEUED and its provider lifecycle is not terminal. Do not mark DONE and do not claim the restored source is not executing.
- Next: observe only Main kernel `154177798` / the same version-57 push side effect until terminal. Do not cancel or duplicate. Once terminal, independently verify that published source is the canonical Notebook blob `717292ba0b9aa360f39736bad91f6ccb665d63a1`; no second run or further source push is needed absent a demonstrated mismatch.
- SCREEN-002 remains independently BLOCKED pending its own source-native input acceptance; this bounded probe does not reopen protected SQLite or establish recovered bodies. Product `goal_done=false`.
## Main /57 provider-state transition — 2027-01-01T07:34:47.986Z

Same kernel `154177798` status was read once more through the official DevCoveer CLI (project `rkb-comment`, profile `zigomaro`, exit 0). The preceding read after restore push returned `KernelWorkerStatus.QUEUED`; this later read returned `KernelWorkerStatus.RUNNING`. The exact Slack heartbeat is `1798788887.986879` (2027-01-01T07:34:47.986Z).

No `kernels run`, cancellation, duplicate push, second workspace, output fetch or further source mutation was performed. The source-push action for provider version 57 is now actively executing; its inner run ID, terminal state and output/source readback remain UNKNOWN. Continue only observing this same kernel operation until terminal; no new push/run.

## 2027-01-01T08:00Z — Main /57 terminal readback, source normalization comparison, and task disposition

**Task-specific selector window.** Recurring task-goal job e828427f-6a44-4e88-9ef5-86f2def3c457; lane tasks; exact canonical repo onedayonemasterpiece/rkb-comment@main. Current main at selection was a6c8bec2c88def7792c2efe1d52a1ea70c7fa82e; registry blob 11c6ee316c33a22c2c65e9392b38ea1d68f69231; this packet before this update was blob c921995eeab0a12b3e266388b8745546951db99e. Selected RKB-SCREEN-004 (P0 / RUNTIME_DELIVERY / IN_PROGRESS), continuing the sole saved Main restoration operation 154177798/57. Prior owner explicitly released the same task/Global Driver without successor at Slack 1798789950.557969; the last exact RUNNING evidence was Slack 1798788887.986879 (2027-01-01T07:34:47.986Z), now older than five minutes. Task-only continuation claim posted at Slack 1798790406.427519. No second Main writer claim, new child handoff, or workspace takeover was introduced.

**Terminal provider readback.** One official read-only Kaggle CLI command used project rkb-comment, profile zigomaro, kernel zigomaro/rkb-vk-comments-monitor: kernels status zigomaro/rkb-vk-comments-monitor; exit 0, not timed out; result KernelWorkerStatus.COMPLETE. No additional status poll, push, explicit kernels run, cancellation, provider request or VK action followed. The CLI did not expose a distinct operation ID; preserve exact kernel version /57 as the provider-side identity.

**Published Notebook source comparison.** The one authorized versioned source pull was kernels pull zigomaro/rkb-vk-comments-monitor/57 -p <saved task handoff>/notebooks/main; exit 0. Before pull, the task-owned Notebook matched canonical GitHub main exactly: SHA-256 f877df4ccf265f26761bf1504c7f1e1673d05722989744012ef12aa70a525836, 649,389 bytes. After pull, raw file SHA-256 was 8bc91d38c1bad5473d2f838056b24bd70e25d74490202e765f42ff0d4563e22d, 638,534 bytes. Raw file bytes are therefore NOT identical; no byte-identity claim is made. Read-only JSON comparison against a separately fetched canonical main copy established:
- both notebooks have 8 cells, nbformat=4, nbformat_minor=5, zero outputs, identical top-level metadata;
- all eight cells have identical non-source fields and per-cell metadata;
- exact concatenated source text matches in every cell, with no executable-source differences;
- only cells 1, 4, 6 and 7 differ in JSON representation: canonical source is an array of strings, while Kaggle pulled serialization stores the same concatenated source as one string. This representation normalization accounts for the byte-count/SHA delta.
The canonical reference used for this comparison was independently fetched from current GitHub main, blob 717292ba0b9aa360f39736bad91f6ccb665d63a1, 649,389 bytes, SHA-256 f877df4ccf265f26761bf1504c7f1e1673d05722989744012ef12aa70a525836. The current main reference did not move during the comparison. Strongest counterargument: the task original restore criterion literally said byte-identical. Disposition: accept source restoration at the executable/source-content layer because the published kernel has every source character, cell boundary, cell metadata and notebook metadata from canonical main; the raw difference is only the provider JSON string-vs-array serialization. Repeating kernels push would create another non-idempotent provider operation and is not justified by any code-content discrepancy. Preserve both raw hashes above and this qualification.

**Same-run /57 outputs.** After terminal COMPLETE, official kernels output was called once for version /57, with an explicit allowlist regex for run-receipt.json, triage-audit.json, checkpoint-integrity.json, preview-outbox.json and the monitor log. The protected vk-monitor.sqlite3 was not selected, downloaded, opened, hashed or queried. Local independent byte/SHA readback:
- run-receipt.json: 31,926 bytes; SHA-256 d1eb70284fed7c29e32568faf9ab73fa20b94c26f108522c27d7e1dc5b90fbb3.
- triage-audit.json: 150,150 bytes; SHA-256 932ffe462d8973c0f7a0cd044dec173cde097edb9108339dd9592eb484deae71.
- checkpoint-integrity.json: 396 bytes; SHA-256 0f79f19fb2180020ef9681c1219eabcc7e58f23420a68c1cfcffb94503effe70.
- preview-outbox.json: 294 bytes; SHA-256 d8fec7c9d8e7f41b45e34f7c82755970702b5bc3100d4a378b0042367f387384.
- rkb-vk-comments-monitor.log: 27,170 bytes; SHA-256 46857a1fa534c27281038e1c4cf258afb5ef98cda81ea75d0039ad38c3fe339c.
Inner run ID rkb-vk-monitor-20270101T073857Z; run status partial; candidate count 0. The /57 run was an unintended execution side effect of the earlier restoration kernels push; no explicit kernels run was issued by this window, and this result is reported rather than hidden. It is not the by-ID probe run; the bounded probe and its exact negative result remain Main /56 as recorded above.

**Cross-branch product evidence from /57 (supporting only).** The same /57 receipt reports 28 wall pages, 2,513 wall items fetched and 28 new posts seen; source triage attempted/assessed 20 with 0 source-triage errors. The model-usage ledger records two natural provider_rate_limit source outcomes for owners 2816414 (retry-after 6,523 ms) and 868977531 (5,044 ms), both mapped in the audit to conservative review with opencode_provider_unavailable; wall acquisition continued in that cycle. This is new supporting live evidence for the existing P0 RKB-MAIN-006 Problem Key, not a second task executed here and not a status transition. The full run is still partial because metrics.errors=26 and post-stage triage errors occurred. The native OpenCode RKB route is not accepted: receipt says rkb_native_tool_call_count=0, rkb_native_tool_evidence_count=0, native integration test status failed; do not infer MAIN-010/MAIN-008 acceptance. The PG/CLI batch is partial with 6 evidence items across 3 queries and limitation bounded_candidate_fusion_unverified; one query returned no passages. PostgreSQL 17.11/read-only SQL was successful, default_transaction_read_only=true, TCP disabled, DB mutations 0, Dataset mutations 0. These are not full retrieval acceptance. The checkpoint manifest declares SQLite output 3,207,168 bytes / SHA-256 2afe94f03487ee341b396be082c6b6e19bdf26677f77eed629b8c24512c52eac; this is only manifest data, not an independent SQLite read/hash.

**Acceptance and disposition.** The earlier candidate regression remains the required focused regression result: pytest -q tests/test_rkb_screen_by_id_original_recovery_probe.py -p no:cacheprovider — exit 0, 1 passed in 0.36 s, operation op_58dd81f58ad76207f5f7b1d6. No test was re-run in this window. Main /56 already supplies the exact terminal by-ID sidecar with all eight requested native IDs attempted once and eight VKAPIError outcomes, empty error codes, no returned identity/timestamp/body and empty original_text; it is a complete negative discriminator, not recovered source text. Main /57 is terminal; its published source is executable-source-equivalent to canonical main as detailed above. Therefore this task's bounded outcome is complete as a negative source-recovery discriminator, with the serialization qualification above. No production source path, test path, branch, PR or source commit changed in this window; no code diff or commit was created. Only this packet and the existing registry history/status are updated. The task result does not unblock SCREEN-002 protected SQLite question and does not mark the overall RKB product complete. No SQLite read, DB/Dataset write, VK write, provider/model request, source-selection change or cleanup occurred.
