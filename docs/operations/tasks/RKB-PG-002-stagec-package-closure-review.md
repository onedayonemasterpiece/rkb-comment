# RKB-PG-002 — Independently validate Stage-C package inclusion closure

**Task type:** INVESTIGATION  
**Priority:** P1 (independent contributor review; does not displace either overdue Notebook P0)  
**Status:** READY  
**Role sponsor:** PG Steward (accountable for PG Lab implementation and acceptance)  
**Executor:** one-shot Task Launcher reviewer; no role transfer  
**Target:** the existing PG Stage-C candidate/worktree used by kernel `155273942`  
**Primary review workspace:** project `rkb-comment`, `/home/dev/projects/rkb-comment`; use an isolated Git worktree of the product repository for review notes/tests, without touching its clean root `main`.

**Read-only upstream source reference:** project `mira-rkb-local-binding-20261206`, `/home/dev/projects/mira-rkb-local-binding-20261206`, branch `chatgpt/rkb-pg-opencode-stage-c-20261227`, last historical HEAD `8b8da6965f7f957b0dec6369b99e2e325287499b`. This is upstream RKB dependency source and an existing owner-reserved worktree: inspect only if the live PG owner permits a read-only observation; never edit, stage, build, test into or clean it.

**Historical workspace digest:** `74792692a71f24a34ce1f4a8678b5a280b80851f4a5dde0a708e5afe4a605263` at 2026-12-27T16:43:59.675049Z; stale and not a write checkpoint.

**Latest relevant evidence at task creation:** canonical Slack thread `C0C8RT9JB2P` / root `1798199123.337329`; PG change start `1798390044.537069`; task claim `1798390262.220349`; role-boundary handoff `1798390302.570409`; latest full-thread read through `1798390612.974089`.

## One question / required result

Can the current Stage-C source package be reduced to the existing runtime-required import/entrypoint closure while preserving every source hash and all real Stage-C OpenCode → local RKB CLI → SQL → passage/source-ID behaviour, and what exact dependencies must remain?

This is a read-only independent review of the package boundary. It is not a second implementation and must not compete with the PG Steward's writes.

## Observed evidence to challenge, not assume

- Existing Stage-C local import probe `job_b79b64851089f9658b82942d` reportedly passed for nine package modules: `__init__.py`, `bge_contract.py`, `kaggle_bootstrap.py`, `kaggle_environment.py`, `kaggle_protocol.py`, `kaggle_readiness.py`, `kaggle_schema_migrate.py`, `kaggle_search.py`, `kaggle_stage0.py`; it reported `rkb_search`, `ResidentEncoder` and Stage0 bindings callable, with `kaggle_query`, `kaggle_worker_query` and `kaggle_database_probe` deferred.
- A prior static AST closure estimated 229/252 files and may over-approximate the actual Stage-C path. The current reviewer reported CLI top-level imports of `QueryFilters` and `fused_search`, with local imports `bge_contract` and `kaggle_protocol` in `kaggle_search.py`. Verify this against the exact current source; do not rely on prose alone.
- The previous exact Notebook candidate was 1,800,125 bytes against the 1,000,000-byte pre-provider envelope. Solid LZMA + Base85 projection was 1,170,006 bytes, still oversized by 170,006 bytes. A later source manifest/bundle assertion failed at `artifacts/probe_pg_v15_envelope.py:73` before a new measurement because source bytes and manifest size accounting did not reconcile.
- All 252 source hashes are a preservation invariant until the PG Steward proves an exact, lossless package contract. Compression alone or a nine-module smoke import alone is not full Stage-C acceptance.

## Ordered read-only work

1. Read the small task registry, this packet, then fully paginate the canonical Slack thread. Next read `WINDOW_LIFECYCLE_AND_EXECUTION_RELIABILITY.md` and the first CURRENT OVERRIDE in `RKB_COMMENTS_HANDOFF.md`. Check the live PG Steward and selected task claims independently; this task is only a contributor review.
2. Reconcile the `rkb-comment` review workspace and the PG Steward's live ownership separately. If upstream RKB source inspection is essential, use only a bounded read-only view permitted by the current owner; do not enter or mutate the PG writer's checkout. Preserve all dirty/untracked paths and active jobs.
3. Inspect the exact Stage-C Notebook entrypoint and local CLI/custom-tool invocation path. Trace eager imports, lazy imports, dynamic imports, optional feature branches, entrypoint scripts and resource/config files. Distinguish what the nine-module probe executed from what it merely reported callable or deferred.
4. Cross-check any proposed omission against all Stage-C calls/fixtures and the actual source package manifest. Identify source files needed indirectly by imports, CLI dispatch, schema/restore/search, BGE encoder and tool invocation. Distinguish upstream RKB dependency modules from RKB Comments-owned product adapters/Notebook/tests, which must remain in `rkb-comment`; do not move product-specific code into upstream RKB.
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
