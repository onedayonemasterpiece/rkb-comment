# Historical RKB Comments task-decomposition snapshot — SUPERSEDED

**Disposition:** This file is retained only as historical evidence of an earlier decomposition (snapshot cut 2026-12-31T02:14:08Z). It is NOT a task registry, live dependency graph, task selector, status source, ownership map or next-action source. Do not use, update or extend it as operational task state.

The owner has directed that there be exactly one task registry: `docs/operations/IMPLEMENTATION_TASKS.md` on the default `main` branch. The broad parent `RKB-INT-001` has been retired and its useful outcomes redistributed into independently valuable atomic tasks in that single registry. Product requirements and architecture remain in `PRODUCT_COMPLETION_PLAN.md`; individual packet paths are linked from the one registry. Preserve this file unchanged below as a historical snapshot only.

## Current lifecycle correction — 2026-12-31T02:45Z — FQO sponsor review

RKB-EXP-003 is **DRAFT**, not BLOCKED: its missing 30–50-post corpus is a product-generated output owned by EXP-004 after INT-001's Main Notebook writer is released. No external authority/capability or owner export is missing; the corpus remains 0/30–50, so EXP-003 is not READY yet. EXP-001 is DONE for its frozen protocol deliverable; this does not imply live corpus, labels, paired calibration or product acceptance. FQO START/TAKEOVER was posted in active Slack root at `1798685071.265229` (window `2ec20563-3a40-478e-a078-6dddb2a0ee6c`). Historical evidence and attempt records remain intact.

This document is the consolidated navigation map for the entire product graph. It does not replace the canonical task registry, task packets, Handoff, append-only Worklog or Slack ownership receipts. It adds no scheduler, registry, queue, lease, service or other coordination infrastructure.

## 1. Product outcome and boundaries

The core product outcome is a durable, machine-readable registry of original VK posts that pass positive screening and have actual RKB evidence supporting later comment composition. Every positive record must preserve exact native owner/post IDs, permalink, complete original text, community and timestamps, attachment/reference context where available, capture provenance, screening outcome/reason/model provenance, actual RKB document/book/passage/source IDs, printed-page locator, excerpts, uncertainty and incomplete/abstention semantics. Candidate identity is stable and idempotent across cycles. Negative, uncertain, disputed and unavailable decisions remain auditable but do not enter the positive registry.

The three required inference callers are:
1. OpenCode native tool calling;
2. standard Gemini GenerateContent function calling;
3. hosted Gemma GenerateContent function calling.

Each must call the same provider-neutral RKB CLI and return real latest-Dataset-backed PostgreSQL evidence to its own same model turn. Gemini and Gemma use the existing strict shared controller and accounting route. Gemini Live is optional research, not a fourth required caller.

Explicitly outside this product: generated comment/reply text, drafts, ChatGPT list-processing, reply-opportunity selection, owner-review UI/workflow and VK publication. Optional comment/nested-reply context is a separate branch, gated by an already-positive candidate and an authorized identity-preserving read route.

## 2. Invariants and fixed decisions

- One final runtime: Main Kaggle kernel zigomaro/rkb-vk-comments-monitor / 154177798 is the owner-directed default and owns the monitor/crawler/checkpoint. PG Lab 155273942 is a component/debug baseline only.
- Latest Dataset zigomaro/rkb-pg-checkpoints; PostgreSQL read-only; DB writes = 0; Dataset mutations = 0; VK writes = 0; raw secrets exposed = 0.
- One shared CLI/search algorithm. No second database, CLI, controller, transport, MCP/HTTP/socket bridge, cross-kernel bridge, local Dataset copy, queue, daemon or service.
- Preserve existing GoogleAIClient/SecretsProvider/shared-controller reservation, usage and finalization route. No direct-key bypass or controller bypass.
- Preserve UR-025 exactly: keep; strong history; strong historical anchor; explicit/implicit/comparison regional relevance; high commentability; media_unverified=false. No filter/threshold or model rotation/retry/fallback changes without the owning quality/provider task and evidence.
- Every Kaggle execution must be value-bearing: tested integration/fix, concrete instrumentation or a predeclared controlled experiment. No repeat-only/no-op run.
- Runtime state and task lifecycle are separate. Main may be RUN-READY while INT-001 remains IN_PROGRESS; a provider/model error is not automatically task-level BLOCKED; VERIFY requires sponsor readback.
- Keep four independent accountabilities: Global Driver, PG Steward, FIOO, FQO. A task claim is not a role claim. One writer per overlapping source/workspace/kernel.
- Preserve every prior attempt, unique worktree, untracked file, output bundle and UNKNOWN. Do not cleanup/reuse a workspace merely because it is inactive.

## 3. Verified integrated-runtime snapshot

Main kernel 154177798 is officially KernelWorkerStatus.COMPLETE. Kaggle outer versions /43=ERROR and /44=COMPLETE resolve to one inner run, not two independent cycles: rkb-vk-monitor-20261231T003719Z, cycle_complete, module commit 79f4010ca709f190078fbb9fc2dd221c2682c672. The output receipt hashes match the same bundle. One exact push/request/operation receipt linking candidate Notebook SHA f221cbbe8a1e2f5e521bac337b07748e96fdd173a716b01f17d3cbb3e551856b to that provider run was not exposed; candidate-SHA → provider-run correlation remains UNKNOWN.

Read-only Dataset/PG evidence in that run:
- Dataset zigomaro/rkb-pg-checkpoints mounted; PostgreSQL 17.11, read-only default true, TCP disabled.
- 83-row read-only SQL inventory; 1,739 extracted files / approximately 9.31 GB.
- DB and Dataset mutations both zero.
- Shared CLI setup completed; no database or Dataset write.

Key same-run receipts (SHA-256):
- run receipt: 0d544adb0f048b5abcd2ac0d8e1106b829933336f3de1c2518474022665cd3e6
- PG direct-open receipt: 337423b8914aa7dcc915eb6d735b9ec745f7341d89e1d274fc26646477e5c85b
- checkpoint-integrity receipt: 4fbbb925225b8734992e371a4118d0bf69ee646e04c541fd166c9cbf1e1cc4a7
- native receipt: 1ef77ba54637fc18aeec6d484481a5af086be79bd9639447d7ac8cacd1dda761
- monitor log: 3506171c6a05a26530ed4dd43397116deff909d89a3f186d162ac0be0ad44fe1
- triage audit: f05b7ffde13337c78d167ad45d33c8e1c9a371acf968f7a50a8dadce54f0b684
- model inventory: e60f0cb911c78db0139e0587488ec85c081e7ddf25c5fee15a28eba850b43ad0
- monitor native receipts JSONL: zero bytes; SHA-256 e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855

The checkpoint report says SQLite output 3,203,072 bytes / kernel-authored SHA 693a88ee4da9a9f2ac4d811fd12330e357fd43527b024dd094e9d1aeee28a464; restored input 2,936,832 bytes / SHA 2025075c7920a3027338a08b0d78cbf3becd3219bd32bd64cf3dd134360957bd. The local binary could not be independently rehashed; treat the output SHA as kernel-authored receipt evidence, not a local rehash.

OpenCode boundary: a separate same-run nested test returned passage c44b4edc-c544-5fe9-9d42-ad578af43485, source 3b415103-a921-4008-b5d6-b0d418b06588, pages 309/317, Karl Faber 1840, invocation 81db189b-ae86-4406-8d7b-35dfab8de913, in 1,740.481 ms. Its receipt also says mock_turn_status=passed; runtime was clean_signed_out, with no API key or pre-existing auth file, and no exact provider/tool-message IDs. It is a standalone test-harness result, not qualified authentic provider-originated monitor-turn acceptance.

Monitor boundary: 28 posts were triaged, all review; 20 source samples were 1 include / 4 exclude / 15 review; candidate_count=0; RKB queries planned = 0; RKB searches = 0; monitor-native tool calls/evidence = 0. All 28 post-level attempts became review / opencode_provider_unavailable for opencode/crux-alpha-free. Run model ledger: 49 attempts = 8 inference_ok, 1 provider_free_limit, 40 inference_error (12 source, 28 post). Seven other model IDs had one success each; this does not qualify those models for the exact RKB tool turn. Safe receipts do not expose provider response bodies or egress identity. No permanent region/model block is proven; no model rotation/retry/fallback is authorized.

INT-002 disposition: NO_CHANGE for internal PG/shared-CLI/fused-search repair. No second Main operation or speculative code child is justified. Parent INT-001 remains open because the required product path is not yet demonstrated and the exact source/run correlation is still unknown.

## 4. Dependency graph and critical path

FIXED BASELINES / DECISIONS
- PIPE-001 DONE: one-runtime architecture and stage contract.
- INT-000 DONE: Main 154177798 selected as the default.
- PG-001 / PG-008 and FIOO-002/003/004: accepted component/source contracts.
- MAIN-004/006/007: supporting code/diagnosis; not final product acceptance.

G3 — INTEGRATED MAIN RUNTIME
- INT-001 (P0, IN_PROGRESS; parent outcome).
- INT-002 = NO_CHANGE (terminal readback done; no internal repair).
- MAIN-008 = VERIFY (exact native OpenCode tool-turn attribution).
- FIOO-009 = IN_PROGRESS (ordinary-run model/provider evidence; FIOO owner).

G4 — THREE NATIVE SAME-TURN CALLERS
- OpenCode native RKB path (INT-001 + MAIN-008 + FIOO-009 evidence).
- FIOO-005 Main process/handler/CLI/controller co-location qualification.
- FIOO-008 standard Gemini followed by hosted Gemma live same-turn calls.

G5 — CORPUS / QUALITY
- INT-001 releases Main writer.
- EXP-004 captures the source-complete pre-filter sequence in Main.
- EXP-003 validates/pins 30–50 consecutive originals and source-native continuity.
- EXP-001 owns the frozen three-caller protocol and denominator design.
- EXP-005 creates blind labels and adjudication bound to the exact corpus SHA.
- EXP-002 performs paired three-caller calibration only after corpus, labels, INT-001 and all callers are accepted.
- SCREEN-001 persists the positive evidence-backed registry.

G7 — FINAL PRODUCT
- PROD-001 requires at least two consecutive normal integrated Main cycles, fresh same-run outputs/checkpoints, correct denominators, actual positive records and idempotent persistence.

Parallel / conditional:
- METRIC-001 NO_CHANGE → revalidate in integrated Main.
- METRIC-002 NO_CHANGE → reopen only on exact new integrated-Main defect.
- TUNE-001 DRAFT → only for named measured bottleneck and control.
- VK-001 → VK-002 is optional positive-post-only comment/thread context; not a core PROD-001 dependency.

Core critical path: INT-001/Main release → OpenCode real same-turn call + FIOO-005/FIOO-008 (all three callers) → Main prefilter corpus EXP-004/EXP-003 + blind labels EXP-001/EXP-005 → paired EXP-002 → SCREEN-001 → PROD-001. Corpus/label work and Gemini/Gemma caller qualification can run in parallel after INT-001 releases the Main writer; EXP-002 cannot begin until all required inputs are accepted.

## 5. Complete task inventory (33 unique IDs)

| Task | Status on main | Sponsor / lane | Outcome and next executable condition |
|---|---|---|---|
| RKB-MAIN-002 | SUPERSEDED | Global Driver | Prior Main-local Dataset/CLI topology was superseded by the one-runtime direction. Preserve its historical evidence; do not revive the second data plane. |
| RKB-MAIN-004 | DONE | Global Driver | Native OpenCode fixture adapter support accepted; PR #12 source remains supporting code, not deployment or product acceptance. |
| RKB-MAIN-005 | NO_CHANGE | Global Driver | Existing v37 monitor/post error isolation was sufficient for its bounded question; no new fix/run. |
| RKB-MAIN-006 | DONE | Global Driver | Source-triage provider error isolation; retain review semantics and source evidence. |
| RKB-MAIN-007 | DONE | Global Driver | Post-triage provider error isolation; conservative review handling accepted. No retry/fallback/rotation. |
| RKB-MAIN-008 | VERIFY | Global Driver; FIOO consumer | Exact OpenCode assistant/tool-call → provider/model attribution candidate at PR #12 head 4599a96a5b490adf0c3464288b2220b2ca00b912; offline helper test passed, but callback-level OpenCode v2.7.0 test is absent. Next: use only an already-available zero-cost runtime/callback fixture; otherwise preserve UNKNOWN. No merge/deploy. |
| RKB-INT-000 | DONE | Global Driver / Product Value Owner | Source-backed runtime comparison complete; Main default accepted. No further owner kernel vote. |
| RKB-INT-001 | IN_PROGRESS | Global Driver | Parent P0 product outcome: integrated Dataset/PG/shared CLI/monitor/OpenCode in Main plus actual same-turn passage/provenance and checkpoint continuity. INT-002 is closed NO_CHANGE; no extra internal repair child or repeat-only Main run. Remaining acceptance: genuine monitor/OpenCode model-originated RKB call; exact Notebook SHA ↔ provider run correlation; preserve/read back source IDs/pages/provenance. |
| RKB-INT-002 | NO_CHANGE | Global Driver | Terminal /43-/44 readback complete. NO_CHANGE means no internal PG/CLI/fused-search repair; it does not close INT-001. |
| RKB-RUN-001 | SUPERSEDED | Global Driver | Repeat-only run series withdrawn. Do not start unchanged sampling runs. |
| RKB-METRIC-001 | NO_CHANGE | Global Driver / FQO review | Component metric/denominator semantics reconciled; exact protected queue-row identities remain UNKNOWN under secret boundary. Revalidate contract in integrated Main. |
| RKB-METRIC-002 | NO_CHANGE | Global Driver / FQO review | No field-level defect demonstrated. Reopen only on new exact integrated-Main metric discrepancy. |
| RKB-TUNE-001 | DRAFT | Global Driver / FQO review | Only after a named measured parameter bottleneck, hypothesis, guardrails, control and stop criterion exist. No generic tuning. |
| RKB-FIOO-005 | BLOCKED (registry) | FIOO | Main handler/CLI/controller topology qualification. The currently stated blocker is INT-001 same-run acceptance/release, not an external permission denial; status semantics need FIOO sponsor review under AGENTS. No new transport/controller. |
| RKB-FIOO-006 | DONE | FIOO | Gemini Live optional architecture investigation. Not required core text caller. |
| RKB-OPS-001 | DONE | Global Driver | Launcher scoped source-handoff execution support is accepted; no repeated coordination infrastructure. |
| RKB-EXP-001 | DONE (protocol) | FQO | Frozen three-caller protocol, blind gold-label method, pre-filter denominator/continuity contract, generation accounting, paired statistics, metrics/guardrails and stop rule sponsor-accepted. Live corpus and paired execution remain downstream in EXP-004→EXP-003→EXP-005 and EXP-002; no live quality result is claimed. |
| RKB-EXP-003 | DRAFT | FQO | Validate/pin 30–50 consecutive originals and source-native cursor/page continuity from EXP-004's Main-produced artifact after INT-001 releases its writer. Current denominator 0/30–50; no owner export or external authorization is required. |
| RKB-EXP-004 | DRAFT | FQO | Main Notebook capture source-complete pre-filter sequence, using EXP-006 fixture. Only after INT-001 terminal acceptance releases Main writer. |
| RKB-EXP-006 | DONE | FQO | 35 synthetic row fixture + test accepted. Supporting test fixture only, not a real corpus or producer capture. |
| RKB-EXP-005 | DRAFT | FQO | Two blind labels per original on the validated EXP-003 corpus; third adjudicator for disagreements; SHA-pin artifact to corpus/manifest; independent readback. No provider calls. |
| RKB-VK-001 | BLOCKED | Global Driver | Optional read-only comment/thread reader qualification. Requires exact positive post locator from SCREEN-001 and an existing authorized identity-preserving public read route. This is a real external capability/authorization boundary; no alternative API or retry. |
| RKB-DRAFT-001 | SUPERSEDED | Global Driver | Comment/reply candidate drafting superseded by positive post registry output. |
| RKB-PIPE-001 | DONE | Global Driver | One-runtime architecture and stage contract accepted. |
| RKB-LIVE-001 | SUPERSEDED | Global Driver / FIOO | Gemini Live comment-drafting proposal outside current product; only optional live-screening research remains. |
| RKB-FIOO-008 | DRAFT | FIOO | Standard Gemini then hosted Gemma live same-turn Dataset-backed results through shared controller and CLI. Dispatch only after INT-001 writer release + FIOO-005 Main topology + source pins/contracts. |
| RKB-FIOO-009 | IN_PROGRESS | FIOO | OpenCode model availability observations. Latest ordinary-run ledger appended in commit 4d062fe6a1e941f1638cd0ad558eafa585e612a6; no catalogue repeat/probe/rotation. Next qualification must come from an already-justified ordinary value-bearing Main cycle and exact same-turn call. |
| RKB-PIPE-002 | SUPERSEDED | Global Driver | Cross-kernel handoff/bridge rejected; do not implement. |
| RKB-EXP-002 | DRAFT | FQO | Same-corpus paired live three-caller calibration. Requires EXP-003 validated corpus, EXP-005 blind labels, EXP-001 protocol, INT-001, FIOO-008 and OpenCode acceptance. |
| RKB-SCREEN-001 | DRAFT | Global Driver / FQO review | Persist positive evidence-backed post registry, stable native identity, full original data/provenance/RKB passage-page evidence, idempotent upsert and checkpoint continuity. Negative/uncertain/unavailable stay audit only. |
| RKB-VK-002 | DRAFT (optional) | Global Driver | Positive-post-only exact comments/nested replies and pagination, if the optional context extension is enabled. Not core PROD dependency. |
| RKB-DRAFT-002 | SUPERSEDED | Global Driver | Draft/comment/reply generation and ChatGPT consumption outside product. |
| RKB-PROD-001 | DRAFT | Global Driver / Product Value Owner | Final acceptance after every core dependency: ≥2 sequential normal Main cycles, same-run receipts/checkpoints, correct denominators, 3 caller paths, calibrated positive registry, metrics, idempotence and zero writes. |

The registry contains 36 task rows because RUN-001, METRIC-001 and TUNE-001 also appear in a resolved/index cross-reference. The inventory above lists each unique task once. Supporting packet families PG-001/PG-008 and FIOO-002/003/004 are accepted component baselines referenced by the plan; their evidence is not final product acceptance.

## 6. Four-role responsibility and non-overlap

| Role | Owns | Current task focus / handoff boundary |
|---|---|---|
| Global Driver | Main monitor/crawler, Main Notebook integration, source-pinned Kaggle runs and same-run output/checkpoint acceptance; sponsor acceptance for MAIN-008 and SCREEN-001/PROD-001 | INT-001 parent; MAIN-008 VERIFY. Never takes FIOO/PG/FQO by default. |
| PG Steward | Dataset/PostgreSQL restore/readiness and real shared CLI/search component proof | Current explicit relinquish 1798675760.273909; unheld at snapshot. PG-001/PG-008 are component baselines; no duplicate Main run. |
| FIOO | Model/provider availability, native caller topology, Google client/controller/accounting, Gemini/Gemma live same-turn evidence | FIOO-009 IN_PROGRESS latest packet append at 01:10Z; FIOO-005 BLOCKED; FIOO-008 DRAFT. Latest FIOO window relinquished at Slack 1798679424.296649. |
| FQO | Recall-first prefilter, corpus, gold labels, quality metrics and paired calibration | EXP-001/003/004/005/002 and quality review of SCREEN-001. Window/job `2ec20563-3a40-478e-a078-6dddb2a0ee6c` took FQO at Slack `1798685071.265229` and relinquished at `1798685217.590399`; unheld after result. |

A role may be taken only after the prior holder's explicit release or sufficiently reconciled stale ownership; task executors do not inherit role ownership. Do not bundle roles.

## 7. Latest evidence and uncertainty register

| Item | State | Interpretation / constraint |
|---|---|---|
| Main 154177798 | COMPLETE | Provider complete is not product acceptance. /43 and /44 are the same inner run. |
| Candidate Notebook SHA → provider run | UNKNOWN | Preserve exact source-to-run correlation UNKNOWN; do not infer from version or output folder. |
| Dataset/PG open | PASS | Same run, read-only, zero DB/Dataset mutations. |
| Standalone OpenCode test | PARTIAL SUPPORT | Real passage in test harness, but receipt has mock companion status and no exact provider/model/tool IDs. Not authentic normal monitor-turn qualification. |
| Monitor-native RKB calls | 0 | All 28 post attempts conservatively mapped to review/provider unavailable; the monitor never called RKB in this cycle. |
| Provider root cause for 40 Crux errors | UNKNOWN | No safe provider response body or egress identity retained. Don't infer global region block. |
| MAIN-008 callback attribution | PARTIAL | Offline matcher test passed; actual OpenCode callback integration not yet tested. |
| Gemini/Gemma same-turn | NOT ACCEPTED | FIOO-008 awaits runtime and topology readiness. |
| Corpus / accepted denominator | 0/30–50 | No source-complete pre-filter sequence. |
| Gold-label artifact | NOT CREATED | EXP-005 awaits exact corpus SHA/manifest. |
| Paired calibration | NOT RUN | EXP-002 remains downstream. |
| Positive registry | NOT ACCEPTED | SCREEN-001 remains DRAFT. |
| Repeatability | NOT ACCEPTED | PROD-001 needs ≥2 sequential normal integrated Main cycles. |
| Optional comment reader | BLOCKED | VK-001 exact read route/authorization not proven; optional only. |
| Tuning | NOT WARRANTED | No named measured bottleneck; TUNE-001 remains DRAFT. |

## 8. Immediate executable order

1. **Finish durable state/navigation reconciliation.** Use this document as the integrated map. Correct the stale first/current narrative in the registry and INT-001 packet that still says Main RUNNING / INT-002 OPEN; preserve those descriptions below as historical observations. Link this document from the task registry, Product Completion Plan and Handoff. Append a date-stamped Worklog entry; do not rewrite old entries.
2. **Sponsor-verify RKB-MAIN-008 (nearest disjoint Global Driver action).** Use its existing clean verification handoff src_7c3d801642f569b2a3bc3ea7 at candidate 4599a96... only if the existing physical workspace and test route can be addressed without entering any other handoff. Try the already-supported OpenCode v2.7.0 callback test with a fake local CLI only if that runtime is already installed/configured with zero provider spend; otherwise record the exact missing route as UNKNOWN. No paid/standalone provider request, no install, no PR merge/deploy. Keep VERIFY until the exact callback contract is exercised or the packet explicitly accepts the remaining bounded limitation.
3. **Do not launch Main/Kaggle now.** INT-002 found no internal PG/CLI/fused-search repair. No new changed Notebook feature/candidate or valid run receipt has been accepted for another Main operation. No repeat-only run.
4. **Preserve FIOO separation.** FIOO-009 must use ordinary value-bearing Main cycles only; no repeated catalogue/probe, no model selection/rotation from unrelated successes, no fallback/retry. FIOO-005 needs INT-001 acceptance/release and real Main topology proof. FIOO-008 then does standard Gemini followed by hosted Gemma through existing strict controller, with ordinary reservation/accounting readback.
5. **After Main writer release, FQO may sequence corpus work independently of callers.** EXP-004 capture → EXP-003 validate/pin corpus; EXP-001 protocol → EXP-005 blind label artifact; they may proceed in parallel where inputs permit. EXP-002 waits for both chains and three accepted live callers. Then SCREEN-001 and PROD-001.
6. **Optional work stays optional.** VK-001/002 only if comment context is explicitly enabled and only after positive registry/authorized route. TUNE-001 only with measured bottleneck. METRIC-002 only with a new exact field-level discrepancy.

## 9. Status/lifecycle reconciliation warnings

- Registry's first CURRENT OWNER DECOMPOSITION override and INT-001 packet's first CURRENT DECOMPOSITION override still show stale Main RUNNING / INT-002 OPEN. Newer Handoff + Worklog + task row show Main COMPLETE and INT-002 NO_CHANGE. Next canonical edit must replace only the first/current override and keep stale text further down as historical chronology.
- Lifecycle reconciliation: FQO sponsor review moved EXP-003 from BLOCKED to DRAFT because its corpus is produced by EXP-004 after INT-001 writer release; no external permission/capability or owner export is missing. EXP-001 is DONE for its frozen protocol deliverable; live corpus/labels/paired execution remain downstream. FIOO-005 remains in FIOO sponsor scope and was not changed in this FQO-only review. VK-001 remains a genuine external capability/authorization boundary.
- The latest FIOO-009 run43/44 ledger is appended in its packet commit 4d062fe...; canonical Worklog/Handoff should link to it so the same exact sample is not copied/queried again.
- The local default checkout is not current main: branch chatgpt/rkb-main004-opencode-fixture-backed-adapter-20261229, HEAD fade449786267f5f3a89d6b2dc627755f3076991, with many pre-existing untracked readback artifacts. Do not reset, clean or use it as task registry authority. Canonical task records are GitHub main.
- Current INT-001 workspaces, older child attempts and all inactive handoffs contain unique files; preserve. src_7c3d801... is the selected clean MAIN-008 verification handoff; src_c4564d75... is an inactive but unique-change Main integration handoff, not safe to delete. The complete handoff inventory at evidence cut counted 21 workspaces, of which only 2 were reported cleanup-safe. This decomposition does not authorize cleanup.

## 10. Canonical sources

- AGENTS.md — project and operational entrypoint, project boundary and lifecycle.
- docs/operations/IMPLEMENTATION_TASKS.md — authoritative status/ownership/task index and resolved-problem memory.
- docs/operations/PRODUCT_COMPLETION_PLAN.md — product gates and dependency graph.
- docs/operations/RKB_COMMENTS_HANDOFF.md — first CURRENT cross-task execution override.
- RKB_COMMENTS_WORKLOG.md — append-only chronology and receipts.
- docs/operations/WINDOW_LIFECYCLE_AND_EXECUTION_RELIABILITY.md — four-role lifecycle, worktree continuity and execution loop.
- docs/operations/tasks/*.md — each task's own detailed scope, acceptance and full attempt history.
- Slack root C0C8RT9JB2P / 1798653918.246599 — role claims and current coordination evidence; not the source of truth for task status.

**Do not delete, compact away or overwrite historical attempt records.** This decomposition is a navigation map; full per-attempt provenance remains in the task packet, Handoff, Worklog, Slack and immutable Git commits.
