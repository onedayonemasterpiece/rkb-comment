# RKB-MAIN-001 — Deliver Main v37 with attachment audit locators

**Task type:** NOTEBOOK_CODE  
**Role sponsor:** Global Driver (accountable for Main integration, launch and acceptance)  
**Executor:** current Main task claimant; this is not a role transfer  
**Status:** VERIFY  
**Priority:** P0  
**Target:** `zigomaro/rkb-vk-comments-monitor`, Kaggle kernel ID `154177798`  
**Account/profile:** `zigomaro` through the existing official RKB DevCoveer/Kaggle CLI route  
**Owner at registry snapshot:** Global Driver, Launcher job `544bbeac-0a49-4d16-80fe-43ca46d610e9`  
**Last evidence:** Slack ts `1798390072.154549` (2026-12-27T16:47:52.154549Z).  
**Historical v37 source-edit worktree (provenance only):** project `regional-knowledge-base`, `/home/dev/projects/regional-knowledge-base`, branch `main`. This records where the original v37 candidate was edited; it is not a continuing write target.
**Current product source repository:** `onedayonemasterpiece/rkb-comment`, `/home/dev/projects/rkb-comment`. Any follow-up source, Notebook, builder or test change for RKB Comments must be made in a Git worktree of this repository. The task's accepted historical receipts remain unchanged.

## Required product outcome

Publish a genuinely changed Main Notebook v37 based on the accepted v36 checkpoint, observe the exact new version QUEUED/RUNNING, then verify its terminal output and that the existing attachment audit contains the numeric VK locator fields. This is not complete at source commit, unit tests, local Notebook build or push acceptance alone.

## Observed defect and minimal fix

The v36 per-run attachment audit omits numeric `owner_id`, `id` and `date` from media attachment records. In the existing `record_post_audit()` path, retain only values that are actual integers. Existing sanitizer must continue stripping `title`, `description`, `caption`, URL/access_key and media bytes. No prefilter, UR-025, routing, SQLite schema or persistence-policy change.

The exact tested source already includes this minimal +3 / -0 line change:
- PR #1 branch: `chatgpt/restore-kaggle-control-plane-20261222`
- PR HEAD observed: `374342637f7191638a4f1bf0e94cc8a72db37ed4`
- Notebook Git blob: `5e1860e9b4489da57a596927db1706b0f4c08d5f`
- Wiring-test Git blob: `86e297e9c79f06bf281cdcdf0def103f722803c2`
- Standalone module blob: `a6c27566acfb8b974271ba696f8472c351c584cc`
- CI run `52135531086`, job `161212100363`: compileall PASS; 151/151 unit tests PASS.

## Accepted baseline and exact candidate

- Accepted Main v36 inner result: PARTIAL / `completed_with_errors`.
- Last known v36 run: `rkb-vk-monitor-20261227T113818Z`; outer `rkb-vk-comments-monitor-261227v36aaaf76d`.
- Accepted v36 Notebook: 294,121 bytes, SHA-256 `8fa1245409fd9397dc30552f48ad26f205e12170ef27b62e3daaa5b60eb9a09b`.
- Preserved state Dataset: `zigomaro/rkb-vk-comments-state-26122416448f1c3e@12`, READY/readback-exact.
- SQLite checkpoint: 2,936,832 bytes, SHA-256 `2025075c7920a3027338a08b0d78cbf3becd3219bd32bd64cf3dd134360957bd`.
- Built v37 candidate run: `rkb-vk-comments-monitor-261227v37auditloc`.
- Candidate Notebook: 300,491 bytes, SHA-256 `581928654ae136bc70b6f4117cac8d276040e10ee49fd7167287c05a04109bae`, Git blob `5e1860e9b4489da57a596927db1706b0f4c08d5f`.
- Metadata: 559 bytes, SHA-256 `d06c9b5706a49d7cc6f31120ca39e0b7ea1712c27c0d3eadebab1343c3fdcce3`.
- Pre-dispatch launch-intent SHA-256: `cac40384399a6f63844397c472d3364f4a04713f5c68ea9760b9711437808781`.
- Exact source delta against accepted v36: one code cell changed, +3/-0; embedded module matches v36; Dataset v12 readback pin matches.

## Dispatch accepted — exact v37 RUNNING

The local pre-dispatch composite verifier first returned NOT_ATTEMPTED because its expected Notebook SHA literal was mistyped. The actual candidate SHA above was independently verified; no Kaggle request occurred from that check. Only the verifier literal was corrected.

A subsequent single official RKB Kaggle CLI push through the `zigomaro` profile was accepted:
```text
kaggle kernels push -p artifacts/codex/kaggle/rkb-comment/rkb-vk-comments-monitor-261227v37auditloc/kernel -t 3600
exit_code=0
stdout: Kernel version 37 successfully pushed.
timed_out=false
```
The CLI wrapper exposes no dispatch operation ID or timestamp; both are explicitly UNKNOWN, not inferred.

Exact version-qualified Kaggle SDK readback:
- job `job_628382762a3e0e7ff58e1ea3`
- operation `op_940e3060629813df8b43e76d`
- observed at `2026-12-27T16:36:23.889252Z`
- kernel ID 154177798; current version 37; requested label `v37`; status `RUNNING`; empty failure message.
- `push-receipt.json` SHA-256: `1b422cfee05cb755ecd3568322e70ac25608f82595b0997e8ecd23dcfe676afd`.
- Updated `launch-intent.json` SHA-256: `8964aaf1b9e46da657e546e1088e6677080dc89e9001d118446b478ad23b166d`.

The exact accepted v36 state Dataset v12 was re-read through the official Kaggle SDK before dispatch: private/READY, 2,936,832 bytes, SHA-256 `2025075c7920a3027338a08b0d78cbf3becd3219bd32bd64cf3dd134360957bd`; no Dataset republish.

## Current terminal observer

The existing v36 terminal watcher was copied to the v37 run directory and version-bound with exactly seven literal changes: ROOT, OUTPUT, SUMMARY, outer RUN_ID, VERSION=37, identity-error label and `version_label="v37"`. Polling, output download, SQLite integrity/metrics and UR-025 logic are unchanged.

- Watcher: `artifacts/codex/kaggle/rkb-comment/rkb-vk-comments-monitor-261227v37auditloc/watch-v37.py`.
- Watcher SHA-256: `956352b7963cbd264d101a72b7d5a4e0047d5f088d139f7c7db7747a229c6f06`.
- Static verification: Python syntax PASS; exact seven-literal diff; exact version label v37; original poll/output/SQLite/UR-025 logic unchanged.
- Same-run watcher job `job_3d5d8131d82ac0aeecdd8598`, operation `op_408d7bfd7221be487c68cb5c`.
- Latest recorded provider poll #8: `2026-12-27T16:48:54.206133Z`, status RUNNING, `failure_present=false`; observer process active. Do not start a duplicate kernel push.
- The watcher is configured to observe the exact version until terminal, then retrieve the five required outputs and verify receipt/checkpoint, SQLite integrity/metrics, queue/preview claims, model ledger, audit and VK-write rows. At this update, terminal output download and audit-locator acceptance are still pending.

A separate read-only live-log request to version label v37 has not yet returned content; that endpoint delay is not a provider/kernel failure and does not replace the main watcher.

## Immediate next actions

1. Continue observing the same watcher job `job_3d5d8131d82ac0aeecdd8598` until exact v37 terminal; no repeat push.
2. On terminal, verify all five required outputs exist and capture exact file hashes/byte sizes.
3. Inspect inner `run-receipt.json` separately from provider status; record inner COMPLETE/PARTIAL and exact stop reason.
4. Verify `vk-monitor.sqlite3` byte/hash, `PRAGMA integrity_check`, receipt/run metrics, queue status/duplicates, exact preview-to-claimed rows, model attempts and backlog deltas.
5. Inspect `triage-audit.json`: confirm actual attachment records carry numeric `owner_id`, `id`, `date` where supplied, while the sanitizer continues excluding title/description/caption, media URL/access_key and media bytes. Keep VK write counters at zero.
6. Deliver the terminal evidence and exact owner-specific data to the canonical Slack thread and update root Worklog/current Handoff/Restore Context as appropriate. Do not claim candidate-level local-PG evidence unless OpenCode→local tool→real SQL→passage/source IDs are separately proven by the PG Lab stream.

## Acceptance criteria

- Candidate/source pins and exact Dataset v12 checkpoint validated.
- Regression proving integer locators are copied and non-integer/text/media fields remain excluded; relevant suite PASS.
- Actual changed v37 push accepted and exact v37 observed QUEUED/RUNNING.
- Exact run reaches terminal; required outputs are read back and byte/hash verified.
- Runtime audit rows prove numeric locators are present and sanitizer boundary remains intact.
- Inner result/checkpoint and monitor/crawler/backlog/model metrics are reconciled.
- VK writes/comments/posts/replies = 0; paid inference = 0; production PG/Dataset writes = 0; ACL/credential changes = 0; PR merge/deploy = 0.

**Current status: VERIFY, not DONE.** Launch acceptance is satisfied; terminal output/audit acceptance remains open.