# RKB-INT-000 — Select the supported single-runtime target

**Task ID:** RKB-INT-000  
**Problem Key:** product.single-runtime.target-selection.compatibility  
**Task type:** INVESTIGATION  
**Priority:** P0  
**Status:** DONE — the read-only capability comparison is complete. Under the owner's explicit delegation of ordinary engineering decisions, Main `154177798` is the default integration target; this task creates no further owner-approval gate. RKB-INT-001 remains gated only by concrete Main-specific source/input/compatibility evidence.  
**Role sponsor:** Global Driver / Product Value Owner  
**Canonical repository:** onedayonemasterpiece/rkb-comment, default branch `main`.

## Outcome

Produce an evidence-backed comparison and recommended default for the one Kaggle kernel that will host the final RKB Comments product: monitor/crawler + latest Dataset-backed read-only PostgreSQL + one shared RKB CLI + native OpenCode, standard Gemini and hosted Gemma callers. The owner defines this product outcome; routine target selection is delegated engineering work.

This was the missing comparison prerequisite to RKB-INT-001. RKB-PIPE-001 accepted the one-runtime architecture; this task completed the source-backed candidate comparison. The owner has delegated the technical choice: use Main `154177798` by default because it preserves monitor/crawler and resumable product state. Reconsider only if fresh technical evidence proves Main infeasible or the owner changes the product contract. This default does not imply integration acceptance or waive source/input/safety/runtime checks.

## Current candidates and evidence boundary

- **Main** `zigomaro/rkb-vk-comments-monitor`, kernel `154177798`: owns the existing monitor/crawler and its SQLite/checkpoint/output contract. Its last observed official kernel status is COMPLETE; the current official output listing has five monitor artifacts. Existing accepted monitor evidence is historical and does not prove a current integrated retrieval runtime.
- **PG Lab** `zigomaro/rkb-pg-opencode-lab`, kernel `155273942`: accepted temporary Dataset→read-only PostgreSQL→shared CLI→OpenCode baseline. PG-001 v23 Notebook SHA-256 `aee1ce994ecf04452e6ef58784ad8f116ed335fb8a0ab6b26c9a11c4a8e85128`; three RU/DE/EN queries returned nine real passages. The latest Dataset blob used there remains present in the published Dataset. Its current official output listing has 13 PG/CLI/OpenCode artifacts. It does not prove monitor/crawler integration.
- Neither output listing, a provider COMPLETE status, a mock suite or an open PR proves that one kernel already hosts all required components. Main is the default implementation target because it owns the monitor/crawler and resumable state; PG Lab is the retrieval component baseline. Main's integrated product acceptance remains unproven.

## Required read-only comparison

Use only the official authenticated Kaggle CLI route with `project="rkb-comment"`, profile `zigomaro`, and the canonical repository cwd. Reuse accepted exact receipts where still authoritative. For each candidate, record evidence and UNKNOWN separately for:

1. Monitor/crawler executable source, source polling, SQLite/checkpoint/outbox persistence and item-local failure behavior.
2. Latest published Dataset attachment and the ability to open PostgreSQL inside that same kernel, read-only, without downloading the DB blob to DevCoveer.
3. Shared RKB CLI source/revision, existing search algorithm, imports/runtime dependencies, local invocation boundary and actual source/page locator output.
4. Native OpenCode custom-tool caller and same-turn correlated passages.
5. Native Gemini GenerateContent and hosted Gemma GenerateContent handler placement, shared-controller client availability, secure-input/alias presence metadata, configured model route and policy/quota/accounting eligibility. No secret values.
6. Exact source/Notebook revisions that would need to be assembled; distinguish accepted source from open/unmerged candidate PRs and mock-only tests.
7. Whether the selected components can coexist in one Notebook process/filesystem and the smallest value-bearing Notebook integration needed. No cross-kernel transport assumption.

A single matrix must identify for every row: evidence source/date, exact kernel, source/Notebook/Dataset pins where available, PASS/FAIL/UNKNOWN, smallest unresolved discriminator, and whether it is an actual runtime fact or merely source/mock evidence.

## Hypothesis, counterargument and cheapest discriminator

**H1:** Main is the leading target because it already owns monitoring; PG Lab is a temporary retrieval baseline. A Main selection minimizes movement of the existing monitor, but requires proving Dataset PostgreSQL, CLI and all native callers can be integrated there.

**Strongest counterargument:** PG Lab already proves the data plane and OpenCode same-turn path; integrating the monitor there might require less net runtime work than adding the full data plane to Main. Neither hypothesis is established by component receipts alone.

**Cheapest discriminator:** compare the two exact existing Notebook metadata/source/output sets and all accepted receipts against the seven capabilities above. Do not push, launch, attach/detach inputs, install packages, read protected SQLite, call providers, change credentials/ACLs or mutate either kernel.

## Dependencies and ownership

- RKB-PIPE-001 DONE: accepted one-runtime architecture and stage contract.
- RKB-PG-001 DONE: temporary PG Lab Dataset/PG/CLI/OpenCode baseline.
- RKB-MAIN-001 / MAIN-005: monitor/crawler and source evidence; these do not select the final target.
- MAIN-004, PG-006 and FIOO-002/003/004 are supporting-code baselines only; source PRs remain candidates until exact compatible revisions are incorporated and runtime-tested.
- FIOO sponsor retains FIOO-001/005/008 and must re-evaluate controller/handler eligibility in the actually selected kernel. PG-Lab-specific evidence cannot be assumed to apply if Main or another kernel is selected.
- PG Steward retains Dataset/PG/CLI runtime acceptance. This task does not take PG Steward's role or modify PG Lab.
- RKB-METRIC-001 remains a separate active Global Driver/FQO investigation. Do not edit its packet, row or write scope.

## INVESTIGATION RESULT — 2026-12-30 — capability matrix and recommendation

| Capability | Main 154177798 | PG Lab 155273942 |
|---|---|---|
| Monitor/crawler and resumable state | **PROVEN component.** This kernel owns the existing monitor/crawler, source cursors, SQLite/checkpoint and outbox path. Current official status is COMPLETE with five monitor outputs; accepted Main run history shows monitor operation, but no current integrated RKB retrieval. | **NOT PROVEN.** The accepted PG Lab output set is a PG/CLI/OpenCode bundle (13 outputs); no monitor/crawler/checkpoint integration is evidenced there. Would require bringing the monitor and its persistent state into this kernel. |
| Latest Dataset and PostgreSQL | **NOT PROVEN in this runtime.** The accepted Main receipts contain no actual Dataset-backed PostgreSQL query path. Main v37 planned 20 RKB searches / executed 0; its executable returns `local_rkb_reader_not_bound`. | **PROVEN component.** PG-001 v23 opened the latest Dataset blob inside Kaggle as PostgreSQL 17.11, read-only; the current published Dataset still lists the same blob `pg-3eb13d3d20de2115a8c14f0034abea4d6a3ff592baaf6e7c1abb241bee0f6ada.blob` (9,315,246,080 B). |
| Shared RKB CLI and search | **NOT PROVEN.** The accepted Main runtime has no bound local reader/CLI; planned queries did not run. Existing native OpenCode PR #12 is supporting code only and remains open/unmerged. | **PROVEN component.** The shared CLI used the existing search implementation; three RU/DE/EN queries returned nine real passages/source IDs/page locators. |
| OpenCode native same-turn call | **NOT ACCEPTED in Main.** Main PR #12 is an unmerged supporting adapter candidate; the Main runtime receipt has no actual RKB same-turn result. | **PROVEN component baseline.** PG Lab v25 has an accepted native OpenCode same-turn receipt `d760c931c246312264b11ab1129bdd7532e93d0a98839ad71b82f17daf99876b`. This is not final integrated-runtime acceptance. |
| Gemini GenerateContent + hosted Gemma native calls through shared controller | **UNKNOWN.** No Main same-turn receipt or current controller eligibility evidence. | **UNKNOWN.** Mock/source contracts exist; exact PG-Lab controller/secure-input/model eligibility and live same-turn receipts remain unproven. FIOO sponsor is independently re-scoping the provider work to the selected final runtime. |
| All required components in one runtime | **NOT ACCEPTED.** Monitor exists; Dataset/PG/CLI/OpenCode/Gemini/Gemma co-location has not been demonstrated. | **NOT ACCEPTED.** Dataset/PG/CLI/OpenCode exist; monitor integration and Gemini/Gemma live path have not been demonstrated. |

**Fresh official read-only runtime observations:** DevCoveer Kaggle CLI was executed with `project=rkb-comment`, returned profile `zigomaro`, cwd `/home/dev/projects/rkb-comment`, exit 0 and `timed_out=false`. Main `kernels status` returned `KernelWorkerStatus.COMPLETE`; `kernels files` listed five monitor outputs dated 2026-12-30 10:58 UTC. PG Lab `kernels status` returned `KernelWorkerStatus.COMPLETE`; `kernels files` listed thirteen PG/CLI/OpenCode outputs dated 2026-12-29 18:48 UTC. Both are distinct output sets, not evidence of co-location.

**Recommendation — Main 154177798 as the first target to integrate.** The decisive factor is preservation of the already-running monitor/crawler, source cursors, SQLite/checkpoint/outbox and intake progress. The final product's primary production path begins with that stateful monitor; selecting PG Lab would require moving or re-establishing that stateful monitor path inside the PG/CLI kernel. The Main path is therefore the preferred direction to assess first, while retaining PG Lab v23/v25 as the retrieval regression baseline.

**Strongest counterargument:** PG Lab already proves four closely related components (Dataset, PostgreSQL, shared CLI and OpenCode). The actual engineering effort of attaching the Dataset and bringing the reviewed CLI/native tool into Main versus integrating the monitor into PG Lab has not been measured in source LOC or a runtime experiment. This comparison therefore supports a recommendation, not a proof that Main has lower implementation cost.

**Delegated technical default:** Main `154177798` is the implementation target under the owner's current instruction. Do not request an owner vote between Main and PG Lab. Re-evaluate only if new technical evidence proves Main infeasible; any alternative must preserve the one-runtime product contract and be documented with the exact counterevidence and least-risk path. RKB-INT-001 stays DRAFT until compatible source/Notebook/Dataset pins, Main runtime inputs and safety/one-writer prerequisites are proven. FIOO must revalidate controller and native handler eligibility in Main; PG-Lab-specific receipts remain component evidence only.

**Safety / side effects:** no kernel push/run/cancel, Dataset attach/detach, DB/SQL, provider call/spend, secret read, controller/ACL, VK, PR, source or Notebook mutation was made. This is read-only comparison only.

---

## Output and acceptance

DONE only when:
- Both candidate kernels have a source-backed capability matrix with no invented PASS and explicit UNKNOWNs.
- A defensible recommendation is stated, including the minimum value-bearing integration delta and why the alternative is not preferred.
- The evidence-backed Main default and rationale are recorded in canonical main. No additional owner selection is required; RKB-INT-001 moves only when technical input/compatibility prerequisites are proven.
- The registry and PRODUCT_COMPLETION_PLAN point RKB-INT-001 to the Main-default integration path and its concrete technical prerequisites.
- No kernel, Dataset, database, provider, controller, credential, ACL, VK, PR, Notebook or runtime mutation was made.

If evidence cannot establish Main compatibility, preserve the exact UNKNOWN and identify the smallest supported discriminator or technical alternative. Do not turn uncertainty into a request for an owner choice. RKB-INT-001 remains DRAFT only until the specific source/input/runtime prerequisites are proven.

## Safety and simplicity

Read-only source/metadata/status/output-list comparison only. Do not read protected SQLite or raw secrets; do not retry previously denied `kernels.get` / Kaggle MCP endpoints or local disk-quota failures. Do not download the Dataset blob to DevCoveer, use PG Lab as a permanent sidecar, create a bridge/service/queue/second data plane, or launch a no-op Notebook. No VK writes, DB/SQL writes, provider spend, ACL change, PR merge or deployment.
