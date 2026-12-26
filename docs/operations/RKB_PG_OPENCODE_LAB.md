# RKB PostgreSQL + OpenCode Isolated Lab

**Status:** approved as a bounded engineering track inside the existing `rkb-comments` goal. This document authorizes design and implementation of an isolated test Notebook; it does not claim that a kernel, Dataset, restore, or successful run already exists.

## 1. Purpose

The main monitor Notebook has remained unable to provide candidate-level local RKB evidence: the latest evidence records 21 planned query intents, **0 actual local OpenCode tool invocations, 0 PostgreSQL executions and 0 passages**. The production Notebook's `RKB_LOCAL_SEARCH` binding is intentionally unbound because the consumer path still lacks a supported, independently verifiable same-run Dataset mount identity/pin and native restore composition.

Debugging this contract only inside the full monitor+crawler Notebook is too slow and couples PG experiments to VK intake, monitor state, crawler quotas, model quotas and the whole run receipt.

The lab isolates the PG/OpenCode consumer path so that each small iteration tests one part of the end-to-end contract on deterministic synthetic or retrospective fixtures.

## 2. Kernel and data boundary

Use one separate, private Kaggle Notebook/kernel for the lab. Provisional slug: `zigomaro/rkb-pg-opencode-lab` (confirm availability/ownership before creation). The existing monitor kernel remains unchanged.

The lab Notebook must contain **no** VK API client, monitor, crawler, profile/community roster, posting/commenting path, Preview/outbox side effect, or production monitor SQLite. It is not a second production pipeline.

Initial fixture:
- a small, version-qualified private Kaggle Dataset containing a reproducible synthetic PostgreSQL backup and a compact corpus fixture;
- known document/source IDs, pages/locators, regions, dates and expected relationships;
- direct-support, contextual-only, incidental, unrelated, ambiguous and no-support cases;
- expected answers and explicit abstention cases (a synthetic v18-like gold subset may be used).

After synthetic acceptance, add a separate read-only/retrospective fixture derived from a deliberately small, authorized RKB sample. Do not start by repeatedly downloading the full multi-gigabyte production corpus. The actual `zigomaro/rkb-pg-checkpoints` Dataset may be tested only after its exact version, size, manifest, restore format, access and resource budget have been verified. Historical mention of a Dataset version is not proof of an actual mount in a given run.

Restore may write only into the Notebook's disposable local PostgreSQL data directory. The source Dataset and production RKB database remain read-only; use a read-only `rkb_reader`-equivalent role for query execution.

## 3. Required end-to-end path

The lab succeeds only when the following path works **inside the same lab Notebook run**:

1. Resolve and attach the exact version-qualified private Dataset input.
2. Record an authentic observation of the Dataset actually mounted in this kernel/run, bound to Dataset ref, version, Notebook version and run ID. A download ticket, current Dataset metadata, a path alone or an inferred version is not mount attestation.
3. Verify the downloaded/mounted bytes against the exact manifest/size/SHA-256. Run the native PostgreSQL backup verification (including `pg_verifybackup` where the format requires it); record version, cluster identity, schema/journal readiness and restore logs.
4. Restore the backup to disposable local PostgreSQL, start the pinned server/pgvector build and verify it is ready. Keep the corpus/query role read-only.
5. Load the pinned BGE-M3 model and dependencies required by the real consumer; verify model identity, dimensions, device, memory/disk cost and deterministic embedding/query behavior.
6. Expose actual PostgreSQL search/query tools directly to OpenCode running in this Notebook. A Python wrapper that prefetches passages and merely returns them to the model is **not** evidence that OpenCode called local PG tools.
7. Invoke OpenCode with Web Search disabled and Web Fetch denied. Capture every real tool invocation, tool name, invocation ID, SQL/query, PG execution, returned passage/source IDs, locator/page, relevant excerpt, score components, latency and error.
8. Produce a grounded answer that distinguishes direct support, contextual-only support, incidental overlap, unrelated evidence, insufficient evidence and unavailable/incomplete retrieval. For each factual claim cite the returned source/passage ID and locator. Abstain when the fixture does not support a claim.
9. Persist a compact, reproducible run receipt and full call ledger, plus exact fixture/Notebook/module/model pins.

No invented mount identity, no fabricated controller capability, no mocked success represented as a live tool call, no external ChatGPT MCP substitute, and no Web Search/Web Fetch fallback.

## 4. Staged implementation and acceptance

### Stage A — deterministic retrieval contract

Build the minimal synthetic corpus and gold cases. Verify schema, pgvector indexes, expected source/page IDs, direct/contextual/incidental/no-support classifications and explicit abstention. Add unit tests for query/result contracts before using Kaggle resources.

**Exit:** deterministic tests pass; fixture manifest and expected results are versioned.

### Stage B — Dataset attach, provenance and native restore

Create/publish the small versioned synthetic backup Dataset and the isolated lab kernel. From a real lab run, obtain the true same-run mounted-Dataset observation; bind it to the exact Dataset ref/version, Notebook version and run ID. Verify bytes and native backup integrity; restore it locally.

**Exit:** run-bound pin is accepted by the existing native verifier; no fabricated capability or substitute observation; PostgreSQL/pgvector is query-ready and read-only.

If the same-run observation/restore contract cannot be obtained through the existing supported controller/consumer interface, stop at this precise boundary and fix that shared contract. Do not work around it by relabeling a native download or inventing a capability.

### Stage C — BGE + direct OpenCode tools

Load the pinned BGE-M3 build and use it to create/query embeddings against local PG. Register the actual PG tools in OpenCode and prove real SQL/search executions, not a Python-prefetched adapter. Exercise retries, timeouts, unavailable DB, malformed tool arguments and read-only denial.

**Exit:** the raw OpenCode tool ledger reconciles with PostgreSQL execution logs and result passage IDs; all write attempts are denied; no web tools are used.

### Stage D — evidence quality and weighted answer

Use the synthetic and retrospective gold cases to evaluate retrieval and answer quality. Report the ranking transparently: preserve retrieval score components (e.g. lexical, vector and supported metadata signals) rather than inventing an opaque confidence number. The answer must weigh relevance and evidence strength, distinguish direct from contextual support, cite sources, identify limitations and abstain on unsupported claims. A high similarity score alone is not proof.

Measure cold/warm query latency, BGE load time, PG restore time, peak RSS, CPU, disk use, query count, passages returned and gold-set outcomes. Avoid paid inference; test only currently permitted zero-cost models in the clean runtime.

**Exit:** all required positive, negative and abstention cases pass; resource costs are measured; run is reproducible from pinned inputs.

### Stage E — minimal integration into the main monitor Notebook

Port only the smallest validated adapter/wiring/config/test pieces. Do not copy the whole lab Notebook or introduce a second search architecture. The main monitor Notebook must independently pass its own same-run Dataset observation/pin, native restore, BGE, actual OpenCode→local-PG tools, source-isolation and candidate-level passage receipt gates.

**Exit:** the main Notebook produces real candidate-level local PG evidence during an ordinary monitor run. Lab success alone never marks production PG READY.

## 5. Ownership and cadence

- The existing rotating **PG steward** is accountable for the technical PG/OpenCode result across both lab and main Notebook. Delegating the implementation does not delegate away the result.
- The existing temporary global driver owns end-to-end experiment flow and chooses a safe run slot; this is not a new role or a new Task Launcher lane.
- Other windows can independently review fixtures, the upstream mount/restore contract, BGE resource profile, OpenCode tool wiring, or gold-set outcomes. Use the existing canonical Slack thread and current Worklog/Handoff; no new channel or registry.
- Lab iterations have their own kernel version, run ID and receipts, but share the project's safety rule: **at most one active/unknown Kaggle execution across the main monitor and lab combined**. Do not start a lab run while the monitor run is active/unknown, or vice versa.
- Main monitor data freshness remains the primary product flow. Do not let an open-ended lab block a safe monitor iteration: the flow owner alternates finite lab experiments with main monitor runs based on freshness, readiness and actual value. Each lab run needs one explicit hypothesis and a testable exit condition.
- Do not create a permanent second scheduler, lane, service, DB, queue, watchdog, role registry or independent project.

## 6. What lab results do and do not prove

| Evidence | What it proves | What it does not prove |
|---|---|---|
| Synthetic fixture + local PG query | query/restore mechanics on known data | real RKB content quality or same-run production mount |
| Real versioned Dataset + run-bound lab observation + native restore | supported provenance/restore path in the lab consumer | main Notebook wiring |
| BGE + actual OpenCode PG tool call + reconciled PG execution + passage IDs | end-to-end lab consumer mechanics | candidate-level integration |
| Gold-set grounded answers + abstention + performance receipts | lab retrieval/answer quality and measured resource profile | production PG READY |
| Ordinary main monitor run with its own mount/restore/tool/passage receipts | production consumer acceptance for that run | future runs without ongoing regression checks |

The production PG workstream remains **NOT READY** until the main Notebook independently satisfies its existing acceptance contract. Lab runs must never relabel pending/unavailable candidates as `not_found`.
