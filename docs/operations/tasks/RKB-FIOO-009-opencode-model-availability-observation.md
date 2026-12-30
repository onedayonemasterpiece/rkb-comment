# RKB-FIOO-009 — Qualify OpenCode model availability across normal Main run contexts

**Task ID:** `RKB-FIOO-009`  
**Problem Key:** `inference.opencode.kaggle-egress-model-availability`  
**Task type:** `INVESTIGATION`  
**Priority:** `P0`  
**Status:** `IN_PROGRESS`  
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

## 2026-12-30 — task-window execution evidence

**Window/job:** `57860eec-1139-49b8-9140-8bf3dfae5362`  
**Task claim:** Slack `1798650330.398919` in thread `C0C8RT9JB2P` / root `1798468236.395289`.  
**Registry at claim:** main blob `f325e5ebc23354dba61731a736a653dabb9dd054`.  
**Packet at claim:** blob `27a06f753e029f7d710a98e61569d9e39d7f55fb`.  
**Elapsed time:** UNKNOWN; no reliable start/end pair was returned by the catalogue source.

### Chronological trace

1. **START / selection.** Selected this newly registered P0 INVESTIGATION because Main `/40` terminated at the OpenCode provider step and exact provider/model availability was now the earliest unresolved discriminator for the required OpenCode caller. RKB-INT-001 remained BLOCKED after the terminal /40 result. No repeat of /40 was considered.
2. **Ownership / executability.** The new task had no prior task-specific claim or writer. Global Driver had explicitly relinquished Main scope at Slack `1798649853.680019`. A separate FIOO sponsor-role holder started at Slack `1798650123.708029`; this window did not take that role and did not issue provider requests or touch Main. Task-only claim was posted at Slack `1798650330.398919` after the scope check.
3. **Read-only catalogue check.** After the claim, called the supported DevCoveer OpenCode model catalogue with both `verified_only=false` and `verified_only=true`. Both calls returned `status=ok`, `count=96`, `probesPerformed=false`, `verifiedAt=null`, and warning: `Inference-verification receipt is unavailable; live catalogs remain visible.` The `verified_only=true` response therefore did not provide a verified subset.
4. **Candidate matrix.** The catalogue reported these nine entries with `free=true`, `capabilities.toolcall=true`, `catalogStatus=active`, `availability=connected_catalog_active`, `providerConnected=true` and `taskRoutingReady=true`:
   - `opencode/big-pickle`
   - `opencode/deepseek-v4.1-flash-free`
   - `opencode/flint-v1.1-free`
   - `opencode/hy4-flash-free`
   - `opencode/iceman-free`
   - `opencode/mimo-v2.6-flash-free`
   - `opencode/muse-ember-1.1-free`
   - `opencode/nemotron-3.5-lightning-free`
   - `opencode/nemotron-3.5-super-vl-free`
5. **Decisive observation.** For every candidate, `verifiedAt=null`, `runtimeHealth.currentRuntimeStatus=unknown`, last success/failure timestamps were null, and attempt/success counters were zero in the reported 1h and 3h windows. Thus none is runtime-qualified by this catalogue. The catalogue cannot distinguish which candidate is region-available; no evidence-based ranking is possible from these fields.
6. **Decision / rejected paths.** Retain the exact `big-pickle` 403 as a failure in Main `/40`, not a permanent OpenCode/model or country-wide block. The strongest counterargument is the provider's explicit “not available in your country” response; that establishes rejection for this exact request context, but not for other models or later Kaggle egress contexts. Do not select `mimo` or `deepseek` as “available” from catalogue flags alone. Do not send a local/standalone inference request, create a no-op Kaggle run, retry /40, or add fallback/rotation logic.
7. **Verification / outcome.** This task window independently verified only the catalogue metadata response. It did not perform inference, a native function call, a shared CLI invocation, a Kaggle operation, a Notebook edit, a DB/Dataset write or any VK action. Same-turn passage/source/page/provenance acceptance remains UNKNOWN.
8. **CLOSE / next action.** RKB-FIOO-009 remains `IN_PROGRESS`, with the candidate matrix and the exact missing proof recorded. On an already-justified, value-bearing Main product cycle, capture the exact selected model, kernel version/run locator, provider outcome, native tool-call stage and same-run RKB CLI passage/source/page/provenance. Do not create an attempt solely for this measurement. The separate FIOO sponsor role remains with its current holder.

### Evidence classification

- **Runtime output:** Main `/40` log SHA-256 `ab307de560ba7c4cd5938d006059af1c603378e8bd28cdd9103186073e185321`; model inventory artifact SHA-256 `ec635f3aca43dbaf5eee1550265fb266b697c09062f15de432d6b2216d96b8ce`.
- **Read-only DevCoveer catalogue:** two calls after task claim; no model inference or provider probe was performed by the catalogue tool.
- **Owner statement:** previous OpenCode runs existed; the `RegionError` first appeared in this observed run, and Kaggle may use different egress IPs. No IP value or independently captured egress identity was used.
- **UNKNOWN:** which candidate will be accepted by the provider from the next Main egress context; whether it will issue the required native function call; actual same-turn CLI result.

## Execution and continuity

This is an `INVESTIGATION`: perform read-only research directly in the recurring tasks window; do not dispatch a child Launcher job. Claim only this task's packet/evidence scope after confirming no fresh task-specific writer. Preserve the exact Launcher window/job and Slack claim/result references in the registry and packet. Window RESULT/HANDOFF posted to the canonical Slack thread at `1798650439.003979`; the task-only claim was relinquished at close. Status remains `IN_PROGRESS` because live Main provider/tool-call evidence is not yet available. Keep the task lane open until ordinary Main evidence proves the same-turn route or a concrete supported capability boundary is established.

## 2026-12-30 — fresh catalogue reconciliation by recurring window ebd808e4-bcdd-409a-a5e1-718f3732d48e

**Task claim:** Slack 1798651450.162809 in active thread C0C8RT9JB2P / root 1798468236.395289. The previous task-only window 57860eec-1139-49b8-9140-8bf3dfae5362 had relinquished the task at RESULT 1798650439.003979; no fresh task-specific writer was present. FIOO sponsor role was separately relinquished by window 943c1c24-90d0-4ed0-b0e5-5dd6f356ede5 at 1798650706.457499; this recurring window took only FIOO.

### Fresh supported catalogue observation

Read-only DevCoveer list_models(provider="opencode", verified_only=false) and verified_only=true both returned:
- status=ok, providerFilter=opencode, count=96;
- verifiedAt=null, probesPerformed=false;
- warning: "Inference-verification receipt is unavailable; live catalogs remain visible."
- The verified_only=true response still contained all 96 entries; it did not yield a verified candidate subset.

The nine entries currently advertising free=true and capabilities.toolcall=true remain:
opencode/big-pickle, opencode/deepseek-v4.1-flash-free, opencode/flint-v1.1-free, opencode/hy4-flash-free, opencode/iceman-free, opencode/mimo-v2.6-flash-free, opencode/muse-ember-1.1-free, opencode/nemotron-3.5-lightning-free, and opencode/nemotron-3.5-super-vl-free.
Each remains catalogue-connected, but verifiedAt=null, runtimeHealth.currentRuntimeStatus=unknown, and attempts/successes remain zero in the reported 1h/3h/5h windows. These are candidates, not qualified routes.

**New catalogue discrepancy:** the same response sets defaultOpenCodeModel=opencode/nemotron-3-ultra-free, but no exact matching ID (nor a nemotron-3.*ultra entry) occurs among the 96 returned model records. This is a catalogue/configuration observation only. The source does not explain whether the default field is a separately resolved alias, stale configuration, or an omitted catalogue item; do not infer a provider failure or select it as an available candidate.

### Decision, dissent and next discriminator

- **Decision:** no candidate can be ranked or called qualified from these fields. Preserve the /40 opencode/big-pickle 403 as one run/model-context rejection only. Do not promote the configured default label or any of the nine free/tool-call entries to “available”.
- **Strongest counterargument:** defaultOpenCodeModel may be a configured alias resolved outside the returned catalogue. The current response provides no mapping or runtime receipt, so the exact meaning remains UNKNOWN.
- **Cheapest discriminator:** on the next independently justified, value-bearing Main cycle, read the exact selected model from that run's own log, then capture provider acceptance/rejection, native tool callback, adjacent CLI invocation and same-turn real passage/source/page/provenance. Do not create a run for this measurement.
- A read-only Main kernels status attempt through the exposed Kaggle CLI was rejected before execution with INVALID_ARGUMENT: unexpected fields; use the live operation schema. No kernel operation or provider request was created. Therefore this window does not claim a fresh Main status readback. The last accepted Main evidence remains /40 terminal KernelWorkerStatus.ERROR.

No inference, provider reservation/request, Kaggle push/run/cancel, Notebook or source edit, SQL/DB/Dataset/VK mutation, credential read, controller change, PR/merge/deployment or shared-worktree change occurred. Task remains IN_PROGRESS / P0; live same-turn qualification is still open.


## Tasks-window registry reconciliation — 2026-12-30 — Launcher window/job 35004c11-a868-4cde-ba33-cc62513ac86d

**Task claim:** canonical Slack thread `C0C8RT9JB2P` / root `1798468236.395289`, claim `1798651755.787499`.  
**Sources at selection:** default-main registry blob `6c2764e127e503caedbf017546291d0e0d007e4e`; this packet blob `2e28875add21c4743cdf807aef77d7784459472c`; Product Completion Plan blob `806297e99102dfe2174a844c466dd367efe03614`; lifecycle blob `5b71de30ce568eb86cdac24c49dd00c4f5df4276`; first CURRENT Handoff override blob `246e20adba698b09d23f735e17185383c7ed8044`.

1. **START / task selection.** Selected `RKB-FIOO-009` — `inference.opencode.kaggle-egress-model-availability`, `INVESTIGATION / P0 / IN_PROGRESS`. It is the P0 OpenCode caller qualification branch of the one-runtime product, and a fresh task-specific source result had just been recorded by FIOO window/job `ebd808e4-bcdd-409a-a5e1-718f3732d48e`. The higher-integrated-runtime task `RKB-INT-001` and its source-isolation follow-up `RKB-MAIN-006` were not taken: Global Driver owns the Main integration/runtime scope (latest evidence available here: START `1798650953.795999`, heartbeat `1798651432.406099`), and the new MAIN-006 packet is BLOCKED before child dispatch on a typed Source Handoff schema limitation. P1 corpus work remains downstream of INT-001 writer release.
2. **Ownership / executability.** Prior FIOO-009 task claim `1798651450.162809` was closed by RESULT/RELINQUISH `1798651668.563019`; no later FIOO-009 task writer appeared in the thread read. The separate FIOO sponsor role was relinquished in that result; this window takes no FIOO sponsor role and no Main/runtime write scope. Posted this task-only claim at `1798651755.787499`. The executable action was canonical continuity/index reconciliation, not another provider test.
3. **Fresh evidence adopted from the immediately preceding source-backed result.** The FIOO result at Slack `1798651668.563019` records two supported read-only OpenCode catalogue calls (`verified_only=false/true`): both returned 96 models, `verifiedAt=null`, `probesPerformed=false`, with no verified subset. Nine free/tool-call entries remained connected catalogue entries with unknown runtime health and zero reported attempts/successes. The newly observed `defaultOpenCodeModel=opencode/nemotron-3-ultra-free` does not match any of the 96 returned IDs. The strongest counterargument remains that this may be a separately resolved alias; the current source provides no mapping. Catalogue/configuration discrepancy is not runtime availability proof.
4. **Decision / rejected paths.** Preserve Main `/40` `opencode/big-pickle` 403 as one run/model-context rejection only. Do not select any of the nine candidates or the configured default as qualified. Do not repeat catalogue queries, run an inference probe, reserve provider capacity, retry `/40`, or create a no-op/unchanged Main cycle. The preceding FIOO result's read-only Kaggle status attempt was rejected before execution with `INVALID_ARGUMENT: unexpected fields; use the live operation schema`; no operation was created and this window does not retry it. No provider/Notebook/runtime/DB/Dataset/VK mutation was performed.
5. **Canonical evidence reconciliation.** At selection, the registry FIOO-009 row still summarized the earlier catalogue result and pinned packet blob `18d3577fb27bcb7bd8c788f575ee460bb598eb5f`, while the canonical packet already contained the fresh catalogue discrepancy at blob `2e28875add21c4743cdf807aef77d7784459472c`. This was a task-index/evidence-pointer mismatch, so the packet now records this reconciliation and the registry row is synchronized to the exact latest packet blob and fresh result. Task lifecycle remains `IN_PROGRESS`.
6. **Verification / close.** The new source result is adopted as catalogue metadata, not as provider/runtime acceptance. No model-originated function call, shared-CLI invocation or same-turn passage/source/page/provenance proof exists. No tests were run; this was a packet/index-only evidence reconciliation. Elapsed time is UNKNOWN because no reliable start/end pair is available.
7. **Next action.** On the next independently justified, value-bearing Main product cycle owned by Global Driver, capture exact selected model, kernel version/run locator, provider response, native tool-call stage, adjacent shared-CLI invocation and same-turn real passage/source/page/provenance. Do not create a cycle solely for measurement. Keep all other route/runtime facts UNKNOWN until that evidence exists.



### Durable RESULT cross-reference — current window close

The full chronological RESULT/HANDOFF for Launcher window/job `35004c11-a868-4cde-ba33-cc62513ac86d` was posted to the canonical Slack task thread `C0C8RT9JB2P` / root `1798468236.395289` at message `1798651838.403649`. The task claim is `1798651755.787499`. This closes the claim/result reference for this reconciliation; task state remains `IN_PROGRESS`, and the durable registry row is updated to point at this packet revision. The index update already performed immediately before the RESULT was commit `eecf71f70f73cafcb7197d25cdbb0dfca704fd76`, blob `98a3550d846e54519c787998b5304d04c36e7bf9`; the final packet pin is recorded by the subsequent registry fetch/update.


## 2026-12-30T17:49Z — installed OpenCode resolver source trace (FIOO window)

**Window/job:** `3ad715e9-ea11-4251-8a1d-b8793ebd20d0`  
**FIOO sponsor/task claim:** active Slack thread `C0C8RT9JB2P`, root `1798468236.395289`, claim `1798652761.200699`.  
**RESULT / role relinquish:** Slack `1798652953.454269`; FIOO role relinquished without successor.  
**Task disposition:** `RKB-FIOO-009` remains `IN_PROGRESS / INVESTIGATION / P0`. No Registry lifecycle transition; the registry row was intentionally not changed.

### Exact upstream source and installed runtime evidence

A narrowly scoped read-only trace was performed in `onedayonemasterpiece/codex-devcoveer-mcp`, current default branch `main`; the recursive Git tree was SHA `935af2f505f12467fd8335ea148e51d749c8e0df` (`truncated=false`).

- `runtime/bridge_fragments/model_discovery_adaptive.py`, blob `4fa4a20c05c10915203bc009475a88c3a117ef34`: response field `defaultOpenCodeModel` is set directly from `DEFAULT_OPENCODE_MODEL` (line 195). Model records are separately assembled from the backend catalog.
- `runtime/opencode_routing.py`, blob `240be41681cb0616f11134738288885b1c6a7f96`: the constant is only a ranking tie-breaker in `candidates()` (lines 40–43); no alias resolver is present in this module.
- `scripts/install-default-opencode-policy.py`, blob `230c993fa33659c36069015a88b3c744f817d919`: the ordinary omitted-provider/omitted-model path obtains the first `routing.suggestedSelections` entry from the actual catalog and passes that exact candidate to `resolve_model` (around lines 97–115). This adaptive path does not require the hard-coded default ID to exist in the catalog.
- `tests/test_default_opencode_policy.py`, blob `24bc0ff93fcc260e266f9e01193ca431b7f74d51`, verifies the adaptive selection contract.
- The current upstream tree does not track `runtime/opencode_backend.py`; a separate installed runtime file was therefore inspected read-only through the registered host runtime source. Exact path `/home/dev/.local/libexec/openai-codex-mcp/opencode_backend.py`, 32,200 bytes, SHA-256 `5e10e43c7aab01bbb6b65827efe89f93150e7a11e8f1f4530e4e1c58c78fd5f9`.
  - Installed source declares `DEFAULT_OPENCODE_MODEL = "opencode/nemotron-3-ultra-free"` at line 34.
  - Its `catalog()` constructs each selection as the exact `provider_id/model_id` from `GET /config/providers` (around lines 288–342), and returns those catalog records without an alias table.
  - Its `resolve_model()` (around lines 344–356) uses the constant only when explicit `provider="opencode"` is supplied with no model, then selects by exact equality against `item["id"]` or `item["nativeModelId"]`. No match raises `OpenCode model is unavailable`; multiple matches raise `ambiguous_model`. No alias normalization or mapping is implemented in this resolver.

### Interpretation, dissent and boundary

**Supported conclusion:** the installed-disk resolver has no alias mapping for `opencode/nemotron-3-ultra-free`. Given the preceding FIOO-009 catalogue observation (96 entries; no exact `nemotron-3-ultra-free` record), the explicit `provider="opencode", model=None` resolver path cannot resolve that constant from that catalog. This does **not** show that normal OpenCode default routing is broken: the standard no-provider/no-model path adaptively selects an actual catalog candidate. Nor does it prove provider availability or same-turn RKB retrieval.

**Strongest counterargument / UNKNOWN:** host runtime-file metadata reports `loaded_process_state=not_observable`, `loaded_module=null`, `loaded_process_sha256=null`, and `disk_matches_loaded_process=null`. The current service's loaded in-memory module therefore cannot be tied to the installed-disk SHA; its live resolver behavior remains UNKNOWN. The 96-row catalog is metadata, not a successful inference receipt.

**Cheapest next discriminator:** only on a future independently justified, value-bearing Main product cycle owned by Global Driver, capture the effective selected model from that same run, its provider result, native tool-call stage, shared CLI invocation, and real same-turn Dataset-backed passage/source/page/provenance. Do not create a no-op run or standalone provider probe for this measurement. The prior /40 `opencode/big-pickle` 403 remains a single model/request/run-context rejection, not a global region/provider conclusion.

### Verification and non-actions

This was a source-only investigation. No inference, provider reservation/request/spend, catalogue re-query, credential/secret read, controller/ACL change, Kaggle push/run/cancel, Main Notebook/source write, SQL/DB/Dataset/VK mutation, PR/merge/deployment or shared-worktree change occurred. No tests were warranted for read-only source inspection. No code/config change is justified by this mismatch alone; the adaptive route already selects a catalog item, while changing the constant would not prove runtime availability. FIOO sponsor ownership was relinquished in the RESULT at `1798652953.454269`; task remains open for ordinary Main same-turn evidence.
