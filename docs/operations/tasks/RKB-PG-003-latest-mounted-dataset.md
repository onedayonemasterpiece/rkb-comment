# RKB-PG-003 — Build a latest-mounted Dataset-aware PG Stage-C Notebook

**Task type:** NOTEBOOK_CODE  
**Priority:** P0 (direct prerequisite to the active PG Lab P0)  
**Sponsor:** PG Steward (retains end-to-end integration, kernel launch and Stage-C acceptance accountability)  
**Executor:** one-shot Task Launcher code executor; task ownership only, no role transfer  
**Status:** IN_PROGRESS  
**Target:** `zigomaro/rkb-pg-opencode-lab`, Kaggle kernel ID `155273942`  
**Canonical task source:** `onedayonemasterpiece/rkb-comment` default branch `main`  
**Product parent:** `RKB-PG-001` remains IN_PROGRESS and owns the same-kernel provider run and final end-to-end acceptance.

## Required result

Produce a genuinely changed, source-pinned PG Lab Notebook whose metadata attaches only the stable Dataset slug `zigomaro/rkb-pg-checkpoints`, and whose runtime derives snapshot identity from the Dataset actually mounted for that Kaggle launch. Validate the mounted manifest against source-control metadata and hash the actual mounted archive against the manifest. The same run must pass the derived snapshot provenance to the existing local RKB CLI/custom tool.

Do not launch or push this candidate. The existing PG kernel version 13 is already accepted and currently QUEUED; `RKB-PG-001`'s sponsor owns that exact provider run. This task is local candidate implementation and tests only.

## Owner requirement and concrete defect

Binding owner correction: canonical Slack `C0C8RT9JB2P`, message `1798400652.107519` (2026-12-27). Every PG Lab run must use the latest published `zigomaro/rkb-pg-checkpoints` Dataset version. Kernel metadata contains only the stable slug. At runtime, record the actual mounted snapshot identity (manifest SHA, generation, applied/base sequence, coverage, archive key/size/SHA); verify manifest ↔ source-control consistency and hash the actual mounted archive. Do not gate on a Dataset version, generation, sequence, manifest hash or archive hash baked into a Notebook/build/test. A numeric Dataset version may be logged only when Kaggle naturally exposes it; it is not acceptance.

This is not a hypothetical hardening request. The current candidate builder at the existing PG worktree HEAD contains fixed v1190 substitutions and receipt literals:
- `artifacts/build_pg_lab_stagec_notebook.py` SHA256 `006c2d9f39fe3bf83eed24c854c9b2064cb7f2e176bb3a809fcd49b9a9d0ddb6`, 627 lines.
- Lines 118–147 replace the accepted v12 Notebook with Dataset version 1190, manifest SHA `acc012d...`, control SHA `6bf38f...`, archive SHA `192bd...`, archive size 8,899,655,680 bytes, sequence 70039, and v1190 run labels.
- Lines 250–258 embed `SNAPSHOT_INFO` with `dataset_version=1190`, a fixed manifest SHA, generation, sequence, snapshot time and coverage.
- Line 297 labels the restored PG instance as v1190; lines 612–615 write fixed manifest/control SHA, generation and sequence into the build receipt.
- `artifacts/verify_pg_lab_stagec_compact.py` SHA256 `14dab73593c47c709be11450fdd6651fc08c584a8f8c07e7e76a9aaab70077d7`, 236 lines, asserts `snapshot_sequence == 70039` and the fixed generation at lines 72–73, requires `EXPECTED_DATASET_VERSION = 1190` and the v1190 run label at lines 179–189, and asserts a static `SNAPSHOT_INFO`.
- The current retry5 Notebook was pushed as provider version 13 (receipt in the live canonical thread and Handoff); its status is QUEUED. It is not proof of compliance with the later latest-mounted Dataset correction.

**Who notices / frequency:** every PG Lab execution after a Dataset publication. If the published Dataset advances between build and run, a v1190-only Notebook either rejects the actually mounted latest snapshot or reports stale provenance. This prevents the end-to-end local RKB search result in that run.

**Root cause:** the candidate builder and embedded Stage-C Notebook encode the values from one observed Dataset snapshot as runtime requirements; the verifier then blesses those same constants. It is not a Kaggle CLI-version or provider-current-version problem.

## Hypothesis and minimal implementation

Use the existing accepted v12 Stage-B mount/path and manifest/control/archive contract. Reuse its existing parsing, filesystem discovery and validation rather than adding a second Dataset-discovery mechanism.

1. Keep kernel metadata `dataset_sources=["zigomaro/rkb-pg-checkpoints"]` (stable slug only).
2. In the generated Notebook, locate the actual mounted Dataset using the existing Kaggle input path contract. Read the mounted `base-manifest.json` and `source-control.json`; validate the exact relationship already defined by those files and the existing Stage-B restore code. Do not infer the schema from the old v1190 fixture.
3. Derive generation, base/applied sequence, snapshot time, coverage, archive key/path, expected archive bytes and SHA from those mounted files. Resolve the archive beneath the mounted Dataset root, reject path escape/symlink/non-regular file, and compare the actual mounted archive byte count and SHA to the manifest before native PG startup.
4. Construct the existing Stage-C `SNAPSHOT_INFO` from the runtime-derived values and write it into the existing RKB source-root snapshot-info file. Keep the existing `rkb_reader` read-only search contract and the per-query same-transaction `fused_search(snapshot_guard=...)` check unchanged.
5. Record the observed manifest/control/archive hashes and snapshot identity in the run receipt. A numeric Dataset version is informational only if the existing runtime/platform exposes it; absence must not fail the run.
6. Retain the 252-file source-bundle manifest/hash validation, compact archive lossless decode, source-root checks, Stage0 0o711 ordering, one-million-byte Notebook cap, strict zero-cost model selection, Web Search disabled/Web Fetch forbidden, and all no-write constraints. Do not weaken existing guards to make the new fixture pass.

## Distinguishing regression and acceptance

The regression must fail against the current v1190-hardcoded candidate and pass after the change:

- A v1190-shaped mounted fixture passes and the receipt reflects the fixture's values.
- A second newer fixture with different Dataset version (when represented), generation, sequence, snapshot time, coverage, archive key/size/SHA also passes without editing Notebook constants; the receipt and generated `SNAPSHOT_INFO` reflect that second fixture exactly.
- A manifest/source-control mismatch and an archive byte/hash mismatch fail before PostgreSQL starts. These are concrete untrusted mounted-input boundaries required by the owner correction.
- The generated Notebook has stable-slug metadata and no fixed Dataset version/generation/sequence/manifest/archive hash gates. Remove the old verifier assertions that require v1190/70039; replace them with the dynamic fixture assertions. The test must not merely grep for the absence of the strings while skipping runtime behavior.
- Candidate verifier passes the 252-file decode/hash/round-trip and exact serialized Notebook-size checks; the generated executable Notebook is <=1,000,000 bytes. Stage0 ordering and Stage-C insertion before PostgreSQL finally remain valid.
- Re-run the focused new regression, `artifacts/verify_pg_lab_stagec_compact.py`, and the relevant existing suite `artifacts/run_pg_stagec_suites.py`; record exact commands, job/operation IDs and counts.
- The source bundle must be regenerated from the exact current PG worktree source bytes, with a matching source manifest and build receipt. Do not silently overwrite existing retry1–retry5 artifacts.

This task is code-candidate acceptance only. After sponsor integration, `RKB-PG-001` still must observe its already queued v13 run and complete the actual OpenCode model tool call → local custom tool → local RKB CLI → real read-only SQL → passage/source IDs/provenance acceptance. A local fixture or candidate build is not that product result.

## Exact workspace continuity and write scope

Use the existing primary worktree; do not allocate another checkout or switch branches:
- DevCoveer project: `mira-rkb-local-binding-20261206`
- Path: `/home/dev/projects/mira-rkb-local-binding-20261206`
- Branch: `chatgpt/rkb-pg-opencode-stage-c-20261227`
- Entry HEAD: `8b8da6965f7f957b0dec6369b99e2e325287499b`
- Entry tracked workspace digest: `6392cc055c8475040dd224f3c23c907b2813e147cde9a18006e475493c98a0c5`
- Entry staged paths: none.
- Existing dirty tracked files to preserve and not edit: `scripts/production/rkb_pg_search_cli.py`, `src/regional_knowledge/kaggle_bootstrap.py`, `tests/test_rkb_pg_search_cli.py`.
- Existing untracked artifacts/retry1–retry5 directories are predecessor work and must remain intact.

**Exclusive task write scope:** `artifacts/build_pg_lab_stagec_notebook.py`, `artifacts/verify_pg_lab_stagec_compact.py`, one focused test file if needed, and a new output directory `artifacts/pg-opencode-lab-stagec-latest-mounted/`. Do not edit the existing dirty tracked files above, any other source package, the accepted base Notebook, retry1–retry5 outputs, Worklog/Handoff, or the provider kernel/Dataset. Reconcile exact HEAD/digest and all staged/unstaged/untracked paths before any write. If the exact worktree is unavailable or changed in a conflicting way, do not create a replacement checkout; report the exact conflict to the sponsor.

## Executor procedure and safety

- Required capabilities: connected DevCoveer project probing and file read/write/test operations in the exact worktree; ability to post/read the canonical Slack thread. Do not claim the task unless the exact project/path/branch/HEAD and these tools are available.
- Before writes, post `[TASK CLAIM RKB-PG-003]` and `[CHANGE START]` to the canonical Slack thread. State task executor vs PG sponsor separately; include owner correction, defect, falsifiable hypothesis, exact workspace and write paths, and distinguishing regression.
- Read and apply the Devserver simplicity skill before changes: https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md
- No Kaggle push/run or watcher action; no Dataset publish/mutation; no production PG write; no VK API write/post/comment/reply; no paid inference; no credential/ACL change; no merge/deploy. Do not add Google API-key retrieval or any credential path; that is explicitly outside this task.
- No new queue, cache, retry, flag, mode, state registry, provider polling layer, version gate or recovery mechanism. No CLI upgrade/install. Prefer the smallest subtraction/replacement in the existing builder and verifier.

## Required result handoff

Post `[CHANGE RESULT]` in the canonical Slack thread with final worktree path/branch/HEAD/digest; changed paths; net line diff; committed vs untracked state; new Notebook SHA/bytes; metadata SHA; source manifest/payload/build receipt SHAs; dynamic snapshot fixture results; focused regression and full relevant suite results; and explicit confirmation that no provider/Dataset/PG/VK/credential side effect was made. Leave the task at `VERIFY` for PG Steward sponsor acceptance; do not close RKB-PG-001 or claim the product objective complete.


## Launcher dispatch — 2026-12-27T20:00:13.569Z

- Execution mode: one-shot Task Launcher code executor; no role transfer.
- `request_id`: `rkb-pg-003-latest-mounted-dataset-20261227-v1`
- `job_id`: `d06f9ec4-53b1-44bf-bdd1-b441aaf213c3`
- Launcher delivery at registration: `queued`
- ChatGPT execution at registration: `not_started`
- `chat_id` / direct `chat_url`: not yet returned; update this packet/index after the exact job reports sent.
- The executor owns only the builder/verifier/focused-test write scope. PG Steward retains role sponsorship, same-kernel run observation, integration and acceptance. No kernel/Dataset/PG side effect is assigned to this job.


## Self-execution after confirmed no-change one-shot failure — 2026-12-27T20:03:49.939Z

- Previous one-shot job `d06f9ec4-53b1-44bf-bdd1-b441aaf213c3`, request `rkb-pg-003-latest-mounted-dataset-20261227-v1`, delivery `sent`, direct chat [6b316e71-765c-83eb-ba3f-926a3307a6f9](https://chatgpt.com/c/6b316e71-765c-83eb-ba3f-926a3307a6f9).
- Exact terminal model report at `2026-12-27T20:01:17.128Z`: `model_status=failed`; executor confirms required DevCoveer and Slack tools unavailable in that context, stopped at capability preflight before packet/worktree access; no file, Git, artifact or external side effect. Complete canonical Slack thread through `1798401671.382109` contains no executor task claim/update.
- Reservation released under the task execution reliability rule. Current persistent-goal-window executor `94fcb5b8-ffc8-4569-b57e-129c507f8d62` self-claims this task; task claim and `[CHANGE START]` are Slack ts `1798401718.265879`. This is not a PG Steward role claim or transfer.
- PG Steward sponsor and same-kernel owner remain `a5ed63b8-c5de-4f57-83d7-d870b174b6e7`; version 13's exact provider run is RUNNING per Slack `1798401494.840749`. This task does not touch that kernel or Dataset.
- Current exact worktree entry check: project `mira-rkb-local-binding-20261206`, path `/home/dev/projects/mira-rkb-local-binding-20261206`, branch `chatgpt/rkb-pg-opencode-stage-c-20261227`, HEAD `8b8da6965f7f957b0dec6369b99e2e325287499b`, tracked digest `6392cc055c8475040dd224f3c23c907b2813e147cde9a18006e475493c98a0c5`; staged=[], existing dirty tracked paths and all untracked files preserved.
- Kaggle warm-debugging repository copy at `.agents/skills/kaggle-warm-debugging` was read in full, including `SKILL.md` SHA `3d00bc722e05d7294d5519d7db72982fcf928bbebeacdfb0f5cd39a78513fe44`, RKB profile SHA `0f6df8f2f48da9c9db1bdd7cd8a1578b2a5cab916d8042b34b4f685069848892`, lifecycle SHA `e89928d4106002dea52b3fe0e1339113d6f266b7c56c16a077643c01a2126cd6`, evidence SHA `d32690bddec380ab7de4d2bf5a5aeac0afb4ec785254cc9e31e295a1568f312a`. The external installed path listed in historical docs could not be inspected with the available project/host read tools; no claim of external skill installation/activation is made. Work in this task remains local fixture/candidate work; no Kaggle runtime action.
