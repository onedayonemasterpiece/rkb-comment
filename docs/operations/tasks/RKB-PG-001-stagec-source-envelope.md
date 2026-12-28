# RKB-PG-001 — Make the Stage-C PG Lab candidate fit the existing 1 MB envelope and prove local retrieval

**Task type:** NOTEBOOK_CODE  
**Role sponsor:** PG Steward (accountable for PG Lab integration, launch and acceptance)  
**Executor:** current PG task claimant; this is not a role transfer  
**Status:** IN_PROGRESS  
**Priority:** P0 (the PG kernel clock is older than Main)  
**Target:** `zigomaro/rkb-pg-opencode-lab`, Kaggle kernel ID `155273942`  
**Account/profile:** `zigomaro` through official DevCoveer/Kaggle CLI  
**Last owner claim:** PG Steward, Launcher job `4889e79a-7024-4c00-84b1-ba86d4a2cf4f`, Slack ts `1798388707.927919` (verify any newer evidence before takeover; stale after 5 minutes).  
**Current product source repository:** `onedayonemasterpiece/rkb-comment`, `/home/dev/projects/rkb-comment`. Any PG Lab Notebook, builder, shared CLI adapter, plugin, test or other RKB Comments implementation change must be made in a Git worktree of this repository; keep root `main` clean.

**Historical upstream PG candidate worktree (read-only reference):** DevCoveer project `mira-rkb-local-binding-20261206`, `/home/dev/projects/mira-rkb-local-binding-20261206`, branch `chatgpt/rkb-pg-opencode-stage-c-20261227`, historical HEAD `8b8da6965f7f957b0dec6369b99e2e325287499b` / digest `fe2736868bfe097d3cb8d1e03a23e06d4295d9d30a71700b562088e31cc0c945`. Preserve its existing owner/job reservation; this checkout is evidence/dependency source only, not a RKB Comments write target.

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

## Immediate implementation action

The last PG Steward takeover identified Base85 encoding of the same solid-LZMA payload as the next cheapest distinguishing measurement. Base85 is expected to be smaller than Base64, but **do not assume it fits**.

1. Read only task-specific Slack replies after ts `1798388707.927919`. If a newer live PG owner has evidence <=5 minutes, do not edit its worktree; otherwise check the exact native jobs/operations and take over the task.
2. Re-probe the exact PG worktree, candidate, latest official kernel version/status and any in-flight push/SaveKernel operation. Preserve all dirty and untracked paths.
3. Use the existing builder logic only from an owned copy inside the `rkb-comment` repository. If its only current copy is under the historical upstream worktree, inspect it read-only, preserve its exact source SHA, and materialize the product-owned copy in `rkb-comment` before editing. Do not modify the upstream copy. In the product-owned builder, measure the exact candidate Notebook bytes using Base85 over the existing solid-LZMA stream. Verify a lossless decode back to the exact original 252-file source bundle and compare every included file hash/manifest.
4. If and only if the resulting complete Notebook is <=1,000,000 bytes, integrate the encoder/decoder in the product-owned Stage0 source path in `rkb-comment` and add a pre-provider builder guard rejecting any output >1,000,000 bytes. Add one distinguishing regression for exact size and lossless hash round-trip. Do not add a new runtime service/state/queue. Do not omit a module unless its transitive/runtime contract proves it unnecessary.
5. Rebuild the existing v15-v1190 candidate from the product-owned source in `rkb-comment`. Re-run its exact candidate verifier plus the relevant Stage0/Dataset input, source/session asset, OpenCode plugin and local PG CLI suites. Sync the exact launch-intent/metadata hashes and inspect the resulting Notebook byte count/SHA.
6. Only after all local checks and current operation/provider guards are green, make one changed official Kaggle push. Capture the precise CLI/provider response. Do not retry unchanged bytes after HTTP 400.
7. For the accepted exact version, observe run to terminal and prove OpenCode itself invoked the local custom tool, the local CLI executed real read-only SQL via `rkb_reader` / `REPEATABLE READ READ ONLY`, and actual passage/source IDs were returned. A Python prefetch, planned query, external MCP call or Stage-B-only success does not count.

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
