# RKB Comments — product completion plan

**Updated:** 2026-12-30 — reverse-planned single-runtime target. Canonical repository: onedayonemasterpiece/rkb-comment, default branch main. This is a static product/dependency plan, not a scheduler, queue, lease, role registry or service.

## Final product result

For every normal monitoring cycle, the owner receives a fresh, auditable shortlist of original VK posts and can review two distinct outputs:

1. A proposed comment for a suitable original post.
2. A proposed reply attached to one exact existing comment and its parent post/thread.

Each review item contains the exact original text, native IDs, permalink and timestamp; the proposed wording and rationale; real RKB document/book, passage and source IDs; printed-page locators; excerpts and provenance; selected model path; uncertainty, incomplete evidence and abstention. The owner reviews; the system never publishes to VK.

The required inference callers are exactly three: OpenCode native tool, standard Gemini GenerateContent function calling, and hosted Gemma GenerateContent function calling. Each initiates the same provider-neutral RKB CLI and receives real results in that same model turn. Gemini and Gemma use the existing shared controller/accounting path.

## Architecture decision: one runtime; exact kernel remains unselected

The final product must converge the monitor/crawler, latest Dataset-backed read-only PostgreSQL, the one shared RKB CLI and all native model callers into **one cohesive production runtime**. The one-runtime topology is accepted; the exact Kaggle kernel remains UNKNOWN pending supported runtime/input evidence. Main kernel 154177798 is the first candidate because it owns the monitor. PG Lab kernel 155273942 is the proven Dataset/PG/CLI/OpenCode debug baseline and could become final only if the monitor is integrated there. Existing receipts prove these components in separate kernels, not together.

RKB-PIPE-001 is DONE for stage architecture, boundaries, metrics, acceptance matrix and dependency roadmap. Its runtime finding is that there is no product requirement for a Main-to-PG-Lab transfer: choose one kernel and co-locate monitor, Dataset PostgreSQL, shared CLI and three native callers. RKB-INT-001 remains DRAFT until owner/runtime selection is supported by actual inputs and exact compatible source revisions. No kernel is silently selected.

RKB-PIPE-002 is **SUPERSEDED**: a cross-kernel handoff implements the wrong product topology. Preserve its packet as history; do not dispatch or implement it. No kernel_sources code bundle, MCP/HTTP/socket bridge, second DB/CLI/controller, queue, daemon or service is required or permitted.

## Reverse acceptance gates

| Gate | Final evidence | Work |
|---|---|---|
| G0 — Owner review | Two distinct durable review items (post-comment and reply-to-exact-comment), exact targets, RKB support, provenance, uncertainty/abstention, zero VK writes | DRAFT-001 → DRAFT-002 |
| G1 — Integrated data plane | The PIPE-001-selected runtime attaches latest Dataset, opens PostgreSQL read-only, executes one shared CLI and returns actual passages/source IDs/page locators | PG-001 baseline → INT-001 |
| G2 — Native model turns | OpenCode, standard Gemini and hosted Gemma each initiate their own native call to the same local CLI and receive actual evidence in the same model turn | INT-001 + FIOO-001/005 → FIOO-008 |
| G3 — Eligible post | Recall-first positive/negative/uncertain decisions, ranked shortlist, denominator-backed false-negative review on one common corpus | EXP-001 + EXP-003 → EXP-002 → SCREEN-001 |
| G4 — Exact reply target | Only positive posts trigger comment reads; exact native comment/reply IDs, parent/thread links and pagination completeness are proven | VK-001 → VK-002 after SCREEN-001 |
| G5 — Fresh intake and persistence | The monitor in the selected runtime keeps collecting original posts, source IDs, candidates and checkpoints while item-local failures remain isolated | Existing monitor + INT-001 + SCREEN-001 |
| G6 — Repeatability | At least two sequential normal cycles in the selected runtime, fresh readback, idempotency, persistence, no duplicates, error isolation and truthful partial status | PROD-001 |

## Dependency graph

~~~text
ACCEPTED BASELINES
  PG-001 DONE: temporary PG Lab Dataset -> read-only PostgreSQL -> shared CLI;
              3 RU/DE/EN queries, 9 real passages; OpenCode same-turn baseline
  MAIN-001 DONE / MAIN-005 NO_CHANGE: Main monitor/locator baseline,
              but last accepted Main run has 20 RKB requests planned / 0 actual
  MAIN-004 DONE: native OpenCode supporting adapter only; Main runtime not accepted
  FIOO-002/003/004 DONE: structured client and Gemini/Gemma mock contracts only

ROOT INPUTS / BLOCKERS
  PIPE-001 DONE: accepted stage contracts, metrics, acceptance matrix and roadmap;
      exact final kernel remains UNKNOWN; no cross-kernel transport
  FIOO-001 + FIOO-005 BLOCKED: existing shared-controller and native handler
      eligibility/topology must be proven for the final Main runtime
  EXP-001 BLOCKED + EXP-003 BLOCKED: common 30–50-post gold corpus unavailable;
      consume only a pre-existing, already-authorized owner export
  VK-001 BLOCKED: no exact verified_post plus approved identity-preserving
      public comment-read route/receipt
  DRAFT-001 BLOCKED: record/review contract needs the required real target
      examples and exact post/comment evidence

PRODUCTION CONVERGENCE
  INT-001 DRAFT: select one supported final kernel (Main 154177798 first
      candidate; PG Lab 155273942 proven retrieval baseline), then co-locate
      Dataset/PostgreSQL/shared CLI/native OpenCode with monitor; prove in Kaggle
      |
      +--> FIOO-008 DRAFT: standard Gemini + hosted Gemma live same-turn
      |    receipts through the existing shared controller and same CLI
      |
      +--> EXP-002 DRAFT: paired three-path calibration on the same
      |    verified corpus, after EXP-001/003 and FIOO-008
      |       |
      |       +--> SCREEN-001 DRAFT: calibrated recall-first decisions
      |              and ranked shortlist persisted in the selected runtime
      |                 |
      |                 +--> VK-002 DRAFT: read comments only for positive
      |                 |    posts; exact comment/thread identity + pagination
      |                 |
      |                 +--> DRAFT-002 DRAFT: separate post-comment and
      |                      reply-to-exact-comment review artifacts
      |                         |
      |                         +--> PROD-001 DRAFT: repeatable single-runtime
      |                              product acceptance over >=2 cycles
~~~

Additional edges: FIOO-008 requires FIOO-001/005, INT-001, PG-001 baseline and accepted FIOO-002/003 support. EXP-002 requires EXP-001 and EXP-003, INT-001, PG-001 baseline and all three live callers; the common corpus stays blocked until the authorized export exists. SCREEN-001 requires INT-001, FIOO-008, EXP-002 and the monitor baseline in the selected final runtime. VK-002 requires VK-001 plus SCREEN-001's positive-post gate. DRAFT-002 requires DRAFT-001, SCREEN-001, VK-002, FIOO-008 and INT-001. PROD-001 requires every preceding gate and exact accepted revisions.

**Superseded path:** PIPE-002 (Main→PG-Lab artifact handoff) is SUPERSEDED by the accepted one-runtime product topology. Preserve its packet for history; do not dispatch or implement it. No speculative bridge is allowed.

## Existing evidence and current limitations

- PG-001 is DONE for its scoped baseline: the latest Dataset was opened read-only as PostgreSQL in PG Lab kernel 155273942; three RU/DE/EN shared-CLI queries returned nine real passages. Its per-query bounded-candidate-recall limitation remains explicit; do not claim unbounded recall.
- Main's last accepted run remains stale/partial: 20 RKB requests planned, 0 actual CLI calls and 10 local_rkb_reader_not_bound audit rows. MAIN-005 is NO_CHANGE for monitor code only, not product completion. Main is a candidate runtime to assess first; final kernel selection remains open.
- MAIN-004 is supporting code only; PR #12 remains open/unmerged and no Main same-turn result is accepted.
- FIOO-002/003/004 are supporting/mock-contract results. PR #8 and events-bot-new PR #1168 remain open/unmerged. The recorded #1168 workflow is failed on 18 audit findings in two unchanged notebook files outside the PR diff; do not call it green or deployed.
- FIOO-001/005 are blocked on the existing shared-controller and safe runtime-eligibility evidence. The six provider keys are owner-confirmed present; this is not a missing-credentials task. Re-scope the runtime evidence to the PIPE-001-selected final kernel after it is pinned; do not repeat denied PG-Lab reads or bypass the controller.
- EXP-001 and EXP-003 are blocked because no admissible 30–50 consecutive original posts from the target community are available in the approved evidence. EXP-003 requires a pre-existing owner-supplied export/receipt; no VK API discovery or token workaround.
- VK-001 is blocked because no exact verified_post locator and approved identity-preserving public-read route/receipt are available. An admin/publisher resolver error is not proof public-read is denied.
- DRAFT-001 is blocked on the real exact post/comment inputs needed for a representative review contract; do not fabricate drafts or target IDs.
- PIPE-001 remains a separate active read-only architecture synthesis. Its result may refine stage contracts, but it does not authorize an invented bridge.

## Successor task register

| Task | Status | Depends on | Purpose | Kaggle runtime proof |
|---|---|---|---|---|
| INT-001 | DRAFT | PIPE-001 sponsor pins exact final runtime; PG-001 and accepted monitor/CLI/OpenCode contracts | Converge Dataset/PostgreSQL/shared CLI/native OpenCode with the monitor in the one selected runtime | **Required:** changed Notebook in the exact selected kernel; official push/run, in-Kaggle PG/CLI/OpenCode debug and same-run readback |
| FIOO-008 | DRAFT | FIOO-001/005, INT-001, PG-001 baseline, FIOO-002/003 | Two independent live Gemini/Gemma native same-turn results through the existing controller and CLI | **Required:** exact selected final kernel, two real provider turns, controller accounting, in-Kaggle debug and output readback |
| EXP-002 | DRAFT | EXP-001, EXP-003, INT-001, FIOO-008 | Paired three-path calibration on the same 30–50 verified posts (or fewer if stricter controller limits require it) | **Required:** exact selected final kernel, actual three-caller generations, cost/error ledger, false-negative audit and readback |
| SCREEN-001 | DRAFT | INT-001, FIOO-008, EXP-002, monitor baseline | Persist positive/negative/uncertain screening and ranked shortlist | **Required:** changed Notebook in the selected final runtime, real candidates, checkpoint continuity and in-Kaggle debug |
| VK-002 | DRAFT | VK-001, SCREEN-001 | Authorized bounded comment/nested-reply reads only for positively screened posts | **Required:** changed Notebook in the selected final runtime, real authorized read, exact IDs/pagination and debug/readback |
| DRAFT-002 | DRAFT | DRAFT-001, SCREEN-001, VK-002, FIOO-008, INT-001 | Persist separate post and exact-comment reply drafts plus owner review | **Required:** real post/comment/RKB evidence in the selected final runtime, persistence and review output debug/readback |
| PROD-001 | DRAFT | INT-001, FIOO-008, EXP-002, SCREEN-001, VK-002, DRAFT-002 | Final repeatable product acceptance | **Required:** selected final kernel; at least two sequential changed/real cycles and independent readback |

These successor packets are not automatically READY. Do not start FIOO-008 until controller eligibility and INT-001 runtime inputs are proven; do not start EXP-002 until its corpus and all live callers are available; do not start VK-002 until VK-001 and the positive-screen gate pass; do not start DRAFT-002 until the exact post/comment contracts and inputs exist. RKB-INT-001 is registered DRAFT and must not be dispatched as an implementation before PIPE-001's architecture result is reviewed and its exact source/runtime inputs are pinned.

## Mandatory Kaggle real-debugging

- **Production target: one kernel explicitly selected by PIPE-001 sponsor.** Main 154177798 is the first candidate to assess; PG Lab 155273942 is the proven retrieval baseline. INT-001, FIOO-008, EXP-002, SCREEN-001, VK-002, DRAFT-002 and PROD-001 require actual Kaggle execution in the selected runtime wherever they change or accept runtime behavior. A candidate is not accepted by local tests, a notebook build, a provider COMPLETE status or a PR.
- **PG Lab 155273942:** retain as temporary baseline/debug accelerator. Its existing Dataset/PG/CLI/OpenCode receipts are reusable evidence for components and regression comparisons. It becomes a final runtime only if the PIPE-001 sponsor explicitly selects it and the entire monitor/crawler product is integrated there.
- For every runtime-delivery task: use a genuinely changed exact-SHA-pinned Notebook, official DevCoveer/Kaggle push receipt, follow that same operation to terminal, debug the actual failing stage inside Kaggle, capture the inner result/logs/output artifacts, and independently read back the same-run outputs and checkpoint. Record Notebook SHA-256, Dataset input identity, kernel/run/operation IDs, output names/bytes/SHA-256, request/invocation IDs, actual passage/source IDs/pages and controller usage/accounting. Do not use a numeric Kaggle version field as a prerequisite. No-op push/run does not count.
- DevCoveer mock/fixture tests are supporting evidence only; they never replace actual runtime behavior and readback in the PIPE-001-selected kernel.

## Invariants

One final production runtime in the exact kernel selected by PIPE-001 sponsor; one Dataset-backed read-only PostgreSQL data plane in that runtime; one provider-neutral RKB CLI; existing retrieval implementation; exact three-field CLI request (query, source_ids, invocation_id). Required callers are OpenCode, standard Gemini GenerateContent and hosted Gemma GenerateContent; Gemini Live is optional. Existing shared Google controller only. UR-025 immutable. Preserve uncertain positives and item-local failures. Comment reads only after a positive screen. Reply drafts bind to exact comment/thread IDs. Review-only product: VK writes=0, DB writes=0, raw secrets exposed=0. No local Dataset copy to DevCoveer, permanent second PG-Lab data plane, Main→PG-Lab bridge, MCP/HTTP/socket transport, second DB, queue, daemon or service.

## Dispatch and completion

- Existing active roots PIPE-001 and the blocked/source-boundary roots EXP-001, EXP-003, VK-001, DRAFT-001 and FIOO-001/005 retain their exact independent ownership and attempt history. Do not duplicate their live jobs or repeat closed reads.
- The new INT-001 implementation packet remains DRAFT until its architecture/source/runtime inputs are accepted. No new Launcher job is justified in this window; launching it now would create an implementation task whose target/source bundle is not yet pinned.
- When a complete implementation packet becomes READY, use one immediate task-specific ChatGPT Launcher start on device desktop/Mayak in that same window; never future-date a preclaimed task. Use a unique request ID and do not self-execute the implementation child.
- Product completion requires PROD-001's real Kaggle execution in the PIPE-001-selected final runtime, at least two sequential normal cycles and independent readback, not task counts, mocks, PRs or provider status.


### PIPE-001 sponsor reconciliation — 2026-12-30

The end-to-end architecture deliverable is accepted and RKB-PIPE-001 is DONE. The final kernel is still deliberately unselected: Main 154177798 owns the monitor; PG Lab 155273942 proves Dataset/PostgreSQL/shared CLI/OpenCode, but no existing receipt proves either kernel can host the entire product. INT-001 remains DRAFT until one supported target and exact inputs/source revisions are evidenced. PIPE-002 is SUPERSEDED because a cross-kernel handoff is not part of the single-runtime design.

The remaining graph is conditional, not a second architecture project: INT-001 → FIOO-008 and EXP-002 → SCREEN-001 → VK-002/DRAFT-002 → PROD-001, with EXP-003→EXP-001, VK-001 and DRAFT-001 as explicit input gates. See the accepted PIPE-001 packet for all fifteen stage and acceptance contracts.