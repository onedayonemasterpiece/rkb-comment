# RKB Comments — product completion plan

**Updated:** 2026-12-30. Canonical repository: onedayonemasterpiece/rkb-comment, default branch main. Method: reverse planning from the owner's actual review result. This is a static product/dependency plan, not a scheduler, queue, lease, role registry or service.

## Final product result

For each monitoring cycle, collect real original VK posts, apply recall-first handling, screen through the three required native text callers, rank evidence-backed opportunities, and read comments only for positively eligible posts. Use the one shared RKB CLI against the latest Kaggle Dataset PostgreSQL to produce separate reviewable post-comment and reply-to-comment drafts. The owner sees exact original post/comment text and IDs, permalink, proposed wording, source passages, printed-page locators, provenance, uncertainty and abstention. The current product stops at owner review; VK publication is outside scope.

## Reverse acceptance gates

| Gate | Final evidence | Work |
|---|---|---|
| G0 Owner review | Distinct durable post/reply drafts, exact targets, source evidence, transparent abstention, zero VK writes | DRAFT-001 → DRAFT-002 |
| G1 Evidence | Latest-Dataset passages, source/document IDs, printed pages/locators and provenance | PG-001 + FIOO-008 + DRAFT-002 |
| G2 Reply target | Exact existing comment linked to parent post/thread; pagination completeness known | VK-001 → VK-002 |
| G3 Eligible post | Recall-first positive/negative/uncertain decisions, ranked shortlist, denominator-backed false-negative review | EXP-001 → EXP-002 → SCREEN-001 |
| G4 Provider behavior | Independent live same-turn evidence from OpenCode, standard Gemini GenerateContent and hosted Gemma GenerateContent through shared CLI/controller | PG-001 + FIOO-001/005 → FIOO-008 |
| G5 Runtime handoff | Main-produced post/candidate consumed in PG-Lab-local execution via an already-supported artifact route | PIPE-001 → PIPE-002 |
| G6 Fresh intake | Main monitor persists original posts, source IDs and checkpoints across cycles | Existing Main runtime; PROD-001 verifies |
| G7 Repeatability | Two sequential Kaggle cycles, fresh readback, idempotency, persistence, error isolation, truthful partial status | PROD-001 |

## Dependency graph

~~~text
PG-001 DONE: latest Dataset -> read-only PostgreSQL -> shared CLI; OpenCode baseline
  |
  +-> FIOO-001 BLOCKED: PG-Lab runtime/controller eligibility
        |
        +-> FIOO-005 DISPATCHED: exact handler/CLI co-location
              |
              +-> FIOO-008 DRAFT: live Gemini + hosted Gemma same-turn Kaggle proof

PIPE-001 DISPATCHED: integrated architecture + supported-handoff decision
  |
  +-> PIPE-002 DRAFT: implement only an existing, evidenced Main <-> PG-Lab artifact route

EXP-001 DISPATCHED: gold corpus, labels, metrics and experiment protocol
  + FIOO-008 + PG-001 + PIPE-002 if corpus transfer is needed
  |
  +-> EXP-002 DRAFT: paired live 3-path calibration in Kaggle
        |
        +-> SCREEN-001 DRAFT: Main screening and ranked shortlist
               |
               +-> VK-002 DRAFT: conditional read-only comments/thread scan (also VK-001)
               |
               +-> DRAFT-002 DRAFT: post-comment and reply drafts/review
                       |
                       +-> PROD-001 DRAFT: final dual-kernel acceptance
~~~

VK-002 also depends on SCREEN-001's positive-post gate. DRAFT-002 additionally requires the draft schema contract, exact reply target (for replies), FIOO-008 and PG-001. PROD-001 requires all upstream tasks and exact accepted revisions.

**Hard decision boundary:** PIPE-002 cannot become READY unless PIPE-001 finds an existing supported transfer/artifact mechanism and pins its API, semantics and owner. If none exists, do not invent HTTP, MCP, sockets, a second DB, another queue or kernel_sources; record the architecture constraint and bring the specific decision to the owner.

## Accepted baseline (not full product)

- PG-001 is DONE: latest Dataset opened read-only as PostgreSQL in PG Lab kernel 155273942; three RU/DE/EN queries returned nine real passages; OpenCode same-turn baseline exists.
- FIOO-002/003/004 are supporting-code/mock-contract results. PR #8 and events-bot-new PR #1168 remain open/unmerged. The recorded #1168 workflow is failed on 18 audit findings in two unchanged notebook files outside the PR diff. It is not green or deployed.
- MAIN-004 is OpenCode supporting code only; PR #12 remains open/unmerged. Main kernel 154177798 has no accepted Main-to-PG-Lab handoff or fresh RKB-screened runtime result.
- MAIN-005 is NO_CHANGE for monitor code, not product completion. It found crawler progress but no actual Main RKB CLI calls in the inspected run and a local_rkb_reader_not_bound gap.
- FIOO-001 is BLOCKED on PG-Lab-specific redacted runtime/controller eligibility evidence. Six keys are owner-confirmed present; this is not a missing-credentials task.
- FIOO-005 and the four root investigations have prior attempts. Preserve their exact attempt IDs. The latest owner directive says expired pre-claims are attempt history, not task locks: retry read-only investigations immediately with fresh request IDs, desktop/Mayak and no future scheduled_at.

## Seven conditional successor tasks

| Task | Depends on | Purpose | Required runtime proof |
|---|---|---|---|
| FIOO-008 | FIOO-001, FIOO-005, PG-001, supporting handler/client | Live Gemini/Gemma same-turn acceptance | PG Lab 155273942: changed Notebook push/run, two real provider calls via shared controller and local CLI, debug/readback |
| PIPE-002 | PIPE-001 | Only an already-supported Main-to-PG-Lab handoff | Changed Main 154177798 and PG Lab 155273942 runs; producer/receiver identity and freshness debug/readback |
| EXP-002 | EXP-001, FIOO-008, PG-001, PIPE-002 if needed | Paired three-path calibration | Same real 30–50-post corpus, actual generations/CLI in Kaggle, metrics/cost/errors/false-negative audit |
| SCREEN-001 | EXP-002, FIOO-008, PIPE-002, PG-001, Main | Main screening and ranked shortlist | Changed Main run; PG Lab run/readback wherever provider/CLI executes; real logs and candidate output |
| VK-002 | VK-001, SCREEN-001 | Conditional read-only comments/thread acquisition | Real bounded public-thread read/debug/readback in Main; PG Lab where evidence retrieval executes |
| DRAFT-002 | DRAFT-001, SCREEN-001, VK-002, FIOO-008, PG-001, PIPE-002 if needed | Persist separate post/reply drafts and owner review | Real post, comment and RKB evidence; changed Main/PG Lab runs; persistence debug/readback |
| PROD-001 | All above | Final product acceptance and repeatability | Official Kaggle run/readback in both kernels; at least two sequential cycles and real debugging |

All seven packets are DRAFT, not READY or DISPATCHED. Their criteria are concrete, but they depend on upstream contracts and runtime evidence not yet accepted.

## Mandatory Kaggle real-debugging

- **PG Lab 155273942:** Dataset/PostgreSQL and shared CLI; standard Gemini and hosted Gemma native same-turn calls; controller accounting; actual passages/source IDs/locators.
- **Main 154177798:** monitor/crawler, persistent post/candidate/checkpoint state, post screening/ranking, authorized post-qualified comment reads and owner-review outputs.
- **Both kernels:** any cross-kernel handoff and final integrated acceptance.
- Every run must use a changed exact-SHA-pinned candidate—never a no-op run to manufacture freshness. Record Notebook SHA-256, Kaggle version/run ID, kernel ID, inner status, logs/tracebacks, output names/bytes/SHA-256, independent readback, post/comment IDs, RKB invocation IDs, actual passage/source IDs and controller accounting. Debug the actual failing stage inside Kaggle and rerun the distinguishing case after a justified fix.
- DevCoveer fixture/mock tests are supporting evidence, never runtime acceptance.

## Invariants

One Dataset-backed read-only PostgreSQL data plane in PG Lab; one provider-neutral RKB CLI; existing retrieval implementation; three-field request contract. Required callers are OpenCode, standard Gemini GenerateContent and hosted Gemma GenerateContent. Gemini Live optional. Existing shared Google controller only. UR-025 immutable. Preserve uncertain positives and item-local failures. Comment reads only after positive screen. Reply drafts bind to exact comment/thread IDs. Review-only product: VK writes=0, DB writes=0. No local Dataset copy, Main-local PG, MCP/HTTP/socket bridge, second DB, queue, daemon or service.

## Dispatch and completion

Expired pre-claims for read-only investigations must be immediately retried with fresh request IDs, device desktop and no future scheduled_at; preserve old attempt IDs. Do not repeat possibly-live paid provider or Kaggle side effects. Dispatch the seven DRAFT successors only after parent tasks pin their contracts. Product completion requires PROD-001 with real Kaggle execution and independent readback, not task counts, mocks, PRs or provider status.
