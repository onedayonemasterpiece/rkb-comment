# RKB-INT-002 — Read back the current Main run and localize the measured same-turn search failure

**Task ID:** RKB-INT-002  
**Problem Key:** `product.single-runtime.dataset-postgres-shared-cli.native-callers`  
**Parent:** [RKB-INT-001](RKB-INT-001-single-runtime-main-dataset-cli-convergence.md)  
**Task type:** INVESTIGATION  
**Priority:** P0  
**Status:** NO_CHANGE — terminal readback completed; no internal PG/shared-CLI/fused-search repair is justified by the measured run. Parent RKB-INT-001 remains open.  
**Role sponsor:** Global Driver / Product Value Owner  
**Execution mode:** analysis/readback in the existing parent Main operation; no implementation child or new Launcher dispatch.  
**Canonical repository:** `onedayonemasterpiece/rkb-comment`, default branch `main`.

## Outcome

Produce one evidence-backed terminal readback of the already-running Main `154177798` operation and determine whether the candidate returns real RKB evidence through the native OpenCode tool in the same model turn, while preserving read-only PostgreSQL and monitor/checkpoint progress. If it does not, identify the first measured failing stage and the cheapest distinguishing next action. Do not assume the previous `/42` timeout is the current run's result.

## Current baseline and live boundary

- Latest read-only official CLI call in the current window: `kaggle_cli(project="rkb-comment", argv=["kernels","status","zigomaro/rkb-vk-comments-monitor"])`; returned exit 0, project `rkb-comment`, cwd `/home/dev/projects/rkb-comment`, profile `zigomaro`, status `KernelWorkerStatus.RUNNING`.
- Existing candidate in the already allocated handoff `src_c4564d75bd084a8e02435924`: Notebook/release copy 413,740 bytes / SHA-256 `f221cbbe8a1e2f5e521bac337b07748e96fdd173a716b01f17d3cbb3e551856b`; metadata 770 bytes / SHA-256 `de298aec2a8ab3e1704556b12306fcc6c50aa87f8f8a6e66fd5a095f42a0a8ed`; Dataset `zigomaro/rkb-pg-checkpoints` attached; embedded CLI SHA-256 `9a03e8bb37c0b803533afc0ae29fa6437ee3cc030a94d52d8fa0b94b72d5ecd7`, Git blob `236dd52263ee7f2faa41af77bc7b4e9696f7ca3f`.
- Focused candidate checks already passed: operation `op_b5e85a326b5310f30d982ade`, pytest exit 0, 2 passed in 0.24s; pin correction operation `op_67ad9dbcb54d5002561ae09c`, exit 0. They prove source/pin diagnostics only, not live runtime acceptance.
- Main `/42` PG receipt SHA-256 `415d86e244085ba5c18626a2d1dba5688a83f6e33a05faa5ff8fed0cfd8a747c`: latest Dataset mounted, PostgreSQL 17.11, read-only default true, TCP disabled, 83-row read-only SQL inventory, DB and Dataset mutations zero.
- Main `/42` native OpenCode receipt SHA-256 `b36c3b4e1826aeda3996a205fffea43e37be96d05557173868fd16934f64c2d1`: invocation `c6f81730-4ef6-4973-ae57-024892510898` invoked `rkb_search`; correlated CLI response was `unavailable / TimeoutError / evidence=[]`. Missing provider/model attribution does not negate the correlated CLI invocation.
- The existing CLI uses an internal `fused_search` deadline of 2.0 seconds. Overall plugin/child readiness time may include BGE encoder startup before the child reports `ready`; do not equate total wait with the fused-search duration. Read the actual per-stage timings before assigning a root cause.

## Bounded work

1. Reconcile the existing Main operation to a terminal provider state using its original operation/request identity. A kernel-level status alone is not a terminal run receipt. Do not start a new operation.
2. Recover the exact request/push/operation/run IDs, version/source SHA association, terminal status, raw output names/bytes/hashes, logs and checkpoint. If any identity cannot be correlated, state the precise missing receipt and the supported read path; do not invent it.
3. Read the exact same-run PostgreSQL, CLI and native OpenCode receipts. Match invocation ID to the assistant/tool turn; verify actual passage text, source IDs, printed-page locators and provenance, or record the first exact failing stage.
4. Inspect the new `stage_timings_ms` fields per request. Separate pre-ready child/BGE startup from the 2.0-second `fused_search` budget and other CLI/provider/plugin stages. Attribute latency only from the actual correlated values.
5. Read the monitor's terminal checkpoint/outbox and required metrics from the same run; verify continuity and no reset/loss of existing progress.
6. Write a compact terminal readback to the canonical RKB Worklog and this packet's closeout section. Keep every unknown explicit.

## Non-goals and safety

- No push, run, cancel, restart, duplicate or retry of Main `154177798` while the current operation is active or uncorrelated.
- No edit of Notebook, shared CLI, OpenCode plugin, metadata, Dataset, PostgreSQL or schema in this task.
- No PostgreSQL/Dataset/VK mutation, provider request, secret inspection, credential/ACL change, PR/merge/deployment or new service/queue/controller/retriever.
- Do not repeat Dataset attachment, PG bootstrap, shared CLI integration or native OpenCode registration: these are already evidenced in Main `/42` and the current source candidate unless the current exact receipt disproves a specific part.
- Gemini/Gemma same-turn requests remain FIOO-008.
- Preserve the existing handoff and every dirty/untracked path. Do not switch, reset, stash, clean or recreate the workspace.

## Acceptance

- [x] Existing Main operation was read to terminal; `/43 ERROR` and `/44 COMPLETE` output receipt hashes map to one inner run. The missing push/request/source-SHA correlation is stated explicitly with supported read paths attempted.
- [x] Raw output, log and checkpoint files are read back with names, bytes and SHA-256 where available; the SQLite output SHA is explicitly identified as kernel-authored, not independently rehashed.
- [x] Dataset identity, PostgreSQL read-only state, shared CLI source pin and Dataset-backed OpenCode same-turn test result are matched to the same inner run/output bundle; exact provider assistant/tool identifiers remain UNKNOWN.
- [x] Startup/readiness is separated from the 2.0-second search deadline; the live Dataset test returned in 1,740.481 ms. The monitor's first observed failure was upstream provider inference; historical /42 timeout cause remains UNKNOWN.
- [x] Passage/source/page/provenance evidence is present in the standalone live test; the exact monitor query path and candidate increment are recorded as absent. Checkpoint input/output hashes and completed outbox are recorded without overstating semantic continuity.
- [x] No second Main operation or non-goal mutation occurred in this investigation.
- [x] Concrete disposition recorded: NO_CHANGE for internal search repair; no speculative implementation child.

## Closeout

## Sponsor closeout — 2026-12-31T01:05Z — NO_CHANGE for internal RKB search repair

The investigation has reached terminal evidence for Main kernel `154177798`. This closes the read-only investigation task's question; it does **not** accept the parent product outcome.

### Verified terminal evidence

- Authenticated official Kaggle CLI read for project `rkb-comment`, profile `zigomaro`, kernel `zigomaro/rkb-vk-comments-monitor`: current status `KernelWorkerStatus.COMPLETE`.
- Version-specific reads in the same supported CLI path reported `/43 = ERROR` and `/44 = COMPLETE`. The output folders named `run43-output` and `run44-output` contain matching run/PG/native receipt SHA-256 values and the same inner run ID `rkb-vk-monitor-20261231T003719Z`; treat them as one inner run/output bundle, not two completed monitor cycles. The kernel list reported `lastRunTime=2026-12-31T00:34:59.373000`. No authoritative push/request receipt was found that maps this terminal output to a specific submitted Notebook SHA.
- Candidate source read in the preserved handoff: Notebook 413,740 B / SHA-256 `f221cbbe8a1e2f5e521bac337b07748e96fdd173a716b01f17d3cbb3e551856b`; metadata SHA-256 `de298aec2a8ab3e1704556b12306fcc6c50aa87f8f8a6e66fd5a095f42a0a8ed`; embedded shared CLI 9,629 B / SHA-256 `9a03e8bb37c0b803533afc0ae29fa6437ee3cc030a94d52d8fa0b94b72d5ecd7`, Git blob `236dd52263ee7f2faa41af77bc7b4e9696f7ca3f`. Candidate SHA is verified locally in the handoff, but its association with the completed provider operation is **UNKNOWN**.
- Exact supported-path correlation attempts: official `kernels status`, version-specific `kernels status`, `kernels list` and allowlisted `kernels output`; read-only DevCoveer `recent_direct_ops` on both `rkb-comment` and the existing handoff; canonical active Slack thread and Worklog. These expose terminal status and outputs but no exact push/request/operation ID connecting source SHA → provider run. Do not infer this link from version number, folder name or equal output hashes.

### Output / checkpoint manifest

| Artifact | Bytes | SHA-256 |
|---|---:|---|
| `run-receipt.json` | 24,988 | `0d544adb0f048b5abcd2ac0d8e1106b829933336f3de1c2518474022665cd3e6` |
| `pg_direct_open_receipt.json` | 5,120 | `337423b8914aa7dcc915eb6d735b9ec745f7341d89e1d274fc26646477e5c85b` |
| `checkpoint-integrity.json` | 396 | `4fbbb925225b8734992e371a4118d0bf69ee646e04c541fd166c9cbf1e1cc4a7` |
| `rkb_opencode_native_tool_receipt.json` | 2,655 | `1ef77ba54637fc18aeec6d484481a5af086be79bd9639447d7ac8cacd1dda761` |
| `rkb-vk-comments-monitor.log` | 23,813 | `3506171c6a05a26530ed4dd43397116deff909d89a3f186d162ac0be0ad44fe1` |
| `triage-audit.json` | 105,058 | `f05b7ffde13337c78d167ad45d33c8e1c9a371acf968f7a50a8dadce54f0b684` |
| `opencode-model-inventory.json` | 162,542 | `e60f0cb911c78db0139e0587488ec85c081e7ddf25c5fee15a28eba850b43ad0` |
| `preview-outbox.json` | 294 | `d9fa1fb9c3ac36bfb6003cb49b6e8630d48a5557313c7260dd3c4eba02028d89` |
| `rkb_pg_search_cli.py` | 9,629 | `9a03e8bb37c0b803533afc0ae29fa6437ee3cc030a94d52d8fa0b94b72d5ecd7` |
| `rkb_opencode_native_tool_receipts.jsonl` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

Checkpoint receipt reports restored input SQLite 2,936,832 B / SHA-256 `2025075c7920a3027338a08b0d78cbf3becd3219bd32bd64cf3dd134360957bd` and output SQLite 3,203,072 B / SHA-256 `693a88ee4da9a9f2ac4d811fd12330e357fd43527b024dd094e9d1aeee28a464`. The output SHA is the kernel-authored integrity receipt; DevCoveer could not independently hash the binary. Outbox is `completed`, candidate_count=0, candidates=[]. Do not imply row-level semantic continuity from the integrity receipt alone.

### Dataset / PostgreSQL / shared CLI / OpenCode result

- Dataset `zigomaro/rkb-pg-checkpoints` was attached in Kaggle at `/kaggle/input/rkb-pg-checkpoints`. PostgreSQL 17.11 opened with `default_transaction_read_only=true`, TCP disabled; 83-row read-only catalog SQL inventory; 1,739 extracted files / approximately 9.31 GB; DB and Dataset mutations=0.
- Shared CLI source pin matches the above file hash/blob. Direct-open and shared CLI readiness passed. PG startup/read-only SQL was approximately 95 s; shared CLI ready approximately 132 s; whole monitor run approximately 905 s. These are startup/readiness/run durations, not the fused-search budget.
- Separate nested OpenCode v2.7.0 integration test ran the real `opencode run --standalone --format json --model opencode/big-pickle` command, with the live Dataset-backed CLI child. Test log: 2 tests passed / 0 skipped. The companion fake-CLI test is explicitly mock; the distinct live Dataset test is not a mocked model child.
- Live-test receipt: 4,302 B / SHA-256 `533aab9e0719411c70e38372f110a6351e037c2768a905ab0a404ae4fc75b37a`; invocation `81db189b-ae86-4406-8d7b-35dfab8de913`; model label `opencode/big-pickle`; OpenCode v2.7.0; Dataset `zigomaro/rkb-pg-checkpoints`; transcript SHA-256 `73f7e64cb8ad200e1965374aa153f3bbbb010a46363db25a20d92440519712d0`.
- The same-turn result returned passage `c44b4edc-c544-5fe9-9d42-ad578af43485`, source/document `3b415103-a921-4008-b5d6-b0d418b06588`, pages 309 and 317, title *Die Haupt- und Residenz-Stadt Königsberg in Preußen*, Karl Faber, 1840; additional evidence included pages 86. Search elapsed 1,740.481 ms (< existing 2.0 s fused-search deadline); `result_incomplete=true`, limitation `bounded_candidate_fusion_unverified`. Stage values: encode 949.471 ms, lexical 437.812 ms, dense 664.933 ms, hydrate 37.239 ms. They may overlap; do not sum them or overclaim complete fusion.
- The live-turn receipt retains only transcript SHA, not raw assistant message ID, tool-call ID, or resolved provider identity. Runtime log says `clean_signed_out`, API key not supplied and auth file not preexisting. This is evidence for an actual standalone OpenCode same-turn CLI result, but not the exact provider/tool-message attribution required by FIOO-009 / MAIN-008.

### Monitor path / first failing stage

- Inner run `rkb-vk-monitor-20261231T003719Z`, `created_at=2026-12-31T00:50:07.087604Z`, `stop_stage=cycle_complete`, module commit `79f4010ca709f190078fbb9fc2dd221c2682c672`.
- 28 posts seen/fetched/triaged; all 28 were mapped to `review / opencode_provider_unavailable` on `opencode/crux-alpha-free`. The same run's usage ledger: 49 attempts, 8 `inference_ok`, 1 `provider_free_limit`, 40 `inference_error`; 12 source and 28 post attempts were Crux errors. No safe provider response body / egress identity was retained; do not infer a permanent region block or change provider rotation/retry.
- Source sample: 20; 1 include / 4 exclude / 15 review. `candidate_count=0`; candidate queue claimed=0, pending before/after=50; no new sources. Monitor RKB plans=0, search requests=0, native tool calls=0, native evidence=0 and native receipt JSONL empty. Thus the monitor never reached RKB search; this is upstream of `fused_search` and is FIOO-owned. No filter change is justified without FQO's denominator-backed holdout.

### Hypothesis verdict / disposition

The RKB search path demonstrated a real Dataset-backed passage result in the standalone OpenCode v2.7.0 integration test, within the existing 2.0 s search budget. The Main monitor's first observed failure was upstream model inference unavailable before any RKB query was generated; the monitor did not exercise the search path in this cycle. The historical /42 TimeoutError is not reproduced by this same-run Dataset integration test, so its root cause remains UNKNOWN rather than attributed to BGE startup or fused_search.

**Disposition: NO_CHANGE for internal PG/shared-CLI/fused-search repair under RKB-INT-002.** No new child or Main run is warranted by this evidence. This does not close RKB-INT-001 or prove a provider-originated monitor call. Remaining UNKNOWNs: exact Kaggle push/request/operation ID → candidate Notebook SHA → provider run correlation; assistant message/tool-call/provider IDs for the standalone live turn; provider error body/egress identity; complete candidate-fusion quality; monitor candidate increment. Next owners/actions remain disjoint: Global Driver sponsors RKB-MAIN-008 verification; FIOO retains FIOO-009 provider availability and FIOO-008 Gemini/Gemma caller scope; FQO retains filter-quality acceptance. Overall `goal_done=false`.

- **Changed paths / tests:** no source, Notebook, plugin, SQL, DB, Dataset or VK changes; no new tests or Main operations in this investigation. Existing run44 test result above is read-only evidence.
