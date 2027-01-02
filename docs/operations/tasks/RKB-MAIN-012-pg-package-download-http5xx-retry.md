## CURRENT VERIFY READBACK — 2027-01-01T22:03Z — Main /62 first-attempt PG package success; retry branch not exercised

**Window / ownership.** Recurring goal window/job `10a9fc8f-5715-4de0-9270-dc48e7401c10`; PG Steward-only role claim Slack `1798840929.760189`; task claim `RKB-MAIN-012 / VERIFY` Slack `1798840981.091939`. Direct read-only verification in the recurring window; no child Launcher was created. Global Driver/Main caller scope remained with the separate holder recorded in the active Slack root. The active root already contained an earlier PG Steward readback of this exact /62 artifact at Slack `1798838599.791759`; this entry makes that observed result durable in the task packet and records this window's direct file read, not a second runtime event.

**Exact existing same-run evidence.** Main kernel `154177798`, terminal COMPLETE /62; inner run `rkb-vk-monitor-20270101T201045Z`. The already-fetched allowlisted log was read from `.devcoveer/runtime-tmp/rkb-main010-v62-output-20270101/rkb-vk-comments-monitor.log`: 47 lines, 29,476 bytes, EOF reached, `changed_during_read=false`; SHA-256 `bd796e87654fad3afafc19c5f91c513a76b53ac24894ab30439badcd0174693a`. Run receipt fingerprint: 29,505 bytes / SHA-256 `5afa4c0e8d492c29b8ea5c2e45e6c9042f9678c0f915983a64b59a2adcaa7e91`.

**Observed package and PG sequence.**
- Existing Dataset `zigomaro/rkb-pg-checkpoints` attached.
- `pg17_package_download_begin`: 85 pinned packages.
- `pg17_packages_downloaded`: 85/85 packages, 93,187,570 bytes, 11.193 seconds, `reused=0`; completed on the natural first attempt.
- No package-retry event appears in the complete log; the required natural HTTP 5xx → same-GET retry sequence is therefore **not observed** in /62.
- PostgreSQL 17.11 started with `default_transaction_read_only=true`, TCP disabled. `rkb_read_only_sql_pass` exited 0 with 83 catalogue rows; `postgres_started=true`; database mutations=0 and Dataset mutations=0.

**Disposition.** Keep `RKB-MAIN-012=VERIFY`. /62 independently demonstrates normal Dataset attachment, PG17 startup and read-only SQL, but it does not exercise the bounded 5xx retry. Do not manufacture an outage, send another package request, rerun unchanged Notebook bytes, or repeat /62. The next discriminator is a future already-justified ordinary Main run whose natural pinned-package GET encounters a transient HTTP 5xx, then shows the same-GET retry and successful PG17/read-only SQL in that same run. No retry-policy or source change is implied by this readback.

**Window accounting.** Source/Notebook/test changes=0; tests=0; Kaggle push/run/cancel=0; provider/Live/controller/credential/secret actions=0; SQLite reads=0; SQL/DB/Dataset mutations=0; VK actions=0. Existing PG-001 v23 and Main-009 /46 acceptance remain valid for their respective Dataset/shared-CLI outcomes; the bounded candidate-fusion limitation remains truthfully `result_incomplete=true / bounded_candidate_fusion_unverified` and is not changed here.

---

# RKB-MAIN-012 — Recover transient PostgreSQL package-download HTTP failures

**Task ID:** RKB-MAIN-012  
**Problem Key:** main.dataset-postgres.package-download-transient-http-retry  
**Task type:** NOTEBOOK_CODE / P0  
**Status:** VERIFY — bounded retry implementation is integrated and focused tests passed; Main /55 proves PG17/read-only SQL but contains no natural HTTP 5xx retry event, so runtime acceptance remains incomplete.  
**Role sponsor:** PG Steward (package-download and Dataset/PostgreSQL contract); Global Driver owns canonical Main Notebook integration and the Main kernel push/run/readback.  
**Canonical repository:** onedayonemasterpiece/rkb-comment, default branch main.  
**Target:** notebooks/main/rkb-vk-comments-monitor.ipynb, cell 3 (Dataset-direct PostgreSQL bootstrap); Main kernel 154177798; attached Dataset zigomaro/rkb-pg-checkpoints.

## Outcome

A transient HTTP 5xx from one pinned PostgreSQL runtime package must not terminate the Main monitor before PostgreSQL starts, when the same package GET can succeed on a short bounded retry. Keep the existing Dataset-direct PG17 startup, pinned package inventory, hash/size verification, six-way package download and read-only SQL contract. Do not convert a persistent package failure into success or hide it.

## Observed failure and root cause

Main kernel 154177798, exact version /54, official Kaggle CLI readback:

- Push accepted the exact canonical Main Notebook SHA-256 3cb5f22e8fa6284ddd967640b0ec54883c8d2eb61141362f2a68ecf9fb724f0b; version /54 reached terminal KernelWorkerStatus.ERROR.
- Only the allowlisted log was present in the output directory: rkb-vk-comments-monitor.log, 12,863 bytes, SHA-256 0532f576ed00e24737676d5257fccfe07389c89d096cd2a81ad9f3df558bac18. run-receipt.json, triage-audit.json and checkpoint-integrity.json were absent. SQLite was not fetched or read.
- The exact log records Dataset zigomaro/rkb-pg-checkpoints attached (9,587,179,520-byte PG blob), pg17_package_download_begin with 85 pinned packages, then pg_direct_open_error: HTTP Error 504: Gateway Time-out, error_type=HTTPError, stage failed. PG_DIRECT_OPEN_RESULT records postgres_started=false, apt_install_performed=false, database_mutations=0, dataset_mutations=0, elapsed 58.148s. Papermill failed in In [3]; monitor/crawler execution did not start.
- Canonical Main Notebook blob at main: c3e8f54598436a9417abe770dac7c28f97682e4. Its existing download_one() calls urllib.request.urlopen(request, timeout=60) once. The existing ThreadPoolExecutor(max_workers=6) / pool.map propagates one package's HTTPError and aborts the PG bootstrap. Package hash/size validation only runs after a successful response; it does not handle HTTP 504.

**Who notices/how often:** the owner/monitor operator sees a scheduled Main run fail before any crawl whenever a pinned-package endpoint returns a transient gateway error; one exact production occurrence is observed in /54.  
**Concrete failure:** one HTTP 504 during a pinned PG17 package GET prevents PostgreSQL startup and the whole monitor run.  
**Root component:** the existing single-attempt download_one() in Main Notebook cell 3.  
**Existing mechanism checked:** urllib's urlopen and the existing post-download SHA/size check do not retry an HTTP 5xx; the current six-worker pool propagates the exception. No second installer, local PG service or fallback is needed.

## Smallest implementation

- In the existing download_one(), retry only HTTP 5xx responses for the same pinned package URL, at most two retries after the initial request (three total attempts), with a short bounded backoff (1s then 2s).
- Preserve the existing request headers, 60-second timeout, response HTTPS/status checks, temporary-file creation, exact expected byte count and SHA-256 validation, atomic rename, package source pins and six-worker pool.
- Do not retry 4xx, local file/permission errors, response validation failures, or byte/hash mismatches. Do not change the pinned package set or the PG bootstrap semantics.
- When the last 5xx fails, raise a bounded error identifying the pinned package name and final HTTP status, preserving the original exception as cause. No URL, response body, token or secret is written.
- Use only Python standard library. No new config, flags, state, mode, queue, worker, dependency, controller, transport, or alternative PostgreSQL path.

## Distinguishing tests

Add tests/test_rkb_main_pg_package_download_retry.py with an offline test of the actual Notebook download_one() implementation (extract the function from the pinned JSON Notebook cell or otherwise bind the exact production function; do not copy a divergent reimplementation).

1. **Transient recovery:** first urlopen raises HTTP 504, second returns a fake HTTPS response with the exact fixture bytes; assert two calls, successful package result, exact persisted bytes/size/SHA, and bounded sleep.
2. **Persistent 5xx:** all three urlopen attempts return HTTP 504; assert exactly three calls, bounded failure names the package and HTTP status, and no final package file is accepted.
3. **Non-transient 4xx:** HTTP 404 returns immediately with exactly one call and no sleep.

No real network request, Kaggle call, Dataset download, PostgreSQL/BGE startup or database access in the tests.

## Acceptance

- Only the existing Main Notebook PG bootstrap cell and the single focused test file are changed; no new runtime mechanism beyond the bounded same-GET retry.
- The distinguishing tests pass on the exact candidate bytes; Notebook JSON parses; existing relevant PG startup/Notebook focused checks pass.
- Report source/test SHA-256, exact changed paths and net lines, and the complete devserver-simplicity self-check below.
- Merge the independently tested slice into canonical main under the repository's direct-main policy; retain exact commit/blob pins.
- Global Driver integrates the merged Main Notebook in the existing Main writer lane, makes one official authorized Kaggle push/run of the genuinely changed Notebook after the same-kernel /54 operation is terminal, and reads back that exact run to terminal. Verify the log shows transient retry → PG17 started → read-only SQL pass before monitor execution. Continue the permitted same-run receipt/audit/checkpoint/log readback; never fetch SQLite. No numeric Kaggle version metadata gate.
- Runtime success is not claimed from mock tests or a push receipt. A terminal Main run with failed PG startup remains a failure.

## Scope and safety

No provider/controller reservation or send; no credential/secret retrieval; no SQL, PostgreSQL, DB or Dataset write; no VK reads/writes; no SQLite read/bypass; no new PG runtime, Dataset copy, package upgrade, pipx/venv/overlay, second CLI, service, bridge, queue, retry worker or fallback backend. Preserve the last byte/SHA-verified checkpoint and all dirty/untracked handoffs/workspaces. Do not cancel or duplicate the already-terminal /54 operation.

## Devserver-simplicity self-check

| added element | concrete failure it handles (observed) | existing mechanism checked and why it is not enough | kept / deleted |
|---|---|---|---|
| Up to two retries for the same pinned GET after HTTP 5xx | Main /54's exact package download raised HTTP 504 before PG started | urllib.request.urlopen makes the one observed request; the existing size/SHA validation only runs after a response and cannot recover a transient HTTP error | Keep only this bounded same-GET retry; no retry on 4xx or validation errors |
| Package/status context on exhausted 5xx | /54 log has the status and call location but does not identify which pinned package failed | Existing pool traceback is otherwise generic; include only package name and HTTP status, not URL/body | Keep bounded non-secret context; no new audit table or log protocol |

**Budget:** production change at most +12 net lines in the existing Notebook cell; one test file at most +100 added lines.  
**Deliberately not added:** new state/flags, configurable retries, exponential/unbounded loops, new dependencies, new queues/workers, a second downloader/installer, new PG runtime, direct provider/controller calls, or any DB/Dataset write.  
**Deleted:** no existing safety/hash/size checks or package pins; remove no unrelated code.  
**Live visibility:** only the existing Main run's natural log and normal receipt/output path show package recovery and subsequent PG/monitor stages. A merged commit or green offline test is not runtime acceptance.


## 2027-01-01T06:38Z — independent exact Main /55 PG and shared-CLI readback

**Scope and method.** PG Steward VERIFY for the single existing Main kernel operation, `154177798/55`, inner run `rkb-vk-monitor-20270101T052727Z`. The official DevCoveer Kaggle CLI used project `rkb-comment`, profile `zigomaro`, exit 0 and `timed_out=false`. Exact version status returned `KernelWorkerStatus.COMPLETE`. A second same-version `kernels output` read fetched only `rkb-vk-comments-monitor.log`, `run-receipt.json`, `pg_direct_open_receipt.json`, `rkb_pg_cli_search_receipt.json` and `checkpoint-integrity.json`; SQLite was excluded.

**Independent file receipts and runtime facts.**
- `run-receipt.json`: 30,992 bytes; SHA-256 `9ec3a7f80506d276974e4c11bf1d1d8da4ea4dfdd483992e9396aeb92afd6aed`; inner status `complete`, `stop_reason=completed`, `stop_stage=cycle_complete`.
- `rkb-vk-comments-monitor.log`: 27,139 bytes; SHA-256 `6f2c775446f59a467bcb78cca5e3350c29d636d65252a4e68ec8dd88bdc37515`. It records the PG17 package-download begin for 85 pinned packages and the subsequent PG-ready event.
- `pg_direct_open_receipt.json`: 5,121 bytes; SHA-256 `ef036e6e6e07ee885026a49135f9e193012336e5380fd30981dd4351f40c4842`. Dataset `zigomaro/rkb-pg-checkpoints`; 85 packages / 93,187,570 bytes; PostgreSQL 17.11 started; `default_transaction_read_only=true`; TCP disabled; read-only SQL exit 0 / 83 rows; database mutations=0 and Dataset mutations=0.
- `rkb_pg_cli_search_receipt.json`: 5,122 bytes; SHA-256 `de42522ba548a4031abe6d6578035a8a85f14b1ccee61f037abd2750d14d07bf`. One CLI process, 3 correlated requests and 3 responses, 9 source-scoped passages, no process/parse failure. Its status is `partial`, all three query summaries set `result_incomplete=true`, with limitation `bounded_candidate_fusion_unverified`; this is real retrieval evidence, not complete search acceptance.
- `checkpoint-integrity.json`: 396 bytes; SHA-256 `02047b5cf02840277b0e415eabdb38016e26a95769bc49a3f7f2cee962f69179`. It declares the output SQLite artifact as 3,198,976 bytes / SHA-256 `0d164ab3e00147b896eef81faf4ccd687d0d477f1c74b5b7764477cc7d06f6ff` and the restored input as 2,936,832 bytes / SHA-256 `2025075c7920a3027338a08b0d78cbf3becd3219bd32bd64cf3dd134360957bd`. SQLite was not fetched, read or independently rehashed; these are manifest-declared values only.

**Distinguishing retry result.** A complete read-only content scan covered the exact log, run receipt and PG receipt (3 files / 63,252 bytes, zero skipped). It found no `HTTPError`, `504`, `5xx` or `provider_rate_limit`. The run receipt contains a distinct `provider_free_limit` entry; it is not the package downloader's HTTP error and is not the typed OpenCode `provider_rate_limit`. The only `retry` matches were `retry_after_ms=null` and zero post retry counters; the PG package log/receipt does not record a retry. The packages downloaded successfully in this run, so the exact transient-5xx branch was not exercised.

**Disposition.** The same-run PG17 startup and read-only SQL contract are independently verified. The shared CLI produced nine real passages with three correlated calls but remains partial under `bounded_candidate_fusion_unverified`. The required natural HTTP 5xx → same-GET retry → PG17 startup → read-only SQL sequence is NOT evidenced in /55. Keep `RKB-MAIN-012` at canonical registry status `VERIFY`, not DONE. Do not generate an artificial outage, issue another package request, or repeat an unchanged Main run solely to hit the branch. Next discriminator is an ordinary authorized Main run whose existing log naturally records a transient package HTTP 5xx retry followed by PG17/SQL success. No Notebook code, task lifecycle, or registry status changed in this verification.


## 2027-01-01T09:18Z — independent exact Main /57 retry-branch check

**Scope and method.** PG Steward read-only verification of the already-terminal Main kernel `154177798/57`, inner run `rkb-vk-monitor-20270101T073857Z`. Official authenticated DevCoveer CLI used project `rkb-comment`, cwd `/home/dev/projects/rkb-comment`, profile `zigomaro`; exact version status returned `KernelWorkerStatus.COMPLETE`, exit 0, not timed out. Downloaded only the allowlisted `rkb-vk-comments-monitor.log`, `pg_direct_open_receipt.json`, `run-receipt.json` and `checkpoint-integrity.json` using a file-pattern filter. SQLite was not fetched, opened or read.

**Exact artifact receipts.**
- `rkb-vk-comments-monitor.log`: 27,170 bytes; SHA-256 `46857a1fa534c27281038e1c4cf258afb5ef98cda81ea75d0039ad38c3fe339c`. Entire 47-line / 27,170-byte log was read and scanned; independent content searches for `retry`, `HTTPError`, `5xx`, `Gateway Time-out` and `pg17_package_retry` returned zero matches, with scan_complete=true and skipped=0.
- `pg_direct_open_receipt.json`: 5,119 bytes; SHA-256 `a47f17d4e4b22238b9517b3aebd5c297edabd777b396e938a4bdfa7e199a4e5c`. It records Dataset `zigomaro/rkb-pg-checkpoints`, 85 packages / 93,187,570 bytes downloaded in 3.504 seconds with `reused=0`, PostgreSQL 17.11 started, TCP disabled, `default_transaction_read_only=true`, SQL exit 0 / 83 rows, and database/Dataset mutations both 0.
- `run-receipt.json`: 31,926 bytes; SHA-256 `d1eb70284fed7c29e32568faf9ab73fa20b94c26f108522c27d7e1dc5b90fbb3`. Bounded read reached line 200 of 838, so no whole-file claim is made from this read; the complete log and PG receipt independently establish the package/PG stages above.
- `checkpoint-integrity.json`: 396 bytes; SHA-256 `0f79f19fb2180020ef9681c1219eabcc7e58f23420a68c1cfcffb94503effe70`. This is a manifest-only read; declared SQLite bytes/hash were not independently verified because SQLite remained excluded.

**Distinguishing result.** The log shows `pg17_package_download_begin` followed by `pg17_packages_downloaded` for all 85 packages, then `postgres_started` and `rkb_read_only_sql_pass`. The package transfer succeeded on its initial natural path; the complete log contains no retry/error marker. Thus `/57` independently confirms successful Main Dataset→PG17→read-only SQL startup, but it does **not** exercise the implemented transient-HTTP-5xx retry branch. It cannot satisfy this task's distinguishing runtime acceptance.

**Disposition.** Keep `RKB-MAIN-012` at `VERIFY`. Do not manufacture an outage, repeat `/57`, or submit an unchanged Main run solely to hit the branch. The next valid discriminator is an ordinary authorized changed Main run whose natural package download encounters a transient HTTP 5xx, logs a same-GET retry, and then reaches PG17/read-only SQL success. Main Notebook source, provider/controller, VK, DB/Dataset and registry lifecycle were not changed in this verification. No SQLite access occurred.

## 2027-01-01T10:44Z — Main /58 natural PG package-download discriminator

**Scope and ownership.** PG Steward-only recurring comments window/job `0c04a0a6-e28d-4c15-b94c-ea0294b4ad59`; START/TASK CLAIM Slack `1798800152.704959` in `C0C8RT9JB2P / 1798468236.395289`. Global Driver completed and relinquished only that role at Slack `1798800310.082119`; this PG verification did not take Main Notebook/kernel writer scope. Main `154177798/58` was already terminal COMPLETE and its allowlisted outputs were already present in the shared project scratch directory. This was a read-only inspection of those exact files, not a second Kaggle output download or another runtime operation.

**Exact same-run PG evidence.**
- Inner run: `rkb-vk-monitor-20270101T095750Z`, terminal `complete / cycle_complete`.
- Complete monitor log `.devcoveer/runtime-tmp/rkb-main010-v58-output-81088ccc/rkb-vk-comments-monitor.log`: 27,128 bytes, SHA-256 `1680d37e04d90c2d8fa7150c36a73bc413a26d880570edc644226845d2a2272b`; exact file read completed with `changed_during_read=false`. The PG sequence records `pg17_package_download_begin` for 85 packages, then `pg17_packages_downloaded` for all 85 packages / 93,187,570 bytes in 10.881 seconds; extraction progress follows, then PostgreSQL starts. The full log has no HTTP 5xx / HTTPError / 502 / 503 / 504 / PG retry marker.
- `pg_direct_open_receipt.json`: 5,121 bytes, SHA-256 `33ecb2778011a155b2a3204729845dc855c289f4a7040fc59fee3f9475cfaf25`; `postgres_open_read_only_sql_pass`; PG 17.11; `default_transaction_read_only=true`; TCP disabled; 85 packages / 93,187,570 bytes / 10.881 seconds / reused=0; SQL exit 0 / 83 rows; database mutations=0 and Dataset mutations=0.
- `rkb_pg_cli_search_receipt.json`: 5,121 bytes, SHA-256 `6437225f19ad83c24eb895c4bd181788957630ce500d7b59992d85f734e0ae60`. Three requests and three correlated responses returned nine actual source-scoped passages from Dataset `zigomaro/rkb-pg-checkpoints`, source `3b415103-a921-4008-b5d6-b0d418b06588`; invocation IDs `da7700f6-564e-4ac6-bad9-43ee73db0fe1`, `1e072966-ac9b-49ce-912d-0907f4186591`, `d2ea38ae-d2b0-4885-9312-f37151559ead`. The first RU query returned passage `c44b4edc-c544-5fe9-9d42-ad578af43485` at pages 309, 317; the other responses include their own passage/page locators. This is a separate batch CLI smoke path, not a model-originated same-turn result. Receipt status remains `partial`, with limitation `bounded_candidate_fusion_unverified`.
- Correlated request file: 618 bytes, SHA-256 `a4a288814e17f184a6e5c4795c06171b18363dc79c636511d5aba3f5a8c3be1b`; response file: 14,085 bytes, SHA-256 `35fbf33eb20d8bf9bf556e7029ade003ba99983ce64cafd5b814b7bdbfc8904b`; both read completely and `changed_during_read=false`.

**Distinguishing result / disposition.** The 85-package download completed on its natural first attempt; no transient HTTP 5xx occurred and the bounded same-GET retry was not exercised. PostgreSQL startup and read-only SQL succeeded, but this run does not meet the task's required sequence `HTTP 5xx → same-GET retry → PG17 startup → read-only SQL pass`. Keep `RKB-MAIN-012=VERIFY`; do not manufacture a failure, repeat an unchanged Main run or send another package request merely to trigger the branch.

**Effects / safety.** No production code, Notebook, test, index lifecycle or task status changed; no new Kaggle push/run/cancel or output download; no provider/controller/secret call; no SQLite read; no SQL/DB/Dataset mutation; no VK read/write. Existing implementation/test acceptance evidence is unchanged (focused retry regression 3/3 as previously recorded). Next discriminator is a future ordinary authorized Main run whose natural package fetch records a transient HTTP 5xx retry and then reaches PG17/read-only SQL success.

## 2027-01-01T14:21Z — Main /59 natural package-download discriminator (read-only existing-output check)

**Scope and ownership.** Task-lane window read only the already-fetched allowlisted output bundle for Main kernel `154177798`, version `/59`; no Kaggle call, Notebook/kernel write or retry was initiated. The exact inner run ID was found by a complete content search of the run receipt: `rkb-vk-monitor-20270101T123842Z`. The current EXP-004 claim at the same run is limited to `triage-audit.json`; this check read only the distinct PG bootstrap log and PG/run receipts.

**Independent artifact readback (DevCoveer project `rkb-comment`; observed 2027-01-01T14:21:19Z).**
- `rkb-vk-comments-monitor.log`: 27,197 bytes; SHA-256 `074024e21cf36a3d53afc3c049f8c9156380a1e649cb0a811065b2e54219f1a8`; complete 27,037-character read, `changed_during_read=false`. One `pg17_package_download_begin` and one `pg17_packages_downloaded` event; the latter records all 85 packages / 93,187,570 bytes / 26.63 seconds. Complete log scan found zero package retry markers, zero HTTP 5xx / HTTPError / 502 / 503 / 504 / Gateway Time-out markers.
- `pg_direct_open_receipt.json`: 5,121 bytes; SHA-256 `a6209eed4eafa304d71d0182d7a557b04c6fcf78dc73d97a4f0b08a45f0fe1ee`. Same-run receipt status `postgres_open_read_only_sql_pass`; PostgreSQL 17.11 started; `default_transaction_read_only=true`; TCP disabled; SQL exit 0 / 83 rows; database mutations 0; Dataset mutations 0.
- `run-receipt.json`: 30,296 bytes; SHA-256 `7d508025cc9f98a660c5e93e8d795d6267ae1335151dcf82307fd4bf879b4ebb`; complete search found the exact inner run ID above (lines 805 and 840). No SQLite was read.

**Distinguishing result.** This normal run successfully downloaded the pinned packages on the initial attempt and reached PG17/read-only SQL, but it did not encounter a transient HTTP 5xx and did not execute the same-GET retry. Therefore the packet's required runtime sequence `HTTP 5xx → same-GET retry → PG17 startup → read-only SQL pass` remains unproven. Keep `RKB-MAIN-012=VERIFY`; do not manufacture a failure, issue another package request, or repeat an unchanged Main run solely to hit the branch. Existing offline distinguishing tests remain 3/3 PASS from the accepted implementation evidence; no tests were rerun in this read-only window.

**Effects.** Source/test paths changed 0 in this window; no Kaggle push/run/cancel, provider/controller/credential/secret call, SQL/DB/Dataset mutation, SQLite read, VK action, PR action or deployment. Next acceptance discriminator remains a future ordinary authorized Main run whose natural package fetch encounters a transient 5xx, records the same-GET retry, and then passes PG17/read-only SQL.


## 2027-01-01T16:43Z — Main /60 natural package-download discriminator (read-only existing-output check)

**Selection and ownership.** Task-lane window/job `d3e44fdb-6701-4243-bde3-226179d1ff1e` selected `RKB-MAIN-012` as class C (bounded decision investigation): answer whether the already-terminal, naturally executed Main /60 run exercised the required package HTTP 5xx → same-GET retry → PG17/read-only SQL sequence. The exact task claim was posted in `C0C8RT9JB2P / 1798468236.395289` at Slack `1798821800.668979`. No later M012-specific task claim was present after the previous /59 result. The Global Driver's new M010 window `e6545a3a-302a-4e8b-95bd-b40affa62424` claimed only the distinct `triage-audit.json` readback; its Slack message `1798821572.512969` reports outer kernel /60 terminal `KernelWorkerStatus.COMPLETE`. This M012 read was limited to the separate PG log and PG receipt.

**Exact existing output source and hashes.** DevCoveer project probe for `rkb-comment`, observed `2027-01-01T16:43:42.839965Z`, read the already-existing folder `.devcoveer/runtime-tmp/rkb-main010-v60-output-20270101T1735Z-e6545a3a` (no Kaggle call/re-download). The full log read completed (`complete=true`, 29,197 characters): `rkb-vk-comments-monitor.log`, 29,437 bytes, SHA-256 `d43974dc380545ce0cce2c63035df50acb4dc002dc0bb56fac9885a1f094a9c1`, `changed_during_read=false`. Its inner run ID is `rkb-vk-monitor-20270101T162328Z`. The complete PG receipt read also completed: `pg_direct_open_receipt.json`, 5,120 bytes, SHA-256 `647146df801705cf694c08423dffb6a4d491128c37060a5f1cab1d75dc8b5345`, `changed_during_read=false`. The run receipt's stat/SHA was recorded (29,615 bytes, `03cd07e0f5de876dddc66f145e7b74962a316e46b33fcd7f0c05baa2c7757419`), but its text read was incomplete and is not used for whole-file claims.

**Observed discriminator.** The complete log records `pg17_package_download_begin` for 85 pinned packages, followed by `pg17_packages_downloaded` for all 85 packages / 93,187,570 bytes in 11.23 seconds (`reused=0`); extraction then completed. The complete log contains no package retry event and no HTTPError/HTTP 5xx/502/503/504/Gateway Time-out failure event. The PG receipt independently records `status=postgres_open_read_only_sql_pass`, PostgreSQL 17.11 started, `default_transaction_read_only=true`, TCP disabled, read-only SQL exit 0 / 83 rows, database mutations 0 and Dataset mutations 0. Its source timestamp is `2027-01-01T16:21:26.721Z`.

**Disposition.** Main /60 is a new ordinary same-run output observation, but the package GET succeeded on its initial natural attempt. It therefore confirms PG17/read-only SQL startup and does **not** exercise the implemented 5xx retry or satisfy the required runtime sequence. Keep `RKB-MAIN-012=VERIFY`; do not manufacture an outage, repeat /60, issue another package request, or submit an unchanged Main run solely to hit the branch. The next discriminator remains a future ordinary authorized Main run whose natural package fetch encounters a transient HTTP 5xx, records the same-GET retry, and then passes PG17/read-only SQL.

**Window accounting.** This window made no source/test change, ran no test and initiated no runtime operation. It read back an existing terminal runtime output only. Main Notebook/test implementation remains the accepted slice already merged; previously recorded offline retry tests remain 3/3 PASS and were not rerun. No Kaggle push/run/cancel or output re-download; no provider/controller/credential/secret call; no SQLite read; no SQL/DB/Dataset mutation; no VK action. Product/runtime acceptance for the retry branch remains false.


## 2027-01-01T17:02Z — Main /61 exact terminal log readback (natural retry discriminator)

Source: Global Driver RESULT/HANDOFF in the active task thread, Slack message `1798827754.071279`. This is a report of an official DevCoveer Kaggle CLI readback for the already-terminal Main kernel `154177798`, version `/61`; this packet update does not repeat the output fetch or start another run.

- The official CLI fetched only the allowlisted `rkb-vk-comments-monitor.log` for `154177798/61` into the task's isolated runtime-output directory; exit code 0. The full 47-line file was read to EOF, `changed_during_read=false`; 29,451 bytes; SHA-256 `706fdc44ad4fc0b4d48d54c89ba92f8fb883bcfd8ea1025dd960ddc9ee8cfb69`.
- Same-run log sequence: `pg17_package_download_begin` for 85 pinned packages, then `pg17_packages_downloaded` for 85/85 packages / 93,187,570 bytes / 12.026 seconds / reused=0. The full log contains no package retry, HTTPError, HTTP 5xx, 502, 503 or 504 marker.
- PostgreSQL 17.11 started; TCP disabled; `default_transaction_read_only=true`; read-only SQL exited 0 with 83 rows; DB mutations=0 and Dataset mutations=0.

**Disposition.** This is a further ordinary first-attempt success, not the required natural HTTP 5xx → same-GET retry event. Keep `RKB-MAIN-012=VERIFY`; do not manufacture a failure, rerun unchanged source or duplicate Main /61. The implementation and three offline tests remain as previously recorded; production source/test paths and their SHAs did not change. The next acceptance producer is the next already-justified ordinary Main cycle that naturally encounters a transient HTTP 5xx, followed by exact same-version log/PG receipt readback. This evidence does not require owner input and does not change the existing writer boundary.


## 2027-01-01T23:42Z — Main /62 exact terminal PG + shared-CLI output receipt readback

**Selection / role.** PG Steward window/job `51858f1d-b0dd-40a1-bbe7-f9f84a9a05fe`; valid PG-only claim Slack `1798846737.313549` in active root `C0C8RT9JB2P / 1798653918.246599`. This was a read-only examination of distinct, already-produced `/62` output artifacts, not a new kernel operation or another read of the old `/59`–`/61` evidence.

**Exact output acquisition and integrity.** Official authenticated DevCoveer Kaggle CLI, project `rkb-comment`, profile `zigomaro`, cwd `/home/dev/projects/rkb-comment`, fetched only the three named PG/native-tool receipt files from `zigomaro/rkb-vk-comments-monitor/62` into the existing output directory; command exited 0 with no stderr. Complete project-probe reads then verified:
- `rkb-vk-comments-monitor.log`: 29,476 bytes, SHA-256 `bd796e87654fad3afafc19c5f91c513a76b53ac24894ab30439badcd0174693a`; all 47 log records read, `changed_during_read=false`.
- `rkb_pg_cli_search_receipt.json`: 5,118 bytes, SHA-256 `eaf19d937dfabe2389fd9fb995592f3ca43be821ec2ad8fcc44e153a73c6215b`; all 155 lines read.
- `rkb_opencode_native_tool_receipt.json`: 2,606 bytes, SHA-256 `6739556d2140517cc6b08f4ba4a8e75c84d26a3318884a8dfb77c22e23c5932a`; all 25 lines read.
- `rkb_opencode_native_tool_receipts.jsonl`: 0 bytes; SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

**Natural HTTP retry discriminator.** Inner run `rkb-vk-monitor-20270101T201045Z`. The complete same-run log records `pg17_package_download_begin` for 85 pinned packages and `pg17_packages_downloaded` for all 85 / 93,187,570 bytes in 11.193 seconds (`reused=0`). It contains no package retry event and no HTTPError / HTTP 5xx / 502 / 503 / 504 marker. PostgreSQL 17.11 starts; TCP is disabled; `default_transaction_read_only=true`; read-only SQL exits 0 with 83 rows; database mutations=0 and Dataset mutations=0. Thus /62 is another ordinary first-attempt success, not the required natural `HTTP 5xx → same-GET retry → PG17 → read-only SQL pass` sequence. Keep `RKB-MAIN-012=VERIFY`; do not induce an error, repeat an unchanged run or issue a package request just to hit the retry branch.

**Additional Dataset → shared CLI evidence from the same Main runtime.** The PG batch receipt identifies Dataset `zigomaro/rkb-pg-checkpoints`, PostgreSQL 17.11 and pgvector available. Three queries in RU/DE/EN each returned three passages: 3/3 responses, 9 total passages, all request/response invocation IDs correlated and all passages source-scoped to source `3b415103-a921-4008-b5d6-b0d418b06588`, title `Die Haupt- und Residenz-Stadt Königsberg in Preußen`. Printed-page locators include RU `309, 317` / `86`; DE `318` / `309, 317` / `268, 269`; EN `268` / `268, 269` / `313`. All three responses truthfully remain `result_incomplete=true`, status `partial`, limitation `bounded_candidate_fusion_unverified`; this is not full-recall acceptance and does not justify changing the upstream search algorithm. Batch request SHA-256 `f036d72671ae27a036c2e7416cd1c213b7c5272e08034360cfee278cae06dac3`; response SHA-256 `6119d62f16d7c7f35c0741cb08812bd998d97aa2b4a0719c4861641907905290`; CLI source SHA-256 `9a03e8bb37c0b803533afc0ae29fa6437ee3cc030a94d52d8fa0b94b72d5ecd7`. This gives fresh same-Main evidence that the read-only PG/CLI diagnostic path is returning source-backed passages; it does not prove a model-originated call.

**Critical separation from native model acceptance.** The /62 run receipt reports `rkb_search_requests=0`, `opencode_rkb_model_request_attempts=0`, `rkb_native_tool_call_count=0`, `rkb_native_tool_evidence_count=0`, and `rkb_native_live_turn=null`. The native-tool receipt likewise reports zero monitor-native tool calls/evidence; the JSONL receipt file is empty. Two native-tool regression tests passed, while the independent offline TypeScript attribution unit test failed because Node.js is absent in Kaggle. That environmental result is not a PG/CLI failure; MAIN-013 already separates that offline test from the Kaggle native-runtime test selection. MAIN-010 still requires a genuine same-turn model-originated native `rkb_search` call and returned passage.

**Disposition / effects.** This new output readback reinforces that the PG/CLI data plane is working in Main and narrows the remaining acceptance gap to natural 5xx coverage for MAIN-012 and model-originated same-turn use for MAIN-010. No source, test, Notebook, registry lifecycle or kernel state was changed; no new Kaggle push/run/cancel, provider/controller/credential/secret call, SQL/DB/Dataset mutation, SQLite read, VK action, PR or deployment occurred. Preserve `goal_done=false`.


## 2027-01-02T00:34Z — independent exact-main offline verification (retry + PG CLI + Notebook)

**Window / scope.** Recurring comments window/job `e0fb7969-69a9-4e2c-8133-684a91a6132d`; PG Steward role claim Slack `1798849295.408639`; direct VERIFY task claim Slack `1798849906.966529`. This was a read-only source/test verification on canonical `main`, not a new Notebook implementation, Main runtime operation or artificial error injection.

**Exact source and task workspace.** Canonical `main` HEAD `ec405490f6459f2c4c757afde2d2d0ce1f6410b4`; Main Notebook blob `0d8213027c959ade7d418bfd50beb0c1b89df5b8`, SHA-256 `0469af06ebb3b28554625e8eca2136e3015d228b039eea7c5574eecdfe75a4bd`; focused retry test blob `870218b2969fba1e3cbadc3b2b495880054168e7`, SHA-256 `12499d5d75c7cc87c0cd2c8264f7f90a425f5c277fa3dc6df17952b99c4944ad`. The previously recorded selector `handoff:src_d37c9f2eed949b1c66788dda` was absent from the complete Source Handoff inventory (42 entries), and exact resolution returned invalid/expired. One fresh clean exact-main selector was therefore staged under stable task ID `RKB-MAIN-012`: `handoff:src_d37c9f2eed949b1c66788dda`, base SHA equal to HEAD, empty patch SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`, operation `op_8f9c41fac2e54604ebd3c035`. It is clean, with no staged/unstaged/untracked paths; HEAD and tracked workspace digest `8c5aff5e8b160c83febcd5e764265eb4d43898fd48527206e0005e4a9861b2b5` were unchanged before and after both test jobs.

**Distinguishing tests on exact current-main bytes.**
- `pytest -q tests/test_rkb_main_pg_package_download_retry.py`: operation `op_f1cbbdb335273446bda82cf2`, job `job_59f5a901356181cad397ac53`, terminal succeeded / exit 0; **3 passed in 0.40s**. The test extracts the production `download_one()` implementation from the exact Notebook cell. It covers transient HTTP 504 then same-Request retry and valid HTTPS response; three exhausted 5xx attempts and bounded failure without an accepted partial file; and HTTP 404 immediate failure with no retry/sleep.
- `pytest -q tests/test_rkb_main_pg_cli_batch.py tests/test_rkb_google_ai_notebook_materialization.py`: operation `op_443b0c672837ca8c33c566c1`, job `job_9157189bcec501783747666c`, terminal succeeded / exit 0; **2 passed in 1.38s**.
- Combined current-main focused evidence: **5 passed**. Neither job changed source or workspace; exact HEAD/digest stayed fixed.

**Runtime qualification remains separate.** Official Kaggle CLI readback for Main kernel `154177798` returned `KernelWorkerStatus.COMPLETE`. The latest already-produced /62 evidence remains a natural first-attempt success: 85/85 pinned packages / 93,187,570 bytes in 11.193 seconds; the complete log contains no package HTTP 5xx/retry event; PostgreSQL 17.11 started and read-only SQL passed. Thus current source/tests are independently verified, but a natural same-GET 5xx → retry → PG17 startup → read-only SQL sequence has still **not** been observed in a Main run.

**Disposition / effects.** Keep `RKB-MAIN-012=VERIFY`; do not close from mocks/offline tests. Next discriminator is an already-justified changed Main run that naturally encounters a transient package HTTP 5xx and records same-GET retry followed by PG17/read-only SQL success. No outage was induced, no unchanged Notebook was rerun, and no Kaggle push/run/cancel, network package request, provider/controller/credential/secret call, SQL/DB/Dataset mutation, SQLite read, VK action, PR or deployment occurred. Preserve `goal_done=false`.
