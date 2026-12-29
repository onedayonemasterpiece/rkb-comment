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
**Primary worktree:** create a fresh isolated executor worktree from the then-current `origin/main`; do not adopt, modify, clean, switch or reuse `/home/dev/projects/regional-knowledge-base` (dirty main), `/home/dev/projects/mira-rkb-local-binding-20261206` (dirty historical PG branch), or the older clean `rkb-search-serving-restoration-wt` checkout. Record exact base HEAD and worktree digest before edits.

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

Before edits, post `[CHANGE START]` to canonical Slack `C0C8RT9JB2P` / root `1798468236.395289`: sponsor PG Steward, task ID, exact upstream repository and fresh isolated worktree/base SHA, concrete packaging defect, falsifiable hypothesis, exact allowed paths, and focused regression.

After tests, post `[CHANGE RESULT]` with final branch/commit/HEAD, net diff lines, actual wheel path/name/bytes/SHA256, test commands/results, and any UNKNOWN. No source merge or deployment. Return task to sponsor for exact readback.

## Acceptance

- Changed upstream wheel from exact source commit includes the existing worker in the correct import location and retains all current RKB Python package modules.
- Exact pre-change vs post-change wheel regression demonstrates the prior import gap is closed.
- Focused package build/import regression and relevant search/package tests pass.
- No model weights loaded; no PG/Dataset/Kaggle/VK or credential side effects.
- Sponsor verifies the exact remote commit and tested wheel bytes before RKB-PG-001 proceeds to primary Kaggle runtime integration.
