## CURRENT ACCEPTED RESULT — 2026-12-29T13:12Z — DONE

**Disposition: DONE for the PR #6 shared-CLI source-sync task.** The branch now contains the existing three-file CLI contribution on top of current canonical `main`, the exact current branch head passed the focused suite, and the PR remains open/draft/unmerged by design. This closes only RKB-PG-006; it does not claim live Dataset-backed retrieval or provider same-turn integration.

### Exact accepted state

- Repository: `onedayonemasterpiece/rkb-comment`; canonical `main` at acceptance: `5ae1b6a212714570c441d68505d8ea9b846f77dc`.
- Branch: `chatgpt/rkb-pg-cli-source-main-20261229`; remote HEAD and tested HEAD: `f69e8e7fe39e637e801ef6026f216ec6687a6cd3`.
- Merge commit tree: `9a9f5e818f3aa320b443d64ae9da79d7d6626a30`; exact ordered parents: [`5ae1b6a212714570c441d68505d8ea9b846f77dc` (current main), `6e00c7e4edbb07f88d36ce72e73fe62cc9da9cf7` (prior PR head)].
- Only the PR branch ref was changed. GitHub `update_ref` returned success with `force=false` and `expected_sha=6e00c7e4edbb07f88d36ce72e73fe62cc9da9cf7` (operation `op_fb3facc73cdb692ab02b0e2b`). No update to `main`.
- Exact original blobs retained: CLI `6b3d8db338f70c4cfd0751d0ca2b935998d036ed`; fixture `8bf3b2c4290ee2d5ea81b5e9fda306a1e858bf73`; tests `2d491101098b1cc2ca8659d66ec6b375b1edf298`.
- Current GitHub `main...branch` compare: `ahead`, 19 ahead / 0 behind; merge base is current main and exactly the three contribution paths are listed.
- Fresh raw PR read: OPEN, DRAFT, UNMERGED, `mergeable=true`, `mergeable_state=clean`. The PR base object still reports the older `base.sha=ba257e5912247adca4be44fffa5e618e1800faae`, and the PR-files endpoint still lists four already-main documentation changes in addition to the three contribution paths. This is stale PR snapshot metadata: the fresh explicit compare against current `main` is 19/0 with exactly three paths, and GitHub says mergeable/clean. No base retarget or merge was needed or performed.
- Exact clean test handoff: `src_088cd1c83fe2e0ea1aa5e69a`, project `handoff:src_088cd1c83fe2e0ea1aa5e69a`, detached HEAD `f69e8e7fe39e637e801ef6026f216ec6687a6cd3`, clean before/after, no source changes.
- Test operation `op_8e3c7173145080f0228770b1`, job `job_5c48e6d435a02d076c36715e`; `/usr/bin/python3`; exact command `pytest tests/test_rkb_pg_search_cli.py -q -p no:cacheprovider`; exit 0; **19 passed in 1.74s**.
- PR description refreshed through `github_pr_update` operation `op_fb3facc73cdb692ab02b0e2b` to show the current branch head, parent order, test receipt and remaining integration boundary.

### Root cause and repeat-prevention lesson

This was a one-off local ref/object-availability failure compounded by an unreliable Launcher fallback, not evidence that the whole DevCoveer tool was unavailable:

1. `stage_source_handoff` rejected a base SHA that was present on GitHub but missing from the project's local object database because local `refs/remotes/origin/main` was stale. The discriminating fix was an ordinary `git_fetch(origin, main)` with `checkout_updated=false`; no checkout switch or cleanup was needed.
2. One `remote_head` call returned `fresh remote branch response did not contain exactly one commit sha`. Instead of treating that as a task-wide failure, read the exact branch through GitHub REST and used Git Data tree/commit operations.
3. The Launcher same-chat continuation was blocked before delivery; its single automatic fallback later expired before delivery. That affected the delegated path only. It did not prevent direct DevCoveer/GitHub operations from finishing the work.

**Execution rule for subsequent tasks:** prefer direct deterministic DevCoveer operations for repository facts, Git, GitHub and tests; after any stale/missing-base error, fetch refs without checkout and re-read exact remote/local SHAs; after a malformed probe, use a second direct read surface such as GitHub REST; never infer that one failed probe means the tool/product is down; guard remote branch movement with an expected old SHA; verify remote branch HEAD, commit parents/tree, compare against current main and the exact tested HEAD independently. Do not start a code agent or create a new Launcher child merely to perform deterministic repository operations.

### Scope boundary

RKB-PG-006 is DONE. PR #6 intentionally remains OPEN/DRAFT/UNMERGED; no PR merge, deployment, Kaggle/Notebook, DB/Dataset, provider inference, VK, credential or ACL mutation occurred. PG-001 live Dataset-backed retrieval and native same-turn provider integration remain separate product tasks; this completion must not be used to set the overall persistent RKB product goal to done.

---

## CURRENT FALLBACK DISPATCH — 2026-12-29T12:52Z — same-chat continuation was blocked; Launcher fallback queued

- Same task / Problem Key: `RKB-PG-006 / pg.shared-cli.pr6-stale-main-branch`; no new ticket.
- Same-chat continuation request `rkb-pg006-resume-after-origin-main-fetch-20261229T1242Z`, job `1bf64699-f19a-4094-a94a-9a03f160fb0d`, was terminal BLOCKED pre-delivery at `2026-12-29T12:47:23Z`: conversation unavailable; “nothing was sent”. Launcher automatically created exactly one fallback job; no manual duplicate:
  - request `fallback-1bf64699-f19a-4094-a94a-9a03f160fb0d`
  - job `1d077d01-2156-41b6-bc32-cb6d7d030604`
  - created `2026-12-29T12:47:23.694Z`, desktop/Маяк
  - latest exact poll at `12:51:10.817Z`: `QUEUED`, `execution=not_started`, `chat_id=null`, `continuation_count=null`; `fallback_of=1bf64699-f19a-4094-a94a-9a03f160fb0d`. Do not repeat this fallback request.
- **Unattributed branch movement / sponsor readback:** PR #6 branch remote head unexpectedly changed from `9c8c9a4f1dcce21875135d67cdfe8fe6883e375b` to `6e00c7e4edbb07f88d36ce72e73fe62cc9da9cf7`; no task claim/CHANGE START in current Slack root and no attributed work_id for the Git Data write were found. Preserve this commit; do not overwrite or assume which executor produced it.
- Exact Git Data commit `6e00c7e4edbb07f88d36ce72e73fe62cc9da9cf7`, tree `cea46ddeacba2895236f3756eb298b21d6d90dc6`, message `merge(main): sync shared RKB search CLI with current main`, created `12:44:59Z`. Author/committer is repository account `onedayonemasterpiece`. Exact ordered parents are `[9c8c9a4f1dcce21875135d67cdfe8fe6883e375b, ba257e5912247adca4be44fffa5e618e1800faae]` — PR head first, main second. The required canonical order is main first, PR head second, so the existing merge is not a full acceptance match.
- GitHub PR #6 readback at `12:51:10.817Z`: OPEN, DRAFT, UNMERGED; head `6e00c7e4...`, base main snapshot `ba257e591...`. Current canonical main origin/main is `a5668f1d79843cd65589303d447e8bf38614bb81`; compare now `diverged`, 18 ahead / 2 behind, merge base `ba257e591...`. Two newer main-only docs commits landed after the branch merge. The only three compare paths remain exactly:
  - `scripts/production/rkb_pg_search_cli.py` blob `6b3d8db338f70c4cfd0751d0ca2b935998d036ed`
  - `tests/fixtures/rkb_search_model_cases.json` blob `8bf3b2c4290ee2d5ea81b5e9fda306a1e858bf73`
  - `tests/test_rkb_pg_search_cli.py` blob `2d491101098b1cc2ca8659d66ec6b375b1edf298`
- **Post-merge focused test receipt independently read:** handoff creation operation `op_3f5f8c18d94daad3651c13bd` created clean base-only project `handoff:src_4de69c2416bd401a3bbb38cb`, head `6e00c7e4...`, empty patch SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`. Handoff git state at `12:49:32.628Z`: detached, clean, no staged/unstaged/untracked paths. All three SHA-256 file byte hashes match expected originals. Test operation `op_5b4da9e30851a144b4fa1fe2`, `/usr/bin/python3`, exit 0, stdout `19 passed in 0.35s`, exact command `pytest tests/test_rkb_pg_search_cli.py -q -p no:cacheprovider`.
- Related direct-op events in root checkout all have `work_id=null` / auto-generated request keys: branch fetch `op_50ab69128d2cb58e2ceacc3b`; final base-only handoff `op_3f5f8c18d94daad3651c13bd`; metadata update `op_758b1f8faad0f9cbb7fac235`. The branch commit itself is visible on GitHub but no Slack task claim/change-start attribution was recovered. Handoff `src_b380f9966cd1007cc7e9e248` (base 772e...) remains older, dirty and untouched; do not confuse it with final base-only test handoff.
- Task status becomes `DISPATCHED` for the sole automatic fallback. It must post a fresh task claim/change-start before any next mutation. The child should first reconcile the existing branch commit/tree/test state, then decide the minimum remaining safe sync to latest current main with the exact required ordered parents. Do not create another executor, do not overwrite the un-attributed merge, do not update main, merge the PR, touch PR #8, deploy, or modify PG-001. PR #6 stays OPEN/DRAFT/UNMERGED.
- Product remains `goal_done=false`.


---

## CURRENT SPONSOR OVERRIDE — 2026-12-29T12:02Z — exact main-based handoff verified; READY for one new executor

This override supersedes the earlier current notes that prohibited further PG-006 work pending a managed-worktree service-owner repair. No service-owner repair or new managed-worktree registration is needed: the deployed managed-worktree contract intentionally creates from the resolved checkout's current HEAD, which is the preserved Main-004 root in this project. The existing `stage_source_handoff` mechanism provides the required exact-main detached checkout.

### Exact workspace evidence

- Canonical repository: `onedayonemasterpiece/rkb-comment`; current default-main SHA at preflight: `7514fb36bce39dd08b26adcca88eafdb51d828ac`.
- Existing PR #6 branch `chatgpt/rkb-pg-cli-source-main-20261229` was fetched at `9c8c9a4f1dcce21875135d67cdfe8fe6883e375b`; its last preflight compare to main was diverged, 17 ahead / 236 behind, merge base `29fea1832579a460cd12f16f71e60c7815ac47ec`. Refresh all refs immediately before any write.
- DevCoveer `git_fetch` operations: main `op_899e4c2c4a7cf93754fba226`, PR branch `op_26a06d627992b17c5e444c77`; both explicitly returned `checkout_updated=false`.
- The existing `stage_source_handoff` operation created `handoff:src_6172f9bfcdaf408485b0677a` with `baseSha=7514fb36bce39dd08b26adcca88eafdb51d828ac`, `reused=false`, exactly these paths: CLI, fixture and focused test. Patch SHA-256: `6898d984c12e33255c1b046150aa4542e0b01d52e0b4e99a6798c279e49b8b3c`.
- Read-only `project_probe(git_state)` on that handle proved detached HEAD `7514fb36bce39dd08b26adcca88eafdb51d828ac`, no unstaged changes and no untracked files; only the three intended PR paths are staged. The dirty Main-004 canonical root and the two invalid historical managed-worktree registrations remain untouched.
- Pre-integration focused preflight: DevCoveer job `job_57916b64e32b1a444ee51cdf`, operation `op_b6a01d6f705aaf25481d7e97`, command `pytest tests/test_rkb_pg_search_cli.py -q -p no:cacheprovider`, executable `/usr/bin/python3`, exit 0, **19 passed in 1.37s**. This is explicitly a pre-integration check only; it is not acceptance for the eventual merge commit.

### Corrected execution route

1. Keep the two historical wrong-base managed-worktree registrations and all their task refs as immutable evidence. Do not retry `managed_worktree(create)`, call `adopt` on either historical worktree, use the Main-004 root, or switch/clean/stash any shared checkout.
2. One new task-specific executor must re-read this packet, canonical index, active Slack and Devserver simplicity skill; post `[TASK CLAIM RKB-PG-006]` and `[CHANGE START]` before the PR branch mutation. The sponsor remains PG Steward and owns final acceptance.
3. Immediately before Git Data mutation, refresh canonical `main`, the PR #6 branch and PR metadata. Confirm the three exact paths below still do not exist on current main, and confirm the PR head is still the freshly read SHA. If paths overlap or refs move, stop and reconcile; do not overwrite or force-update.
4. Use the already-authorized ancestry-preserving GitHub Git Data route: start from the fresh main tree, add only the three original PR blobs unchanged, create a merge commit with ordered parents `[fresh main SHA, fresh PR head SHA]`, then update only `chatgpt/rkb-pg-cli-source-main-20261229` using non-force `update_ref` guarded by `expected_sha=fresh PR head`. Never update main, merge PR #6, modify PR #8, or deploy.
5. The three exact original blob SHAs must remain unchanged:
   - `scripts/production/rkb_pg_search_cli.py`: `6b3d8db338f70c4cfd0751d0ca2b935998d036ed`
   - `tests/fixtures/rkb_search_model_cases.json`: `8bf3b2c4290ee2d5ea81b5e9fda306a1e858bf73`
   - `tests/test_rkb_pg_search_cli.py`: `2d491101098b1cc2ca8659d66ec6b375b1edf298`
6. After the guarded remote update, create a **new base-only** `stage_source_handoff` at the exact resulting merge-commit SHA (empty patch SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`). Run `pytest tests/test_rkb_pg_search_cli.py -q -p no:cacheprovider` inside that exact detached handoff and record the actual tested HEAD and terminal output. Do not test only against the old pre-integration handoff. The typed `git_switch_ff` operation explicitly rejects handoff projects; no workaround is needed because an exact-base handoff is available.
7. Sponsor independently verifies merge commit tree and two parents, remote PR branch HEAD equals tested merge SHA, compare against latest main is no longer behind, the three blobs remain exact, and PR #6 is OPEN / DRAFT / UNMERGED. Only then can PG-006 become DONE. This is source-integration readiness, not live Kaggle Dataset retrieval acceptance.

### Lifecycle and preserved failures

- Same task and Problem Key `pg.shared-cli.pr6-stale-main-branch`; task lifecycle is **READY** for one new distinct one-shot. The next valid action is a task-specific executor dispatch from this same window. No existing PG-006 task-specific writer/claim is active.
- Historical attempts remain preserved: job `b022079f-000d-4758-a4c4-18f38b07d8c2` / operation `op_dbc3894c5b49296a124f2a0a` reused old Main-004 registration; job `2f9a9d5a-0b66-4548-bd35-fc987a6396da` / operation `op_82788711222b1eb74f58c5d0` created another Main-004-based worktree. Neither was adopted or mutated. The old task refs/worktrees are not inputs to the corrected route.
- No PR #6 branch mutation, merge commit, source code change, final post-integration test, Kaggle operation, database/Dataset/VK mutation, provider call, credential/controller/ACL change, PR merge or deployment has occurred in this window at this transition.
- The PG-001 child `5f2cdc65-93fd-4a06-9d49-40984922a6fa` independently owns the PG Lab Notebook `155273942`; do not overlap its file/kernel. Its last exact Launcher poll remains SENT / model-started and latest Slack claim/start remain `1798545042.888169` / `1798545045.062189`. Product remains `goal_done=false`.

---

## CURRENT SPONSOR OVERRIDE — 2026-12-29T11:16Z — new registration still targets Main-004; BLOCKED

This is the same `RKB-PG-006` / Problem Key `pg.shared-cli.pr6-stale-main-branch`. It supersedes the 10:53Z sponsor override only for the current attempt; all prior attempts remain immutable history.

### Exact terminal evidence
- Request `rkb-pg006-fresh-worktree-taskref-b4a1dd1e-20261229T1055Z`; Launcher job `2f9a9d5a-0b66-4548-bd35-fc987a6396da`; chat `6b339569-a52c-83eb-a9af-5769bded907c`; device Маяк/`desktop`.
- Model started `2026-12-29T11:11:48.936Z`, terminal `model_status=blocked` at `2026-12-29T11:13:17.977Z`. Slack [TASK CLAIM]/[CHANGE START] `1798542741.985919`; terminal [CHANGE RESULT] `1798542791.576369`.
- Exact operation `op_82788711222b1eb74f58c5d0`: `managed_worktree(create)`, task_ref `b4a1dd1e-6cc5-4f82-9a9b-99aeef7c4c10`; returned `status=ok`, `state=active`, `created=true`, `replayed=false`. The response did not contain a `reused` field. Returned path `/home/dev/.codex/worktrees/devcoveer-managed/rkb-comment-b4a1dd1e6cc54f829a9b99aeef7c4c10`, generated branch `chatgpt/devcoveer-rkb-comment-b4a1dd1e6cc54f829a9b99aeef7c4c10`.
- **Incorrect base:** `target_branch=chatgpt/rkb-main004-opencode-fixture-backed-adapter-20261229`, `base_sha=fade449786267f5f3a89d6b2dc627755f3076991`, `needs_integration=true`; exact current canonical `main` read by executor was `11f6ee613af568e4f3f26f5f816f4330f7c42af1`.
- Executor stopped before adopt. It did not inspect the returned worktree, retry, switch, clean or use another checkout. No GitHub blob/tree/commit/ref mutation, PR branch update, local checkout change, source edit, fast-forward or pytest occurred. PR #6 remains OPEN/DRAFT/UNMERGED at `9c8c9a4f1dcce21875135d67cdfe8fe6883e375b`.

### Root cause and next action
The same deployed `managed_worktree(create)` path anchored a **new** task_ref to the currently resolved Main-004 checkout rather than canonical `main`. This is a base-resolution defect, not a CLI test failure or GitHub permission failure. The first attempt's old task_ref reuse was a separate observed failure; this second result shows that merely supplying a fresh UUID does not correct the base. The exact returned worktree is left untouched; no more PG-006 task_ref/create attempts are authorized until the DevCoveer managed-worktree service owner fixes the create base-resolution contract or exposes its existing supported exact-base route. Do not retry create, adopt this registration, or fall back to the Main-004 root.

- Hypothesis: create resolves from the selected project checkout's current HEAD (Main-004) instead of the canonical branch head. Counterargument: a service-level base-selection mechanism may exist but is not present in the create schema used by the executor. Cheapest discriminator: service owner supplies a corrected typed operation/receipt showing a new worktree based on the then-current canonical `main`; no speculative task_ref or alternate checkout.
- Sponsor remains PG Steward; executor claim did not transfer the role. Task lifecycle is **BLOCKED**. Parent product goal remains `goal_done=false`.

---

## CURRENT SPONSOR OVERRIDE — 2026-12-29T10:53Z — fresh task_ref after terminal reused-registration result

This is the same `RKB-PG-006` / Problem Key `pg.shared-cli.pr6-stale-main-branch`; it supersedes the 10:38Z dispatch as the current attempt and preserves that attempt as immutable evidence.

### Exact terminal prior attempt
- Request `rkb-pg006-pr193-create-adopt-main-merge-pytest-20261229-1028`; Launcher job `b022079f-000d-4758-a4c4-18f38b07d8c2`; chat `6b338f91-e194-83eb-bb29-9ae325935175`; device Маяк/`desktop`.
- Model reached terminal `blocked` at `2026-12-29T10:52:12.464Z`. Slack claim/start/result: `1798541479.142619`, `1798541485.730999`, `1798541511.263289`.
- Exact `managed_worktree(create)` operation `op_dbc3894c5b49296a124f2a0a`, task_ref only: status `ok`, `reused=true`. Returned preserved historical wrong-head worktree at `/home/dev/.codex/worktrees/devcoveer-managed/rkb-comment-b59dbfc42e5140b3b795a7c19ce70208`, generated branch `chatgpt/devcoveer-rkb-comment-b59dbfc42e5140b3b795a7c19ce70208`, Main-004 target/base/HEAD `fade449786267f5f3a89d6b2dc627755f3076991`.
- Executor correctly did **not** call adopt, inspect/mutate that old worktree, use the dirty Main-004 root, change remote refs, create a merge commit, fast-forward or run pytest. No source/artifact/worktree mutation occurred; net production LOC 0. Preserve this prior job/chat/operation and old task_ref as historical evidence.

### Minimal correction for the next one-shot
- Root cause for this attempt: the old task_ref is already bound to the preserved historical registration; repeating that same create would return the same wrong worktree. The deployed create(task_ref only) route is idempotent for that registration; do not ask it to replace/clean the existing one.
- Retire task_ref `b59dbfc4-2e51-40b3-b795-a7c19ce70208` for all future PG-006 execution. Keep its old registered worktree untouched.
- New task_ref: `b4a1dd1e-6cc5-4f82-9a9b-99aeef7c4c10`. A read-only `managed_worktree(status)` returned `not_found` (operation `op_3fac31fd767296eacb3ed35d`), so no registration/worktree exists for this new ref at packet preparation.
- Next executor uses the existing managed-worktree mechanism only: `create(mode=create, task_ref=<new UUID>)`; require a genuinely new registration (`reused=false`), clean exact returned path/branch/HEAD, and tool-addressability before calling `adopt` on those exact returned fields. If the new create is reused, wrong-head, dirty or not tool-addressable, do not adopt, retry, clean or switch; record the exact receipt and stop for DevCoveer managed-worktree operator correction.
- Once the fresh worktree is adopted and clean, continue the already-authorized sequence below: fetch/select the exact existing PR #6 branch; re-read current main/PR refs and confirm the three PR contribution paths are absent immediately before Git Data mutation; create the ancestry-preserving two-parent merge [fresh main, fresh PR head] from the exact original blobs; update only the PR branch with force=false / expected_sha; fast-forward the adopted local branch; run `pytest tests/test_rkb_pg_search_cli.py -q -p no:cacheprovider`; independently verify remote head/tested HEAD and keep PR #6 OPEN/DRAFT/UNMERGED. Do not merge/deploy.

### Fresh sponsor baseline (must refresh immediately before mutation)
- Canonical main at packet preparation: `fa0c50dde232eaf814a754a115d477aeab739a15`.
- PR #6 branch/head: `chatgpt/rkb-pg-cli-source-main-20261229` @ `9c8c9a4f1dcce21875135d67cdfe8fe6883e375b`; PR OPEN/DRAFT/UNMERGED.
- Compare: diverged 17 ahead / 209 behind; merge base `29fea1832579a460cd12f16f71e60c7815ac47ec`.
- Three unchanged contribution blobs: CLI `6b3d8db338f70c4cfd0751d0ca2b935998d036ed`; fixture `8bf3b2c4290ee2d5ea81b5e9fda306a1e858bf73`; tests `2d491101098b1cc2ca8659d66ec6b375b1edf298`. All three paths remain 404 on canonical main at this baseline. Re-read refs and path absence in the adopted worktree immediately before any mutation.

### Latest one-shot dispatch (current)
- Request_id `rkb-pg006-fresh-worktree-taskref-b4a1dd1e-20261229T1055Z`; Launcher job `2f9a9d5a-0b66-4548-bd35-fc987a6396da`; device Маяк/`desktop`.
- Dispatch Slack receipt `1798541796.744219`. Immediate status: `QUEUED`, execution `not_started`, no chat_id/chat_url issued yet.
- This is a new distinct one-shot using the fresh unregistered task_ref `b4a1dd1e-6cc5-4f82-9a9b-99aeef7c4c10`; do not repeat or continue the terminal prior job `b022079f-000d-4758-a4c4-18f38b07d8c2`.
- Task lifecycle is `DISPATCHED`; wait for this exact job's model start and [TASK CLAIM RKB-PG-006] before treating it as IN_PROGRESS.

### Lifecycle
- Task status: DISPATCHED. The exact new request/job above owns only fresh managed-worktree creation, PR #6 branch sync and focused test; the first attempt is terminal BLOCKED and preserved below.
- Sponsor: PG Steward remains accountable for integration/acceptance. A task_ref or task claim does not transfer role ownership.
- PG-001 remains independently BLOCKED on the Kaggle-pull-to-addressable-Notebook transfer surface; Main, FIOO and FQO are separate.
- Simplicity: no new service, state/flag, retry loop, cache, queue, gate or recovery path. Net production LOC 0 for this packet correction. No PR/source/Notebook/Kaggle/DB/Dataset/VK mutation. Product `goal_done=false`.

---

## CURRENT EXECUTOR DISPATCH — 2026-12-29T10:38Z — corrected PR #193 route sent to Маяк

- Task status: DISPATCHED (not IN_PROGRESS until the exact child model starts and posts [TASK CLAIM RKB-PG-006]).
- New idempotent request_id: rkb-pg006-pr193-create-adopt-main-merge-pytest-20261229-1028.
- Exact Launcher job: b022079f-000d-4758-a4c4-18f38b07d8c2; device desktop / Маяк.
- Initial immediate status: QUEUED; execution not_started; chat_id/chat_url absent. No model start, child task claim, branch mutation, merge or test is assumed.
- Dispatch receipt posted in canonical Slack thread at ts 1798540677.288109. Corrected executor prompt includes exact deployed create(task_ref only) → adopt path, fresh refs/path absence, authorized two-parent Git Data merge, force=false / expected_sha guard, exact focused pytest and safety scope.
- Earlier attempts remain preserved and are not retried: expired job e0396595-46da-412e-851a-e750f9feac9f; terminal pre-claim BLOCKED job e856d1b8-5d20-4540-b749-dd0d88cf97c1 / chat 6b3376ce-0f5c-83eb-bda3-959a99aac27a.
- Parent PG-001 and Main/FIOO/FQO scopes remain separate. No PR #6 mutation or test has happened yet.

---

## CURRENT SPONSOR OVERRIDE — 2026-12-29T10:28Z — DevCoveer blocker resolved; PG-006 READY for corrected dispatch

This override is authoritative and supersedes the earlier 10:20Z sponsor note below, the old worktree-preflight blocker appendix, and all instructions to wait for an owner-provided pre-existing PR-head worktree.

### Resolution and corrected interpretation
- DevCoveer owner confirmed the managed_worktree(create) false-success defect was fixed and deployed by PR #193 at 2026-12-29 09:47:59 UTC, source SHA 0795241cdcacd3cb81bae49be507e85d5e554ed4. Exact owner evidence is canonical Slack ts 1798538870.513869; the 596 passed / 6 skipped CI result and installed module SHA are recorded there.
- Correct API contract: create takes task_ref only and creates a generated task branch from the canonical checkout's current HEAD. adopt binds an already registered worktree and validates its exact path, branch and HEAD. Passing expected_branch/expected_head to create is rejected before side effects.
- The previous RKB-PG-006 BLOCKED conclusion treated the resolved API bug as an outstanding requirement and is withdrawn. No further owner-managed runtime/worktree exposure is required. The old wrong-head task-ref worktree from the failed attempt remains preserved; do not clean, delete, adopt or reuse it. This corrected execution creates a fresh worktree under the fixed contract.

### Current exact refs / distinguishing evidence
- PR #6 remains OPEN / DRAFT / UNMERGED; exact head branch chatgpt/rkb-pg-cli-source-main-20261229 @ 9c8c9a4f1dcce21875135d67cdfe8fe6883e375b; GitHub currently reports mergeable=false.
- Current canonical main SHA: d1a8812d37a01223770ebc9c4d8728a25431e309; tree SHA: 117f391745fe010b15725a4335ba43985b254d4e.
- PR head tree SHA: 3324205b318f5cac42cf446e042cdb682dfb3c33. Fresh compare: diverged 17 ahead / 199 behind; merge base 29fea1832579a460cd12f16f71e60c7815ac47ec.
- All three exact PR contribution paths are still absent on main (fresh Contents API 404 for each) and remain the only three added PR paths:
  - scripts/production/rkb_pg_search_cli.py (+248; PR blob 6b3d8db338f70c4cfd0751d0ca2b935998d036ed)
  - tests/fixtures/rkb_search_model_cases.json (+171; PR blob 8bf3b2c4290ee2d5ea81b5e9fda306a1e858bf73)
  - tests/test_rkb_pg_search_cli.py (+446; PR blob 2d491101098b1cc2ca8659d66ec6b375b1edf298)
- Fresh refs and 404s were read in the sponsor correction window, then re-read by the executor immediately before any remote mutation. PR branch writes must be guarded by the exact pre-write PR head.

### Corrected bounded execution — one fresh child only
1. Read the Devserver simplicity skill before any edits; link and scope remain below. Post [TASK CLAIM RKB-PG-006] and [CHANGE START] in the canonical Slack thread before branch mutation.
2. Call managed_worktree(create) with task_ref only: b59dbfc4-2e51-40b3-b795-a7c19ce70208. Do not pass expected_branch/expected_head. Verify the returned new worktree is clean and its generated branch/HEAD match the create receipt.
3. Call managed_worktree(adopt) for that newly created registered worktree, supplying its exact returned path, branch and HEAD. This is the supported post-PR-193 binding route. Verify by read-only project/worktree discovery that the isolated checkout is tool-addressable and clean. Do not select or mutate the dirty shared Main-004 root or the preserved old wrong-head task-ref worktree.
4. In the adopted isolated checkout, fetch the PR #6 target branch and select the exact existing PR branch at its fresh head. Use the supported typed fetch/switch/fast-forward route; no shell/path workaround. Reconfirm this checkout is clean before source test or integration.
5. The packet's original Step 4 explicitly permits the GitHub Git Data API for the ancestry-preserving merge. This permission remains valid and is reaffirmed here; a stale later sponsor appendix saying 'do not use GitHub Git Data' is superseded. Immediately before using it, re-read main and PR refs and verify all three paths above are still absent from current main. Build a new tree from the fresh main tree plus the three exact PR blobs; create a two-parent merge commit with parents [fresh main SHA, fresh PR head SHA]; update only the existing PR branch with force=false and expected_sha=fresh PR head SHA. If paths overlap, refs change, a conflict is detected or the guarded update is rejected, stop and reconcile; never overwrite, force-update or modify main.
6. Fast-forward the adopted local isolated PR branch to the accepted new remote commit and run the exact focused test there: pytest tests/test_rkb_pg_search_cli.py -q -p no:cacheprovider. Record interpreter, exit/counts, logs, exact tested HEAD and test operation. No new CI workflow. Do not claim prior 19/19 as current-main integration proof.
7. Verify remote PR branch HEAD equals the tested merge commit; compare against fresh main is no longer behind; all main files are preserved; the exact three CLI blobs are unchanged; PR #6 remains OPEN / DRAFT / UNMERGED. Do not merge the PR, modify PR #8, or deploy.
8. Sponsor independently reads back the merge commit parents/tree, exact branch/ref, focused test receipt and PR metadata. Mark DONE only after every criterion; otherwise retain the exact concrete failure state and continue disjointly.

### Dispatch disposition
- Same task and Problem Key; status is now READY for one distinct task-specific one-shot on device_id=desktop (Маяк). Creator must dispatch in the same window and must not self-execute.
- Previous attempts are immutable history only: expired job e0396595-46da-412e-851a-e750f9feac9f; terminal pre-claim BLOCKED job e856d1b8-5d20-4540-b749-dd0d88cf97c1 / chat 6b3376ce-0f5c-83eb-bda3-959a99aac27a. Do not retry or continue either.
- The owner request at Slack 1798539818.716309 is superseded by sponsor correction at Slack 1798540580.575889; no owner-side wait remains.
- Parent RKB-PG-001 is a separate task and remains BLOCKED on the Kaggle pull-to-isolated-Notebook-edit/push transfer surface. This PG-006 source integration task does not unblock or close PG-001.
- No PR #6 mutation, test, Kaggle action, provider call, database/Dataset/VK mutation, credential/controller/ACL change, PR merge or deployment has been performed by this sponsor correction. Net production LOC remains 0; no flags, state, retry, queue, cache, service or recovery mechanism has been added. goal_done=false.

---

## CURRENT SPONSOR UPDATE — 2026-12-29T10:20Z — PR #6 is now 199 behind main; exact-head checkout unavailable

This update supersedes the older worktree-create instructions and corrects the stale 141-behind baseline above. The task remains the same RKB-PG-006 / Problem Key pg.shared-cli.pr6-stale-main-branch; status remains BLOCKED. No duplicate task or executor was created.

### Fresh GitHub refs
- PR #6 remains OPEN / DRAFT / UNMERGED; GitHub currently reports mergeable=false.
- Exact PR branch/head: chatgpt/rkb-pg-cli-source-main-20261229 @ 9c8c9a4f1dcce21875135d67cdfe8fe6883e375b.
- Current canonical main from GitHub default branch: d1a8812d37a01223770ebc9c4d8728a25431e309.
- Fresh compare: diverged, 17 ahead / 199 behind; merge base 29fea1832579a460cd12f16f71e60c7815ac47ec.
- The PR contribution remains exactly three added files: scripts/production/rkb_pg_search_cli.py (+248), tests/fixtures/rkb_search_model_cases.json (+171), tests/test_rkb_pg_search_cli.py (+446). No branch write, PR update or test was performed.

### Current supported DevCoveer workspace contract and readback
- Read Devserver simplicity skill before any change/prompt; skill blob remains dbc6271eecf2ba12a261bdcf6f009424cc432412.
- Current project_probe schema digest: c9b8faa24ffbf7634302508b8f2f46557603d7ed8cca4dbada11ebc45f27ba57. Current project_action schema digest: ab20b3a8fe0f7527dc5ebda9a45ec57e9e25f5055e05da5b450e45934ed65d18.
- The deployed managed_worktree contract after DevCoveer PR #193 is: create accepts task_ref only and creates a generated task branch from the canonical checkout's current HEAD; adopt only binds an already registered worktree after exact path/branch/HEAD validation. Passing expected_branch/expected_head to create is not a supported operation.
- Read-only project_probe at 2026-12-29T10:20:56.188690Z found 8 physical worktrees, but only /home/dev/projects/rkb-comment is tool_addressable=true. That root is the preserved Main-004 checkout: branch chatgpt/rkb-main004-opencode-fixture-backed-adapter-20261229, HEAD fade449786267f5f3a89d6b2dc627755f3076991, tracked workspace digest 968b30822846767a1e2667e714045270efa16a4147f60468d6586e872e0f0930, clean=false due preserved untracked Main evidence. Do not modify, switch, clean or stash it.
- source_handoff_list returned count=0.
- Existing task-ref managed-worktree status operation op_1fb7af96a50ee8e8c1095d13 remains active but points at generated Main-004-based branch and HEAD fade449786267f5f3a89d6b2dc627755f3076991, dirty=false / target_dirty=true. It is not the PR #6 worktree. Do not delete, adopt, switch or reuse it.
- No exact PR #6 branch/head checkout is currently tool-addressable. Therefore this is a real isolated-workspace capability boundary, not a GitHub permission or test failure.

### Corrected owner action / lifecycle
- Updated owner request posted in canonical thread at Slack ts 1798539818.716309: expose/register an existing clean worktree already at exact PR branch/head so supported adopt can address it, and provide read-only path/branch/HEAD/clean verification. This replaces the obsolete request at 1798535120.239849, which assumed create could honor expected_branch/expected_head.
- Keep this same task BLOCKED. Do not use the unsupported create arguments, the wrong Main-004 worktree, GitHub Git Data as an unapproved substitute, or any alternate path not already authorized by the task.
- After the owner exposes a clean addressable exact-head worktree: refresh main and PR refs; post CHANGE START; dispatch one new distinct Маяк/desktop one-shot; non-force sync current main into this PR branch; run pytest tests/test_rkb_pg_search_cli.py -q -p no:cacheprovider; sponsor verifies exact tested branch HEAD/compare and keeps PR OPEN/DRAFT/UNMERGED.
- Prior attempts remain historical: request 6ecbc416-e83e-41db-a4a3-3f7b5877da09 / job e0396595-46da-412e-851a-e750f9feac9f expired before delivery; corrected request rkb-pg006-pr6-sync-mayak-20261229-0900-5d4fb21a / job e856d1b8-5d20-4540-b749-dd0d88cf97c1 / chat 6b3376ce-0f5c-83eb-bda3-959a99aac27a reached terminal BLOCKED before claim/source write. Do not retry either.
- This window performed no source or Notebook change, branch/PR write, pytest/CI, Kaggle push/run, PG startup/query, DB/Dataset/VK mutation, provider call, credential/controller/ACL change, merge or deployment. Tests: NOT RUN because the exact isolated worktree is not available. Net production LOC: 0. No new state, flag, retry, queue, cache, service or recovery mechanism was added.
- Overall product acceptance remains open; goal_done=false.

# RKB-PG-006 — Synchronize the shared RKB CLI PR #6 with canonical main and validate the exact integrated source

**Task type:** SUPPORTING_CODE  
**Problem Key:** pg.shared-cli.pr6-stale-main-branch  
**Normalized problem:** The only provider-neutral shared RKB CLI implementation is currently in an OPEN/DRAFT PR branch that has diverged from canonical rkb-comment/main by 17 commits ahead and 141 behind. The branch's 19/19 focused-test receipt is historical to its old base; the exact current PR head has no workflow runs, and the three CLI/test files are absent from canonical main. The shared CLI is therefore not yet an integrated, current-main-tested product component.  
**Recognition clues:** PR #6; branch chatgpt/rkb-pg-cli-source-main-20261229; head 9c8c9a4f1dcce21875135d67cdfe8fe6883e375b; recorded PR base 29fea1832579a460cd12f16f71e60c7815ac47ec; canonical main at creation efc5ea43a8156b384d0fdcc338a852374162fb9e; compare diverged, 17 ahead / 141 behind, merge-base 29fea1832579a460cd12f16f71e60c7815ac47ec; no PR reviews, review threads, CI runs, or .github/workflows on main.  
**Priority:** P0 (shared CLI is the single retrieval boundary for OpenCode, Gemini and Gemma).  
**Role sponsor:** PG Steward. Sponsor remains accountable for source integration and final acceptance; this executor task does not claim the PG Steward role.  
**Executor:** exactly one task-specific Launcher child; owns only PR #6 branch synchronization and exact-source tests.  
**Task ref for isolated worktree:** b4a1dd1e-6cc5-4f82-9a9b-99aeef7c4c10. (The previous `b59dbfc4-2e51-40b3-b795-a7c19ce70208` registration is retired and preserved; see the current sponsor override.)  
**Parent/link:** linked follow-up to RKB-PG-001; it does not replace or close that task and does not remove its separate Kaggle runtime-distribution authority boundary.  
**Canonical task source:** onedayonemasterpiece/rkb-comment, default branch main.  
**Target repository:** onedayonemasterpiece/rkb-comment.  
**Existing target PR:** https://github.com/onedayonemasterpiece/rkb-comment/pull/6  
**Target branch / baseline:** chatgpt/rkb-pg-cli-source-main-20261229 at 9c8c9a4f1dcce21875135d67cdfe8fe6883e375b; base snapshot 29fea1832579a460cd12f16f71e60c7815ac47ec; canonical main at task creation efc5ea43a8156b384d0fdcc338a852374162fb9e. Refresh both refs immediately before any write.  
**Current PR contribution:** exactly three added files: scripts/production/rkb_pg_search_cli.py (blob 6b3d8db338f70c4cfd0751d0ca2b935998d036ed), tests/fixtures/rkb_search_model_cases.json (blob 8bf3b2c4290ee2d5ea81b5e9fda306a1e858bf73), tests/test_rkb_pg_search_cli.py (blob 2d491101098b1cc2ca8659d66ec6b375b1edf298). Each path returned 404 on canonical main at task creation.  
**Simplicity prerequisite:** Devserver simplicity skill was read by the sponsor before preparing this task; executor must read and apply it before write: https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md (blob dbc6271eecf2ba12a261bdcf6f009424cc432412).

## Product result

Bring the existing shared CLI PR branch up to current canonical main without changing the provider-neutral CLI contract, then prove the exact resulting source with the existing focused CLI tests. Keep PR #6 open, draft, and unmerged. This is source-integration readiness only; it is not live Kaggle retrieval acceptance.

## Observed defect and evidence

- GitHub PR #6 is OPEN / DRAFT / UNMERGED; head is 9c8c9a4f1dcce21875135d67cdfe8fe6883e375b, recorded base 29fea1832579a460cd12f16f71e60c7815ac47ec.
- Current canonical main at task creation is efc5ea43a8156b384d0fdcc338a852374162fb9e; compare result is diverged, 17 ahead / 141 behind, merge base 29fea1832579a460cd12f16f71e60c7815ac47ec.
- All three PR paths above are absent from main (exact Contents API 404) and present on PR #6 with the exact blob SHAs above. This permits a normal non-force merge of main into the PR branch without overlaying or replacing any existing main file.
- Exact PR head 9c8c9a4f1dcce21875135d67cdfe8fe6883e375b has no GitHub workflow runs. The repository's .github/workflows directory is absent on main. Do not claim CI success or invent a new CI workflow.
- PR #6 has no submitted reviews or review threads. A previous isolated receipt of 19 tests passing predates the current 141-commit divergence and is not sufficient current-main integration evidence.
- The CLI source preserves the provider-neutral request query/source_ids/invocation_id, uses existing regional_knowledge.kaggle_search.fused_search, returns passage/source IDs, locators and provenance, and enforces a read-only rkb_reader transaction. Do not fork the search engine or insert MCP between native model callers and this CLI.
- The primary project worktree /home/dev/projects/rkb-comment is currently on chatgpt/rkb-main004-opencode-fixture-backed-adapter-20261229 at fade449786267f5f3a89d6b2dc627755f3076991, with untracked Main readback artifacts. Do not switch, clean, stash, or otherwise touch it. A similarly named local branch chatgpt/rkb-pg-cli-source-transfer-20261229 at 47a50b37140c9bbb6cc0b8cabf1f1c21041b5eaf is not the PR #6 branch; do not adopt it.

## Bounded execution

1. Re-read the canonical index and this packet from default main; read the active Slack thread and first CURRENT OVERRIDE per the lifecycle. Confirm no task-specific writer/claim has appeared for PR #6 since the recorded baseline.
2. Before any branch update, create a dedicated isolated managed worktree for task ref b59dbfc4-2e51-40b3-b795-a7c19ce70208 using the existing managed-worktree mechanism, pinned to the exact PR branch/head. Do not use the dirty project root or adopt an unrelated worktree. Verify the resulting worktree is clean and its HEAD matches the target PR head. Confirm the focused test environment is available before mutating the PR branch. If worktree creation is denied (including capacity), or the exact clean environment cannot be established, stop before branch mutation and report BLOCKED with the exact error; do not bypass the limit or use another task's checkout.
3. Refresh current canonical main SHA and PR branch SHA. If PR branch head changed from the baseline, reconcile the exact new commit and any task-specific writer; do not overwrite or race it. If any of the three allowed paths now exists on main, stop and report the exact overlap for sponsor review.
4. Synchronize latest main into the existing PR branch using a non-force merge. Preserve all main content and the three PR file blobs. Do not force-push/rebase-rewrite. GitHub Git Data API is an acceptable remote route only after verifying that all three paths remain absent on current main: build the merge tree from the fresh main tree plus the three exact PR blobs, create a two-parent merge commit (parents: latest main and current PR head), then update the existing PR branch with a fast-forward ref update guarded by expected_sha=current PR head. A clean dedicated local worktree plus ordinary git merge main is also acceptable. If a collision/conflict occurs, stop and preserve it; do not delete, overwrite or silently resolve unrelated main changes.
5. The only allowed content paths for any necessary minimal repair are the three existing PR #6 paths listed above. Do not add a workflow, new dependency, MCP layer, parallel retrieval code, new mock mode, state/queue/retry/gate or unrelated documentation. Prefer no source-code changes; the primary deliverable is an ancestry-preserving merge of current main into the existing branch.
6. Run the exact focused regression against the resulting branch HEAD in the isolated worktree:
   pytest tests/test_rkb_pg_search_cli.py -q -p no:cacheprovider
   Record exact command, interpreter/runtime, exit code, collected/passed/skipped/failed counts and exact resulting HEAD. If there is a concrete test failure, make only the smallest justified repair within the three allowed paths and rerun. No CI workflow exists in this repository; do not claim remote CI or add one.
7. Push/update only the existing PR #6 branch using a non-force fast-forward update. Verify from GitHub that branch HEAD equals the tested commit, its compare against latest main is no longer behind, and PR #6 remains OPEN / DRAFT / UNMERGED. Do not mark ready, merge, deploy, or modify PR #8 (which is based on PR #6).
8. Sponsor independently reads back the new commit/tree, compare, exact test receipt and PR state. Only then can this task become DONE. RKB-PG-001 remains BLOCKED until its separate runtime distribution authority/path is resolved and primary kernel 155273942 returns multiple real Dataset-backed CLI searches.

## Explicit non-goals and safety

- No changes to canonical main; no PR merge/deploy. Updating PR #6 branch with a merge of main is allowed; merging PR #6 itself is not.
- No PR #8 or PR #7 changes; preserve all dependent branches and any other task's work.
- No PG Lab or Main Notebook edit/push/run/cancel; no Kaggle package transfer/install, no Dataset download, no database mutation, no SQL write, no source export, and no provider inference.
- No use of the dirty primary project worktree or unrelated managed worktrees; no stash/reset/clean/force-push.
- No credentials, controller/ACL changes, external MCP dependency, VK writes or public publishing.
- Do not interpret absence of GitHub CI as a failure; the exact local regression in a clean isolated checkout is the required test for this repository.

## Required execution and evidence protocol

- Before branch writes, post [CHANGE START — RKB-PG-006] in canonical Slack C0C8RT9JB2P / root 1798468236.395289, including exact task/role, target branch, fresh main/PR HEAD, hypothesis, allowed paths and test. The task executor owns only this branch-sync scope; PG Steward sponsor retains integration/acceptance.
- After delivery/model start, post [TASK CLAIM RKB-PG-006] before the task is IN_PROGRESS. A model-status result or Launcher delivery does not renew liveness.
- Post [CHANGE RESULT — RKB-PG-006] with merge commit SHA/parents/tree SHA, resulting branch HEAD, exact compare, path-level diff, test operation/log and counts, PR state, and any UNKNOWN/BLOCKED condition.
- Sponsor will reconcile the exact Launcher job, read back the remote branch/PR, review the actual changed tree and tests, then record DONE/BLOCKED in the canonical task index as a lifecycle transition.

## Acceptance

- The PR #6 branch contains the latest main as an ancestor via a non-force, non-destructive merge; no main file is lost and the three original CLI/fixture/test paths remain intact.
- Exact branch HEAD is tested after synchronization: focused CLI regression exits 0 with counts and logs.
- PR #6 remains OPEN / DRAFT / UNMERGED; no PR #8 or unrelated branch is modified.
- No Kaggle, DB, Dataset, Notebook, controller, credential, provider, VK or deployment side effect.
- Sponsor readback confirms exact tested bytes and results. Parent RKB-PG-001 remains open until real Kaggle Dataset-backed model-turn acceptance.


## Sponsor evidence — task-ref managed-worktree preflight BLOCKED (2026-12-29)

The corrected one-shot was delivered and the model started, but its exact terminal report confirms BLOCKED before task claim or branch/source write.

- Launcher request `rkb-pg006-pr6-sync-mayak-20261229-0900-5d4fb21a`, job `e856d1b8-5d20-4540-b749-dd0d88cf97c1`, chat `6b3376ce-0f5c-83eb-bda3-959a99aac27a`. Model terminal `blocked` at `2026-12-29T09:04:14.727Z`; no `[TASK CLAIM RKB-PG-006]`, no `[CHANGE START]`, no GitHub write, no source changes, no tests. The prior attempt `e0396595-46da-412e-851a-e750f9feac9f` remains separately recorded as expired before delivery.
- Executor invoked managed-worktree create for task ref `b59dbfc4-2e51-40b3-b795-a7c19ce70208`, passing expected branch `chatgpt/rkb-pg-cli-source-main-20261229` and expected head `9c8c9a4f1dcce21875135d67cdfe8fe6883e375b`. The create instead produced branch `chatgpt/devcoveer-rkb-comment-b59dbfc42e5140b3b795a7c19ce70208` from Main-004 branch `chatgpt/rkb-main004-opencode-fixture-backed-adapter-20261229`, base/head `fade449786267f5f3a89d6b2dc627755f3076991`, `needs_integration=true`.
- Sponsor independently read exact managed-worktree status with operation id `op_cca0c223289d871cd3a84618`: state active; task_ref matches; target_branch is Main-004; base_sha/head/target_head all `fade449...`; dirty=false; target_dirty=true. Returned path: `/home/dev/.codex/worktrees/devcoveer-managed/rkb-comment-b59dbfc42e5140b3b795a7c19ce70208`. The project-level worktree inventory surfaced a different `/home/dev/.local/share/devcoveer/auth/codex/worktrees/devcoveer-managed/...` path for the same task-ref branch. The executor's compare to the exact PR head failed `local commit object is absent`, and the generated worktree could not be resolved as a tool-addressable project.
- This is a DevCoveer managed-worktree/project-resolver capability defect: supplied expected_branch/expected_head were not honored and the generated worktree cannot be reliably addressed. It is not a PR merge conflict, source/test failure, GitHub permission failure, or evidence that the CLI implementation is wrong.
- The incorrect task-ref worktree remains active, clean but on the wrong Main-004 head. Do not delete, clean, switch, adopt or reuse it without an explicit safe owner-managed resolution. The dirty primary Main-004 root/worktree was not touched.
- Exact owner action request posted in canonical Slack thread at `1798535120.239849`: DevCoveer managed-worktree/project-resolver owner must expose or repair a task-bound checkout, pinned to branch `chatgpt/rkb-pg-cli-source-main-20261229` and HEAD `9c8c9a4f1dcce21875135d67cdfe8fe6883e375b`, with a read-only route that proves it is clean and tool-addressable.
- Until that capability is available, this task is `BLOCKED`. Do not claim it, self-execute, use GitHub Git Data as an unapproved substitute for the mandated isolated worktree, update PR #6, or run pytest. Once the owner supplies the exact supported route, re-dispatch one distinct executor using a new request_id; retain both earlier attempt/job/chat histories. Parent RKB-PG-001 remains independently BLOCKED on its wheel distribution authority boundary.

