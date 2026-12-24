# RKB PG Dataset pin and local-reader handoff — 24 December 2026

## Finding

The production RKB PostgreSQL Dataset was found by inspecting the running RKB project through its own safe read path. The earlier conclusion that no Dataset reference could be found was based only on the separate ChatGPT Kaggle metadata connector and was incomplete.

RKB uses a dedicated Kaggle credential pair, not the generic Kaggle connector identity. The existing authenticated_service_api() implementation reads KAGGLE_RKB_USERNAME and KAGGLE_RKB_KEY from /home/dev/.env, maps them into the official Kaggle SDK environment and authenticates. The username is zigomaro; it matches the controller's zigomaro/rkb-bge-m3-cpu provider reference and the PG Dataset owner. Secret values were never printed, copied or stored in this repository.

The existing rkb-comment monitor receipts independently confirm the same Kaggle owner: the 23 Dec 2026 run receipt records kernel_ref=zigomaro/rkb-vk-comments-monitor and private checkpoint input zigomaro/rkb-vk-comments-state-2612232330a63dfc; the earlier 21:05 run records the same kernel owner and its private secret/key/state inputs under zigomaro. The latter state Dataset is the monitor's SQLite checkpoint, **not** the PG corpus. The PG corpus is separately zigomaro/rkb-pg-checkpoints. Thus the RKB publisher account and the existing rkb-comment monitor account are the same Kaggle user zigomaro, while the two Datasets have distinct roles.

## Exact PG Dataset

| Field | Value |
|---|---|
| Kaggle owner / Dataset | zigomaro/rkb-pg-checkpoints |
| Exact latest recovery version observed | 1164 |
| Database generation | rkb-v4-587309a3-a972-4084-89c3-f0f7ef54fe50 |
| Base sequence | 62462 |
| Schema version | 49 |
| PostgreSQL | 17.11 (server_version_num=170011) |
| pgvector | 0.8.4 |
| File count / unpacked bytes | 1,765 / 8,284,534,116 |
| Archive file | pg-bd50edf1f6d116f18920d0aa6517f214dcfc18ab0bf3b703d8b9d4281ea66ea3.blob |
| Archive bytes / SHA-256 | 8,287,262,720 / c9471b3720af617f88daedc4714fd61c9918b2495a65d86a05a9575a3ccc604b |
| Manifest | base-manifest.json, 2,769 bytes, SHA-256 9ecc6d0886500695be946669d139b94c98c5a1fff43da844cebdd1bf61c8d3bc |
| Source control | source-control.json, 17,197 bytes, SHA-256 cfdf279f0ee32c4597b8f7d8ab366648d08de99df9bbd8b459684ea05c82af2d |
| Journal control | journal-control.json, 1,677,283,660 bytes, SHA-256 54d50448670dfe4242857c820733530e5d82fb8c80f56d6e68d1e671badd0ea6 |

Manifest-level BGE pins:
- model_sha256: 9717af2b74842d4fcd66b02af690632ec1fa623acb4b8a9deba5bc35bbe7e886
- tokenizer_sha256: e8fd8f190649399a0d152eb333f3c10d92e35a930f7926db86c502e472e93590

The two model fingerprints above are the manifest's aggregate runtime fingerprints; they are not the hashes of individual files such as pytorch_model.bin or tokenizer.json.

## What was actually verified

Read-only evidence was obtained from the RKB-owned runtime, not by guessing a Kaggle account or using arbitrary corpus SQL:

1. The RKB controller's production queue was opened read-only (mode=ro, PRAGMA query_only=ON) at its fixed existing path.
2. rkb_dataset_recovery_store.latest_json yielded the exact DatasetCheckpoint for version 1164.
3. The RKB publisher authenticated with its dedicated service identity. Its observe() confirmed the private Dataset and current version 1164.
4. The provider file listing for version 1164 returned the exact pinned file names and sizes.
5. The existing publisher's read_control() fetched base-manifest.json and source-control.json for version 1164 and verified their byte lengths and SHA-256. The manifest's database generation, base sequence, archive size/hash and source-control size/hash all matched the checkpoint; source-control readback matched the exact pinned control bytes.

**Deliberate boundary:** the 8.29 GB archive body was not downloaded or rehashed locally. The 1.68 GB journal body was not downloaded. The archive SHA above is the hash in the trusted checkpoint and manifest; this investigation established their metadata consistency, not a byte-for-byte local archive verification or a restored/running PostgreSQL instance.

## Do not overwrite an existing RKB run pin

The RKB recovery store's base checkpoint was version 1163 / base_sequence=62362; latest_json had advanced to version 1164 / base_sequence=62462.

The active controller run v458 and already-created successor v459 had frozen target.json files referencing **Dataset version 1163**. Successor run ID: b2b70d50-281c-4c1d-a780-0ccd54bcd43b. Those frozen inputs are immutable. Do not rewrite the v459 target to 1164, and do not try to use its existing restore owner as the rkb-comment reader.

Kernel #457 was not stopped, restarted, versioned or otherwise touched. No Kaggle run was launched in this investigation. The RKB main worktree and its owner-authored uncommitted changes were left intact.

## Existing reusable BGE / Stage0 inventory

The v459 RKB target already captures an exact Stage0 inventory: 63 file downloads and 55 Python package versions. The target's observed protected runtime versions include:

| Package | Version |
|---|---|
| torch | 2.11.0+cpu |
| transformers | 5.16.1 |
| tokenizers | 0.23.1 |
| huggingface-hub | 1.29.0 |
| psycopg | 3.3.3 |
| psycopg-pool | 3.3.0 |

Representative exact artifacts:
- BGE-M3 pytorch_model.bin: 2,271,145,830 bytes, SHA-256 b5e0ce3470abf5ef3831aa1bd5553b486803e83251590ab7ff35a117cf6aad38.
- BGE-M3 tokenizer.json: 17,098,108 bytes, SHA-256 21106b6d7dab2952c1d496fb21d5dc9db75c28ed361a05f5020bbba27810dd08.
- Native bundle native-manifest.json: SHA-256 5b661f62d700e578460924f1cdf4354bafc78f8896ffec9314283bd7665acf47.
- Native package archive native-packages.tar: 96,389,120 bytes, SHA-256 822802438d7e008e6b7aaecba67ed9f4456152809514234bb093ad20cda00aa5.
- Dependency inventory digest: 883a33ee2a94c30ffddaae1e72cb0241a63030efb9848114ab3e8c205c3eccc7.

This is a reusable inventory reference, not proof that the rkb-comment Notebook already mounts or loads these artifacts.

## Required run-specific pin and reader lifecycle

RKB's own Stage0Spec already supports version-qualified Dataset inputs. It derives owner/slug/version from the exact kaggle-dataset://owner/slug/version/path download locator and exposes those qualified dependencies before the notebook starts. Preserve this mechanism; do not attach only an unversioned zigomaro/rkb-pg-checkpoints slug and call it pinned.

RKB DatasetBasePin binds:
- owner, Dataset slug and Dataset version;
- the consuming notebook's exact version and run ID;
- database generation and base sequence;
- exact manifest, archive and source-control file names, sizes and SHA-256.

verify_mounted_dataset_base() requires an independent provider observation of (dataset_ref, dataset_version, notebook_version, run_id) to equal the pin before opening the fixed read-only /kaggle/input/<dataset-slug> mount. It verifies the actual mounted file bytes and manifest/control bindings. A mount path or slug alone does not establish a version.

NativeSnapshotFactory.prepare_dataset_base() further requires the exact existing restore-owner binding and same run identity, then invokes the established native restore path. It verifies the archive, runs PostgreSQL's native backup verification, and checks system identity, writer generation, database generation, cursor and schema before exposing the initialized reader capability. Do not fabricate TrustedActorContext, controller WSS claims, compute claims or a controller identity to get around those conditions.

## Current rkb-comment state and next steps

The rkb-comment branch already contains:
- the two-stage OpenCode query-planning / RKB-evidence contract;
- native fused_search result normalization and exact passage-ID validation;
- fail-closed handling of bounded/incomplete retrieval;
- the synchronous-monitor / asynchronous-search persistent loop bridge and binder.

But the Notebook does not yet have the rkb-comment run-specific Stage0 pin/attestation, an independently verified PG restore composition, the complete pinned BGE/native package loader or a live local read pool. RKB_LOCAL_SEARCH therefore remains intentionally None. The monitor keeps its prior strict textual gate; the scheduled ChatGPT review continues full RKB retrieval as the fallback.

Implementation order:
1. Attach Dataset version 1164 to a new rkb-comment consumer run using the RKB Stage0 version-qualified input mechanism, after the exact current provider run/version can be attested. Do not start a run until the implementation and guard tests are in place.
2. Build the consumer DatasetBasePin from the real launcher/provider observation for that rkb-comment run. Do not infer version/run identity from the slug or from environment guesses.
3. Reuse the verified RKB mounted-base checks and the established native PG restore implementation into the notebook's private writable scratch. Use the rkb_reader role and no arbitrary corpus SQL.
4. Load the already-pinned BGE-M3 encoder/tokenizer and PG/native dependency closure on the same persistent async bridge loop; use a single bounded async PG pool.
5. Call the existing RKB fused_search with QueryFilters(kinds=("source",)); preserve passage/source IDs and incomplete/limitation metadata.
6. Run every v18 gold case. Compare exact subject identity, returned passage/source IDs and search limitations with the already recorded RKB search evidence. Measure actual restore disk, peak RSS, CPU contention and warm-query latency.
7. Only then bind RKB_LOCAL_SEARCH. No VK publication/commenting is part of this stage.

Until those steps pass, the correct state is RKB_LOCAL_SEARCH=None. The old “Dataset slug/version unknown” blocker is resolved; the remaining blocker is consumer-run version attestation plus standalone restore/model/runtime wiring and its live acceptance.


## Consumer integration audit — 24 December 2026

### Existing Stage0 input path

The RKB main worktree was inspected read-only at `2fe836d741b45c821fbc4ebca245c6e269e0855f`.

- `src/regional_knowledge/kaggle_stage0.py` already parses the exact `kaggle-dataset://owner/slug/version/file` locator. `Stage0Spec.dataset_sources` derives version-qualified Kaggle dependencies (`owner/slug/version`) before notebook execution.
- `src/regional_knowledge/kaggle_stage0_dataset.py::probe_stage0_datasets` is a read-only controller preflight. It observes provider metadata, requires the requested version to exist, checks the selected and mount-compatible latest file listings/sizes, and re-observes metadata to detect a concurrent version change. It does **not** prove the actual consumer mount bytes or the consumer run identity.
- `verify_mounted_dataset_base()` remains the byte-level gate: it requires independent observations of Dataset ref/version, notebook version and run ID to match the run-specific `DatasetBasePin`, then hashes the mounted manifest, source-control and archive and validates their cross-bindings.

### Why the existing native restore is not a standalone API

The actual recovery path was traced through `kaggle_recovery_phases.py`, `kaggle_pg_snapshot_native.py`, `kaggle_target_runtime.py` and `kaggle_restored_database.py`:

- `prepare_dataset_base()` is called from the existing recovery phase handler after an authenticated WSS frame supplies `dataset_base` and `dataset_observation`.
- The native factory also checks its existing restore-owner `binding` and exact run identity through `current(binding)`; the outer phase checks the fixed database and identity. The returned initialized-database capability is owned by that factory and retains its candidate, identity and binding.
- Therefore this method cannot safely be invoked by a separate rkb-comment Notebook by supplying a dummy binding, fabricating WSS/controller claims, or manually constructing the capability. The SQL role `rkb_reader` is a read-only database role, not a substitute for the restore-owner capability.

This is a narrower finding than “the native restore code cannot be reused”: the existing byte checks and native PG verification are reusable, but their current orchestration is specifically owned by the RKB WSS recovery controller. A standalone consumer needs an explicitly supported read-only restore composition or a real controller-issued capability; it must not bypass that ownership boundary.

### rkb-comment consumer code already present

The current PR branch Notebook already defines `bind_rkb_local_search(async_search, initialize, close_runtime)`, creates `AsyncSearchBridge` and adapts the existing `fused_search` result. The current runtime sets `RKB_LOCAL_SEARCH = None`; `run_opencode_rkb_screening()` fails closed with `local_rkb_reader_not_bound`. The Notebook metadata does not yet attach the PG Dataset, and the missing part is the run-attested restore/model/pool initializer—not the synchronous/asynchronous result adapter.

### Decision and remaining gate

- The owner's visibility of Dataset version updates is consistent with the authenticated RKB publisher's earlier read-only observation of private Dataset `zigomaro/rkb-pg-checkpoints@1164`. The separate ChatGPT Kaggle connector's `datasets.get denied` response is a different credential boundary and is not evidence that the RKB publisher or the owner's Kaggle UI lacks access.
- Keep the exact saved checkpoint pin; do not silently substitute “latest”, an unversioned Dataset slug, or a mount-directory name.
- Keep `RKB_LOCAL_SEARCH=None` until the consumer run has the independently attested ref/version/notebook-version/run-ID tuple and a supported native read-only restore owner. Then load the exact pinned BGE runtime, create the bounded `rkb_reader` pool on the bridge loop, run every v18 gold case and record restore disk/RSS/CPU/warm latency.
- This audit made no RKB source changes and no rkb-comment runtime changes. No Kaggle run, archive download/restore, PostgreSQL/BGE start, schedule activation or VK write was performed.
