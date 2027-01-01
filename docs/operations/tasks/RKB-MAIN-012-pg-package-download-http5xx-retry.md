# RKB-MAIN-012 — Recover transient PostgreSQL package-download HTTP failures

**Task ID:** RKB-MAIN-012  
**Problem Key:** main.dataset-postgres.package-download-transient-http-retry  
**Task type:** NOTEBOOK_CODE / P0  
**Status:** READY — observed Main /54 terminal failure; implementation not yet dispatched.  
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
