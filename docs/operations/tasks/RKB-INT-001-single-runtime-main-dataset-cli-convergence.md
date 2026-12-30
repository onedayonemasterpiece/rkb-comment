# RKB-INT-001 — Converge the full RKB knowledge path into the Main Kaggle runtime

**Task ID:** RKB-INT-001  
**Problem Key:** product.main-runtime.dataset-postgres-shared-cli  
**Task type:** NOTEBOOK_CODE  
**Priority:** P0  
**Status:** DRAFT — not READY until the active architecture synthesis pins compatible source revisions and the Main-kernel execution inputs are confirmed.  
**Role sponsor:** Global Driver / Product Value Owner  
**Canonical repository:** onedayonemasterpiece/rkb-comment, default branch main.

## Owner-visible outcome

Every normal Main monitoring cycle must be able to pass an eligible original post through the same local RKB retrieval path and return real passages, source IDs, printed-page locators and provenance to the requesting model turn. The production path is one cohesive runtime: Main monitor/crawler + latest Dataset-backed read-only PostgreSQL + one shared RKB CLI + native model callers. The owner must not depend on a permanent second PG-Lab runtime or an invented cross-kernel transport.

PG Lab kernel 155273942 is the accepted development/debug reference for Dataset→PostgreSQL→CLI and OpenCode same-turn behavior. It is not, by itself, the final integrated production runtime. The intended convergence target is Main kernel 154177798; validate that target in Kaggle rather than assuming it is capable.

## Observed failure and root

The last accepted Main inner run rkb-vk-monitor-20261227T163630Z planned 20 RKB searches, executed 0 actual RKB CLI calls and recorded 10 local_rkb_reader_not_bound audit rows. Main's existing Notebook did not attach the Dataset and did not expose the shared local CLI to its OpenCode process. The separate PG Lab v25 run proves that the Dataset, PostgreSQL and CLI can work together in Kaggle, but does not place that path in Main's production monitor runtime.

**Who notices / how often:** the owner of the comments product, on every Main monitoring cycle that should screen posts using historical/regional RKB evidence.

**Root component:** the production runtime composition is split across two kernels; the Main monitor's model turn has no local RKB CLI/data path. The problem is not a request for a remote bridge.

## Architecture contract

1. The latest published zigomaro/rkb-pg-checkpoints Dataset is attached to Main kernel 154177798 and opened there as PostgreSQL, using only the minimum startup needed. SQL remains read-only; preserve the existing retrieval algorithms and one shared provider-neutral RKB CLI.
2. The CLI runs in the same Kaggle runtime/filesystem as the PostgreSQL data. Reuse the existing search implementation; do not make a parallel retrieval engine.
3. OpenCode uses its native custom tool/plugin to invoke that CLI directly and receives actual correlated passages/source IDs in the same model turn.
4. Standard Gemini GenerateContent and hosted Gemma GenerateContent are separate native callers of the same CLI and existing shared controller. Their live same-turn proof is owned by FIOO-008 after the FIOO sponsor confirms the supported Main-runtime controller/alias/model eligibility. No direct-key bypass or second controller.
5. Existing Main monitor/crawler intake, SQLite/checkpoint and item-local failure behavior continue in the integrated Notebook. Preserve UR-025 exactly.
6. PG Lab 155273942 remains a reproducible temporary comparison/debug baseline. It must not be used as a permanent network or file-transfer endpoint for Main.

## Dependencies and ownership

- **Accepted baseline:** RKB-PG-001 DONE (PG Lab Dataset-direct read-only PostgreSQL, shared CLI, 3 RU/DE/EN queries, 9 real passages); RKB-MAIN-001 DONE and RKB-MAIN-005 NO_CHANGE (Main locator/monitor findings); RKB-MAIN-004 DONE as supporting OpenCode adapter only. These are inputs, not final Main acceptance.
- **Architecture synthesis:** RKB-PIPE-001 is currently IN_PROGRESS under a separate read-only executor. Consume its completed contracts and counterexamples; do not edit its packet or overlap its task scope. Its old cross-kernel handoff proposal is not a prerequisite for this single-runtime path.
- **Source support:** pin only reviewed compatible revisions of the existing shared CLI, native OpenCode adapter and Google structured client. Their current PRs are supporting candidates and remain open/unmerged; do not equate PR or mock completion with integration.
- **Providers:** FIOO-001 / FIOO-005 own shared-controller runtime eligibility and topology evidence; FIOO-008 owns separate live Gemini/Gemma same-turn receipts. Do not take FIOO ownership or send provider requests before the FIOO sponsor confirms the existing controller's active policy/route.
- **Downstream:** FIOO-008 (Gemini/Gemma live same-turn), EXP-002 (paired three-path calibration), SCREEN-001 (production shortlist), VK-002 (conditional comment read), DRAFT-002 (owner-review drafts), and PROD-001 (final repeatability) depend on this Main-runtime convergence where applicable.
- **Not a dependency:** RKB-PIPE-002 Main→PG-Lab handoff. That packet is to be superseded; no cross-kernel transfer is needed when the full data plane is in Main.

## Ordered implementation

1. Refresh exact default-main source pins and inspect the current Main Notebook, attached inputs and existing monitor state. Preserve dirty/untracked project state; do not substitute another checkout.
2. Assemble the smallest changed Main Notebook that attaches the latest Dataset and opens its PostgreSQL files read-only inside the Main Kaggle process. Reuse the existing PostgreSQL/CLI/search code; do not add a second CLI or a local Dataset copy.
3. Register the existing native OpenCode adapter beside the shared CLI in the same runtime. Keep the provider-neutral CLI request contract exactly query, source_ids, invocation_id.
4. Preserve Main crawler/checkpoint/outbox behavior and UR-025. Add no new queue, scheduler, lease, retry layer, controller, transport, MCP server, HTTP/socket bridge or permanent second DB.
5. Run the focused source/Notebook checks, then push the changed exact-SHA-pinned Notebook through the official Kaggle route using profile zigomaro.
6. Debug the actual Main Kaggle run by stage: Dataset mount, PostgreSQL startup/read-only state, CLI import/start, search, native OpenCode discovery/tool call, correlated same-turn result, monitor checkpoint and output serialization. Correct only observed failures and rerun the distinguishing case.
7. Read back the exact same-run inner receipt, logs, output artifacts and checkpoint. Preserve real excerpt, book/document ID, passage/source ID, printed-page locator and provenance. A partial recall flag must remain truthful.

## Mandatory Kaggle execution and real debugging

**Required: Main kernel zigomaro/rkb-vk-comments-monitor, ID 154177798.** This is a runtime-delivery task, not a local mock-only task. Acceptance requires a genuinely changed Notebook SHA, official Kaggle push receipt, same-kernel run to terminal state, real in-Kaggle debugging and independent same-run output/checkpoint readback.

Capture: Notebook SHA-256; Dataset input identity; exact push/request/operation and run receipt; kernel ID; inner run status; logs/tracebacks; output names, bytes and SHA-256; read-only PostgreSQL proof; CLI invocation IDs; actual passages/source IDs/pages/locators/provenance; SQLite/checkpoint bytes/SHA and monitor/backlog deltas. Do not use a numeric Kaggle version field as a prerequisite. A no-op push/run does not count.

PG Lab kernel 155273942 is a comparison/debug reference only. Do not push it as a substitute for Main integration or build a permanent inter-kernel transfer.

## Distinguishing acceptance

One changed Main run must demonstrate all of the following in that same production runtime:

- Latest Dataset PostgreSQL is opened and queried read-only; database and Dataset mutations are zero.
- The existing shared CLI completes several source-backed queries and returns actual passages with exact document/source/page locators.
- A native OpenCode model turn initiates the direct CLI tool call and receives actual returned passage/source evidence in that same turn.
- The Main monitor/crawler still advances and persists its checkpoint/outbox without resetting existing backlog; item-local provider/search errors do not stop unrelated crawler progress.
- No VK comment/post/reply writes occur; no raw credential value is exposed.

This task does not claim Gemini/Gemma live acceptance; those are separate FIOO-008 gates, but must target the same integrated Main runtime.

## Safety and simplicity

- SQL/DB writes = 0; VK writes = 0; secret values exposed = 0.
- Existing shared Google controller only; no direct-key path or second controller.
- No PG-Lab bridge, MCP, HTTP, socket, kernel_sources code export, second Dataset reader, local Dataset download, daemon, queue or service.
- No PR merge/deploy. No Notebook mutation before a real changed candidate and its focused checks.
- Read and obey the Devserver simplicity skill before any executor prompt or code change: https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md.

## Closure

DONE only when a changed Main Notebook has completed the required real Kaggle run and independent same-run readback, proving the Dataset→read-only PostgreSQL→shared CLI→native OpenCode same-turn path alongside preserved Main monitor/checkpoint progress. Any concrete Kaggle-runtime incompatibility must be reported with its exact error and smallest next correction; do not silently revert to a permanent two-kernel architecture. Overall product completion remains under RKB-PROD-001.
