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
