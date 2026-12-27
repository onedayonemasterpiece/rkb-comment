# RKB-PG-002 — Independently validate Stage-C package inclusion closure

**Task type:** INVESTIGATION    
**Problem Key:** `pg.stagec.package-closure`  
**Normalized problem:** Determine whether the PG Stage-C package can safely exclude source files without breaking real relative/lazy imports or weakening the exact source-hash contract.  
**Recognition clues:** AST/import closure; package pruning; missing relative/lazy imports; 252-file source manifest.

**Priority:** P1 (independent contributor review; does not displace either overdue Notebook P0)  
**Status:** NO_CHANGE  
**Role sponsor:** PG Steward (accountable for PG Lab implementation and acceptance)  
**Previous executor attempt:** one-shot Launcher job `b5da17f5-efe8-4a5c-b5ec-5403e387c804` on device `Фрегат`; request `rkb-pg-002-stagec-package-closure-review-20261227`; delivery `sent`; model execution ended `blocked` at `2026-12-27T17:14:52.164Z`; ChatGPT chat [6b31472d-c930-83eb-81d3-74b310b2412c](https://chatgpt.com/c/6b31472d-c930-83eb-81d3-74b310b2412c). The model report states that no project files/artifacts or shared state changed. The complete Slack thread read through `1798391780.925009` contains no RKB-PG-002 task claim/update. This attempt is closed and is not an active owner. Do not retry this sent job/request. No role transfer.  
**Target:** the existing PG Stage-C candidate/worktree used by kernel `155273942`  
**Primary worktree:** project `mira-rkb-local-binding-20261206`, path `/home/dev/projects/mira-rkb-local-binding-20261206`, branch `chatgpt/rkb-pg-opencode-stage-c-20261227`, last known HEAD `8b8da6965f7f957b0dec6369b99e2e325287499b`. This is a starting pin only; refresh exact current HEAD, tracked digest and dirty/untracked paths from current owner evidence before inspection.  
**Known historical workspace digest:** `74792692a71f24a34ce1f4a8678b5a280b80851f4a5dde0a708e5afe4a605263` at 2026-12-27T16:43:59.675049Z; may be stale.  
**Latest relevant evidence at task creation:** canonical Slack thread `C0C8RT9JB2P` / root `1798199123.337329`; PG change start `1798390044.537069`; task claim `1798390262.220349`; role-boundary handoff `1798390302.570409`; latest full-thread read through `1798390612.974089`.

## Launcher delivery reconciliation

The exact one-shot request was delivered, but its executor ended terminally `blocked` at `2026-12-27T17:14:52.164Z`. The last successful exact Launcher readback reported `delivery=sent`, `model_status=blocked`, `execution=blocked`, and a summary explicitly stating that no project files/artifacts or shared state changed. The full canonical Slack thread was re-read through `1798391780.925009`; no `[TASK CLAIM RKB-PG-002]` or `[TASK UPDATE RKB-PG-002]` exists. The Фрегат device itself was online with runtime integrity `ok` at `17:16:29Z`; device connectivity did not imply that this ChatGPT session had DevCoveer, GitHub or Slack tools. There is therefore no active task owner or shared write to protect. The task is released to `READY`. Preserve this job/chat as a failed execution attempt; never retry the same sent request.

## Required executor capabilities and preflight

Before a one-shot executor claims this task, its actual ChatGPT context must have:

- read-only DevCoveer `project_probe` access to project `mira-rkb-local-binding-20261206` and the exact primary worktree;
- Slack `slack_read_thread` access to `C0C8RT9JB2P` / `1798199123.337329`;
- GitHub read access to `onedayonemasterpiece/rkb-comment` on `main` for the registry, lifecycle and first CURRENT OVERRIDE.

The executor must verify these capabilities and the exact worktree before posting `[TASK CLAIM RKB-PG-002]`. A named filesystem path or an online device is not proof of access. If any prerequisite is absent, do not claim, inspect another checkout, or change files; report terminal `blocked` with the exact missing capability. The next eligible tool-capable goal window may claim and execute this read-only task itself, or dispatch a new request only to a context whose required access is confirmed. Do not reuse the failed request ID.

## One question / required result

Can the current Stage-C source package be reduced to the existing runtime-required import/entrypoint closure while preserving every source hash and all real Stage-C OpenCode → local RKB CLI → SQL → passage/source-ID behaviour, and what exact dependencies must remain?

This is a read-only independent review of the package boundary. It is not a second implementation and must not compete with the PG Steward's writes.

## Observed evidence to challenge, not assume

- Existing Stage-C local import probe `job_b79b64851089f9658b82942d` reportedly passed for nine package modules: `__init__.py`, `bge_contract.py`, `kaggle_bootstrap.py`, `kaggle_environment.py`, `kaggle_protocol.py`, `kaggle_readiness.py`, `kaggle_schema_migrate.py`, `kaggle_search.py`, `kaggle_stage0.py`; it reported `rkb_search`, `ResidentEncoder` and Stage0 bindings callable, with `kaggle_query`, `kaggle_worker_query` and `kaggle_database_probe` deferred.
- A prior static AST closure estimated 229/252 files and may over-approximate the actual Stage-C path. The current reviewer reported CLI top-level imports of `QueryFilters` and `fused_search`, with local imports `bge_contract` and `kaggle_protocol` in `kaggle_search.py`. Verify this against the exact current source; do not rely on prose alone.
- The previous exact Notebook candidate was 1,800,125 bytes against the 1,000,000-byte pre-provider envelope. Solid LZMA + Base85 projection was 1,170,006 bytes, still oversized by 170,006 bytes. A later source manifest/bundle assertion failed at `artifacts/probe_pg_v15_envelope.py:73` before a new measurement because source bytes and manifest size accounting did not reconcile.
- All 252 source hashes are a preservation invariant until the PG Steward proves an exact, lossless package contract. Compression alone or a nine-module smoke import alone is not full Stage-C acceptance.

## Ordered read-only work

0. Preflight the required DevCoveer, Slack and GitHub read capabilities above and verify the exact primary worktree is addressable. Do this before claiming the task. If the context lacks a required tool, report blocked without a claim or side effect.
1. Read the small task registry, this packet, then fully paginate the canonical Slack thread. Next read `WINDOW_LIFECYCLE_AND_EXECUTION_RELIABILITY.md` and the first CURRENT OVERRIDE in `RKB_COMMENTS_HANDOFF.md`. Check the live PG Steward and selected task claims independently; this task is only a contributor review.
2. Reconcile the current PG worktree from live owner evidence: exact project/path, branch, HEAD, tracked digest, dirty tracked paths, all untracked candidate/probe files, and any active read-only jobs. Do not select another checkout if this primary one is available.
3. Inspect the exact Stage-C Notebook entrypoint and local CLI/custom-tool invocation path. Trace eager imports, lazy imports, dynamic imports, optional feature branches, entrypoint scripts and resource/config files. Distinguish what the nine-module probe executed from what it merely reported callable or deferred.
4. Cross-check any proposed omission against all Stage-C calls/fixtures and the actual source package manifest. Identify source files needed indirectly by imports, CLI dispatch, schema/restore/search, BGE encoder and tool invocation. Distinguish package modules from top-level scripts/data/config files.
5. Where safe, use existing read-only probes or commands that do not write into the shared worktree, change generated candidates, modify the launch-intent, touch Dataset/PG, or call Kaggle. Do not run a builder, regenerate a Notebook, amend manifests, or write test outputs into the shared checkout.
6. Produce an evidence table: exact required file/module; import/call edge or runtime evidence; eager/lazy/deferred status; exact SHA/manifest evidence; and uncertainty. If a smaller closure is supported, give the exact candidate file list and its uncompressed/compressed/encoded byte projection only when those byte counts can be reproduced without writing files. Otherwise say UNKNOWN and identify the one distinguishing read-only test needed.
7. Give the PG Steward one minimal, falsifiable next action. Do not implement it.

## Acceptance

- Independent reviewer posts `[TASK CLAIM RKB-PG-002]` and then `[TASK UPDATE RKB-PG-002]` in the canonical Slack thread with the real one-shot job/window ID, exact current worktree/HEAD/digest and evidence.
- Result answers the one question with source paths, SHA pins, import/call edges, observed versus inferred dependencies and explicit UNKNOWNs.
- It either supplies a justified minimal package closure/size projection or explains exactly why the evidence is insufficient and the cheapest distinguishing test.
- No edits to source, builder, probe, Notebook, manifest, candidate artifacts, launch-intent, shared worktree, kernel, Dataset, database or credentials. No Kaggle dispatch, no model inference, no VK API calls/writes, no paid inference, no PR merge/deploy.
- This investigation may close as evidence-backed `NO_CHANGE` with respect to code edits; it does not mark `RKB-PG-001` complete or ready to dispatch.

## Safety and accountability

The PG Steward remains sponsor/accountable for the actual size repair, changed Notebook, authorized Kaggle launch, runtime execution and Stage-C acceptance. This executor is a read-only reviewer only. Do not claim PG role ownership, modify shared files, reset/clean/stash the worktree, or take over the PG Steward role. Any concrete fix becomes a new proposal/task for the sponsor after independent review.


## Review outcome — 2026-12-27T18:02Z

**Disposition: NO_CHANGE (no code edits warranted by current evidence).** The current compact candidate is 949,638 B against a 1,000,000 B Notebook limit, with 50,362 B headroom. The full source contract is currently exact and lossless: 252 files / 4,105,635 source bytes, complete manifest SHA256 `6036e8d2d8e87fd7d9a7f4714151ee9f2e51c400e4d1126b0a2cace58d17bd49`, compact payload 752,784 B SHA256 `a005d86b83c38ba9270b770bebcfe473ac1f6540afd27fca7cfcd850d7036ef2`, Notebook SHA256 `78c1411b9a27484f7d135f9fb8e90a869ad86ffef407967657c8438d446d82d9`.

The read-only AST closure job `job_d1165846d99b1a77780cb05c` reports 12 Python files / 180,914 B but is demonstrably an under-approximation: it misses the relative `.kaggle_schema_migrate` import from `kaggle_readiness.py` and lazy/dynamic branches from `kaggle_bootstrap.py`. The current `sql/kaggle` has the contiguous migration sequence 001–049; `latest_schema_version()` and `bundle_migrations()` make that data dependency explicit. The nine-module probe is import-only and leaves runtime branches deferred. The exact Stage-C host path also includes the OpenCode plugin, local CLI, BGE worker, `rkb_reader` read-only PG call and result provenance; those behaviours have not been proven by the import probe.

**UNKNOWN:** a safely minimal subset and reproducible uncompressed/compressed/encoded byte projection have not been established. Current builder/verifier require exact archive membership of all 252 manifest members and verify every file hash. No current size deficit justifies changing that contract.

**Cheapest distinguishing test if a new size constraint appears:** derive complete relative + lazy + dynamic import and resource-access closure in an isolated non-shared mirror; preserve every retained SHA; execute the actual Stage0 and Stage-C path plus a real OpenCode `rkb_search` custom-tool invocation against the pinned native snapshot with `rkb_reader` in `REPEATABLE READ READ ONLY`; compare executed SQL, passage/source IDs and provenance, snapshot generation/sequence and same-run receipts against the existing 252-file control package. This test was not run in this review.

Evidence and exact source SHA list are appended in root [`RKB_COMMENTS_WORKLOG.md`](../../RKB_COMMENTS_WORKLOG.md), entry 2026-12-27T18:02Z, and in canonical Slack thread result ts `1798394527.842459`. This review changed no code, builder, notebook, manifest, candidate, launch intent, Dataset, database, kernel, credential or external provider state. PG-001 remains open and unaffected.