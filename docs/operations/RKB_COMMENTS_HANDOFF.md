# RKB Comments — canonical live handoff

Updated: 24 December 2026 — v25 checkpoint re-attested; focused model tests 3/3 PASS; v26 terminal ERROR; attempt 8/8 exhausted
Goal ID: `rkb-comments`  
Lane: `comments`  
Repository: `onedayonemasterpiece/rkb-comment`  
Branch: `chatgpt/restore-kaggle-control-plane-20261222`  
PR: [#1 — open, unmerged](https://github.com/onedayonemasterpiece/rkb-comment/pull/1)

This file is the exact `goal_ref` of the persistent Task Launcher goal. It is the authoritative current state and next action for every recurring window. Do not create a replacement one-off window or re-register the goal to change prompt text

## Current execution override — v25 checkpoint and full audit re-read; live PR binding refreshed (24 December 2026, 21:04Z)

This window performed read-only checkpoint/audit reconciliation and documentation synchronization. It did not create a Kaggle run, consume another attempt, or change the shortlist contract.

- **PR/code binding:** PR #1 remains OPEN / unmerged. The eight source/test blobs below were re-read at pre-documentation HEAD `d6f416bcf4b57c237c58c723eaa5c4ba012c4916` and still match the exact tested snapshot. The Worklog and Handoff synchronization commits are documentation-only; that read SHA is historical, not a current-HEAD pointer. Re-fetch PR #1 HEAD at every window. Current code/test blobs: Notebook `017242bf2eb9b3e6da96149b34ede5f3d3496f32`; wiring tests `8b57bcaffd983347a5aaade8c9eb9f7ac17aca6e`; monitor module/tests `cb3b4adc4fcb490d499471805ca4bd54d5441c25` / `ecaab67c025f68cd41f8071b2e66659b86bc072d`; RKB screening module/tests `776cbe83e07dc191e2dcae5fdda57f48ebacb086` / `38e024e4ead0ca9185d609b2b459f2390c8c8f14`; comment-quality module/tests `1c4f5d842e6fa4de1e649f6aaa7389a6264b7896` / `dc7e7ab475ee0436956f58a8d883531876feda7b`.
- **Exact-code validation:** those blobs remain identical to the already executed isolated snapshot: **129/129 tests passed**, job `job_9fa06ffa67a25912c57818e3`, op `op_8fd91db731560ffcacba2ec5`; compileall exit 0, op `op_624c18bd098742b14614cbea`.
- **Focused model-pool regression:** the same isolated source snapshot ran primary + seven verified alternatives, timeout-to-next-model/no-repeat, and per-model free-limit round-robin: **3/3 PASS**, exit 0, operation `op_f96baffb1fe1ff0e85d44834` (0.382s). Offline/source proof only; not live Kaggle validation. GitHub Actions workflow runs and combined status for the checked code snapshot `d6f416bcf4b57c237c58c723eaa5c4ba012c4916` were both empty. The later Worklog/Handoff/Restore commits are documentation-only; no CI result is claimed.
- **Durable Worklog:** latest append commit `5682e94bd9a8e2f4436a1001ef4d2e4c849109bf`, Worklog blob `f38a92d41c1f9a240e4d05aab968d00df569e0fc`. Remote readback contains the 21:04Z focused-test entry.
- **Latest valid checkpoint:** unchanged v25 run `rkb-vk-monitor-20261224T181807Z`, provider COMPLETE / inner partial, SQLite **1,220,608 bytes**, SHA-256 `6666976f1edab41b29f94b9036c39516ecc3abdfa39fd1b54bfb95f2164f289d`. Existing attestation operation `op_ac7fdd5f4f92d13cfccd6d7c` exited 0 with all **11/11** checks true: receipt/readback bytes and SHA, integrity, exact run row and metrics equality, all required outputs, and no VK writes.
- **Full v25 audit:** the 577-line `triage-audit.json` was read in complete ranges and parsed. It contains zero post rows and five crawler source samples (2 communities / 3 profiles); outcomes are community 1 exclude + 1 timeout error, profile 1 exclude + 2 review. Total: 2 exclude / 2 review / 1 triage_error. Preview outbox independently contains `candidate_count=0`, `candidates=[]`; candidate queue was 12 pending, 0 newly enqueued, 0 claimed. RKB MCP calls are therefore 0 because no Preview candidate existed, not because an evidence search was skipped for a saved candidate.
- **v25 work performed:** guide registry 209 (110 communities / 99 profiles); permanent monitor roster 113 / 98; crawler registries 112 / 393. Monitor selected 14 communities +14 profiles but scanned 0/0; wall pages/items/new posts 0/0/0. Crawler community samples 2/2 (10 posts), profiles 3/3 (14 posts); source triage 2/1/1 for communities and 3/3/0 for profiles; 21 new profiles. Pending queues: communities 89→88 (−1); profiles 321→339 (+18). This is crawler progress, not a completed monitor cycle; one valid run does not justify cap changes.
- **OpenCode v25:** six physical source attempts =4 success +1 provider_free_limit +1 timeout; seven distinct models actually used. The existing secret Dataset's legacy `opencode_model` still overrode the configured `opencode/big-pickle` primary. v26 intent carried the revised primary configuration, but v26 produced no valid usage ledger; corrected eight-model live rotation remains unverified.
- **v26 remains invalid and final:** existing kernel `zigomaro/rkb-vk-comments-monitor`, ID 154177798; v26 / attempt 8 of 8; run `rkb-vk-comments-monitor-2612243623c2a6v8`; launcher job `job_019b5e04e875f130eab3729c`; dispatch op `op_77c48928ccbd492f8482a4cb`; request key `rkb-comments-v26-3623c2a6`. The launcher receipt records TIMEOUT, five missing required outputs, no downloads, no Preview and no inner metrics; official manifest is `{"files":[]}`. A subsequent official SDK version-qualified read recorded provider terminal ERROR. Recovered SQLite/logs are diagnostic only (failed run row; no official receipt/Preview/audit), not a checkpoint. The push budget is exhausted: no retry, v27, replacement kernel or further Dataset.
- **Source isolation/RKB boundary:** Notebook code configures `websearch=false` and denies Web Search/Fetch tools, with wiring-test coverage; this is source/test proof only, not a post-fix live-run proof. Prior v23 had 6/6 successful authorized RKB searches / 18 passages for three candidates. v25 had no Preview, and v26 no accepted Preview; do not promote diagnostic gate rows.
- **Safety:** VK writes/comments/posts/replies =0; no RKB DB writes; no PR merge or deploy. Shared `regional-knowledge-base` checkout and unrelated dirty changes were not modified.
- Goal remains active/incomplete (`goal_done=false`). Next safe work: inspect only the retained v26 launch/config evidence for whether `opencode_primary_text_model` was supplied, distinguishing that intent from the older Notebook blob actually pushed. Do not start another Kaggle run or push.

## Current execution override — invalid-JSON partial/export path verified offline (24 December 2026)

This newest override completes the previously listed offline partial/export verification. It does not change the data checkpoint or Kaggle attempt budget.

- **PR/code binding:** PR #1 was re-fetched at window start with observed head `4cc2f2da8483c690e3eea7898e9954e167111854` (open, unmerged). Since tested code-bearing commit `9b2b7821e992387711679a71da4963673010010b`, only docs changed. Live Notebook/test blobs remained `017242bf2eb9b3e6da96149b34ede5f3d3496f32` / `8b57bcaffd983347a5aaade8c9eb9f7ac17aca6e`; monitor module blob `cb3b4adc4fcb490d499471805ca4bd54d5441c25`.
- **Full suite:** 129/129 passed, 0 failures/errors/skips; job `job_9fa06ffa67a25912c57818e3`, launch op `op_8fd91db731560ffcacba2ec5`. Compileall exit 0, op `op_624c18bd098742b14614cbea`. No GitHub Actions run/status exists for the tested code-bearing SHA.
- **New offline proof:** script `artifacts/codex/kaggle/rkb-comment/pr-validation-d03ee291/validate_invalid_json_partial_export.py`, SHA-256 `6ebe0161e5e4486aed9e922827bd4755419ec83f1099703303b055f172ef6fab`; write op `op_1e6465e39da8ec6524d03dff`; execution op `op_d80d94c42a4e5509c07adedc`, exit 0 / 535 ms. The script drove the actual monitor cycle through `TriageUnavailable("invalid_json")` and then ran the exact Notebook `rkb-preview-output` cell.
- **Assertions:** status `partial`; stop `invalid_json` at `monitor_wall_triage`; one persisted `triage_error` audit row; failed post remains unscanned/retryable; zero Preview candidates; output files `vk-monitor.sqlite3`, `run-receipt.json`, `preview-outbox.json`, `triage-audit.json` all created. SQLite integrity `ok`; persisted metrics exactly equal receipt metrics. Only VK read `wall.get` occurred; VK writes = 0. This is offline proof only, not a Kaggle run.
- **Profile backlog:** `pending_profiles()` already round-robins FIFO queues across `members/followers/friends/subscriptions` with persistent last-relation rotation. Interrupted triage leaves the sampled item pending for retry. Existing tests cover rotation/revisit. Do not tune caps from the single valid v25 +18 profile backlog delta or invalid v26 diagnostic counters; the required comparable valid-run series is incomplete.
- **Checkpoint/budget:** v25 remains latest valid checkpoint (1,220,608 bytes, SHA-256 `6666976f1edab41b29f94b9036c39516ecc3abdfa39fd1b54bfb95f2164f289d`). v26 remains provider ERROR / attempt 8 of 8 and diagnostic only. No further Kaggle push/run/retry.
- **No side effects:** no RKB MCP searches were applicable because no valid new Preview candidate exists; no VK writes/comments/posts/replies, PR merge or deploy. Shared DevCoveer tracked digest unchanged; unrelated dirty files/worktrees untouched.
- Goal remains active/incomplete (`goal_done=false`). Continue with offline source-isolation/profile-backlog review only.

## Current execution override — v26 failure diagnosed; parser repaired; exact-head suite passed (24 December 2026)

This entry supersedes the earlier v26 no-output/no-diagnostic-recovery and test-pending statements where applicable. It does **not** change the data checkpoint or push budget.

- **Provider/run:** same single v26 attempt 8/8 on private kernel `zigomaro/rkb-vk-comments-monitor` (154177798), run `rkb-vk-comments-monitor-2612243623c2a6v8`, launcher job `job_019b5e04e875f130eab3729c`, operation `op_77c48928ccbd492f8482a4cb`, request `rkb-comments-v26-3623c2a6`. Launcher receipt TIMEOUT; later official SDK provider terminal ERROR. No retry/ninth push.
- **Checkpoint:** v25 remains the only valid checkpoint: 1,220,608 bytes, SHA-256 `6666976f1edab41b29f94b9036c39516ecc3abdfa39fd1b54bfb95f2164f289d`. The official v26 output manifest remains empty and lacks `run-receipt.json`, `preview-outbox.json`, `vk-monitor.sqlite3`, `opencode-model-inventory.json`, `triage-audit.json`.
- **Supplemental recovery:** a local diagnostic SQLite was recovered outside the official manifest, 1,261,568 bytes, SHA-256 `9aefa96e7e26fb175878e231963c04315cadd1a85d0257b639dd405292c3f7d`, integrity_check=ok, but run `rkb-vk-monitor-20261224T185710Z` is failed and has no official receipt/Preview/audit. This file is not a checkpoint and is not promoted.
- **Diagnostic progress before failure:** 1,308 wall items / 14 new posts; 12 logical post assessments (3 keep, 2 maybe, 7 exclude); UR-025 3 pass / 0 reject. Crawler community: 7/7 samples, 35 posts, triage 7/7; profiles: 13/10/3 sample attempts/completed/blocked, 50 posts, triage 10/10, 20 new queued profile IDs. Pending snapshots 88 communities /339 profiles. Queue 12 pending /25 claimed /20 abstained. The raw physical OpenCode usage ledger is empty, so model attempts/rotation cannot be reconciled. These are supplemental diagnostics, not receipt metrics.
- **Exact failure:** non-vision JSON parse ValueError escaped because `_run_opencode_json` used bare `raise`; the existing cycle catches `TriageUnavailable`. Notebook now raises `TriageUnavailable("invalid_json", context=context)` for that path. The unfinished post remains unscanned; existing partial/error/export machinery is reused. Vision, quota handling, rotation and UR-025 are unchanged.
- **Code:** Notebook commit `4600d60a18291b10a3dc8a25ef45924f3b003e4d` (blob `017242bf2eb9b3e6da96149b34ede5f3d3496f32`); regression test commit / current PR HEAD `9b2b7821e992387711679a71da4963673010010b` (test blob `8b57bcaffd983347a5aaade8c9eb9f7ac17aca6e`). PR #1 is still open/unmerged.
- **Verification:** exact-head isolated full unittest suite 129/129 pass (0 failures/errors/skips), job `job_9fa06ffa67a25912c57818e3`; compileall exit 0, operation `op_624c18bd098742b14614cbea`. GitHub Actions API reports no workflow run and no commit status for this SHA; do not call this CI.
- **Next:** no Kaggle push is permitted: v26 exhausted 8/8. Continue offline exact-source testing/audit only. Three diagnostic gate rows are not Preview candidates; v26 RKB MCP calls 0. VK writes/comments/posts/replies 0. Goal active/incomplete (`goal_done=false`); no merge/deploy.

## Current execution override — v26 provider terminal ERROR; attempt 8/8 exhausted (24 December 2026)

This current override supersedes every earlier v26 RUNNING/UNKNOWN observation below. The local launcher wait and the later Kaggle provider terminal status are different evidence. v25 remains the latest valid monitor/checkpoint state.

- **Actual pushed run:** existing private kernel `zigomaro/rkb-vk-comments-monitor`, ID `154177798`; v26 / attempt 8 of 8; run `rkb-vk-comments-monitor-2612243623c2a6v8`; launcher job `job_019b5e04e875f130eab3729c`; dispatch operation `op_77c48928ccbd492f8482a4cb`; request key `rkb-comments-v26-3623c2a6`. One push accepted. Never repeat or dispatch a ninth attempt.
- **Launcher result:** `launcher-receipt.json` records local wait status `TIMEOUT` at `2026-12-24T19:23:53.286906Z`; the original job finished failed with exit code 2. This does not itself describe provider status.
- **Provider terminal result:** independent official Kaggle SDK read for the exact private kernel/version returned `provider_status=ERROR`, empty failure message, and null session ID. Independent output inspection (job `job_862b0705ef558b5d3662d338`, operation `op_33d25bc20858470bf684d02d`) returned six unnamed zero-byte output entries. Version-qualified session log is 0 bytes. The provider does not expose a more specific cause; do not attribute this to OpenCode, notebook code or quota without evidence.
- **v26 is invalid:** receipt `downloaded_files=[]`; required outputs missing: `preview-outbox.json`, `run-receipt.json`, `vk-monitor.sqlite3`, `opencode-model-inventory.json`, `triage-audit.json`; output manifest is `{"files":[]}`; SQLite and Preview absent; inner run ID/status/metrics empty. No candidate can be handed off and no RKB MCP requests were applicable. Do not treat missing metrics as zeros.
- **Latest valid checkpoint:** v25 SQLite, **1,220,608 bytes**, SHA-256 `6666976f1edab41b29f94b9036c39516ecc3abdfa39fd1b54bfb95f2164f289d`. Required artifacts, SQLite integrity and exact receipt/SQLite metric equality passed. The v26 input state Dataset version 2 was byte-identical to this checkpoint. v25 remains the only continuation checkpoint.
- **Last valid cycle:** v25 provider COMPLETE / inner monitor PARTIAL at crawler source sampling (`opencode_timeout`). Registry 209 (110 communities/99 profiles); permanent monitor roster 113/98; crawler registry 112/393; profile crawler pending backlog grew 321→339 (+18), while community backlog fell 89→88 (−1). v25 monitor selected 14/14, scanned 0/0, wall items 0, prefilter 0/0, post triage 0, UR-025 0/0; queue pending 12, Preview 0. Crawler samples: community 2/2 (10 posts), profiles 3/3 (14 posts); source triage 2/1/1 community and 3/3/0 profile. Physical OpenCode source calls 6/4/1/1; only 7 actual model IDs, with configured primary missing because the legacy secret Dataset setting overrode it. v26 did not live-validate the corrected eight-model pool.
- **Safety:** v26 intent records `comments_or_posts_sent=false`; VK writes/comments/posts/replies remain **0**. v25 made 11 VK reads and no writes. v25 Preview count 0, so no RKB queries/calls; the earlier v23 Preview evidence receipt remains 6/6 successful authorized RKB searches / 18 passages. Never replace candidate evidence with generic Web Search.
- **Code/test snapshot binding at test time:** PR #1 was re-fetched live immediately before validation at HEAD `a9de86cb7a16f1322a482c9890731ce8fb4d2f98`; the Notebook/wiring-test blobs were `6364e246db39b9574d4e9aa313262ed46ebbb8dd` / `ced2e53e7a84ef8bd0a39b3360313b20674c40d0`, and monitor module `cb3b4adc4fcb490d499471805ca4bd54d5441c25`. An isolated snapshot with those exact code/test Git blobs passed compileall and **128/128 unit tests**, operation `op_2e22eea502c51efcc4768c8d`, exit 0. No workflow run existed for the tested HEAD; this is local validation, not CI. Worklog/Handoff/Restore synchronization after the test consisted only of documentation commits; fetch the live PR HEAD again before any next branch-dependent action.
- **Next action:** no more Kaggle pushes; attempt 8/8 is consumed. Continue safe local code/test review, prioritizing the v25 profile-crawler backlog growth without relaxing UR-025 or changing unrelated workspace state. Preserve v25. Any future Preview candidate must receive actual authorized `Kalinigrad_base.search` enrichment before comment-ready handoff.
- Goal remains active/incomplete (`goal_done=false`). No VK writes/comments/posts/replies, PR merge or deployment.

t.

## Historical execution override — RKB funnel and v24 failure (superseded by v25/v26)

This override supersedes older v23-only next-action notes below.

- Latest pushed attempt: **v24 / 6 of 8**, provider terminal **ERROR**. Latest valid checkpoint remains v23 / `rkb-vk-comments-monitor-261224155214ffe0`. The v24 `NameError: run_result is not defined` was caused by Notebook JSON serialization: the 15 KB `rkb-filter-and-opencode` source array collapsed into one line without newlines and began with a comment, so Python treated the monitor body as a comment. v24 never entered the monitor cycle, has no monitor receipt/Preview/audit/SQLite and is not a checkpoint. Do not repeat v24.
- Code-bearing repair snapshot: commit `e12397a70cecffdfbe42b8d84f4944a6a157e78d`; Notebook blob `aa9db9d2db0f0e2c95f1ed5ea0640665560e0ac3`, wiring-test blob `21e5bc0872f6c08fabbbf89150ad57c5ebfd9c01`. It restores the v23 monitor cell with `max_requests=80` and line-per-source serialization; cell 4 has 295 JSON source-line entries / 296 physical lines and assigns `run_result` before claim cell use. Regression coverage checks serialization, assignment-before-use, Preview dependency, and multi-model rotation/exhaustion.
- OpenCode v23 used 34/34 successful text calls on DeepSeek only, although seven alternate free text models had passed clean signed-out Kaggle inference. The updated dispatcher now round-robins ordinary text/source decisions across the configured primary plus seven verified alternatives (up to eight distinct IDs): after every success it advances; a `provider_free_limit` exhausts only that model for this run and continues with the next. Do not retry the same model/context after quota rejection. Vision stays pinned and is accounted separately. The new pool/rotation receipt metrics and regression tests are present, but live validation is pending because v24 failed before inference.
- The v23 Preview candidates have received six real authorized RKB MCP searches through Kalinigrad_base.search (two per candidate), all successful, returning 18 passages. Evidence: docs/research/RKB_PREVIEW_EVIDENCE_v23_20261224.md. Results: Kant candidate — direct source support; Svetlogorsk route — contextual support including the 1906 station / 1907–1908 sanatorium-water tower timeline; Astronomical Bastion — contextual fortress-engineering passages, not direct proof of the specific drainage network.
- The local Kaggle RKB reader remains intentionally unbound because a standalone Notebook cannot manufacture the real controller-issued restore capability. This is not permission to bypass ACL. It is also not a reason to skip RKB: the ChatGPT recurring lane must execute the separate authorized RKB MCP search for each claimed Preview candidate and persist its result in the Worklog/Handoff. If the MCP is unavailable, mark the candidate pending/unavailable; never report the RKB step as complete or switch to generic Web Search.
- PR #1 remains open/unmerged. The last observed PR HEAD before the latest documentation synchronization was `5579402e8194a1ea0c197e671ed33ec63a20c108`; since documentation commits themselves advance the branch, this is a dated observation, not a durable current pointer. Always fetch the live PR HEAD before branch-dependent work. Actions/combined status at that snapshot were empty; no full suite was claimed as passed.

### Mandatory RKB evidence receipt per Preview handoff

For each candidate, run all prepared rkb_queries through the connected RKB MCP; record candidate ID/permalink, queries, actual request count, status, passage IDs, source title/authors/year/locator/citation and concise assessment as direct support, contextual-only, incidental/unrelated, not found in checked queries or unavailable. A useful outcome may be a grounded factual supplement or a question that opens a well-supported discussion; do not force a comment or inflate direct-support counts. Keep this ChatGPT-side receipt separate from Kaggle runs.metrics_json.

## Historical v23 data checkpoint (superseded by v25)

- **Current provider:** existing private kernel `zigomaro/rkb-vk-comments-monitor` / ID `154177798`, **Version #23 — Successful / COMPLETE**, attempt **5/8**. Run `rkb-vk-comments-monitor-261224155214ffe0`; launcher job `job_06f6a501d974bc2c3547e2e7`. Do not repeat v23.
- **Inner monitor:** `rkb-vk-monitor-20261224T155747Z`, status `partial`; stop `vk_request_budget_exhausted` at `monitor_wall_triage` after exactly 60 VK read requests; `vk_rate_limited=false`. This was the v23 runtime cap `max_requests=60`, not a Kaggle failure or provider/model quota issue.
- **Latest saved state:** v23 output SQLite `artifacts/codex/kaggle/rkb-comment/rkb-vk-comments-monitor-261224155214ffe0/output/vk-monitor.sqlite3`, 1,200,128 bytes, SHA-256 `5c2d78bf78bac078b4419fd664f70cced93f778499884e4fbc79e048ad296bcc`. v23 receipt has 142 metrics and SQLite `runs.metrics_json` exact match; output manifest verifier confirms 11/11 files.
- **v23 result:** registry 209 (110 communities/99 profiles); monitor 19 new wall posts, 19/19 post triage, decisions 3 keep/3 maybe/13 exclude, gate 3/0; crawler discovered 25 IDs. Community backlog 96→89 (−7), profile backlog 309→321 (+12). Communities sampled 7/7; profiles 8/13 completed (5 blocked). OpenCode 34/34 successful model requests, zero quota rejections. Three Preview rows all pass UR-025, zero duplicates/failures.
- **Safety:** source isolation passes (Web Search off, Web Fetch denied, zero such calls); the in-Notebook RKB reader remains unbound and made 0 runtime requests, while the separate ChatGPT RKB MCP candidate-enrichment stage completed 6/6 successful searches / 18 passages for the v23 Preview. VK writes/comments/posts/replies 0.
- **Current code/test state:** code-bearing commit `e12397a70cecffdfbe42b8d84f4944a6a157e78d`; Notebook blob `aa9db9d2db0f0e2c95f1ed5ea0640665560e0ac3`; test blob `21e5bc0872f6c08fabbbf89150ad57c5ebfd9c01`. Docs-only commits have advanced the PR beyond this code-bearing revision; fetch the actual current PR HEAD at each window, then confirm these blobs remain unchanged. Notebook cell 4 has 295 JSON source lines / 296 physical lines, assigns `run_result` before cell 5 uses it, and retains `max_requests=80`. Model rotation code/test is present. Exact-current-HEAD test suite is not passed; old 99/99 belongs to prior HEAD `7ca0734...`.
- **Next action:** fetch PR #1's live HEAD from GitHub immediately before testing; confirm Notebook/test blobs still match the code-bearing repair snapshot; run the focused Notebook-wiring regression and full available suite against that exact fetched SHA. If tests pass, recheck terminal kernel version and exact v23 checkpoint bytes/SHA, then consider one v25 / attempt 7/8. Do not repeat v24.

## Обязательный owner-visible dashboard — каждый запуск и каждое окно

**Последний валидный monitor run — v25.** v26 / attempt 8 of 8 завершился provider `ERROR` без output и monitor receipt; v24 также не дал monitor metrics. Поэтому сравнение ниже — v25 с предыдущим запуском, у которого есть валидный monitor receipt, v23. Для v24/v26 отсутствующие показатели не считаются нулями.

| Показатель | v23 | v25 | Δ v25−v23 |
|---|---:|---:|---:|
| Сообщества в постоянном мониторинге после запуска | 113 | **113** | **0** |
| Профили в постоянном мониторинге после запуска | 98 | **98** | **0** |
| Сообщества всего в crawler после запуска | 112 | **112** | **0** |
| Профили всего в crawler после запуска | 372 | **393** | **+21** |
| Сообщества постоянного мониторинга реально просмотрено | 10 | **0** | **−10** |
| Профили постоянного мониторинга реально просмотрено | 9 | **0** | **−9** |
| Публикаций на стенах мониторинга просмотрено (`wall_items_fetched`) | 1 596 | **0** | **−1 596** |
| Публикаций прошло детерминистический фильтр | 19 | **0** | **−19** |
| Публикаций оценено OpenCode (`opencode_assessed`) | 19 | **0** | **−19** |
| Публикаций отобрано OpenCode (`keep`) | 3 | **0** | **−3** |
| Сообществ добавлено в будущий анализ crawler | 0 | **0** | **0** |
| Профилей добавлено в будущий анализ crawler | 25 | **21** | **−4** |
| Сообществ проанализировано crawler (`triage_assessed`) | 7 | **1** | **−6** |
| Профилей проанализировано crawler (`triage_assessed`) | 8 | **3** | **−5** |
| Сообществ отобрано crawler в постоянный мониторинг | 1 | **0** | **−1** |
| Профилей отобрано crawler в постоянный мониторинг | 0 | **0** | **0** |

### Детализация последнего валидного run v25

- **Реестр / roster:** guide registry 209 = 110 communities + 99 personal profiles; permanent monitor roster after run 113 communities / 98 profiles. Crawler registry after run 112 communities / 393 profiles.
- **Monitor:** selected 14 communities / 14 profiles; scanned 0 / 0; blocked 0 / 0. Wall pages/items/skipped/new posts: 0 / 0 / 0 / 0. Deterministic prefilter 0 pass / 0 reject. OpenCode post decisions 0 attempted / 0 assessed / 0 errors; keep/maybe/exclude 0 / 0 / 0; high-confidence gate 0 pass / 0 reject.
- **Crawler (separate from monitor wall posts):** community roots 1 attempted / 1 scanned / 0 blocked; profile roots 0 / 0 / 0. Community samples 2 attempted / 2 completed / 10 posts; profile samples 3 attempted / 3 completed / 14 posts; crawler sample posts total 24. Community source triage 2 attempted / 1 assessed / 1 error; profile 3 / 3 / 0. Included/reviewed/excluded/blocked: communities 0 / 0 / 1 / 0; profiles 0 / 2 / 1 / 0. New crawler IDs: 0 communities / 21 profiles; permanent monitor additions 0 / 0.
- **Backlog:** communities 89→88 (−1); profiles 321→339 (+18). This profile backlog growth is an explicit acceptance gap; do not hide it by combining populations or reducing discovery.
- **Candidate queue:** pending before 12; enqueued 0; claimed in v25 0; pending after 12; Preview 0; RKB queries planned 0 / actual RKB MCP calls 0. The previously saved v23 Preview has its own separate RKB evidence receipt (6/6 successful searches, 18 passages); do not attribute those calls to v25.
- **OpenCode physical source usage (not logical post decisions):** 6 attempts / 4 successes / 1 `provider_free_limit` / 1 timeout; 7 distinct IDs used, with `opencode/big-pickle` missing from the actual v25 run because the legacy `opencode_model` in the old private secret Dataset overrode launcher configuration. The v26 intent carried corrected primary + seven verified alternatives, but provider ERROR occurred before monitor execution; live eight-model rotation and timeout failover remain unverified.
- **Safety:** Kaggle provider v25 COMPLETE; inner monitor PARTIAL at `opencode_timeout` / crawler source sampling. VK reads 11; `vk_rate_limited=false`; VK writes/comments/posts/replies 0. Web Search is disabled and Web Fetch denied by the tested notebook configuration. No v26 monitor/web/RKB inference metrics exist.

### Правила определения и публикации показателей

1. Постоянный мониторинг — after-run значения monitored_communities_total_after и monitored_profiles_total_after. Crawler registry — after-run crawler_communities_total_after и crawler_profiles_total_after. Это разные популяции; не складывай их.
2. Просмотренные источники мониторинга — monitor_communities_scanned и monitor_profiles_scanned. Всегда рядом показывай selected и blocked, чтобы было видно, сколько выбранных реально обработано. Не называй selected просмотренными.
3. Публикации стен мониторинга — wall_items_fetched; новые публикации — new_posts_seen. Sample posts crawler — crawler_community_sample_posts_fetched и crawler_profile_sample_posts_fetched. Никогда не смешивай эти три счётчика и не называй общее число fetched уникальными публикациями.
4. Deterministic filter: считай pass/reject из явных counters, если они сохранены; иначе суммируй решения из полного triage-audit.json. Отмечай derived. Не выводи pass из одного лишь числа OpenCode без проверки audit. Если полного audit нет — UNKNOWN, не ноль.
5. OpenCode публикации: логические decisions — opencode_attempted, opencode_assessed, opencode_keep, opencode_maybe, opencode_decision_excluded; high-confidence gate — отдельно. Физические model requests — другая группа, не смешивать.
6. Добавления crawler в будущий анализ — crawler_communities_added / crawler_profiles_added; анализ crawler — crawler_community_triage_assessed / crawler_profile_triage_assessed; отбор в постоянный мониторинг — crawler_communities_selected_for_monitoring / crawler_profiles_selected_for_monitoring.
7. Каждый раз показывай backlog before→after и delta отдельно для communities и profiles, число attempts/completed/blocked и sample posts. Нулевые значения печатай как **0**, не скрывай.
8. При каждом новом run сравнивай с предыдущим реальным run. Если значение не изменилось — показывай Δ=0; если поле отсутствует — UNKNOWN + причина; запрещено подменять отсутствие метрики нулём. Поясняй, почему счётчик вырос, упал или не сдвинулся.
9. Отделяй Kaggle provider terminal status от inner monitor status, stop_reason и stop_stage. Успешный Kaggle kernel с partial monitor не называй полноценным циклом.
10. Пользовательский итог каждого окна обязан содержать таблицу этих 16 показателей, backlog/quality/safety и один ясный следующий шаг. Не заканчивай только техническим status/done сообщением.

The **only authoritative append-only Worklog** is the repository-root file [`RKB_COMMENTS_WORKLOG.md`](../../RKB_COMMENTS_WORKLOG.md). The old duplicate at `docs/operations/RKB_COMMENTS_WORKLOG.md` is deprecated and must not be read or updated. The acceptance contract is [`SHORTLIST_GOAL.md`](SHORTLIST_GOAL.md); detailed evidence is [`RESTORE_CONTEXT.md`](../../RESTORE_CONTEXT.md).


**Dynamic head rule:** SHAs in this handoff are dated evidence, not durable branch pointers. Each recurring window fetches current PR #1 HEAD live and verifies code/test blobs before code-dependent work. Docs commits may advance HEAD without changing Notebook/test blobs. Never call an old SHA current merely because it appears here.

## Mandatory window bootstrap

Before tool discovery, project searches, code changes or runtime actions, restore the saved state in this exact order:

1. Read the newest entry at the end of the **root Worklog**. Continue backward only as far as needed to establish the latest completed action, current job/run, exact operation IDs, evidence, blocker and next action. Stop when that boundary is clear; do not re-summarize old setup history.
2. Read this Handoff and reconcile its current-state section with the newest Worklog entry.
3. Read `SHORTLIST_GOAL.md` §§1–7 for scope and acceptance criteria.
4. Read only the exact evidence sections or saved operation receipts linked by the newest Worklog/Handoff entry.
5. Read project/runtime instructions only when the next concrete operation requires them and the relevant version has not already been read.
6. Perform one targeted live reconciliation of the current job/kernel/run, then continue the recorded action.

Memory restoration is the first work, not a preliminary step before broad discovery. Never rediscover the established launcher, kernel identity, workspace, credentials or generic Kaggle SDK/API methods.

## Goal and scope

Deliver a reliable, growing, deduplicated shortlist of suitable VK posts using the permanent guide-source monitor and the source-discovery crawler. The cycle is:

**TUNE OR IMPROVE → TEST → LAUNCH A REAL KAGGLE RUN → FOLLOW EXECUTION → DEBUG THE RESULT → SAVE METRICS/DECISIONS → TUNE AGAIN.**

This is an execution goal, not a recurring readiness review or documentation exercise. Each window must make a concrete contribution. A window that only rereads files, checks static statuses or describes a future action is not productive.

This lane ends at the shortlist handoff. Do not write final comments, perform downstream comment research, publish comments/posts or enable VibePublish. Preserve the existing UR-025 gate and no-VK-write boundary.

## Established execution route

- Code/PR repository: `onedayonemasterpiece/rkb-comment`, this branch and PR #1. Do not merge or deploy.
- Runtime workspace: DevCoveer project `regional-knowledge-base`, physical path `/home/dev/projects/regional-knowledge-base`. This is the established shared RKB runtime/launcher workspace; preserve its existing in-progress changes.
- Launch route: the existing RKB launcher in that workspace using its official Kaggle Python SDK/CLI.
- Stable private kernel: `zigomaro/rkb-vk-comments-monitor`, kernel ID `154177798`. Keep the same slug.
- Saved operation lookup: use the existing DevCoveer `direct_ops_v2` / `operation_get` route with the exact `operation_id`. Reuse existing receipts rather than repeating their work.
- Do not use the ChatGPT Kaggle connector, create another launcher/service, inspect generic SDK endpoints, or search for an alternate runtime route.

## Historical v18 lineage checkpoint — superseded by current execution pointer above

This section records the pre-v19 bootstrap only. v18 is **not** the latest run and its SQLite is **not** the current continuation checkpoint. The v18 Dataset/hash remains useful only for ancestry and historical reconciliation. Current continuation uses the v23 output SQLite named above; never restart from v18 or reconstruct a v19 starting state.

## Historical v19 launch plan — superseded; do not execute

The original v19 one-run plan, its 0/8 attempt count, its v18 starting-state directions and its old `discovery_pages_per_run` proposal are historical. Actual attempts are v19=1/8 ERROR, v20=2/8 ERROR, v21=3/8 COMPLETE, v22=4/8 COMPLETE, v23=5/8 provider COMPLETE / inner partial. Use the current execution pointer above and the newest Worklog entry for all future decisions.

## Persistent Task Launcher state

- Goal remains `rkb-comments`, lane `comments`, 20-minute interval; the persistent goal_prompt was refreshed on 24.12.2026 with dynamic evidence precedence so newer receipts/Worklog/Handoff supersede the dated v23/v24 baseline. Launcher lane is active; current run_count=23 counts ChatGPT windows, not Kaggle pushes. This Handoff remains the configured `goal_ref`.
- Do not hardcode a Task Launcher window-job ID here. Resolve the lane's current `last_job_id` from goal state; Launcher `run_count` is the number of recurring ChatGPT windows, not the Kaggle kernel version or the 8-attempt push counter. A window/job ID never proves a Kaggle provider run.
- Older scheduled-job IDs and scheduler snapshots in the historical Worklog are not the current job. Do not recreate the goal or start a manual replacement chat. The recurring goal must continue from this Handoff and the root Worklog.

## Remaining acceptance work

The goal remains incomplete. Latest push attempt is v24 (6/8), terminal ERROR before the monitor cycle; latest valid data/checkpoint is v23, provider COMPLETE but inner `partial` after the 60-request cap. v21 and v22 are the last two fully completed `cycle_complete` monitor runs. Current code restores line-split Notebook serialization, adds the `run_result` wiring regression and multi-model round-robin, and retains `max_requests=80`, but exact-current-HEAD tests and live validation are pending. The next possible push is v25 (7/8), only after the current exact-head suite passes. Remaining acceptance:

## Continuous memory rule

Append every material observation, decision, test, launch, result or blocker immediately to the **root** `RKB_COMMENTS_WORKLOG.md`. Refresh this Handoff whenever current state or next action changes. Read back both files before dependent risky work. The Worklog is chronological evidence; this Handoff is the current state and next action. Persistent memory supports the execution cycle; it must never replace it.


## Current v19 staging state — 2026-12-24T11:26:50.701Z

- The exact v19 staging artifacts are now saved in the established RKB runtime workspace and read back:
  - Notebook `scripts/.tmp_rkb_comments_v19_notebook_20261224.ipynb`: 267,241 bytes, SHA-256 `1eedb3a24f1111020ecf6fb25affaa406fb440ff896bac41afcdf81a2355e0fd`; six-cell JSON; embedded `SOURCE_COMMIT=7fd7cb4ca5c166109a17856ad027dc5e6ce32dcc`; source blob `dea26f59f45e76dcc1daf2b76680dbf2ded8caf6`.
  - Launcher `scripts/.tmp_rkb_comments_v19_launcher_20261224.py`: 33,406 bytes / 784 lines, SHA-256 `472822891701311134c2a7e016ffe431a76c8a5fcbd712c3060764bf90871aa6`; Python AST parse PASS; exactly one `kernels_push`; previous kernel version 18, expected output version 19; source checkpoint v18 exact SHA `47fefc0b55bc22afc6b2a7ca9643e7ba783c96d0ffbabca771a74babe6e42364`; runtime-only `discovery_pages_per_run=1`.
- The readback verifier returned `status=verified` in operation `op_9bc63e9a7fd4d50c8c259d5a`. Its helper was removed with exact hash guard; file_stat confirms absent. The two v19 staging files remain.
- This was staging/validation only: **no Kaggle push, run, inference, VK write, comment/post or PR merge/deploy occurred**. Attempt usage remains 0/8 until the single v19 push is invoked.
- Latest Worklog evidence is saved and read back at blob `ad5dbb3874d89591dc398994c0bef421c209251c` (commit `47b9dd094235789bf86f427e8cc0fc0600a3d1c1`).
- Persistent recurring goal: last read says job `ad40db7c-02d7-4dd9-9ae0-47ba836a5b98` is queued / not_started with no chat ID; it is not an active Kaggle run. The current window remains job `fe2b32d7-a24c-492a-8240-971f02a90626`. Do not create a manual replacement window. Reconcile this queued job and actual launcher/run evidence once before push; if a v19 push exists, inherit it. Otherwise, with kernel v18 COMPLETE and exact checkpoint verified, invoke the staged launcher once as attempt 1/8.

**Immediate next action:** one final exact reconciliation of current Task Launcher delivery plus the existing launcher output root / direct-operation history; then invoke the staged launcher through the established DevCoveer RKB job path exactly once. Save the returned job ID and any launch intent/partial receipt immediately. Let the 10–30+ minute Kaggle run continue across scheduled windows; do not wait synchronously.


## Current v19 runtime state — 2026-12-24T11:28:21.398Z

- The exact v19 launcher job is `job_b2271f2b65ede66854e8428e`, operation `op_f77854e495a1d3f87feda538`, generated run ID `rkb-vk-comments-monitor-26122411272456c2`. It is still running through the established DevCoveer RKB workspace; continue this same job and never start another one.
- First job_wait returned successful v18 checkpoint validation and v19 preflight: same private kernel ID 154177798/slug `zigomaro/rkb-vk-comments-monitor`; prior version 18 / COMPLETE; checkpoint 872,448 bytes, exact SHA `47fefc0b55bc22afc6b2a7ca9643e7ba783c96d0ffbabca771a74babe6e42364`; exact inner source run `rkb-vk-monitor-20261223T233538Z); 209 current guide sources (110 communities/99 profiles); module `7fd7cb4...`; Notebook blob `dea26f...`; clean signed-out OpenCode; no API key or host auth.json.
- The first progress tail ends after `private_secret_dataset_created` for `zigomaro/rkb-vk-comments-secret-26122411272456c2`. No `notebook_pushed` event had yet been observed when recorded in Worklog. The eight-attempt count remains 0/8 until an actual v19 push is confirmed. This is a running pre-push stage, not a terminal Kaggle run.
- Staged Notebook and launcher remain verified with hashes in the latest Worklog entry; the temporary readback helper was deleted and verified absent. No source/PR code or Notebook blob was edited.

**Immediate next action:** use `job_wait` on `job_b2271f2b65ede66854e8428e` to capture its next meaningful output. Count attempt 1/8 only when `notebook_pushed` confirms version 19; then save exact launch intent/version and follow the same job/run to a terminal or partial result in subsequent windows. If it errors before push, preserve the exact failure and reconcile private input-dataset side effects; never blindly repeat a possibly applied push. No VK write/comment/post, no merge/deploy. Lane remains incomplete.


## Latest v19 launch state — 2026-12-24T11:29:05.492Z

- **Attempt 1/8 is confirmed.** Existing RKB launcher job `job_b2271f2b65ede66854e8428e`, operation `op_f77854e495a1d3f87feda538`, generated run ID `rkb-vk-comments-monitor-26122411272456c2` issued `notebook_pushed` at 2026-12-24T11:28:16.850Z and received v19 on the same private kernel `zigomaro/rkb-vk-comments-monitor` (ID 154177798). Do not issue another push.
- Private input datasets are ready and bound: `zigomaro/rkb-vk-comments-secret-26122411272456c2`, `zigomaro/rkb-vk-comments-key-26122411272456c2`, `zigomaro/rkb-vk-comments-state-26122411272456c2`.
- Exact v18 starting checkpoint was verified and passed unchanged: 872,448 bytes, SHA-256 `47fefc0b55bc22afc6b2a7ca9643e7ba783c96d0ffbabca771a74babe6e42364`; inner run `rkb-vk-monitor-20261223T233538Z`; one complete SQLite run row, exact metrics/receipt match, six existing candidates. No empty/reconstructed checkpoint.
- v19 uses current PR module/Notebook identity and only `discovery_pages_per_run=1`; 28 wall-source slots, 10 sample cap, order and UR-025 are unchanged. Preflight roster=209 (110 communities/99 profiles); OpenCode clean signed-out; no API key/host auth; no VK writes.
- Latest returned status after push was `QUEUED` (four consecutive observations at 11:28:17–11:28:32 UTC, empty failure message). DevCoveer job remains running; no terminal Kaggle status or output artifacts have yet been returned. The run is not yet a comparable completed run.
- Worklog append was saved and read back at blob `21ce81efd642676b26421b7532af7c355f8ae49a`, commit `eff21b68f802c195881615acc4379d935ae82208`.

**Next action:** continue the exact DevCoveer job `job_b2271f2b65ede66854e8428e` with bounded progress/terminal readback. Do not retry the push or start another run while v19 is queued/running. At terminal completion, inspect the full launcher receipt, inner metrics, model-ledger reconciliation, audit, Preview, SQLite continuity/hash/metrics match and per-type community/profile queue deltas; preserve partial outputs if quota-limited. No VK write/comment/post, merge or deploy. The lane remains active and incomplete (`goal_done=false`).


## Latest v19 observation — 2026-12-24T11:29:45.160Z

- v19 push remains confirmed as attempt **1/8**: run ID `rkb-vk-comments-monitor-26122411272456c2`, private kernel version 19, same slug and ID 154177798. Do not retry or create another run.
- The same DevCoveer job `job_b2271f2b65ede66854e8428e` remains `running`. Its latest returned kernel-status event is 2026-12-24T11:29:18Z, `QUEUED`, failure message empty. The launcher job has progress and is not timed out.
- No terminal Kaggle status or run outputs have been returned yet. There is no inner complete/partial receipt, metric ledger, Preview, triage audit or v19 SQLite checkpoint to inspect yet; do not treat the run as comparable/complete.
- The latest progress observation is saved in root Worklog blob `0ecb94a97455055ddff97ecbb64fbe36d43243af`, commit `1f33c364f267b730fc1b04dfbc79b97c459869d9`.

**Next action:** continue the same job/run with a bounded read of its output; when terminal, inspect full metrics, per-type backlog deltas, OpenCode grouped/raw reconciliation, audit, Preview, and exact SQLite continuity/metrics match. No duplicate push, no new slug, no VK writes/comments/posts, no merge/deploy. Goal remains active/incomplete (`goal_done=false`).


## Current v19 and visual-audit checkpoint — 2026-12-24T11:32:00Z

- **Active run:** continue only DevCoveer job `job_b2271f2b65ede66854e8428e`, operation `op_f77854e495a1d3f87feda538`, generated run `rkb-vk-comments-monitor-26122411272456c2`. It has already pushed version 19 once to the existing private kernel `zigomaro/rkb-vk-comments-monitor` (ID 154177798). This is attempt **1/8**; do not push again.
- **Latest live observation:** job remains running/active; last returned kernel event is `QUEUED` at 2026-12-24T11:30:44Z with empty failure message. No terminal run receipt or v19 output artifacts are available yet. The exact v18 input checkpoint was verified at 872,448 bytes / SHA-256 `47fefc0b55bc22afc6b2a7ca9643e7ba783c96d0ffbabca771a74babe6e42364`.
- **Tuning:** `discovery_pages_per_run=1` is the sole selected change. The existing monitor/sample caps, order, Notebook/module revision and UR-025 gate remain as staged. No further tuning is justified before the v19 result.
- **Independent v18 audit check:** complete listing of the retained v18 run tree shows JSON/text outputs and launcher artifacts but no original candidate media payload files. The six records in `output/preview-outbox.json` contain attachment metadata only; all six have `visual_review=none` and empty visual anchors/reasons. The six exact candidate IDs and their attachment/copy-history inventory are in the latest root Worklog entry. The current web-reading route could not open the original VK URLs; that does not prove the already-authorized RKB reader cannot retrieve media. Do not infer image/video contents, and do not mark the visual audit complete.
- The previous full text-only audit in RESTORE_CONTEXT §9.33 remains valid but does not close manual/visual acceptance. No confirmed classification error was established by this inspection; shortlist, queue and UR-025 were not changed.
- **Next action:** follow this same v19 job at the next meaningful state change. At terminal completion inspect the full receipt, metrics/model usage ledger, audit, Preview, per-type backlog deltas and SQLite/checkpoint continuity. Resume visual/manual review only through the existing authorized RKB read path if original payloads become available. No duplicate push, VK write, comment/post, merge or deployment.
- Lane remains incomplete: no comparable terminal run yet, five-run balanced-throughput/backlog window absent, two consecutive final clean audited runs absent, and full visual audit/handoff not complete. `goal_done=false`.

## Current v19 terminal failure and source boundary — 2026-12-24T11:53:00Z

- **v19 is terminal ERROR, not an active run.** The one push to `zigomaro/rkb-vk-comments-monitor` version 19 remains post-registration attempt **1/8**. Exact run: `rkb-vk-comments-monitor-26122411272456c2`; DevCoveer job `job_b2271f2b65ede66854e8428e`; operation `op_f77854e495a1d3f87feda538`. Never repeat this push.
- The launcher downloaded `output/vk-monitor.sqlite3` and logs, but final `run-receipt.json`, `preview-outbox.json` and `triage-audit.json` are missing. No complete inner receipt or metrics exist, so v19 is not a comparable run. No VK write/comment/post occurred.
- Exact failure in `output/rkb-vk-comments-monitor.log`: Papermill In [4] failed in `triage_post → run_opencode_post_triage → _run_opencode_json`; the OpenCode session logged `Cancelled a request for input this run cannot answer: Web Search`. This is a configuration defect, not a VK or provider quota error.
- Owner source boundary is now recorded as **UR-030** in `docs/requirements/USER_REQUIREMENTS.md`. VK API supplies primary posts/source data; only the locally mounted/downloaded Kaggle RKB database may supply RKB evidence. Web Search/Web Fetch are not part of this product flow. If local RKB is unavailable, keep the existing `unavailable` result; do not use internet search as a substitute.
- The Notebook now writes `opencode.json` into the existing clean `OPENCODE_CONFIG_DIR` before CLI installation/start with `websearch=false` and the OpenCode V2 `permissions` rule `{action: webfetch, resource: *, effect: deny}`. No new service, mode, scheduler or queue was added. Final V2 config readback: Notebook blob `d85ebd09e2a6706e863933edcab2323f930e7b40`; regression test blob `7fb0d72e5c8109e20343c24a887ec4e62bb668ee`; correcting commits `d13964be45d01fcd968c9e59a97b9a96e5d6da5b` (Notebook) and `c15447461e9e4f4658690b7bad2f34ebeed5be02` (test). These supersede the earlier `policies/tool.use` attempt; the current branch HEAD is `c15447461e9e4f4658690b7bad2f34ebeed5be02` before subsequent memory-only commits.
- The test and Notebook have been remotely read back. Exact-head GitHub Actions/combined status was empty; focused test execution is **NOT RUN**. Do not claim CI or runtime acceptance.
- **Separate remaining RKB integration gap:** `initialize_rkb_search_bridge()` is present in the Notebook, but `RKB_LOCAL_SEARCH` remains `None` and no caller of the initializer was found in the code cells. v19 therefore did not execute local RKB screening. Do not describe the binder as live or compensate with internet search.
- **Next action:** execute the focused regression test and normal branch CI when an available route is established; then continue the supported local RKB reader integration. Only after code/test verification and a valid checkpoint lineage may the next real Kaggle attempt be considered (attempt 2/8). Do not retry v19, fabricate its missing receipt, or mark it comparable. No merge/deploy.

The source boundary and failed-run evidence are also recorded in the root Worklog and the goal's §2 / §6 acceptance contract. Lane remains incomplete: zero post-fix live runs, no five-run balanced-throughput/backlog window, incomplete full visual/manual audit, and no two consecutive final clean audited runs.



## Launcher release reconciliation — 2026-12-24 13:58 Europe/Tallinn

The actual Linux Relay process was read from systemd, not inferred from the Chrome device revision: `chatgpt-launcher.service` is active (PID 197398, zero restarts) and runs from `/home/dev/projects/launcher-auto-resume-main-wt`, branch `chatgpt/serialize-rkb-book-discovery-20261222`, HEAD `00ac50c84e411ec0e47261a78fa3a4803914bee1`. Its live `relay/queue.mjs` and `relay/server.mjs` still use legacy `goal_ref` and the shared prompt builder still injects Hippel-specific instructions. Those two server files, package.json and README have no net diff from `origin/main=71864173c09d8be6475b23636dc460ff846a5c33`; only the extension reasoning-control file and its test differ, with the running branch missing main's newer hydration retry. Git ancestry remains divergent (2 ahead / 3 behind, merge base `c45bee26a7b683846bd3f0c2e4151b3b490dbff9`), so reconcile ancestry under the main-release rule before switching the running service.

PR #149 remains open/mergeable at `2affa9dc596a1cf04835b288040b61fcc2611115`; exact-head Windows acceptance run `51577691112` succeeded with 252/252 tests. It changes Relay server code, tests and docs, not the Windows extension. The Chrome device's `webexception_timeout` is a separate extension-updater issue, not the blocker for this server-only release. PR #148 is separate and currently unmergeable; it must not be blindly bundled with #149.

The existing `rkb-comments` registration remains active with its old `goal_ref`, interval 20 minutes and latest scheduled job `85feb2b1-eba1-4670-b97a-475a1b5b612d`; `chatgpt_task_status` returns `Job not found` after compaction (the independent archived-receipt fix is in PR #148). No goal update or manual window has been issued. After the root release and plugin-tool refresh, migrate this existing goal to a plain-text `goal_prompt`; the setter immediately starts a new window, so do not invoke it before the new schema is actually live.

No Relay restart, goal mutation, Kaggle push, VK write, comment or post occurred during this inspection. The append-only evidence and full tool receipts are in the root `RKB_COMMENTS_WORKLOG.md` entry at 2026-12-24T11:58:00Z.


## Current comments-lane checkpoint — 2026-12-24T12:04:00Z

The latest append-only evidence is in the root [RKB_COMMENTS_WORKLOG.md](../../RKB_COMMENTS_WORKLOG.md), final entry “v19 terminal failure reconciled; exact-head test route restored through PR CI” (current blob 469a8df6e31bcaec88ecaf3e976f18660c2d868b, commit 0d17ce7597c7bf888dcf0ae127399f649baf70b9). This section supersedes the older state below where it conflicts.

- Persistent Task Launcher goal rkb-comments is still enabled/active, lane comments, 20-minute cadence, run_count=7; this window's job is 0ba42fe4-2c0d-4d9b-9092-fbf350499490. The previous job 85feb2b1-eba1-4670-b97a-475a1b5b612d is no longer retrievable (Job not found); do not infer completion or resend it. No goal settings or prompt were changed.
- Existing v19 run rkb-vk-comments-monitor-26122411272456c2, DevCoveer job job_b2271f2b65ede66854e8428e, operation op_f77854e495a1d3f87feda538, is now confirmed terminal ERROR at 2026-12-24T11:40:32.462083Z. Its one private-kernel push (version 19) remains attempt **1/8**. Never repeat it. No complete receipt, Preview or triage audit exists; v19 is not comparable and its partial DB is not a valid new checkpoint.
- Exact source boundary: the Papermill failure was an OpenCode Web Search request during triage_post. The existing Notebook fix uses OpenCode V2 config in the already isolated OPENCODE_CONFIG_DIR: websearch=false and permissions=[{action:"webfetch",resource:"*",effect:"deny"}], written before OpenCode install/start. Regression test test_opencode_runtime_disables_external_web_search_and_fetch asserts these settings and ordering. The local RKB bridge is still intentionally unbound (RKB_LOCAL_SEARCH=None); preserve unavailable and never use web search as fallback.
- Current code blobs on the PR branch: module 1d304210321fcc5f7f9e8645c2b1697356dfe143; Notebook d85ebd09e2a6706e863933edcab2323f930e7b40; test 7fb0d72e5c8109e20343c24a887ec4e62bb668ee; unit workflow b80279714d6398b9ca76d1150ace76d8270eff7c. The workflow runs compileall and the full unittest discover -s tests -v suite on pull requests.
- Current main is 201ba5c602c4b400cbea2d86c3d6652ba1e0172e; the code-bearing PR branch head before this Worklog/Handoff-only checkpoint was e2686f537fcf568e52d666955281ecaada4079da. The three main commits since merge base 0328adca94e0947a089d6993a1c79e01f69dc223 modify only RESTORE_CONTEXT.md; no monitor code exists on main. PR #1 remains open/unmerged and GitHub reports mergeable=false; do not rebase, merge or deploy in this lane.
- Exact-head Actions lookup for e2686f5 returned no pull_request or push runs. The PR branch is not a registered DevCoveer project (rkb-comment -> not_found); do not run its tests in the separate regional-knowledge-base runtime workspace. No test result is currently claimed.
- The exact v18 input checkpoint remains the only known-good lineage: 872,448 bytes, SHA-256 47fefc0b55bc22afc6b2a7ca9643e7ba783c96d0ffbabca771a74babe6e42364, inner run rkb-vk-monitor-20261223T233538Z. Re-attest/reuse through the existing permitted launcher path before the next run; do not reconstruct it from a hash or use v19's partial DB.

**Immediate next action:** finish the normal documentation checkpoint on this PR branch, let its existing pull_request workflow run, and inspect the resulting run against the exact final branch head. Only after the regression/full suite passes and the v18 checkpoint is re-attested may one post-fix full run be considered as attempt **2/8**. No duplicate v19 push, no smoke run, no VK writes/comments/posts, no merge/deploy. Lane remains incomplete (goal_done=false).


## Exact-head CI readback — 2026-12-24T12:06:00Z

This supersedes the earlier expectation that the documentation synchronization would itself produce an Actions run.

- After the Handoff commit, branch head was 49620308657a7fa8e22043e11fbf2a0ebc7d4789. GitHub returned no workflow runs for that SHA under pull_request or push; combined status was empty.
- A subsequent Worklog-only checkpoint commit records the same exact-head result. The current root Worklog blob is 78bc49c5bb9ee699ce9329e837db0652e30f59f5; its entry at 2026-12-24T12:06:00Z explicitly states that no run was produced.
- The configured workflow has pull_request and push-to-main triggers, but no workflow_dispatch trigger; no existing job is available for rerun. No workflow file was changed to manufacture an event.
- The exact regression test and Notebook config remain present on the PR branch, but the test is NOT EXECUTED / NOT PASSED. The rkb-comment repository is not a registered DevCoveer project; do not run it in regional-knowledge-base.
- Next: use the normal PR synchronization/Actions route when it produces a run, inspect that run against its exact head, and only then proceed. Re-attest the v18 checkpoint before any post-fix full run (attempt 2/8). Existing v19 remains terminal ERROR, attempt 1/8; never repeat it.
- Lane remains incomplete; all acceptance criteria not yet proven remain open. No source code change, Kaggle push, VK write, comment/post, merge or deployment occurred in this window.


## Final no-CI boundary — 2026-12-24T12:07:00Z

- Latest root Worklog blob is e327c640c7385ef961e1bfff30641ea152541205. Its 12:07Z append records the final observed PR head 9215cc3c7372738fd4ad11abe32663ee67610e53, which had no pull_request/push workflow run and no combined commit status. PR #1 was open, unmerged and mergeable=false.
- Do not create additional documentation-only commits to try to trigger Actions. The configured unit workflow has no workflow_dispatch trigger, and no existing job is available for rerun. The regression test is present but NOT EXECUTED / NOT PASSED.
- Keep the existing source isolation fix unchanged. The next valid step is to inspect a real normal PR Actions run when one appears; only a passing exact-head suite plus v18 checkpoint re-attestation permits considering post-fix Kaggle attempt 2/8.
- v19 remains terminal ERROR, one push/attempt 1/8; no repeat. No VK write/comment/post, merge or deployment. Lane remains incomplete (goal_done=false).


## Current comments-lane checkpoint — 2026-12-24T12:25:30Z

This entry supersedes earlier live-state statements where they conflict. Append-only evidence: root `RKB_COMMENTS_WORKLOG.md`, entry at 2026-12-24T12:25:30Z (commit `da2c1b836d6900fa7d701cea48e1a4d9ded63942`).

- Persistent goal `rkb-comments/comments` is enabled, 20-minute cadence, `run_count=8`; current window job `9d5a6c22-23f0-452d-941c-58b6b2232739` is started. Its next scheduled launch is `2026-12-24T12:42:10.185Z`. This is a Launcher window, not a Kaggle execution.
- PR #1 remains open/unmerged at `3a8f8c5993be2c2fb5c395676ec2827ad81d8ce7`. Exact-head Actions lookup is empty and combined commit status has no checks. The external-search isolation test exists but is NOT RUN / NOT VERIFIED. Do not create docs-only commits to manufacture a CI event.
- Only one post-registration Kaggle push is evidenced: v19 / run `rkb-vk-comments-monitor-26122411272456c2`, attempt 1/8, terminal ERROR. It has no complete run receipt, Preview or triage audit; its partial SQLite is not a continuation checkpoint. Do not retry it.
- Both direct Kaggle notebook-info and session-status calls are denied with `Permission 'kernels.get' was denied`; current live kernel/session state is NOT VERIFIED. Do not try another endpoint or bypass this denial.
- The previous v18 run's local retained directory contains receipt, Preview and triage audit but not `output/vk-monitor.sqlite3`. The expected historical checkpoint identity is 872,448 bytes, SHA-256 `47fefc0b55bc22afc6b2a7ca9643e7ba783c96d0ffbabca771a74babe6e42364`; metadata in v19 confirms it was the v19 input, but the bytes are not locally available. Never reconstruct from the hash or use the v19 partial DB.
- Current Notebook blob `d85ebd09e2a6706e863933edcab2323f930e7b40` contains OpenCode V2 `websearch=False` and `webfetch` deny; test blob `7fb0d72e5c8109e20343c24a887ec4e62bb668ee` asserts it. This is remote source readback only, not test or runtime acceptance. `RKB_LOCAL_SEARCH=None` remains unbound; preserve the existing `unavailable` behavior and do not use web fallback.
- No local `rkb-comment` checkout exists. The separate `regional-knowledge-base` workspace remains dirty with unrelated tracked changes; do not modify or clean it.

**Next safe action / owner dependency:** restore `kernels.get` permission for the connected Kaggle account, or provide the exact v18 SQLite bytes via the existing approved launcher artifact path (expected 872,448 bytes and SHA-256 above). Then re-attest the live kernel/run and valid v18 checkpoint through the existing path. Only after valid code-test evidence and checkpoint re-attestation may a single full post-fix Kaggle run be considered as attempt 2/8. No smoke run, duplicate push, gate relaxation, VK write, comment/post, merge or deployment. `goal_done=false`.


## Current comments-lane checkpoint — 2026-12-24T13:06:04Z

This entry supersedes the older 12:25Z kernel-permission/checkpoint statements above where they conflict. The append-only evidence and full receipts are in root `RKB_COMMENTS_WORKLOG.md`, entry `v20 post-fix run launched from the exact v18 state Dataset — 2026-12-24T13:06:04Z`; current Worklog blob SHA at readback: `4fd5e0b2f4f2cff82c0b54cdc1afc8e55c64c39c`.

- Persistent goal `rkb-comments/comments` remains active, 20-minute cadence. Current window job `e25c2431-c280-4b81-8448-a6c3422edcd8` was started and must be reported done with `goal_done=false`; lane acceptance is not complete.
- PR #1 remains open/unmerged. v20 used the exact current Notebook blob `d85ebd09e2a6706e863933edcab2323f930e7b40` and embedded module commit `7fd7cb4ca5c166109a17856ad027dc5e6ce32dcc`. The current Notebook's three embedded module strings match their corresponding source files exactly.
- The focused post-fix test ran in the existing RKB Python environment: job `job_ae32ad3b08ba997f9626073d`, 3/3 passed. It covers compilation of all Notebook code cells, fail-closed RKB reader unavailable behavior, and OpenCode V2 web isolation config. Full repository suite and CI remain NOT RUN; live OpenCode isolation remains pending v20 output.
- The exact v18 checkpoint bytes are now **verified**, not merely inferred from old metadata: existing private Dataset `zigomaro/rkb-vk-comments-state-26122411272456c2` is ready; read-only SDK download returned `vk-monitor.sqlite3`, 872,448 bytes, SHA-256 `47fefc0b55bc22afc6b2a7ca9643e7ba783c96d0ffbabca771a74babe6e42364`; one expected complete v18 run row exists and `runs.metrics_json` exactly equals its retained receipt; Preview candidate_count=6. Never use partial v19 SQLite.
- The previous v18 helper's `current version=0 / expected 18` failure was a bad local output lookup guard. It did not mean checkpoint bytes were missing. The direct ChatGPT Kaggle connector's `kernels.get` denial is only that connector's boundary; the existing RKB DevCoveer official-SDK path was successfully used for exact checkpoint readback and v20 push. Do not retry the denied connector and do not request owner permission restoration.
- Official SDK preflight verified existing kernel `zigomaro/rkb-vk-comments-monitor`, ID 154177798, latest version 19; previous run v19 was terminal `ERROR`. The active VK source registry was read-only loaded: 209 configured sources, 110 communities and 99 personal profiles.
- **Actual post-fix push attempt 2/8** is now running: DevCoveer job `job_d56e7973f56275502349488d`, operation `op_c56e2d5a95eae04f31d8981d`; Kaggle run `rkb-vk-comments-monitor-2612241305012721`, private kernel v20. Inputs are the new run-scoped secret/key datasets and the exact existing v18 state Dataset; no new state Dataset or kernel slug was created.
- Last observed v20 provider status is `QUEUED` at 2026-12-24T13:06:04.608657Z; DevCoveer job is still active. Terminal Kaggle status and inner monitor status are not yet known. All monitor/crawler metrics, OpenCode model usage ledger, audit, Preview, SQLite readback and reconciliation are PENDING / NOT YET OBSERVED, not zero.
- `RKB_LOCAL_SEARCH=None` remains intentionally unbound because the consumer lacks the supported run-attested native PG restore-owner binding; preserve `unavailable`. Do not fabricate controller claims or add Web Search/Web Fetch fallback. PostgreSQL corpus pin `zigomaro/rkb-pg-checkpoints@1164` is known, but a separate consumer restore/reader acceptance is not done.
- No VK comment/post/write, merge, deployment, or second simultaneous run was executed.

**Next action:** continue observing only job `job_d56e7973f56275502349488d` / Kaggle run `rkb-vk-comments-monitor-2612241305012721`. On terminal state, read the launcher receipt, provider log/status history, monitor run receipt, Preview, triage audit, model inventory and SQLite. Reconcile all required counters (including zeros), queue/outbox/claim state and exact `runs.metrics_json` equality; record any failure and next bounded action before another push. Do not push while this run is active/unknown. Keep `goal_done=false`.


## v20 queue state at window close — 2026-12-24T13:08:31Z

Latest observation supersedes the earlier 13:06Z poll timestamp: Kaggle v20 for run rkb-vk-comments-monitor-2612241305012721 remains QUEUED, last sample 2026-12-24T13:08:31.528750Z, failure message empty; DevCoveer job job_d56e7973f56275502349488d remains active. No terminal run receipt or monitor/crawler metrics are available yet. Continue the same job; no retry or next push until it is terminal and all artifacts are inspected. Keep goal_done=false.


## Current comments-lane state — 2026-12-24T13:28:25Z (supersedes earlier v20-queued notes)

- PR #1 is open/unmerged at exact HEAD 401a3dee5102a075b782e04a357fb9004e3cb388; source/test commit 401a3dee5102a075b782e04a357fb9004e3cb388. Notebook blob d318bc891c1587e4c6106bb8ac5a2a1f1bf9bc17; test blob ab0104ad24f7dd2b5b8b61d857f88c127add06cb. The source now has provider/tool hard-deny policies for OpenCode web search and fetch in addition to the prior websearch:false and Web Fetch deny permission.
- Exact-head PR Actions lookup returned no workflow run and no commit status. New regression test and full 29-test suite are NOT RUN / NOT PASSED; unit workflow has no manual dispatch trigger.
- Existing v20 operation op_c56e2d5a95eae04f31d8981d / job job_d56e7973f56275502349488d, Kaggle run rkb-vk-comments-monitor-2612241305012721, kernel version 20, is terminal provider ERROR (2026-12-24T13:14:23.105455Z). It used old Notebook blob d85ebd09e2a6706e863933edcab2323f930e7b40, so it is not a post-fix live run. Papermill failed with ValueError: OpenCode regional_relevance is invalid; required run receipt, Preview and triage audit are missing. Monitor/crawler metrics are unavailable, not zero. The available OpenCode log has one free-quota rejection and five CLI run invocations; no Web Search event is recorded, but no isolation acceptance can be claimed.
- The exact v18 input Dataset remains verified: zigomaro/rkb-vk-comments-state-26122411272456c2, 872,448 bytes, SHA-256 47fefc0b55bc22afc6b2a7ca9643e7ba783c96d0ffbabca771a74babe6e42364; six-candidate Preview and run-receipt metrics match. Never use v19 or v20 partial SQLite as checkpoint.
- Post-registration Kaggle attempts: v19 = 1/8 (terminal ERROR); v20 = 2/8 (terminal ERROR). No further push now. Next eligible v21 / 3/8 requires passing exact-head regression/full suite, fresh v18 checkpoint re-attestation, and one-run reconciliation first.
- Local RKB reader remains unavailable/unbound; do not use Web Search/Web Fetch fallback. No VK write/comment/post; no merge/deployment. Goal remains active, goal_done=false.

**Next action:** execute the current PR regression/full suite through an allowed exact-branch route (or inspect normal PR Actions when available), then fix the separate regional_relevance model-output validation failure from saved evidence. Only after tests pass and v18 is re-attested may v21 be considered. Do not repeat v20 or create another run now.


## Current comments-lane state — 2026-12-24T14:02:55Z (supersedes prior v20 no-push/next-step notes)

- PR #1 remains open and unmerged. Code/test commit: `9901705263de1bac0296a393bec8d479a9cb593d`; Notebook blob `f9d57ce2126e0fbf7cda44038c50eec090682a7b`; test blob `c35088db281ae53f59fb853401f7e208769a9ed9`.
- The v20 malformed `regional_relevance` failure is now handled fail-closed through `TriageUnavailable("opencode_invalid_output")`; a dedicated regression test verifies the post remains unscanned and the same inference is not retried. Exact-head `test_notebook_wiring.py`: **30/30 passed** (operation `op_9a087447f3219ce269380e54`). GitHub Actions/full repository suite were not run; live source isolation still requires the real post-fix Notebook run.
- v20 (attempt 2/8) is terminal ERROR and incomplete; required receipt/Preview/audit absent, its monitor/crawler metrics unavailable (not zero), never use its partial SQLite. Its OpenCode log contains one provider free-limit error but no applicable v20 retryAfterMs; do not repeat a rejected same-model inference.
- The exact v18 state Dataset was re-attested by official SDK: `zigomaro/rkb-vk-comments-state-26122411272456c2`, 872,448 bytes, SHA-256 `47fefc0b55bc22afc6b2a7ca9643e7ba783c96d0ffbabca771a74babe6e42364`, complete run row and receipt metrics match, Preview=6, candidate queue pending=26.
- **v21 / attempt 3/8 is now pushed once**: run `rkb-vk-comments-monitor-2612241401c76239`, kernel `154177798`, version 21, Notebook blob `f9d57ce2126e0fbf7cda44038c50eec090682a7b`; job `job_d0a68c205fdf537a39ca3301`, operation `op_231ece3d36c7448857f9c261`. The launcher confirmed version 20 was terminal ERROR, current read-only roster 209 (110 communities, 99 profiles), and exact v18 checkpoint SHA/size. It reused the v18 state Dataset (no new state Dataset).
- Latest Kaggle status is QUEUED at 2026-12-24T14:02:55.651154Z with no failure message; DevCoveer job remains running. Terminal status/inner metrics/mandatory run receipt, Preview, audit and SQLite are not yet available; all v21 flow metrics are PENDING / NOT OBSERVED, not zero.
- Do not launch another run while this exact job/version is active or unknown. Do not repeat v19/v20. Keep UR-025 unchanged; no VK writes/comments/posts, no merge/deploy. goal_done=false.

**Next action:** continue the same job `job_d0a68c205fdf537a39ca3301`. On terminal state, inspect all required artifacts and reconcile the raw model ledger, metrics, queue/outbox, and SQLite receipt equality; preserve incomplete/failed elements for a later eligible run. The goal remains active.


## Current comments-lane state — 2026-12-24T14:09:05Z (supersedes earlier v21 queued note)

- User's current prompt text names v19 as the last push, but the canonical receipts and live launcher reconcile later work: v19 attempt 1/8 ERROR, v20 attempt 2/8 ERROR, and v21 attempt **3/8** is the current run. Do not launch a duplicate.
- The one existing v21 operation/job is `op_231ece3d36c7448857f9c261` / `job_d0a68c205fdf537a39ca3301`; exact run `rkb-vk-comments-monitor-2612241401c76239`, kernel v21, ID 154177798, Notebook blob `f9d57ce2126e0fbf7cda44038c50eec090682a7b`. Last provider sample is **RUNNING** at 2026-12-24T14:09:00.284092Z; DevCoveer unit remains active. No terminal output artifacts or run metrics are available yet. All v21 monitor/crawler/model/queue metrics are PENDING / NOT OBSERVED, not zero.
- The run reuses exact v18 checkpoint Dataset `zigomaro/rkb-vk-comments-state-26122411272456c2`, 872,448 bytes / SHA-256 `47fefc0b55bc22afc6b2a7ca9643e7ba783c96d0ffbabca771a74babe6e42364`, with source receipt and SQLite metrics equality verified; Preview=6 and queue_pending=26 at preflight. It did not create a replacement checkpoint. Current roster at preflight: 209 total (110 communities, 99 profiles).
- Patched OpenCode runtime hard-denies Web Search and Web Fetch in config before CLI start; exact-head focused wiring suite recorded 30/30 PASS (operation `op_9a087447f3219ce269380e54`). Full CI/full repository suite remain not run; a real v21 receipt/log is still required for live source-isolation acceptance. Local RKB reader remains unavailable/unbound; no fallback to web.
- **Continuation:** observe this exact job only. At terminal state read all mandatory receipts/audit/Preview/model ledger/SQLite, reconcile every metric and DB `runs.metrics_json`, and confirm no VK writes. Do not start another push while v21 is active/unknown. No VK write/comment/post, merge or deployment. `goal_done=false`.


## v21 terminal reconciliation — 2026-12-24 (2026-12-24T15:19:22.271Z)

**Current provider state:** Kaggle private kernel `zigomaro/rkb-vk-comments-monitor` / ID `154177798`, exact version **v21**, provider status **COMPLETE**. Inner monitor run `rkb-vk-monitor-20261224T140617Z` is `complete` / `cycle_complete`. DevCoveer operation `op_231ece3d36c7448857f9c261` and job `job_d0a68c205fdf537a39ca3301` projected `result_missing/interrupted`; this was reconciled (no retry/push) against the exact kernel version using the official Kaggle SDK. The saved launcher receipt is a reconciled receipt and records that the original launcher receipt was missing; provider status and all required Kaggle outputs were recovered.

**Checkpoint:** previous verified v18 input Dataset `zigomaro/rkb-vk-comments-state-26122411272456c2` (872,448 bytes, SHA-256 `47fefc0b55bc22afc6b2a7ca9643e7ba783c96d0ffbabca771a74babe6e42364`). New v21 SQLite output: `artifacts/codex/kaggle/rkb-comment/rkb-vk-comments-monitor-2612241401c76239/output/vk-monitor.sqlite3`, 1,015,808 bytes, SHA-256 `55a70728e4d9d6894742ba6e46d3a3753fd76dd3f3efd6db8c731f11a2f34713`. Required artifacts present; output manifest v21 has no missing files. Run receipt has 140 metrics and `runs.metrics_json` exactly matches it.

**v21 owner-relevant result:** read-only guide registry 209 (110 communities / 99 profiles); monitor roster communities 112→112, profiles 99→98. Monitor selected/scanned/blocked: communities 14/14/0, profiles 14/13/1. Wall: 27 pages, 2,449 items, 11 skipped, 27 new posts. Prefilter 26 pass / 1 reject; OpenCode 26 attempted / 26 assessed / 0 errors; keep 10 / maybe 5 / exclude 11; high-confidence gate 9 pass / 1 reject. Nine candidates are in preview and queue, every preview ID is in `candidate_queue` with `claimed` status. **9/9 preview items pass all UR-025 predicates and are non-intrusive.** The tenth model keep (post 1416) was rejected because media remained unverified. Full 51-row persistent queue has not yet been exhaustively audited for UR-025.

Crawler communities: root pages 1/1/0 attempted/scanned/blocked; samples 3/3/0 and 15 posts; source triage 3/3/0, 2 exclude / 1 review; registry total 112, pending 102→99. Crawler profiles: root pages 0/0/0; samples 7/5/2, 25 posts; source triage 5/5/0, 1 exclude / 4 review; 20 profiles discovered into crawler registry; total 303→323, pending 279→292. Unique sources discovered 20; source sample rows 8, posts 40. Profile backlog growth +13 is an observed gap; no one-run cap tuning.

**Safety and quality:** 49 VK read requests; comments/posts sent false; VK writes 0. OpenCode physical ledger 36 = 34 successes + 2 quota rejections (Big-Pickle source 439338 and MiMo visual post 1416); no same model/inference pair was repeated. Free-model inventory API returned 403/unavailable; raw per-request ledger is authoritative. RKB local reader unavailable, RKB search requests 0. Live runtime isolation passes: actual config has Web Search disabled and Web Fetch denied at provider/tool policy level; OpenCode log 766,511 bytes has zero Web Search/Web Fetch references.

The current PR #1 snapshot also passed the full copied-repository test suite: **99/99**, 0 failures/errors/skips; job `job_20d5d3e1e0a29cf21822758d`, operation `op_18e13914c0a34968f463c7a2`, result file `artifacts/codex/rkb-comment-pr1-d347300/test-result.json`. Regression coverage asserts websearch=false, global webfetch deny, provider/tool denials, and fail-closed invalid `regional_relevance`.

**Next:** continue from the v21 SQLite checkpoint; reconcile the shared, already-edited untracked v22 builder before any next push (do not duplicate or overwrite it). Keep the persistent goal active. Remaining acceptance includes five comparable real runs, two consecutive clean post-tuning audits, non-growing community/profile crawler backlogs over five runs, exhaustive UR-025 validation of all persistent queue rows, and full final acceptance. PR #1 remains open/unmerged; no deployment. `goal_done=false`.


## v22 terminal reconciliation — 2026-12-24T15:46:56Z

**Current real run:** Kaggle private kernel `zigomaro/rkb-vk-comments-monitor` / ID `154177798`, version **22**, attempt **4/8**, provider **COMPLETE**. Run `rkb-vk-comments-monitor-261224151700afc0`; inner monitor `rkb-vk-monitor-20261224T152009Z`, `complete/cycle_complete`. Original launcher job `job_42b62aaa6f1fdfe6e418b80d` ended host-side `interrupted`; exact SDK status/output recovery and reconciliation succeeded without retry: `job_99dd06a55e7d92e41f8606b8`, then `job_2e2aeced1844376226e399b9` / `op_c0d904e0592e5c1124292ee5`. No uncertain operation remains.

**Code and run identity:** v22 used module commit `4318ca767e2069f82ffb47535545ced684373601`, Notebook blob `1377018e8ff0ef413372b3c3becec2b8fc4d91c5`. Input checkpoint Dataset `zigomaro/rkb-vk-comments-state-261224151700afc0` is the v21 SQLite, 1,015,808 bytes / SHA-256 `55a70728e4d9d6894742ba6e46d3a3753fd76dd3f3efd6db8c731f11a2f34713`. Output SQLite is 1,126,400 bytes / SHA-256 `91f9f2b56bbe981cc7bbf34aa861f0859a50afd58484a948650526dd23708da5`; 11/11 output manifest entries match; 141 metrics; SQLite `runs.metrics_json` exactly equals `run-receipt.json`. Reconciled launcher receipt SHA: `f1c872c8c6f89a940f9088da5d954ec2e6bacdd8a319ed28c3d9f65916178afa`; integrity audit SHA: `96e71db8d7383e006b0d7d55798aa0d86789d1ebdb8b82566b1e1a563f13bb41`. Full paths are in the root worklog and RESTORE_CONTEXT §9.38.

**v22 progress:** guide registry 209 (110 communities/99 profiles); permanent monitor 112 communities/98 profiles. Monitor selected/scanned/blocked 14/14/0 per type; 28 wall pages, 2,390 wall items, 21 skipped, 28 new posts; prefilter 27/1; OpenCode post triage 27/27/0 errors; keep/maybe/exclude 3/7/17; gate 3 pass/0 reject; Preview 3. Crawler discovery: 24 unique new profile IDs; communities pending 99→96 (−3), profiles 292→309 (+17); community root/sample/triage 1/3/3, profile 0/7/7; sample posts 15 communities +35 profiles; source triage errors 0; includes 0, reviewed 2, excluded 8. Separate wall/sample counters are preserved.

**Shortlist and safety:** 3 Preview items exactly match the claimed queue rows and pass UR-025. Full SQLite queue has 54 rows: 34 active (12 pending +22 claimed), all 34 pass UR-025; 20 old rows are archived as `abstained` with request key `system:ur025-legacy-reconcile:v1`. Active failures 0; ID pairs unique. Do not say 54/54 active candidates pass. Model ledger 39 physical requests =37 success +2 quota rejections (Big-Pickle source, MiMo optional vision); DeepSeek succeeded 37 times (27 post,10 source); quota `retry_after_ms=null`, no same pair repeated. Actual runtime has Web Search off and Web Fetch denied at global + provider/tool policy level; OpenCode log 843,866 bytes and monitor log 40,099 bytes show zero websearch/webfetch references. Local RKB reader remains unavailable; RKB requests 0, no web fallback. VK reads 49; VK writes/comments/posts/replies 0.

**PR branch update after v22:** latest PR #1 HEAD is `228c8e38f618e1187bb3d0224513407e693c13d2` (open/unmerged). Its parent `9f4d632f814e15a3ec8367ad0d8ca9c878bb46d5` increases the existing bounded crawler source sample/decision cap from 10 to 20; HEAD updates exact Notebook wiring tests. This is the current proposed tuning, not v22 runtime behavior. The prior 99/99 suite is for commit `4318ca7`; no workflow/status evidence exists for HEAD `228c8e3`. Preserve these changes and test the exact latest HEAD before v23. No merge/deploy.

**Acceptance status:** v21 and v22 are 2/5 fully reconciled post-fix runs. Profile pending backlog grew +13 then +17; community backlog fell −3 in each. Two final clean audited runs without confirmed unresolved FP/FN are not yet established. One v22 candidate remains `social_fit=sensitive` for careful review. The strict physical queue has 20 archived abstain rows; active queue is clean. Goal remains active, `goal_done=false`.

**Next:** run the complete unit suite on current PR HEAD including cap-20 regression assertions; verify exact code/test revision and keep the v22 checkpoint. Then one v23 from that state, with no quota replays, no relaxed UR-025 and zero VK writes.


## Current comments-lane handoff — v23 partial checkpoint (2026-12-24T16:09Z)

This section supersedes earlier queued/next-v23 notes above. The canonical detailed record is the root `RKB_COMMENTS_WORKLOG.md` v23 terminal reconciliation.

- **Latest provider state:** existing private kernel `zigomaro/rkb-vk-comments-monitor`, ID `154177798`, version **23**, push attempt **5/8**. Provider **COMPLETE**; inner run `rkb-vk-monitor-20261224T155747Z` is **partial** with `stop_reason=vk_request_budget_exhausted`, `stop_stage=monitor_wall_triage`. Launcher operation/job `op_c2c301b26da072802865ad8e` / `job_06f6a501d974bc2c3547e2e7` is terminal. Do not count v23 as a complete comparable run. Completed audited run count remains **2/5** (v21 and v22).
- **v23 state checkpoint:** input v22 Dataset `zigomaro/rkb-vk-comments-state-261224155214ffe0`, 1,126,400 bytes / SHA-256 `91f9f2b56bbe981cc7bbf34aa861f0859a50afd58484a948650526dd23708da5`. Output SQLite `artifacts/codex/kaggle/rkb-comment/rkb-vk-comments-monitor-261224155214ffe0/output/vk-monitor.sqlite3`, 1,200,128 bytes / SHA-256 `5c2d78bf78bac078b4419fd664f70cced93f778499884e4fbc79e048ad296bcc`. It is resumable source state, but no v24 input Dataset has yet been created/read back. Re-attest exact bytes/SHA through the existing official Kaggle SDK/launcher before v24.
- **Mandatory output verification:** 11/11 downloaded files match `v23-output-manifest-verified.json`; no required file is missing. Run receipt has 142 metrics and SQLite `runs.metrics_json` exactly equals that receipt. The manifest stub `output-manifest.json` is not authoritative. Receipt SHA `ece2599362579c05f04674e4b72ef9778a962f32fa76dd875fb50dfd4eb67849`; audit SHA `73a9f1c54e774396785e9afa8d4888199748e157bae6665b216c28a366c6f4f6`; Preview SHA `beac31ca33af1ab676368e1ea516a49481fcacdac42f6a426d528effab230fbf`; SQLite hash above. Full directory: `artifacts/codex/kaggle/rkb-comment/rkb-vk-comments-monitor-261224155214ffe0/`.
- **Quality/safety:** Preview is **3/3** unique `owner_id + post_id` candidates and every row passes all UR-025 predicates; audit keep/maybe/exclude = **3/3/13**; source triage = **15 assessed / 0 errors** (communities 7, profiles 8). The full read-only SQLite queue audit is available in `v23-audit-summary.json`: 57 physical rows = 12 pending + 25 claimed + 20 legacy abstained; all 37 active rows have 0 UR-025 failures. The 20 abstained legacy rows are not active candidates. Preview candidate IDs are `vk:-231606395:373`, `vk:896241201:47`, `vk:225151:712`; all 3 match this run's active claim and all three pass UR-025. OpenCode physical usage is **34 successes / 0 quota rejects / 0 errors**. Actual config has `websearch=false` and global/provider/tool Web Fetch/Web Search denials; 680,512-byte OpenCode log has no Web Search/Web Fetch/quota-limit markers. Local RKB reader unavailable; RKB searches 0; no web fallback. VK reads **60**, rate limit false, writes/comments/posts/replies **0**.
- **Crawler/monitor gap:** registry 209 (110 communities/99 profiles); monitor selected14 communities +14 profiles, scanned10 +9; wall19 pages/1,596 items/19 new posts; crawler discovered25 IDs, community samples7/7 and profiles13/8 (5 blocked), sample posts67. Community pending96→89 (−7); profile pending309→321 (+12). This confirms remaining profile-backlog growth. v23 is a real partial result, not a successful full cycle.
- **Current PR/test state:** PR #1 remains open/unmerged. Latest HEAD `7ca0734b9bb52129d4d7b56ae05428dc39e41674`; current Notebook blob `a74db64a37caee72f2ea8a20ca3447b897260718`, current reader budget `max_requests=80`. Unit test on an isolated copy refreshed from current HEAD: **99/99 PASS**, job `job_bfebcd580ff4ff2d87ba7536`, operation `op_f6bf3a09bfa4d6d9bebb5187`. This is not live Kaggle acceptance: v23 used earlier blob `267f003f2006d4dcf5dcbee0fccf998742e8d5a3` and budget60. Cap80 must be validated on the next real run.
- **Next action:** resume the existing v24 preparation/inspection work only; don't duplicate it. Before any single v24 push, confirm latest kernel version23 and reconcile operations; create/read back one input Dataset from the exact v23 output SQLite (1,200,128 bytes/SHA above); verify current PR HEAD and the max_requests80 assertion; preserve v23 partial-run cursors, queues and candidate state. Do not use ChatGPT Kaggle connector, create another kernel/launcher, or exceed attempt6/8. No merge/deploy. `goal_done=false`.
