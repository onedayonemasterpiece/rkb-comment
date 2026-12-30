## CURRENT OWNER DECISION — 2026-12-30 — Main is the default integration target; no owner-choice gate

The owner's instruction in the current `rkb-comments-tasks` window resolves the target direction: use Main kernel `zigomaro/rkb-vk-comments-monitor` / `154177798` as the default implementation target because it already owns the monitor/crawler and resumable SQLite/checkpoint/outbox state. Do not pause this task for another Product Value Owner selection or treat the old selection request below as a prerequisite. Re-evaluate the target only if fresh technical evidence proves Main infeasible or the owner explicitly changes the product direction. This target direction is not integrated-runtime acceptance and does not relax any safety, one-writer, technical-input or same-run acceptance requirement.

### Current source/input qualification (read-only evidence, 2026-12-30)

- Official Kaggle CLI, project `rkb-comment`, profile `zigomaro`: Main kernel status returned `KernelWorkerStatus.COMPLETE` (exit 0). A read-only `kernels pull` fetched the exact current source; file SHA-256 `cc9b8d00e174528c46b0a880bee7ed18dcad01dff04ecd42dae30f12ec2d4e95`, 282,422 bytes; bounded local read reported `changed_during_read=false`. This is a source pin, not a new run or proof of retrieval integration.
- Main `kernel-metadata.json` SHA-256 `79a4104f2189ebebd902f9acf3a1e77b352c5017a29c550386a176da581818ea`, 735 bytes. It identifies kernel `154177798`; `dataset_sources` currently contains only `zigomaro/rkb-vk-comments-key-26122416448f1c3e`, `zigomaro/rkb-vk-comments-secret-26122416448f1c3e`, and `zigomaro/rkb-vk-comments-state-26122416448f1c3e`; `kernel_sources=[]`. Thus the latest RKB PostgreSQL Dataset and a CLI source package are **not currently attached** to Main.
- The current official CLI listing for `zigomaro/rkb-pg-checkpoints` includes `pg-3eb13d3d20de2115a8c14f0034abea4d6a3ff592baaf6e7c1abb241bee0f6ada.blob` (9,315,246,080 bytes), `journal-control.json` (1,871,842,809 bytes), `journal-delta.json` (189,262,373 bytes), `base-manifest.json` (2,769 bytes) and `source-control.json` (19,478 bytes); listing timestamps are 2026-12-28 19:43:56–19:46:03. Dataset slug and named files are pinned; no local blob download or Dataset mutation occurred. The listing does not supply an independently verified file SHA or numeric Dataset version, and neither is invented here.
- A read-only pull of PG Lab kernel `155273942` returned Notebook SHA-256 `5f2b88874a32d312008ec46f2a03a89b7d0148f3a76bab01cd8690a903bba49b` (113,685 bytes) and metadata SHA-256 `96ba55989bbff5b5431dacf2ebb7947b345a9578062649493e8f61814a6e6f37` (594 bytes). Its metadata attaches `zigomaro/rkb-pg-checkpoints` and has `kernel_sources=[]`. This is a component reference only; it does not make PG Lab the target or prove monitor co-location.
- Shared CLI source candidate: RKB Comments PR #6 remains OPEN / UNMERGED. Its current source branch HEAD is `09da12ccf41f67fffe9550505c9f4fe32f023d33`; `scripts/production/rkb_pg_search_cli.py` blob `6b3d8db338f70c4cfd0751d0ca2b935998d036ed`; its pinned focused test passed 19/19. The CLI imports existing `regional_knowledge.kaggle_protocol`, `regional_knowledge.kaggle_search`, `psycopg` and the existing BGE worker; these imports are not yet proven in Main.
- Native OpenCode adapter candidate: RKB Comments PR #12 remains OPEN / UNMERGED. Exact head `b30f61de30f94c252bd37225432c92ee47c5179f`; plugin blob `b14b43d37b3e885f5b20e80c70c7809213786348`; focused native suite previously passed 2/2 in PG Lab v25, not Main. It requires the existing CLI path/environment and does not prove Main same-turn execution.
- Upstream package candidate: RKB-PG-005 records regional-knowledge-base PR #998 head `016bbfba7afe01b2767ca1416e902951b0a287c5`, still OPEN / UNMERGED / undeployed; actual wheel `regional_knowledge_base-0.1.0-py3-none-any.whl`, 1,144,414 bytes, SHA-256 `87385accc695cad66e9b7126ab6d039e2d0799d08abb9c8fd6acaf6ff4dfb701`; existing CI passed 4,644 tests on each of Python 3.12 and 3.13. This proves wheel packaging/import tests, not that the wheel is installed or importable in Main.

### Readiness disposition

Main is the default target and the target-selection/owner-vote gate is removed. `RKB-INT-001` remains DRAFT because exact source candidates and the Dataset identity are not the same as a compatible, ready Main runtime input: Main currently has no `rkb-pg-checkpoints` Dataset attachment; same-runtime importability of `psycopg`, `regional_knowledge`, `rkb_reader` and the BGE worker is UNKNOWN; Main's installed OpenCode CLI/plugin runtime and its ability to perform the native same-turn call are not proven. The next actionable prerequisite is a bounded Main-specific dependency/launchability qualification using existing authorized, redacted/runtime-source evidence, then a changed Notebook candidate that attaches the Dataset and carries the pinned CLI/adapter inputs. Do not re-run the unchanged Notebook, copy the PostgreSQL blob to DevCoveer, infer a live PASS from PR/CI/mock/PG-Lab receipts, or start provider requests. FIOO-008 remains the separate owner of Gemini/Gemma live same-turn eligibility/proof for this same Main target.

No code, Notebook, kernel, Dataset, database, SQL, provider, VK, secret, PR, merge or deployment mutation was performed during this qualification. The temporary source pulls are read-only source evidence only.

---

## CURRENT OWNER GRAPH CORRECTION — 2026-12-30 — INT-000 is the explicit runtime-selection predecessor

RKB-PIPE-001 is DONE for architecture and stage contracts; it did not select the final kernel. RKB-INT-000 is DONE for the evidence-backed candidate comparison and recommends Main 154177798 first to preserve the existing monitor/crawler and resumable state; PG Lab 155273942 remains the proven retrieval baseline. The Product Value Owner's explicit final-kernel selection is still pending. RKB-INT-001 remains DRAFT until the owner records the selected kernel and exact compatible source/Notebook/Dataset pins are available.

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
**Status:** DRAFT — Main kernel 154177798 is the default integration target by current owner direction; no additional owner selection is required. Do not dispatch until the Main-specific Dataset/package/import inputs, one-writer state and execution prerequisites are technically qualified.  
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
- **Target decision (hard prerequisite):** RKB-PIPE-001 is DONE for architecture only; RKB-INT-000 is DONE for the candidate comparison and recommends Main 154177798 first. The Product Value Owner must explicitly accept Main or select PG Lab 155273942, record the rationale, and pin the selected kernel's exact source/Notebook/Dataset inputs. RKB-INT-001 cannot become READY before that owner decision and those pins are recorded.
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


## 2026-12-30 — Main seam requalification (Global Driver)

- Official Kaggle CLI `kernels status zigomaro/rkb-vk-comments-monitor` returned exit 0 and `KernelWorkerStatus.COMPLETE`. No active operation remains to observe, and no new push/run was made.
- Current Main Notebook SHA-256 `cc9b8d00e174528c46b0a880bee7ed18dcad01dff04ecd42dae30f12ec2d4e95` (282,422 bytes); metadata SHA-256 `79a4104f2189ebebd902f9acf3a1e77b352c5017a29c550386a176da581818ea` (735 bytes). Both read-only reads reported `changed_during_read=false`.
- Metadata attaches only VK key/secret/state Datasets; `zigomaro/rkb-pg-checkpoints` is not attached and `kernel_sources=[]`. Complete source scans found no `psycopg`, `regional_knowledge`, `rkb_pg_search_cli`, `rkb-search` or `pip install` references. This establishes no explicit attachment/package reference in this artifact, not package absence from the Kaggle base image; runtime importability remains UNKNOWN.
- OpenCode v2 is already installed in Main cell `rkb-opencode-runtime`: it uses a clean signed-out Kaggle HOME, removes inherited `OPENCODE_*` values, supplies no OpenCode API key, and denies websearch/webfetch. OpenCode binary installation is not the defect. Its tool configuration does not register native `rkb_search`.
- Exact Main failure seam: cell `rkb-opencode-runtime`, `run_opencode_rkb_screening()`, lines 692–695 reads `globals().get(RKB_LOCAL_SEARCH)`; without a callable it returns `reason=local_rkb_reader_not_bound`. The monitor calls this function from cell `rkb-filter-and-opencode`, line 144. This matches the prior actual Main receipt with 10 `local_rkb_reader_not_bound` audit rows. Root cause is the missing search callable/native tool integration, not the OpenCode binary.
- Existing candidate pins were re-read from their PR heads: shared CLI PR #6 head `09da12ccf41f67fffe9550505c9f4fe32f023d33`, CLI blob `6b3d8db338f70c4cfd0751d0ca2b935998d036ed`; native OpenCode plugin PR #12 head `b30f61de30f94c252bd37225432c92ee47c5179f`, plugin blob `b14b43d37b3e885f5b20e80c70c7809213786348`; worker-wheel PR #998 head `016bbfba7afe01b2767ca1416e902951b0a287c5`, wheel SHA-256 `87385accc695cad66e9b7126ab6d039e2d0799d08abb9c8fd6acaf6ff4dfb701`. These candidates remain open/unmerged and are not Main runtime proof.
- Devserver simplicity: the failure affects each monitor post requiring historical RKB evidence; the observed defect is 10 prior audit rows plus the source-level `local_rkb_reader_not_bound`; the root is the missing native RKB CLI/tool binding. Reuse the existing fused-search CLI and native OpenCode plugin. Do not add a second retriever, MCP/HTTP bridge, controller, transport, queue, retry or readiness gate.
- Distinguishing acceptance remains one genuinely changed Main Notebook run with the latest Dataset attached: the shared CLI opens Dataset PostgreSQL read-only and a native OpenCode model turn calls `rkb_search`, receiving real passage/source IDs and locators in that same turn, while monitor progress/checkpoint is preserved. No such run or runtime import test was performed in this window.

Disposition: keep `RKB-INT-001` at `DRAFT`; the latest Dataset is not attached and Main same-runtime package imports/native tool execution remain unproven. No implementation child Launcher job is dispatched from DRAFT. Next action is to assemble the changed Main Notebook from exact existing CLI/plugin/worker candidates, attach the Dataset through Main kernel metadata, then run one authorized changed version and verify same-run outputs/checkpoint. No owner decision is needed. No SQL/DB/Dataset/VK/provider/PR/branch/deploy/worktree mutation occurred in this qualification.
