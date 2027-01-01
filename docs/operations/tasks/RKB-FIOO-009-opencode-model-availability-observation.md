## CURRENT OWNER CLARIFICATION — 2027-01-01 — FIOO-009 DONE is a single-model proof, not free-pool coverage

FIOO-009 remains DONE only for its bounded original outcome: it established one observed Main-context Big Pickle same-turn OpenCode→rkb_search→shared-CLI→Dataset passage result and preserved the separate /40 Big Pickle 403 as a run-scoped failure. Its DONE status does **not** establish that the wider OpenCode free-model pool was exercised, does not rank all free models, and does not complete model-by-model operating or quality statistics.

The historical nine-candidate catalogue list below is already available evidence and is the starting baseline for RKB-FIOO-020; do not repeat broad discovery or treat the old catalogue snapshot as current eligibility. The 2027-01-01 Main /61 result exercised only opencode/crux-alpha-free (28 inference_error, 0 native RKB calls); that failure does not establish that Big Pickle or the other candidates are unavailable.

The old FIOO-009 task-local non-goal against model rotation is superseded **only for fair coverage across distinct eligible posts and ordinary runs** by FIOO-020. Production still selects exactly one model for a post; no same-post fan-out, retry after a valid answer, quality cascade, duplicate uncertain send or synthetic provider probe is allowed. FIOO-020 owns dynamic eligibility, least-covered candidate progression and cumulative per-model telemetry. EXP-002/FQO owns per-model quality comparison. FIOO-009's historical evidence and results below remain unchanged.

---

# RKB-FIOO-009 — Qualify OpenCode model availability across normal Main run contexts

**Task ID:** `RKB-FIOO-009`  
**Problem Key:** `inference.opencode.kaggle-egress-model-availability`  
**Task type:** `INVESTIGATION`  
**Priority:** `P0`  
**Status:** `DONE`  
**Role sponsor:** FIOO  
**Parent:** None — former umbrella `RKB-INT-001` was SUPERSEDED by the 2026-12-31 owner directive.  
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


## 2026-12-30T19:18Z — Main /41 provider and native-tool evidence (FIOO window)

Window/job: bb22079f-87a5-4cf8-85e5-cafd6b6b40ad; task claim Slack 1798658070.826439; evidence/RESULT Slack 1798658331.762069 in active root C0C8RT9JB2P / 1798653918.246599. This window took FIOO only. Global Driver/Main-007 remained separately held by bdcb232c-abfa-49bb-98ae-4cbcbd612d67; PG Steward and FQO were not taken.

Read-only inspection used the existing selector handoff:src_4f630545e72be8671d0debc8 at HEAD 24621c54f1a93e7f1a3f88069327a2bf990e7371, tracked digest 0cd1f58abe815dbc68b2696c08c741dd07f06b7e4044fb507158a63e573795f3. No worktree/source mutation.

Exact artifact receipts (all independently re-hashed; changed_during_read=false):
- .rkb-main006-output-41/rkb-vk-comments-monitor.log — 29,355 B, SHA-256 253e4681682692a3d32f3b5aa577a47c9224941e3f8589a83a26ae48458ff108.
- .rkb-main006-output-41/pg_direct_open_receipt.json — 5,120 B, SHA-256 e8d6a699793b3592e8a43c0b7b9a5ef8edb016885478ae126836aff3cb391764.
- .rkb-main006-output-41/opencode-model-inventory.json — 165,191 B, SHA-256 24b3732ac73ead5c83998938549c3d3235dfefe1428d1ffbc7a0a38bbbbd36bc; capture time 2026-12-30T18:38:38Z.

Main kernel 154177798 /41 has prior official exact-version terminal status KernelWorkerStatus.ERROR (from current Handoff; this window did not re-run Kaggle status). Log shows OpenCode v2.7.0 selected opencode/big-pickle; at 2026-12-30T18:47:56.478Z provider returned HTTP 403 provider.auth with nested RegionError: “This model is not available in your country”. It escaped run_opencode_post_triage → _run_opencode_json at Papermill In[6], post 362951. This is a rejection of that exact model/request/run context, not proof of global OpenCode/country unavailability. Log also reports opencode_auth_mode=clean_signed_out, no API key supplied and no pre-existing auth file; these are context diagnostics, not grounds to override the explicit provider response. Inventory lists 94 chat models and 10 zero-cost text candidates; catalogue is not runtime-success evidence and no alternative model was invoked.

Same run emitted RKB_MAIN_DATASET_PG_READY and RKB_MAIN_SHARED_CLI_READY. Receipt status postgres_open_read_only_sql_pass; Dataset zigomaro/rkb-pg-checkpoints attached; PostgreSQL 17.11, socket-only/TCP disabled, default_transaction_read_only=true; SQL inventory exit 0 / 83 rows; database_mutations=0, dataset_mutations=0. This proves Dataset-backed PG startup/read-only inventory and shared CLI readiness, not a model search result.

Full 29,355-B log scan found zero rkb_search, rkb.local-search-result, tool/function-call, passage/source ID, page-locator or RKB_CLI_RESULT markers. Copied CLI artifact exists, but no evidence the model invoked it. Provider acceptance=rejected; native tool call=not observed/reached; same-turn CLI result=absent; real passage/source/page/provenance=absent. No inner monitor completion/checkpoint, crawler/page or backlog deltas are evidenced. Protected SQLite content/hash was not read and remains UNKNOWN.

Competing hypotheses H1 (run/egress-context variation), H2 (model-specific rejection), H3 (broader restriction) remain unresolved. Strongest counterargument: the provider explicitly said this model was unavailable in the country, which establishes rejection for this request; owner context says OpenCode has worked before and Kaggle egress may vary. No egress identity was captured and no IP should be collected. Cheapest valid discriminator: on the next independently justified value-bearing Main cycle after Global Driver integrates Main-007, capture that same run's selected model, provider response, native tool event, adjacent shared-CLI invocation/result and actual latest-Dataset-backed passages/source IDs/page locators/provenance in the same model turn. No separate provider probe or repeat-only Kaggle run.

No provider request/probe, Kaggle operation, Notebook/source edit, SQL/DB/Dataset/VK mutation, credential read, controller change, PR, merge or deployment occurred in this FIOO window. No tests were warranted for read-only evidence classification. RKB-FIOO-009 remains IN_PROGRESS / INVESTIGATION / P0; no registry lifecycle transition. Overall goal_done=false.

## 2026-12-30T20:10Z — ordinary Main /42 model and native-tool observation

**Recurring window/job:** `782e751b-b64b-44db-963a-0252e5c04e57`, lane `comments`.  
**FIOO role takeover + task claim:** Slack `1798661396.627049`, active root `C0C8RT9JB2P / 1798653918.246599`.  
**Evidence checkpoint:** Slack `1798661537.638689`.  
**Exact Main operation:** kernel `154177798`, the already-authorized changed `/42`; inner run `rkb-vk-monitor-20261230T193456Z`, created `2026-12-30T19:51:21.882159Z`, terminal `complete / cycle_complete`. This was read-only analysis of its already-downloaded outputs; no new model request, Kaggle operation or Main write was made.

### Source-backed matrix

| Stage | Exact /42 evidence | Classification |
|---|---|---|
| Catalogue | `opencode-model-inventory.json`, 165,191 B, SHA-256 `25a63bd32b80fdbb42dc220d0e65a82adc1f78ac301cfc7a342f9a9959d07ec7`; captured `19:34:55Z`, OpenCode `v2.7.0`, 94 chat models and 10 free text candidates. The configured/default `opencode/big-pickle` entry is free-text/text-compatible and advertises `capabilities.tools.supported=true`. | Catalogue/capability only; not a qualified route. No key alias is emitted. |
| General provider requests | `run-receipt.json`, 26,403 B, SHA-256 `c674a20ff703324771e11569c4a70ca71aee48f71e206fcdca8856b6442eeec4`. `opencode_model=opencode/big-pickle`; `opencode_last_used_model=opencode/muse-ember-1.1-free`; 50 recorded requests, 7 `inference_ok`, 1 `provider_free_limit`, 1 `timeout`, 41 `inference_error`. Grouped ledger: big-pickle 1 successful source; mimo-v2.6-flash-free 1 successful source; deepseek-v4.1-flash-free 1 successful source; iceman-free 1 successful source; nemotron-3.5-super-vl-free 1 successful source; nemotron-3.5-lightning-free 1 successful source; muse-ember-1.1-free 1 successful source; hy4-flash-free 1 source quota rejection; flint-v1.1-free 1 source timeout; crux-alpha-free 41 inference errors (13 source, 28 post). | Provider requests succeeded for several candidates in this Main run, including one big-pickle source request. The earlier /41 big-pickle 403 therefore does not demonstrate a permanent/global block. The 41 generic errors have no finer reason/model-alias evidence here; do not infer region denial. |
| Native OpenCode tool session | `rkb_opencode_native_tool_receipt.json`, 5,292 B, SHA-256 `b36c3b4e1826aeda3996a205fffea43e37be96d05557173868fd16934f64c2d1`. Its transcript contains tool discovery and one `tools.rkb_search` call for source/document `3b415103-a921-4008-b5d6-b0d418b06588`; invocation `c6f81730-4ef6-4973-ae57-024892510898`. The receipt's `providerCall.executed` and `providerResult.executed` fields are both `false`; it does not bind this individual turn to a model ID or provider alias. | An OpenCode-session tool invocation is present, but provider/model attribution for that exact tool turn remains UNKNOWN. Do not equate catalogue defaults or other source-triage requests with this tool caller. |
| Shared CLI result and same-turn evidence | The tool result is `status=unavailable`, `error_type=TimeoutError`, blank reason, Dataset snapshot `zigomaro/rkb-pg-checkpoints`, PostgreSQL `17.11`, pgvector available, `evidence=[]`. Native test log `test_stderr.log`, 8,608 B, SHA-256 `34e5fc8d985518974a2ad97b67056c702a556da4fb5e38449be306ee320ff54f`: mock discovery/same-turn test passed; live Dataset/CLI same-turn test failed after 67.777 s because expected passage `c44b4edc-c544-5fe9-9d42-ad578af43485` was absent. | CLI invocation observed; no successful passage/source/page locator or same-turn provenance returned. |
| Production monitor counters | The same run receipt reports `rkb_native_live_turn=null`, `rkb_native_tool_call_count=0`, `rkb_native_tool_evidence_count=0`, `rkb_search_requests=0`; native integration test status `failed`. | The harness's native integration check is not counted as a successful production monitor RKB search. |

Other same-run receipts remain unchanged: PG read-only receipt 5,120 B / SHA-256 `415d86e244085ba5c18626a2d1dba5688a83f6e33a05faa5ff8fed0cfd8a747c`; checkpoint-integrity receipt 396 B / SHA-256 `5e8d911f4d90841bc59e22ce7de8afcac700ffa1d3df4915c0aad49ee56086b1`; triage audit 104,659 B / SHA-256 `a2bb09a8f1d5144cbebc44cc3a9ca8e25cbf2ff6c301b4c787ed6edf00b3970b`; monitor log 23,829 B / SHA-256 `7fc4343a6edc208a485d97ea22c34595601061b9834e27a912abb5a9c91da73a`. Main /42 also completed its cycle with errors=0 and the Dataset PostgreSQL read-only check passed; those facts do not substitute for a same-turn RKB passage.

### Hypothesis update and recommendation

- **H1 (run-context variation):** consistent with the observations, not proven. The same `opencode/big-pickle` has one `inference_ok` source request in /42 after its /41 RegionError. No egress identity was exposed or collected.
- **H2 (model-specific):** model outcomes differ in the same run (successes, one quota reject, one timeout and many generic `crux-alpha-free` errors), but the generic error rows do not identify their underlying cause.
- **H3 (broad provider/region restriction):** not supported as a global conclusion by /42, because seven requests succeeded; it is not ruled out for every candidate/context.
- **H4 (failure after provider acceptance):** the observed RKB integration failure is at the native tool/CLI stage, with a completed tool-result frame carrying `TimeoutError` and no evidence. The exact model/provider for that specific test invocation is UNKNOWN because the receipt has no model attribution and marks providerCall/providerResult false.

**Best-supported candidate for the next already-justified, value-bearing Main cycle:** retain the existing `opencode/big-pickle` default as a *candidate*, rather than introducing a model rotation. It is free/text/tool-capable in the captured catalogue and had one successful source inference in /42 after the prior /41 rejection. Strongest counterargument: that single success does not attribute the separate native tool turn to big-pickle, and the live RKB result still timed out. Therefore no OpenCode route is qualified yet. The exact discriminator is a naturally occurring Main run that correlates the model ID/provider outcome for that same native tool call with a successful shared-CLI result and actual latest-Dataset-backed passages/source IDs/page locators/provenance returned in the same turn. Do not create a run or provider request solely to obtain this sample.

The `TimeoutError` cause remains a separate INT-001/PG-CLI bottleneck. Keep the existing 2.0-second search deadline; use only already-existing timing evidence if exposed by the current CLI path. This FIOO investigation does not own Main Notebook edits or CLI source changes.

No registry lifecycle transition is warranted: RKB-FIOO-009 remains `IN_PROGRESS / INVESTIGATION / P0`. No provider request/probe, direct-key use, controller bypass, Notebook/source edit, Kaggle push/run/cancel, SQL/DB/Dataset/VK mutation, PR, merge or deployment occurred in this window. Overall `goal_done=false`.

## 2026-12-30T20:51Z — independent reinspection of the /42 native tool receipt and embedded CLI

**Recurring window/job:** `5ec13f8d-6ab7-41bb-923b-97cdabfa4ae4`; FIOO-only role takeover + RKB-FIOO-009 task claim at Slack `1798663876.944279` in active root `C0C8RT9JB2P / 1798653918.246599`.

This was a read-only reinspection of the exact already-accepted Main `/42` output in preserved handoff `handoff:src_943a9c14dfbc3fe08efdbc63`; no new Kaggle/model/provider operation was issued.

### Exact artifact readback

- `.rkb-main007-output-42/rkb_opencode_native_tool_receipt.json`: 5,292 bytes; SHA-256 `b36c3b4e1826aeda3996a205fffea43e37be96d05557173868fd16934f64c2d1`; read completed, not redacted, `changed_during_read=false`.
- `.rkb-main007-output-42/rkb_pg_search_cli.py`: 9,262 bytes; SHA-256 `f817f36a0be4e9727758c56cc7cf1ce3410c2d8bdaa64e4762158734e844fb23`; read completed in two bounded ranges, not redacted, `changed_during_read=false`.
- The receipt's completed `rkb_search` tool-call frame names source/document `3b415103-a921-4008-b5d6-b0d418b06588`, query “Как Карл Фабер описывает торговлю шерстью и сахаром?”, and invocation `c6f81730-4ef6-4973-ae57-024892510898`.
- The result frame carries the same invocation ID and codec `rkb.local-search-result.v1`, with `status=unavailable`, `error_type=TimeoutError`, Dataset slug `zigomaro/rkb-pg-checkpoints`, PostgreSQL `170011`, pgvector=true, and `evidence=[]`. Thus the receipt contains a completed tool invocation and a correlated CLI error response; it does not contain a successful passage/source/page result.
- The enclosing receipt still says `providerCall.executed=false` and `providerResult.executed=false`, and does not bind this individual tool turn to a model ID/provider alias. These fields are retained as a distinct UNKNOWN: the artifact proves the tool/CLI result path, not which provider/model originated that exact turn. Do not infer the selected model from catalogue defaults or unrelated source-triage requests.
- The recorded call interval is `1798660236340–1798660268375` ms, or 32.035 s end-to-end for the OpenCode execute action. It is not a measurement of fused-search execution alone.

### Source-level timing interpretation

The exact embedded CLI source shows:

1. `serve()` imports and calls `bge_kaggle_worker.load_encoder()` before opening the PostgreSQL reader and before writing/flushing the `ready` frame (source lines 169–204).
2. Only after `ready` does the process read the JSON request and call `search_request()`.
3. `search_request()` calls the existing `fused_search` with `timeout_seconds=2.0` (source lines 125–154). This contract remains unchanged.
4. The per-request `try/except` around `parse_request()` / `search_request()` converts an exception into the correlated `unavailable` response, preserving the invocation ID and snapshot and returning an empty evidence list (source lines 201–239).

Therefore the 32.035 s wall duration includes child-process readiness/startup, including encoder loading, plus the request/response. It must not be reported as 32 s spent in fused search. The `TimeoutError` is caught on the request path and returned through the CLI protocol; the exact internal fused-search stage that exhausted the 2.0 s budget is not exposed by this /42 source. The accepted PG-008 `stage_timings_ms` behavior is the appropriate existing diagnostic to integrate for that stage question; do not raise the timeout, add retries or add a new timer/controller.

### Updated stage classification and decision

- Provider/model invocation for this exact native tool turn: **UNKNOWN** (receipt flags are false; no attribution).
- Completed tool-call frame: **OBSERVED** (tool name, exact invocation ID and request are present).
- Shared CLI request/response: **OBSERVED** (the same invocation ID is returned in a protocol-shaped error envelope).
- Search outcome: **TIMEOUT / unavailable**, with zero evidence.
- Same-turn real passages, source IDs, page locators and provenance: **NOT RETURNED**.
- OpenCode provider route: still **not qualified** for product acceptance. The /41 RegionError remains request/run-scoped; /42's other inference successes do not qualify this tool turn.

The strongest counterargument remains that the native receipt's transcript can represent a tool exchange without exposing the provider generation that originated it. This is why the provider-origin field remains UNKNOWN even though the CLI error response is now independently confirmed. The next valid discriminator remains an ordinary, already-justified changed Main product cycle that captures the selected model/provider for this exact tool turn, the existing PG-008 stage timings, and actual latest-Dataset-backed passages/source/page/provenance returned to the same turn. The current INT-001 attempt #4 owns its own isolated Notebook candidate and Main integration remains with the Global Driver; this FIOO update does not touch that handoff or runtime.

No provider request/probe, credential/controller action, Kaggle operation, Notebook/source edit, SQL/DB/Dataset/VK mutation, PR, merge, deployment, or cleanup occurred. No tests were warranted for this read-only receipt/source inspection. RKB-FIOO-009 remains `IN_PROGRESS / INVESTIGATION / P0`; no registry lifecycle transition is required.


## 2026-12-31 — ordinary Main run43/44 provider-outcome ledger

**Recurring window/job:** `98e8fc41-fd7d-462c-9be9-1fd9f2e8ba85`; FIOO-only role takeover Slack `1798679323.928139`; task claim `1798679361.756679`. This was a direct read-only INVESTIGATION continuation. No child Launcher, provider probe, catalogue repeat, Main operation, Notebook edit or routing change was made.

### Exact ordinary-run sample

The active Main coordination thread supplied the same-run provider ledger in Slack `1798678810.898809`, tied to inner run `rkb-vk-monitor-20261231T003719Z` (model inventory capture `2026-12-31T00:37:19Z`). This is one ordinary Main product run, not a separate FIOO experiment:

- 49 model attempts reconcile to 8 `inference_ok`, 1 `provider_free_limit`, and 40 `inference_error`.
- Seven exact model IDs each had one successful request: `opencode/big-pickle`, `opencode/mimo-v2.6-flash-free`, `opencode/deepseek-v4.1-flash-free`, `opencode/iceman-free`, `opencode/nemotron-3.5-super-vl-free`, `opencode/nemotron-3.5-lightning-free`, and `opencode/muse-ember-1.1-free`.
- `opencode/flint-v1.1-free` had one quota rejection (`provider_free_limit`).
- `opencode/crux-alpha-free` had 40 errors: 12 source-triage and 28 post-triage. The same-run post audit records all 28 post outcomes as `review / opencode_provider_unavailable`; no post was admitted to an RKB search query from those outcomes.
- The safe receipts retain no provider response body or egress identity for these 40 errors. Their underlying cause is therefore **UNKNOWN**; do not infer a permanent region/model block, and do not add fallback, retry or model-rotation behavior.

### Main-cycle and RKB qualification boundary

The Main kernel's outer version/status readback was reported as `/43 = KernelWorkerStatus.ERROR` and `/44 = KernelWorkerStatus.COMPLETE`; both output bundles resolve to the *same* inner run ID `rkb-vk-monitor-20261231T003719Z` and identical key receipt hashes. Treat them as one inner run, not two independent observations. The same-run receipt set is:

- run receipt: 24,988 B, SHA-256 `0d544adb0f048b5abcd2ac0d8e1106b829933336f3de1c2518474022665cd3e6`;
- PostgreSQL direct-open receipt: 5,120 B, SHA-256 `337423b8914aa7dcc915eb6d735b9ec745f7341d89e1d274fc26646477e5c85b`;
- checkpoint-integrity receipt: 396 B, SHA-256 `4fbbb925225b8734992e371a4118d0bf69ee646e04c541fd166c9cbf1e1cc4a7`;
- native receipt: 2,655 B, SHA-256 `1ef77ba54637fc18aeec6d484481a5af086be79bd9639447d7ac8cacd1dda761`;
- monitor log: 23,813 B, SHA-256 `3506171c6a05a26530ed4dd43397116deff909d89a3f186d162ac0be0ad44fe1`;
- triage audit SHA-256 `f05b7ffde13337c78d167ad45d33c8e1c9a371acf968f7a50a8dadce54f0b684`;
- model inventory SHA-256 `e60f0cb911c78db0139e0587488ec85c081e7ddf25c5fee15a28eba850b43ad0`;
- monitor-native receipt JSONL is 0 bytes, SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

The PG receipt confirms Dataset `zigomaro/rkb-pg-checkpoints`, PostgreSQL 17.11, read-only default, TCP disabled, 83-row SQL inventory, 1,739 extracted files / approximately 9.31 GB, and zero database/Dataset mutations. This proves the read-only PG startup/inventory stage, not a model search.

The ordinary monitor cycle had 28 post decisions (all `review`), 20 source samples (1 include / 4 exclude / 15 review), `candidate_count=0`, `rkb_queries_planned=0`, `rkb_search_requests=0`, `monitor_native_tool_calls=0`, and `monitor_native_evidence_count=0`. Thus this run produced no routine monitor-originated RKB tool call and no same-turn passage/source/page/provenance acceptance.

A separate native integration test in the same run's output did return a Dataset-backed fixture passage: invocation `81db189b-ae86-4406-8d7b-35dfab8de913`, passage `c44b4edc-c544-5fe9-9d42-ad578af43485`, source/document `3b415103-a921-4008-b5d6-b0d418b06588`, printed pages 309/317, Karl Faber 1840. Its per-stage timings were encode 949.471 ms, lexical 437.812 ms, dense 664.933 ms, hydrate 37.239 ms; these stages overlap and must not be summed. This is **test-harness evidence only**, not a normal provider-originated turn: the receipt marks `mock_turn_status=passed`, and the run log records `opencode_auth_mode=clean_signed_out`, no API key and no pre-existing auth file. Do not count this as an OpenCode live-provider same-turn acceptance or as monitor evidence.

The run-level model successes likewise do not supply exact provider/model attribution for the native test invocation. In particular, do not infer its caller from the configured default or unrelated source-triage attempts. The earlier /40 `big-pickle` 403 remains request/run scoped; this new sample does not establish a permanent provider-wide restriction.

### Hypothesis update and next discriminator

- The observed failures are not uniform provider unavailability: seven models generated successful inference results in this same ordinary run, while `crux-alpha-free` accounts for the 40 error rows. This weakens a blanket “all OpenCode egress is blocked” explanation.
- It does **not** establish why those 40 errors occurred: safe receipts omit the provider error bodies and egress identity. Their specific cause remains UNKNOWN.
- The runtime is not yet qualified for the required OpenCode caller. The ordinary monitor never planned an RKB query, and the standalone native test-harness result is not provider-authentic. No same-turn model-attribution result is available from the exact native invocation.
- Do not select or rotate to one of the seven successful models solely from this aggregate ledger; successes belong to ordinary requests, not necessarily the RKB tool turn. The exact discriminator is the next already-justified, value-bearing Main product cycle recording, for the same native tool call, the exact selected model/provider outcome, CLI invocation, and real Dataset-backed passage/source/page/provenance returned to that model turn.
- No catalogue re-query, standalone provider probe, paid request, repeat-only Kaggle run, timeout increase, retry/fallback/rotation change, or extra instrumentation is authorized by this INVESTIGATION task. Main runtime work remains with Global Driver; the FIOO-008 Gemini/Gemma live work remains downstream of INT-001 acceptance and writer release.

**Disposition:** `RKB-FIOO-009` remains `IN_PROGRESS / INVESTIGATION / P0`; no registry lifecycle transition. This window changed only this task packet and the task evidence in Slack. No provider request, secret/controller access, Kaggle push/run/cancel, source/Notebook code edit, SQL/DB/Dataset/VK mutation, PR, merge, deployment or cleanup occurred. Overall product `goal_done=false`.


## 2026-12-31T05:35Z — exact Main /44 producer-to-audit error-class reconciliation

**Recurring window/job:** `8fd51ce7-8436-4e16-8715-33744a96c5c6`; FIOO-only ROLE REVIEW / direct read-only INVESTIGATION. Task claim and START: canonical Slack `1798695061.698259`. This addendum supersedes only the earlier statement that the 40 `inference_error` attempts had no safe application-level classification. Raw provider response detail and egress remain UNKNOWN.

### Exact source and artifacts

- The exact Main kernel source was pulled read-only with official Kaggle CLI:
  `kernels pull zigomaro/rkb-vk-comments-monitor/44 -p /home/dev/.local/share/openai-codex-mcp/handoffs/src_9e603696a3ad1a3164db7907/worktree`
  using project `rkb-comment`, profile `zigomaro`; exit 0, not timed out. The Notebook was 413,740 bytes, SHA-256 `f221cbbe8a1e2f5e521bac337b07748e96fdd173a716b01f17d3cbb3e551856b`.
- The same version's audit was retrieved read-only with `kernels output zigomaro/rkb-vk-comments-monitor/44 --file-pattern triage-audit\.json$`; it is 105,058 bytes, SHA-256 `f05b7ffde13337c78d167ad45d33c8e1c9a371acf968f7a50a8dadce54f0b684`, matching the previously recorded same-run audit pin. The exact inner run remains `rkb-vk-monitor-20261231T003719Z`; `/43 ERROR` and `/44 COMPLETE` are one inner run, not two observations.
- Isolated analysis was performed from the audit without printing raw post/source content. It found 20 source-sample rows and 28 post rows.

### Producer and classifier trace (Notebook cell 5)

- `_opencode_provider_limit`, source lines 416–437, classifies `provider_free_limit` and HTTP 429 as quota/rate-limit outcomes.
- `_run_opencode_json`, lines 475–545, records subprocess timeouts as `timeout`; records recognized free/rate limits with their own status; records non-zero, non-quota subprocess outcomes as `inference_error` and raises a `RuntimeError` containing a bounded detail suffix; records parse failures as `invalid_json`; and records successes as `inference_ok`.
- `run_opencode_post_triage`, lines 655–664, and `run_opencode_source_triage`, lines 1038–1052, catch a `RuntimeError` only when all four markers occur together: `403`, `provider.auth`, `RegionError`, and `this model is not available in your country`. They then return conservative `decision=review`, fixed non-secret reason `opencode_provider_unavailable`, and the attempted model ID from the existing usage ledger. Unmatched runtime errors are re-raised; there is no broad catch.
- The existing run summary stores `OPENCODE_MODEL_USAGE` and the audit consumer stores each callback's returned `opencode` result. Thus the usage ledger's generic `inference_error` status and the audit's fixed safe classifier are complementary existing evidence; no new field or logging layer is needed.

### Exact same-run audit reconciliation

- `source_samples`: 20 total; **12** rows are `review / opencode_provider_unavailable / opencode/crux-alpha-free`; the other **8** are ordinary model decisions from the successful requests.
- `posts`: 28 total; **28** are `review / opencode_provider_unavailable / opencode/crux-alpha-free`.
- Therefore all **40** `inference_error` rows for `opencode/crux-alpha-free` in the same-run 49-attempt ledger reconcile to 12 source + 28 post rows with the same safe application-level provider-unavailable reason. The other ledger outcomes remain the existing 8 `inference_ok` and 1 `provider_free_limit`. This matches the earlier 49-attempt totals without adding a provider request or repeating Main.

### Updated conclusion and remaining UNKNOWN

- The hypothesis that the 40 errors lost all safe error classification is **not supported**. The generic `inference_error` ledger rows join to 40 exact audit rows whose reason is `opencode_provider_unavailable`; the producer predicate is narrowly tied to the observed 403/provider.auth/RegionError/country-unavailable signature.
- This is an application-level classification, not a retained provider response. Exact raw HTTP body, per-attempt transport response/status metadata, egress identity, and whether the same provider context will recur remain UNKNOWN. Do not infer permanent regional or model-wide unavailability.
- Separate quota, rate-limit, timeout and parse outcomes already have their own producer statuses. The audit/usage join is sufficient for the observed run; adding `error_type` state, raw stderr/body logging, IP capture, retry/fallback/rotation or any new instrumentation is not justified by this evidence.
- No code, Notebook, controller, provider, credential, SQL/DB/Dataset, VK, PR, merge or deployment change was made. No tests were warranted for this source/audit read. The task remains `IN_PROGRESS / INVESTIGATION / P0`; no registry lifecycle transition. Its remaining product discriminator is the next already-justified value-bearing Main cycle that correlates the exact model-originated native RKB tool turn with the real shared-CLI Dataset-backed passage/source/page/provenance result. Do not create a repeat-only Main run or standalone provider probe.

## 2026-12-31T14:35Z — Main /45 live model-originated native RKB turn

**Tasks-lane window/job:** `60987911-5ab4-4fe1-88ee-728f8db15c78`; task-only claim Slack `1798729870.928839`. **RESULT / task-only relinquish:** Slack `1798730197.379959`. The current FIOO sponsor role was not taken. Read-only evidence was taken only from the terminal/archived MAIN-009 handoff `handoff:src_7282ae4aca3067193a6dd12e`; the newer MAIN-009 child `a91d66f7-7640-49fb-8cb6-6223a225f702` and its separate `src_9201...` workspace were not entered or changed.

### Same-run provider/model observation

- Official Main kernel: `zigomaro/rkb-vk-comments-monitor` / `154177798`, provider version `/45`, inner run `rkb-vk-monitor-20261231T143522Z`; the prior Global Driver result reports successful official push and terminal `KernelWorkerStatus.COMPLETE` at Slack `1798728762.267289`. Run receipt `run-receipt.json` is SHA-256 `7302429e4dbf7c68626dbb1ebd1e34377990ffcbd3ed037c114019aae8bb3b50`; its `created_at` is `2026-12-31T14:42:07.638158Z`.
- The same run's model usage ledger records 10 ordinary source-triage attempts across the 10 free text candidates: nine `inference_ok`, one `provider_rate_limit` on `opencode/crux-alpha-free` with `retry_after_ms=5597`. The exact `opencode/big-pickle` source attempt is `inference_ok`. No post or RKB-specific model attempts were recorded in that ledger. Model inventory output is 162,542 bytes, SHA-256 `84aeb83a09b0f2a59c058aa071b1ac10b9d9a417d33b5d407c0245ba624e3fdc`.
- This is new Main-context evidence against a permanent/global `big-pickle` block: `/40` recorded a model/request/run-scoped 403, whereas `/45` records a successful `big-pickle` source inference and a successful same-turn native test. It does not identify egress or establish universal availability; those remain UNKNOWN.

### Real model-originated native tool and same-turn CLI result

- The captured `rkb-opencode-native-v2/test_stderr.log` (459 bytes; SHA-256 `624f36fb914a46bccef8d683ee1a2977d3e5dd2673082c4fc7364363c7871fe5`) reports both tests `OK`, `Ran 2 tests in 58.090s`: the mock test and the distinct `test_native_tool_same_turn_live_dataset_cli_result`. The live test was not skipped.
- Source `test_rkb_search_plugin_v2.py` (13,124 bytes; SHA-256 `ca7e06ab2d232819c392e90fb81ba6a7bc1c83ea9f9920829e68bc1fa81fc2c3`) proves the live test runs the actual configured OpenCode binary as `opencode run --standalone --format json --model <captured model>`, with a prompt to call `rkb_search` exactly once. Unlike the separately labelled mock test, the live test uses the real `RKB_PG_SEARCH_CLI` and PG socket supplied by the Main runtime; it requires a correlated real result and asserts the exact passage, source, printed-page locator, title and excerpt before writing a live receipt.
- Exact live-turn receipt `opencode_rkb_pg_live_turn.json` (4,304 bytes; SHA-256 `a06a885ac0042ca4fc1af8f20ca23a5b81a513f3014756ed6592f9dd785e4471`) records OpenCode v2.7.0, model `opencode/big-pickle`, invocation `79a4252a-e91e-4bdc-afcd-67bc795711b3`, Dataset `zigomaro/rkb-pg-checkpoints`, result `evidence_returned`, and the same invocation ID in the CLI result. The result carries real PG passages including passage `c44b4edc-c544-5fe9-9d42-ad578af43485`, source `3b415103-a921-4008-b5d6-b0d418b06588`, pages `309, 317`, excerpt, Karl Faber / 1840 catalogue provenance and stage timings. Its result remains honestly `result_incomplete=true` with limitation `bounded_candidate_fusion_unverified`.
- The enclosing `rkb_opencode_native_tool_receipt.json` (2,655 bytes; SHA-256 `4660754b3bbfbf670f9874ac1de9348994667a3b95b8227579959bcfaf2292cf`) independently pins the live-turn model/invocation/result and the passing regression. The production-monitor receipt JSONL is 0 bytes; same-run counters `rkb_native_tool_call_count=0`, `rkb_native_tool_evidence_count=0`, `rkb_queries_planned=0`, and `rkb_search_requests=0`. Thus this proves a **real model-originated tool→shared-CLI→Dataset passage in the integrated Main runtime's live test**, not that the automatic monitor triage path invoked that tool or produced VK candidates.
- The `/45` Notebook snapshot SHA in the prior MAIN-009 handoff is `2a5a8af5542004610c7d2c42faca63c11e2fbbc1e19639d13f28c62125bcc3e3`, distinct from the later merged PR #15 candidate SHA `c0a5d5ae22ef0f5484ce6522291251f98246bd71924253fe49bbd7080b3e25a7`. This FIOO observation does not substitute for MAIN-009's separate final-candidate `/46` acceptance or MAIN-010's automatic monitor-caller acceptance.

### Acceptance decision

The source-backed `/40`, `/41`, `/42`, `/43–/44` evidence matrix is now extended with `/45`. The latest ordinary Main value-bearing cycle supplies a real model-originated native tool call, exact model attribution, actual same-run shared-CLI result, source/page/provenance and safe successful outcome. The `/40` failure is contradicted as a global/permanent block by the later `/45` success; keep egress and cross-run stability UNKNOWN. The live turn satisfies this investigation's qualification criterion for `opencode/big-pickle` in the observed Main runtime context. The separate automatic-monitor counters remain zero and are not represented as satisfied by this task.

**Disposition:** `RKB-FIOO-009` — `DONE / INVESTIGATION / P0`. No code, Notebook, provider, Kaggle, SQL, database, Dataset or VK operation was initiated by this tasks-lane window. No retry/fallback/rotation or new instrumentation is justified. Downstream automatic-monitor and other caller work remains in its existing task packets.
