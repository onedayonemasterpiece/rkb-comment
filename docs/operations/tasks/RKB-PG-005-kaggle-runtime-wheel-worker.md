## CURRENT SPONSOR VERIFY — 2026-12-29T02:57Z — remote wheel implementation delivered; existing CI still running

- PG Steward sponsor window/job: `7158dc73-f46f-4d31-a298-c356bc9a55d0`; role claim Slack `1798512800.328439`. This is a task-sponsor verification update only; no write to the executor's upstream branch.
- One-shot request: `rkb-pg005-wheel-remote-20261229-0242`; Launcher job `fcfd0a2c-66ba-4860-9b2e-30845d18ab9f`. Latest exact Launcher status lookup returned `Job not found` (attempt-level delivery record UNKNOWN, not a no-delivery or reservation signal). Execution/delivery is independently proven by the canonical Slack task claim `1798512299.096909`, CHANGE START `1798512329.920899`, CHANGE RESULT `1798512595.700809`, and the pushed remote branch/PR below. No retry or duplicate dispatch.
- Upstream `onedayonemasterpiece/regional-knowledge-base`: base `main@77aa1a22c85e11474435b47d032ea6703f65502d`; branch `chatgpt/rkb-pg005-wheel-worker-20261229-remote`; exact PR head `016bbfba7afe01b2767ca1416e902951b0a287c5`; commits `01bc32a09dbc4e29c0861066b776dcde5d1275f8` and `016bbfba7afe01b2767ca1416e902951b0a287c5`.
- PR [#998](https://github.com/onedayonemasterpiece/regional-knowledge-base/pull/998) is OPEN, non-draft, UNMERGED, GitHub mergeable=true. Exact changed paths are only `pyproject.toml` (+2 net production LOC; Hatch force-includes the existing `scripts/production/bge_kaggle_worker.py` at wheel root as `bge_kaggle_worker.py`) and `tests/test_kaggle_runtime_wheel.py` (+132 test LOC). The existing worker source was not moved/copied; no new dependency, workflow, runtime or version change.
- Existing upstream CI only: [run 52435651140](https://github.com/onedayonemasterpiece/regional-knowledge-base/actions/runs/52435651140), run #3574, exact head `016bbfba7afe01b2767ca1416e902951b0a287c5`. At sponsor readback, Python 3.13 job `162205935102` and Python 3.12 job `162205935428` are both `in_progress` at `pytest`; checkout, Python setup, project extras install and existing apt prerequisite completed in both. CI logs have not supplied a terminal result, wheel filename/bytes/SHA-256 or imported-module path receipt. Therefore **no CI PASS / built-wheel acceptance is claimed yet**.
- Sponsor source review: the single force-include mapping addresses the observed top-level worker omission and the regression exercises the actual built wheel archive, temporary target installation, clean subprocess import paths and lazy-worker boundary. The primary Kaggle probe, however, also lacked `regional_knowledge` and `psycopg`; the wheel packaging change alone does not establish that the wheel is present/installed in the PG Lab runtime. That is a separate parent RKB-PG-001 runtime integration proof, not implied by this PR.
- Primary PG Lab `155273942` remains unchanged and COMPLETE; official logs still expose only the existing probe at epoch `1798502097.9286342`: Dataset and manifest present, `psycopg`, `regional_knowledge`, protocol/search and `bge_kaggle_worker` missing, no CLI searches or source-backed results. No package install, DB/Dataset mutation, Notebook push/run/cancel, provider call, merge or deployment occurred.
- Lifecycle disposition: implementation was delivered and executor CHANGE RESULT is present, so this child moves from DISPATCHED to **VERIFY** for sponsor-side exact CI/wheel verification. It remains distinct from parent RKB-PG-001 acceptance; do not mark the product path complete from this supporting-code change.

---

## CURRENT EXECUTION ROUTE OVERRIDE — 2026-12-29T02:41Z — remote GitHub branch + existing PR CI

The previous implementation attempt was correctly blocked before edits because DevCoveer could not create a managed worktree (`op_49d6a37b3a7a11350c4671e4`, “too many active managed worktrees”, `worktree=null`; old one-shot job `c53b7c67-5591-49ef-a1ed-f0b936bc3a9b`). Do not retry that attempt or touch any dirty checkout/handoff. A supported source-isolation and verification route is now established through the existing GitHub integration; local managed-worktree capacity is no longer a prerequisite for this task.

Fresh upstream readback on the default branch:
- `regional-knowledge-base/main` HEAD: `77aa1a22c85e11474435b47d032ea6703f65502d` (2026-12-29T01:30:56Z).
- `pyproject.toml` blob: `9fb721e699c75b7e652f0eb4960858a6366327ab`.
- Existing worker `scripts/production/bge_kaggle_worker.py` blob: `432f1a77d03f6a9c140ee7de417682d6c53ac849`.
- Existing CI `.github/workflows/ci.yml` blob: `e252c8935cc4fdbdaaba816cf825d9e70a33ef8e`. It triggers on both `push` and `pull_request`, tests Python 3.12/3.13, installs `.[dev,ingest,kaggle]`, and runs `pytest`. Use this existing PR CI; do not add or modify a workflow.

**Execution isolation (remote only):** create a fresh branch directly from the exact current upstream `main` SHA using the GitHub API; proposed branch `chatgpt/rkb-pg005-wheel-worker-20261229-remote`. Write only the two allowed paths below, sequentially, using each fresh blob SHA. Open an unmerged PR to `main`; use the existing `ci.yml` run and its exact job logs as test evidence. Do not create/reuse any local checkout, managed worktree, Source Handoff or temporary clone; do not alter any dirty workspace. The old worktree-capacity denial remains preserved history, not a blocker for this remote-only route.

Required wheel regression:
1. Build the actual wheel from the exact PR checkout using the standard PEP 517 build path (e.g. `python -m pip wheel --no-deps` into a temporary test directory; build isolation obtains the declared Hatchling backend).
2. Inspect the built wheel archive: retain `regional_knowledge/kaggle_protocol.py` and `regional_knowledge/kaggle_search.py`, and include exactly the top-level import path `bge_kaggle_worker.py`.
3. Install that wheel into a temporary target (without loading weights) and import `regional_knowledge.kaggle_protocol`, `regional_knowledge.kaggle_search`, `bge_kaggle_worker`, and `psycopg` in a clean subprocess with the target path first. Assert that importing the worker does not load torch/transformers or BGE weights; model loading remains lazy.
4. The regression must fail on the baseline wheel and pass on the PR wheel. Run the existing full CI `pytest` workflow on both configured Python versions. Report exact commands, counts, exit codes, workflow/run/job IDs, wheel filename/bytes/SHA-256 and imported module paths.

Hatch's existing public `force-include` mapping can map an existing script to a desired wheel path; use the documented configuration, not a guessed custom build mechanism: https://hatch.pypa.io/dev/config/build/#forced-inclusion. Keep the existing package/dependency declarations unchanged except for the smallest inclusion mapping required. No package version bump.

The Devserver simplicity skill remains mandatory before implementation and is linked here: https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md. The person-level failure is every PG Lab reader/CLI request that cannot import the existing search and worker modules. The observed root is the wheel's explicit `packages = ["src/regional_knowledge"]` selection excluding the existing worker script; existing GitHub PR isolation + CI is sufficient, so no additional worktree/queue/build infrastructure is justified.

The prior `RKB-PG-005` attempt/job/operation IDs must remain in the dispatch history. This is a new one-shot execution attempt of the same stable Problem Key, not a new task. Sponsor (PG Steward) still owns integration and live Kaggle acceptance. This supporting-code task does not launch or mutate kernel `155273942`; after sponsor acceptance, PG Steward continues the existing primary-kernel integration without a duplicate run.

---

# RKB-PG-005 — Include the existing BGE Kaggle worker in the standard RKB wheel

**Task type:** SUPPORTING_CODE  
**Problem Key:** `pg.stagec.latest-mounted-dataset` (linked child of RKB-PG-001; same product outcome, not a new problem identity)  
**Normalized problem:** The existing provider-neutral RKB CLI imports `bge_kaggle_worker`, but the upstream Hatch wheel only packages `src/regional_knowledge`, so a normal package install cannot satisfy the CLI's existing import contract inside Kaggle.  
**Recognition clues:** Primary PG Lab probe reports `ModuleNotFoundError: bge_kaggle_worker`; upstream `pyproject.toml` wheel target contains only `src/regional_knowledge`; existing worker remains under `scripts/production/bge_kaggle_worker.py`; shared CLI executes `from bge_kaggle_worker import load_encoder`.  
**Priority:** P0 (direct dependency of Dataset → shared CLI → model-turn retrieval)  
**Role sponsor:** PG Steward (retains integration, Kaggle runtime delivery and acceptance accountability)  
**Executor:** one-shot Launcher child; owns only the upstream packaging files listed below.  
**Execution mode:** one-shot implementation task; sponsor verifies/integrates.  
**Canonical task source:** `onedayonemasterpiece/rkb-comment`, default branch `main`.  
**Upstream implementation repository:** `onedayonemasterpiece/regional-knowledge-base`, default branch `main`.  
**Upstream baseline at task creation:** remote `main` = `77aa1a22c85e11474435b47d032ea6703f65502d`.  
**Baseline sources:** `pyproject.toml` blob `9fb721e699c75b7e652f0eb4960858a6366327ab`; existing `scripts/production/bge_kaggle_worker.py` blob `432f1a77d03f6a9c140ee7de417682d6c53ac849`; CLI consumer in RKB Comments PR #6 imports the worker's `load_encoder`.  
**Primary execution isolation:** use the remote GitHub branch/PR route from the exact upstream `main` SHA specified in the CURRENT EXECUTION ROUTE OVERRIDE. Do not use any local checkout, managed worktree, Source Handoff or temporary clone; preserve all existing dirty workspaces.

## Product result

A normal source-built wheel of the existing upstream RKB package contains both:
1. the existing `regional_knowledge` package (including `kaggle_protocol` and `kaggle_search`); and
2. the existing BGE worker as the top-level import `bge_kaggle_worker`, matching the current CLI import without copying or forking the worker.

This is a distribution correction for existing code. It does not create a new retrieval algorithm, BGE service, controller or protocol.

## Observed defect and evidence

- The exact primary PG Lab kernel is `zigomaro/rkb-pg-opencode-lab`, kernel ID `155273942`. The current same-run probe observes the latest Dataset at `/kaggle/input/datasets/zigomaro/rkb-pg-checkpoints`, with readable `base-manifest.json`; the Dataset is not missing.
- The same probe reports Python 3.13.18 and no imports for `psycopg`, `regional_knowledge` (including protocol/search), or `bge_kaggle_worker`; package installs=0, database mutations=0, Dataset mutations=0. No shared CLI query or passages/source IDs have yet been returned.
- Upstream `pyproject.toml` declares `psycopg[binary,pool]>=3.2,<4` in the existing project dependencies and configures Hatch wheel packages as only `["src/regional_knowledge"]`. The worker remains at `scripts/production/bge_kaggle_worker.py` and is therefore omitted from the standard wheel.
- The RKB Comments CLI already imports `regional_knowledge.kaggle_search.fused_search` and lazily imports `bge_kaggle_worker.load_encoder`. The CLI mock suite is 19/19 PASS, but mocks PostgreSQL/search/BGE and does not prove a Kaggle install.
- The old 252-file source-bundle/Notebook exporter is not an accepted route and must not be used. No new MCP layer, copied search engine, encoder endpoint or model-weight bundle is needed.

## Bounded implementation scope

Read and obey the Devserver simplicity skill before edits: https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md. Also use the Kaggle warm-debugging skill already read by the sponsor; keep BGE model execution Kaggle-only.

**Allowed write paths in the upstream repository:**
- `pyproject.toml`
- one focused test file, preferably `tests/test_kaggle_runtime_wheel.py` (reuse an existing packaging test file instead if the current main checkout has a direct suitable seam).

**Expected minimal implementation:**
- Use the existing Hatchling wheel build and a package-native inclusion rule (for example `force-include`) to expose the existing `scripts/production/bge_kaggle_worker.py` at wheel root as `bge_kaggle_worker.py`.
- Preserve the existing source file and its path. Do not move or duplicate its implementation.
- Preserve the current `regional_knowledge` package and existing dependency declarations; `psycopg` is already declared. Do not add a duplicate dependency or arbitrarily bump the project version.
- Any proposed change beyond the two allowed paths must be explained by a concrete build/test failure and kept to the minimum. The executor selects the correct Hatch syntax from the exact selected Hatchling/toolchain and verifies the built artifact; no guessed metadata-only test.

## Distinguishing regression and acceptance

Build the actual wheel from the selected source checkout and verify the built artifact, not only the TOML strings:
1. Wheel archive contains `regional_knowledge/kaggle_protocol.py`, `regional_knowledge/kaggle_search.py`, and exactly the top-level `bge_kaggle_worker.py` import path.
2. Install that wheel into an isolated temporary target/environment using the ordinary package mechanism, then verify imports of `regional_knowledge.kaggle_protocol`, `regional_knowledge.kaggle_search`, `bge_kaggle_worker`, and `psycopg` succeed in the environment with the package's declared runtime dependencies.
3. Importing the worker must not load BGE weights or instantiate a model; verify its existing lazy model boundary remains intact.
4. Run the new focused regression and the relevant existing package/search tests. Record exact commands, interpreter/build backend versions, exit codes, test counts, wheel filename/size/SHA256, and imported module paths.
5. The test must fail against the pre-change package wheel because the top-level worker module is absent, and pass against the changed wheel.

This task does not itself run or mutate Kaggle Notebook 155273942. Sponsor's following integration step uses the immutable tested source commit with the existing Kaggle runtime to establish actual imports, then the existing shared CLI and real Dataset-backed searches. Do not claim Dataset acceptance from a local wheel test.

## Safety and explicit non-goals

- Do not modify the RKB Comments CLI PR #6, its branch, adapter work, or any Main/FIOO worktree.
- Do not modify any Kaggle Notebook, push/run/cancel a kernel, publish or mutate a Dataset, or modify PostgreSQL contents.
- Do not download the Dataset blob or run PostgreSQL/BGE locally on DevCoveer.
- Do not download/cache/package BGE model weights; do not install/load torch or transformers locally for this packaging test. The worker must keep model loading lazy and Kaggle-only.
- Do not create a 252-file source bundle, `kernel_sources` dependency, alternate package manager, local virtualenv overlay, second encoder, MCP adapter, network service, controller, queue, retry or new runtime state.
- No credentials, provider inference, VK writes/comments/posts, ACL changes, PR merge or deployment.
- No owner approval is required for choosing a compatible package inclusion mechanism or retaining the existing package version; those are normal engineering decisions.

## Required execution protocol

Before edits, post `[CHANGE START]` to canonical Slack `C0C8RT9JB2P` / root `1798468236.395289`: sponsor PG Steward, task ID, exact upstream repository, exact remote branch/base SHA, concrete packaging defect, falsifiable hypothesis, exact allowed paths, and focused wheel regression. Confirm GitHub connector access before claiming.

After tests, post `[CHANGE RESULT]` with final branch/commit/HEAD, net diff lines, actual wheel path/name/bytes/SHA256, test commands/results, and any UNKNOWN. No source merge or deployment. Return task to sponsor for exact PR/CI readback.

## Acceptance

- Changed upstream wheel from exact source commit includes the existing worker in the correct import location and retains all current RKB Python package modules.
- Exact pre-change vs post-change wheel regression demonstrates the prior import gap is closed.
- Focused package build/import regression and relevant search/package tests pass.
- No model weights loaded; no PG/Dataset/Kaggle/VK or credential side effects.
- Sponsor verifies the exact remote commit and tested wheel bytes before RKB-PG-001 proceeds to primary Kaggle runtime integration.
