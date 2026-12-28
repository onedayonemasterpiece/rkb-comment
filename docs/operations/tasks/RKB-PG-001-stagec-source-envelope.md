# RKB-PG-001 — Make the Stage-C PG Lab candidate fit the existing 1 MB envelope and prove local retrieval

## Current sponsor/provider state — 2026-12-27T22:02Z (latest)

The exact retry8 `/16` push is terminal `KernelWorkerStatus.ERROR`. Its official same-run log failed before PostgreSQL/OpenCode: `ModuleNotFoundError: No module named 'regional_knowledge.kaggle_environment'` at `kaggle_stage0.py:518`. The 252-file source bundle contained this module, but the separate early v12 Notebook embedded `MODULE_SOURCES`/`MODULE_EXPECTED` map omitted it. No PG start, `pg_verifybackup`, model tool call, SQL or passage/source IDs occurred on v16.

**Small correction delivered:** existing `artifacts/build_pg_lab_stagec_notebook.py` injects the exact pinned `src/regional_knowledge/kaggle_environment.py` source text and SHA into the existing embedded package before its existing write loop. The verifier proves exact bytes/SHA are present before the write loop and imports both `regional_knowledge.kaggle_stage0` and `.kaggle_environment` in an isolated temporary package, with no network or PG side effects. No new loader/state/recovery mechanism added.

**Current candidate:** `artifacts/pg-opencode-lab-stagec-latest-mounted-runtime-import-fix/`; Notebook 951,736 B / SHA256 `b5156f9ab8011c15f193ff4ab8bea688c70af470647eeeed6a754c9667d0cd1a`; compact payload 754,408 B / SHA256 `6551eb954cb2e1ba46b0727bb273196ec7e90c78d8375b73d6a4815c2c595ace`; 252 sources / manifest SHA `a2ddc32e2966483f9ff07315da4f25449fba44266181a34f3eacc0710e6bf745`; exact environment module SHA `6b1fcc8f9e5ac323fb3351c6c245f6142122ca1932eaea582fb62c5b24c031c3`. Builder SHA `90a2c724e5e214890fc26f4c19d0cbec5562cd5ae0528e9300eb14a5642626ca`; verifier SHA `8532edafff2c9cc7ef5833ae91ca31d13ddbafff7cd7c8d5b30063de1671ad37`; build `op_3d6f135e18db10795882d54f` PASS, py_compile `op_012b424ffd816e1452ac00ae` PASS, compact verifier `op_87c56ada72de36184b220834` PASS, Stage-C suite `op_e4683114343bdf32db1cf2f3` 105/105 PASS.

**Provider dispatch:** one first attempt used the wrong project cwd and failed locally with `Invalid folder`, provider not reached. The corrected official authenticated `zigomaro` CLI used project `mira-rkb-local-binding-20261206`, exact command `kernels push -p artifacts/pg-opencode-lab-stagec-latest-mounted-runtime-import-fix`, exit 0, ordinary receipt “Kernel version 17 successfully pushed.” Immediate exact `kernels status zigomaro/rkb-pg-opencode-lab/17`, exit 0, readback `KernelWorkerStatus.QUEUED`. Exact operation ID is not exposed by wrapper; no numeric current-version gate was used. Existing launch-intent SHA `428656fbabeedbb110badd8c6e052e23274e8118568a60b6ee38ea3c0ff72594`.

**Immediate next action:** observe the SAME PG v17 run to terminal; read its exact logs/output/checkpoint. Then verify Stage0/PG17/pgvector/`pg_verifybackup`/read-only SQL and actual model-originated OpenCode local `rkb_search` → local CLI → real SQL → actual passage/source IDs/provenance. Do not duplicate/cancel v17. Main P0 remains independent and older; Main has no PG source output/mount yet. Task remains `IN_PROGRESS`, parent P1 open; no actual same-run retrieval is claimed.

## Current sponsor/provider state — 2026-12-27T20:20Z

**Retry6 / provider version 14:** official authenticated DevCoveer CLI push `kernels push -p artifacts/pg-opencode-lab-stagec-v15-v1190-compact-retry6` returned exit 0 and `Kernel version 14 successfully pushed`; immediate exact slug readback for `zigomaro/rkb-pg-opencode-lab` / kernel `155273942` returned `KernelWorkerStatus.QUEUED`. The current repeated status read is still QUEUED. No duplicate push/run/cancel. Version 14 contains the Stage0 root-bootstrap correction but retains baked v1190 / sequence 70039, so it is only a distinguishing Stage0 experiment and is not acceptable as the latest-mounted final candidate. Observe this same provider execution to terminal and retrieve its exact log/output/checkpoint.

**Retry7 / current local changed candidate (not yet pushed):** built from the same existing v12 mounted-root discovery and manifest/control/archive path, with secure Stage0 root bootstrap and derived latest-mounted identity. Exact pins:
- Builder `artifacts/build_pg_lab_stagec_notebook.py` SHA256 `1a0131a4f7d7d2409002a241d7ecf135cac9f9e06da17f8752e74edbe4ab1b57`; verifier `artifacts/verify_pg_lab_stagec_compact.py` SHA256 `4e0ae520d004e9738578791d86d4309afdfdca3f76413acbab6f64de290db41c`.
- Notebook 950,825 B SHA256 `d22d84ccaf0246aaac4a58fc9a6304b2d2e71e3ad9b76454ddf1e2168e69bc68`; compact payload 753,724 B SHA256 `a89dd309c1a61459b893e22bc2b0ec298614b805f7735cea041d0641d17d56a9`; source-pins SHA256 `1cdb4ae052135315b9a01b437b62eb2cfc561263ef44ddf87151db075ced8d77`; build receipt SHA256 `312f55a09a623c066e0467e3d9ee5002e9ccd01d4f913b2e59bbbe4e646c7dc3`.
- Candidate has 252 source entries / 4,106,301 bytes, all hashes verified; includes PG-003 CLI SHA `d3e4aacaa5d6193084ce6c072619ff0581332a77ffbaf79a1056ea032f482f07`. No baked Dataset version, generation, sequence, manifest/control/archive hash or archive-size literal in runtime. Runtime derives snapshot identity from mounted manifest, linked source-control and the actual archive hash/size; emits `dataset_version=null`, truthful timestamp or `UNKNOWN`, and coverage. The same snapshot file is passed to the existing CLI through `RKB_PG_SNAPSHOT_INFO`.
- Distinguishing verifier operation `op_ffc40a2b598539664ae81913`: PASS, 252 source hashes; 950,825 B under 1,000,000 B; root-bootstrap ordering, single archive hash pass and member tamper regression pass; two different mounted fixtures derive different identity/coverage/archive values; manifest↔control and archive SHA/size mismatches fail before PG. Relevant Stage-C suite operation `op_93adbee9f44d3b6aa1e7d340`: exit 0, 105 passed. Sponsor also independently reran the Stage-C suite as `op_76dda3483410afd0f6607e9b`: exit 0, 105 passed in 10.91s.
- Retry7 has NOT been pushed because the same target kernel remains QUEUED on version 14. Do not duplicate the active run. After v14 becomes terminal, retrieve its exact outputs; then push retry7 through the existing authenticated `zigomaro` CLI route in that same goal window if the target is terminal and all current source pins remain valid. No numeric version lookup/gate is required; record any version only if ordinary push output provides it.
- PG-003 supporting task is now DONE after sponsor review: CLI absent/null version accepted, positive int validated, existing same-transaction guard preserved; focused CLI 25/25 PASS and Stage-C 105/105 PASS. Packet and registry on main record its exact closure. This does not imply actual runtime retrieval.

**Current role separation:** PG Steward remains this persistent-goal window `a5ed63b8-c5de-4f57-83d7-d870b174b6e7`. Global Driver/Main P0 has been taken by independent window `d616bf31-a06c-4300-bdd1-4cd39b5d9872`; FIOO and FQO are separately held by `b136126e-6529-4f72-a595-88be8aa9e5b8`. Do not take those roles or touch Main kernel `154177798` while those holders are live. Main provider was last confirmed COMPLETE; its eight v37 `new_pending` IDs still need a later real changed increment, not a no-op v38.

**Next PG action:** same kernel `155273942` status/output/log readback, no duplicate; then push the verified retry7 candidate on terminal. End-to-end acceptance still requires same-run OpenCode model tool call → local custom tool → local RKB CLI → real read-only PostgreSQL/pgvector SQL → actual passage/source IDs and provenance → evidence-backed candidate decision. Parent P1 remains IN_PROGRESS.


## Current sponsor-owned Notebook corrections — 2026-12-27 (supersedes the stale QUEUED next-action above)

**Provider result:** retry5 Notebook SHA `d21eb60a5139257f6010ecc276ddf2fcf18e57791b79ee17ae5bde496d37f985` was accepted as provider version 13, but its exact run subsequently reached terminal **ERROR**. The same-run output reached Dataset manifest/control and archive verification, extracted 1,766 files / 8,896,927,291 bytes, then failed in the first Notebook cell with `Stage0Error: stage0_preparation_failed`. There is no `stage0_download_failed` event or Stage0 install receipt; runtime inventory says PostgreSQL 17 tools/packages are absent and `install_or_update_performed=false`. Do not describe v13 as still QUEUED/RUNNING or as Stage-C accepted.

**Current observed failures / owner requirement:**

1. The generated Stage0 cell passes `/kaggle/temp/rkb-artifacts` to `prepare_stage0()`, but the existing Stage0 implementation requires that path to exist and be securely traversable before it downloads wheels. The builder did not prepare the directory. Reuse the already-existing secure ancestor/bootstrap logic in `kaggle_target_launch.py` before `prepare_stage0()` (create the required path with the existing ownership/mode/traversability checks); do not introduce a second bootstrap or new recovery path.
2. Owner correction Slack `1798400652.107519` requires every run to consume the latest published Dataset attached by stable slug `zigomaro/rkb-pg-checkpoints`. Remove baked Dataset version 1190, generation, sequence 70039, manifest/control/archive hashes and archive byte expectations from generated runtime, Stage-C snapshot information, build receipt and verifier. Reuse the existing v12 mounted-root discovery, canonical manifest/control reads, source-control linkage, manifest-selected archive path and actual archive SHA pass. Compare the mounted manifest to its own source-control metadata and the actual archive to the manifest; derive `SNAPSHOT_INFO` and receipts from those values. Do not add a second discovery/hash pipeline or a numeric Dataset-version lookup.
3. The supporting-code consumer gap is separately assigned to `RKB-PG-003`: `read_snapshot()` must accept absent/null `dataset_version` while validating it when naturally supplied. Do not edit the CLI or its test file from this P1 Notebook write scope; preserve the sponsor-owned same-transaction `snapshot_guard` already present there.

**Current sponsor and workspace:** PG Steward remains sponsor, current window `a5ed63b8-c5de-4f57-83d7-d870b174b6e7`; Notebook correction [CHANGE START] is canonical Slack `1798401862.777929`. Continue in project `mira-rkb-local-binding-20261206`, `/home/dev/projects/mira-rkb-local-binding-20261206`, branch `chatgpt/rkb-pg-opencode-stage-c-20261227`, entry HEAD `8b8da6965f7f957b0dec6369b99e2e325287499b`, tracked digest `6392cc055c8475040dd224f3c23c907b2813e147cde9a18006e475493c98a0c5`. The current sponsor-owned Notebook write scope is the existing builder/verifier and one new candidate output directory; keep the two CLI paths assigned to P3. Preserve all existing dirty/untracked content and retry1–retry5.

**Distinguishing acceptance:** (a) two self-consistent mounted fixtures with different generation, sequence, coverage, blob key, archive size and SHA both pass and produce their own derived `SNAPSHOT_INFO`/receipt; (b) manifest↔control or actual archive size/SHA mismatch fails before PostgreSQL startup; (c) verifier proves the secure Stage0 root bootstrap precedes `prepare_stage0()`; (d) 252-file source round-trip, exact fully serialized Notebook size <=1,000,000 bytes, focused tests and relevant Stage-C suite pass. Keep the existing read-only RKB search/snapshot guard, zero-cost admission, web restrictions and all write prohibitions unchanged.

**Next action:** finish the smallest builder/verifier change and distinguishing regressions in the same worktree. Only after the corrected source-pinned candidate passes the existing verifier/suites and the prior v13 run is terminal may the PG Steward make one changed-version official push and observe that exact run. Then verify same-run OpenCode local custom tool → local RKB CLI → real read-only SQL → actual passage/source IDs/provenance. Task remains IN_PROGRESS; no provider/Dataset/PG/VK mutation is performed by this packet update.

---

## Historical delivery disposition — 2026-12-27T19:50Z

**Current status:** IN_PROGRESS, P0. The stale package-writer/numeric-version gate was superseded by the owner's explicit corrections in canonical Slack ts 1798399556.139989 and 1798400006.758569. The authorized action is to use the already authenticated official DevCoveer/Kaggle CLI; current_version_number is not a prerequisite, and no CLI/package upgrade is required for metadata.

**Current holder:** persistent-goal Launcher window/job a5ed63b8-c5de-4f57-83d7-d870b174b6e7, request goal-rkb-comments-comments-284 (sent; model progress; no chat URL exposed). PG Steward role + task claim at Slack ts 1798400684.056689; latest substantive PG heartbeat 1798401029.107499. Sponsor remains PG Steward.

**Accepted changed-version push:** official DevCoveer Kaggle CLI, profile/account zigomaro, command `kernels push -p artifacts/pg-opencode-lab-stagec-v15-v1190-compact-retry5`, exit 0; ordinary provider output: “Kernel version 13 successfully pushed.” Immediate official `kernels status zigomaro/rkb-pg-opencode-lab` readback exit 0: `KernelWorkerStatus.QUEUED`. This is the exact retry5 artifact; do not duplicate the push. The CLI wrapper exposed no separate operation_id/request_id; do not invent one.

**Exact candidate pins:** Notebook 949,678 B / SHA256 `d21eb60a5139257f6010ecc276ddf2fcf18e57791b79ee17ae5bde496d37f985`; compact payload 752,816 B / SHA256 `4cad13c8ec815bae0b15f4f0499cec3633642b893a45fb28987577e4d6f908a9`; source-pins SHA256 `45549f28f3947cb5a5cb27ac2f591ff239c97ef8c7554ac762e967281a941a05`; build receipt SHA256 `76a56018d51fa3dad8691b10eaaf676153a75e0fee73ee20cac689e7c196d7af`; metadata SHA256 `13ebbd8ef9cf01ca224e82702d5e1d14a71c1d1451b1fc89e6a4fc48162f0232`. Input Dataset `zigomaro/rkb-pg-checkpoints@1190`, generation `rkb-v4-587309a3-a972-4084-89c3-f0f7ef54fe50`, sequence 70039, manifest SHA256 `acc012dcbec9549e4495b6240622b3ed7a5d5e73c4117d5cec958bb8d3b74152`. The 252-member source archive/hash/round-trip verifier PASS; Notebook <=1,000,000 B; focused CLI suite 18/18 and Stage-C suite 98/98 PASS.

**Primary worktree continuity:** project `mira-rkb-local-binding-20261206`, path `/home/dev/projects/mira-rkb-local-binding-20261206`, branch `chatgpt/rkb-pg-opencode-stage-c-20261227`, HEAD `8b8da6965f7f957b0dec6369b99e2e325287499b`, tracked digest `6392cc055c8475040dd224f3c23c907b2813e147cde9a18006e475493c98a0c5`. Staged=[]; dirty tracked files remain the CLI, pre-existing kaggle_bootstrap.py and CLI tests; 125 untracked files preserved. No reset, stash, clean, switch or source edit by this window.

**Immediate next action:** observe the same kernel 155273942 / version 13 to terminal; retrieve exact output bundle and checkpoint; prove the actual same-run OpenCode model tool call → local custom tool → local RKB CLI → real read-only PostgreSQL/pgvector SQL → actual passage/source IDs and provenance, then make the evidence-backed candidate decision. QUEUED is delivery acceptance, not task completion; do not mark DONE until the complete Stage-C result is verified.

**Main remains independent:** Main kernel 154177798 has a separate overdue hourly P0; see the first CURRENT OVERRIDE and latest Worklog for v37's eight persisted new_pending IDs and the next non-no-op increment. PG progress does not reset Main's clock.


## Required product outcome

Get a source-envelope-compliant changed PG Lab Notebook accepted by Kaggle, then complete a real Stage-C OpenCode → local RKB CLI/custom tool → PostgreSQL/pgvector → passage/source-ID run. A provider 400, source test pass or Stage-B restore alone is not completion.

## Historical source-envelope failures before retry5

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

## Intermediate compact archive experiments before retry5 (historical)

A new exact probe advanced beyond the previous Base85-only failure:
- Solid-LZMA + Base85 projection: 1,170,006 bytes; still over the 1,000,000-byte cap.
- Compact TAR.XZ + Base85 candidate projection: 943,152 bytes; **MEASURED_ONLY**, not a verified runnable package.
- The compact archive currently contains `rkb-stagec-notebook-runtime.py`, but that runtime member is absent from the expected source manifest. The probe recomputes source hashes from the live worktree rather than comparing them to the receipt-pinned source hashes, and it does not execute a full decode/hash round-trip. Therefore a sub-1MB projection is not yet a compliant candidate and must not be pushed.
- Latest exact task-owner evidence: Slack ts `1798391452.008129`; PG takeover job `c6064d8b-1522-4d80-a7cd-8ae3d3d86fd9`.

**Immediate next action:** repair only the existing archive-member/manifest accounting and receipt-SHA comparison in the current builder; add a focused lossless 252-file archive decode/hash round-trip plus exact fully serialized Notebook-size regression. Preserve all exact receipt pins. Rebuild only after this check is green. The real Notebook must remain <=1,000,000 bytes, and then the existing candidate verifier + relevant suites must pass before one guarded official Kaggle push.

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


---

## Current sponsor update — 2026-12-27T22:17Z — v18 QUEUED after Stage0 site-binding fix

**Current owner:** PG Steward sponsor, Launcher window/job `4c2a01d8-112f-4980-af87-7663134fc6e2`; canonical Slack [CHANGE START] `1798409478.973909`, [CHANGE RESULT] `1798409987.886089`. Task remains IN_PROGRESS; same Problem Key and existing worktree. No task registry lifecycle transition.

**Exact v17 failure:** official `kernels status zigomaro/rkb-pg-opencode-lab/17` = `KernelWorkerStatus.ERROR`. Same-run log SHA256 `8ee79ceac3319ff960627686caa13b16e1b80240831e471f83064dced8ae8d90`, 13,744 B. Dataset control/manifest/archive checks and 1,766-member extraction passed; Stage0 downloaded and installed 50 wheel packages and verified all versions. The first Stage-C cell failed with `stagec_isolated_wheel_site_missing`. No PostgreSQL start, `pg_verifybackup`, SQL, model tool call or passage/source IDs occurred.

**Root cause:** candidate Stage0 root is `/kaggle/working`, but existing `kaggle_stage0._install()` creates `.rkb-site` only for `/kaggle/temp/rkb-artifacts`; on `/kaggle/working` it installs into system site. The builder's hard-coded `/kaggle/working/.rkb-site` assertion contradicted the existing installer behavior.

**Minimal correction:** existing builder now sets `STAGE0_SITE = Path(importlib.metadata.distribution(next(iter(wheel_packages))).locate_file("")).resolve()`, retaining the existing directory/`sys.path` check. Existing compact verifier rejects the old hard-coded path and requires the installed-distribution location. No shared `kaggle_stage0.py` change, new state/mode/retry/gate, package install or alternate runtime path.

**Exact candidate pins:** `artifacts/pg-opencode-lab-stagec-latest-mounted-wheel-site-fix/`; Notebook 951,653 B / SHA256 `27e2375cc38a132d07e4a6a1f9709b9c097d4d552782849328381c804cb3cfd3`; compact payload 754,348 B / SHA256 `d60467a31715b66332ab373770767e46197859d79c8fba6750ff688bfb0bb1bc`; metadata SHA256 `13ebbd8ef9cf01ca224e82702e5d1d14a71c1d1451b1fc89e6a4fc48162f0232`; source manifest 252/252 / SHA256 `a2ddc32e2966483f9ff07315da4f25449fba44266181a34f3eacc0710e6bf745`. Builder SHA `9bd632b44a661f5ed835e0993b4616c3560d69d66884ce16c8eed6bca1ffa522`; verifier SHA `c7418878aa216fc6f027cb32460ad5ffdb773a56141a534f22d3c9f472a0d904`. py_compile `op_e6aacd6934c60dce0b55fd0c` PASS; compact verifier `op_f887c0407a74f35c10709722` PASS with 48,347 B headroom; Stage-C suite `op_aff6a2d3d10e850f07e20809` 105/105 PASS (16.94s).

**Official provider receipt:** authenticated `zigomaro` CLI 2.2.6, project `mira-rkb-local-binding-20261206`: push exit 0, ordinary output “Kernel version 18 successfully pushed.” Immediate exact `kernels status zigomaro/rkb-pg-opencode-lab/18` exit 0 = `KernelWorkerStatus.QUEUED`. Exact operation ID is not exposed. Launch-intent SHA256 `2e36d238c98462afa18b711bff7c747793026648c03c5121888fa0b8f5c142af`.

**Next acceptance:** observe the same exact /18 to terminal; retrieve same-run logs, outputs and checkpoint; prove the actual model-originated OpenCode local custom-tool call → local RKB CLI → real read-only PostgreSQL/pgvector SQL → passage/source IDs and provenance. QUEUED is not Stage-C acceptance. Keep the existing selected snapshot/read-only consumer contract and all write restrictions. Safety remains VK writes=0, paid inference=0, production PG writes=0, Dataset mutations=0, credentials/ACL=0, merge/deploy=0.

## 2026-12-27T23:05Z — exact v18 Stage-B evidence and repeated snapshot-prefix mismatch

The exact PG Lab /18 run is provider COMPLETE, but Stage-C acceptance remains FAILED / NOT REACHED. This section supersedes any stale claim that /18 is still queued/running; it does not close the parent task.

**Same-run Stage-B evidence**
- Mounted stable Dataset: `zigomaro/rkb-pg-checkpoints`.
- Database generation: `rkb-v4-587309a3-a972-4084-89c3-f0f7ef54fe50`.
- Manifest SHA256: `b0df0bac8a0661602450853550841c51f14bbe09a1dd7a0f217b9151aee49a12`.
- Source-control SHA256: `0cef7944455548ff0c093d7603d3d36076e065704ae4a24b8fd94ad70817b29d`.
- Manifest/control base_sequence: `70086`.
- Physical archive: 8,903,096,320 bytes / SHA256 `abfa72e844ef3abb90430163b86c3c0a26bdbb2b71b3861e3cda5377dfbe33a7`.
- `pg_verifybackup` passed. Stage-B receipt SHA256 `ba7966c22613e07e023201f4192a05d786e4649dcc6ad65b4d9512ca076fe5bf`: complete; `journal_replay=false`; production PG writes=0; read-only SQL ready.
- Critical counterexample: read-only SQL receipt SHA256 `ecabca55e746fc7ff10cf54dc59881b946c959f738dbab5ca0bbc1834af451c6` reports `rkb_reader` / database `rkb` / `transaction_read_only=on`, same generation, PG17.11 / pgvector0.8.4 / schema49, but actual `rkb_v4.recovery_state.applied_seq=70104`, 18 greater than pinned base_sequence 70086. Thus Stage B proves bootstrap/startup and role access only; the physical DB image is not the selected immutable prefix and is NOT acceptable to the CLI.
- Existing CLI SHA `d3e4aacaa5d6193084ce6c072619ff0581332a77ffbaf79a1056ea032f482f07` requires exact `applied_seq == snapshot.base_sequence` at startup and the same-transaction snapshot guard. Preserve strict fail-closed `postgres_snapshot_mismatch`; do not accept the higher cursor or weaken the guard.

**Known source root / no duplicate CLI task**
- Root Worklog already records the same physical capture defect on 2026-12-27 18:42–18:47Z: old Stage-B v12 snapshot 66843 vs actual 66850; exact equality was added to the CLI and the later same-transaction guard. The existing `fused_search` APIs do not expose a per-revision sequence cutoff, so post-base sequence content cannot be relabelled in-snapshot.
- Source `src/regional_knowledge/kaggle_pg_snapshot_native.py`, SHA256 `012f93e1a4b1ead0f0ad31f2353414f869af1c44b8af8d28282067e3eaa79856`: `NativeSnapshotFactory.capture()` reads expected_sequence under prefix guard, releases it before `pg_basebackup`, allows post-backup `applied_seq >= expected_sequence`, then stores the pre-backup expected_sequence in manifest. A physical archive can include concurrent committed APPLIED operations beyond the source-control prefix. This /18 result repeats that known root cause. Fix the existing capture/manifest contract under this PG task; do not make a second CLI Problem Key or relax reader acceptance.
- A separate Stage-C failure happened even earlier: `stage_c_opencode_search_failed.json` SHA256 `f4c6f0b4ea91d72a4df8ea7f640d4161b99d2a3e08763cc631f8db601d2e9113` reports `FileExistsError` on already-existing `.opencode/plugins/rkb-search`, `tool_invocation_count=0`. No model-originated tool invocation, CLI query, SQL search or passage/source result occurred. The current builder/plugin-parent mkdir lies in this task's scope; apply only the smallest correction proven by this exact error and retain the pinned 252-member source package.
- Current read-only acceptance state: Stage B COMPLETE; snapshot exactness FAIL; Stage C NOT REACHED; actual passage/source IDs UNKNOWN. Preserve these as separate states, never compress into COMPLETE.

The recurring window `793d7e80-d9f7-4ed5-8c0e-9967f7e90101` performed only source/read-only receipt inspection; no PG source, test, Notebook, Dataset, provider or production DB mutation occurred. PG-004 remains separately DISPATCHED under request `4a0f70d6-3f44-4c42-85b5-5c0d1db9f004` / Launcher job `18172ba9-6991-4d9d-ad45-a5e1eaf8ad8e`; latest status lookup "Job not found" leaves delivery UNKNOWN and must not be duplicated.


## Window evidence — 2026-12-27T23:43:00Z (current PG Steward sponsor)

- Verified repeat of the v18 physical snapshot mismatch: manifest/control `base_sequence=70086`, restored PG `recovery_state.applied_seq=70104`. The consumer's exact generation/sequence check remains correct. Root cause is in the producer's `NativeSnapshotFactory.capture()`: it released the accepted-prefix read transaction before `pg_basebackup` and wrote the pre-backup sequence after later APPLIED commits could already be present.
- Local minimal repair reuses the already-established `recovery_state WHERE singleton FOR UPDATE` row lock used by APPLIED writers. Producer rechecks exact `applied_seq == expected_sequence`, computes the existing prefix hash under that lock, and holds it only through `pg_basebackup`. The obsolete earlier unlocked prefix read is removed. No added state/flag/retry/queue/controller and no relaxation of the read guard.
- Distinguishing regression: concurrent simulated APPLIED writer advanced during backup on old code (both upload-mode cases RED); same test passed both cases after the fix. Follow-up `pytest tests/test_snapshot_capture_scratch.py tests/test_pg_snapshot_controller.py -q`: 10 passed, exit 0. Job `job_3a1e1ab1dcaed1109d205b70`, operation `op_3eb41324bd92dbcdb60cb298`.
- Final producer SHA256 `760c93f23275d869a4e9a7f64a514e314eeaf98864294c8fd930c8a0a8dc7eb3`; test SHA256 `6063882965c97012adbee405912318099464206eefd39eb2bdf40a25f41f6d71`. Existing PG worktree `/home/dev/projects/mira-rkb-local-binding-20261206`, branch `chatgpt/rkb-pg-opencode-stage-c-20261227`, HEAD `8b8da6965f7f957b0dec6369b99e2e325287499b`, tracked digest `a2c3b99ba2af801627ffaa714bcc7fd1b06970a4f34a77f3ff9a9f720b75512a`; unrelated pre-existing dirt and artifacts preserved. Local-only; not committed/pushed/run.
- PG-001 remains IN_PROGRESS; Stage C not accepted until a fresh changed source-pinned Notebook produces exact snapshot identity and an actual OpenCode local custom-tool→CLI→SQL→passage/source result. PG-004 still DISPATCHED/UNKNOWN on its sole existing request/job; do not duplicate. Main remains BLOCKED on old v37 and missing verified PG outputs/tool call; it is not reset by PG activity. Next action is to source-sync this producer fix into the existing PG candidate, validate and launch the authorized changed PG Notebook when the exact /18 operation is terminal; no overlapping edit to the PG-004 builder/verifier scope.
- Safety: no Kaggle push/run, Dataset mutation, production PG write, VK write, paid inference, ACL/credential change, merge or deploy. `goal_done=false`.


## 2026-12-28T00:07Z — sponsor verification and producer-owner path

The existing local row-lock repair is verified but does not itself publish a new Dataset:
- Producer module SHA256: `760c93f23275d869a4e9a7f64a514e314eeaf98864294c8fd930c8a0a8dc7eb3`; distinguishing regression SHA256: `6063882965c97012adbee405912318099464206eefd39eb2bdf40a25f41f6d71`.
- `pytest tests/test_snapshot_capture_scratch.py -q`: job `job_5fe42460f9961c8a66e50731`, exit 0, 2 passed (`PYTHONPATH=src`). The earlier `job_4ff7e76f6871600e76cce544` failed at collection only because that variable was absent; no test body executed.
- Existing `artifacts/run_pg_stagec_suites.py`: job `job_d5b13689adeea0e8c03f93c1`, exit 0, 105 passed in 12.94s. Existing combined focused/controller suite: job `job_3a1eab1dcaed1109d205b70` / operation `op_3eb41324bd92dbcdb60cb298`, 10 passed.
- Same PG worktree remains `/home/dev/projects/mira-rkb-local-binding-20261206`, branch `chatgpt/rkb-pg-opencode-stage-c-20261227`, HEAD `8b8da6965f7f957b0dec6369b99e2e325287499b`, tracked digest `a2c3b99ba2af801627ffaa714bcc7fd1b06970a4f34a77f3ff9a9f720b75512a`. Existing dirt/untracked artifacts preserved; no commit/push by this window.

Producer owner flow is now identified, not yet bound to the exact target runtime: `kaggle_service_startup.py` SHA `d40b69260fbc1536d77570361d935fea0869ce69afabf42cb02de00428d5719d` initializes `SourceDatasetCheckpoints` only when `config.source_restore.dataset_checkpoint` exists; its service refresh calls `_kick_dataset_checkpoint` and normal/stop flow triggers `kick/refresh` or `before_stop`. `kaggle_dataset_checkpoint.py` SHA `57211f842f7df1e54575f56e3daf777791ec34293d69243f16ed2a54f181e3f5` calls the existing `WssSnapshotPhases.capture` → `NativeSnapshotFactory.capture` and Dataset verification/promotion. The PG Lab /18 notebook is only a consumer of the mounted Dataset and does not run this service startup path. The exact runtime that owns `zigomaro/rkb-pg-checkpoints` must be shown to configure this Dataset primary before the existing capture path is invoked; no ad-hoc capture call or Dataset mutation is permitted from the Lab. See Worklog 2026-12-28T00:07:30Z for source call sites and inventory evidence.

Latest PG runtime remains /18 COMPLETE with Stage-B sequence mismatch 70086 vs restored applied_seq 70104; no Stage-C OpenCode tool → CLI → SQL → passage/source acceptance. RKB-PG-004 is still the separate sole DISPATCHED job/request `18172ba9-6991-4d9d-ad45-a5e1eaf8ad8e` / `4a0f70d6-3f44-4c42-85b5-5c0d1db9f004`; Launcher `Job not found` = UNKNOWN, no duplicate; its builder/verifier/candidate write paths remain separate.


## Sponsor verification — retry8 producer source pin is stale (2026-12-28T04:14:51Z)

- The unchanged PG source worktree is `/home/dev/projects/mira-rkb-local-binding-20261206`, branch `chatgpt/rkb-pg-opencode-stage-c-20261227`, HEAD `8b8da6965f7f957b0dec6369b99e2e325287499b`, tracked digest `a2c3b99ba2af801627ffaa714bcc7fd1b06970a4f34a77f3ff9a9f720b75512a`.
- Current row-lock producer repair `src/regional_knowledge/kaggle_pg_snapshot_native.py` is SHA-256 `760c93f23275d869a4e9a7f64a514e314eeaf98864294c8fd930c8a0a8dc7eb3`; its distinguishing regression `tests/test_snapshot_capture_scratch.py` is SHA-256 `6063882965c97012adbee405912318099464206eefd39eb2bdf40a25f41f6d71`. The same-input focused/controller test receipt remains the earlier verified 10/10 pass; no repeat was run this window because input hashes are unchanged.
- Existing candidate `artifacts/pg-opencode-lab-stagec-v16-latest-mounted-retry8/source-pins.json`, SHA-256 `80aec61b0fc5fae7e3da9b951697fb6d9d1c05baae4cc4f921396cbb35e90e4f`, line 574, pins `src/regional_knowledge/kaggle_pg_snapshot_native.py` at older SHA-256 `fbc45823aeffc2d2015affe9853cdf44b98a9da078d97d452f042b9d0a9390ae` / 48,163 bytes. Therefore retry8 is not a source-pinned candidate for the current accepted producer repair and cannot be pushed as such.
- **Disposition:** no candidate push/run should use retry8 unchanged. The next valid PG-001 candidate must incorporate the exact already-tested producer bytes (`760c93...`), its regression (`606388...`), and a regenerated source manifest/build receipt. Keep the 252-file envelope/1 MB size gate and existing snapshot generation/sequence/coverage derivation and read-only consumer guard unchanged; do not add a new mechanism or weaken exact-prefix checks.
- PG-004 remains the single `DISPATCHED/UNKNOWN` saved-output exporter. Its builder/verifier/export write scope remains reserved and was not touched. Its original job lookup `Job not found` is not proof of non-delivery; a read-only reply attempt returned no accessible messages. No duplicate/continue/retry.
- PG Lab kernel `155273942` /18 last confirmed terminal COMPLETE at `2026-12-27T22:35:28.483Z`; Stage-C did not invoke the model tool, with known `base_sequence=70086` vs restored `applied_seq=70104`. No local SQL/passages/source IDs. The independent BGE publisher version 489, run `186e91ca-44d1-4704-951d-9c419ef80c2b`, last confirmed RUNNING at approximately 04:04Z, with fresh read unavailable; keep it separate from the PG Lab clock.
- No code, Notebook, source-pin, candidate or provider file changed in this sponsor verification; no push/run/cancel, Dataset/production PG mutation, VK write, paid inference, credential/ACL change, merge or deploy. Task remains IN_PROGRESS/P0.


## Sponsor takeover and exact runtime reconciliation — 2026-12-28T04:41Z

- PG-001 stale task evidence/claim `1798428090.792099` was taken over by this PG Steward sponsor at Slack `1798432318.469649` (Launcher window `9ec94b77-5fe2-4140-9a05-a98f6b292a42`). The existing task and Problem Key remain IN_PROGRESS; no new task/branch.
- Exact PG worktree continuity: `/home/dev/projects/mira-rkb-local-binding-20261206`, branch `chatgpt/rkb-pg-opencode-stage-c-20261227`, HEAD `8b8da6965f7f957b0dec6369b99e2e325287499b`, tracked workspace digest `a2c3b99ba2af801627ffaa714bcc7fd1b06970a4f34a77f3ff9a9f720b75512a`. Dirty/untracked paths unchanged.
- Local producer repair remains SHA `760c93f23275d869a4e9a7f64a514e314eeaf98864294c8fd930c8a0a8dc7eb3`; distinguishing regression remains SHA `6063882965c97012adbee405912318099464206eefd39eb2bdf40a25f41f6d71`. Existing focused/controller job `job_64f57d5ed9b9269cb4d33463` is succeeded, exit 0, with ten test dots; this is local code/test evidence only, not a pushed or restored runtime.
- Official current exact provider readbacks: Main `zigomaro/rkb-vk-comments-monitor/37` COMPLETE; PG Lab `zigomaro/rkb-pg-opencode-lab/18` COMPLETE. PG /18 Stage-C remains failed before tool invocation: manifest/control `base_sequence=70086` versus restored `applied_seq=70104`; actual RKB query SQL, passage IDs and source IDs remain 0.
- The retry8 v16 candidate source-pins SHA `80aec61b0fc5fae7e3da9b951697fb6d9d1c05baae4cc4f921396cbb35e90e4f` and the v18 wheel-site candidate source-pins SHA `1f3c580bd075ea0d58eb28934ca46a56e3c94246604339d609fcc5349c1bb116` both pin `kaggle_pg_snapshot_native.py` to old producer `fbc45823aeffc2d2015affe9853cdf44b98a9da078d97d452f042b9d0a9390ae`, not the current repair. Retry8 and v18 cannot claim that fix.
- Separate BGE publisher `zigomaro/rkb-bge-m3-cpu/489`, run `186e91ca-44d1-4704-951d-9c419ef80c2b`, was freshly RUNNING at ~04:38Z. Controller logs confirm CPU-only dispatch and ready preflight (`2 datasets / 4 files`). Complete 24h controller-log search for `dataset_checkpoint` found no matching entry; it does not prove frozen target.json has no checkpoint. The `rkb-pg-checkpoints` search remains coverage-incomplete. The exact target JSON is the source of `target.dataset_checkpoint` in the existing source-owner path; do not infer its value from a partial log search.
- PG-004 remains sole DISPATCHED/UNKNOWN job `18172ba9-6991-4d9d-ad45-a5e1eaf8ad8e` / request `4a0f70d6-3f44-4c42-85b5-5c0d1db9f004`. Its exact builder/verifier/export-candidate scope remains reserved. No retry, duplicate, candidate rebuild, alternate packer or push was made this window.
- No source/Notebook/Dataset/production PG mutation was made. Next: observe exact /489 to terminal, validate its same-run checkpoint/manifest/source-control/archive and applied sequence; then stage a source-pinned candidate with producer SHA `760c93...` only via a path that does not overlap PG-004. Stage-C acceptance still requires model-originated OpenCode local tool → CLI → real SQL → actual passage/source IDs. Task stays IN_PROGRESS/P0.
