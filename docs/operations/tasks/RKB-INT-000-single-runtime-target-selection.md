# RKB-INT-000 — Select the supported single-runtime target

**Task ID:** RKB-INT-000  
**Problem Key:** product.single-runtime.target-selection.compatibility  
**Task type:** INVESTIGATION  
**Priority:** P0  
**Status:** READY — bounded read-only candidate comparison; no runtime mutation or child Launcher is required.  
**Role sponsor:** Global Driver / Product Value Owner  
**Canonical repository:** onedayonemasterpiece/rkb-comment, default branch `main`.

## Outcome

Produce an evidence-backed, owner-decidable selection of the one Kaggle kernel that will host the final RKB Comments product: monitor/crawler + latest Dataset-backed read-only PostgreSQL + one shared RKB CLI + native OpenCode, standard Gemini and hosted Gemma callers.

This is the missing decision-producing predecessor to RKB-INT-001. RKB-PIPE-001 is DONE for architecture only; it accepted one runtime but did not select a kernel. RKB-INT-001 therefore remains DRAFT until this task produces the exact candidate comparison and the Product Value Owner records the final selection. Do not silently select a kernel or treat this task's recommendation as owner approval.

## Current candidates and evidence boundary

- **Main** `zigomaro/rkb-vk-comments-monitor`, kernel `154177798`: owns the existing monitor/crawler and its SQLite/checkpoint/output contract. Its last observed official kernel status is COMPLETE; the current official output listing has five monitor artifacts. Existing accepted monitor evidence is historical and does not prove a current integrated retrieval runtime.
- **PG Lab** `zigomaro/rkb-pg-opencode-lab`, kernel `155273942`: accepted temporary Dataset→read-only PostgreSQL→shared CLI→OpenCode baseline. PG-001 v23 Notebook SHA-256 `aee1ce994ecf04452e6ef58784ad8f116ed335fb8a0ab6b26c9a11c4a8e85128`; three RU/DE/EN queries returned nine real passages. The latest Dataset blob used there remains present in the published Dataset. Its current official output listing has 13 PG/CLI/OpenCode artifacts. It does not prove monitor/crawler integration.
- Neither output listing, a provider COMPLETE status, a mock suite or an open PR proves that one kernel already hosts all required components. Main is the natural first candidate because it owns the monitor; PG Lab is the strongest retrieval baseline. Neither is preselected.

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

## Output and acceptance

DONE only when:
- Both candidate kernels have a source-backed capability matrix with no invented PASS and explicit UNKNOWNs.
- A defensible recommendation is stated, including the minimum value-bearing integration delta and why the alternative is not preferred.
- The exact decision required from the Product Value Owner is stated; the owner's final selected kernel and rationale are recorded in the canonical task/plan before RKB-INT-001 moves to READY.
- The registry and PRODUCT_COMPLETION_PLAN point RKB-INT-001 to this task and the owner-selection gate.
- No kernel, Dataset, database, provider, controller, credential, ACL, VK, PR, Notebook or runtime mutation was made.

If existing evidence cannot distinguish the candidates, close this investigation only with the exact UNKNOWN and smallest authorized in-Kaggle discriminator; request the Product Value Owner's selection rather than fabricate a choice. RKB-INT-001 stays DRAFT until that selection and exact compatible source/input pins are recorded.

## Safety and simplicity

Read-only source/metadata/status/output-list comparison only. Do not read protected SQLite or raw secrets; do not retry previously denied `kernels.get` / Kaggle MCP endpoints or local disk-quota failures. Do not download the Dataset blob to DevCoveer, use PG Lab as a permanent sidecar, create a bridge/service/queue/second data plane, or launch a no-op Notebook. No VK writes, DB/SQL writes, provider spend, ACL change, PR merge or deployment.
