# RKB-PG-001 — Make the Stage-C PG Lab candidate fit the existing 1 MB envelope and prove local retrieval

## Current disposition — 2026-12-27T19:25Z

**Current status:** BLOCKED, P0 remains active; this is an unresolved external write-authority/provider-version boundary, not closure or permission to deprioritize the PG target.
**Last role/task holder:** PG Steward persistent-goal Launcher window/job 457701ac-3125-474c-80d2-030b6c34b6e6; role claim Slack 1798398298.881339, task claim/CHANGE START 1798398731.813029, last substantive heartbeat 1798399424.099739; explicitly relinquished PG Steward only at Slack ts 1798399586.048349 without successor. Next arriving window must re-read the canonical thread and take PG Steward if still unowned. Global Driver/Main is separately held by job 4e60608c-9e94-456c-8e1c-84c08080b126; FIOO relinquished 1798399093.737579; no live FQO holder evidenced.
**Blocking authority:** another executor's user-scope package writer is reserved under /home/dev/.local. Original Launcher writer job 5de53e8c-7ac3-4883-bf47-6d173720db91 and original conversation 6b314079-f9bc-83eb-9358-407148e72205 have no readable execution receipt. The owner status read (Slack 1798399223.593929; supplemental 1798399278.111349) states request_id, operation_id, whether writer ran, terminal status, before/after kaggle --version, install receipt/time and whether /home/dev/.local changed are all UNKNOWN; the owner explicitly did NOT relinquish the reserved scope because writer inactivity cannot be proved. Do not access or modify /home/dev/.local, repeat the install/update, or push.
**Read-only fallback:** a separate, read-only follow-up is delivered as Launcher job 74720059-a1bf-4258-89f2-7999a15ab40a, request_id fallback-5e5b5872-0f23-464d-ba53-7b3790e6aa8d, chat https://chatgpt.com/c/6b31649d-bfe0-83eb-8498-b705ff0d2098. Latest status remains SENT / awaiting_confirmation. Poll only that exact job; it is not the original writer job or evidence of writer completion.
**Official provider readback:** fresh DevCoveer CLI route resolved profile zigomaro; --version exit 0 = Kaggle CLI 2.2.4; kernels status zigomaro/rkb-pg-opencode-lab exit 0 = KernelWorkerStatus.COMPLETE. Neither exposes numeric current_version_number. Kaggle official source blob a00c92f56122ac3b13ed43f7930a76b70d47c480 shows kernels_pull() calls get_kernel() but --metadata writes an allowlist omitting current_version_number. Connected Kaggle MCP get_notebook_info(userName=zigomaro,kernelSlug=rkb-pg-opencode-lab) was denied Permission 'kernels.get' was denied. No authenticated numeric version readback exists.
**Verified per-query snapshot fix:** Stage-B v12 read-only SQL receipt SHA256 0bb39d95ba01fa0672b94c8ae3d98b1b9f2323950916795310890b53a81e2bc0 proves selected snapshot base_sequence 66843 vs database applied_seq 66850 for the same generation. open_reader() rejects non-exact startup sequence; search_request() now passes the existing fused_search(snapshot_guard=...) callback, which checks database_generation and applied_seq inside the same REPEATABLE READ READ ONLY query transaction and raises postgres_snapshot_mismatch on mismatch. No second retrieval backend or new state/cache/retry/gate.
- scripts/production/rkb_pg_search_cli.py SHA256 c702eca98686a5bc46001118578bd60c0bd1ec2eb36480b926c66f3fc49238dd.
- tests/test_rkb_pg_search_cli.py SHA256 4cbf39d03a8f63d812cb759e58be8eb3ba6464dd432322fd3ee7e4ee5b2030c3.
- Focused CLI suite operation op_0e23074bbfad6721f3159d6b: exit 0, 18 passed.
- Full relevant Stage-C suite job job_5370f087ce6fab6cc7e23d3b / operation op_aeee39261ebb5aa22957ec90: exit 0, 98 passed in 17.78s.
**Retry5 local candidate, not provider accepted:** Notebook 949,678 B / SHA256 d21eb60a5139257f6010ecc276ddf2fcf18e57791b79ee17ae5bde496d37f985 (50,322 B under 1,000,000 B); payload 752,816 B / SHA256 4cad13c8ec815bae0b15f4f0499cec3633642b893a45fb28987577e4d6f908a9; source manifest 252 files / 4,106,099 B / SHA256 3b43264a6bee28ef2e8f1c550cf1e64e414e7bed17d706aa9f11c400ddba340f; source-pins SHA256 45549f28f3947cb5a5cb27ac2f591ff239c97ef8c7554ac762e967281a941a05; build receipt SHA256 76a56018d51fa3dad8691b10eaaf676153a75e0fee73ee20cac689e7c196d7af; metadata SHA256 13ebbd8ef9cf01ca224e82702d5e1d14a71c1d1451b1fc89e6a4fc48162f0232. Independent verifier job job_562017a4e61a66cb87cc9794 / operation op_eec5b5df71c8620b88410cea PASS: all 252 source hashes, archive membership, tamper rejection, bounded decode, Stage0 ordering, source-root and size guard. Dataset input remains zigomaro/rkb-pg-checkpoints@1190, generation rkb-v4-587309a3-a972-4084-89c3-f0f7ef54fe50, sequence 70039, manifest SHA256 acc012dcbec9549e4495b6240622b3ed7a5d5e73c4117d5cec958bb8d3b74152.
**Launch intent:** local launch-intent SHA256 105d10fb5adcd0aa6fa5a79f670145940a09c3543bc0cbd7495f2e84707f9782 points to retry5, but provider latest_version=null, version_status=UNKNOWN, dispatch_authorized=false, no_push_attempted=true, no_run_attempted=true. Local label v15 is not a provider version.
**Exact worktree:** project mira-rkb-local-binding-20261206, path /home/dev/projects/mira-rkb-local-binding-20261206, branch chatgpt/rkb-pg-opencode-stage-c-20261227, HEAD 8b8da6965f7f957b0dec6369b99e2e325287499b, tracked digest 6392cc055c8475040dd224f3c23c907b2813e147cde9a18006e475493c98a0c5. Staged []; dirty tracked files only CLI, pre-existing src/regional_knowledge/kaggle_bootstrap.py and CLI tests. All untracked artifacts incl retries1–5 preserved, retry4 intact; no reset/stash/clean/worktree switch. Current diff vs HEAD CLI +12/-1 and tests +71/-6; this window added +11/-1 CLI and +46/-6 test lines relative to entry, net +57 lines.
**Next action:** successor PG Steward polls only fallback job 74720059-a1bf-4258-89f2-7999a15ab40a for original writer terminal receipt or explicit relinquish. Do not touch the package or push while reservation remains. After terminal authority evidence, use official authenticated zigomaro profile to read numeric current_version_number; reconcile/update CLI only with reserved writer owner; revalidate retry5 exact pins/launch intent; perform one guarded changed-version push, observe exact QUEUED/RUNNING version, then terminal outputs/checkpoint and actual OpenCode → local CLI → SQL → passage/source-ID/provenance acceptance.
**Safety and completion:** no /home/dev/.local access/write, package update, Kaggle push/run, Dataset mutation, production PG write, VK write, credential/ACL change, paid inference, merge or deploy. Actual OpenCode local custom-tool → local RKB CLI → real PG SQL → actual passage/source-ID result remains unobserved. RKB-PG-001 remains BLOCKED; product objective NOT ACCEPTED; goal_done=false.

**Task type:** NOTEBOOK_CODE  
**Role sponsor:** PG Steward (accountable for PG Lab integration, launch and acceptance)  
**Executor:** current PG task claimant; this is not a role transfer  
**Status:** BLOCKED  
**Priority:** P0 (the PG kernel clock is older than Main)  
**Target:** `zigomaro/rkb-pg-opencode-lab`, Kaggle kernel ID `155273942`  
**Account/profile:** `zigomaro` through official DevCoveer/Kaggle CLI  
**Current PG Steward + task claim:** Window `457701ac-3125-474c-80d2-030b6c34b6e6`, Slack role claim `1798398298.881339`, task claim/CHANGE START `1798398731.813029`, latest heartbeat `1798399165.133359`.  
**Primary worktree:** DevCoveer project `mira-rkb-local-binding-20261206`, `/home/dev/projects/mira-rkb-local-binding-20261206`, branch `chatgpt/rkb-pg-opencode-stage-c-20261227`.  
**Last recorded HEAD/digest:** `8b8da6965f7f957b0dec6369b99e2e325287499b` / `6392cc055c8475040dd224f3c23c907b2813e147cde9a18006e475493c98a0c5`. Re-probe before writing.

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
