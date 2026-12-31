# RKB-INT-002 — Read back the current Main run and localize the measured same-turn search failure

**Task ID:** RKB-INT-002  
**Problem Key:** `product.single-runtime.dataset-postgres-shared-cli.native-callers`  
**Parent:** [RKB-INT-001](RKB-INT-001-single-runtime-main-dataset-cli-convergence.md)  
**Task type:** INVESTIGATION  
**Priority:** P0  
**Status:** OPEN — the exact Main kernel is still RUNNING; wait for its existing operation to reach terminal before final readback.  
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

- [ ] Existing exact Main operation is read through terminal; its exact provider run ID and source association are correlated, or the precise missing correlation is reported with the attempted supported read path.
- [ ] Raw output/log/checkpoint files are read back with names, bytes and SHA-256 where available; no missing artifact is interpreted as empty success.
- [ ] PostgreSQL read-only state, Dataset identity, shared CLI invocation and native OpenCode same-turn result are matched to this exact run.
- [ ] Per-stage timing separates startup/readiness from the internal search deadline; the first failing stage is identified from correlated evidence or remains explicitly UNKNOWN.
- [ ] Real passage/source/page/provenance evidence is present or the exact missing stage is recorded; monitor/checkpoint continuity is independently checked.
- [ ] No second Main operation or non-goal mutation occurred.
- [ ] A concrete disposition is recorded: parent accepted from this exact run; evidence-backed NO_CHANGE for further repair; or one narrowly scoped measured implementation child created. No speculative child ticket.

## Closeout

- **Terminal provider status / run ID / version:**
- **Source Notebook SHA / request / push / operation correlation:**
- **Same-run output manifest and hashes:**
- **PostgreSQL and Dataset read-only evidence:**
- **CLI invocation / native OpenCode message and tool ID:**
- **Stage timings / first failure / hypothesis verdict:**
- **Passages / source IDs / printed-page locators / provenance:**
- **Monitor / checkpoint / outbox continuity:**
- **Changed paths / tests:** none expected; this is read-only investigation.
- **Remaining UNKNOWNs:**
- **Disposition and next safe action:**
