# RKB-METRIC-001 — Reconcile existing runtime metrics and identify concrete instrumentation/debug work

**Task ID:** RKB-METRIC-001  
**Problem Key:** metrics.stage-counter-integrity-and-denominators  
**Normalized problem:** Existing Main run reports contain useful counts, but their counters/denominators are not fully reconciled to raw same-run artifacts, so throughput, errors and candidate yield can be misclassified.  
**Task type:** INVESTIGATION  
**Priority:** P0  
**Status:** NO_CHANGE — sponsor accepted the reconciled stage-metric contract for component use; protected per-row queue/checkpoint identities remain explicitly UNKNOWN under `secret_path`, as permitted by Product Completion Plan G1. This closes the bounded investigation only; final integrated-runtime G1 validation and the overall product remain open.
**Role sponsor:** Global Driver; FQO performs independent quality/denominator review.  
**Inputs:** accepted Main v37 output/checkpoint artifacts and exact Notebook/source; supplementary version /38 artifacts only if its already-started operation becomes terminal and safely readable. The old /38 operation is not a dependency.  
**Target:** Main monitor/crawler as a component measurement target; later revalidate definitions in the PIPE-001-selected integrated runtime.

## Owner-visible outcome

Produce an evidence-backed metric dictionary and raw-to-emitted reconciliation for the existing monitor/crawler. Identify exactly which counters are valid, which are missing or misleading, and what narrow code/runtime changes are needed. This is the measurement/debugging step that determines the next value-bearing Notebook increment.

This investigation does not authorize another unchanged Kaggle run. Use accepted real artifacts first; any new execution must be attached to the specific metric defect/debug experiment being tested.

## Immediate work

1. Read the exact current Main source/version and the existing accepted v37 raw outputs already preserved in the project readback directories. Preserve their original bytes/hashes; do not clean or overwrite any worktree/readback directory.
2. Reconstruct the existing historical observation from raw artifacts: wall pages/items/skipped; profile/community samples and acquisition outcomes; logical source/post decisions; physical model generations/retries/quota rejections; planned versus actual RKB CLI calls; candidate/outbox insert/update/dedup and checkpoint deltas.
3. For each reported number, record exact source file/field or raw derivation, numerator, denominator, unit, logical/physical grain, freshness and partial/missing semantics. Compare raw-derived count against the emitted run receipt/log/audit/output fields.
4. Distinguish:
   - configured/due source versus poll attempt versus completed source acquisition;
   - page request versus successful page versus wall item versus unique original post;
   - sample/triage logical decision versus physical model call, retry, follow-up/tool turn;
   - quota/parse/timeout/provider failure versus crawler/source acquisition failure;
   - RKB request planned versus actual CLI invocation versus correlated result with passage/source IDs;
   - eligible positive candidate versus persisted insert/update/dedup/carry-forward;
   - positive candidate eligible for comment scan versus actual read call (currently NOT ENABLED until VK-002 acceptance).
5. Trace representative item IDs end-to-end across raw output, audit and checkpoint. Report missing joins/fields as UNKNOWN; never convert absent or inaccessible data into zero.
6. Inspect actual Notebook source to determine whether each metric is already emitted, derivable from existing raw logs, or not instrumented. Do not infer instrumentation from task prose or local fixtures.
7. Create or update one narrow implementation packet for every demonstrated counter/instrumentation defect, with exact source field/function, required output schema, local/focused test, and a changed-Notebook Kaggle debug/readback acceptance. Do not create speculative tickets for counters already valid.
8. FQO reviews quality denominators and false-negative/uncertain treatment; UR-025 remains unchanged.

## Required deliverables

- Metric dictionary: name, stage, unit, grain, numerator, denominator, source field/artifact, freshness and missing/partial semantics.
- Reconciliation table: raw-derived count, emitted count, delta, explanation and receipt/hash per run.
- Per-stage error taxonomy separating acquisition, triage, provider quota, parse/timeout, CLI and comment-read outcomes.
- A prioritized set of concrete code/debug increments (or evidence-backed NO_CHANGE where no code change is warranted), each with an exact acceptance test.
- A cumulative baseline that later value-bearing Kaggle runs can append to; no separate metrics service or database.

## Rules for real execution and statistics

- Do not require 10 runs or three windows by default. Choose sample size from the question, variability and the amount of independent source/time coverage needed.
- Every new Kaggle run must validate a named code increment, metric/debug fix or predeclared controlled hypothesis and must carry the stage metrics into the cumulative baseline.
- An unchanged Notebook is permitted only as a matched control or repeatability/variance observation inside a named experiment, with stated comparison and stop criterion. It is not a standalone deliverable.
- For runtime code/instrumentation changes, use a genuinely changed exact-SHA Notebook, official Kaggle push, observe that exact version to terminal, debug the actual stage inside Kaggle and independently read back same-run outputs/checkpoint. Keep provider/controller, VK and DB safety boundaries.

## Closure

DONE when the current accepted artifacts have been reconciled, missing/incorrect metric behavior is precisely identified, every warranted instrumentation fix is registered as a concrete implementation packet (or NO_CHANGE is justified), and the cumulative metric contract is usable by subsequent feature and runtime deliveries.


## 2026-12-30 — recurring-window progress; preliminary accepted-v37 reconciliation

**Task claim:** active Slack thread `C0C8RT9JB2P`, root `1798468236.395289`, task claim `1798629717.072469`. This is an analysis-only investigation; no child Launcher is required.

**Evidence used in this progress pass (canonical main):**
- Accepted v37 exact run/output and checkpoint evidence: `RKB-MAIN-001` packet blob `dc2e4c32ff0c03da49082c2826d1c5d556e95530`.
- Independent error/freshness classification and raw output references: `RKB-MAIN-005` packet blob `635d80f62b50daf5dbd40d8502ea25dcf16105ba`.
- Five accepted v37 output files and hashes (from MAIN-001): `run-receipt.json` 23,463 B / `ddd2e93ce5964ec302ec6cdd2694961e20577205378242cf87df1a68ad18f4f3`; `preview-outbox.json` 24,285 B / `3a99fc7efaa581c816fced3a78341050ca2db75579f0a5a639dda33d16f9a7ce`; `vk-monitor.sqlite3` 3,219,456 B / `83b51420b0b9057acee442e292d7707d28609939ae8c3385155052474fbb1357`; `opencode-model-inventory.json` 163,928 B / `b4944a3e2fc8bc873f0e4a9b36c8ca71ef68776167af86ba11c7b7b00021565f`; `triage-audit.json` 148,403 B / `59384b8253313609aa3dc57d4bff107442d19c0416e3140febd39a7591af6dcd`.
- Exact Main Notebook/source baseline recorded in the accepted packets: Notebook 282,422 B / SHA-256 `cc9b8d00e174528c46b0a880bee7ed18dcad01dff04ecd42dae30f12ec2d4e95`; metadata 735 B / SHA-256 `79a4104f2189ebebd902f9acf3a1e77b352c5017a29c550386a176da581818ea`; embedded monitor module SHA-256 `18fba3b1c28268cd93f9d1d6256f91964711c466c3f269a91a44029fdd2c79cb`; source commit `79f4010ca709f190078fbb9fc2dd221c2682c672`.

**Preliminary metric dictionary and reconciliation** (counts inherited from accepted exact-v37 readback in the packets above; this window has not independently reopened the raw files):
| Metric | Value | Grain / denominator | Interpretation and limitation |
|---|---:|---|---|
| Monitored wall pages | 28 | Completed wall pages in the run | Count only; elapsed-time denominator not present here, so no page/minute throughput claim. |
| Wall items fetched / skipped | 2,512 / 37 | Wall items / skipped items | The packets report counts, but do not expose a page-to-unique-post join here. Do not label 2,512 as unique posts. |
| Crawler sample posts | 90 | Sampled posts: 60 profile + 30 community | Separate from wall-item counts and model-decision counts. |
| Source acquisition | 20 attempted; 19 completed; 1 error | Source-acquisition attempts: profiles 13/13, communities 6/7 | Acquisition error is a single community-source failure; do not merge it into source-triage error totals. |
| Source triage | 19 decisions: 7 exclude, 3 include, 9 review; 0 errors | Completed source samples / triage decisions = 19 | The missing twentieth acquisition did not enter the triage denominator. |
| Post triage | 28 decisions: 7 maybe, 9 exclude, 4 keep, 8 triage_error | Logical post decisions = 28 | Eight logical errors are post decisions, not physical model calls. Descriptive outcome mix only; no gold labels means no precision/recall/FNR claim. |
| Physical inference attempts | 48 total: 39 inference_ok, 9 provider_free_limit | Physical model attempts; task-type split: 29 post, 19 source | Physical attempts/retries must not be added to logical decisions. The aggregate does not identify which post produced the extra physical attempt. |
| RKB evidence calls | 20 planned / 0 actual; 0 OpenCode RKB-evidence model attempts | Planned requests versus actual CLI invocations | Planned is not executed. The 10 `unavailable` statuses are separately attributed to `local_rkb_reader_not_bound`; no actual passages/source IDs are proven. |
| RKB screening statuses | 9 not_applicable, 8 not_recorded, 1 not_searchable, 10 unavailable | 28 post-decision records | Categories sum to the 28 logical post decisions. `unavailable` is an unbound local reader, not a failed PostgreSQL search. |
| Candidate queue | 50 → 54; 4 enqueued; 4 preview claims | Pending queue count and candidate events | Net delta is +4; exact insert/update/dedup/carry-forward split is not available in the packet excerpt. Duplicate pairs = 0 does not itself prove persistence semantics. |
| UR-025 / VK writes | UR-025 71/71; VK write rows 0 | Separate acceptance/test count and side-effect count | 71/71 is not a production-screening quality denominator; no VK writes occurred. |

**Reconciled distinctions:**
1. `8` logical post triage errors versus `9` physical quota rejections are separate grains. The source branch had 19 completed triage outcomes and 0 source-triage errors; the single failed community acquisition belongs to acquisition, not triage.
2. Crawler progress is demonstrated by 28 wall pages, 2,512 fetched items, 90 sampled posts and 19 source triage outcomes. It is not accurate to say the crawler stopped; post screening and RKB retrieval are separate downstream stages.
3. RKB evidence is a demonstrated gap: 20 planned requests, 0 actual CLI calls, and `local_rkb_reader_not_bound` on 10 post records. The Notebook's `run_opencode_rkb_screening()` checks `RKB_LOCAL_SEARCH` and returns unavailable when it is not callable; the current six-cell Main Notebook does not bind that symbol to the accepted shared CLI. This is not evidence that PostgreSQL returned zero passages.
4. Candidate queue net growth is reported, but the available packet summaries do not reconcile each candidate identity through raw outbox → SQLite checkpoint → preview claim. That join remains open.

**Exact remaining work / read boundary:**
- The raw v37 files were previously read, integrity-checked and byte/hash-verified by the MAIN-001 acceptance. This window relied on those canonical accepted measurements and did not independently reopen the bytes.
- The prescribed DevCoveer project probe and Kaggle CLI route are currently unavailable at the transport layer: calls return `NOT_FOUND: Tunnel-client did not poll after this request was enqueued`. No project result was returned, so this is not a Kaggle permission denial or a result from the runtime. Do not repeat this unchanged route until the DevCoveer tunnel is observed connected again.
- On restored connectivity, continue read-only in project `rkb-comment`, profile `zigomaro`, cwd `/home/dev/projects/rkb-comment`: inventory the exact accepted v37 readback directory; stat/hash and read the five files; inspect the exact v37 Notebook/receipt metric fields; reconcile representative candidate IDs across outbox, audit and SQLite checkpoint. Preserve every byte and existing untracked path. Do not inspect SQLite by writing/opening it read-write; use the documented read-only route.
- No implementation child is justified yet: the RKB reader-binding gap is already an integration-boundary issue under `RKB-INT-001`, not evidence for a standalone counter patch. Only create conditional `RKB-METRIC-002` if direct source/raw comparison proves a field-level counter defect distinct from the existing unbound-reader integration gap.

**Safety/result for this window:** no code or Notebook edit; no test or Kaggle push/run; no DB/Dataset/SQL write; no provider request/spend; no VK read/write; no secret/controller/ACL mutation; no PR merge/deployment. This is partial INVESTIGATION progress, not task closure. `goal_done=false`.


## 2026-12-30 — independent raw re-verification of accepted v37 and terminal legacy /38

### Window and ownership
- Recurring Launcher job: fde03c5a-96ee-486c-8fbf-46c5f21567d5; Global Driver only; TASK mode; desktop/Маяк.
- This window's first RKB-METRIC-001 task claim: active Slack thread C0C8RT9JB2P, root 1798468236.395289, claim 1798629494.153869. A later parallel rkb-comments-tasks window claimed the same read-only task at 1798629717.072469 and posted preliminary work at 1798629866.647969. First-live claim precedence stays with this window; that later result is integrated as a contributor result, not an overlapping write reservation.
- Canonical index remains RKB-METRIC-001 IN_PROGRESS / INVESTIGATION / P0. RKB-RUN-001 remains SUPERSEDED. No registry lifecycle transition or child Launcher dispatch.

### Exact raw artifact re-verification — v37
Project rkb-comment, cwd /home/dev/projects/rkb-comment, profile zigomaro. Readback directory .devcoveer/runtime-tmp/main-outputs-readonly-20261230T0153EET. Exact files were re-read or their immutable hashes checked; all returned changed_during_read=false:

| Artifact | Bytes | SHA-256 |
|---|---:|---|
| run-receipt.json | 23,463 | ddd2e93ce5964ec302ec6cdd2694961e20577205378242cf87df1a68ad18f4f3 |
| triage-audit.json | 148,403 | 59384b8253313609aa3dc57d4bff107442d19c0416e3140febd39a7591af6dcd |
| preview-outbox.json | 24,285 | 3a99fc7efaa581c816fced3a78341050ca2db75579f0a5a639dda33d16f9a7ce |
| opencode-model-inventory.json | 163,928 | b4944a3e2fc8bc873f0e4a9b36c8ca71ef68776167af86ba11c7b7b00021565f |
| rkb-vk-comments-monitor.log | 4,564 | cc61d75b34bd89072af401ccc4ac1bebd797b07228aa6ae354e42677c268f11f |

Accepted MAIN-001 evidence independently pins the same-run v37 SQLite checkpoint as 3,219,456 bytes / SHA-256 83b51420b0b9057acee442e292d7707d28609939ae8c3385155052474fbb1357, with SQLite integrity OK and exact run row/metrics verified. Its output bundle has terminal provider COMPLETE and inner run rkb-vk-monitor-20261227T163630Z = PARTIAL / completed_with_errors. The local v37 directory above does not contain that checkpoint; the accepted MAIN-001 evidence is authoritative for its bytes/hash.

### Re-read v37 raw counts
- Wall acquisition: 28 completed wall pages; 2,512 wall items fetched; 37 skipped; 28 new posts seen. Page/item counts do not prove a unique-post denominator.
- Sampling acquisition: 20 source sample attempts = 19 acquired + 1 community acquisition error. Profiles 13/13 completed (60 sample posts); communities 6/7 completed (30 sample posts). Total crawler samples = 90.
- Source triage: 19 acquired samples → 19 decisions (exclude 7 / include 3 / review 9), 0 source-triage errors. The community acquisition error is not in this denominator.
- Post triage: 28 logical records = maybe 7 / exclude 9 / keep 4 / triage_error 8; 20 were assessed and 8 ended as logical errors.
- Physical model ledger: 48 attempts = 39 inference_ok + 9 provider_free_limit; source-task attempts 19 (19 successful), post-task attempts 29 (20 successful + 9 rejections). The nine physical rejects all appear on post context 3479. Eight logical triage-error rows are a different grain and are not a one-to-one mapping to nine physical rejects. The eight affected logical post IDs remain new_pending in the accepted checkpoint and are selected for re-fetch/retry by existing pending_wall_work() / wall_pending_marks(); accepted MAIN-001 evidence records a 13,282-row new_pending backlog. No errored post was discarded.
- RKB: 20 query strings planned, 0 actual CLI search requests, 0 OpenCode rkb_evidence attempts. Per 28 post records: 10 unavailable / 1 not_searchable / 9 not_applicable / 8 not_recorded. Every unavailable row has local_rkb_reader_not_bound.
- Candidate stage: 4 rows enqueued / 4 preview candidates / 4 shortlisted; pending count 50 → 54 (+4 net); intermediate pending_after_claim=55; duplicate pairs 0. Accepted SQLite hash and MAIN-001 acceptance support the aggregate checkpoint, but this pass did not reopen local SQLite. The intermediate after-claim value is not the final pending count and must not be added as another candidate total.
- Source totals and monitored subsets are distinct: configured guide registry 209 (110 communities + 99 profiles); inventory total 143 communities / 526 profiles; monitored subset 137 → 139 communities and 103 → 104 profiles.

### Exact terminal legacy /38 output read-back — supplementary, not a product increment
The existing Main kernel zigomaro/rkb-vk-comments-monitor, ID 154177798, version /38 reached official KernelWorkerStatus.COMPLETE (exit 0, timed_out=false). No new push/run was made in this window. This operation used the unchanged source: Notebook 282,422 bytes / SHA-256 cc9b8d00e174528c46b0a880bee7ed18dcad01dff04ecd42dae30f12ec2d4e95; metadata 735 bytes / SHA-256 79a4104f2189ebebd902f9acf3a1e77b352c5017a29c550386a176da581818ea. It is legacy evidence only and does not qualify as a value-bearing product iteration.
Official kaggle kernels output zigomaro/rkb-vk-comments-monitor exited 0 and downloaded the same-run output set and kernel log into .devcoveer/runtime-tmp/rkb-run001-v38-output-fde03c5a. Non-database artifacts re-read/hash-verified:

| Artifact | Bytes | SHA-256 |
|---|---:|---|
| run-receipt.json | 21,366 | 659032fa9cf4248d85c26f109bc7d37b7111e4f09b0bc2f33c768f417495f851 |
| triage-audit.json | 163,293 | cae8b0d9289096fe4b2c8583be4cf61b5f10f9e117cac92e6a27eb96456d0261 |
| preview-outbox.json | 62,189 | d897466d0457dc0ee62628b155c3e296b94105d18b899b6797bdcebb1fa3d45f |
| opencode-model-inventory.json | 164,043 | 86f9d34600440439d64ccdba8d181a8adfe59a1608478e8187292a968c6912a9 |
| rkb-vk-comments-monitor.log | 4,542 | d1d882ab57b514ac385bf0844aebad07768b998385d3b764c203154d9cc1448d |

All five above had changed_during_read=false. The receipt identifies inner run rkb-vk-monitor-20261230T105912Z, created 2026-12-30T11:28:19.193605Z, status=complete, candidate_count 7. The log matches the same run/source commit and records No VK comments or posts were sent.

### v38 stage counters
- Wall: 28 pages, 2,513 wall items fetched, 38 skipped, 28 new posts seen. Sample acquisition: 20/20 source samples; 13 profiles (60 sample posts) and 7 communities (35 sample posts); 95 crawler sample posts. posts_fetched_total=2,608 reconciles exactly to 2,513 wall items + 95 crawler sample posts by the source formula.
- Source triage: 20 attempted / 20 assessed / 0 errors; decisions exclude 10 / include 3 / review 7. Breakdown: profiles 13 (exclude 7 / include 1 / review 5); communities 7 (exclude 3 / include 2 / review 2).
- Post triage: 28 attempted / 28 assessed / 0 logical errors; decisions exclude 15 / keep 7 / maybe 6.
- Physical model ledger: 50 attempts = 48 inference_ok, 1 provider_free_limit, 1 invalid_json. Task type: 21 source attempts = 20 success + one quota rejection (for source context 2443721, then successfully retried with another configured zero-priced model); 29 post attempts = 28 success + one invalid JSON (post 1028, then successfully retried with another configured zero-priced model). All 20 source and all 28 post logical decisions completed. Two physical first-attempt failures did not produce logical source/post errors. Receipt errors=0 must not be interpreted as zero physical non-success attempts; the exact emitted field's intended scope remains to be pinned from its producer before treating it as a universal error counter.
- RKB: 24 planned queries, 0 actual CLI searches, 0 RKB-evidence model attempts. Across 28 post records: 15 not_applicable (15 initial excludes), 13 unavailable; no not_searchable/not_recorded rows. All 13 unavailable records are local_rkb_reader_not_bound. No RKB passages/source IDs are proven.
- Candidate stage: 7 rows enqueued / 7 shortlist records / 7 outbox candidates, all keep, high commentability, strong history relevance and anchor, explicit or implicit regional relevance, media_unverified=false. Pending queue: 50 before → 57 final (+7), matching seven enqueued rows at aggregate level. The receipt also emits intermediate candidate_queue_pending_after_claim=67; its relationship to final pending=57 (difference 10) is UNKNOWN without the protected SQLite checkpoint or a source-level derivation. Do not equate 67 with 10 additional candidates or infer ten claims.
- Source backlog: community pending 53→46 (-7), 7/7 acquired and triaged; profile pending 344→331 (-13), 13/13 acquired and triaged. Review-pending communities 13→15 (+2) equals two community reviews; profile review-pending 70→75 (+5) equals five profile reviews. Monitored subset communities 137→139 (+2) equals 2 selected; profiles 103→104 (+1) equals 1 selected. These aggregates reconcile by type without a new counter.
- No comments/posts were sent. OpenCode CLI was v2.7.0 in Kaggle; inventory reports 93 chat models and 9 zero-text-cost compatible text models; no API key or preexisting auth file was supplied in the clean signed-out environment.

### Explicit checkpoint read boundary for /38
- Official Kaggle output reported downloading vk-monitor.sqlite3 (3.14 MiB progress display) into the same output directory.
- Subsequent bounded DevCoveer project_probe file_stat and file_sha256 for that exact path were both denied with error.type=secret_path, message secret/config/database file is denied. Directory metadata omitted the SQLite file. Do not bypass this explicit database-file read boundary with shell/Python or another route. Exact local byte count/SHA and row-level checkpoint reconciliation for v38 remain UNKNOWN, despite the successful Kaggle CLI download message.
- The v37 checkpoint digest remains accepted evidence from MAIN-001; it must not be reused as a v38 digest.

### Metric dictionary / interpretation
| Metric family | Numerator / denominator and grain | Exact evidence / reconciliation | Status |
|---|---|---|---|
| Wall crawl | wall pages; fetched and skipped items | Receipt fields wall_pages, wall_items_fetched, wall_items_skipped; items are not established unique original posts. | VALID aggregate; no elapsed-time throughput denominator. |
| Sample acquisition | completed profile/community samples / attempts by source type; sample posts separately | crawler_profile_sample_attempts/completed/posts_fetched and crawler_community equivalents; v37 13/13 + 6/7, v38 13/13 + 7/7. | VALID; acquisition errors stay out of triage denominator. |
| Source triage | decision counts / successfully acquired source samples | crawler_*_triage_attempted/assessed/errors and per-decision fields; raw source_samples. | VALID logical grain. |
| Post triage | decision counts / post records attempted; logical final outcome | opencode_attempted/assessed/keep/maybe/excluded/triage_errors; raw audit post rows. | VALID logical grain; no gold labels, so no precision/recall/FNR. |
| Model ledger | physical request attempts / logical decisions, stratified by task_type/model/status | opencode_model_usage and request/success/quota counters; raw ledger entries. | VALID physical attempt grain; retries are not extra logical decisions. |
| RKB planning vs execution | planned query strings vs actual CLI invocations vs model evidence calls | rkb_queries_planned, rkb_search_requests, opencode_rkb_model_request_attempts; exact RKB screening reason/status. | VALID distinction; v37 20/0/0, v38 24/0/0. Runtime binding gap, not failed PostgreSQL search. |
| Candidate queue aggregate | enqueued / pending before→final after / preview outbox count | candidate_rows_enqueued, candidate_queue_pending_before/after, claimed_in_run, shortlisted_posts_saved, outbox IDs. | Aggregate net movement reconciles v37 +4 and v38 +7. Exact row-level insert/update/dedupe/carry-forward semantics await checkpoint join. |
| Intermediate queue after-claim | emitted candidate_queue_pending_after_claim snapshot | v37 55 then final54; v38 67 then final57. | UNKNOWN definition; not safe to treat as number claimed or added. |
| Generic errors | intended error population not explicit in accepted artifacts | v37 errors=9 alongside one acquisition error + eight logical post errors; v38 errors=0 despite two recoverable physical request failures. | Definition not proven; do not use as universal physical error total. |
| Checkpoint integrity | exact same-run DB bytes/hash and read-only state/row deltas | v37 accepted MAIN-001: 3,219,456 B / SHA 83b514... and integrity OK. v38 output downloaded but DevCoveer denied exact DB file stat/hash under secret_path. | v37 VALID; v38 digest/row-level delta UNKNOWN. |

### Proven runtime/code gap versus counter defect
- Exact /38 Notebook source identity remains 282,422 B / SHA-256 cc9b8d00e174528c46b0a880bee7ed18dcad01dff04ecd42dae30f12ec2d4e95; embedded monitor module SHA 18fba3b1c28268cd93f9d1d6256f91964711c466c3f269a91a44029fdd2c79cb; source commit 79f4010ca709f190078fbb9fc2dd221c2682c672.
- run_opencode_rkb_screening() checks globals().get(RKB_LOCAL_SEARCH); when not callable it returns unavailable / local_rkb_reader_not_bound before invoking a searcher. Exact deployed Notebook has no RKB_PG_SEARCH_CLI or tool.transform binding. Raw v37/v38 metrics confirm 0 actual CLI calls and the audit rows confirm the same unavailable reason. This is the known runtime integration gap owned by INT-001/shared CLI, not a metric-counter code patch and not a PostgreSQL failure.
- No exact field-level emitted-counter bug has yet been demonstrated beyond ambiguous errors and candidate_queue_pending_after_claim semantics. Do not move RKB-METRIC-002 to READY or dispatch a no-op implementation. Keep it DRAFT pending source-level proof; if the two ambiguous fields are already correct when their producers/checkpoint semantics are traced, METRIC-001 may close NO_CHANGE for counter code.
- FQO independent denominator/quality review remains outstanding. UR-025 is unchanged. No gold-label corpus was used, so no quality rates or false-negative claims are inferred.

### Remaining actions and disposition
1. Preserve exact v37/v38 artifact pins and this denominator dictionary in the cumulative baseline. Do not compare v37→v38 as causal model/filter improvement: inputs/time strata differ and Notebook source SHA is unchanged.
2. Obtain an independent FQO review of denominators/error-vs-physical-attempt semantics and confirm uncertain positives are not silently excluded. Keep Global Driver as sponsor; an executor/task claim is not a role transfer.
3. For candidate_queue_pending_after_claim, obtain an allowed authoritative producer definition or checkpoint-level evidence without bypassing the protected SQLite path. If no permissible evidence is currently available, keep UNKNOWN; do not add instrumentation/gates speculatively.
4. Keep RKB reader binding with the one-runtime integration task INT-001. The 0 actual calls / 13 unavailable in v38 are direct integration acceptance failures; they do not justify another unchanged Main run.
5. Keep RKB-METRIC-002 DRAFT until a specific counter defect and distinguishing changed-Notebook test are proven. No new Kaggle operation is authorized by this investigation itself.

**Window result:** material investigation progress; accepted-v37 raw outputs independently re-read and v38 exact terminal output/receipt/audit/outbox/log re-read; metric families and unresolved fields separated. RKB-METRIC-001 remains IN_PROGRESS for FQO review and the queue-intermediate definition. Notebook/code edits=0; tests not run (no code changed); no VK operations/writes; no provider invocation/spend by this window; no DB/Dataset/SQL writes; no credentials/controller/ACL mutation; no PR merge/deploy. Overall product goal remains open; goal_done=false.


## 2026-12-30 — this window's direct v37 verification detail

This window independently re-read (rather than relying only on prior packet citations) the accepted v37 JSON and Notebook bytes through Direct Ops in the exact `rkb-comment` project. Hashes and byte sizes matched the table above; all reads returned `changed_during_read=false`. The current Main source Notebook and the previously pulled /38 source Notebook both hash to `cc9b8d00e174528c46b0a880bee7ed18dcad01dff04ecd42dae30f12ec2d4e95`; no source delta exists between those two saved pulls.

**Concrete cross-file candidate join, newly re-verified in this window:** `preview-outbox.json` candidate IDs at lines 39, 148, 244 and 329 are respectively `vk:-220261025:528`, `vk:-222836872:1020`, `vk:896241201:46` and `vk:1185866:2424`. Exact matching owner/post pairs were found in `triage-audit.json` at the audit objects around lines 669–708, 1487–1528, 752–794 and 1254–1296. Every one has initial post decision `keep`, but each has `rkb_screening.status=unavailable` and `reason=local_rkb_reader_not_bound`. Thus the raw preview object count is four while product-qualified positive evidence-backed candidates in this v37 output are **zero**. This corrects any interpretation that `candidate_count=4` means four accepted product records.

**Exact source-level explanation, newly re-verified:** in Notebook cell 3, `RKB_SEARCH_BRIDGE` and `RKB_LOCAL_SEARCH` initialize to `None`. The existing helper `bind_rkb_local_search(...)` is capable of assigning the callable after initializing the reader, but the inspected v37 runtime path does not invoke that binding. `run_opencode_rkb_screening()` checks `globals().get("RKB_LOCAL_SEARCH")` and returns unavailable before it calls a search. Cell 4 then correctly increments planned queries from the `queries` list but increments actual search requests only from `searches`. No RKB backend call was made for those ten rows. This is a known integration gap under `RKB-INT-001`, not evidence of a wrong counter formula.

**Remaining distinction:** raw JSON and source are now independently re-read; the database checkpoint is not. Project-probe `file_stat` and `file_sha256` for `.rkb-main-readback-aadec318/vk-monitor.sqlite3` both returned the explicit `secret_path` denial. No alternate read path or permission bypass was attempted. Consequently the v37 intermediate queue counter `candidate_queue_pending_after_claim=55` versus final `candidate_queue_pending_after=54` remains UNKNOWN in meaning, even though candidate/outbox → audit identities are now reconciled.

No implementation packet was created: there is no proven independent metric-code defect. Keep RKB-METRIC-002 DRAFT; keep RKB-METRIC-001 IN_PROGRESS pending a permitted producer/checkpoint explanation for the intermediate queue count and independent FQO denominator review. No code/notebook change, test, Kaggle operation, provider call, database/SQL write, VK operation, cleanup, merge or deployment occurred in this window.


## 2026-12-30 — queue-counter producer semantics directly inspected

A second read-only source inspection followed the exact producer across the embedded `VK_MONITOR_SOURCE`, the Notebook runtime cell and the output cell. Inspection operations: `op_5128b3a25ae181cd8f71d81e` (queue functions), `op_5cc35caf598104a4858fc4e8` (source metric producer), `op_6d8be3753b72ea8dc2f9aa01` (Notebook cell call order). The existing temporary scripts were read-only and not modified.

Exact code path:
1. `enqueue_candidates()` at embedded module lines 1372–1388 uses `INSERT OR IGNORE` with `status='pending'`; it returns only the actual newly inserted row count.
2. `run_preview_cycle()` stores `candidate_rows_enqueued`, then reads `candidate_queue_pending_after` with `COUNT(*) WHERE status='pending'` at embedded lines 2627–2644. This is the pre-claim pending snapshot.
3. Notebook cell 5 then calls `claim_pending_candidates(handoff_request_key, ...)`, then `reserve_claim_for_preview(handoff_request_key)`, and separately stores `candidate_queue_claimed_in_run=len(claimed_candidates)`.
4. Only after these calls does cell 5 set `candidate_queue_pending_after_claim` from another `COUNT(*) WHERE status='pending'`.
5. In `claim_pending_candidates()` (embedded lines 1473–1563), before selecting the new batch, expired rows with `status='claimed'` and `lease_until<=now` are returned to `pending` (lines 1516–1532); then eligible pending rows are selected and marked claimed (1534–1559). `reserve_claim_for_preview()` (1565–1632) validates ownership and inserts preview effects but does not itself change queue status.

**Interpretation now source-proven:** `candidate_queue_pending_after_claim` is a *post lease-expiration reconciliation and current-claim pending snapshot*, not a claimed-row count and not expected to be monotonically lower than `candidate_queue_pending_after`. It can increase when returned expired claims outnumber the rows newly claimed in that request. The distinct `candidate_queue_claimed_in_run` is the actual number newly reserved for this preview. Therefore v37 `54→55` and v38 `57→67` do not by themselves prove counter arithmetic is wrong.

**Still UNKNOWN:** the exact per-run expired-claim rows, claim identities and any noncompliant-row reconciliation effects cannot be counted without the protected SQLite checkpoint, which the project probe denies as `secret_path`. Do not infer the number of expired leases from the aggregate delta. Keep that row-level decomposition explicitly UNKNOWN. No code change is warranted on the current evidence; `RKB-METRIC-002` remains DRAFT.


## 2026-12-30 — independent task-executor cross-check of quality denominators

**Task claim:** active Slack thread `C0C8RT9JB2P`, root `1798468236.395289`, claim `1798631869.247639`. The prior METRIC-001 substantive source addendum was `1798631232.998369` (11:47:12.998Z); the current thread had advanced through `1798631744.300739` (11:55:44.300Z) without a newer METRIC-001 claim. This window took over only the existing P0 INVESTIGATION task. It did not take Global Driver or FQO sponsor role and did not touch the fresh FIOO-005 host-probe investigation.

**Read-only sources re-read from canonical main:**
- This packet, blob `aa5ce40dac243f31415c9eccfe504f4775fb451d`.
- `docs/operations/tasks/RKB-EXP-001-four-mode-post-screening-calibration.md`, blob `c34a3a24937753fd0704a828e2bed18213efd2ef`.
- `docs/operations/tasks/RKB-EXP-003-owner-provided-post-corpus.md`, blob `e5fddef0858682d5e3ef97797d6709a3e8132914`.
- `docs/research/corpus-schema.md`, blob `fdaaa8d65649213350ac9618d95f2571b8c5398c`.
- Current canonical registry blob `98d754f3a875a8920130e7593980b226c95d5956`; product plan blob `8b718ade5e5e974639c944645d2d69274805f89a`.

### Quality-denominator findings

1. **The admissible gold denominator remains 0/30–50, not a measured zero-quality result.** The schema admits only a `verified_post` with a direct reproducible individual wall permalink, trusted native owner/post IDs, published/captured timestamps, source method and redacted source receipt, verified community identity, and the unmodified full `text_original`. `candidate_only` and `rkb_evidence_only` do not count.
2. **The existing canonical candidate sources do not meet that admission contract.** EXP-001 records 10 TeleMax snippets without individual locators/native IDs/full text; 28 Main triage-audit post rows without `original_text`; four v37 outbox full-text candidates from other communities; and no canonical gold-corpus file. The Main SQLite output remains uninspected because its exact `secret_path` read was denied; its contents remain UNKNOWN, not zero. EXP-003 therefore correctly requires a pre-existing, already-authorized 30–50-post export/receipt with a contiguous sequence manifest.
3. **Model dispositions are not ground-truth labels.** v37 has 28 logical post records (7 maybe / 9 exclude / 4 keep / 8 triage_error; 20 assessed); v38 has 28 logical post records (6 maybe / 15 exclude / 7 keep; 28 assessed). Without adjudicated labels, the exclude counts cannot be treated as true negatives, the keep counts cannot be treated as true positives, and maybe/error/unavailable outcomes cannot be silently converted into negatives. False negatives are consequently unobservable.
4. **Physical attempts do not supply a calibration denominator.** v37's 48 attempts (39 success / 9 quota rejections) and v38's 50 attempts (48 success / 1 quota / 1 invalid-json first attempt) belong to separate monitor/source/post triage workloads. They are not paired post×caller observations on the same verified corpus. EXP-001 records actual calibration invocations and generations as OpenCode 0, Gemini 0, Gemma 0; retries and calibration RKB CLI calls are also 0.
5. **Raw `keep` rows are not evidence-backed product candidates.** Across both runs, all 11 outbox records have `rkb_screening=unavailable`, reason `local_rkb_reader_not_bound`; actual RKB CLI calls were 0 and no passage/source IDs were returned. Their positive model disposition and UR-025-like properties do not meet the final product's requirement for real RKB evidence. Evidence-backed positive candidate count in these two output sets is therefore 0; this is not a claim that no suitable VK posts exist outside the inspected evidence.
6. **Quality metrics are NOT ESTIMABLE:** precision, recall, false-negative rate, stratified exclusion quality, shortlist precision, abstention/evidence-support rate, and paired per-caller latency/cost cannot be calculated from the present data. The denominator deficit is 30–50 qualifying records. Missing evidence is not a negative label.
7. **UR-025 remains unchanged:** `decision=keep`; `history_relevance=strong`; `historical_anchor=strong`; `regional_relevance=explicit/implicit/comparison`; `commentability=high`; `media_unverified=false`. No threshold, hard exclusion, provider winner or filter adjustment is supported.

### Reconciliation with metric-counter work

- The source addendum at Slack `1798631232.998369` establishes that `candidate_queue_pending_after_claim` is a post lease-expiration-reconciliation pending snapshot, not the claimed count; `candidate_queue_claimed_in_run` is separate. Exact expired-row identities remain UNKNOWN under the protected SQLite `secret_path` boundary and are not inferred from aggregate deltas.
- The generic emitted `errors` field still lacks a proven universal physical-attempt definition: v37 reports 9 with one acquisition error plus eight logical post errors, while v38 reports 0 despite two recoverable physical first-attempt failures. Do not treat it as a cross-stage physical failure total. Its exact producer/scope remains a bounded source-level UNKNOWN; no counter defect is demonstrated by these two samples.
- No implementation child is justified: keep `RKB-METRIC-002` DRAFT and `RKB-TUNE-001` DRAFT. No gold-label denominator or validated parameter hypothesis exists. The existing Main reader-binding gap belongs to INT-001, not a speculative instrumentation patch.

**Review boundary:** this is a separate task-executor cross-check of the source-backed denominators, not an FQO sponsor-role claim or formal FQO acceptance. FQO sponsor review remains outstanding. The task stays `IN_PROGRESS`; queue row identities and the generic `errors` producer/scope remain explicit UNKNOWNs. No code/notebook edit or test, no Kaggle operation, provider request/spend, VK operation, SQL/DB/Dataset write, secret/config read, controller/ACL mutation, PR merge or deployment occurred. Next safe METRIC-001 action is a bounded read-only trace of the existing `errors` producer if its exact source can be read without opening protected SQLite; do not retry the denied database path.


## 2026-12-30 — independent FQO denominator review and cross-run candidate identity

**Reviewer / scope:** FQO-only role and read-only contribution to this P0 investigation; START/TAKEOVER Slack `1798631929.546469`; FQO result Slack `1798632129.484629`. Global Driver, PG Steward and FIOO roles were not taken. No source, Notebook, database, provider, VK, or controller mutation.

**Exact input integrity:** The existing project readback files were re-read through project `rkb-comment`, cwd `/home/dev/projects/rkb-comment`; all requested bounded text chunks reported complete and untruncated, and file hashes matched the accepted pins:
- v37 `preview-outbox.json`: 24,285 bytes, SHA-256 `3a99fc7efaa581c816fced3a78341050ca2db75579f0a5a639dda33d16f9a7ce`.
- v38 `preview-outbox.json`: 62,189 bytes, SHA-256 `d897466d0457dc0ee62628b155c3e296b94105d18b899b6797bdcebb1fa3d45f`.

**Independent parse and reconciliation:**
- v37 JSON parsed successfully: `candidate_count=4`; all four records have `decision=keep`.
- v38 JSON parsed successfully: `candidate_count=7`; all seven records have `decision=keep`.
- Exact cross-run identity comparison used native `(owner_id, post_id)`, not source title or candidate order. Two exact identities repeat: `(-220261025, 528)` and `(1185866, 2424)`. Thus 11 outbox rows represent 9 distinct native post identities. The count 9 is only the deduplicated output set across these two runs; it is not a gold-label denominator or an estimate of distinct population coverage.
- All 11 rows contain original text and permalink. All are `commentability=high`, `history_relevance=strong`, `historical_anchor=strong`, explicit/implicit regional relevance and `media_unverified=false`. All 11 have `rkb_screening.status=unavailable`, `reason=local_rkb_reader_not_bound`. No row proves an actual RKB search, passage or source ID.
- The 9 deduplicated identities are from other profiles/communities; none is from the exact owner-targeted corpus source `«Это Кёниг, детка!»`. This does not establish that the wider source contains no qualifying posts; it only describes these emitted outbox rows.

**FQO determination:** The admitted owner-provided `verified_post` denominator remains `0/30–50`. No independently adjudicated labels or false-negative audit exist. Therefore precision, recall, false-negative rate, exclusion safety, shortlist precision and any reduction-in-unnecessary-model-calls claim remain NOT ESTIMABLE. The 4 / 7 per-run keep counts and 9 deduplicated cross-run output identities may be retained as descriptive operational counts only; model `keep` is not a gold label. UR-025 is unchanged. No filter, score, threshold, regex, hard-reject or pass-through change is supported. No METRIC-002 instrumentation defect is demonstrated; `RKB-INT-001` remains the separate owner of the unbound RKB reader integration.

**Next action / residual UNKNOWN:** Continue to preserve the row-level expired-claim/checkpoint decomposition as UNKNOWN because the SQLite file read is explicitly denied by the existing `secret_path` guard; do not bypass or repeat the unchanged denied probe. The FQO review contribution is complete. The overall METRIC-001 task remains IN_PROGRESS until its outstanding checkpoint-derived reconciliation/closure conditions are resolved through a sanctioned evidence route or an evidence-backed disposition. The separate corpus-calibration chain remains blocked on the already-authorized owner-provided 30–50 consecutive-post export plus continuity manifest. Product goal remains open.


## 2026-12-30 — direct source trace of the shared `errors` metric

**Window / ownership:** recurring task-goal job `92a1c19c-118a-4cf4-99b0-6c3c5de1a888`; task-only claim in active Slack thread `C0C8RT9JB2P`, root `1798468236.395289`, claim `1798632384.797619`. This window took only `RKB-METRIC-001` (P0 / INVESTIGATION), after the previous task-specific result `1798632060.261809` was older than five minutes and after the separate FQO role had been relinquished at `1798632225.254189`. No Global Driver, FQO, PG Steward or FIOO role was taken.

**Exact source identity and safe workspace state:**
- Project-scoped source: `rkb-comment`, cwd `/home/dev/projects/rkb-comment`, checkout HEAD `fade449786267f5f3a89d6b2dc627755f3076991`; tracked staged/unstaged files were empty. Existing readbacks and temporary scripts were untracked and preserved; no cleanup or overwrite occurred.
- Exact Main Notebook readback `.devcoveer/runtime-tmp/rkb-run001-v38-readback-fde03c5a/rkb-vk-comments-monitor.ipynb`: 282,422 bytes, SHA-256 `cc9b8d00e174528c46b0a880bee7ed18dcad01dff04ecd42dae30f12ec2d4e95`, `changed_during_read=false` at 2026-12-30T12:07:48.962992Z. Other independently retained source readbacks returned the same SHA.
- Existing read-only source inspector `.devcoveer/runtime-tmp/rkb-metric-queue-semantics-readonly.py`, SHA-256 `8a860ea8fe337fa92579329a5e37e5a06960294ca0f320796eb071a30ed09fdd`, was read before execution. DevCoveer operation `op_e03bb2c43084b7d1ed992634` completed exit 0 in 230 ms. It parses the pinned Notebook's embedded `VK_MONITOR_SOURCE` with Python AST and prints the relevant producer/call-order source. No SQLite file is opened.
- Existing read-only raw-artifact analyzer `.devcoveer/runtime-tmp/rkb-metric-producer-readonly.py`, SHA-256 `ca9e3ccf82f06420a276b0d62deaddda06a4eb430f81bc018e25a97707d62bef`, completed as operation `op_ff15d67d5f02847ebd9ebd79`, exit 0 in 169 ms. It reads only the preserved v37/v38 JSON/log artifacts and emits their existing byte/hash pins and metric fields.

### Source-proven producer scope

The field is initialized once as `errors: 0` in `run_preview_cycle` (embedded module line 2363), then incremented by several distinct paths:

1. **Monitored-wall post triage** — `sample_wall` increments `opencode_triage_errors` for `TriageUnavailable` at lines 2188–2193. It increments the shared `errors` only for `provider_free_limit`, or `opencode_invalid_output` / `invalid_json` when `retry_after_ms is None` (lines 2194–2199). Other triage failures stop that stage and set a stop reason without incrementing this field.
2. **Crawler discovery API** — a non-rate-limit, non-privacy `VKAPIError` increments `errors` at line 2457. Rate-limit errors stop the stage; privacy errors increment `blocked`, not `errors` (lines 2449–2457).
3. **Crawler source triage** — every `TriageUnavailable` increments `source_triage_errors`; only `provider_free_limit` also increments shared `errors` and continues (lines 2501–2518). Other reasons set a stop reason without a shared-`errors` increment.
4. **Crawler source-sample acquisition API** — a non-rate-limit, non-privacy `VKAPIError` increments shared `errors` and the stage-specific `crawler_{key}_sample_errors` (lines 2521–2532). Rate-limit and privacy outcomes follow separate stop/blocked paths.
5. **Monitored-wall API** — a non-privacy `VKAPIError` increments shared `errors` at line 2621; privacy increments `blocked` instead. The caller merges the per-wall `opencode_triage_errors` and `errors` into the run aggregate at lines 2578–2589.

**Interpretation:** `errors` is a mixed aggregate of selected terminal/non-retryable triage outcomes and selected non-rate-limit/non-privacy VK API error events across discovery, source sampling and monitored-wall acquisition. It is not a count of physical model generations/attempts, not a complete count of all failures, and not a stage-specific post-triage count. Recoverable first-attempt model failures are not counted if the logical operation succeeds; rate-limit stop outcomes and privacy blocks are tracked separately. Stage-specific counters and `stop_reason` are the appropriate evidence for per-stage analysis. The source defines its present behavior; no arithmetic or producer defect is demonstrated. Treat the field as a legacy mixed failure-event aggregate, not as a universal error total.

### Reconciliation to accepted raw observations

The analyzer re-read the saved raw receipt/audit/outbox/inventory/log files, recomputed their size/SHA-256 and parsed the metric fields; it made no runtime or database calls.

- **v37** — run `rkb-vk-monitor-20261227T163630Z`, receipt `partial`: `errors=9`, `opencode_triage_errors=8`, `source_triage_errors=0`; 48 physical model attempts (39 successful, 9 quota rejections); 28 logical post audit rows. Raw file hashes remain those already pinned in this packet: receipt `ddd2e93ce5964ec302ec6cdd2694961e20577205378242cf87df1a68ad18f4f3`, audit `59384b8253313609aa3dc57d4bff107442d19c0416e3140febd39a7591af6dcd`, outbox `3a99fc7efaa581c816fced3a78341050ca2db75579f0a5a639dda33d16f9a7ce`.
- **v38** — run `rkb-vk-monitor-20261230T105912Z`, receipt `complete`: `errors=0`, `opencode_triage_errors=0`, `source_triage_errors=0`; 50 physical model attempts (48 successful; one quota rejection and one invalid-JSON first attempt were retried/recovered); 28 logical post audit rows. Receipt SHA-256 `659032fa9cf4248d85c26f109bc7d37b7111e4f09b0bc2f33c768f417495f851`, audit `cae8b0d9289096fe4b2c8583be4cf61b5f10f9e117cac92e6a27eb96456d0261`, outbox `d897466d0457dc0ee62628b155c3e296b94105d18b899b6797bdcebb1fa3d45f`.

These observations are consistent with the source contract: recoverable physical attempts do not have to change the shared aggregate, while only selected terminal triage/API outcomes do. v37's nine shared errors and eight post-triage errors leave one additional event in the mixed aggregate; this source trace does not assign that event to a particular API path without an independent item-level log join.

### Decision, remaining boundary and next action

- No `RKB-METRIC-002` child or code change is justified by this finding. The generic field is semantically broad, but its source behavior is now identified and stage-specific counters exist; no field-level arithmetic defect is proven. Keep `RKB-METRIC-002` and `RKB-TUNE-001` DRAFT; keep UR-025 unchanged.
- The independent FQO denominator review is now formally complete (FQO result/relinquish Slack `1798632129.484629` / `1798632225.254189`), as recorded in the preceding packet section. This source-trace window did not take or accept the FQO role.
- **Still UNKNOWN:** exact per-run expired-claim row identities and their contribution to the queue/candidate join. The only observed SQLite checkpoint route remains explicitly denied as `secret_path`; do not repeat or bypass it. This window performed no SQLite read, Kaggle operation, provider call, VK operation, database/SQL/Dataset write, secret/config read, code/Notebook edit, test, PR merge or deployment.
- **Next safe action:** search existing already-published, redacted, non-SQLite receipt/output surfaces for a sanctioned row-level queue/claim reconciliation. If no such receipt exists, preserve row-level identities as UNKNOWN and determine an evidence-backed disposition with the task sponsor; do not invent a child task or reattempt the protected checkpoint route. Task remains `IN_PROGRESS`; product goal remains open.


## 2026-12-30 — bounded search of existing redacted non-SQLite queue/claim outputs

**Window / ownership**
- Recurring task-goal Launcher job: `493d0cf5-34c9-46ea-b8aa-d503236a794a`; lane `tasks`.
- Selected task: `RKB-METRIC-001` — `INVESTIGATION / P0 / IN_PROGRESS`, the highest-priority immediately executable metric branch. The kernel-selection chain `INT-000 → Product Value Owner choice → INT-001` remains externally gated; FIOO and Global Driver had completed/relinquished their current scoped windows, and FQO's independent denominator review was complete. The separate `EXP-003` branch remains blocked on the already-authorized owner corpus export.
- Current canonical routing at selection: registry blob `8529edc57a6fb418ace9a5d14b06f7bbe86aaf70`; Product Completion Plan blob `474445622f4751c6b0c90b1b9d79bbf6ff79ee24`; lifecycle blob `5b71de30ce568eb86cdac24c49dd00c4f5df4276`; first Handoff override blob `73de4466c28641b564e9163279f2b4ef6c966c93`; selected packet base blob `b48b4ca7cc275e7682bddf59b651ecb06337b2e5`.
- Prior task-only claim/result: Slack `1798632384.797619` / `1798632813.686509`. No newer METRIC-001 claim or heartbeat appeared before this window's claim. Exact prior Launcher job `92a1c19c-118a-4cf4-99b0-6c3c5de1a888` returned `Job not found`; under the current owner directive this is attempt-level evidence, not proof of delivery/non-delivery and not a reservation. Current task claim posted after both ownership and executability gates at Slack `1798633941.757619`.
- No role takeover was made. FQO review result/relinquish is recorded at Slack `1798632129.484629` / `1798632225.254189`; FIOO scope result/relinquish at `1798633281.554039`; Global Driver graph result/relinquish at `1798633496.011469`.

**Execution, in chronological order**
1. At `2026-12-30T12:32:03.151944Z`, read-only DevCoveer project probe with exact `project=rkb-comment` confirmed `cwd=/home/dev/projects/rkb-comment`, checkout HEAD `fade449786267f5f3a89d6b2dc627755f3076991`, tracked staged/unstaged paths empty, and preserved untracked readbacks/scripts. Tracked workspace digest: `968b30822846767a1e2667e714045270efa16a4147f60468d6586e872e0f0930`. No cleanup or file write.
2. The complete bounded directory inventory showed the preserved v37 output set at `.devcoveer/runtime-tmp/main-outputs-readonly-20261230T0153EET/` (receipt, audit, outbox, model inventory, log); the v38 output set at `.devcoveer/runtime-tmp/rkb-run001-v38-output-fde03c5a/` (same five non-SQLite outputs plus a separate SQLite file); and duplicate v37 surfaces at `.rkb-main-readback-52928616/`, `.rkb-main-readback-aadec318/` and `.rkb-draft001-readback/`. Only metadata/listing was performed on the directories. The SQLite file was not opened, hashed, searched, copied or otherwise read.
3. At `2026-12-30T12:32:28.416150Z`, searched the exact v37/v38 receipt files for `candidate_queue_pending_after_claim`: v37 has aggregate value `55` (receipt SHA-256 `ddd2e93ce5964ec302ec6cdd2694961e20577205378242cf87df1a68ad18f4f3`); v38 has `67` (receipt SHA-256 `659032fa9cf4248d85c26f109bc7d37b7111e4f09b0bc2f33c768f417495f851`). Searches for `expired claim lease_until` across both run receipts/logs and `claim_id claimed_at lease_until pending_after_claim` across both outboxes/audits returned no matches; both scans completed with zero skipped files and `changed_during_read=false`.
4. Read the prior bounded inspector scripts without executing or modifying them: `.devcoveer/runtime-tmp/rkb-metric-queue-claim-readonly.py` (SHA-256 `06baecc2dc27ac74314a84b1f339e184eaeac0fdc2e0b9e06e6193e5a65f5df5`) and `.devcoveer/runtime-tmp/rkb-metric-producer-readonly.py` (SHA-256 `ca9e3ccf82f06420a276b0d62deaddda06a4eb430f81bc018e25a97707d62bef`). The first reads source functions from the pinned Notebook; the second reads only JSON/log outputs. No SQLite access was made.
5. At `2026-12-30T12:33:37.348278Z`, extended the bounded checks to the duplicate preserved readbacks. Both duplicate v37 receipts independently contain the same aggregate `pending_after_claim=55` and the same v37 receipt SHA. Search for `lease_until claim_id claimed_at expired_claim` across all 10 identified non-SQLite readback receipt/log/outbox/audit files returned no matches; complete scan covered 554,397 bytes, skipped 0, and reported `changed_during_read=false`.
6. The bounded scan therefore exhausted the currently identified preserved non-SQLite output/readback surfaces, but did not prove absence from every possible external store. No row-level claim/lease receipt, claim identity or checkpoint-derived join was found. The existing source-level interpretation remains unchanged: `candidate_queue_pending_after_claim` is a post lease-expiration-reconciliation pending snapshot, while `candidate_queue_claimed_in_run` is the distinct current-run claim count. Aggregate deltas do not identify which claims expired.

**Decision and evidence limits**
- Exact expired-claim row identities and their contribution to the queue/candidate join remain **UNKNOWN**. No row identities were inferred from aggregate deltas. The only observed checkpoint inspection route remains explicitly denied as `secret_path`; it was not repeated or bypassed.
- No counter arithmetic/producer defect was demonstrated. Existing source establishes the pending-after-claim semantics; the shared `errors` field has already been traced as a mixed selected terminal triage/API error aggregate rather than physical model-attempt count. No `RKB-METRIC-002` child, code change, parameter-tuning task or changed Notebook run is warranted by this evidence. Keep `RKB-METRIC-002` and `RKB-TUNE-001` DRAFT; preserve the protected checkpoint facts as UNKNOWN.
- Because the packet's prior next action explicitly calls for an evidence-backed disposition with the task sponsor when no sanctioned receipt exists, this window does **not** self-accept terminal `NO_CHANGE` or change the task lifecycle. `RKB-METRIC-001` remains `IN_PROGRESS` pending sponsor disposition on whether the protected row-level checkpoint join is an accepted explicit UNKNOWN for G1 closure. This is a task-level acceptance boundary, not permission to retry the denied route.
- No code, Notebook, tests, Kaggle push/run, provider call/spend, VK read/write, SQL/DB/Dataset write, secret/config read, controller/ACL mutation, PR/branch/merge/deployment or untracked-file cleanup occurred.

**Next action**
- Global Driver sponsor records the evidence-backed disposition for the protected row-level join: either preserve it as UNKNOWN under the current product boundary and accept the remaining metric contract, or identify a new already-supported redacted receipt source. No owner decision is needed for any action already authorized; the current window has exhausted the identified non-SQLite output surfaces.
- Continue other actionable P0/P1 product branches in subsequent windows; do not make this unresolved protected fact the only next action for the entire product graph. Overall product and task-goal lane remain open; `goal_done=false`.


## 2026-12-30 — sponsor disposition: NO_CHANGE; protected queue-row identities remain UNKNOWN

**Window / ownership:** Launcher job `70a11aaa-f662-488a-ab2b-b3c7571d7c0a`, lane `comments`, desktop/Маяк, TASK mode; Global Driver START `1798634963.023789`; task-only METRIC-001 takeover `1798634964.849209`; active Slack root `1798468236.395289`. Previous METRIC task result `1798634156.036699` was >5 minutes old. Separate EXP-003 claim `1798634493.554589` was fresh and untouched.

**Evidence and decision:** v37 (`rkb-vk-monitor-20261227T163630Z`, PARTIAL) and terminal v38 (`rkb-vk-monitor-20261230T105912Z`, COMPLETE, unchanged-source legacy observation) stage counters and logical/physical grains are reconciled. The direct Notebook source trace shows shared `errors` aggregates selected terminal/non-retryable triage outcomes and selected non-rate-limit/non-privacy VK API events across stages; it is not a physical model-attempt counter or complete error count. No arithmetic or producer defect was demonstrated. FQO review is complete: 11 output rows / 9 distinct native identities, all RKB-unavailable; the verified_post gold denominator remains 0/30–50, so precision/recall/FNR and exclusion safety are NOT ESTIMABLE; UR-025 is unchanged.

Queue source semantics: `candidate_queue_pending_after_claim` is the post lease-expiration-reconciliation pending snapshot (v37 55; v38 67), distinct from `candidate_queue_claimed_in_run`. The bounded scan covered all 10 identified non-SQLite v37/v38 receipt/log/outbox/audit surfaces (554,397 bytes, zero skipped) and found no per-row `claim_id`, `claimed_at`, `lease_until` or expired-claim receipt. Exact expired-claim identities and checkpoint-derived queue/candidate join remain **UNKNOWN**. The only observed SQLite inspection route is denied as `secret_path`; it was not retried or bypassed. Product Completion Plan G1 explicitly allows unresolved protected-checkpoint facts to remain UNKNOWN.

**Sponsor acceptance:** close `RKB-METRIC-001` as `NO_CHANGE` for the bounded component metric contract. This does not claim that protected row identities are known and does not accept final integrated-runtime G1 or the full product. No `RKB-METRIC-002` defect or `RKB-TUNE-001` parameter hypothesis is warranted. Revalidate metric definitions in same-run evidence after PIPE-001's single runtime is selected and integrated.

No code/tests/Notebook/Kaggle push or run, provider spend, VK read/write, SQL/DB/Dataset write, credential/secret/controller/ACL mutation, PR/branch/merge/deployment or workspace cleanup occurred. No child Launcher was created because this is an INVESTIGATION sponsor-acceptance task. Product goal remains enabled; `goal_done=false`.
