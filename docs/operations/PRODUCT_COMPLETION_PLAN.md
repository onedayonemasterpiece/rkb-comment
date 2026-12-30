# RKB Comments — product completion plan

**Updated:** 2026-12-30 — owner scope correction and value-bearing Kaggle delivery rule. Canonical repository: `onedayonemasterpiece/rkb-comment`, default branch `main`. This is a static product/dependency plan, not a scheduler, queue, lease, role registry or service.

## Final product result

For every normal monitoring cycle, the product produces a fresh, durable, machine-readable **registry of original VK posts that passed positive screening and are suitable for later comment composition**. Each record is independently traceable to exact native post identity, permalink, full original text, attachments/references, community and timestamps, capture provenance, screening decision/reason/model path, actual RKB document/book/passage/source IDs, printed-page locators, excerpts, uncertainty and incomplete/abstention semantics. Candidate records are idempotently persisted and survive subsequent cycles.

The product may also acquire and attach exact comments/nested replies to a candidate post, but **only after that parent post passed the positive screen and entered the candidate registry**. It preserves exact comment IDs, full text, parent/reply identity, timestamps, pagination and completeness/error metadata.

The registry is a product output. A later workflow may read the list and attempt to compose comments, but that workflow is explicitly outside this product: no ChatGPT list processing, generated comment/reply text, draft persistence, reply-opportunity selection, owner-review UI/workflow or VK publication.

The required inference callers for post screening are exactly three: OpenCode native tool, standard Gemini GenerateContent function calling, and hosted Gemma GenerateContent function calling. Each independently initiates the same provider-neutral RKB CLI and receives real results in that same model turn. Gemini and Gemma use the existing shared controller/accounting path. Gemini Live is optional research, not a required text caller.

## Architecture decision: one runtime; exact kernel remains unselected

The final product must converge the monitor/crawler, latest Dataset-backed read-only PostgreSQL, the one shared RKB CLI and all required native model callers into **one cohesive production runtime**. The one-runtime topology is accepted; the exact Kaggle kernel remains UNKNOWN pending supported runtime/input evidence. Main kernel 154177798 is the first candidate because it owns the monitor. PG Lab kernel 155273942 is the proven Dataset/PG/CLI/OpenCode debug baseline. Neither is silently selected.

RKB-PIPE-001 is DONE for stage architecture and dependency design, but its original draft-generation/review sections are superseded by this owner scope correction. The accepted architecture does not require Main-to-PG-Lab transfer. RKB-INT-001 remains DRAFT until owner/runtime selection and exact compatible source revisions/inputs are evidenced. RKB-PIPE-002 is SUPERSEDED; no cross-kernel bridge, second DB/CLI/controller, MCP/HTTP/socket service, kernel_sources bundle, local Dataset copy, queue, daemon or service is required or permitted.

## Product acceptance gates

| Gate | Required evidence | Work |
|---|---|---|
| G0 — Value-bearing runtime delivery | Every real Kaggle run is attached to a functional integration/fix, a concrete instrumentation/metric change, or a predeclared controlled experiment. It carries forward all previously accepted compatible components, debugs the changed/affected runtime stages, reads back same-run outputs/checkpoints and appends comparable stage metrics | Existing NOTEBOOK_CODE / RUNTIME_DELIVERY tasks; METRIC-001 for metric reconciliation |
| G1 — Metric integrity | Stage counters reconcile to raw same-run evidence; logical/physical denominators and partial/missing semantics are validated; discrepancies are fixed or explicitly UNKNOWN | METRIC-001 |
| G2 — Effective operating settings | Existing operational parameters are compared in controlled real Kaggle runs; changes improve throughput/freshness without coverage, quality, API or quota regression, or evidence proves NO_CHANGE | TUNE-001 |
| G3 — Integrated data plane | Selected runtime attaches latest Dataset, opens PostgreSQL read-only, executes one shared CLI and returns actual passages/source IDs/page locators | PG-001 baseline → INT-001 |
| G4 — Native model turns | OpenCode, standard Gemini and hosted Gemma each initiate their own native call to the same local CLI and receive actual evidence in the same model turn | INT-001 + FIOO-001/005 → FIOO-008 |
| G5 — Positive post candidates | Recall-first calibrated decisions; positive, evidence-supported posts are persisted in an idempotent candidate registry; negatives/uncertainties remain in audit | EXP-001/003 → EXP-002 → SCREEN-001 |
| G6 — Conditional comment reads | Only candidate-registry positive posts trigger authorized comment reads; exact native IDs, full text, nested parent chain, pagination and completeness are read back | VK-001 → VK-002 |
| G7 — Repeatable product | At least two sequential normal cycles in the selected single runtime, fresh same-run outputs/checkpoints, correct counters, persistent candidates and positive-only comment-read gating | PROD-001 |

## Dependency graph

~~~text
ACCEPTED BASELINES
  PG-001 DONE: temporary PG Lab Dataset -> read-only PostgreSQL -> shared CLI;
              3 RU/DE/EN queries, 9 real passages; OpenCode same-turn baseline
  MAIN-001 DONE / MAIN-005 NO_CHANGE: Main monitor/locator baseline;
              one historical run only, not a stable operational baseline
  MAIN-004 DONE: native OpenCode supporting adapter only
  FIOO-002/003/004 DONE: structured client and Gemini/Gemma mock contracts only

PARALLEL ROOT WORK
  RKB-RUN-001 SUPERSEDED: the old unchanged-Notebook 10-run series was
      the wrong decomposition. Main v38 is preserved as a legacy in-flight
      observation only; it is not a qualifying product increment.
  METRIC-001 IN_PROGRESS: directly re-read/hash-verify the accepted v37 JSON outputs and Notebook source; the exact candidate→audit join and logical/physical denominator dictionary are now recorded, while the intermediate queue-after-claim meaning/checkpoint join remains UNKNOWN under an explicit secret_path read denial.
      Notebook instrumentation now; identify concrete counter/denominator
      defects or evidence-backed NO_CHANGE.
      |
      +--> METRIC-002 (conditional): one narrow implementation packet only
      |    if METRIC-001 proves missing/incorrect runtime instrumentation.
      |
      +--> TUNE-001 DRAFT: controlled tuning only after a validated metric
           and a named existing parameter bottleneck/hypothesis.

INPUT / INTEGRATION ROOTS
  PIPE-001 DONE: one integrated runtime accepted architecturally;
      exact final kernel UNKNOWN
  INT-001 DRAFT: pin supported final kernel and co-locate monitor, Dataset PG,
      one shared CLI and three native callers in Kaggle
  FIOO-001/005 BLOCKED: existing shared controller and native handler
      eligibility must be proven in the selected runtime
  EXP-001/003 BLOCKED: authorized consecutive 30-50 original-post corpus
      is not present (current denominator 0/30-50)
  VK-001 BLOCKED: exact verified_post plus approved identity-preserving
      public comment-read route/receipt is not established

PRODUCTION PATH
  INT-001 + FIOO-008 + EXP-002
      |
      +--> SCREEN-001 DRAFT: calibrated positive decisions and durable,
      |    idempotent registry of positive original posts
      |       |
      |       +--> VK-002 DRAFT: read comments/nested replies ONLY for
      |            posts in that positive candidate registry
      |
      +--> PROD-001 DRAFT: final repeatable single-runtime acceptance;
           also requires METRIC-001 and TUNE-001 disposition when an evidenced parameter issue warrants tuning
~~~

Additional dependencies: FIOO-008 requires FIOO-001/005, INT-001 and accepted FIOO-002/003 support contracts. EXP-002 requires EXP-001/003, INT-001 and all three required live callers. SCREEN-001 requires INT-001, FIOO-008, EXP-002 and a monitor baseline. VK-002 requires VK-001 plus SCREEN-001's positive registry. PROD-001 requires all core product gates and a completed empirical operating chain (TUNE-001 may close NO_CHANGE only with measured evidence).

## Existing evidence and current limitations

- PG-001 is DONE for its scoped baseline: the latest Dataset was opened read-only as PostgreSQL in PG Lab kernel 155273942; three RU/DE/EN shared-CLI queries returned nine real passages. Its per-query bounded-candidate-recall limitation remains explicit.
- Main's last accepted v37 run is one historical observation: 28 wall pages, 2,512 wall items, 90 sampled posts, 19 source-triage attempts, one community acquisition error, eight logical post quota errors among 48 physical model attempts, 20 RKB requests planned / 0 actual, and candidate queue 50→54. These counts must be reconciled to raw artifacts and explicit denominators before being used as validated metrics; the remedy is not to replay the same old Notebook.
- RKB-RUN-001 has been SUPERSEDED as a standalone launch-series task. Main 154177798 remains a component development/measurement target while INT-001's final kernel selection remains open, but every future Kaggle run must carry a value-bearing increment or a named experimental control. Main is not thereby selected as the final runtime.
- Main RKB screening remains unavailable in the last accepted run: `local_rkb_reader_not_bound`. The current component run must not claim Dataset/CLI integration or use planned request counts as actual CLI calls.
- FIOO-001/005 remain blocked on safe existing shared-controller/runtime eligibility. The six provider keys are owner-confirmed present; this is not a missing-credentials task.
- EXP-001/003 remain blocked because the admissible 30-50 consecutive target-group original-post denominator is currently 0/30-50; only a pre-existing owner-supplied export/receipt may satisfy it.
- VK-001 remains blocked because no exact verified_post plus authorized identity-preserving public comment-read receipt has been accepted.
- The previous four Main outbox candidates are not target-community calibration fixtures and did not have working RKB evidence.
- DRAFT-001/DRAFT-002/LIVE-001 comment-authoring work is superseded and outside the RKB Comments product scope; preserve their packets as history. DRAFT-001's observed post identity/full-text fields are reused by SCREEN-001; its draft/reply presentation is not a product requirement.
- No final integrated runtime, positive candidate registry, authorized comment-thread read or two-cycle product acceptance is currently proven.

## Successor task register

| Task | Status | Depends on | Purpose | Real Kaggle evidence |
|---|---|---|---|---|
| RUN-001 | SUPERSEDED | Historical only; Main version /38 was pushed unchanged and remains a legacy in-flight observation | Repeat-only run series withdrawn; no arbitrary 10-run / three-window target | Preserve exact version/attempt history; it does not count as a value-bearing product increment. |
| METRIC-001 | IN_PROGRESS | Existing v37 raw outputs, accepted Notebook source and audit artifacts; terminal /38 output is preserved as supplementary observation only | Direct raw JSON/source reconciliation complete for accessible artifacts; checkpoint queue semantics and independent FQO review remain open; only create a narrow metric-instrumentation child for a proven defect | Do not launch an unchanged run; any future run must test a concrete changed metric/integration increment or named experiment. |
| METRIC-002 | DRAFT | METRIC-001 proves exact field-level instrumentation defect and pins source | Implement the smallest counter/metric fix and verify actual raw-to-emitted reconciliation | **Required if warranted:** changed exact-SHA Notebook, official Kaggle run, in-Kaggle debug and same-run output/checkpoint readback. |
| TUNE-001 | DRAFT | METRIC-001 validated metrics and one named existing parameter bottleneck/hypothesis | Controlled comparison of an existing monitor/crawler setting, or evidence-backed NO_CHANGE | Actual treatment change and justified control must use real Kaggle runs, in-Kaggle debugging and independent readback; sample size follows the experiment's variance. |
| INT-001 | DRAFT | PIPE-001 owner selects one supported final kernel and exact source/input pins; PG-001 plus monitor/CLI/OpenCode contracts | Converge Dataset/PostgreSQL/shared CLI/native OpenCode with monitor in one runtime | **Required:** changed Notebook in exact selected kernel; real Dataset/PG/CLI/OpenCode debug and readback. |
| FIOO-008 | DRAFT | FIOO-001/005, INT-001, FIOO-002/003 | Two independent live Gemini/Gemma native same-turn results through existing controller and CLI | **Required:** selected final kernel, two real provider turns, controller accounting, in-Kaggle debug and output readback. |
| EXP-002 | DRAFT | EXP-001, EXP-003, INT-001, FIOO-008 | Paired three-path calibration on same authorized 30-50 verified posts (or fewer if stricter controller limits require it) | **Required:** selected final kernel, real three-caller generations, cost/error ledger, false-negative audit and readback. |
| SCREEN-001 | DRAFT | INT-001, FIOO-008, EXP-002, monitor baseline | Persist the positive-only, evidence-backed original-post candidate registry | **Required:** selected final kernel, real candidates, idempotent checkpoint continuity, actual RKB provenance and in-Kaggle debug/readback. |
| VK-002 | DRAFT | VK-001, SCREEN-001 | Read comment/nested-reply context only for positive candidate posts; attach exact IDs/text/pagination to parent candidate | **Required:** selected final kernel, actual authorized read, exact IDs/pagination and debug/readback. |
| PROD-001 | DRAFT | INT-001, FIOO-008, EXP-002, SCREEN-001, VK-002; METRIC-001 and any warranted METRIC-002/TUNE-001 outcomes | Final repeatable single-runtime candidate-registry product acceptance | **Required:** at least two sequential integrated cycles, same-run outputs/checkpoints, positive-only comment reads, exact metric denominators and zero writes. |

RKB-PIPE-002 is SUPERSEDED by the accepted one-runtime design. RKB-DRAFT-001, RKB-DRAFT-002 and RKB-LIVE-001 are SUPERSEDED by the owner scope correction. RKB-RUN-001 is also SUPERSEDED: it incorrectly treated unchanged diagnostic launches as a separate deliverable. The `/38` operation is preserved only as an already-started historical observation. Do not dispatch, implement or treat them as dependencies. Their historical packets and attempt IDs remain preserved.

## Mandatory Kaggle execution and real-debug policy

- **No standalone replay series:** RUN-001 is superseded. The already-started Main version `/38` used the unchanged v37 Notebook SHA and had no functional delta or metric-debug hypothesis; it may be read to terminal for audit but does not count as a value-bearing iteration. No further unchanged-source launch is authorized merely to accumulate run IDs. A no-change run is admissible only as a necessary matched control/repeatability/variance observation inside a named experiment, with a specific comparison and stop criterion.
- **Final product:** one kernel selected by the PIPE-001 owner decision. Main 154177798 is the first candidate to assess; PG Lab 155273942 is the retrieval/debug baseline. INT-001, FIOO-008, EXP-002, SCREEN-001, VK-002 and PROD-001 must run in that selected runtime wherever runtime behavior is changed or accepted.
- For each runtime-delivery change: use a genuinely changed exact-SHA-pinned Notebook, official DevCoveer/Kaggle push receipt, follow that operation to terminal, debug the actual failing stage inside Kaggle, and independently read back the same-run outputs/checkpoint. Capture Notebook SHA-256, Dataset identity, kernel/run/operation IDs, logs, output names/bytes/SHA-256, request/invocation IDs, actual passage/source IDs/pages and controller usage/accounting. Do not require a numeric Kaggle version metadata field.
- DevCoveer mock/fixture tests are supporting evidence only; they never replace actual Kaggle runtime behavior and readback.
- Respect configured VK/API rate limits, existing zero-cost/shared-controller policy, no DB writes, no VK writes and no raw-secret exposure. Never fabricate an observation or convert inaccessible output into zero.

## Invariants

One final production runtime in the exact kernel selected by the PIPE-001 owner; one Dataset-backed read-only PostgreSQL data plane; one provider-neutral RKB CLI; required callers are OpenCode, standard Gemini GenerateContent and hosted Gemma GenerateContent; Gemini Live optional. UR-025 is immutable. Negative/uncertain posts stay in audit and never enter the positive candidate registry or trigger comment reads. Comments are fetched only after a positive registry entry exists. The positive candidate registry is the product output. ChatGPT processing of that registry, comment/reply generation, draft records, review UI and VK publication are outside scope. VK writes=0, DB writes=0, raw secrets exposed=0. No permanent second data plane, bridge, MCP/HTTP/socket transport, second DB/CLI/controller, queue, daemon or service.

## Dispatch and completion

- RKB-RUN-001 is SUPERSEDED. Preserve the already-started Main version `/38` as a legacy observation; observe it to terminal once if needed, but do not launch another unchanged Notebook run.
- METRIC-001 is IN_PROGRESS: accepted v37 raw JSON and Notebook source have been directly re-read/hash-verified, and v38 terminal evidence has been recorded as a supplementary observation. The candidate→audit join and logical/physical denominators are reconciled; the queue-after-claim/checkpoint interpretation remains UNKNOWN under the protected SQLite read boundary. No unchanged Kaggle run is authorized.
- TUNE-001 remains DRAFT until METRIC-001 validates a specific existing parameter bottleneck and states a falsifiable treatment/control hypothesis.
- When TUNE-001 or another implementation packet becomes READY, use the mandatory immediate task-specific Launcher start on desktop/Маяк in that same window. No future-dated preclaims or self-execution substitution.
- Product completion requires PROD-001's actual two-cycle run and independent readback in the PIPE-001-selected final runtime, plus the separately accepted empirical operating chain. Task count, stale output, mocks, PRs or provider status are not completion.
