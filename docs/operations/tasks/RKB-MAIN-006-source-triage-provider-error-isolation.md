# RKB-MAIN-006 — isolate a failed source-triage inference from the Main cycle

**Task ID:** RKB-MAIN-006  
**Problem Key:** `main.source-triage.provider-error-isolation`  
**Task type:** NOTEBOOK_CODE  
**Priority:** P0 — Main is the production monitor/crawler and must preserve a completed, resumable cycle when one model decision is unavailable.  
**Status:** IN_PROGRESS — the `/42` source-403 case was accepted, but Main `/49` produced a distinct `provider_rate_limit` counterexample that reopened this Problem Key. The narrow candidate is preserved in PR #18; it is not merged and no post-fix Main run is accepted.

**Role sponsor:** Global Driver (Main Notebook integration, run ownership and acceptance).  
**Canonical repository:** `onedayonemasterpiece/rkb-comment`, default branch `main`.

## CURRENT OVERRIDE — 2027-01-01 — branch-policy discriminator resolved; implementation awaits the Main Notebook writer release

- **Current canonical pin:** GitHub reports `onedayonemasterpiece/rkb-comment` default branch `main` at `9362d9a696de9cd5259b9d2b7da1bd330d76e3d8`. Current registry was read without a ref at blob `6fa4347bd1abdc556fa44f3c284e687cbef9f00e`. This is a source/packet evidence update; the shared registry file is not changed in this window.
- **New policy evidence:** `GET /repos/onedayonemasterpiece/rkb-comment/branches/main` returned `protected=false`, `protection.enabled=false`, and `required_status_checks.enforcement_level=off` with empty `contexts` and `checks`. `GET /repos/onedayonemasterpiece/rkb-comment/rulesets` returned `[]`. The current GitHub REST documentation states that the repository ruleset-list endpoint defaults `includes_parents=true`, so it includes rulesets configured at higher levels; an empty response therefore means there are no repository or parent/inherited rulesets to match `main`. Combined with the disabled classic protection above, the required-check/branch-policy gate for PR #18 is resolved: no classic branch protection or applicable rulesets were returned. References: https://docs.github.com/en/rest/repos/rules#get-all-repository-rulesets and https://docs.github.com/en/rest/repos/rules#get-rules-for-a-branch.
- The more specific `GET /repos/onedayonemasterpiece/rkb-comment/rules/branches/main` endpoint remains unavailable through the connected GitHub action (connector rejected the route before an API response). GitHub documents it as an all-active-rules view across repository/organization levels and says it requires Metadata repository read permission. It is not treated as an API 403 or proof of a rule; the successful `rulesets` inventory with its documented parent inclusion is the sufficient alternative here because it returned no rulesets at any level.
- **PR candidate remains unaccepted:** PR #18 is OPEN, non-draft and unmerged; head `98c2f37c908391c3153db7495761a5b2582d5f7b`, recorded base SHA `7a05bb5bc406d15cae0e1202c99565053c557d28`. The first post-policy read returned `mergeable=true`; the subsequent post-packet read returned `mergeable=false` after `main` advanced to `3f44bc21e7bf04681172b854d99c6e490ffc7adf`. The normalized PR result supplied no reason for the false value, so its cause is UNKNOWN; do not infer conflicts or try a force update. The inherited exact candidate suite remains 6 passed (child job `job_ef9fbdfe4f77427df94cfb29`, operation `op_a5d88703f63912bcf13740b4`); this window did not rerun it. After FIOO-010 releases the shared Notebook writer, the implementation child must reconcile/rebase the candidate against the then-current `main`, inspect the exact diff, rerun the distinguishing test on those exact bytes, and then use the normal PR merge path. No merge or bypass occurred here.
- **Single-writer boundary:** FIOO-010 owner window `1745982b-d717-4746-b315-784bdfcf2945` claimed the Main Notebook writer scope in Slack `1798758262.035559`. Its saved workspace is being recovered; do not enter, stage against, edit, or merge the shared Notebook while that claim remains active. RKB-MAIN-006 has no active child writer (prior child `f2cb330c-8be3-4106-8bc2-314037132bb9` is terminal), but its PR changes the same Main Notebook file. The next implementation action is normal PR integration/rebase/test/merge after FIOO-010 releases that shared Notebook writer; then perform the packet's one justified Main run and same-run output readback.
- **This window's evidence:** class C, read-only policy discriminator. Task claim at Slack `1798758438.759109`; prior bounded M006 claim was released at `1798757782.973289`. No source code or tests changed; no new child dispatch, PR mutation, merge, Kaggle push/run, provider reservation/send, SQL/DB/Dataset write, VK action, or workspace cleanup occurred. Product acceptance remains FALSE; task remains IN_PROGRESS and the overall product goal remains open.


## Owner-relevant result

Main version `/40` reached Dataset-backed PostgreSQL and initialized the shared read-only RKB CLI, but a single source-triage model request returning HTTP 403 `provider.auth / RegionError` aborted the whole Papermill run before the inner monitor cycle, metrics, and checkpoint could complete. The prior `RKB-MAIN-005 NO_CHANGE` result covers a different class: post-level `provider_free_limit` items were already isolated and the crawler continued. It does not cover this source-level exception path.

The required correction, subject to current candidate/source-contract verification, is per-source failure isolation: a failed model decision remains uncertain and is recorded as `review` (never `include` or `exclude`), its failure remains observable in the existing audit/metrics contract, and the cycle continues with the remaining work. Do not retry, rotate to another model, or change provider/quota policy.

## Exact production evidence

- Main kernel: `154177798`, kernel slug `zigomaro/rkb-vk-comments-monitor`.
- Exact operation: version `/40`, official DevCoveer Kaggle CLI readback, profile `zigomaro`; terminal status `KernelWorkerStatus.ERROR`. Do not repeat, cancel, or re-push `/40`.
- Same-run Dataset `zigomaro/rkb-pg-checkpoints` was attached (blob 9,315,246,080 B); PostgreSQL 17.11 started in socket-only mode with `default_transaction_read_only=true`; same-run read-only SQL inventory exited 0 with 83 rows; Dataset/DB mutations were 0.
- Same run emitted `RKB_MAIN_SHARED_CLI_READY`; shared CLI source SHA-256 `f817f36a0be4e9727758c56cc7cf1ce3410c2d8bdaa64e4762158734e844fb23`.
- Exact failure in the /40 log: Papermill `In[6]`, call chain `run_preview_cycle → triage_source → run_opencode_source_triage → _run_opencode_json`, source ID `2443721`. At UTC `1798648549.193`, OpenCode v2.7.0 / `opencode/big-pickle` received HTTP 403 `provider.auth / RegionError`, message `This model is not available in your country`.
- Exact log SHA-256 `ab307de560ba7c4cd5938d006059af1c603378e8bd28cdd9103186073e185321` (29,169 B). No `rkb.local-search-result`, actual passage/source/page locator, same-turn provenance, completed inner monitor cycle, or accepted checkpoint/metrics appeared.
- SQLite/checkpoint bytes and SHA remain UNKNOWN because the existing protected-file read/hash path returned `secret_path`; do not bypass it.
- Prior `RKB-MAIN-005` evidence is explicitly distinct: its v37 output had 8/8 post-level `provider_free_limit` errors (9 physical quota rejects among 48 calls), while 19 source samples had zero source-triage errors. The accepted NO_CHANGE disposition remains valid for that earlier failure class.

## Code-path evidence and hypotheses

- The exact /40 traceback proves the source inference exception escaped the source callback and terminated the Notebook execution.
- Read-only inspection of the prior pulled Main Notebook showed `run_opencode_source_triage` calling `_run_opencode_json` without local exception mapping. In the same source, `run_opencode_rkb_screening` catches an individual search/review failure and returns an explicit `status=unavailable`. Treat this prior-source inspection as a hypothesis about the current candidate, not permission to skip re-verifying the exact current candidate SHA.
- **Hypothesis:** the minimal root defect is missing item-level containment around the source inference call; the monitor's source callback contract can preserve the sample as uncertain `review` and continue.
- **Strongest counterargument:** the precise source-sample audit schema and metrics semantics must be checked on the current Main candidate and its producer contract; a broad catch could hide an application/schema bug or miscount normal reviews as provider errors.
- **Cheapest discriminator:** inspect the exact selected candidate Notebook and source-sample audit contract in the isolated handoff, then add one focused mocked regression for the exact provider `RuntimeError`/403 class. No live provider request is needed for this test.

## Required implementation and acceptance

1. Reconcile the exact current Main candidate base and embedded source SHA in the dedicated task workspace. Do not use the protected shared checkout, the prior INT-001 handoff, another task's worktree, PG Lab, or `regional-knowledge-base` as the implementation target.
2. Confirm the current source callback's return contract and existing source-sample audit/metric schema before editing. Keep the diff limited to the Main Notebook and the smallest existing focused test/helper surface, if one is already available.
3. Isolate only the recognized inference/provider-unavailability failure from the source decision call. Return a conservative uncertain outcome (`review`), retain a fixed/bounded non-secret failure reason in the existing audit contract, and let the rest of the monitor cycle proceed. Do not persist the provider's raw error body or source post text beyond existing retention policy.
4. Do not turn unavailable inference into `include` or `exclude`; do not alter UR-025, source eligibility, quota policy, search timeout, retry/fallback/model rotation, controller/accounting, credentials, or VK behavior. Do not mask unrelated local programming, validation, or schema errors with a broad catch.
5. Add a deterministic offline regression: mock the exact `_run_opencode_json` boundary to raise a synthetic 403 `RegionError`; assert one attempt only, conservative `review`, explicit error observability without raw exception text, and continued processing/checkpoint through the existing callback/cycle contract. Keep success-path output unchanged.
6. Run the focused regression, relevant existing suite, Notebook JSON/AST/cell checks, and compare the net diff. Report changed paths and net lines, and what was deliberately not added.
7. Sponsor acceptance then uses the changed Notebook/source pins for one genuinely value-bearing Main run, only after the active exact same-kernel operation is terminal. Follow that exact official push/run to terminal and verify the source failure no longer aborts the cycle, same-run outputs/checkpoint and monitor/backlog deltas are present. Provider same-turn passages remain separately subject to INT-001/FIOO acceptance.

## Devserver simplicity and change boundaries

The user-provided `devserver-simplicity` skill was read for this diagnosis. Before edits, the child must re-read the current exact candidate and state: who observes this failure/how often; the exact observed behavior; the root component; the existing mechanism; and one distinguishing test. Prefer subtraction and the smallest diff. Add no state, flags, modes, retries, queues, caches, new recovery layer, or model fallback.

No PostgreSQL/BGE or Dataset blob download to DevCoveer. Main kernel `154177798` is the sole integrated production target. SQL is read-only. No VK writes/comments/posts/replies, raw credentials, controller bypass, Dataset/DB mutation, PR merge, or deploy.

## Current execution correction — 2026-12-30 — keyed workspace route verified

The former blocker below is retained as historical diagnosis, but is no longer current. The older typed convenience wrapper exposes only `base_sha`, `patch` and `patch_sha256`; the active cache-resistant route `direct_ops_v2` `describe(stage_source_handoff)` under `project=rkb-comment` explicitly includes optional nonblank `workspace_key`. Do not use the narrower wrapper for this attempt; no schema or isolation policy was weakened.

- Exact current default-main base: `39424057c3bef4828f58d7c979e82d9289e7cef7`; fetched through the supported project `git_fetch origin main` operation `op_13192028aacdecc13b91b803` without switching or modifying the checkout.
- Unique `chatgpt_start.request_id=workspace_key`: `rkb-main006-source-error-isolation-20261230-1738z-01`.
- Staged handoff: `src_6990858ac94ddb5de9918270`, project selector `handoff:src_6990858ac94ddb5de9918270`; exact empty patch SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`; staging operation `op_a27d0f36abb9c1f2737a1b11`; `baseOnly=true`, `reused=false`.
- One immediate desktop Launcher child: job `31b29bb7-3f53-46ba-9c40-29964880b01f`, created `2026-12-30T17:37:51.130Z`, claimed `17:38:03.472Z`, sent/model started `17:39:01.040Z`, chat `6b3541a5-7a74-83eb-a238-5bab5c238ac7`; child-specific TASK CLAIM Slack `1798652397.334069`. Canonical task is now `IN_PROGRESS`; the child owns only its isolated implementation workspace, while the parent Global Driver remains sponsor for candidate review and Main push/readback.
- Canonical registry transition: commit `c62fdcd22ddf7c5f6b29447272b2dc9efd87cdda`, blob `1b46bb5c6b7c2754af6474169af27be4ba7b1152`; current Handoff and Worklog record the attempt.
- No second handoff, old INT-001 handoff, shared checkout or different task workspace was used. No Notebook edit, tests or Kaggle operation has yet occurred.

## Child CHANGE START and exact current Main source pin — 2026-12-30T17:42Z

Child executor task claim Slack `1798652397.334069`; [CHANGE START] Slack `1798652529.821649`. Launcher job `31b29bb7-3f53-46ba-9c40-29964880b01f`, chat `6b3541a5-7a74-83eb-a238-5bab5c238ac7`, unique request/workspace key `rkb-main006-source-error-isolation-20261230-1738z-01`.

The exact current Main Notebook was pulled read-only using official Kaggle CLI with `project=rkb-comment`, cwd verified as `/home/dev/projects/rkb-comment`, then materialized into the dedicated handoff: `rkb-vk-comments-monitor.ipynb`, 412,537 bytes, SHA-256 `111769cff8fb41dc4943ba56adf7308720daaf35e4e3bcc85b00c804c2718f02`. Exclusive handoff `src_6990858ac94ddb5de9918270`, detached HEAD/base `39424057c3bef4828f58d7c979e82d9289e7cef7`, tracked workspace digest `4ac884b846518376095e8d1b708ff3198df372a1cde2e968fec2caa904216ac9`.

Intended sole production path is this Notebook. The executor is now pinning the exact `run_opencode_source_triage` callback, existing source-audit fields and screening peer before any edit. No code edit, test receipt, Kaggle push/run, provider request or other side effect is claimed yet. Candidate implementation remains limited to the observed 403 provider-unavailability failure; exact audit contract and exception class determine the narrow catch. Parent Global Driver remains sponsor/reviewer; child alone owns the isolated handoff writes.

## Historical execution and workspace blocker (superseded by current execution correction)

This is an implementation task, so it must run as one immediate desktop Launcher child after the existing READY row is atomically claimed and a unique keyed Source Handoff workspace is created using that same `chatgpt_start.request_id` as `workspace_key`. A separate workspace is required for this attempt; never reuse an existing handoff.

Observed live Source Handoff schema digest: `46bca1e5b9259fc33ae87529ae43673dd5a73393a53b441920f845f9db996546`. The available typed `stage_source_handoff` action exposes only `base_sha`, `patch`, and `patch_sha256`; it has no `workspace_key` or `request_id` input. Its contract also says identical inputs reuse the same handoff. Therefore this window did **not** dispatch a child, did not substitute a Launcher job/chat ID for `managed_worktree.task_ref`, and did not reuse the existing INT-001 handoff. This is a precise Source Handoff capability/schema mismatch, not a missing native `task_ref` blocker.

**Unblock action:** make the required request-keyed Source Handoff call available under the exact live schema, then stage the empty SHA-pinned patch from the exact current default-main base using the unique Launcher request_id as workspace_key; immediately start the desktop child. Do not weaken workspace isolation or work in the shared root as a workaround.

## Closure

DONE only when the focused regression and relevant suite pass on the exact candidate, the changed Notebook is accepted by one value-bearing Main run with terminal same-run readback, and the exact behavior above is observed. A local test, task dispatch, Markdown update, Kaggle push receipt, provider COMPLETE, or the absence of another failure is not runtime acceptance. Overall product goal remains open; `goal_done=false`.


## Sponsor source trace and stale-attempt takeover — 2026-12-30 18:00Z

This is additional read-only evidence from the prior pinned Main candidate, not permission to skip re-pinning the exact current Main Notebook in the new attempt.

- Prior candidate: `rkb-vk-comments-monitor.ipynb`, 412,537 B, SHA-256 `111769cff8fb41dc4943ba56adf7308720daaf35e4e3bcc85b00c804c2718f02`; prior isolated handoff `src_6990858ac94ddb5de9918270`, base `39424057c3bef4828f58d7c979e82d9289e7cef7`. All 9 diagnostic scripts and Notebook bytes remain preserved in that stale workspace; no tracked edits were present.
- Exact prior-candidate source trace: Cell 5 `_opencode_provider_limit` lines 400–437 classifies free-limit and HTTP 429 only. Cell 5 `_run_opencode_json` lines 508–515 appends the existing `OPENCODE_MODEL_USAGE` record with `status=inference_error` and raises `RuntimeError("OpenCode inference failed for " + context + ": " + detail)` for a nonzero OpenCode subprocess result. Cell 5 `run_opencode_source_triage` lines 1028–1032 invokes this boundary without local mapping, then validates/returns the model decision.
- Important correction to the original hypothesis: Cell 1 `run_preview_cycle` lines 2501–2520 catches `TriageUnavailable`, but only `provider_free_limit` increments shared `errors` and continues; any other `TriageUnavailable.reason` sets `stop_reason` and stops the cycle. Merely wrapping RegionError as another generic `TriageUnavailable` will therefore NOT satisfy the requirement.
- Existing evidence path: Cell 6 `record_source_audit` writes the returned `opencode` dict into `triage_audit_rows["source_samples"]`; Cell 7 summary counts its `decision` by source type. Cell 7 sanitizer removes raw post/attachment text. Existing `inference_error` usage entry retains the failed inference class. A narrow local mapping in `run_opencode_source_triage` from only the exact observed RegionError to ordinary `decision=review` with a fixed reason can reuse these existing paths without changing the source loop or schema; nonmatching RuntimeErrors and validation faults must propagate unchanged.
- Distinguishing test: mock only `_run_opencode_json`; assert exact composite provider.auth/RegionError/country-unavailable marker returns `review`, fixed reason, existing model id, and no raw body; assert a nonmatching RuntimeError is re-raised; assert a normal parsed success result is unchanged. No retries/fallback/controller changes.
- A full prior-handoff inventory showed no `tests/` directory and content search scanned 75 files / 5,325,992 bytes without finding an existing focused test surface. This is not a blanket claim about a newly pinned candidate; the new child must confirm the new base. Do not add a new test harness/module for convenience. Use a minimal ephemeral deterministic regression if no existing focused test surface is available.
- Read-only evidence operations: source parser `op_6296d2b36970f4ced8d4a691`; exact provider function `op_d81536edffbe3b12839972a2`; full callback/audit source scan `op_b5f1a7e11137f34e69352602`; test-surface/root search observed 18:00:38Z, complete scan, `confirmed_no_matches=false` because one file was skipped but no tests directory was present. No source file changed and no test ran in this sponsor trace.

## Takeover state

Old child attempt `31b29bb7-3f53-46ba-9c40-29964880b01f` / chat `6b3541a5-7a74-83eb-a238-5bab5c238ac7` last substantive report `2026-12-30T17:42:12.283Z`; after exact handoff/process verification it is stale for task ownership. Preserve old workspace `src_6990858ac94ddb5de9918270` and all its untracked candidate/diagnostic files untouched. Do not merge any candidate until sponsor review.

New immediate implementation attempt: request_id/workspace_key `rkb-main006-source-error-isolation-20261230-2005z-02`; exact default-main base `24621c54f1a93e7f1a3f88069327a2bf990e7371`; handoff `src_4f630545e72be8671d0debc8`; stage op `op_8976ccc81fcbcca04ab9a547`; Launcher job `b30c9d0f-1fbe-49d1-a5ee-13bd6160a0b7` was queued at `2026-12-30T18:03:49.226Z` (delivery/model start and child task claim still pending at this packet revision). Parent recurring window/job `21456fe4-2f2b-4d94-bb06-4da67bedc7ef` holds Global Driver sponsor responsibility only; PG Steward, FIOO and FQO are not transferred. Parent owns Main integration and all push/run/readback decisions. No Kaggle/provider/DB/Dataset/VK side effect or code change is claimed. Product goal stays open.


## 2026-12-30 18:12Z — child delivery blocker and sponsor-resolved source-read path

The first child job `b30c9d0f-1fbe-49d1-a5ee-13bd6160a0b7` returned `model_status=blocked` at `2026-12-30T18:08:12.105Z`, before it pinned the Main Notebook or edited/tests anything. Exact first report used inaccurate shorthand: the DevCoveer `kaggle_cli` wrapper rejected `handoff:<id>` in its `project` argument during pre-execution selector validation; the installed Kaggle CLI was not invoked. The child's `kaggle_profiles` lookup returned Unknown tool; new handoff remained clean at base `24621c54f1a93e7f1a3f88069327a2bf990e7371`, no candidate Notebook, no code/tests. This was a tool-interface mismatch, not a Kaggle/provider/product/runtime incompatibility and not a reason to request owner permission to change selector scope.

The Global Driver sponsor verified official DevCoveer CLI syntax in this window:
- Safe help command through `mcp__Codex_DevCoveer__kaggle_cli`, `project=rkb-comment`, argv `kernels pull --help`: resolved profile `zigomaro`, executable `/home/dev/.local/bin/kaggle`, exit code 0.
- Help confirms `kernels pull` accepts `-p / --path PATH` as its explicit destination folder.
- Sponsor decision at active Slack root `1798653918.246599`, message `1798654251.115669`: invoke official CLI with normal `project=rkb-comment` solely for account routing (which resolves zigomaro), while passing the exact absolute handoff worktree path as `-p`. This is a read-only source acquisition into the isolated handoff, not a Kaggle kernel mutation:
  `kernels pull zigomaro/rkb-vk-comments-monitor/40 -p /home/dev/.local/share/openai-codex-mcp/handoffs/src_4f630545e72be8671d0debc8/worktree`.
  Do not fetch Dataset/DB/output files or use another destination. All subsequent project probes/reads/writes/tests/Git continue exclusively on `handoff:src_4f630545e72be8671d0debc8`; verify the protected shared checkout stayed unchanged. If this CLI command fails, stop and report exact error without alternate destination.
- The exact skill was independently read from current upstream default main: blob `dbc6271eecf2ba12a261bdcf6f009424cc432412`.

The same implementation child/chat is continued, with no new handoff or implementation request key:
- Original child Launcher job `b30c9d0f-1fbe-49d1-a5ee-13bd6160a0b7`, chat `6b3547b0-4d30-83eb-9ca4-89d8691dee9e`, task request/workspace key `rkb-main006-source-error-isolation-20261230-2005z-02`.
- Continuation Launcher job `08e34731-6a62-4c02-829f-dd4ff60ab027`, continuation request `rkb-main006-kaggle-pull-path-20261230-2015z-01`, same chat and handoff. Status at 18:11:31.579Z was `claimed`, execution `not_started`, preloaded to durable local Chrome queue; this is NOT delivery confirmation. Do not create a duplicate while queued.
- Active coordination root remains `C0C8RT9JB2P / 1798653918.246599`; sponsor decision `1798654251.115669`, sponsor continuation heartbeat `1798654278.996309`.
- No candidate Notebook bytes/hash, callback re-pin, code edit or regression receipt exists yet. The initial handoff was clean/no changes at `2026-12-30T18:07:19.757535Z`, base SHA above, tracked digest `0cd1f58abe815dbc68b2696c08c741dd07f06b7e4044fb507158a63e573795f3`.

Parent remains Global Driver sponsor and owns review/integration/Main push/run/readback. PG Steward, FIOO and FQO are not transferred. Old child/handoff `src_6990858ac94ddb5de9918270` remains preserved. No code/test, provider request, Kaggle push/run, DB/Dataset/VK mutation, PR, merge or deploy is claimed. Product goal stays open; `goal_done=false`.


## 2026-12-30 18:14Z — same-chat continuation blocked; Launcher successor fallback created

Continuation job `08e34731-6a62-4c02-829f-dd4ff60ab027` (request `rkb-main006-kaggle-pull-path-20261230-2015z-01`) was not delivered into the old child chat. At `2026-12-30T18:14:15.301Z`, Launcher marked it `blocked`: the ChatGPT conversation `6b3547b0-4d30-83eb-9ca4-89d8691dee9e` was unavailable; readback showed a blank composer and zero user/assistant messages, so no prompt was sent. Launcher automatically created fallback job `cd9b37fa-9d9d-495f-b234-232e99c47c45`, `fallback_of=08e34731-6a62-4c02-829f-dd4ff60ab027`, `handoff_reason=definitely_blocked`, with the same continuation prompt and active Slack thread URL. Initial fallback status was queued / no `chat_id` / execution not_started. Follow this exact successor; do not retry either predecessor job and do not stage a new Source Handoff.

Same implementation task/request/workspace remains: `rkb-main006-source-error-isolation-20261230-2005z-02`; exact base `24621c54f1a93e7f1a3f88069327a2bf990e7371`; handoff `src_4f630545e72be8671d0debc8`. Original first job `b30c9d0f-1fbe-49d1-a5ee-13bd6160a0b7` is blocked before source pin/edit, no code/tests. Continuation `08e...` sent nothing; fallback `cd9...` is the only next delivery to follow. Slack fallback evidence: active root `1798653918.246599`, message `1798654474.153539`.

Historical 18:16 snapshot: this exact command was prescribed, while the pull receipt and file readback were still pending. Superseding confirmed outcome: the same route later succeeded (see `Corrected Kaggle CLI / Source Handoff routing` below). The command did not perform a Kaggle push/run or provider, DB/Dataset/VK mutation. Product goal stays open; `goal_done=false`.


## 2026-12-30 18:15Z — fallback delivery confirmed

Launcher fallback `cd9b37fa-9d9d-495f-b234-232e99c47c45` (fallback_of `08e34731-6a62-4c02-829f-dd4ff60ab027`) was sent/delivered to new ChatGPT chat `6b354a2a-b910-83eb-ba0e-ebb88e7bc9da`, claimed at `2026-12-30T18:14:35.808Z`, reported/delivered at `2026-12-30T18:15:15.839Z`; initial execution state `awaiting_confirmation`. This is the same continuation prompt and same implementation attempt; task request/workspace key `rkb-main006-source-error-isolation-20261230-2005z-02`, exact base `24621c54f1a93e7f1a3f88069327a2bf990e7371`, handoff `src_4f630545e72be8671d0debc8` unchanged. The earlier continuation `08e...` was not sent, and the original child chat was unavailable (zero user/assistant messages); do not retry either predecessor. Follow only fallback job/chat. Slack evidence active root `1798653918.246599`, delivery message `1798654524.921769`. No source pull/edit/test confirmation yet; no Kaggle kernel mutation/provider/DB/Dataset/VK action. `goal_done=false`.


## 2026-12-30 18:16Z — exact Main /40 Notebook source pinned in new handoff

Read-only parent probe of the child-owned handoff `handoff:src_4f630545e72be8671d0debc8` observed `rkb-vk-comments-monitor.ipynb` as the only new untracked file (412,537 bytes). Exact `file_sha256` read at `2026-12-30T18:16:27.430677Z`: SHA-256 `111769cff8fb41dc4943ba56adf7308720daaf35e4e3bcc85b00c804c2718f02`, size 412,537, `changed_during_read=false`. This exactly matches the prior candidate /40 source hash. At `18:16:18.463800Z`, `git_state` showed detached HEAD `24621c54f1a93e7f1a3f88069327a2bf990e7371`, tracked digest `0cd1f58abe815dbc68b2696c08c741dd07f06b7e4044fb507158a63e573795f3`, no staged/unstaged tracked changes, no conflict, one untracked Notebook only. This is sponsor read-only verification; child remains exclusive Notebook writer.

No callback re-pin/AST result, edit, focused regression or [CHANGE RESULT] exists yet. The initial implementation child job `b30c9d0f-1fbe-49d1-a5ee-13bd6160a0b7` blocked before source read; Launcher fallback `cd9b37fa-9d9d-495f-b234-232e99c47c45` was delivered to chat `6b354a2a-b910-83eb-ba0e-ebb88e7bc9da` and is model started at `2026-12-30T18:15:19.942Z`. Slack source pin readback is message `1798654603.727959` in active root `1798653918.246599`. No Kaggle push/run, provider, DB/Dataset/VK mutation. Product goal stays open; `goal_done=false`.


## 2026-12-30 18:19Z — Global Driver window result and handoff

Parent window/job `21456fe4-2f2b-4d94-bbb6-4da67bedc7ef` completed its sponsor-source-read work and relinquished Global Driver in Slack `1798654692.826629`, active root `1798653918.246599`. The current task row remains IN_PROGRESS; no acceptance/closure. New Global Driver window must audit roles independently and take only the unheld sponsor role; PG Steward was independently held/relinquished by window `8780934b-687f-43d4-b5f3-2477f2c2bb28`, FIOO and FQO are not bundled.

The only active implementation child is fallback job `cd9b37fa-9d9d-495f-b234-232e99c47c45`, chat `6b354a2a-b910-83eb-ba0e-ebb88e7bc9da`, `model_status=started` at `2026-12-30T18:15:19.942Z`; its heartbeat `1798654531.923859`. It owns only the exact handoff `src_4f630545e72be8671d0debc8`/Main Notebook source callback and ephemeral offline regression. Do not retry prior child jobs `31b29...`, `b30c...` or continuation `08e...`; the first old handoff `src_6990858ac94ddb5de9918270` remains untouched. Follow the fallback only.

Exact Notebook source pin in the new handoff, parent read-only verified: `rkb-vk-comments-monitor.ipynb`, 412,537 B, SHA-256 `111769cff8fb41dc4943ba56adf7308720daaf35e4e3bcc85b00c804c2718f02`; observed `file_sha256` at `2026-12-30T18:16:27.430677Z`, `changed_during_read=false`. Git state at `18:16:18.463800Z`: HEAD `24621c54f1a93e7f1a3f88069327a2bf990e7371`, tracked digest `0cd1f58abe815dbc68b2696c08c741dd07f06b7e4044fb507158a63e573795f3`, one untracked Notebook, no tracked/staged/unstaged changes. Slack source pin `1798654603.727959`.

Exact technical fix hypothesis and required three test scenarios remain in the packet above. No code change, tests, Kaggle push/run, provider, DB/Dataset/VK mutation, PR, branch, merge or deploy. Remaining unknowns: callback diff and AST, exact offline regression output, final Notebook SHA, Main integrated launch/readback/checkpoint, real model same-turn passage/source/page/provenance results. Main /40 stays terminal; never rerun. `goal_done=false`.

## 2026-12-30T19:02Z — Main /41 terminal readback; post-triage error precedes source callback

**Sponsor window/job:** `bdcb232c-abfa-49bb-98ae-4cbcbd612d67`, Global Driver only; active Slack root `C0C8RT9JB2P / 1798653918.246599`, START/TAKEOVER message `1798657267.048279`.

- Official DevCoveer Kaggle CLI exact-version status for `zigomaro/rkb-vk-comments-monitor/41`: profile `zigomaro`, project `rkb-comment`, executable `/home/dev/.local/bin/kaggle`, exit 0, `timed_out=false`; terminal `KernelWorkerStatus.ERROR`. No duplicate push/run/cancel.
- Sponsor re-read verified candidate Notebook SHA-256 `eaed5dd1a888400b0d528c29bcfdee874d7f0bdde87924cb4d4194c7bf48d62e`, 413,173 bytes; metadata SHA-256 `de298aec2a8ab3e1704556b12306fcc6c50aa87f8a6a0e66fd5a095f42a0a8ed`.
- Exact `/41` run log `.rkb-main006-output-41/rkb-vk-comments-monitor.log`: 29,355 bytes, SHA-256 `253e4681682692a3d32f3b5aa577a47c9224941e3f8589a83a26ae48458ff108`.
- `/41` successfully attached `zigomaro/rkb-pg-checkpoints` (blob 9,315,246,080 bytes), started PostgreSQL 17.11, socket-only/TCP disabled, `default_transaction_read_only=true`; read-only SQL inventory exited 0 with 83 rows. PG receipt SHA-256 `e8d6a699793b3592e8a43c0b7b9a5ef8edb016885478ae126836aff3cb391764`; `database_mutations=0`, `dataset_mutations=0`.
- Papermill failed at `In [6]` after 692.99 seconds, before the monitor cycle completed: `run_preview_cycle → collect_wall → triage_post → run_opencode_post_triage → _run_opencode_json`, post ID `362951`. OpenCode v2.7.0 / `opencode/big-pickle` returned HTTP 403 `provider.auth / RegionError`; the exception escaped the post callback.
- This does **not** disprove the source-level code correction, but `/41` did not reach a successful cycle or provide evidence that `run_opencode_source_triage` itself was exercised after the fix. Therefore MAIN-006 remains `IN_PROGRESS`; no same-run checkpoint, cycle metrics, page/source/backlog deltas, SQLite acceptance, or RKB passage/source/page/provenance was accepted. No protected SQLite path bypass was attempted.
- The post-level failure is a distinct concrete call-site defect. It is now tracked separately in `RKB-MAIN-007` (`main.post-triage.provider-auth-error-isolation`) so MAIN-006 remains narrowly scoped to source triage. MAIN-007 must be fixed in a distinct isolated handoff; no overlapping Notebook writer is active in this MAIN-006 handoff.
- Next MAIN-006 discriminator: after MAIN-007 post-triage containment is integrated into one changed Main candidate and the shared Main operation is terminal, a single sponsor-controlled changed run must complete the inner cycle and demonstrate the source callback guard on an ordinary source decision. Do not retry `/41` or treat PG startup/SQL success as Main cycle acceptance.



## Corrected Kaggle CLI / Source Handoff routing — verified 2026-12-30

The initial failure was misdescribed as a Kaggle CLI rejection. The DevCoveer `kaggle_cli` wrapper rejected `handoff:src_4f630545e72be8671d0debc8` supplied as its `project` argument before invoking the installed Kaggle executable. No Kaggle request was made by that failed call. The `kaggle_profiles` lookup was also an unavailable tool; it was not needed.

Correct selector contract: use `project="rkb-comment"` for `kaggle_cli` account/cwd routing (profile `zigomaro`, cwd `/home/dev/projects/rkb-comment`). The exact `handoff:<id>` selector is only for local `project_probe`/`project_action` operations. For source acquisition, pass the absolute path of that same handoff's `worktree` through Kaggle CLI `-p` / `--path`; after the pull, use the handoff selector for local reads, writes and tests.

Successful read-only source receipt: `kaggle_cli(project="rkb-comment", argv=["kernels","pull","zigomaro/rkb-vk-comments-monitor/40","-p","/home/dev/.local/share/openai-codex-mcp/handoffs/src_4f630545e72be8671d0debc8/worktree"])`; executable `/home/dev/.local/bin/kaggle`; exit code 0; `timed_out=false`; stdout identified the exact handoff destination; stderr empty. Notebook `rkb-vk-comments-monitor.ipynb`: 412,537 bytes, SHA-256 `111769cff8fb41dc4943ba56adf7308720daaf35e4e3bcc85b00c804c2718f02`. Slack child result/readback: `1798655065.872599`. No Kaggle push/run, provider request, DB/Dataset/VK mutation occurred in this source-read operation.

Future diagnosis rule: do not label a DevCoveer selector-validation error as a Kaggle/API/authentication/region outage. Record whether the wrapper invoked the CLI (provider/executable reached) before assigning the failure to Kaggle.

## 2026-12-30T20:06Z — Sponsor acceptance from Main /42

- Same exact changed Main kernel 154177798 /42, Notebook SHA-256 8c0b094618634317984333e68d737b38b05a73234a2ab9e8d433a3953d1e950d, completed terminally. Inner run rkb-vk-monitor-20261230T193456Z reached status=complete, stop_stage=cycle_complete, errors=0.
- The prior failing source callback item is explicitly reproduced in the audit: source owner 2443721, decision=review, reason=opencode_provider_unavailable. The receipt records source_triage_attempted=20, source_triage_assessed=20, source_triage_errors=0, sources_reviewed=14, sources_included=3, sources_excluded=3.
- Audit SHA-256 a2bb09a8f1d5144cbebc44cc3a9ca8e25cbf2ff6c301b4c787ed6edf00b3970b; run receipt SHA-256 c674a20ff703324771e11569c4a70ca71aee48f71e206fcdca8856b6442eeec4. This satisfies MAIN-006's distinct source-callback runtime discriminator after MAIN-007 integration. No /41 retry or additional run.
- Remaining product blocker is not this callback: the same run's native OpenCode RKB adapter live test invoked rkb_search and returned TimeoutError, evidence=[]; live test failed while mock same-turn test passed. Preserve INT-001/FIOO as open.


## 2026-12-31T21:12Z — Main v49 source provider-rate-limit regression; reopen same Problem Key

**New production counterexample.** The accepted /42 result remains valid for the exact HTTP 403 provider.auth / RegionError source-triage case. It does not cover the separately classified OpenCode provider_rate_limit exception observed in the later integrated Main /49 run. Per the canonical task rules, a recurrence/new error class after a claimed fix reopens this same Problem Key; do not create a duplicate task.

- Main kernel 154177798, version /49, exact integrated Notebook blob d37f2e4ed1a1951b63455dfd3c6ec2370460fe5e, SHA-256 cb42893da7d2559fc42e8954ba518c6f982652c62033ec13b920a7b859525b55.
- Inner run rkb-vk-monitor-20261231T204229Z, terminal provider state COMPLETE but inner run partial; run-receipt.json 23,384 B / SHA-256 d413f7df756f5197f3bb7790b1ec6c4d767aa8039deabf7dd2168c6122c61e2e; triage-audit.json 29,924 B / SHA-256 afe7088227161fcc7aa0232a6e9c0c82e7d113ae0e0f5daef0cd403c64be0296; checkpoint-integrity.json 396 B / SHA-256 fdfc66b6eef405fe4206b1d2429b3c6d25dc2ccee24a240e5bdb4d20948d9929.
- Source sampling: 10 OpenCode source attempts; 9 inference_ok, 1 provider_rate_limit on model alias opencode/crux-alpha-free, discovered source 767335257, retry_after_ms=6746. No raw credentials/provider body accessed.
- Receipt records stop_reason=provider_rate_limit, stop_stage=crawler_source_sampling, wall_pages=0, wall_items_fetched=0, new_posts_seen=0, opencode_post_model_request_attempts=0; triage audit posts=[]. The source sampler turns the single typed exception into a cycle-wide stop, and the later monitor-wall loop skips every selected source while any stop_reason exists.
- PG/Dataset in the same Main runtime did start read-only PostgreSQL and the shared CLI returned 9 real passage results across 3 queries; result was partial due bounded_candidate_fusion_unverified. This does not substitute for actual post acquisition or source-native post text. No DB/Dataset writes occurred. SQLite was not directly read; its checkpoint manifest was treated only as manifest evidence, not independent byte verification.

**Exact code-path defect.** TriageUnavailable inherits RuntimeError. run_opencode_source_triage() currently handles the known 403 RegionError in its except RuntimeError mapping but re-raises a TriageUnavailable(reason="provider_rate_limit"). run_preview_cycle() then treats every source-triage TriageUnavailable except provider_free_limit as a cycle-wide stop, suppressing the later monitor-wall source loop. The current _run_opencode_json() already makes one request and raises this typed reason; it must not be changed to retry or rotate models.

**Hypothesis.** The minimal correction is to map only TriageUnavailable(reason="provider_rate_limit") at the source-decision boundary to the existing conservative review return contract (fixed reason opencode_provider_unavailable, failed model alias from the existing usage ledger). Because the callback then returns a normal review, source sampling and the selected monitor-wall loop can continue. The provider attempt remains recorded by the existing ledger, including its retry-after metadata.

**Strongest counterargument.** A 429 may represent a broader provider/account limit rather than a model-local transient limit; continuing the configured sweep may therefore produce additional conservative reviews. The safe behavior is still to avoid retry/model rotation, keep the affected source in review, and let existing rate-limit handling/accounting surface subsequent failures rather than silently aborting unrelated wall acquisition.

**Cheapest distinguishing test.** On the exact run_opencode_source_triage() call boundary, make _run_opencode_json() raise TriageUnavailable("provider_rate_limit", context="new source 767335257", retry_after_ms=6746); assert exactly one model attempt, decision=review, the fixed non-secret reason, the attempted model alias from the existing usage ledger, and no raw provider body. Invoke a subsequent source decision to verify it still executes. Assert unrelated typed reasons still propagate and the accepted 403 RegionError mapping/success return remain unchanged. No live provider request is needed for the offline regression.

**Change boundary.** Only the narrow run_opencode_source_triage handler and one focused regression are in scope. Do not edit _run_opencode_json, model candidate selection/rotation, retry/backoff, rate-limit policy, quota/controller accounting, UR-025, source eligibility, metrics schema, queues, flags, caches, DB/Dataset, or VK behavior. Main /49 is terminal; parent Global Driver owns integration and any future changed Main push/run/readback.


## 2027-01-01T00:15Z — PR #19 merged; Main version 50 is running

**Canonical integration.** PR #19 (`https://github.com/onedayonemasterpiece/rkb-comment/pull/19`) was merged normally at `2027-01-01T00:10:38Z`. Merge commit and current `main` HEAD: `b83fbd3e84d840a8b1ca44b4b77c014fe1c81c72`; parents are exact base `9c287745b17da5253031714b3a0fd0b1d5ac960e` and tested candidate `834ccf35d041d56e79d3790b9ef570d0360a2ef4`. Merge contains only `notebooks/main/rkb-vk-comments-monitor.ipynb` and `tests/test_rkb_main_source_triage_provider_rate_limit.py`. PR #18 was closed at 00:13:47Z as superseded; its original branch/commit were not modified.

**Exact merged source and verification.** Notebook SHA-256 `3c233e68486f68fb5d2db516b02963ab0da10a41af662c4f04e7185daee249f7`; focused test SHA-256 `eb0d1dec71613effed25e8dc3ecc690d42345b47599d49e1938988666167ed28`. Candidate-focused run on exact pushed commit: `pytest -q tests/test_rkb_main_source_triage_provider_rate_limit.py`, 4 passed in 0.86s, operation `op_b03a1367a70bd0e5bd91e6ec`. Exact merged-main post-merge suite at HEAD `b83fbd3e84d840a8b1ca44b4b77c014fe1c81c72`: `pytest -q tests`, 40 passed, 2 skipped in 5.95s, operation `op_d4d22b74a7bce4c6d11e1be4`. Post-merge readback confirms exact expected Notebook/test hashes. No tests or code changes were made to unrelated files.

**Official Main launch.** `notebooks/main/kernel-metadata.json` SHA-256 `de298aec2a8ab3e1704556b12306fcc6c50aa87f8a6a0e66fd5a095f42a0a8ed`; metadata id `zigomaro/rkb-vk-comments-monitor`, id_no `154177798`, code_file `rkb-vk-comments-monitor.ipynb`, private=true; `dataset_sources` include `zigomaro/rkb-pg-checkpoints` and the existing monitor key/secret/state datasets. `kaggle kernels push --help` confirms default push executes; `--no-run` was not used. Fresh pre-push CLI status was `KernelWorkerStatus.COMPLETE`. Official CLI call using project `rkb-comment`, profile `zigomaro`, absolute `-p` directory `/home/dev/.local/share/openai-codex-mcp/handoffs/src_db1ba46e5a3d4e0fd653abd2/worktree/notebooks/main` completed exit 0 and printed `Kernel version 50 successfully pushed`. Immediate status was `QUEUED`; later same-kernel CLI status transitioned to `KernelWorkerStatus.RUNNING`. Last status read in this update: RUNNING; no run ID/session receipt has yet been returned.

**Current acceptance state.** Source fix is merged and locally verified, but production runtime acceptance remains FALSE until version 50 reaches a terminal state and its exact same-run outputs/checkpoint are read back. Do not duplicate or cancel the queued/running operation. At next check, query only `kaggle kernels status zigomaro/rkb-vk-comments-monitor`; once terminal, collect version-50 outputs and verify inner `cycle_complete`/errors, SQLite checkpoint bytes+SHA, source attempts/decisions and later source continuation, wall page/new-post counts, posts/audit, backlog deltas and any PG shared-CLI evidence. `KernelWorkerStatus.COMPLETE` alone is not inner product completion. No VK write, provider send, SQL/DB/Dataset write, or deployment action beyond the authorized Main monitor push occurred. A separate Kaggle MCP `kernels.get` read was denied (`Permission 'kernels.get' was denied`) and supplied no runtime evidence; official CLI remains the authoritative observed status here.

**Workspace preservation.** The exact task-owned handoff `handoff:src_db1ba46e5a3d4e0fd653abd2` remains the execution selector. Post-merge verification branch `chatgpt/rkb-main006-postmerge-verify-20270101-r1` is at `b83fbd3e84d840a8b1ca44b4b77c014fe1c81c72`, tracked workspace clean. The unrelated pre-existing untracked root Notebook remains exactly 423,549 bytes / SHA-256 `82eb687a4a050fe7ca36bb03b9b6be4d9218f7fdb46d9525f543af5dae42835c`. No dirty workspace was cleared, stashed, reset or overwritten.

**Task state:** `RKB-MAIN-006` remains `IN_PROGRESS`; do not transition to DONE until the exact Main runtime acceptance above is independently verified.