## CURRENT OWNER GRAPH CORRECTION — 2026-12-30 — INT-000 is the explicit runtime-selection predecessor

RKB-PIPE-001 is DONE for architecture and stage contracts; it did not select the final kernel. The missing decision-producing task is now RKB-INT-000 (READY / INVESTIGATION / P0), which compares Main 154177798 and PG Lab 155273942 against the complete single-runtime capability matrix and returns an evidence-backed recommendation plus the exact Product Value Owner decision. RKB-INT-001 remains DRAFT until INT-000's comparison is accepted, the owner records the selected kernel, and exact compatible source/Notebook/Dataset pins are available.

RKB-PIPE-002 is SUPERSEDED and must not be used as a prerequisite or corpus-transfer route. RKB-DRAFT-002 is outside the current product scope (comment/reply drafting and owner review are not part of this product). The optional positive-only comment-context extension is RKB-VK-001 → RKB-VK-002 and does not block the core positive post-candidate registry acceptance unless explicitly activated.

FIOO-001/005 currently contain PG-Lab-specific runtime evidence and blockers. After INT-000 records the selected kernel, the FIOO sponsor must re-evaluate controller/handler eligibility in that exact target; PG-Lab evidence is not portable proof if another kernel is selected.

---

## CURRENT OWNER CORRECTION — 2026-12-30 — PIPE-001 done; runtime selection still open

RKB-PIPE-001 is DONE for the architecture/investigation deliverable. It establishes one final integrated runtime and explicitly removes Main-to-PG-Lab transport. It does not select the final kernel: Main 154177798 is first candidate because it owns the monitor; PG Lab 155273942 is the proven retrieval/debug baseline. Neither is proven to contain the whole product. Keep this task DRAFT until the owner/runtime selection, compatible source revisions and exact Dataset/Notebook inputs are evidenced. This override supersedes lower packet text that says PIPE-001 is still in progress; it does not authorize implementation dispatch.

# RKB-INT-001 — Converge the full RKB knowledge path into one selected Kaggle runtime

**Task ID:** RKB-INT-001  
**Problem Key:** product.single-runtime.dataset-postgres-shared-cli.native-callers  
**Task type:** NOTEBOOK_CODE  
**Priority:** P0  
**Status:** DRAFT — PIPE-001 architecture is accepted, but no final kernel is selected. Do not dispatch until one supported kernel and its exact compatible source/runtime inputs are confirmed.  
**Role sponsor:** Global Driver / Product Value Owner  
**Canonical repository:** onedayonemasterpiece/rkb-comment, default branch main.

## Owner-visible outcome

Every normal monitoring cycle must be able to pass an eligible original post through the same local RKB retrieval path and return real passages, source IDs, printed-page locators and provenance to the requesting model turn. The production path is one cohesive runtime containing monitor/crawler + latest Dataset-backed read-only PostgreSQL + one shared RKB CLI + native model callers. The kernel ID for this final runtime is deliberately unpinned in this packet until the PIPE-001 sponsor's architecture decision is accepted. Main kernel 154177798 is the natural first candidate because it already owns the monitor; PG Lab 155273942 is the current proven retrieval/debug baseline. Neither is silently selected as the final target by this DRAFT.

PG Lab kernel 155273942 is the accepted development/debug reference for Dataset→PostgreSQL→CLI and OpenCode same-turn behavior. It is not, by itself, the final integrated production runtime. Main kernel 154177798 is the first target to assess, not an accepted decision. PIPE-001 sponsor must record the chosen single kernel and why it can host the monitor, Dataset PostgreSQL, shared CLI and three native callers before this task can move to READY.

## Observed failure and root

The last accepted Main inner run rkb-vk-monitor-20261227T163630Z planned 20 RKB searches, executed 0 actual RKB CLI calls and recorded 10 local_rkb_reader_not_bound audit rows. the existing Main Notebook did not attach the Dataset and did not expose the shared local CLI to its OpenCode process. The separate PG Lab v25 run proves that the Dataset, PostgreSQL and CLI can work together in Kaggle, but does not place that path in Main's production monitor runtime.

**Who notices / how often:** the owner of the comments product, on every monitoring cycle that should screen posts using historical/regional RKB evidence.

**Root component:** the current development topology separates the monitor and accepted PG Lab retrieval path; the final product has not yet selected and proven a single integrated runtime. The problem is not a request for a remote bridge.

## Architecture contract

1. The latest published zigomaro/rkb-pg-checkpoints Dataset is attached to the PIPE-001-selected final kernel and opened there as PostgreSQL, using only the minimum startup needed. SQL remains read-only; preserve the existing retrieval algorithms and one shared provider-neutral RKB CLI.
2. The CLI runs in the same Kaggle runtime/filesystem as the PostgreSQL data. Reuse the existing search implementation; do not make a parallel retrieval engine.
3. OpenCode uses its native custom tool/plugin to invoke that CLI directly and receives actual correlated passages/source IDs in the same model turn.
4. Standard Gemini GenerateContent and hosted Gemma GenerateContent are separate native callers of the same CLI and existing shared controller. Their live same-turn proof is owned by FIOO-008 after the FIOO sponsor confirms controller/alias/model eligibility in the PIPE-001-selected runtime. No direct-key bypass or second controller.
5. Existing monitor/crawler intake, SQLite/checkpoint and item-local failure behavior continue in the integrated Notebook. Preserve UR-025 exactly.
6. PG Lab 155273942 remains a reproducible temporary comparison/debug baseline unless PIPE-001 explicitly selects it as the single final runtime and defines how the monitor/crawler is integrated there. It must not be used as a permanent external network or file-transfer endpoint.

## Dependencies and ownership

- **Accepted baseline:** RKB-PG-001 DONE (PG Lab Dataset-direct read-only PostgreSQL, shared CLI, 3 RU/DE/EN queries, 9 real passages); RKB-MAIN-001 DONE and RKB-MAIN-005 NO_CHANGE (Main locator/monitor findings); RKB-MAIN-004 DONE as supporting OpenCode adapter only. These are inputs, not final Main acceptance.
- **Target decision (hard prerequisite):** RKB-PIPE-001 is DONE for architecture only. RKB-INT-000 is the READY read-only comparison/decision packet; it must compare both candidates, make a source-backed recommendation and obtain/record the Product Value Owner's exact final-kernel selection. RKB-INT-001 cannot become READY until INT-000 is accepted, the selected kernel is explicitly recorded, and its exact source/Notebook/Dataset inputs are pinned.
- **Source support:** pin only reviewed compatible revisions of the existing shared CLI, native OpenCode adapter and Google structured client. Their current PRs are supporting candidates and remain open/unmerged; do not equate PR or mock completion with integration.
- **Providers:** FIOO-001 / FIOO-005 own shared-controller runtime eligibility and topology evidence; FIOO-008 owns separate live Gemini/Gemma same-turn receipts. Do not take FIOO ownership or send provider requests before the FIOO sponsor confirms the existing controller's active policy/route.
- **Downstream core path:** FIOO-008 (Gemini/Gemma live same-turn), EXP-002 (paired three-path calibration), SCREEN-001 (positive candidate registry), and PROD-001 (two-cycle core acceptance) depend on this single-runtime convergence in the exact kernel selected by INT-000. VK-001 → VK-002 is a separately gated optional extension for positive-only comment context; DRAFT-002 is superseded/out of scope.
- **Superseded route:** RKB-PIPE-002 is already SUPERSEDED by PIPE-001's accepted one-runtime design. Do not implement or depend on a Main→PG-Lab transfer, transport or corpus handoff.

## Ordered implementation

1. Consume the accepted RKB-INT-000 candidate matrix and recorded Product Value Owner selection. Verify the exact selected kernel, current Notebook/source pins and attached inputs from canonical main/official Kaggle readback; do not silently choose Main or PG Lab. Preserve dirty/untracked project state; do not substitute another checkout.
2. Assemble the smallest changed Notebook in the selected runtime that attaches the latest Dataset and opens its PostgreSQL files read-only in that same process. Reuse the existing PostgreSQL/CLI/search code; do not add a second CLI or a local Dataset copy.
3. Register the existing native OpenCode adapter beside the shared CLI in the same runtime. Keep the provider-neutral CLI request contract exactly query, source_ids, invocation_id.
4. Preserve Main crawler/checkpoint/outbox behavior and UR-025. Add no new queue, scheduler, lease, retry layer, controller, transport, MCP server, HTTP/socket bridge or permanent second DB.
5. Run the focused source/Notebook checks, then push the changed exact-SHA-pinned Notebook for the selected kernel through the official Kaggle route using profile zigomaro.
6. Debug the actual selected-kernel Kaggle run by stage: Dataset mount, PostgreSQL startup/read-only state, CLI import/start, search, native OpenCode discovery/tool call, correlated same-turn result, monitor checkpoint and output serialization. Correct only observed failures and rerun the distinguishing case.
7. Read back the exact same-run inner receipt, logs, output artifacts and checkpoint. Preserve real excerpt, book/document ID, passage/source ID, printed-page locator and provenance. A partial recall flag must remain truthful.

## Mandatory Kaggle execution and real debugging

**Required: the exact single kernel selected and pinned by the PIPE-001 sponsor.** Main kernel zigomaro/rkb-vk-comments-monitor, ID 154177798 is the first candidate to assess because it owns the monitor, but is not accepted as the final target yet. This is a runtime-delivery task, not a local mock-only task. Acceptance requires a genuinely changed Notebook SHA, official Kaggle push receipt, same-kernel run to terminal state, real in-Kaggle debugging and independent same-run output/checkpoint readback.

Capture: Notebook SHA-256; Dataset input identity; exact push/request/operation and run receipt; kernel ID; inner run status; logs/tracebacks; output names, bytes and SHA-256; read-only PostgreSQL proof; CLI invocation IDs; actual passages/source IDs/pages/locators/provenance; SQLite/checkpoint bytes/SHA and monitor/backlog deltas. Do not use a numeric Kaggle version field as a prerequisite. A no-op push/run does not count.

PG Lab kernel 155273942 is a comparison/debug reference only unless the PIPE-001 sponsor explicitly selects it as the single integrated runtime and the monitor is moved into it. Do not use it as a permanent separate receiver or build an inter-kernel transfer.

## Distinguishing acceptance

One changed run in the PIPE-001-selected final kernel must demonstrate all of the following in that same production runtime:

- Latest Dataset PostgreSQL is opened and queried read-only; database and Dataset mutations are zero.
- The existing shared CLI completes several source-backed queries and returns actual passages with exact document/source/page locators.
- A native OpenCode model turn initiates the direct CLI tool call and receives actual returned passage/source evidence in that same turn.
- The existing monitor/crawler still advances and persists its checkpoint/outbox without resetting existing backlog; item-local provider/search errors do not stop unrelated crawler progress.
- No VK comment/post/reply writes occur; no raw credential value is exposed.

This task does not claim Gemini/Gemma live acceptance; those are separate FIOO-008 gates, but must target the same integrated Main runtime.

## Safety and simplicity

- SQL/DB writes = 0; VK writes = 0; secret values exposed = 0.
- Existing shared Google controller only; no direct-key path or second controller.
- No PG-Lab bridge, MCP, HTTP, socket, kernel_sources code export, second Dataset reader, local Dataset download, daemon, queue or service.
- No PR merge/deploy. No Notebook mutation before a real changed candidate and its focused checks.
- Read and obey the Devserver simplicity skill before any executor prompt or code change: https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md.

## Closure

DONE only when the PIPE-001-selected final kernel has completed the changed Notebook Kaggle run and independent same-run readback, proving the Dataset→read-only PostgreSQL→shared CLI→native OpenCode same-turn path alongside preserved monitor/checkpoint progress. Any concrete Kaggle-runtime incompatibility must be reported with its exact error and smallest next correction; do not silently revert to a permanent two-kernel architecture. Overall product completion remains under RKB-PROD-001.
