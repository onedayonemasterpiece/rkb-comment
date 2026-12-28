# OWNER SCOPE OVERRIDE — SUPERSEDED 2026-12-28

The owner has removed the 252-file source-code bundle exporter from the product requirements. The product consumes the latest PostgreSQL data downloaded from Kaggle Dataset directly; it does not need a PG-kernel output artifact or a Main `kernel_sources` mount. **Do not implement, retry, wait for or revive this exporter.** The canonical task index marks `RKB-PG-004` SUPERSEDED.

Historical delivery evidence is preserved: request `4a0f70d6-3f44-4c42-85b5-5c0d1db9f004`, job `18172ba9-6991-4d9d-ad45-a5e1eaf8ad8e`; last status lookup returned `Job not found`. That result leaves delivery UNKNOWN and does not prove that the task executor never received or acted on it. If needed, reconcile only to avoid conflicting writes; do not restart the task or use its reservation to block the Dataset-direct work.

Current owner scope: download the latest Dataset and query its PostgreSQL book data directly via one shared read-only RKB CLI; model callers are OpenCode, Gemini and Gemma through their provider/tool adapters. See active Slack root https://mira-projects.slack.com/archives/C0C8RT9JB2P/p1798468236395289 and first Handoff CURRENT OVERRIDE.

---

# RKB-PG-004 — Export the exact compact PG source bundle as Kaggle kernel output

- **Task ID:** `RKB-PG-004`
- **Problem Key:** `pg.output.saved-bundle-export`
- **Normalized statement:** The PG/OpenCode Lab Notebook validates and unpacks its embedded 252-member compact source payload only under a temporary `/tmp/rkb-pg-opencode-<candidate>` directory. It does not write the exact compact payload or source manifest to `/kaggle/working`, so Kaggle does not expose the package as a saved kernel output and Main cannot attach it through `kernel_sources`.
- **Status:** `DISPATCHED`
- **Type / priority:** `NOTEBOOK_CODE / P0`
- **Sponsor role:** PG Steward (current sponsor window `4c2a01d8-112f-4980-af87-7663134fc6e2`)
- **Parent / linked tasks:** `RKB-MAIN-002` (the output→`kernel_sources` investigation boundary); `RKB-PG-001` (the active Stage-C source-envelope/Stage0 candidate).
- **Related resolved task:** `RKB-PG-002` (`pg.stagec.package-closure`, NO_CHANGE) is not this problem. This task preserves the complete 252-file source contract and does not prune the package.

## Product result

Make the already verified compact source payload and its exact source manifest available in the PG kernel's normal saved outputs, with a small machine-readable receipt. This is the missing transport artifact that lets the Global Driver prove the exact PG output path/SHA and attach the package to Main through `kernel_sources`.

The result is the same existing payload and manifest, not a second archive format or a second source-discovery pipeline.

## Evidence and recognition clues

- Exact v18 candidate Notebook: `artifacts/pg-opencode-lab-stagec-latest-mounted-wheel-site-fix/rkb-pg-opencode-lab.ipynb`, 951,653 B, SHA256 `27e2375cc38a132d07e4a6a1f9709b9c097d4d552782849328381c804cb3cfd3`.
- The first bootstrap cell already has the integrity-verified compressed bytes in `payload` and canonical manifest bytes in `manifest_raw`; their pins are `PAYLOAD_SHA256` = `d60467a31715b66332ab373770767e46197859d79c8fba6750ff688bfb0bb1bc` (754,348 B) and `SOURCE_MANIFEST_SHA256` = `a2ddc32e2966483f9ff07315da4f25449fba44266181a34f3eacc0710e6bf745` (252 source files / 4,106,301 source bytes).
- Current bootstrap writes verified source members under `RKB_SOURCE_ROOT = Path("/tmp") / ("rkb-pg-opencode-" + TARGET_CANDIDATE_LABEL)`; the generated Notebook contains no `/kaggle/working/` reference. The exact observed source lines are Notebook line 107 onward; the existing builder/packer are `artifacts/build_pg_lab_stagec_notebook.py` and `artifacts/pack_pg_lab_stagec_compact.py`.
- Exact v17 output readback had no compact source payload or source manifest. Main's current metadata has `kernel_sources=[]` and its five outputs contain only monitor artifacts.
- The canonical `RKB-MAIN-002` packet explicitly requires proving the PG output-bundle export and Main `kernel_sources` mount, then registering separate PG-export and Main Notebook children after the boundary is demonstrated.
- GitHub default-branch `docs/operations/tasks/` listing and `IMPLEMENTATION_TASKS.md` were searched: no existing PG-export packet/row. The only related completed review is the distinct package-closure NO_CHANGE (`RKB-PG-002`).

## Person-level defect

PG Steward and Main Global Driver need the exact PG source package after each accepted PG run. At present, the Notebook unpacks it into a temporary directory, but the Kaggle output collector only persists normal kernel outputs; therefore Main has no provider output artifact to mount. This is a concrete, repeated product transport gap, not a hypothetical hardening concern.

## Existing mechanism and smallest change

Reuse the existing bootstrap's verified values. After the payload hash/decompression, manifest hash, and member checks have succeeded, write those same bytes to normal kernel outputs:

- `/kaggle/working/rkb-stagec-compact-payload.tar.xz` ← existing `payload`
- `/kaggle/working/rkb-stagec-source-manifest.json` ← existing `manifest_raw`
- `/kaggle/working/rkb-stagec-output-export.json` ← a small receipt containing the candidate label, both relative output paths, byte counts, existing SHA256 values, and the 252-file count.

Do not re-compress, re-discover sources, rebuild a second manifest, or add another integrity pipeline. The payload already contains `__rkb__/source-manifest.json` and `__rkb__/runtime-cells.json`; the standalone manifest is a direct copy of the already verified `manifest_raw` for convenient Main-side verification. Keep the existing `/tmp` extraction root and Stage0 site-binding correction unchanged.

## Required executor capabilities

- Read canonical GitHub `main` task index, this packet and linked docs via `mcp__GitHub__fetch_file`; update only the task-specific builder/verifier/candidate through the assigned DevCoveer worktree.
- Read the complete canonical Slack thread via `mcp__Slack__slack_read_thread` (all cursors) and post task claim/change/result messages via `mcp__Slack__slack_send_message`.
- Use DevCoveer `project_probe` for exact worktree/file state and `project_action` for scoped text edits and `python_script`/`python_module` build/test execution.
- Use `chatgpt_report` for this one-shot job's started/progress/done lifecycle. No Kaggle CLI/provider access is required or permitted for this implementation task.

## Exact implementation scope

- **Project/worktree:** `mira-rkb-local-binding-20261206`, `/home/dev/projects/mira-rkb-local-binding-20261206`.
- **Branch / base:** `chatgpt/rkb-pg-opencode-stage-c-20261227`, HEAD `8b8da6965f7f957b0dec6369b99e2e325287499b`, tracked workspace digest `0a4c9f6780db9e38cd6ec9fcf5b22bb020429ff70d14feceffa21d2d242f61ad`.
- **Baseline builder:** `artifacts/build_pg_lab_stagec_notebook.py`, SHA256 `9bd632b44a661f5ed835e0993b4616c3560d69d66884ce16c8eed6bca1ffa522`.
- **Baseline verifier:** `artifacts/verify_pg_lab_stagec_compact.py`, SHA256 `c7418878aa216fc6f027cb32460ad5ffdb773a56141a534f22d3c9f472a0d904`.
- **Baseline candidate:** `latest-mounted-wheel-site-fix` (v18); preserve its installed-distribution `STAGE0_SITE` fix.
- **Write scope:** the existing builder, the existing compact verifier, and one new candidate directory `artifacts/pg-opencode-lab-stagec-latest-mounted-source-export/`. One writer for each file. The executor must not modify the existing launch-intent, shared `src/regional_knowledge` modules, CLI, CLI tests, Main worktree, PG kernel/provider, or Dataset.
- Preserve all dirty and untracked paths. No reset, stash, clean, branch/worktree switch, commit, PR, merge or deploy.

## Distinguishing regression and acceptance

1. Add one focused verifier regression that fails on the current v18 Notebook because it has no saved-output export, and passes only when the generated bootstrap writes the existing `payload` and `manifest_raw` to the exact `/kaggle/working` paths and emits the corresponding receipt with the existing hashes/byte counts.
2. Run `python -m py_compile artifacts/build_pg_lab_stagec_notebook.py artifacts/verify_pg_lab_stagec_compact.py`.
3. Rebuild the single candidate directory and run `python artifacts/verify_pg_lab_stagec_compact.py`; verify the exact serialized Notebook SHA/size and all 252 source hashes.
4. Run the existing Stage-C suite `python artifacts/run_pg_stagec_suites.py` (baseline 105/105 PASS). Preserve the Stage0 distribution-derived site binding and all current zero-cost, web-deny, read-only and no-write constraints.
5. The sponsor owns provider integration after exact PG v18 is terminal: push the tested changed candidate once through the authenticated `zigomaro` route, read back that exact receipt-assigned run, and verify `kernels files` lists all three output artifacts. Download the exact same-run payload/manifest/receipt and confirm their paths, sizes and SHA256 values. Only then hand the proven output path/SHA to Global Driver for a separate Main `kernel_sources` mount/hash test. Do not claim Main integration from local build tests.

## Simplicity and safety limits

Read and obey [Devserver simplicity](https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md) before changes. Three required plan facts: **who notices/how often:** PG Steward and Main Global Driver need this saved artifact on each PG kernel run; **observed failure:** v17 outputs omit the source package and v18's exact Notebook only writes it under `/tmp`; **root:** the existing bootstrap's output path is a temporary directory and never writes its already-verified payload/manifest to Kaggle's saved-output directory.

Line budget: at most 12 production lines and 12 verifier lines. If the correct minimal change does not fit, report the exact deficit before exceeding it. Add no new state/mode/flag/retry/polling loop/timer/gate/cache/queue/limit/recovery path, no second hash/discovery pipeline, and no new dependency. No CLI upgrade or numeric `current_version_number` gate.

The executor must include the Devserver simplicity §6 table (one row per added element), net production/test line counts, what was deliberately not added, the distinguishing test, exact Notebook/source pins and worktree state in its result. Do not push/cancel a Kaggle operation. Exact PG v18 is already accepted and QUEUED; observe only that run while preparing this candidate. No production PG writes, Dataset mutations, VK API writes, paid inference, credential/ACL changes, Main changes, merge or deploy.

## Dispatch record

- **request_id:** `4a0f70d6-3f44-4c42-85b5-5c0d1db9f004`
- **Launcher job_id:** `18172ba9-6991-4d9d-ad45-a5e1eaf8ad8e`
- **Delivery:** `queued`; **execution:** `not_started`
- **Device:** `Фрегат`; **chat_id/chat_url:** not yet exposed.
- Reconcile this exact job only. Do not duplicate the request. The task remains DISPATCHED until delivery is sent, the model starts, and the executor posts `[TASK CLAIM RKB-PG-004]` in the canonical Slack thread.

## Dispatch and accountability

This is a new implementation task. The creator must launch exactly one task-specific `chatgpt_start` in the same window after this packet and a READY row are on canonical `main`. Use an idempotent `request_id`; record the Launcher `job_id`, delivery state and `chat_id`/`chat_url` where available. The executor must post `[TASK CLAIM RKB-PG-004]` in the canonical Slack thread after model start before the task is marked `IN_PROGRESS`. The PG Steward sponsor remains accountable for integration, runtime output proof and close-out; a task claim is not a role claim. The executor owns only the three paths listed above. The task is not DONE until the exact provider output artifacts are read back and their hashes verified.

Canonical Slack thread: `C0C8RT9JB2P`, root `1798199123.337329`. Current evidence: output-boundary finding `1798410219.271649`; PG v18 push/readback and Stage0 fix `1798409987.886089`.
