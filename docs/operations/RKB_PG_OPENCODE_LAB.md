# RKB PostgreSQL + OpenCode Isolated Lab

**Status:** approved as a bounded engineering track inside the existing `rkb-comments` goal. This document authorizes design and implementation of an isolated test Notebook; it does not claim that a kernel, Dataset, restore, or successful run already exists.

## 1. Purpose

The main monitor Notebook has remained unable to provide candidate-level local RKB evidence: the latest evidence records planned query intents but **0 actual direct OpenCode→local-search tool invocations, 0 PostgreSQL executions and 0 passages**. Its current path either leaves `RKB_LOCAL_SEARCH` unbound or fetches passages in Python before OpenCode sees them. The lab tests the intended simpler architecture: download the published RKB PG Dataset, start a local PostgreSQL snapshot, implement the existing RKB search contract as a local CLI, and let OpenCode invoke that CLI as a local custom tool. No in-Notebook MCP server, controller-issued mount attestation or full operation-journal replay is needed for this read-only snapshot experiment.

Debugging this contract only inside the full monitor+crawler Notebook is too slow and couples PG experiments to VK intake, monitor state, crawler quotas, model quotas and the whole run receipt.

The lab isolates the PG/OpenCode consumer path so that each small iteration tests one part of the end-to-end contract on deterministic synthetic or retrospective fixtures.

## 2. Kernel and data boundary

Use one separate, private Kaggle Notebook/kernel for the lab: `zigomaro/rkb-pg-opencode-lab`. The existing monitor kernel remains unchanged. The account has five parallel Kaggle slots: independent kernels may run simultaneously within that capacity. An active BGE or monitor run is not by itself a blocker for the lab.

The existing Dataset `zigomaro/rkb-pg-checkpoints` is the input source (Kaggle CLI currently reports it READY). Its inventory includes `base-manifest.json`, `pg-<sha>.blob`, `source-control.json`, and a separate large `journal-control.json`. Read the manifest first and download only the files needed to open the base PostgreSQL snapshot. Do not download or replay the operation journal merely to make the lab start; include it only if the manifest proves it is required to make the base backup readable. Record the Dataset version, chosen file names, byte sizes and SHA-256 values.

The lab Notebook must contain **no** VK API client, monitor, crawler, profile/community roster, posting/commenting path, Preview/outbox side effect, or production monitor SQLite. It is not a second production pipeline.

Create the synthetic gold corpus inside the disposable local PostgreSQL fixture (or use the existing guarded PG17 fixture in CI); do not publish another Dataset just for Stage A. Include fixed source/passage IDs and labels for direct support, contextual-only, incidental, unrelated, contradictory/ambiguous and no-support/abstention. Then query the downloadable RKB snapshot as a separately labelled retrospective corpus. If the snapshot predates recent imports, state its timestamp/coverage and keep newer pages UNKNOWN/NOT IN SNAPSHOT, never `not_found`.

Restore or unpack only into the Notebook's disposable local PostgreSQL data directory. The downloaded Dataset and any production RKB source remain read-only. Query the local snapshot using a read-only DB role.

## 3. Required end-to-end path

The lab succeeds only when this path works inside one lab Notebook run:

1. Use the official Kaggle CLI/API to inspect Dataset `zigomaro/rkb-pg-checkpoints`, read `base-manifest.json`, select the base snapshot files and download those files to the Notebook. Do not require a separate native mount-observation capability: this is an ordinary Dataset download, not a controller restore handoff.
2. Verify downloaded byte counts and SHA-256 against the manifest/provider file inventory. Record exact Dataset version, snapshot time, schema/database generation if present, and coverage. Skip `journal-control.json` unless the base manifest explicitly requires it for opening the base snapshot; do not replay recent operation journals as a lab prerequisite.
3. Inspect the declared backup format and use its matching local restore procedure. Verify backup integrity (`pg_verifybackup` when it is a physical base backup and the format supports it), start disposable PostgreSQL/pgvector, and record PG version, cluster identity, schema readiness, restore result and resource use. If the published base is not independently startable without journal replay, report the exact missing file/format dependency; do not invent a successful restore.
4. Create and run the versioned synthetic gold fixture against the real existing RKB search SQL/driver. Assert exact retrieval candidate IDs, source IDs, locators, scope and completeness separately from semantic labels. The DB retrieval test does not itself assign semantic relevance.
5. Load the pinned BGE-M3 model/dependencies required for dense retrieval; verify model identity, dimensions, device, memory/disk cost and deterministic query encoding. Keep a lexical-only diagnostic path distinct from a full hybrid-search PASS.
6. Implement a full local RKB search CLI over the downloaded PostgreSQL snapshot. Match the existing RKB search contract: lexical + dense/BGE retrieval and fusion, filters/source scope, ranking and top-k/candidate budget, exact provenance, source/passage IDs, bibliography/locators, bounded excerpts/continuations, incomplete status and abstention, plus useful readiness/error diagnostics. Reuse existing SQL/search code and query semantics; do not create an alternate toy search implementation.
7. Expose that CLI to OpenCode as a **local custom tool**, not MCP. Use OpenCode's in-process custom-tool/plugin mechanism (for example a tool under `.opencode/tools/`) to validate arguments and invoke the local CLI with bounded input/output and timeouts. No MCP server, loopback HTTP endpoint, remote transport or second DB connection layer inside the Notebook. OpenCode itself must decide when to call the tool; Python prefetch before `opencode run` does not count.
8. Run OpenCode with Web Search disabled and Web Fetch denied. Capture each model tool-call ID, query/arguments, CLI invocation/exit, PG SQL execution, returned passage/source IDs, locator, excerpt, relation, completeness, latency and errors. The call ledger must reconcile end-to-end.
9. Produce grounded answers with source/passage citations; distinguish direct, contextual-only, incidental overlap, unrelated, ambiguous and insufficient support. Abstain when the available snapshot or returned evidence cannot support the claim. Persist a compact reproducible receipt and full call ledger with all source/tool/model/fixture pins.

No invented Dataset state, mocked success represented as a live tool call, Python-prefetched evidence, external ChatGPT MCP substitute or Web Search/Web Fetch fallback.

## 4. Staged implementation and acceptance

### Stage A — deterministic retrieval and judgement fixture

Extend the existing guarded disposable PG17/pgvector fixture with a small deterministic synthetic corpus and versioned gold manifest. The DB regression asserts candidate-set/source/page IDs, scope, provenance, read-only transaction and completeness. Semantic labels (direct, contextual, incidental, unrelated, ambiguous, no-support) and expected actions (grounded, contextual-only, ambiguous, abstain) live in the manifest and are adjudicated at the later OpenCode stage, not inferred from similarity by SQL. Use a fixed test vector/encoder stub for Stage A only; make no BGE claim.

**Exit:** current-head PG fixture tests pass; manifest and expected cases are versioned; at least one incidental/unrelated-only query abstains; bounded/incomplete retrieval is never promoted to corpus-wide `not_found`.

### Stage B — download and open the published PG snapshot

Download `zigomaro/rkb-pg-checkpoints` through the authenticated official Kaggle CLI/API from inside the lab Notebook. Inspect the base manifest and exact file inventory; fetch only the base snapshot files needed for local PG startup. Do not require `journal-control.json` replay or same-run Dataset mount attestation for this read-only lab. Validate the selected bytes and open the database locally.

**Exit:** a disposable local PostgreSQL/pgvector instance starts from the downloaded base snapshot; its DB/schema identity, snapshot time, source coverage, read-only query path, backup validation and resource usage are recorded. Recent imports missing from the base snapshot remain explicitly outside its coverage.

If the base manifest reveals a genuine dependency on another artifact, download that artifact only and explain why it is required. Do not turn the full recent operation-journal replay into a default prerequisite.

### Stage C — full local CLI and direct OpenCode tool use

Implement the local RKB CLI by reusing the existing RKB query/SQL implementation. Add a local OpenCode custom tool that invokes this CLI; no MCP server or network endpoint. Exercise real CLI calls against the restored PostgreSQL, including filters, direct/contextual/no-support queries, bounded results, unavailable DB, malformed arguments, timeouts and read-only denial.

**Exit:** the OpenCode tool-call ledger reconciles to exact CLI invocations, executed SQL and returned source/passage IDs. A Python-side search before OpenCode is not accepted as a tool call. All write attempts are denied and no web tools are used.

### Stage D — evidence quality and weighted answer

Use synthetic and retrospective gold cases to evaluate retrieval and answer quality. Preserve ranking score components (lexical, vector and supported metadata); do not invent an opaque confidence score. The answer weighs evidence, distinguishes direct from contextual support, identifies incidental/unrelated passages, cites sources and abstains when unsupported.

Measure Dataset download time/bytes, PG startup time, BGE load time, peak RSS, CPU, disk, query latency, SQL count, passages returned and gold-set outcomes. Avoid paid inference; use permitted zero-cost models in the clean runtime.

**Exit:** positive, negative, ambiguity and abstention cases pass; resource costs are measured; the run is reproducible from pinned inputs.

### Stage E — minimal integration into the main monitor Notebook

Port only the validated local CLI and custom-tool wiring/config/tests into the main monitor Notebook. The main Notebook must independently download/validate its chosen snapshot, start its local read-only PG, invoke the local CLI through OpenCode tools, and record candidate-level passage receipts. Lab success alone never marks main PG READY.

**Exit:** an ordinary main monitor run produces real OpenCode→local CLI→PostgreSQL evidence for eligible candidates, with explicit snapshot freshness/coverage.

## 5. Ownership and cadence

### PG Lab hourly debug obligation

The Lab is one of the two independently tracked execution targets in [Experiment Flow Accountability §4a](EXPERIMENT_FLOW_ACCOUNTABILITY.md): main monitor kernel `154177798` and this existing Lab kernel `zigomaro/rkb-pg-opencode-lab` (ID `155273942`). The **PG Steward** remains accountable for advancing the Lab from diagnosis through a new source-pinned Notebook version, provider execution and terminal evidence. More than 60 minutes without a confirmed new-version run on this kernel triggers `[HOURLY DEBUG ALERT]` and makes the Lab the PG workstream's immediate priority.

When the Lab is overdue, this is a binding P0 priority for the PG Steward and every successor—not merely a reminder or a status item. It outranks unrelated FQO audits, FIOO rotation and general review unless that work directly removes the Lab's exact next-launch blocker. A 45-minute PG evidence heartbeat or a specialist rotation must not be used as a substitute for the overdue Lab execution. Each 10-minute window must take a concrete launch-directed action; once a genuinely changed, tested and guard-valid Lab Notebook is prepared, make the real push attempt in that window through the existing authorized Kaggle path. If it cannot be dispatched, preserve the exact failing stage/error/operation ID and one executable correction; the next window inherits this P0. The alert remains open until the exact improved Lab version is observed QUEUED/RUNNING.

A Lab iteration must not end at local source or fixture tests. It must attempt the next improved Lab Notebook version through the existing authorized RKB Kaggle path, then observe that exact version to terminal and inspect its run-specific logs/receipts. The next iteration addresses the concrete runtime failure revealed. A new run is not counted from `kernels pull`, metadata/status polling, local tests or a pushed version that never reaches QUEUED/RUNNING. Do not issue a no-op push just to reset the hour.

Do not duplicate an ACTIVE/UNKNOWN run on this same kernel. Reconcile and observe the exact operation, prepare/test the next improved Notebook independently, and launch it as soon as the existing run is terminal and its inputs are valid. The isolated local snapshot consumer has no per-user RKB authorization requirement: do not introduce OAuth/bearer plumbing, person/provider/tenant mapping, `ReadAuthority`, `SharedReadAdmission`, user ACLs or controller-issued mount attestation. Its boundary is the selected snapshot + manifest/hash + database generation/base sequence/coverage; it connects over the local PostgreSQL socket as `rkb_reader` in a `REPEATABLE READ READ ONLY` transaction and reuses `fused_search`. Kaggle CLI authentication is separate and applies only to provider operations such as Dataset download and kernel dispatch through the existing `project=regional-knowledge-base` / profile `zigomaro` route. If that exact Kaggle operation fails, record its command/project/profile/stage/error and resolve that provider-path issue; never convert it into a local PG user-auth gate, copy credentials, change ACLs or substitute external MCP. This Lab cadence does not pause or serialize the independent main-monitor stream.

Before/after every PG Lab source/Notebook change, follow the `[CHANGE START]` / `[CHANGE RESULT]` registration fields in [Window Lifecycle and Execution Reliability §3a](WINDOW_LIFECYCLE_AND_EXECUTION_RELIABILITY.md). The handoff must identify exact worktree/branch/HEAD, changed paths, commit, test receipt, Notebook/source pins and exact kernel version/run/operation; untracked candidate code is not an accepted handoff by itself.



- The existing rotating **PG steward** is accountable for the technical PG/OpenCode result across lab and main Notebook. Delegating the implementation does not delegate away the result.
- The existing global driver manages experiment flow and chooses a free Kaggle slot. The account has five parallel slots; lab, monitor and BGE kernels may run simultaneously when slots and actual CPU/RAM/disk/network resources permit. A live unrelated run is not a global launch blocker. Reconcile an UNKNOWN outcome only before repeating the same kernel/version/side effect.
- Other windows can independently review fixtures, the local Dataset/backup format, PG query parity, BGE resource profile, OpenCode custom-tool wiring, or gold-set outcomes. Use the existing canonical Slack thread and current Worklog/Handoff; no new channel or registry.
- Lab iterations have their own kernel version, run ID and receipts. Keep writes to shared Dataset versions and source files conflict-free; do not overwrite a kernel or Dataset another worker is modifying. No artificial one-run global serialization.
- Main monitor freshness remains important, but it does not reserve all account capacity. Run independent lab work in another slot and compare priorities based on useful value and actual resource contention.
- Do not create a permanent second scheduler, lane, service, DB, queue, watchdog, role registry or independent project.

## 6. What lab results do and do not prove

| Evidence | What it proves | What it does not prove |
|---|---|---|
| Synthetic fixture + local PG query | query SQL, candidate IDs, scope and provenance on known data | real RKB corpus freshness or answer quality |
| Official Dataset download + manifest/hash + local PG startup | the selected published snapshot is usable and its coverage is known | pages/operations newer than that snapshot |
| OpenCode custom tool → local CLI → PG SQL → passage IDs | the model actually invoked the local RKB search implementation | main monitor wiring |
| Gold-set grounded answers + abstention + performance receipts | lab retrieval/answer quality and measured resource profile | production main monitor acceptance |
| Ordinary main monitor run with local CLI/tool/PG receipts | candidate-level local RKB evidence in the main consumer | future runs without ongoing regression checks |

The production PG workstream remains **NOT READY** until the main Notebook independently demonstrates its local PG/CLI/OpenCode path on its configured snapshot and produces candidate-level passage receipts. Missing recent pages are UNKNOWN/NOT IN SNAPSHOT, not `not_found`.
