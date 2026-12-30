# RKB-METRIC-001 — Reconcile existing runtime metrics and identify concrete instrumentation/debug work

**Task ID:** RKB-METRIC-001  
**Problem Key:** metrics.stage-counter-integrity-and-denominators  
**Normalized problem:** Existing Main run reports contain useful counts, but their counters/denominators are not fully reconciled to raw same-run artifacts, so throughput, errors and candidate yield can be misclassified.  
**Task type:** INVESTIGATION  
**Priority:** P0  
**Status:** IN_PROGRESS — accepted v37 JSON outputs and Notebook source have been directly re-read/hash-verified, and v38 terminal readback metrics are preserved as supplementary evidence. Remaining open work is the checkpoint-derived queue/candidate join under the explicit secret_path read boundary plus independent FQO denominator review.  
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
