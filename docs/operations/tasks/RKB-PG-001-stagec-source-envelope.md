# RKB-PG-001 — Make the Stage-C PG Lab candidate fit the existing 1 MB envelope and prove local retrieval

**Task type:** NOTEBOOK_CODE  
**Role sponsor:** PG Steward (accountable for PG Lab integration, launch and acceptance)  
**Executor:** current PG task claimant; this is not a role transfer  
**Status:** IN_PROGRESS  
**Priority:** P0 (the PG kernel clock is older than Main)  
**Target:** `zigomaro/rkb-pg-opencode-lab`, Kaggle kernel ID `155273942`  
**Account/profile:** `zigomaro` through official DevCoveer/Kaggle CLI  
**Current PG Steward + task takeover:** recurring-goal job `c6064d8b-1522-4d80-a7cd-8ae3d3d86fd9`, Slack `[TAKEOVER] PG Steward` + `[TASK CLAIM RKB-PG-001]` ts `1798391452.008129` (17:10:52.008Z). It reconciled the exact existing PG worktree and preserved modified/untracked state; refresh latest evidence before any takeover.  
**Primary worktree:** DevCoveer project `mira-rkb-local-binding-20261206`, `/home/dev/projects/mira-rkb-local-binding-20261206`, branch `chatgpt/rkb-pg-opencode-stage-c-20261227`.  
**Last recorded HEAD/digest:** `8b8da6965f7f957b0dec6369b99e2e325287499b` / `fe2736868bfe097d3cb8d1e03a23e06d4295d9d30a71700b562088e31cc0c945`. Re-probe before writing.

## Required product outcome

Get a source-envelope-compliant changed PG Lab Notebook accepted by Kaggle, then complete a real Stage-C OpenCode → local RKB CLI/custom tool → PostgreSQL/pgvector → passage/source-ID run. A provider 400, source test pass or Stage-B restore alone is not completion.

## Proven current failure

Two changed v15 candidates reached Kaggle SaveKernel and were rejected HTTP 400; do not repeat either unchanged. The last candidate already corrected two independent issues:
- metadata `dataset_sources` uses the bare mount slug `zigomaro/rkb-pg-checkpoints`; v1190 identity remains pinned in Notebook Stage0/manifest/control/archive hashes and launch intent;
- model admission checks text price and sibling `cost.multipliers`; non-empty unsupported/nonzero/unknown multipliers reject the model.

The latest candidate still violates the existing Stage0 source envelope:
- Candidate Notebook SHA-256: `6896a9b6711aa82771ffeeb7b479208c302e2f4dff9491b01085458ea0988ed5`.
- Size: 1,800,125 bytes; the existing limit is **1,000,000 bytes maximum**.
- Source bundle: 252 hash-verified files, SHA-256 `5b3e49dc48c85e901963dd8576fc4dd203b4daf55cb27ace36583eda606dcb87`.
- Raw source total: 4,105,461 bytes.
- Solid LZMA payload measured: 698,948 bytes.
- Base64 projection produced a 1,228,253-byte Notebook, still over the limit.

## Latest measured compact archive candidate (2026-12-27 17:10Z)

A new exact probe advanced beyond the previous Base85-only failure:
- Solid-LZMA + Base85 projection: 1,170,006 bytes; still over the 1,000,000-byte cap.
- Compact TAR.XZ + Base85 candidate projection: 943,152 bytes; **MEASURED_ONLY**, not a verified runnable package.
- The compact archive currently contains `rkb-stagec-notebook-runtime.py`, but that runtime member is absent from the expected source manifest. The probe recomputes source hashes from the live worktree rather than comparing them to the receipt-pinned source hashes, and it does not execute a full decode/hash round-trip. Therefore a sub-1MB projection is not yet a compliant candidate and must not be pushed.
- Latest exact task-owner evidence: Slack ts `1798391452.008129`; PG takeover job `c6064d8b-1522-4d80-a7cd-8ae3d3d86fd9`.

**Immediate next action:** repair only the existing archive-member/manifest accounting and receipt-SHA comparison in the current builder; add a focused lossless 252-file archive decode/hash round-trip plus exact fully serialized Notebook-size regression. Preserve all exact receipt pins. Rebuild only after this check is green. The real Notebook must remain <=1,000,000 bytes, and then the existing candidate verifier + relevant suites must pass before one guarded official Kaggle push.
## Immediate implementation action

Base85 has already been measured and is insufficient: the projected complete Notebook is 1,170,006 bytes, still 170,006 bytes above the existing 1,000,000-byte limit. Do not implement Base85-only encoding or push those bytes.

1. Read only task-specific Slack replies after ts `1798388707.927919`. If a newer live PG owner has evidence <=5 minutes, do not edit its worktree; otherwise check the exact native jobs/operations and take over the task.
2. Re-probe the exact PG worktree, candidate, latest official kernel version/status and any in-flight push/SaveKernel operation. Preserve all dirty and untracked paths.
3. Reconcile the current builder and bundle producer before any new size experiment. The latest candidate worktree has a stale source-manifest assertion: `artifacts/probe_pg_v15_envelope.py:73` fails at `len(source_raw) == sum(item["size"] for item in source_manifest)` before measuring. Identify why the manifest's file sizes/hashes do not describe the current exact bytes; regenerate neither manifest nor candidate until the source of the mismatch is understood.
4. Treat the independent nine-module import probe as evidence, not proof of the complete Stage-C closure. Reconcile its eagerly imported, lazy, callable and deferred paths against the actual Notebook entrypoint and OpenCode custom-tool call. Preserve all 252 source hashes unless the sponsor accepts a proven smaller runtime closure; do not use static AST pruning alone.
5. Make the smallest lossless source-envelope correction that yields a fully serialized Notebook <=1,000,000 bytes. It may combine an exactly measured encoding and evidence-backed omission of files outside the actual Stage-C runtime closure, but all required modules, resources, entrypoints and hash pins must remain. Add an existing-builder pre-provider guard for the 1,000,000-byte cap and a distinguishing lossless round-trip/import regression. No new runtime service/state/queue.
6. Rebuild the existing v15 candidate only after manifest/accounting correctness is established. Run the exact candidate verifier plus relevant Stage0/Dataset input, source/session asset, OpenCode plugin and local PG CLI suites. Sync launch-intent/metadata to exact candidate hashes.
7. Only after all local checks and current operation/provider guards are green, make one changed official Kaggle push. Capture exact CLI/provider response; never retry unchanged bytes after HTTP400.
8. Observe that exact version to terminal and prove OpenCode itself invoked the local custom tool, local CLI executed real read-only SQL as `rkb_reader` / `REPEATABLE READ READ ONLY`, and actual passage/source IDs were returned. Python prefetch, planned query, external MCP or Stage-B-only success do not count.

## Existing candidate evidence (pre-envelope correction)

- Last changed dispatch candidate Notebook SHA above; metadata SHA `13ebbd8ef9cf01ca224e82702d5e1d14a71c1d1451b1fc89e6a4fc48162f0232`; build receipt SHA `eb795a747bb0b62f24aabb30ae836d3abf4b3744ce3ac5d42ccc9d8acc06de0e`; launch-intent SHA `be2a67c30d9ff0a75a2cae9065268952640bd7fccc9559fd469c7f793ec7e963`.
- Candidate verifier PASS: operation `op_37fa3e067b023222e730ee5e`.
- Relevant existing suites: operation `op_3ee4804c912c372f79dbb21d`, 62 passed / 2 skipped. These results predate the final envelope change and must be rerun after implementation.
- Dataset source target: `zigomaro/rkb-pg-checkpoints@1190`; exact selected Dataset identity and hashes must be refreshed from the candidate's existing manifest/control/launch-intent. Provider live version last reads conflict (v12/v13); treat current accepted version as UNKNOWN until official CLI readback.

## Acceptance criteria

- Complete candidate Notebook <=1,000,000 bytes, verified by the builder before provider dispatch.
- Lossless decode restores every included source file with exact source SHA and preserves required runtime imports/capabilities.
- Multiplier guard and bare Dataset mount metadata remain intact.
- Focused red→green compression/size regression and all relevant existing suites PASS.
- One changed candidate receives an accepted Kaggle push receipt and exact version QUEUED/RUNNING.
- Terminal Stage-C output proves model-initiated local custom-tool call → real SQL → actual passage/source IDs.
- Provider/inner status and exact output hashes are recorded; no production PG write, Dataset mutation, VK write, paid inference, ACL/credential change, PR merge or deploy.

The task is not DONE if the Notebook fits but Stage C is not proven. If SaveKernel still returns 400 for compliant, tested bytes, capture the exact changed payload and provider response, then isolate the next real provider-side validation defect before any further dispatch.
