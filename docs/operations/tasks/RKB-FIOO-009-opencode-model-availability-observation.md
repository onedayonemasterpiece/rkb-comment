# RKB-FIOO-009 — Qualify OpenCode model availability across normal Main run contexts

**Task ID:** `RKB-FIOO-009`  
**Problem Key:** `inference.opencode.kaggle-egress-model-availability`  
**Task type:** `INVESTIGATION`  
**Priority:** `P0`  
**Status:** `READY`  
**Role sponsor:** FIOO  
**Parent:** `RKB-INT-001` (`product.single-runtime.dataset-postgres-shared-cli.native-callers`)  
**Related task:** `RKB-MAIN-004` (native OpenCode tool contract; supporting-code acceptance only)  
**Canonical repository:** `onedayonemasterpiece/rkb-comment`, default branch `main`.

## Owner-visible outcome

The required OpenCode caller must be able to complete a real model-originated RKB tool call in the integrated Main runtime and return actual Dataset-backed passages, source IDs, page locators and provenance to that same model turn. A provider-region failure observed in one Kaggle run must remain a run-scoped observation until enough ordinary product-run evidence supports a stronger conclusion. The investigation distinguishes model-catalogue presence, per-run provider availability, native tool-call execution and actual RKB CLI result; these are separate facts.

## Current owner interpretation — 2026-12-30

The owner clarified that OpenCode has run on prior occasions and the `RegionError` first appeared in this observed run; Kaggle execution may originate from different egress IPs. Therefore one `403 RegionError` is **not** a permanent/global block and must not be used to close or permanently exclude OpenCode. Preserve the observed failure exactly, but do not infer a stable country/model prohibition from one run. Treat egress variation as a hypothesis unless an existing non-sensitive runtime receipt exposes more context. Do not collect raw IP addresses or add IP logging.

The Main default runtime remains kernel `154177798`. Do not repeat the failed `/40`, run a no-op Notebook, or create standalone provider probes merely to accumulate attempts. Record observations only from normal value-bearing Main product cycles that are already justified by a real product change or routine operation.

## Evidence at task creation

- Main `zigomaro/rkb-vk-comments-monitor` / kernel `154177798`, version `/40`, reached terminal `KernelWorkerStatus.ERROR` after one official Kaggle push. Exact Global Driver result: Slack `1798649853.680019`; preceding runtime/result evidence: `1798648946.114529` and `1798649032.450189`.
- The same `/40` run attached `zigomaro/rkb-pg-checkpoints`, opened PostgreSQL 17.11 with `default_transaction_read_only=true`, completed a read-only SQL inventory (83 rows) and emitted `RKB_MAIN_SHARED_CLI_READY`. Dataset/DB mutations were 0. This separates the actual failure from Dataset/PostgreSQL startup.
- The observed stop was OpenCode v2.7.0 selecting `opencode/big-pickle`, followed by HTTP 403 `provider.auth / RegionError: This model is not available in your country`. The same-run log is 29,169 bytes, SHA-256 `ab307de560ba7c4cd5938d006059af1c603378e8bd28cdd9103186073e185321`. No `rkb.local-search-result`, real passage, source ID, page locator or same-turn provenance was emitted.
- The exact `opencode-model-inventory.json` is 165,191 bytes, SHA-256 `ec635f3aca43dbaf5eee1550265fb266b697c09062f15de432d6b2216d96b8ce`. Its catalogue entries are not runtime-success evidence.
- The existing shared CLI copied in `/40` was 9,262 bytes, SHA-256 `f817f36a0be4e9727758c56cc7cf1ce3410c2d8bdaa64e4762158734e844fb23`. CLI initialization is not a same-turn search result.
- SQLite bytes/hash were denied by the supported `secret_path` boundary and remain UNKNOWN. Do not retry through alternate routes or bypass the denial.

## Primary questions and hypotheses

1. Is the observed 403 specific to the selected model/request and that run's egress context, or does it recur on other ordinary Main runs?
2. Which already-connected OpenCode text models are free and advertise native tool calling, and which of them have actual per-run success evidence?
3. Does a successful model response reach the existing native RKB tool handler, invoke the adjacent shared CLI, and return correlated real passages to the same turn?

Hypotheses to retain separately:
- **H1 — run-context variation:** provider availability differs across Kaggle egress contexts; a subsequent ordinary run can succeed without any product code change.
- **H2 — model-specific restriction:** `big-pickle` is restricted in the context of the observed request while another already-connected eligible model may work.
- **H3 — broader provider/region restriction:** multiple candidates fail in distinct ordinary Main run contexts.
- **H4 — failure after provider acceptance:** a model request succeeds but the native tool callback or shared CLI fails later. This must not be conflated with a provider 403.

A catalogue entry, a connected flag, a free label or a tool-call capability flag is not a successful request and does not establish region availability.

## Bounded investigation

1. Read the current Main run receipts/log and existing OpenCode model catalogue through supported read-only surfaces. Record exact model ID, catalogue status, free/tool-call flags, provider-connected field, verification timestamp and any runtime-health counters that the source actually exposes.
2. Build a small evidence matrix keyed by exact ordinary Main kernel version/run. Classify each observation as catalogue-only, provider rejected, provider response accepted, native function call observed, CLI invoked, same-turn CLI result returned, or full passage/provenance acceptance. Preserve UNKNOWN for unexposed egress details.
3. Recommend the best already-connected, free, tool-capable candidate for the next justified Main product-bearing run, with the strongest counterargument and exact discriminator. Candidate order is a recommendation, not an availability claim.
4. When a later ordinary Main value-bearing cycle naturally occurs, append its exact run/version/model/result and same-run output references. One success proves only that candidate worked in that observed context; one failure does not establish global unavailability. Continue accumulating observations only as normal product cycles occur—there is no fixed artificial sample count or repeat-only launch series.
5. Keep the product task graph synchronized with actual evidence; this investigation does not own Main Notebook edits or the Main runtime.

## Safety and explicit non-goals

- No standalone or paid provider request, test reservation, direct-key use, secret inventory/read, shared-controller bypass or alternate API/provider route.
- No new retry, fallback, model-rotation, queue, timer, watchdog, health gate, state store, service, controller, transport, IP capture or recovery mechanism.
- No no-op/unchanged Kaggle run, repeated `/40`, cancellation or duplicate push. No new Main Notebook write or run is authorized by this INVESTIGATION task.
- No raw IP addresses, credentials or sensitive provider payloads in the packet/worklog.
- No SQL/DB/Dataset writes, VK writes, PR merge, deployment, destructive cleanup or dirty-worktree mutation.
- No claim of route acceptance from model catalogue metadata, a connected flag, provider COMPLETE alone, mocks or PG-Lab evidence.

## Acceptance and closure

- A source-backed matrix reconciles the exact `/40` 403 with the current supported model catalogue and clearly distinguishes catalogue presence from real per-run availability.
- Each naturally occurring, relevant Main run is recorded with exact kernel version/run locator, selected model, safe provider outcome, tool-call stage and same-run output references; missing fields remain UNKNOWN.
- A candidate is called **qualified** only after a real Main model-originated native tool call invokes the shared CLI and returns actual latest-Dataset-backed passages, source IDs, page locators and provenance to that same turn. Preserve the strict current controller/policy route and zero-write constraints.
- If no ordinary value-bearing Main run has occurred yet, keep runtime qualification open and identify the exact next product-generated observation; do not mark DONE or claim a permanent region block.
- Any future Main Notebook change, push/run/debug and same-run output readback remain under the separate INT-001/Global Driver task scope. FIOO remains sponsor/accountability owner; this task executor does not take the FIOO role.

## Initial candidate assessment — before execution claim

The current DevCoveer catalogue exposes `opencode/mimo-v2.6-flash-free` and `opencode/deepseek-v4.1-flash-free` as free, tool-call-capable candidates; their runtime health and actual Main/Kaggle regional availability were not yet verified at this packet revision. `opencode/big-pickle` is the model observed failing in `/40`. Re-query the catalogue after the task claim and record the actual response fields; do not promote a candidate based only on this initial read.

## Execution and continuity

This is an `INVESTIGATION`: perform read-only research directly in the recurring tasks window; do not dispatch a child Launcher job. Claim only this task's packet/evidence scope after confirming no fresh task-specific writer. Preserve the exact Launcher window/job and Slack claim/result references in the registry and packet. Keep the task lane open until ordinary Main evidence proves the same-turn route or a concrete supported capability boundary is established.
