# RKB-OPS-001 — Launcher-scoped isolated Source Handoff workspaces

**Task ID:** RKB-OPS-001  
**Problem Key:** `launcher.direct-ops.source-handoff-workspace-identity`  
**Task type:** SUPPORTING_CODE  
**Priority:** P0  
**Status:** DONE — implementation merged to DevCoveer main, canonical runtime deployed, live `workspace_key` schema and same-base parallel isolation/dirty replay verified on 2026-12-29.  
**Role sponsor:** Global Driver (cross-cutting execution-path integration; this packet does not claim or transfer a role)  
**Product area:** RKB Comments executor reliability  
**Tool repository:** `onedayonemasterpiece/codex-devcoveer-mcp`  
**RKB registry repository:** `onedayonemasterpiece/rkb-comment`

## Observable outcome

Every independent ChatGPT Task Launcher executor can allocate its own clean, exact-base DevCoveer checkout and use it for project reads, edits and tests without requiring a native DevCoveer `task_ref` or `work_id`. Replaying the same Launcher request resolves the same workspace without resetting or overwriting work already in progress. Two different Launcher request IDs at the same repository/base/empty patch receive different workspaces.

The same tool help must teach this route so future executors do not incorrectly stop at the native-only `managed_worktree` precondition.

## Who notices, observed failure, and root

- **Who notices / how often:** every independent ChatGPT Task Launcher executor that needs to change or test repository code; the failure recurs at implementation preflight, before the first source edit.
- **Observed failures:** RKB-MAIN-004 and RKB-FIOO-007 both ended BLOCKED before edits because the executor had a Launcher job/chat ID but no native DevCoveer thread UUID. RKB-PG-008 separately reported that an existing Source Handoff was not writable through its task route. No production source changes or tests were made in those attempts.
- **Root cause 1 — discovery:** `project_capabilities()` describes `stage_source_handoff` as inert patch transport but omits that it returns a first-class `handoff:<id>` project selector suitable for subsequent `project_probe` and `project_action` reads/writes/tests.
- **Root cause 2 — parallel isolation:** `source_handoff._handoff_id()` currently hashes only project ID, base SHA and patch SHA. Two distinct Launcher jobs using the same empty patch at the same base therefore derive the same handoff ID. This is incompatible with the required overlapping independent windows.
- **Counterargument checked:** `managed_worktree` is correctly native-thread-bound: it verifies a native thread UUID and requires the bound DevCoveer `work_id`. A Launcher ID must not be forged as a native `task_ref`. The existing Source Handoff is the right abstraction; it needs an explicit per-executor identity.
- **Positive-path evidence:** an empty-patch Source Handoff was created at RKB `main` SHA `0019df902d0754ca7d1b93a9b7097cc3bd1d227a`, and the returned `handoff:<id>` selector successfully performed `git_state`, `write_text`, `delete_file`, and a final clean `git_state` without changing the canonical checkout. The same read/write/delete/clean cycle was verified on the DevCoveer project itself.

## Exact source baseline and worktree

- Repository: `onedayonemasterpiece/codex-devcoveer-mcp`.
- Exact `origin/main` base: `74b61b11f1c94673c465352c064d3deed8d95056`.
- Pre-allocated clean task workspace: `handoff:src_2dace778bbd5595255cff65b`.
- Verified workspace HEAD: `74b61b11f1c94673c465352c064d3deed8d95056`; detached; staged/unstaged/untracked all empty.
- The canonical DevCoveer root is on a historical branch with preserved dirty/untracked files. Do not select, switch, clean, stash, adopt or write into it.
- All project probes, actions, Git operations and tests for this task MUST use the exact project selector `handoff:src_2dace778bbd5595255cff65b`. This is a valid existing DevCoveer project selector, not a native task reference.

## Minimal implementation

1. Add optional `workspace_key` to the existing `stage_source_handoff` operation and its strict project-action schema. Validate it as a bounded non-empty opaque correlation string (maximum 128 characters). The Launcher caller supplies its unique `chatgpt_start.request_id`; do not ask for or fabricate a native `task_ref`.
2. Preserve byte-for-byte legacy identity behavior when `workspace_key` is omitted.
3. When `workspace_key` is present, derive the handoff ID from the resolved project identity plus a hash of `workspace_key` (not from the patch content alone). Store only the hash of the key in handoff metadata. Different keys at the same project/base/empty patch must allocate different handoff directories/worktrees.
4. For the same key, same project, same base and same patch, return the existing `handoff:<id>` without resetting, removing, replacing or cleaning its working tree. This includes a retry after the executor has already edited the workspace. A reused key with a different base or patch must fail closed with a clear collision/mismatch error. The same key is one execution identity; a new task/attempt uses a new Launcher request ID.
5. Update `project_capabilities()` help to explain both supported execution modes:
   - native DevCoveer executor: `managed_worktree` with a verified native `task_ref` and bound `work_id`;
   - ChatGPT Launcher executor: `stage_source_handoff` with `workspace_key=request_id`; use the returned `handoff:<id>` selector for all subsequent project probes/actions/tests.
6. Keep Source Handoff patch transport, cleanup policy, requirement guard, project binding, Git path protections and canonical checkout untouched. No new queue, registry, lease, retry loop, timer, service or persistent workspace manager.

## Allowed paths

- `runtime/source_handoff.py`
- `runtime/direct_actions.py` (strict `stage_source_handoff` payload schema and dispatch only)
- `runtime/direct_ops2.py` (capability help only)
- `tests/test_source_handoff.py`
- `tests/test_direct_ops_gateway.py`
- `docs/source-handoff-p0.md`

Do not edit other files without a concrete test failure proving the listed scope is insufficient.

## One distinguishing regression and focused suite

Add one focused regression that fails against the current implementation and proves all of the following in a temporary Git repository:

- same project/base/empty patch + two different workspace keys produce different handoff IDs and separate clean worktrees;
- editing workspace A then repeating its exact key/base/patch returns A's same selector and preserves the edit;
- workspace B remains clean and isolated;
- reusing A's key with a different base or patch is rejected without changing A;
- calls omitting the new key retain the legacy deterministic identity.

Also assert the public capability help describes the Launcher `handoff:<id>` route and the native-only `managed_worktree` route distinctly.

Run the focused tests:
```bash
pytest -q tests/test_source_handoff.py tests/test_direct_ops_gateway.py
pytest -q tests/test_source_handoff_bridge.py tests/test_direct_actions.py
```
Report exact commands, exit codes, test counts and final changed-file list. Do not create a new test harness or helper framework.

## Devserver simplicity and safety

Read and obey https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md before changes. This is the distinguishing observed failure; the unique key is justified by collisions between different Launcher executions at the same base, while the key-less legacy behavior remains unchanged.

- No credentials, environment files, secret values, provider calls, runtime deployment, service restart, production rollout, unrelated project changes, PR merge or database/Kaggle/VK operations.
- Keep the PR open and unmerged. Do not deploy the DevCoveer runtime in this task.
- No changes to the RKB product repository or Main/PG/FIOO notebooks and provider adapters.
- Preserve the exact base-only handoff until sponsor acceptance; do not clean it or reuse it for another task.

**Acceptance:** separate Launcher request IDs demonstrably create separate clean workspaces; same-ID replay returns the same workspace without erasing any existing changes; strict schema validates the optional key; capability help describes the correct route; focused regressions pass on the exact final commit; a draft PR is created and read back with exact head/base and changed paths.

## Launcher dispatch receipt — 2026-12-29

- request_id: `rkb-ops001-launcher-scoped-handoff-mayak-20261229-2040-01`
- job_id: `629c29b3-abf5-4404-96bb-40fae4b8fe96`
- Device: `desktop` / Маяк.
- Initial status readback: `QUEUED`; later delivered `SENT`, model started `2026-12-29T20:41:21.888Z`; chat `6b341adb-f9d0-83eb-89d8-748b44143ce1`.
- Assigned DevCoveer project selector: `handoff:src_2dace778bbd5595255cff65b`, exact base `74b61b11f1c94673c465352c064d3deed8d95056`.
- Pre-dispatch smoke readback: handoff detached/clean; exact-base HEAD verified. Direct Ops `write_text` then guarded `delete_file` succeeded in that selector; final `git_state` returned clean at the same HEAD. The smoke file was removed and no canonical DevCoveer checkout was changed.
- Lifecycle is IN_PROGRESS after model start plus task-specific claim. `[TASK CLAIM RKB-OPS-001]` Slack ts `1798576957.844929`; `[CHANGE START RKB-OPS-001]` Slack ts `1798576959.533799`. Exact job `629c29b3-abf5-4404-96bb-40fae4b8fe96` is the sole authorized writer. Sponsor accepts only exact implementation/test/PR evidence; do not duplicate it.


## Duplicate dispatch attempt — stopped before project actions (2026-12-29)

A second concurrent recurring window read the same READY task before its registry dispatch transition and accidentally launched a duplicate:
- Duplicate request_id: `rkb-ops001-source-handoff-workspace-key-mayak-20261229-2240-01`
- Duplicate Launcher job: `5e7dc74b-7198-4b9e-a710-89627bfa8b9c`
- Duplicate chat: `6b341b3b-6844-83eb-9c60-5280a55388d4`
- Duplicate model terminal: `model_status=failed`; Launcher receipt later became unavailable (`Job not found`), so the receipt's current status is UNKNOWN.
- Executor's explicit duplicate-stop result in canonical Slack: `1798576996.497309`. It states it stopped after reading the canonical thread; it did not inspect the DevCoveer workspace, post a task claim or CHANGE START, read/write source files, run tests, create a branch/commit/PR, or perform any product/provider/Kaggle action.
- Sponsor's urgent stop alert: Slack `1798577009.862889`. No second writer is authorized.

This duplicate did not modify the assigned handoff. The sole authorized writer remains the original job `629c29b3-abf5-4404-96bb-40fae4b8fe96` / request_id `rkb-ops001-launcher-scoped-handoff-mayak-20261229-2040-01` / chat `6b341adb-f9d0-83eb-89d8-748b44143ce1`, which claimed at Slack `1798576957.844929` and posted CHANGE START at `1798576959.533799`.

**Process correction:** the recurring goal and lifecycle now require an atomic compare-and-swap dispatch claim in the existing registry cell before `chatgpt_start`. The winning window writes `DISPATCH_INTENT request_id=<id> creator=<window/job>` using the current blob SHA; only that writer may start Launcher. After the start returns it replaces the intent with exact dispatch evidence. The same request_id is replayed after lost responses; a losing compare-and-swap must not send. This prevents a second window from observing READY and starting another executor. No new status, field, queue, lease, scheduler or registry was introduced.


## Sponsor acceptance — 2026-12-29T20:55Z — DONE

Global Driver sponsor accepted the exact implementation and packet criteria. This completes the supporting-code task, not the full RKB Comments product.

- Executor job `629c29b3-abf5-4404-96bb-40fae4b8fe96`, request `rkb-ops001-launcher-scoped-handoff-mayak-20261229-2040-01`, chat `6b341adb-f9d0-83eb-89d8-748b44143ce1`; task claim Slack `1798576957.844929`, CHANGE START `1798576959.533799`, final [RKB-OPS-001 RESULT / HANDOFF] Slack `1798577623.787859`. A later Launcher lookup returned `Job not found`; this attempt-scoped UNKNOWN is not acceptance authority because the task result and required DevCoveer/GitHub receipts were independently read.
- Tool repo `onedayonemasterpiece/codex-devcoveer-mcp`; branch `chatgpt/rkb-ops001-launcher-scoped-handoff-20261229`; exact base/parent `74b61b11f1c94673c465352c064d3deed8d95056`; commit/head `a4d68dfe55305a9e213caa130cb3da30fe4f7423`.
- PR #195 is OPEN / DRAFT / UNMERGED, base `main`, exact head above. Six changed paths match the packet allowlist: `runtime/source_handoff.py`, `runtime/direct_actions.py`, `runtime/direct_ops2.py`, `tests/test_source_handoff.py`, `tests/test_direct_ops_gateway.py`, `docs/source-handoff-p0.md`.
- Implemented optional bounded 1–128 character `workspace_key`; distinct Launcher request IDs isolate same-base/empty-patch handoffs; same key/project/base/patch replay preserves dirty work; same key with changed base/patch fails closed; only SHA-256(key) is stored; omitted key preserves exact legacy identity. Capability help distinguishes Launcher handoff from native-only `managed_worktree(task_ref + work_id)`.
- Focused suite 1: operation `op_e00eae2894795fb645ad8e2f`, completed/exit 0, **30 passed** (`tests/test_source_handoff.py` + `tests/test_direct_ops_gateway.py`).
- Focused suite 2: operation `op_49074c9502005a6adbf76837`, completed/exit 0, **32 passed, 4 skipped** (`tests/test_source_handoff_bridge.py` + `tests/test_direct_actions.py`).
- Both commands were first attempted with default `/tmp` and failed only because that filesystem hit `Disk quota exceeded` while creating temporary Git repositories. The unchanged suites then passed with pytest `--basetemp=/dev/shm/...`. No existing temp files were removed and no dependencies installed.
- GitHub Actions run `52611577996` (“Codex DevCoveer MCP Tests”) is terminal `completed/success`.
- Sponsor readback of assigned workspace at 2026-12-29T20:55:03Z: branch HEAD exact commit above, clean staged/unstaged/untracked state, tracked digest `9be77131ddbf433ecd5bb3798bde4baeb25675ab1edbc69dc3242a94c8f39ffb`. Workspace remains retained; no cleanup.
- Net production diff +44 LOC (`source_handoff.py` +42, `direct_actions.py` +2, `direct_ops2.py` net 0); PR total +169/-25. No queue, registry, lease, timer, retry, lock, cache, service or fallback added.
- No merge, deploy, restart, Notebook, Kaggle, PostgreSQL, Dataset, provider, credential, controller, VK or ACL mutation occurred. PR #195 intentionally remains draft and unmerged.

**Disposition:** `RKB-OPS-001 = DONE` as a supporting-code deliverable. Runtime availability is not asserted until PR integration/deployment. Main kernel `154177798` remains BLOCKED / not RUN-READY (20 planned RKB queries, 0 actual requests; 10 `local_rkb_reader_not_bound`); next Main action is to use the keyed Launcher handoff after the platform change is available, then prove native OpenCode → shared CLI → same-turn real passages/source IDs. Overall `goal_done=false`.


## Final integration and live acceptance — 2026-12-29T21:27Z

**The original PR is now integrated and deployed.**
- PR #195 was merged to `onedayonemasterpiece/codex-devcoveer-mcp/main`; merge commit `aa3d450a7199a524a3cad7c39f772f0ce7dc3ab8`. PR state is CLOSED/MERGED (not draft).
- Source was fetched by official Direct Ops Git fetch without updating the protected dirty checkout. The canonical installer `scripts/install-current-canonical-runtime.sh --defer-restart` was run from a clean exact-main Source Handoff pinned to this merge commit.
- Installer operation: `op_8dbd2d8f449327d2b2315827`, exit 0. `clean_host_build=PASS`; candidate tool count 27; candidate MCP and canonical wrapper acceptance PASS. Retained evidence: `/home/dev/artifacts/codex-devcoveer-mcp/20261229T211722Z-install-current-runtime`.
- Canonical MCP tunnel restarted using existing typed host action, operation `op_0fd0ae81788694a891333942`; `codex-devserver-tunnel.service` is active/running, PID `1973432`. OpenCode backend `opencode-devcoveer.service` remained active and was not restarted.
- Fresh live `direct_ops_v2/describe` schema digest: `46bca1e5b9259fc33ae87529ae43673dd5a73393a53b441920f845f9db996546`. The real live `stage_source_handoff` operation accepts optional `workspace_key`.

**Real live RKB acceptance (same exact RKB base, two distinct keys):**
- Base: `3344de283ae34ede56583d27c8ef04db2db032e9`.
- Key A selector `handoff:src_a5df9c4cafd3ce0ad29a9828`, stage op `op_f7c3f661fe51fa231c71445a`.
- Key B selector `handoff:src_1d03a2959a41f86342c71418`, stage op `op_2d10365fe31f3c0527440834`.
- Same-key A replay returned the same selector with `reused=true`, op `op_84ee97cdddd9ab7bcfee3552`.
- A real untracked smoke file was written only into A (op `op_61badd9d0410c290f84f00bf`, SHA-256 `910ac1cbc631b3b8620b041038ca66c04d884ea527b6c42a945e4c0708384248`). Same-key replay (op `op_dc080794077ba5b47ca69aee`) preserved that file; B remained clean. Guarded deletion removed the exact file/hash (op `op_574701729347338e68500e97`). Final A and B git_state were both clean at the same base. The canonical RKB root was not changed.
- This verifies live isolation, replay, preservation of dirty edits, independent clean workspace and cleanup. No additional task infrastructure is required.

**Downstream rule:** every ChatGPT Launcher executor uses its unique `chatgpt_start.request_id` as `workspace_key`, then uses the returned `handoff:<id>` as the project selector for all project operations. Never convert Launcher IDs to native `task_ref`; native `managed_worktree` remains for true native DevCoveer threads only. Preserve one writer per selector.

