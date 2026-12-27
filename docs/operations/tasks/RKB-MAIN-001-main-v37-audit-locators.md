# RKB-MAIN-001 — Deliver Main v37 with attachment audit locators

**Task type:** NOTEBOOK_CODE    
**Problem Key:** `main.attachment-audit.numeric-locators`  
**Normalized problem:** Main monitor attachment audit must retain the permitted numeric VK locator fields while preserving the explicit boundary for non-locator attachment data.  
**Recognition clues:** missing owner/post/date integers; attachment audit locator fields; v36→v37 numeric locator acceptance.

**Role sponsor:** Global Driver (accountable for Main integration, launch and acceptance)  
**Executor:** current Main task claimant; this is not a role transfer  
**Status:** DONE  
**Priority:** P0  
**Target:** `zigomaro/rkb-vk-comments-monitor`, Kaggle kernel ID `154177798`  
**Account/profile:** `zigomaro` through the existing official RKB DevCoveer/Kaggle CLI route  
**Owner at acceptance:** Global Driver, persistent-goal-window dbf71677-3bc6-457e-aca6-5a8e0bef13ca  
**Last evidence:** Slack sponsor acceptance/heartbeat ts 1798395825.585269 (2026-12-27T18:23:45.585269Z); exact v37 watcher terminal COMPLETE at 2026-12-27T17:16:57.045Z.  
**Primary worktree:** project `regional-knowledge-base`, `/home/dev/projects/regional-knowledge-base`, branch `main`.

## Required product outcome

Publish a genuinely changed Main Notebook v37 based on the accepted v36 checkpoint, observe the exact new version QUEUED/RUNNING, then verify its terminal output and that the existing attachment audit contains the numeric VK locator fields. This is not complete at source commit, unit tests, local Notebook build or push acceptance alone.

## Observed defect and minimal fix

The v36 per-run attachment audit omits numeric `owner_id`, `id` and `date` from media attachment records. In the existing `record_post_audit()` path, retain only values that are actual integers. Existing boundary remains: record_post_audit() retains only actual integer locator values, while excluding private photo URL/access_key, raw title/description/caption and media bytes. Public audio/link attachment references in copied-history/source-samples are intentionally preserved by the existing reference contract. This direct owner correction supersedes the older blanket-URL clause; privacy/scrubbing remains closed and must not be broadened without a confirmed incident or fresh owner instruction. No prefilter, UR-025, routing, SQLite schema or persistence-policy change.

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

## Exact terminal provider/readback and sponsor acceptance

- One official RKB Kaggle CLI push through the zigomaro profile accepted changed Notebook version 37. Push receipt SHA256 1b422cfee05cb755ecd3568322e70ac25608f82595b0997e8ecd23dcfe676afd; exact SDK readback at 2026-12-27T16:36:23.889252Z: kernel 154177798, current version 37, label v37, status RUNNING.
- Same-run watcher: job_3d5d8131d82ac0aeecdd8598 / op_408d7bfd7221be487c68cb5c; terminal provider COMPLETE at 2026-12-27T17:16:57.045Z; inner run rkb-vk-monitor-20261227T163630Z is PARTIAL / completed_with_errors.
- All five required output files downloaded and verified against the watcher manifest:
  - run-receipt.json: 23,463 B, SHA256 ddd2e93ce5964ec302ec6cdd2694961e20577205378242cf87df1a68ad18f4f3
  - preview-outbox.json: 24,285 B, SHA256 3a99fc7efaa581c816fced3a78341050ca2db75579f0a5a639dda33d16f9a7ce
  - vk-monitor.sqlite3: 3,219,456 B, SHA256 83b51420b0b9057acee442e292d7707d28609939ae8c3385155052474fbb1357
  - opencode-model-inventory.json: 163,928 B, SHA256 b4944a3e2fc8bc873f0e4a9b36c8ca71ef68776167af86ba11c7b7b00021565f
  - triage-audit.json: 148,403 B, SHA256 59384b8253313609aa3dc57d4bff107442d19c0416e3140febd39a7591af6dcd
- SQLite integrity ok; exact run row/metrics and checkpoint bytes verified. Final attachment audit counts 284 objects; owner_id 283/283, id 283/283 and date 282/282 of supplied fields are integer; no non-integer supplied locator. One attachment did not supply date.
- CI run 52135531086, job 161212100363: compileall PASS and 151/151 tests PASS. Regression test_attachment_audit_preserves_numeric_locators_without_media_copy executes the callback and asserts integer locator preservation plus exclusion of raw text/private photo URL/access key/title/description/caption. Additional exact Notebook boundary test (operation op_d7800117cbe0bb62293cdf7e) proved str, float, and bool locator values become null while integer locators remain. No Notebook/test source changes were made in this acceptance window.
- Five nested URLs (four audio + one link) are intentionally public references; access_key=0 and no media bytes are present. Owner correction at Slack ts 1798394202.268489 plus the direct goal's closed privacy/scrubbing scope supersede the packet's older blanket URL-removal sentence. Do not strip public URLs. The earlier helper's blanket-URL FAIL_ATTACHMENT_SANITIZER is an obsolete assertion, not a privacy incident.
- Metrics: 2,512 wall items / 28 pages; 28 new posts; 14/14 communities and profiles scanned; 90 crawler sample posts; community samples 6/7 completed (one error with no detail), profile samples 13/13 completed; four candidates enqueued (pending 50→54), four preview claims, active UR-025 71/71, duplicate pairs 0; VK write rows 0.
- Model ledger: 48 physical attempts (39 inference_ok, 9 provider_free_limit) across nine actually used zero-input/zero-output text-cost compatible models; eight post decisions ended provider_free_limit after every available model was exhausted. The eight affected post IDs remain in SQLite scan_marks as new_pending and are selected for re-fetch/retry by existing pending_wall_work() / wall_pending_marks(); they were not discarded. DB holds 13,282 new_pending rows. Read-only confirmation operation op_f31de683a13f86a4159db8fa matched all eight IDs.
- rkb_search_requests=0 and opencode_rkb_model_request_attempts=0; local RKB reader was not bound, so no RKB passage/source IDs are claimed. This packet closes only Main v37 locator/output acceptance, not the end-to-end product outcome.

## Immediate next actions — independent Main P0 remains open

1. Do not duplicate v37 and do not send a no-op v38. Main's changed-version clock remains >60 minutes overdue from v37 readback; keep the hourly alert visible until a genuinely changed, source-pinned version is accepted and observed QUEUED/RUNNING.
2. There is no evidence-backed Main code fix to ship in this window. On the next independently authorized Main increment with a real product delta, confirm the eight persisted new_pending IDs are re-fetched and advanced to real decisions.
3. The single community sample error is UNKNOWN because only a count is in the receipt and no exception is present in the log. Capture its cause only if the error recurs; do not add speculative instrumentation or change unrelated policy.
4. PG Steward owns the separate PG Lab P0 and its worktree/kernel; do not integrate candidate-level RKB evidence until its actual OpenCode→local tool→CLI→SQL→passage/source-ID result is proven.

## Acceptance criteria

- Candidate/source pins and exact Dataset v12 checkpoint validated.
- Regression proving integer locators are copied, non-integer values are rejected, and raw/private text/photo media fields remain excluded; CI compileall and 151/151 suite PASS.
- Actual changed v37 push accepted and exact v37 observed QUEUED/RUNNING.
- Exact run reaches terminal; required outputs are read back and byte/hash verified.
- Runtime audit rows: 284 attachment objects; present owner_id/id/date values integer, no non-integer supplied locator; public audio/link refs retained per owner correction, private access material/raw media excluded.
- Inner result/checkpoint and monitor/crawler/backlog/model metrics are reconciled.
- VK writes/comments/posts/replies = 0; only nine explicit-zero text-cost candidates used (no paid model route; no billing receipt was emitted); production PG/Dataset writes = 0; ACL/credential changes = 0; PR merge/deploy = 0.

**Current status: DONE (2026-12-27).** Sponsor accepted the exact v37 provider readback, terminal bundle, checkpoint, numeric attachment locator audit, regression/CI and model/backlog reconciliation. This closes only RKB-MAIN-001; Main's independent hourly changed-version P0 and the complete PG→OpenCode→RKB product path remain open.