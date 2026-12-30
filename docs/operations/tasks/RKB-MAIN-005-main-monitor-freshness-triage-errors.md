# RKB-MAIN-005 — Main monitor freshness and non-quota triage-error investigation

**Task ID:** RKB-MAIN-005  
**Problem Key:** `main.monitor.freshness-and-triage-errors`  
**Task type:** INVESTIGATION  
**Priority:** P0 — the Main monitor/crawler is the upstream production intake for the comment pipeline.  
**Status:** IN_PROGRESS — Global Driver sponsor-owned investigation in recurring window `b66e376b-3be9-4224-af48-6f508a34a06a`; latest role START Slack `1798589729.312769`; latest recorded window result/readback Slack `1798589949.786089`.  
**Role sponsor:** Global Driver (product-value owner for Main monitor/crawler and integrated product acceptance).  
**Canonical repository:** `onedayonemasterpiece/rkb-comment`, default branch `main`.

## Owner-relevant result

The Main monitor/crawler must keep producing fresh, inspectable post intake and triage results. A Kaggle provider status of COMPLETE is not sufficient when the inner run is PARTIAL and every published output is stale. The owner needs a verified reason for the stale output and the eight triage errors, plus a safe next action that does not launch an unchanged Notebook.

## One primary question

Why has Main kernel `154177798` not produced a newer successful/accepted monitor result since 27 December 2026, and what is the smallest evidence-backed change or runtime action that restores fresh, independently verifiable post-monitor progress without reopening superseded PG-local architecture?

## Observed evidence and concrete gap

Official DevCoveer Kaggle CLI readback on 2026-12-30, every command using `project=rkb-comment`, returned profile `zigomaro`, cwd `/home/dev/projects/rkb-comment`, exit 0:

- `kernels status zigomaro/rkb-vk-comments-monitor` → `KernelWorkerStatus.COMPLETE`.
- `kernels files ... --page-size 200` returned exactly five outputs, all created 2026-12-27 16:36 UTC: `opencode-model-inventory.json`, `preview-outbox.json`, `run-receipt.json`, `triage-audit.json`, `vk-monitor.sqlite3`. No later output/checkpoint was listed.
- `kernels logs ...` identified inner run `rkb-vk-monitor-20261227T163630Z`, source commit `79f4010ca709f190078fbb9fc2dd221c2682c672`, embedded `vk_monitor.py` SHA-256 `18fba3b1c28268cd93f9d1d6256f91964711c466c3f269a91a44029fdd2c79cb`, OpenCode v2.6.7 / `opencode/big-pickle`.
- Same run recorded 28 post decisions: 7 maybe, 9 exclude, 4 keep, **8 triage_error**; 19 source samples: 7 exclude, 3 include, 9 review; 4 candidates. It explicitly reported zero VK posts/comments sent.

The prior accepted RKB-MAIN-003 NO_CHANGE covers the exact v37 quota-path behavior only. It does not explain away the eight triage_error records or prove fresh monitor progress. RKB-MAIN-004 is accepted supporting code only (PR #12 remains open/unmerged) and is not a Main Notebook/runtime acceptance. RKB-MAIN-002 is SUPERSEDED; no second Main-side PostgreSQL/Dataset consumer is permitted.

## Required investigation

1. Read the current Main task packet, v37 notebook/source pins, runtime contract and current Handoff override. Reconcile only the exact kernel/version/run/output named above.
2. Extract and classify each of the eight `triage_error` records by exact error/status/reason and affected stage. Separate provider quota, invalid model output, schema/parsing, timeout, RKB evidence call and local runtime errors. Do not infer a common cause from the aggregate count.
3. Establish whether the crawler/source-collection stage advanced independently of model screening; report exact post/source cursor and item counts only when supported by the run/checkpoint artifacts.
4. Reconcile the current Notebook SHA, executable embedded source SHA, source commit, Main-004 accepted plugin blobs and the exact installed OpenCode 2.6.7 API/runtime. Identify whether the accepted plugin is actually integrated into the executable Main Notebook; do not infer integration from PR #12 alone.
5. Explain the current result freshness and qualifying-run requirement. Distinguish a changed, tested Notebook candidate from an unchanged/no-op push. Do not push/run unchanged source unless an explicit current owner directive defines that as a qualifying run and its exact intent is recorded.
6. Determine the cheapest safe next discriminator. If a concrete code defect exists, create one narrowly scoped implementation child with a distinguishing test and exact source/Notebook pins. If no production change is warranted, close this investigation as NO_CHANGE with evidence and the exact external/runtime blocker.
7. Keep the Main monitor/crawler separate from the single PG Lab data plane in kernel `155273942`. Do not reintroduce a Main-local PG instance, local Dataset copy, MCP/HTTP bridge or alternate search backend.

## Hypotheses, counterargument and cheapest discriminator

- **Hypothesis:** Main is stale because no changed, tested Notebook candidate and launch intent were produced after M004 was accepted as supporting code; the eight triage errors may represent a separate non-quota failure class.
- **Strongest counterargument:** the latest status/files/logs may already be superseded by a fresh source/runtime update, or the errors may be explained by existing, correctly handled per-item failures rather than a production defect.
- **Cheapest discriminator:** compare the exact current Main Notebook/source pins and the per-item `triage_error` audit against the latest official same-kernel output/checkpoint readback. Do not perform a no-op push/run as a substitute for this evidence.

## Deliverables

- A per-error table for all eight triage_error items, with exact cause/status evidence and whether retry/recovery is already supported.
- A source/run/output freshness matrix with exact Notebook, embedded-source, source-commit and runtime pins.
- A conclusion on crawler progress independent of screening errors.
- A decision: one justified child packet with a distinguishing test, or evidence-backed NO_CHANGE with the precise remaining blocker.
- A short Main acceptance checklist for a fresh qualifying run and output/checkpoint readback.

## Non-goals and safety

- No changes to UR-025, filter thresholds, quota policy or the accepted v37 per-item failure handling without a demonstrated defect.
- No PG Lab kernel `155273942`, shared CLI, Dataset, PostgreSQL, DB or SQL changes.
- No provider requests/spend, secret or raw environment reads, controller/ACL changes.
- No VK writes/comments/posts/replies.
- No unchanged/no-op Notebook push/run, PR merge or deployment.
- Preserve all existing dirty/untracked workspace contents; use only the exact `rkb-comment` project and authenticated Kaggle profile `zigomaro`.

## Closure criteria

DONE only when the exact cause(s) of stale output and each triage_error are established, crawler-progress evidence is reconciled, and all warranted follow-up implementation tasks are registered. Use NO_CHANGE only if exact evidence proves the current implementation already handles the observed failures and no runtime correction is justified. A provider kernel status COMPLETE or an old run receipt alone is not closure.

## Devserver simplicity

This is a read-only investigation first. It must not manufacture a Notebook edit or a second data plane. Any implementation child must identify the user-visible failure, exact root component, one distinguishing test, allowed paths and what is deliberately not added, and must read:
https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md

## Current investigation handoff — 2026-12-30

- Current Global Driver window/job: `b66e376b-3be9-4224-af48-6f508a34a06a`; START Slack `1798589729.312769`; its recorded readback/result is Slack `1798589949.786089`.
- Additional official same-kernel read-only readback in the owner-requested gap review is recorded in Slack `1798590223.393039` and above; it reproduced the same five output timestamps and inner run identity.
- This is investigation-only continuity. No implementation executor, Main/PG Notebook edit, Kaggle push/run/cancel, Dataset/DB/SQL mutation, provider request, secret/controller change, VK write, PR merge or deployment was performed by this review.


## 2026-12-30 — terminal investigation result (NO_CHANGE for Main monitor code)

**Disposition.** `RKB-MAIN-005=NO_CHANGE` for the Main monitor/crawler code scope. The Main output is stale because no later run/output is evidenced and there is no qualified, working RKB integration candidate to launch. The eight post-level errors are explained by the existing per-item OpenCode free-quota exhaustion handling; they are not eight crawler failures. The separate Main→PG-Lab integration boundary remains OPEN under the already registered `RKB-PIPE-001`. This disposition does not close Main product acceptance or the overall goal.

### Exact classification of all eight post triage errors

Source: existing output bundle `.devcoveer/runtime-tmp/main-outputs-readonly-20261230T0153EET/triage-audit.json`, SHA-256 `59384b8253313609aa3dc57d4bff107442d19c0416e3140febd39a7591af6dcd` (8, `triage_error` records); matching `run-receipt.json`, SHA-256 `ddd2e93ce5964ec302ec6cdd2694961e20577205378242cf87df1a68ad18f4f3`.

| # | VK owner_id / post_id | Source type | Exact permalink | Triage reason |
|---:|---|---|---|---|
| 1 | -223375606 / 3479 | guide_project | https://vk.com/wall-223375606_3479 | `provider_free_limit` |
| 2 | 2515139 / 6081 | guide_personal | https://vk.com/wall2515139_6081 | `provider_free_limit` |
| 3 | -224363824 / 6198 | organization_with_tours | https://vk.com/wall-224363824_6198 | `provider_free_limit` |
| 4 | 2731822 / 394 | guide_personal | https://vk.com/wall2731822_394 | `provider_free_limit` |
| 5 | -224486371 / 68 | guide_project | https://vk.com/wall-224486371_68 | `provider_free_limit` |
| 6 | 3028347 / 3933 | guide_personal | https://vk.com/wall3028347_3933 | `provider_free_limit` |
| 7 | -224493080 / 696 | organization_with_tours | https://vk.com/wall-224493080_696 | `provider_free_limit` |
| 8 | 3090615 / 6897 | guide_personal | https://vk.com/wall3090615_6897 | `provider_free_limit` |

Every record has `decision=triage_error`, `reason=provider_free_limit`, and `retry_after_ms=null`. The physical model-attempt ledger totals 48 attempts: 39 `inference_ok`, 9 `provider_free_limit`; task types were 29 post and 19 source attempts. Therefore there are 8 logical post errors and 9 physical quota rejections; these counts must not be conflated. The separate source-triage counters show **0 profile errors / 13 profile sample attempts** and **0 community errors / 6 community sample attempts**. The run did not record VK rate limiting (`vk_rate_limited=false`). No timeout, invalid JSON, schema, RKB CLI or PostgreSQL error is identified as the cause of these eight rows.

### Crawler progress, independent of post screening

The same run completed 28 monitored wall pages and fetched 2,512 wall items (37 skipped). Crawler sampling fetched 90 posts (60 profile + 30 community) and assessed 19 source samples (7 exclude / 3 include / 9 review; zero source triage errors). Monitored source counts advanced communities 137→139 and profiles 103→104. Pending candidate queue moved 50→54. This disproves the hypothesis that the crawler as a whole stopped: wall collection and source sampling progressed; quota exhaustion affected post screening items.

RKB evidence was a separate gap in the same run: 20 queries planned, **0 actual RKB CLI search requests**, 0 OpenCode RKB-evidence model attempts; screening status counts were `not_applicable=9`, `not_recorded=8`, `not_searchable=1`, `unavailable=10`. The `unavailable` group is recorded as `local_rkb_reader_not_bound`, not a failed PostgreSQL search. The 8 quota-rejected rows and the 10 unavailable RKB-screening rows are separate categories.

### Current Main executable artifact and integration boundary

- Current pulled Main Notebook: `rkb-vk-comments-monitor.ipynb`, SHA-256 `cc9b8d00e174528c46b0a880bee7ed18dcad01dff04ecd42dae30f12ec2d4e95`, 282,422 bytes; current metadata file SHA-256 `79a4104f2189ebebd902f9acf3a1e77b352c5017a29c550386a176da581818ea`.
- The Notebook has six cells. Its existing `run_opencode_rkb_screening()` checks `globals().get("RKB_LOCAL_SEARCH")` and returns `unavailable / local_rkb_reader_not_bound` when it is not callable; this is the exact current root for that status. The cell config sets a clean signed-out OpenCode HOME/workdir but does not register `rkb-search`, `tool.transform` or `RKB_PG_SEARCH_CLI`. Complete file searches found no such plugin/tool/CLI binding.
- Main kernel metadata has `kernel_sources=[]` and no `zigomaro/rkb-pg-checkpoints` Dataset input. The latest Dataset-backed PostgreSQL/CLI and accepted OpenCode v2.7.0 same-turn proof belong to the separate PG Lab kernel `155273942`; they do not prove that the Main kernel shares its process, filesystem, socket or mounted database.
- Main-004 remains supporting code only: PR #12 is OPEN/non-draft/unmerged at head `b30f61de30f94c252bd37225432c92ee47c5179f`, base SHA `aef2f6034a51048db47b4c85efad8574e5a92d71`, mergeable=false, exactly three plugin/test/fixture paths. Its native plugin spawns a local CLI child, but Main has no `scripts/production/rkb_pg_search_cli.py`. The only file under Main's current `scripts/production` is the old `rkb_opencode_mcp_server.py` MCP prototype, which is not an allowed integration route and is not the shared CLI.
- Consequently, porting PR #12's plugin alone into Main would still leave its required CLI child/data plane absent. Adding a local PG instance/Dataset consumer, copying the DB/CLI bundle, using Main `kernel_sources`, or creating an MCP/HTTP/cross-kernel bridge would contradict current owner boundaries. No evidence of an already supported Main→PG-Lab handoff was found in the current Main Notebook/metadata or project source inspected here.

### Conclusion and next action

No Main Notebook code child or push/run is justified by this investigation. The crawler already progresses; all eight classified post errors are existing item-local free-quota outcomes; and the RKB screening gap cannot be fixed by a Main-only plugin port while the shared CLI/database remain in the separate PG Lab kernel. A no-op push/run would leave the exact blocker unchanged.

The actual unresolved integration decision is already covered by `RKB-PIPE-001`, requirement 15: identify the *existing supported* Main-kernel → PG-Lab artifact/handoff and its identity/freshness/completeness/failure semantics, without assuming shared runtime resources and without inventing a transport. That task's exact original Launcher job `45f253a2-22a3-490e-b218-bb7a54dfd1a7` remains `needs_review` / execution UNKNOWN / no chat ID; it must not be resent or blindly continued. The next Global Driver action is to continue the existing PIPE-001 investigation from that attempt's exact evidence and determine whether an already supported handoff exists. Until that is established, Main remains **BLOCKED / not RUN-READY** for same-turn RKB integration and must not be pushed unchanged.

**Safety/result:** no Notebook, kernel, Dataset, DB, SQL, provider, credential, controller, VK or PR mutation; no provider request, test pass or runtime acceptance claimed. Main-005 is closed as an evidence-backed `NO_CHANGE` investigation only; `goal_done=false`.


## Metric clarification — community sample acquisition vs source triage

The receipt's counters distinguish source acquisition from model triage:
- Profile samples: 13 attempted, 13 completed, 0 acquisition errors; 13 triage attempts, 0 triage errors.
- Community samples: **7 attempted, 6 completed, 1 acquisition error**; the 6 completed samples had 6 triage attempts and 0 triage errors.
- Total fetched crawler sample posts remained 90 (60 profiles + 30 communities); 19 source samples reached model triage, with 0 source-triage errors.

Therefore “source triage errors 0/19” is correct, but it does not mean every source acquisition succeeded. The single community acquisition error is separate from the eight post-level `provider_free_limit` triage errors and does not change the NO_CHANGE decision for Main monitor code.
