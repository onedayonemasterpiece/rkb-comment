# RKB-METRIC-001 — Reconcile existing runtime metrics and identify concrete instrumentation/debug work

**Task ID:** RKB-METRIC-001  
**Problem Key:** metrics.stage-counter-integrity-and-denominators  
**Normalized problem:** Existing Main run reports contain useful counts, but their counters/denominators are not fully reconciled to raw same-run artifacts, so throughput, errors and candidate yield can be misclassified.  
**Task type:** INVESTIGATION  
**Priority:** P0  
**Status:** IN_PROGRESS — task claimed in the 2026-12-30 recurring window; preliminary reconciliation from already accepted v37 evidence is recorded below. Raw-byte/source re-verification remains open.  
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
