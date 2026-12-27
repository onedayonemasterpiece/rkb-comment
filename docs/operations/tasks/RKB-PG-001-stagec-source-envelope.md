# RKB-PG-001 — Make the Stage-C PG Lab candidate fit the existing 1 MB envelope and prove local retrieval

## Current disposition — 2026-12-27T18:23Z

**Current status:** BLOCKED (P0 remains active; BLOCKED is not closure or permission to deprioritize this target).  
**Role/task handoff:** PG Steward window 8c221cb6-4ae1-4fbf-881b-c00425a5728e explicitly relinquished at canonical Slack ts 1798395797.270889, no successor assigned. The next tool-capable goal window must take only PG Steward after complete current-state reconciliation.  
**Exact authority blocker:** a separate executor previously reserved the user-scoped Kaggle CLI package update under /home/dev/.local. No exact request_id, job_id, operation_id, write receipt or terminal state has been surfaced. This window must not write that package path, repeat the install or bypass PEP 668. The previously observed install job job_685401c1f897d009ada599b8 failed before mutation.  
**Read-only provider evidence:** official DevCoveer profile zigomaro currently reports Kaggle CLI 2.2.4 (exit 0; CLI warns 2.2.6 is available). The official kernels list identifies zigomaro/rkb-pg-opencode-lab and lastRunTime 2026-12-27T10:02:52.760000, but returns no versionNumber/current_version_number; kernels status help exposes no numeric version. Numeric current kernel version is UNKNOWN. PG project job_list receipt c0d7263f64a41f8dac676969b99e2e325287499b? was not a writer receipt; authoritative PG job_list receipt is c0d7263f64a41f8dac676990 and had no RUNNING jobs. work_list contains only Stage-C item work_d3da8fd2cd11dc8e8331b096. The latest 100 regional-knowledge-base jobs inspected were terminal; host inventory has no registered Kaggle runtime. These are bounded observations, not proof that no external writer exists.  
**Candidate remains unchanged:** Notebook 949,638B / SHA256 78c1411b9a27484f7d135f9fb8e90a869ad86ffef407967657c8438d446d82d9; metadata SHA256 13ebbd8ef9cf01ca224e82702d5e1d14a71c1d1451b1fc89e6a4fc48162f0232; launch-intent SHA256 700514595f98eae50ce081f6914a6e7062bc1654dd5cc529540cfb2422774623 remains prepared_not_pushed; latest_version=null, version_status=UNKNOWN, dispatch_authorized=false, no_push_attempted=true, no_run_attempted=true.  
**Next action:** the executor who reserved /home/dev/.local must provide the exact updater request_id/job_id/operation/write receipt and terminal status, or explicitly relinquish that package-write scope with exact terminal evidence. Only then verify CLI >=2.2.5/2.2.6 and retrieve authenticated numeric current_version_number for kernel 155273942 through an official supported route. Revalidate exact candidate/source/metadata/launch-intent pins before one guarded changed-version push.  
**Preservation:** worktree /home/dev/projects/mira-rkb-local-binding-20261206, branch chatgpt/rkb-pg-opencode-stage-c-20261227, HEAD 8b8da6965f7f957b0dec6369b99e2e325287499b, tracked digest 74792692a71f24a34ce1f4a8678b5a280b80851f4a5dde0a708e5afe4a605263; dirty kaggle_bootstrap.py and all untracked files remain untouched. No source, Notebook, Dataset, database, credential or provider mutation occurred.  
**Runtime acceptance remains open:** the actual same-run OpenCode local custom-tool → local RKB CLI → real read-only PostgreSQL/pgvector SQL → passage/source-ID result is still UNKNOWN. Existing compact verifier and 93-test local suite are PASS, not live Stage-C proof.

**Task type:** NOTEBOOK_CODE  
**Role sponsor:** PG Steward (accountable for PG Lab integration, launch and acceptance)  
**Executor:** current PG task claimant; this is not a role transfer  
**Status:** BLOCKED  
**Priority:** P0 (the PG kernel clock is older than Main)  
**Target:** `zigomaro/rkb-pg-opencode-lab`, Kaggle kernel ID `155273942`  
**Account/profile:** `zigomaro` through official DevCoveer/Kaggle CLI  
**Current PG Steward + task takeover:** Window 8c221cb6-4ae1-4fbf-881b-c00425a5728e claimed PG Steward/task at Slack ts 1798395178.547489, substantive heartbeat 1798395443.335179, and explicitly relinquished at ts 1798395797.270889 with no successor. The next window must take only PG Steward after reconciliation.
**Primary worktree:** DevCoveer project `mira-rkb-local-binding-20261206`, `/home/dev/projects/mira-rkb-local-binding-20261206`, branch `chatgpt/rkb-pg-opencode-stage-c-20261227`.  
**Last recorded HEAD/digest:** `8b8da6965f7f957b0dec6369b99e2e325287499b` / `74792692a71f24a34ce1f4a8678b5a280b80851f4a5dde0a708e5afe4a605263`. Re-probe before writing.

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
## Immediate action — BLOCKED on external CLI writer receipt

Do not repeat the older archive-size investigation steps below: the current retry3 candidate already passes the lossless 252-file archive/hash/round-trip and exact Notebook-size regression. The remaining P0 blocker is external package-write ownership plus a missing authenticated numeric provider version.

1. Reconcile the exact user-scoped Kaggle CLI update writer. Obtain request_id, job_id, operation_id, write receipt and terminal result from the executor who reserved /home/dev/.local; alternatively obtain an explicit relinquish with exact terminal evidence. Do not infer completion from CLI state or a Launcher tab and do not duplicate the write.
2. After terminal proof only, verify the official DevCoveer profile zigomaro reports Kaggle CLI >=2.2.5 (expected 2.2.6). Retrieve numeric current_version_number for kernel 155273942 using a supported authenticated official route. If still unavailable, remain BLOCKED and do not guess.
3. Re-read the exact candidate Notebook, metadata, build receipt, source pins, Dataset identity/generation/sequence, and launch-intent; verify their bytes/SHA match this packet/current Worklog. Keep dispatch_authorized=false until every pin and provider guard is green.
4. Only when the numeric current version and all candidate guards are verified, issue one guarded changed-version official Kaggle push in the same window and observe that exact version QUEUED/RUNNING. Do not cancel, blind-push, duplicate or bypass.
5. After terminal execution, inspect outputs/checkpoint and prove the actual OpenCode model tool call → local custom tool → local RKB CLI → real read-only SQL → actual passage/source IDs. The task remains BLOCKED until this product result is verified.

No package install, /home/dev/.local write, source/Notebook edit, Dataset/PG/VK write, paid inference, ACL/credential change, merge or deploy is authorized by this handoff.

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
