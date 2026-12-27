# RKB-PG-001 — Make the Stage-C PG Lab candidate fit the existing 1 MB envelope and prove local retrieval

## Current disposition — 2026-12-27T19:20Z

**Current status:** BLOCKED, P0 remains active; this is an external authority/provider-readback block, not closure or permission to deprioritize the PG target.
**Role/task holder:** PG Steward remains held only by persistent-goal window/job `457701ac-3125-474c-80d2-030b6c34b6e6`; role claim Slack ts `1798398298.881339`, task claim + initial CHANGE START `1798398731.813029`, latest substantive heartbeat `1798399165.133359`. The current holder did not take Global Driver, FIOO or FQO.
**Current blocker:** a separate executor previously reserved the user-scoped Kaggle CLI package writer under `/home/dev/.local`. Original writer job `5de53e8c-7ac3-4883-bf47-6d173720db91` and earlier reply read job `f193df38-2c37-4474-a861-36e379480a77` now return Job not found. The original conversation `6b314079-f9bc-83eb-9358-407148e72205` contains an unsent draft and no readable message frames; this does not prove whether the writer mutated the package. A strictly read-only follow-up was sent to a new Launcher chat after the original chat refused the draft: fallback job `74720059-a1bf-4258-89f2-7999a15ab40a`, chat `https://chatgpt.com/c/6b31649d-bfe0-83eb-8498-b705ff0d2098`, delivery status SENT / execution awaiting confirmation. Poll that exact fallback only. It asks for already-existing request/job/operation/write receipt, terminal result or explicit relinquish; it forbids install, package write, credentials and provider side effects.
**Official provider readback:** Kaggle CLI `2.2.4`; `kernels status zigomaro/rkb-pg-opencode-lab` reports `KernelWorkerStatus.COMPLETE` but exposes no numeric `current_version_number`. Current provider version remains UNKNOWN. No package update, Kaggle push or run was attempted. Do not access or modify `/home/dev/.local`, repeat an install, infer a kernel version or push until the reserved writer is terminal/relinquished with evidence and an authenticated official numeric version is available.
**Verified local fix:** the real Stage-B receipt proves selected snapshot sequence 66843 vs database `applied_seq=66850` for the same generation. `open_reader()` rejects non-exact startup sequence; additionally `search_request()` now passes the existing `fused_search(snapshot_guard=...)` callback, which checks `database_generation` and `applied_seq` inside the same `REPEATABLE READ READ ONLY` query transaction. No second retrieval implementation, new state, retry, gate or cache was added.
- `scripts/production/rkb_pg_search_cli.py` current SHA256: `c702eca98686a5bc46001118578bd60c0bd1ec2eb36480b926c66f3fc49238dd`.
- `tests/test_rkb_pg_search_cli.py` current SHA256: `4cbf39d03a8f63d812cb759e58be8eb3ba6464dd432322fd3ee7e4ee5b2030c3`.
- Focused CLI suite operation `op_0e23074bbfad6721f3159d6b`: exit 0, 18 passed. Full relevant Stage-C suite job `job_5370f087ce6fab6cc7e23d3b` / operation `op_aeee39261ebb5aa22957ec90`: exit 0, 98 passed in 17.78s.
**Current candidate retry5 (local, not provider accepted):** `artifacts/pg-opencode-lab-stagec-v15-v1190-compact-retry5/`.
- Notebook 949,678 B / SHA256 `d21eb60a5139257f6010ecc276ddf2fcf18e57791b79ee17ae5bde496d37f985`; size headroom 50,322 B under the 1,000,000-byte limit.
- Compact payload 752,816 B / SHA256 `4cad13c8ec815bae0b15f4f0499cec3633642b893a45fb28987577e4d6f908a9`.
- Source manifest 252 files / 4,106,099 B / SHA256 `3b43264a6bee28ef2e8f1c550cf1e64e414e7bed17d706aa9f11c400ddba340f`; the source pins record the current CLI SHA above. `source-pins.json` SHA256 `45549f28f3947cb5a5cb27ac2f591ff239c97ef8c7554ac762e967281a941a05`.
- Build receipt SHA256 `76a56018d51fa3dad8691b10eaaf676153a75e0fee73ee20cac689e7c196d7af`; kernel metadata SHA256 `13ebbd8ef9cf01ca224e82702d5e1d14a71c1d1451b1fc89e6a4fc48162f0232`.
- Independent verifier job `job_562017a4e61a66cb87cc9794` / operation `op_eec5b5df71c8620b88410cea`: PASS, all 252 source hashes match, exact archive membership, member tamper regression, bounded decode, Stage0-before-StageC ordering, source-root binding and Notebook size guard.
- Existing launch intent is updated to retry5, SHA256 `105d10fb5adcd0aa6fa5a79f670145940a09c3543bc0cbd7495f2e84707f9782`; provider remains `latest_version=null`, `version_status=UNKNOWN`, `dispatch_authorized=false`, `no_push_attempted=true`, `no_run_attempted=true`. Local target label v15 is not a provider version.
**Exact primary worktree:** DevCoveer project `mira-rkb-local-binding-20261206`, path `/home/dev/projects/mira-rkb-local-binding-20261206`, branch `chatgpt/rkb-pg-opencode-stage-c-20261227`, HEAD `8b8da6965f7f957b0dec6369b99e2e325287499b`, current tracked workspace digest `6392cc055c8475040dd224f3c23c907b2813e147cde9a18006e475493c98a0c5`. Staged paths `[]`; dirty tracked files are only CLI, pre-existing `src/regional_knowledge/kaggle_bootstrap.py`, and CLI tests. All untracked artifacts, including retries1–5, are preserved; retry4 was not overwritten. Current diff vs HEAD is CLI +12/-1 and tests +71/-6; compared with entry baselines this window added CLI +11 and tests +46 (57 source/test lines). Builder helper SHA `006c2d9f39fe3bf83eed24c854c9b2064cb7f2e176bb3a809fcd49b9a9d0ddb6`; verifier helper SHA `14dab73593c47c709be11450fdd6651fc08c584a8f8c07e7e76a9aaab70077d7`. No reset, stash, clean or worktree switch.
**Next action:** poll only fallback Launcher job `74720059-a1bf-4258-89f2-7999a15ab40a` and obtain the reserved writer's existing terminal receipt/relinquish. If proven terminal, verify official CLI is at least 2.2.5/2.2.6 and obtain authenticated numeric current kernel version; refresh exact candidate/source/metadata/launch-intent pins and then issue one guarded changed-version push in the same window if all guards pass. If writer receipt remains UNKNOWN, keep this task BLOCKED and do not write `/home/dev/.local` or push.
**Safety:** no paid inference, production PG write, Dataset mutation, credentials/ACL change, VK write, PR merge or deployment. End-to-end result remains NOT ACCEPTED because no same-run OpenCode local custom-tool → local RKB CLI → real read-only PostgreSQL/pgvector query → actual passage/source IDs has been observed. `goal_done=false`.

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
