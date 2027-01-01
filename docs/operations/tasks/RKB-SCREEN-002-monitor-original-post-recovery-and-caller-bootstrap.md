# RKB-SCREEN-002 — Recover captured originals and bootstrap independent screening callers

**Task ID:** RKB-SCREEN-002  
**Problem Key:** screening.monitor-original-post-recovery-and-caller-bootstrap  
**Task type:** INVESTIGATION / P0  
**Status:** BLOCKED — Main v52 confirms the same 28 native records as v50, with the same 20 exact original-text bodies and the same 8 empty originals; no new full-text evidence. Independent SQLite identity/integrity/row acceptance remains unavailable under the exact `secret_path` denial, and caller runtime acceptance remains separately unproved. Do not bypass the protected read route or claim SQLite acceptance.
**Role sponsor:** Global Driver; FQO review  
**Target:** Main Kaggle kernel 154177798, latest published output of `zigomaro/rkb-vk-comments-monitor/48`, and Dataset `zigomaro/rkb-pg-checkpoints` (read-only).  
**Canonical repository:** `onedayonemasterpiece/rkb-comment`, default branch `main`.

## Owner-visible result

Recover one or more exact, real, source-native original VK posts already acquired by the Main monitor, with full original text and traceable provenance, and make the same raw input independently available to each of the four required screening callers. The input must not need a prior positive decision from OpenCode or any other caller. Each caller produces its own correlated decision and RKB-evidence result; only the applicable positive/UR-025/useful-evidence outcome may be promoted by SCREEN-001.

This task is a read-only recovery and input-contract qualification. It does not send model/provider requests, change the Notebook, run Kaggle, read VK again, alter SQLite/PostgreSQL/Dataset, or publish anything.

## Why this task exists — source-backed v48 facts

Main v48 is terminal COMPLETE. Its inner run is `rkb-vk-monitor-20261231T192404Z`. The same-run output readback recorded:

- `run-receipt.json`: 30,709 bytes; SHA-256 `e6bb4d82004fb93dbabecb1154328715e1f0dd4d71ac0a99f87cfae2766f3063`.
- `triage-audit.json`: 104,007 bytes; SHA-256 `757a13d8fa4e8d83d936bca41605fcef7c5e7092adf72b51e1e83e116ec11e3c`.
- `checkpoint-integrity.json`: 396 bytes; SHA-256 `3f27a42038e979626190700cee409d97b3e61a0c2af3d571d78c0e0656f20998`.
- `rkb-vk-comments-monitor.log`: 24,035 bytes; SHA-256 `ee025b41807f191e2dd310ecde77b03db9cfbcbe36656f4d48d48cb6ba846c7c`.
- The audit contains **28 monitored post rows, all classified `review`**, plus 20 source samples (1 include, 15 review, 4 exclude). The monitor scanned 14 communities and 14 profiles. `candidate_count=0`.
- The output inventory includes `vk-monitor.sqlite3`; its integrity manifest reports a working SQLite output of 3,194,880 bytes. Its independently verified byte count/SHA and row contents remain UNKNOWN here; the earlier read path was denied as `secret_path` and was not bypassed.
- Same-run Main PostgreSQL 17.11 opened with `default_transaction_read_only=true`, TCP disabled and DB/Dataset mutations 0. The shared RKB CLI returned 9 passage evidence items from one Dataset source UUID across 3 queries; its result remained `partial` / `bounded_candidate_fusion_unverified`. This proves RKB historical evidence access, not that Dataset contains VK originals.
- The 30–50-post EXP-004 benchmark target owner `-128773382` / title `Это Кёниг, детка!` and its sequence artifact were absent from the v48 audit. The existing pre-filter callback only runs on the first page when that exact owner is fetched. `Portfolio.sources(28)` selects 28 included sources, alternating 14 communities and 14 profiles; the v48 output did not persist the complete selected owner-ID list. Therefore whether the target source was outside the selected batch or was not in the included source set remains UNKNOWN.

**Interpretation:** `candidate_count=0` is a zero-positive-screening result, not a zero-acquisition result. The v48 monitor demonstrably acquired 28 posts. The next question is whether their full original text and identity/provenance are recoverable from SQLite, existing audit/outbox records or another already-supported persisted output. Do not report “no natural posts” from a zero candidate count.

## Required work — recover inputs before declaring them absent

1. Reconcile only the exact terminal v48 output. Use the official Kaggle CLI for Main kernel `154177798`; if the prior read-only copy is not accessible to this task, download version `48` again into a new task-owned scratch directory using `kernels output -p <scratch> zigomaro/rkb-vk-comments-monitor/48`. Confirm terminal COMPLETE and record every output filename, byte count and SHA-256. Do not use the protected EXP-004 handoff `handoff:src_14d45bf1d24bf8e332c8aadc` for any purpose.
2. Parse the exact v48 `run-receipt.json`, `triage-audit.json`, `preview-outbox.json` (if present), OpenCode receipts, log and `checkpoint-integrity.json`. Build a stage-by-stage denominator: sources configured/selected/polled, pages fetched, raw posts acquired, full-text records, post-level audit decisions, per-caller attempts/results, RKB evidence requests/results, positive candidates and abstentions. Preserve the 28 v48 source rows and their exact reason/status; do not rewrite `review` into positive.
3. Open `vk-monitor.sqlite3` in strict read-only mode only (SQLite URI `mode=ro&immutable=1`, plus `PRAGMA query_only=ON`). First record file size, SHA-256, `PRAGMA integrity_check`, table/index names and `sqlite_master` DDL. Then query only the relevant existing source, wall/post, candidate, audit, outbox, lease/cursor and checkpoint tables. Identify which rows carry:
   - native `owner_id` and `post_id` (stable idempotency key);
   - complete unmodified original text (not a snippet/title only);
   - permalink and original publication timestamp;
   - source/community identity, capture timestamp and acquisition/run/page/cursor provenance;
   - attachment/reference metadata and media-verification state;
   - per-caller screening state/error, RKB evidence linkage and existing outbox status.
   Never print session/token/secret/config values. Do not perform a write, schema repair, vacuum, checkpoint, WAL checkpoint, migration or mutation disguised as inspection.
4. Inventory previous already-terminal Main runs only where required to recover existing full originals; record each exact version/run ID and artifact digest. Do not read an active run's outputs or launch a replacement Main run to acquire input. Deduplicate using the existing native key `(owner_id, post_id)`, preserving first-capture provenance and later observation history.
5. Inspect the latest Dataset schema through the existing shared RKB CLI and read-only PostgreSQL session. Use `BEGIN READ ONLY` / the configured read-only transaction and `information_schema` queries for candidate post/source tables and columns. Determine with actual table/row evidence whether the Dataset contains VK originals or only historical books/passages. Do not assume Dataset is the monitor-post store; do not create a second DB connection, new CLI, new MCP/HTTP bridge, local Dataset copy or DB/Dataset write.
6. If one or more complete source-native originals are recoverable, write a compact task-local `screening-input-manifest.json` with run/version, artifact hashes, native key, source/permalink, original-text hash, text availability, timestamps, attachment refs and capture provenance. Keep the actual original available through its existing persisted source record; do not add a permanent queue/table or copy a new long-lived corpus unless a demonstrated schema defect requires a follow-up task. The manifest is a replay/readback locator, not a new source of truth.
7. Specify and verify the shared caller-input contract: the same genuine original post can be submitted independently to OpenCode, standard Gemini, hosted Gemma and Gemini Live. Each caller records its own `PASS / REVIEW / EXCLUDE / UNAVAILABLE`, model/path/invocation IDs, rationale and exact RKB CLI evidence. A caller's unavailable/error/review outcome must not erase the raw post or prevent the other independent callers from receiving it. No caller needs another caller's positive verdict as an admission prerequisite.
8. Preserve UR-025 exactly for each caller's own positive decision: `decision=keep`; `history_relevance=strong`; `historical_anchor=strong`; `regional_relevance=explicit/implicit/comparison`; `commentability=high`; `media_unverified=false`. A post is not promoted because it is merely available or because one model says keep: the exact acceptance policy and genuinely useful RKB evidence remain mandatory.
9. Keep benchmark source selection separate. Do not hardcode `-128773382`, change the 28-source selector, force a source into a batch, issue another VK request or bypass DB/portfolio guards in this task. Record a precise separate benchmark-source selection gap only if the existing persisted source registry proves it. EXP-004 owns its benchmark task and writer lifecycle; this packet must not enter or mutate that handoff.

## If originals cannot be recovered

“No posts” is an admissible conclusion only if every configured source poll and source page in the examined terminal run(s) is accounted for and there are zero raw post rows, zero full-text records, zero audit/outbox originals and zero recoverable originals across the examined SQLite/checkpoint/output artifacts. The v48 result already disproves that condition at the acquisition stage: 28 monitored post rows exist.

If the 28 posts exist but complete original text/provenance is not persisted, trace the existing Main acquisition path and the actual SQLite schema to locate the first missing persistence edge. Return a proposed minimal follow-up implementation task that reuses the current SQLite/checkpoint/outbox contract. Do not implement that source change here and do not add a new table/queue unless the current schema is proven insufficient and a separate packet justifies it.

If complete originals exist but all decisions are `review`, distinguish caller unavailable, no useful RKB evidence, insufficient confidence, and genuine negative screen. These are different outcomes and must not be summarized as “no input”. A missing Gemini zero-cost reservation is an independent send-authorization block, not a source-acquisition failure.

## Acceptance

- Exact v48 (and any prior examined terminal run) output artifact inventory with filenames, byte counts and SHA-256; official run/version/status.
- Independently computed SQLite file size/SHA-256 and `integrity_check`; safe read-only table/DDL inventory and counts.
- Row-level trace from each recovered original to native source ID, full text, permalink, timestamps, capture provenance and any caller/audit/outbox state.
- A task-local input manifest containing at least one complete real original when any such record is recoverable; otherwise an exact, code/schema-backed missing-edge finding and proposed narrowly scoped implementation packet.
- Dataset schema evidence distinguishing VK post records from historical RKB book/passages; read-only transaction proof.
- Explicit classification of the zero-candidate state by stage. It must not be called zero posts when monitor acquisition rows exist.
- Independent caller replay contract with no prior-positive prerequisite and no input loss on per-caller `UNAVAILABLE`.
- Side effects: provider calls/reservations 0; VK reads/writes 0; Notebook/Kaggle push/run 0; PostgreSQL/SQL/DB/Dataset writes 0; source/Notebook changes 0; PR/merge/deployment 0.

## Stop conditions

Stop before touching the target if the exact v48 run is not terminal, the artifact digest does not match the recorded run, a protected path/handoff would have to be entered, or the only available route would bypass a read-only/secret-path policy. Preserve the exact UNKNOWN and continue only on a separately authorized, non-overlapping read path. No second Main writer, no duplicate run, no paid inference, no synthetic post, no direct API key, no provider reservation, no VK API call, no schema mutation.

## Lifecycle / integration

SCREEN-002 supplies source-native input availability and recovery evidence to MAIN-010, FIOO-010/011/015 and SCREEN-001. It does not own those callers' runtime, zero-cost/controller, same-turn or model-quality acceptance. MAIN-010 and each FIOO task must independently screen the same recovered real original; SCREEN-001 alone promotes positive evidence-backed candidates. EXP-004/003/005/002 remain the separate 30–50-post benchmark path and cannot block the operational first pairs.


## 2026-12-31 window result — terminal v48 artifact recovery

**Status: BLOCKED (not DONE / not NO_CHANGE).** The official DevCoveer Kaggle CLI, project `rkb-comment`, profile `zigomaro`, successfully downloaded exact kernel output `zigomaro/rkb-vk-comments-monitor/48` (exit 0; not timed out) into task-local scratch `.devcoveer/runtime-tmp/rkb-screen-002-v48-20261231-1ec277a9`. Scratch mkdir operation: `op_8fd8a47de639fb9d0c68c23e`. No protected EXP-004 selector was opened.

Same-run artifact pins were independently read using supported `file_stat` / `file_sha256`:
- `run-receipt.json`: 30,709 B, SHA-256 `e6bb4d82004fb93dbabecb1154328715e1f0dd4d71ac0a99f87cfae2766f3063`.
- `triage-audit.json`: 104,007 B, SHA-256 `757a13d8fa4e8d83d936bca41605fcef7c5e7092adf72b51e1e83e116ec11e3c`.
- `checkpoint-integrity.json`: 396 B, SHA-256 `3f27a42038e979626190700cee409d97b3e61a0c2af3d571d78c0e0656f20998`.
- `rkb-vk-comments-monitor.log`: 24,035 B, SHA-256 `ee025b41807f191e2dd310ecde77b03db9cfbcbe36656f4d48d48cb6ba846c7c`.
- `preview-outbox.json`: 294 B, SHA-256 `80511004104c9cf348c0b3eab81efdf40bd2899b01f5e11d3c33ef24610d1e2b`.
- `rkb_pg_cli_search_receipt.json`: 5,122 B, SHA-256 `5300ef9887c60d5238c3fd5b769e6dc794f5fdfba975d5344e9bc327feaec46f`; `rkb_pg_cli_requests.jsonl`: 618 B, `28c3a17c5d6aad05d0fa1064ffa076341d9526aa701926ea926ad27bf20c6a23`; `rkb_pg_cli_responses.jsonl`: 14,086 B, `5236eeab3d2da471fe507e3f9f3baea8d28ca4eefd77951edfa8d9c5a58c13f4`.
- `pg_direct_open_receipt.json`: 5,120 B, SHA-256 `105a5ace313818c3d87a913e300fbbf985d73139abd3b857b08ea26fe54480d5`.
- Other returned source pins: `rkb_pg_cli_stderr.log` 351 B / `38c1e2d1f54d8f961e5b5719c49f4c3d1c15941d567badce5622721b6e5c4bac`; `rkb_opencode_native_tool_receipt.json` 2,655 B / `50f2d42e70d16c8548b017d68936f8d86c807ec075d88ee460a7e60fdab284b2`; `rkb_opencode_native_tool_receipts.jsonl` 0 B / `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`; `rkb_pg_search_cli.py` 9,629 B / `9a03e8bb37c0b803533afc0ae29fa6437ee3cc030a94d52d8fa0b94b72d5ecd7`; `opencode-model-inventory.json` 162,542 B / `be1a88ac86f3d520a24364f2e5bfcee2f3acfe48ee3889cc35916e0756f244cb`; OpenCode plugin/test/fixture exact SHA pins are recorded in the root Worklog entry dated 2026-12-31.

**What is proven:** v48 receipt says `new_posts_seen=28`, `opencode_assessed=28`, `candidate_count=0`; audit has 28 post rows, all `review`; preview outbox is completed with zero candidates. Complete audit search found no `original_text`, `post_text`, or `text` field; it records post identity, permalink, attachments, prefilter and decision metadata only. Thus `candidate_count=0` is not zero acquisition, but the audit/outbox cannot supply the actual post bodies.

**SQLite is not inspected:** checkpoint manifest claims output 3,194,880 B / SHA-256 `ff53586de3b6fa46b5427d5abf0668370b17259a000514c2f398b6a44ec4967b`, but neither size nor hash was independently verified. Supported `file_stat` and `file_sha256` against the task-local downloaded `vk-monitor.sqlite3` both returned `denied / secret_path` (“secret/config/database file is denied”). This is an explicit access-policy boundary. Do not retry through shell/Python/SQLite or another executor to circumvent it. Actual SQLite bytes, integrity, schema, row count and full-text availability remain UNKNOWN.

Same-run PG evidence distinguishes the historic corpus: PostgreSQL 17.11, read-only transaction, TCP disabled, zero DB/Dataset mutations; shared CLI 3 queries / 3 responses / 9 real passage records, but receipt status is `partial` because `bounded_candidate_fusion_unverified`. Retrieved passages are Karl Faber, _Die Haupt- und Residenz-Stadt Königsberg in Preußen_ (1840), source ID `3b415103-a921-4008-b5d6-b0d418b06588`; this is historical RKB book evidence, not VK original-post text. OpenCode native receipt records `monitor_native_evidence_count=0` / `monitor_native_tool_calls=0`; no Gemini, Gemma or Gemini Live provider calls were made. Four-caller replay remains unproven.

**Exact remaining blocker:** no policy-approved read-only artifact inspection route currently exists for this SQLite file. Continue only when such a supported route is available without bypassing the `secret_path` guard. Then verify bytes/hash/integrity and inspect the actual schema/rows. Until then, do not claim originals absent, do not create a post table/queue/extra receipt field, do not launch another Main run, and do not create an implementation follow-up before the persistence edge is demonstrated. No provider calls, VK actions, DB/Dataset writes, Main push/run/cancel, code/Notebook edits, tests, PR, merge or deployment occurred in this task.


## 2026-12-31 source-producer trace — raw-text export gap and linked prerequisite

**Canonical source evidence:** main `0b65ccb6e5a23d6f89b3616c5b7ef5568383bfa8`; Notebook blob `bce78a5fb68c39b1f71778196fe80459918e35c5`; task claim Slack `1798748329.756949`.

The exact RKB-owned capture/export path is now source-proven:

1. Notebook cell 6's existing `record_post_audit()` creates the per-post audit row with native `owner_id`, `post_id`, permalink, publication time and exact `original_text = str(post.get("text") or "")`.
2. Notebook cell 7's `sanitize_triage_audit_payload()` removes `original_text` from its `raw_text_fields` set immediately before writing the existing `triage-audit.json`. This is the first missing output link: text exists in the same-run in-memory record but is not exported.
3. Embedded `Portfolio.save_wall_page()` writes the existing SQLite `posts.text` column only through the `high_confidence_comment_candidate()` branch. The other processed outcomes are marked by the ID/date/disposition-only `scan_marks` path. v48 acquired/assessed 28 wall posts and its audit classifies all 28 as `review`; the review branch did not write those post bodies through that candidate-only path in this run. Whether an older matching row already exists in the unreadable checkpoint remains UNKNOWN; this source trace does not assert row absence.
4. The v48 audit is 104,007 bytes / SHA-256 `757a13d8fa4e8d83d936bca41605fcef7c5e7092adf72b51e1e83e116ec11e3c`, with 28 rows and no original-text field. The independent SQLite inspection remains denied as `secret_path`; this finding comes from current-main source plus the same-run audit, not a bypass or a claim about unseen SQLite rows.

**Producer-first disposition:** a concrete product-generated output is missing; this is not an owner input. The narrow upstream task `RKB-SCREEN-003` (`NOTEBOOK_CODE / P0 / DRAFT`) is registered in `docs/operations/tasks/RKB-SCREEN-003-original-text-audit-export.md`. It preserves only the already-captured `original_text` in the existing audit output and keeps media/repost text sanitization intact. Its Problem Key is `screening.monitor.original-text-export`. It is not the EXP-004 30–50 benchmark task and does not add a queue, table or second store.

**Lifecycle:** SCREEN-002 moves from BLOCKED to DRAFT because a safe, in-scope producer route now exists. It depends on SCREEN-003's accepted same-run export; after that run, continue this task by recovering the exported original(s), creating the task-local input manifest, and proving the independent four-caller input contract. Do not retry the v48 SQLite file through shell, Python, SQLite or another reader. The prior v48 output remains immutable attempt history.

**One-writer boundary:** SCREEN-003 shares `notebooks/main/rkb-vk-comments-monitor.ipynb` with the protected IN_PROGRESS RKB-EXP-004 workspace `handoff:src_14d45bf1d24bf8e332c8aadc`. That is serialized resource ownership, not a product dependency. SCREEN-003 remains DRAFT and must not be claimed/dispatched or enter that handoff until the exact task-specific writer is relinquished and the fresh-main source/test base is revalidated.

No source/Notebook code, test, Kaggle operation, provider call/reservation, VK action, SQL/DB/Dataset write, PR, merge or deployment occurred in this source-trace window.

## 2027-01-01 — source-level same-original caller input contract (Class C)

**Decision unlocked.** Determine whether the downstream four-caller path needs a new common raw-post adapter before the accepted original-text producer can feed independent callers. This inspection is limited to the exact input boundary and current Main call-site wiring; it is not same-run or four-caller runtime acceptance.

**Current canonical source pins.** GitHub default `main` HEAD at the read was `697ed450a3439daffeae1e1da915d9849e119b07` (commit timestamp `2027-01-01T00:23:16Z`). Relevant source blobs read from that default branch:

- Main Notebook `notebooks/main/rkb-vk-comments-monitor.ipynb`: `8a9c703c518abe8066271dfc9e8b01bd51f759ff`.
- Google/Gemini-Gemma turn helper `scripts/production/rkb_googleai_rkb_cli_tool_turn.py`: `7c12c54298a26e13d8ed451b8b43e4c0c7f4d8ae`.
- Its focused test `tests/test_rkb_googleai_rkb_cli_tool_turn.py`: `962495c2377c5a5f34e613bcca8f3dc07f06b8c7`.
- Gemini Live helper `scripts/production/rkb_gemini_live_rkb_cli_screening.py`: `f551e0dbd278ebd560f937aebd0b316352faf51f`.
- Its focused test `tests/test_rkb_gemini_live_rkb_cli_screening.py`: `7a2d23885204cd8131314788d7d19b44e90497bd`.

**Source-backed input findings.**

1. **OpenCode.** Main Notebook cell 5's `run_opencode_post_triage(post, ...)` serializes `str(post.get("text") or "")` into the model's post text. Its follow-on `run_opencode_rkb_screening(post, triage)` uses that same post mapping for RKB evidence lookup. The follow-on RKB search is conditional on OpenCode's own triage (e.g. exclude/intrusive/no query plan); this is an internal OpenCode stage, not a gate that should control the other providers.
2. **Standard Gemini and hosted Gemma.** The existing `rkb_googleai_rkb_cli_tool_turn(client, prompt, *, model, ...)` accepts a generic prompt and wraps a scalar prompt as one content item before calling the existing client. The existing focused test is parameterized for both `gemini-3.5-flash-lite` and `gemma-4-26b-a4b-it`; the same helper path therefore covers both model identifiers at its current interface. This is source/test-contract evidence, not proof that the Main Notebook imports or invokes it.
3. **Gemini Live.** The existing `rkb_gemini_live_rkb_cli_screening(session, post_text)` validates a non-empty string and calls `session.send(post_text)`. Its focused test asserts that the first sent message equals the exact input `post_text`. The helper operates on an already-open session; this finding does not authorize or create a session.
4. **Main call sites.** Inspection of every cell in the current Main Notebook found no direct import/call-site references to `rkb_googleai_rkb_cli_tool_turn`, `rkb_gemini_live_rkb_cli_screening`, `generate_content_structured_async`, or Gemini/Gemma integration terms. The Notebook therefore does not yet fan one acquired post out to these helpers. This is a missing Main integration, not evidence that the helper input shapes need another adapter.

**Decision.** No additional common adapter, schema, queue, store or producer task is justified by these source interfaces. Once SCREEN-003's ordinary same-run `triage-audit.json` readback supplies a real `original_text`, the existing caller-specific integration tasks can pass that exact value as the OpenCode post's `text`, the Google helper's prompt content (with its model selected by the caller), and Gemini Live's `post_text`. Each provider still needs its own independent Main call site and result receipt; no caller's positive result may gate another caller.

**Evidence boundary / unresolved acceptance.** These are static source reads and test-source inspections only. No test was executed in this window. No real original was read from the v50 output; no caller was invoked; no provider/model request, zero-cost reservation, session, Kaggle operation, Notebook edit, DB/Dataset/SQL write or VK action occurred. Main v50's official CLI status read during this window was exit 0 / `KernelWorkerStatus.RUNNING`; its owner retains the sole runtime/output scope. SCREEN-003's merged sanitizer fix is still awaiting terminal same-run audit readback. SCREEN-002 remains DRAFT and dependent on that accepted output. The v48 SQLite `secret_path` restriction remains unchanged and was not retried.

 
## 2027-01-01T00:51:09.066Z — SCREEN-002 v50 originals recovered; caller locator manifest created (partial acceptance)

**Window / ownership.** Recurring goal window a74cd720-6e7d-4c93-8758-57186071ad33; Global Driver role only. Direct INVESTIGATION claim Slack 1798764421.277089; no child Launcher was created because this is a read-only INVESTIGATION. Upstream SCREEN-003 was accepted DONE from exact Main v50 output; its registry transition commit is 75286a6974ed59f92c4fba2cf203861da3a227bc.

**Canonical source and audit.** Repo onedayonemasterpiece/rkb-comment@main; Main kernel 154177798, version 50, pushed Notebook SHA-256 3c233e68486f68fb5d2db516b02963ab0da10a41af662c4f04e7185daee249f7; inner run rkb-vk-monitor-20270101T001829Z. The same-run triage-audit.json is 148,991 B, SHA-256 d9786b9b43b6d12c801e71fc68d165bf24379082681250d79b401d175f3f501b; run receipt is 31,164 B, SHA-256 0c7057e918375d4cd4b14885f5448e612d3e263b36bf366f0369742e8d111b46. The entire 3,725-line audit was read in 24 completed chunks and parsed; the audit file's independent SHA read was stable (changed_during_read=false).

**Manifest artifact.** Created docs/operations/tasks/RKB-SCREEN-002/screening-input-manifest-v50.json on the canonical branch; GitHub content blob 9ae0aadb0a18cad351239ffa3c32b2ece35c1e3c (creation commit dffc8266a90dd826ffe354e9593d5608cc1f7052). It is a replay/readback locator, not a copy of post bodies or a new source-of-truth store. It has one row per audit post and stores native owner_id/post_id, exact permalink, published timestamp, source-kind/type/title, OpenCode disposition, text availability, per-original UTF-8 byte/codepoint counts and SHA-256, attachment metadata references, copy-history metadata references and media-unverified state. It points back to the exact Main scratch artifact. The manifest itself was fetched back and parsed successfully.

**Recovered population.** Exactly 28 post audit rows / 28 unique native keys / no duplicates. Twenty rows have non-empty source-native original_text; eight have empty text and remain explicitly unavailable. All 28 post decisions are review; all 28 carry native IDs and a permalink exactly matching https://vk.com/wall{owner_id}_{post_id}; zero missing IDs, zero permalink mismatches. Candidate count remains zero, but acquisition is not zero: same-run receipt records 28 new posts seen and 28 prefilter pass / zero exclude, 28 wall pages / 2,513 wall items / 69 VK requests. Do not equate no positive candidate with no posts.

**Dataset / shared CLI distinction.** Same-run Dataset is zigomaro/rkb-pg-checkpoints, PostgreSQL 17.11, read-only transaction, TCP disabled, DB+Dataset mutations 0. Direct-open receipt SHA-256 adcabd5d23e7224383c5a6d926c2f11c26937ea259916aa8df50aecd9148efaa; 82 relation names returned by the existing read-only catalog query, with no names matching vk/wall/monitor/post/comment/outbox. This bounded relation-name scan does not prove that no generic record stores VK content. The shared RKB CLI receipt SHA-256 a426b338c61654c0a7526515f571e43fe76b99be5a8b5de978a8a0f815ccf07b, requests SHA-256 dabf184b8950555a34269bf9ee8e20f02b1c47402c3ab5c6725f608f1f049222, and responses SHA-256 3995552b74618d9f6b69e6bd62266f14f24bb1d28ab2496d55090f1e4719caec record one process / three correlated queries / nine passages, all from source UUID 3b415103-a921-4008-b5d6-b0d418b06588. The returned evidence identifies Karl Faber, Die Haupt- und Residenz-Stadt Königsberg in Preußen (1840), at pages 86, 268–269, 309/317 and 318. The response is partial; all three responses have result_incomplete=true / bounded_candidate_fusion_unverified. This proves historical-book retrieval, not that Dataset is storing the VK originals.

**Independent caller input contract.** The same unmodified original_text is structurally compatible with existing helper inputs: OpenCode post.text; standard Gemini and hosted Gemma prompt via rkb_googleai_rkb_cli_tool_turn(client, prompt, *, model, ...); Gemini Live post_text via rkb_gemini_live_rkb_cli_screening(session, post_text). This reuses the already-inspected helper/test contracts from SCREEN-002 result Slack 1798763513.394419; it does not assert any new provider/caller invocation. This window's actual provider calls/reservations = 0; independent same-run caller receipts remain absent and separately owned by MAIN-010/FIOO tasks.

**Unresolved protected SQLite boundary.** Checkpoint manifest c46c3cb18578d9336b61a6577a6f26f47242588599f83e15a9f670d27135d559 declares output vk-monitor.sqlite3 3,194,880 B / SHA-256 eb3cadf217afad69226e048939dbd5b2e36b92eef73da65201e1df697d16ee65. The direct file_stat and file_sha256 calls both returned denied for secret_path; independent SQLite hash/integrity/table+row inspection remains UNKNOWN / NOT RUN. No Python, SQLite URI, alternate reader or second runtime was used to bypass the denial. The declared manifest hash is not an independent rehash.

**Disposition.** SCREEN-002 remains IN_PROGRESS, not DONE: genuine original-text availability and a reproducible manifest are delivered, and the historical Dataset/CLI boundary is better classified, but SQLite safe inspection and per-caller runtime evidence are not accepted here. No provider send/reservation, VK write, SQL/DB/Dataset write, Notebook edit, Kaggle push/run, PR/merge/deployment or workspace cleanup occurred. Continue only on already-authorized non-overlapping read paths; do not bypass secret_path.


## 2027-01-01T02:01Z — v50 FQO review and safe SQLite stop condition

**Disposition: BLOCKED, not DONE / not NO_CHANGE.** This window independently reviewed the exact same-run Main v50 audit and traced the caller fallback. The upstream partial acceptance remains valid: triage-audit.json 148,991 B, SHA-256 d9786b9b43b6d12c801e71fc68d165bf24379082681250d79b401d175f3f501b; 28 audit rows / 28 unique native keys and matching permalinks; 20 non-empty original_text values and 8 empty; manifest docs/operations/tasks/RKB-SCREEN-002/screening-input-manifest-v50.json, blob 9ae0aadb0a18cad351239ffa3c32b2ece35c1e3c. These 20 complete original texts are usable through the existing audit output and manifest, but do not satisfy the separate SQLite integrity and row-level provenance criteria below.

**Exact authorized database-read failure.** The file under test was .devcoveer/runtime-tmp/rkb-main50-output-20270101T003420Z-1211d812/vk-monitor.sqlite3. On 2027-01-01T02:01:19.824411Z the project resolved to canonical DevCoveer project rkb-comment; the two supported bounded checks were:
- file_stat, observed 2027-01-01T02:01:19.856832Z: status=denied, error.type=secret_path, message secret/config/database file is denied.
- file_sha256, observed 2027-01-01T02:01:19.856988Z: same denied / secret_path.
No SQLite open, Python, URI, alternate reader, second runtime or protected selector was attempted. The exact byte count/SHA, integrity_check, table/DDL inventory, row-level acquisition provenance and caller/outbox linkage therefore remain UNKNOWN / NOT RUN. The checkpoint manifest's declared hash is not an independent readback. The packet's stop condition applies: do not bypass the secret-path boundary; resume only if an already-authorized safe read route is available.

**FQO independent result.** Main v50 audit scratch path .devcoveer/runtime-tmp/rkb-main50-output-20270101T003420Z-1211d812/triage-audit.json was read in bounded ranges with stable file SHA above and changed_during_read=false. All 28 post records have send_to_opencode=true; each post-level OpenCode disposition is review with reason=opencode_provider_unavailable; each also has rkb_screening.status=not_searchable / reason=no_specific_historical_search_anchor. Source in current Main Notebook blob 8a9c703c518abe8066271dfc9e8b01bd51f759ff, cell 5, returns not_searchable for an empty rkb_queries list. Since the provider-unavailable fallback has no model-generated query plan, this is a downstream label, not a model-backed negative historical-anchor assessment. FQO content review found plausible historical query anchors in the Ratsahof/Vagonka walk, Hausmarken architecture, Insterburg castle and the 1945 Gumbinnen commemoration; these are hypotheses only. All 28 records passed prefilter, so there is no excluded-population denominator/holdout/false-negative rate. No filter change, candidate promotion or UR-025 change is justified. Preserve media_unverified positives as unpromoted.

**Scope and effects.** This window performed no Notebook edit, Main run/push, provider/controller/secret action, VK read/write, SQL/DB/Dataset write, PR/merge or deployment. Existing SCREEN-003 manifest and the 20 source bodies remain the only recovered source for downstream callers; their live independent caller acceptance remains with MAIN-010/FIOO tasks. Next action is to keep SCREEN-002 BLOCKED until an authorized safe database inspection route exists; continue downstream caller work independently without replaying v50 posts or misclassifying provider outage as a historical negative.

## 2027-01-01T03:52Z — Main v52 same-run recovery confirmation

**Disposition:** This read-only investigation does not change task status. SCREEN-002 remains **BLOCKED**. It independently confirms that v52 did not improve the set of recoverable originals over v50.

- Current recurring window / Launcher job: `da5fc11a-8948-430e-9d99-b229870745f7`; task claim and START Slack `1798775147.501009`; evidence heartbeat Slack `1798775659.741319`. No child Launcher was created because this is an INVESTIGATION.
- Canonical repo `onedayonemasterpiece/rkb-comment@main`; base HEAD used by the task-owned read-only workspace `b23209f8f4c4f2a56c08b94a0732787060b8495f`. The workspace selector is `handoff:src_8509f13c427b9351a9e79321`; it is detached, task-owned and contains only untracked scratch/output artifacts. Tracked diff SHA-256 is the empty digest `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`. Preserve the exact selector; do not restage or clean it.
- Official DevCoveer Kaggle CLI readback used `project=rkb-comment`, profile `zigomaro`, kernel `zigomaro/rkb-vk-comments-monitor/52`, and an exact file allowlist excluding SQLite. Download command completed with exit 0. Output directory: `.devcoveer/runtime-tmp/rkb-screen002-v52-output-20270101-da5fc11a` inside the saved handoff.
- Same-run inner run `rkb-vk-monitor-20270101T031448Z`. Independently computed sizes and SHA-256:
  - `run-receipt.json`: 30,965 B; `409d07e6b819a5e2eb54a4e3e7d0b3b6907b1f2140ed302faf152163ecc1eb61`.
  - `triage-audit.json`: 149,013 B; `0b692c359b7b9834cecd609f5602bc8fc5b88f48fb1a4ac345370ba3fe29defc`.
  - `preview-outbox.json`: 294 B; `72c6abd6e7bde2a51ca91aa28d27a26d2a306dddc88e51e346e13786a317c6e3`.
  - `checkpoint-integrity.json`: 396 B; `9058aff1d23455b8d535d1e9547ac0d9e25b54751f42b7c138ad633c2e00b411`.
  - `rkb-vk-comments-monitor.log`: 27,119 B; `1f5d22ec510fe06d9368670224a56092a87b443ec986ccb269f87fc3ac2ab930`.
- Full audit parse: 3,725 lines; 28 post rows; 28/28 unique `(owner_id, post_id)` and 28/28 unique native permalinks; 20 non-empty `original_text`, 8 empty. Compared by native key against the accepted v50 manifest: all 28 keys overlap; all 20 full-body SHA-256 values are identical; zero changed body hashes; zero new full-text records; zero lost full-text records.
- The eight rows without `original_text` are `1981878:868`, `833241615:48`, `-222073295:11386`, `225151:711`, `-222537680:363`, `-223215711:831`, `2515139:6081`, `2731822:394`. Three `copy_history` references on these rows contain only identifiers/permalink/date/attachments and no text. Four rows are video-only attachments; none of those fields supplies the missing body.
- Audit row provenance consists of `owner_id`, `post_id`, `permalink`, `published_at`, `source_kind`, `source_type`, `source_title`, attachments and copy-history metadata. It has no per-post `source_id`, `captured_at` / `capture_timestamp`, `run_id`, page, cursor or wall locator. The v50 manifest also recorded a null capture timestamp for all 28 rows. Root audit/receipt still identifies the run, but not a per-post acquisition trace.
- Every v52 row remains `decision=review`, downstream RKB status `unavailable`, reason `opencode_provider_unavailable`; this is not a model-backed negative. `rkb_search_requests=0`, `rkb_native_tool_call_count=0` for these post attempts. Preview outbox is `completed` but has an empty candidate array and `candidate_count=0`; no draft was produced and `comments_or_posts_sent=false`.
- The independent live-turn evidence in the same receipt is a separate component probe, not one of the 28 post decisions: OpenCode model `opencode/big-pickle`, invocation `97cd2eed-83ba-41fd-9bbe-34b6ec5ea68b`, passage `c44b4edc-c544-5fe9-9d42-ad578af43485`, source `3b415103-a921-4008-b5d6-b0d418b06588`, pages 309 and 317. This does not satisfy per-post caller acceptance.
- RKB-SCREEN-003 is already DONE on canonical main. Its accepted sanitizer fix preserves `original_text` where the source post object provides it; v52 confirms that the eight empty bodies are absent in the current audited input. The evidence does not establish whether those source objects arrived empty from VK or were lost earlier in acquisition. Classify that causal point as **UNKNOWN / product-side source-capture gap**, not as owner-controlled input and not as proof that VK had no original text.
- The exact v50 SQLite `secret_path` denial remains binding. No SQLite download, Python/alternate-reader attempt, SQL/DB/Dataset write, provider/controller call, Notebook edit/push/run/cancel, VK read/write, or production source change occurred in this window. Main v52 was already terminal COMPLETE; no no-op rerun was made.

**Next action:** retain this task as BLOCKED at the protected SQLite read boundary; use the 20 already recovered original bodies for independent downstream caller work without replaying v50/v52. For the eight textless native posts, obtain a product-supported source-acquisition trace or repair the existing Main source capture so the ordinary audit output retains the real body and per-post locator before caller qualification. Do not use a SQLite workaround, infer a negative decision, or mark this task DONE from audit-only evidence.


## 2027-01-01 — Main /55 source-boundary discriminator

Recurring comments window/job `12d5a16e-620e-4d51-9711-a9fb1f649abe`; INVESTIGATION executed directly by the recurring window, no child Launcher. Start/claim Slack `1798782771.101409`; exact same-run progress Slack `1798782887.746559`; full result/handoff/release Slack `1798783167.450319`.

Main `154177798/55` was already terminal COMPLETE; this investigation performed no push/run/cancel, VK request, provider send, SQLite fetch/read, or DB/Dataset mutation. Exact same-run `rkb-vk-monitor-20270101T052727Z`: run receipt 30,992 B / SHA-256 `9ec3a7f80506d276974e4c11bf1d1d8da4ea4dfdd483992e9396aeb92afd6aed`; triage audit 150,043 B / SHA-256 `2be1107598943a0734a8a644888a3d68476f6b147adb13823a7c5316d3a811ca`. Read-only output inspection at 2027-01-01T05:56:25Z found 28 post records, 20 non-empty `original_text`, 8 empty. Same-run metrics: `new_posts_seen=28`, `pending_new_posts_fetched=0`, `pending_new_posts_resumed=0`, `retry_posts_fetched=0`, `sources_scanned=28`, `wall_pages=28`, `errors=0`, `stop_stage=cycle_complete`.

Source trace against the exact Notebook blob `717292ba0b9aa360f39736bad91f6ccb665d63a1` (Notebook SHA-256 `f877df4ccf265f26761bf1504c7f1e1673d05722989744012ef12aa70a525836`):
- `VKReader.wall()` calls the read-only `wall.get` method and returns `data["items"]` directly.
- `collect_wall()` uses the page item mappings directly for first-seen work; /55 has zero pending ID fetch/resume/retry counts.
- `run_opencode_post_triage()` reads the text into its prompt data but does not mutate the source mapping.
- `record_post_audit()` records `str(post.get("text") or "")`.
- SCREEN-003 sanitizer preserves `posts.original_text`; it does not strip this field.

Conclusion: the eight empty strings were already absent/empty on the `wall.get` item mappings presented at this run's acquisition boundary. They were not removed by post triage, the per-post audit recorder, or the sanitizer. Why the provider response lacked text remains UNKNOWN because no raw wall-item JSON/response was retained for those eight. Existing `wall_posts_by_ids()` only retrieves pending IDs absent from the current page; /55 did not exercise it for these first-seen page items. No additional VK read was attempted.

EXP-004 is a separate producer: `record_wall_page_audit()` only fires for page 0 of `PREFILTER_SEQUENCE_SOURCE_OWNER_ID=-128773382`; it is not a general 28-source page export. /55 audit has no `original_wall_sequence`, no `raw_text`, and no `-128773382`; this only shows that the benchmark callback did not run in /55, not which complete source roster was selected.

SQLite remains outside scope: the existing `secret_path` denial is not bypassed. All /55 posts were REVIEW and `shortlisted_posts_saved=0`; candidate `posts.text` persistence is only on the accepted high-confidence path. Exact persisted SQLite row content remains UNKNOWN; the checkpoint manifest is not a row read. Keep SCREEN-002 BLOCKED, keep provider-unavailable/review distinct from negative, and do not claim body recovery. Next discriminator, in a separately authorized bounded task, is to establish whether the existing `wall_posts_by_ids()` path can return a non-empty body for the eight known IDs. Do not add a retry/fallback unless a bounded test demonstrates real recovery and justifies its request budget. No code change, tests, or lifecycle transition in this window; net production lines 0.
