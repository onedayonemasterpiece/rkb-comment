# RKB-PG-003 — Make the local PG snapshot reader accept an unversioned latest-mounted Dataset

**Task type:** SUPPORTING_CODE  
**Priority:** P0 (required consumer compatibility for the active PG latest-mounted Notebook P0)  
**Sponsor:** PG Steward (retains PG Lab integration, kernel launch and same-run Stage-C acceptance)  
**Executor:** current persistent-goal-window task executor; task claim is separate from role ownership  
**Status:** DONE  
**Target:** `zigomaro/rkb-pg-opencode-lab`, kernel ID `155273942`  
**Canonical task source:** `onedayonemasterpiece/rkb-comment` default branch `main`  
**Parent:** `RKB-PG-001` remains the active Notebook/provider-run P0. PG Steward owns the Stage0 root fix, latest-mounted Notebook builder/verifier and exact kernel 155273942. This task handles only the disjoint local CLI consumer schema.

## Required result

Update the existing `scripts/production/rkb_pg_search_cli.py::read_snapshot()` input contract so a mounted latest Dataset can be consumed when Kaggle does not naturally expose its numeric Dataset version. A positive integer version remains accepted and validated when it is present; absent or null means unreported, not invalid.

Keep every other snapshot provenance and read-only search invariant intact: dataset slug, manifest SHA-256, database generation, base sequence, snapshot_time string (use the explicit value when supplied, otherwise the existing caller may record `UNKNOWN`), coverage, `rkb_reader`, `REPEATABLE READ READ ONLY`, exact same-transaction generation/sequence `snapshot_guard`, and actual passage/source provenance.

This is supporting-code acceptance only. It does not create or push a Notebook and is not end-to-end product acceptance. The sponsor independently owns the current Stage0/latest-mounted Notebook work and the existing PG provider run.

## Owner requirement and concrete defect

Binding owner correction: canonical Slack `C0C8RT9JB2P`, message `1798400652.107519` (2026-12-27). Kernel metadata carries only stable slug `zigomaro/rkb-pg-checkpoints`; at runtime derive the snapshot identity from the actually mounted latest Dataset. A numeric Dataset version may be logged only if Kaggle naturally exposes it; it is not acceptance and must not be required.

Observed consumer defect in this exact worktree:
- `scripts/production/rkb_pg_search_cli.py`, current pre-task dirty SHA `c702eca98686a5bc46001118578bd60c0bd1ec2eb36480b926c66f3fc49238dd`.
- `read_snapshot()` lines 104–135 requires the exact seven-key shape including `dataset_version`, then rejects any value other than an integer >=1. This blocks an otherwise valid latest-mounted snapshot when the provider gives no numeric version.
- Existing actual mounted Dataset v1190 manifest SHA `acc012dcbec9549e4495b6240622b3ed7a5d5e73c4117d5cec958bb8d3b74152` and source-control SHA `6bf38f862c5ce923aeda5b50131adc12aefe4af07f871fbf462b5a8142deaa5e` do not contain `snapshot_time`, `created_at` or `snapshot_utc`. The current parser only requires `snapshot_time` to be a string; when no natural timestamp exists the caller must state `UNKNOWN`, not invent a time.
- The same CLI already contains sponsor-owned dirty changes that must be preserved exactly: startup requires `applied_sequence == base_sequence`, and `search_request()` passes a per-query `snapshot_guard` into existing `fused_search`. This guard checks database generation and applied sequence inside the actual `REPEATABLE READ READ ONLY` query transaction. It is not part of this task to rewrite or relax it.
- Existing test file `tests/test_rkb_pg_search_cli.py` current pre-task dirty SHA `4cbf39d03a8f63d812cb759e58be8eb3ba6464dd432322fd3ee7e4ee5b2030c3` covers same-sequence acceptance, sequence/generation mismatch rejection and exact guard SQL. Preserve all those tests and modifications.

**Who notices / frequency:** every Stage-C run where the Kaggle-mounted latest Dataset has no exposed numeric version. The local OpenCode custom tool is otherwise unavailable before its first search call because `read_snapshot()` rejects the startup metadata.

**Root cause:** the local CLI consumer treats incidental provider metadata as a required field. The Notebook must no longer bake a version, and this one consumer must accept the resulting truthful snapshot.

## Minimal implementation

1. In `read_snapshot()`, make `dataset_version` an optional known field. Continue rejecting unknown keys. Accept absent or null. If present and non-null, require a true integer (not bool) >=1. Do not synthesize a version.
2. Keep the existing required keys and all validation for dataset_slug, manifest_sha256, database_generation, base_sequence, snapshot_time and coverage unchanged.
3. Do not change `open_reader()`, the exact-sequence startup check, `snapshot_guard`, the SQL query, retrieval ranking, timeouts, result serialization, credentials, or any other search behavior.
4. Add focused tests in the existing `tests/test_rkb_pg_search_cli.py`: (a) missing dataset_version accepted; (b) null accepted; (c) positive integer still accepted; (d) bool/string/zero/negative rejected. Keep existing same-snapshot guard tests unchanged.
5. Run the focused CLI test file and the relevant existing Stage-C suite if time permits. Record exact command, counts and operation/job IDs. Do not build, push or run Kaggle from this task.

## Exact worktree continuity and write scope

Continue the already selected primary PG worktree:
- DevCoveer project: `mira-rkb-local-binding-20261206`
- Path: `/home/dev/projects/mira-rkb-local-binding-20261206`
- Branch: `chatgpt/rkb-pg-opencode-stage-c-20261227`
- Entry HEAD: `8b8da6965f7f957b0dec6369b99e2e325287499b`
- Entry tracked workspace digest: `6392cc055c8475040dd224f3c23c907b2813e147cde9a18006e475493c98a0c5`
- Staged paths: none.
- Existing dirty tracked paths: `scripts/production/rkb_pg_search_cli.py`, `src/regional_knowledge/kaggle_bootstrap.py`, `tests/test_rkb_pg_search_cli.py`.
- Preserve all current dirty content and every untracked artifact/retry1–retry5 directory. Before editing, reconcile exact current HEAD, digest and all paths; no reset/stash/clean/branch switch/new worktree.

**Exclusive write scope for this task:** only
- `scripts/production/rkb_pg_search_cli.py`
- `tests/test_rkb_pg_search_cli.py`

These two paths were already dirty from the PG Steward's prior snapshot-guard implementation. Preserve those exact changes and make only the small optional-version compatibility described above. No other source, builder, verifier, Notebook, launch-intent, receipt, candidate output, Worklog/Handoff or registry changes are assigned to this task. The PG Steward sponsor independently owns `artifacts/build_pg_lab_stagec_notebook.py` and `artifacts/verify_pg_lab_stagec_compact.py` following its later CHANGE START at Slack `1798401862.777929`; do not edit those overlapping files.

## Simplicity and safety

Read and apply the Devserver simplicity skill before changes: https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md

The project Kaggle warm-debugging repo copy and its RKB/profile/lifecycle/evidence references have been read. The external installed skill path could not be verified using available project-relative/host inventory tools; do not claim external activation. This task is local code/test only.

No Kaggle push/run/cancel or watcher action; no Dataset publish/mutation; no production PG write; no VK API write/post/comment/reply; no paid inference; no credential/ACL change; no merge/deploy. No new queue, cache, retry, flag, mode, state registry, provider polling layer, version gate or recovery path. No Kaggle CLI install/upgrade. No second retrieval backend. Do not alter the sponsor-owned same-transaction snapshot_guard.

## Launcher and ownership history

- One-shot executor request `rkb-pg-003-latest-mounted-dataset-20261227-v1`, job `d06f9ec4-53b1-44bf-bdd1-b441aaf213c3`, direct chat `https://chatgpt.com/c/6b316e71-765c-83eb-ba3f-926a3307a6f9`, terminated `model_status=failed` at `2026-12-27T20:01:17.128Z`. Its exact report confirms missing DevCoveer/Slack tools at capability preflight before packet/worktree read; no project or external changes occurred.
- Current persistent-goal-window task claim and CHANGE START: Slack `1798401718.265879`; executor is not the PG Steward role holder.
- Builder/verifier write paths were explicitly released to the PG Steward sponsor after its separate CHANGE START `1798401862.777929`. This packet now owns only the two CLI consumer/test paths above.

## Required result handoff

Post `[CHANGE RESULT]` in canonical Slack thread `C0C8RT9JB2P` with exact worktree/branch/HEAD/digest; changed paths; net lines; preserved prior dirty changes; focused test command/count and relevant suite status; and explicit confirmation of no provider/Dataset/PG/VK/credential side effect. Leave the task at `VERIFY` for PG Steward sponsor review. This does not close parent RKB-PG-001 or complete the product objective.


## CHANGE RESULT — optional Dataset version consumer fix (2026-12-27T20:13Z)

**Result:** implemented the minimal local consumer compatibility required by owner correction `1798400652.107519`. The builder/verifier paths are owned by the PG Steward's separate P1 CHANGE START and were not touched by this task.

- `scripts/production/rkb_pg_search_cli.py`: final SHA256 `d3e4aacaa5d6193084ce6c072619ff0581332a77ffbaf79a1056ea032f482f07`; entry SHA `c702eca98686a5bc46001118578bd60c0bd1ec2eb36480b926c66f3fc49238dd`. Net +5 lines for this task. `read_snapshot()` no longer requires `dataset_version`; absent and null are accepted. When present it must be a true integer >=1. All other snapshot keys, unknown-key rejection, manifest SHA, generation, sequence, timestamp string and coverage validation remain as before.
- `tests/test_rkb_pg_search_cli.py`: final SHA256 `8bd54ddeca6d3296fdefe23174a8dca6b40dceb2ae7986124a1bd02db7a1ad31`; entry SHA `4cbf39d03a8f63d812cb759e58be8eb3ba6464dd432322fd3ee7e4ee5b2030c3`. Net +27 lines for this task. Added two positive cases (missing/null) and five invalid cases (bool true/false, string, zero, negative). Earlier sponsor-owned exact sequence and same-transaction `snapshot_guard` tests remain intact.
- Task increment: +32 net lines total (+5 CLI, +27 tests); no other paths changed by this task.
- Focused regression `pytest -q tests/test_rkb_pg_search_cli.py`: job `job_9cb136b6f2bd38486d22f5b4`, operation `op_3ddd7c0d626eff8a8bd25e02`, exit 0, 25 passed.
- Relevant Stage-C suite `python artifacts/run_pg_stagec_suites.py`: job `job_b7253b49b977741b46863571`, operation `op_aca1ca3de2c64edcbda9e418`, exit 0, 105 passed in 14.21s.
- Exact worktree: project `mira-rkb-local-binding-20261206`, `/home/dev/projects/mira-rkb-local-binding-20261206`, branch `chatgpt/rkb-pg-opencode-stage-c-20261227`, HEAD `8b8da6965f7f957b0dec6369b99e2e325287499b`, tracked digest `0a4c9f6780db9e38cd6ec9fcf5b22bb020429ff70d14feceffa21d2d242f61ad`. Staged=[]; unstaged tracked paths only the CLI, pre-existing `src/regional_knowledge/kaggle_bootstrap.py`, and CLI tests; 136 untracked paths retained unchanged. No reset/stash/clean/branch switch.
- No Kaggle push/run/cancel, Dataset publish/mutation, production PG write, VK API action, credential/ACL change, paid inference, merge or deploy.

**Sponsor verification remains required.** Confirm the consumer can read the latest-mounted manifest-derived snapshot when Kaggle supplies no numeric version, while retaining the same-transaction guard. This task stays `VERIFY`; it does not close parent RKB-PG-001 or the overall comments product goal.


## Sponsor VERIFY result — DONE (2026-12-27T20:20Z)

**Disposition:** sponsor acceptance passed; this supporting-code task is DONE. The parent RKB-PG-001 Notebook/provider run and full product outcome remain open.

- Final CLI: `scripts/production/rkb_pg_search_cli.py`, SHA256 `d3e4aacaa5d6193084ce6c072619ff0581332a77ffbaf79a1056ea032f482f07`, 12,078 B. The accepted change is exactly +5 lines: absent or null `dataset_version` is unreported and accepted; when present, value must be an actual positive integer (bool/string/zero/negative rejected). All required snapshot fields and unknown-key rejection remain.
- Final tests: `tests/test_rkb_pg_search_cli.py`, SHA256 `8bd54ddeca6d3296fdefe23174a8dca6b40dceb2ae7986124a1bd02db7a1ad31`, 9,854 B. This task adds +27 lines. Two accepted cases (missing/null) and five invalid cases (true/false/string/zero/negative) are covered.
- Sponsor reran exact focused command `pytest -q tests/test_rkb_pg_search_cli.py`: operation `op_93c54c5d3aeb9a2b51c2f785`, exit 0, 25 passed. Sponsor also reran `artifacts/run_pg_stagec_suites.py`: operation `op_76dda3483410afd0f6607e9b`, exit 0, 105 passed in 10.91s.
- Sponsor code review confirms `open_reader()` still connects as `rkb_reader`, sets `REPEATABLE READ READ ONLY`, and validates PG17, pgvector 0.8.4, database generation and exact base sequence. `search_request()` still passes the same in-transaction `snapshot_guard` into the existing `fused_search`; test `test_search_request_passes_exact_snapshot_guard` remains. Retrieval/search semantics were not modified.
- Integration is confirmed against the sponsor's retry7 latest-mounted Notebook candidate: its runtime helper derives the mapping from actual mounted manifest/control/archive and sets `dataset_version=None`; the existing Stage-C cell writes this exact `SNAPSHOT_INFO` to the snapshot JSON consumed through `RKB_PG_SNAPSHOT_INFO`. The retry7 source manifest pins this exact CLI SHA. Local build, two-distinct-fixture dynamic snapshot verifier and relevant 105-test Stage-C suite all pass. This is source-level integration evidence; the provider run remains pending and is not claimed complete.
- Exact worktree: project `mira-rkb-local-binding-20261206`; path `/home/dev/projects/mira-rkb-local-binding-20261206`; branch `chatgpt/rkb-pg-opencode-stage-c-20261227`; HEAD `8b8da6965f7f957b0dec6369b99e2e325287499b`; tracked workspace digest `0a4c9f6780db9e38cd6ec9fcf5b22bb020429ff70d14feceffa21d2d242f61ad`. Staged=[]; existing dirty tracked CLI/bootstrap/tests and all untracked artifact files preserved. No reset/stash/clean/branch switch. No other path was edited for this task.
- No Kaggle push/run/cancel, Dataset publish/mutation, production PG write, VK API action, paid inference, credential/ACL change, merge or deploy. The task is closed only as a local supporting-code consumer fix; no actual same-run passage/source result is implied.
- Sponsor acceptance is posted in canonical Slack thread at `1798403228.306729`.

