# RKB Comments — product completion plan

**Updated:** 2026-12-30 — owner scope correction and value-bearing Kaggle delivery rule. Canonical repository: `onedayonemasterpiece/rkb-comment`, default branch `main`. This is a static product/dependency plan, not a scheduler, queue, lease, role registry or service.

## CURRENT OWNER DECISION — 2026-12-30 — Main is the default integration target

The owner instruction in the current `rkb-comments-tasks` window designates Main kernel `zigomaro/rkb-vk-comments-monitor` / `154177798` as the default implementation target because it already owns the monitor/crawler and resumable SQLite/checkpoint/outbox state. Do not wait for another Product Value Owner selection. Re-evaluate only if fresh technical evidence proves Main infeasible or the owner explicitly changes the product direction. This resolves the target-choice gate, not runtime acceptance: Main still needs the latest RKB Dataset attached, the pinned shared CLI/OpenCode inputs qualified in that kernel, real read-only PostgreSQL startup and same-run passage/source/checkpoint readback. The PG Lab kernel `155273942` remains a temporary retrieval/OpenCode comparison baseline, not a second production runtime.

Current qualification and implementation pins are recorded in `tasks/RKB-INT-001-single-runtime-main-dataset-cli-convergence.md`. The active INT-001 child has pushed the changed Main Notebook once: official Kaggle CLI accepted version `/39` (exit 0; receipt Slack `1798641490.132919`). Exact Notebook: 431,651 B / SHA-256 `51cf9da14a3fd70cb75cbefc2bc997d458a04614ac73791c5f2d921f732ccd35`; metadata: 771 B / SHA-256 `87adeefe3be484005b83943a59d23a28e424707a1e420b01c9bbaebc5d2d62ad`. The same `/39` operation was last read `KernelWorkerStatus.RUNNING` at Slack `1798641784.892609`; no retry, cancellation or duplicate push. The exact mock regression passed and all seven Python cells compile. Same-run Dataset/PG/CLI/OpenCode, inner terminal state, outputs and checkpoint are still pending. This is a real changed push/run in progress, not acceptance. Baseline Notebook SHA-256 `cc9b8d00e174528c46b0a880bee7ed18dcad01dff04ecd42dae30f12ec2d4e95` and metadata baseline SHA-256 `79a4104f2189ebebd902f9acf3a1e77b352c5017a29c550386a176da581818ea` remain in the packet.

---

## Final product result

For every normal monitoring cycle, the product produces a fresh, durable, machine-readable **registry of original VK posts that passed positive screening and are suitable for later comment composition**. Each record is independently traceable to exact native post identity, permalink, full original text, attachments/references, community and timestamps, capture provenance, screening decision/reason/model path, actual RKB document/book/passage/source IDs, printed-page locators, excerpts, uncertainty and incomplete/abstention semantics. Candidate records are idempotently persisted and survive subsequent cycles.

The product may also acquire and attach exact comments/nested replies to a candidate post, but **only after that parent post passed the positive screen and entered the candidate registry**. It preserves exact comment IDs, full text, parent/reply identity, timestamps, pagination and completeness/error metadata.

The registry is a product output. A later workflow may read the list and attempt to compose comments, but that workflow is explicitly outside this product: no ChatGPT list processing, generated comment/reply text, draft persistence, reply-opportunity selection, owner-review UI/workflow or VK publication.

The required inference callers for post screening are exactly three: OpenCode native tool, standard Gemini GenerateContent function calling, and hosted Gemma GenerateContent function calling. Each independently initiates the same provider-neutral RKB CLI and receives real results in that same model turn. Gemini and Gemma use the existing shared controller/accounting path. Gemini Live is optional research, not a required text caller.

## Architecture decision: one runtime; Main is the default integration target

The final product must converge the monitor/crawler, latest Dataset-backed read-only PostgreSQL, one shared RKB CLI and all required native model callers into **one cohesive Kaggle runtime**. The one-runtime topology is accepted. Under the current owner instruction, Main kernel 154177798 is the default integration target; this is a target-selection direction, not same-run runtime acceptance.

Two candidates have non-overlapping accepted evidence:
- Main kernel 154177798 owns the monitor/crawler and has five current monitor outputs. A fresh official CLI read on 2026-12-30 returned `KernelWorkerStatus.COMPLETE`; its output listing is the monitor bundle only.
- PG Lab kernel 155273942 proves the Dataset→read-only PostgreSQL→shared CLI→OpenCode path: PG-001 v23 Notebook SHA-256 `aee1ce994ecf04452e6ef58784ad8f116ed335fb8a0ab6b26c9a11c4a8e85128`, three RU/DE/EN queries and nine real passages. A fresh official CLI read on 2026-12-30 returned `KernelWorkerStatus.COMPLETE`; its output listing is the PG/CLI/OpenCode bundle only.

Neither status nor either output listing proves that one kernel already hosts both sets of components plus live Gemini/Gemma. Main is the default integration target because it owns the monitor; PG Lab is the strongest retrieval baseline. The target direction is explicit, but the integrated runtime remains unproven.

**Decision-producing prerequisite closed:** RKB-PIPE-001 is DONE for architecture; RKB-INT-000 is DONE / INVESTIGATION / P0 for the source-backed capability comparison. Its Main-first recommendation is adopted as the default implementation target by the current owner instruction; no additional Product Value Owner vote is a task dependency. RKB-INT-001 is IN_PROGRESS under one exclusive keyed Main NOTEBOOK_CODE child; the changed `/39` Notebook has an accepted push and was last observed RUNNING. Same-run imports, read-only PostgreSQL, native OpenCode same-turn passages and checkpoint/output readback remain pending.

RKB-PIPE-002 is SUPERSEDED. No Main-to-PG-Lab transfer, cross-kernel bridge, second DB/CLI/controller, MCP/HTTP/socket service, kernel_sources code bundle, local Dataset copy, queue, daemon or service is required or permitted. PG Lab remains a temporary debug baseline; reconsider the production target only if fresh technical evidence proves Main infeasible, and choose the least-risk supported single-runtime alternative autonomously under the same product contract.


## Product acceptance gates

| Gate | Required evidence | Work |
|---|---|---|
| G0 — Value-bearing runtime delivery | Every real Kaggle run carries a functional integration/fix, a concrete instrumentation change, or a predeclared controlled experiment; accepted components are carried forward; affected stages are debugged; same-run outputs/checkpoints are independently read back | Existing NOTEBOOK_CODE / RUNTIME_DELIVERY tasks |
| G1 — Metric integrity | Stage counters reconcile to raw same-run evidence; logical/physical denominators and partial/missing semantics are validated; unresolved protected-checkpoint facts remain UNKNOWN | METRIC-001; conditional METRIC-002 only for a proven field-level defect |
| G2 — Effective operating settings | Existing operational parameters are compared under a named measured hypothesis, or evidence proves NO_CHANGE | TUNE-001 only when a real measured bottleneck warrants it |
| G3 — Runtime target + integrated data plane | Main 154177798 is the default target under the current owner instruction; attach the latest Dataset, open PostgreSQL read-only and run one shared CLI returning real passages/source/page locators | PIPE-001 architecture DONE → INT-000 DONE (comparison) → Main default target → INT-001 |
| G4 — Native model turns | OpenCode, standard Gemini and hosted Gemma each independently call the same local CLI and receive actual evidence in their own same model turn; Gemini/Gemma use the existing shared controller/accounting | INT-001 + target-specific FIOO-001/005 eligibility → FIOO-008 live Gemini/Gemma acceptance |
| G5 — Positive post candidates | Recall-first calibrated decisions; a Main-produced 30–50-post pre-filter sequence is validated and calibrated before positive, evidence-supported posts are persisted; negatives/uncertainties remain in audit | INT-001 → EXP-004 → EXP-003 + EXP-001 → EXP-002 → SCREEN-001 |
| G6 — Optional comment-context extension | Only when enabled: posts already present in the positive registry may trigger authorized read-only comment/nested-reply reads with exact identity, full text, pagination and completeness readback | VK-001 → VK-002; optional and not a core registry-acceptance dependency |
| G7 — Core repeatable product | At least two sequential normal cycles in the selected single runtime; fresh same-run outputs/checkpoints; correct counters; persistent positive candidates with actual RKB provenance and no duplicate loss | PROD-001; if G6 is enabled, include its separate positive-only acceptance |



## Dependency graph

```text
ACCEPTED COMPONENT BASELINES (not final product acceptance)
  PG-001 DONE: temporary PG Lab Dataset -> read-only PostgreSQL -> shared CLI;
              3 RU/DE/EN queries, 9 real passages; OpenCode same-turn baseline
  MAIN-001 DONE / MAIN-005 NO_CHANGE: monitor/crawler behavior and source evidence
  MAIN-004 DONE: native OpenCode supporting adapter only
  PG-006 DONE; FIOO-002/003/004 DONE: supporting CLI/provider source contracts
              (open PRs/mock tests are not deployed runtime acceptance)

ARCHITECTURE → MAIN DEFAULT INPUT QUALIFICATION → INTEGRATION
  PIPE-001 DONE: one-runtime architecture and stage contract
       |
       v
  INT-000 DONE / P0: evidence matrix complete; Main recommended first
       |
       v
  OWNER DIRECTION: Main 154177798 is the default implementation target;
       |             no additional owner-choice gate
       v
  INT-001 IN_PROGRESS: one exclusive child owns changed Main `/39` and same-run readback;
       |                 Dataset/PG/CLI/OpenCode terminal proof still pending
       |
       +--> FIOO SPONSOR RE-SCOPES FIOO-001/005 to the selected kernel;
       |    PG-Lab-specific receipts are not portable if another target wins
       |        |
       |        v
       |    FIOO-008 DRAFT: separate live Gemini and hosted Gemma
       |                    same-turn calls through the same CLI/controller
       |
       +-----------------------------------+
                                           |
SCREENING QUALITY / CORPUS ROOTS           |
  INT-001 IN_PROGRESS: release Main writer |
       |                                   |
       v                                   |
  EXP-004 DRAFT: Main pre-filter sequence capture
       |                                   |
       v                                   |
  EXP-003 BLOCKED: validate/pin Main-generated 30–50 originals
       |                                   |
       v                                   |
  EXP-001 BLOCKED: verified_post admission, labels,
       |            adjudication and paired protocol
       v                                   |
  EXP-002 DRAFT: three-caller paired live calibration
       |                                   |
       +-----------------------------------+
                                           v
  SCREEN-001 DRAFT: positive evidence-backed post registry;
       |             native IDs/text/permalink + real RKB provenance;
       |             idempotent checkpoint persistence
       |
       +--> OPTIONAL EXTENSION ONLY:
       |      VK-001 BLOCKED (authorized reader + exact verified_post)
       |          |
       |          v
       |      VK-002 DRAFT (positive posts only; exact comment identities
       |                     and pagination; not a core PROD prerequisite)
       |
       v
  PROD-001 DRAFT: core product; >=2 sequential integrated cycles,
                  fresh outputs/checkpoints, correct denominators,
                  persistent positive registry, zero DB/VK writes

PARALLEL METRIC / OPERATIONS EVIDENCE
  METRIC-001 NO_CHANGE: raw v37/v38 stage metrics/source reconciled; FQO review COMPLETE;
       exact protected queue-row identities remain UNKNOWN under G1
       |
       +--> METRIC-002 DRAFT only if exact instrumentation defect is proven
       |
       +--> TUNE-001 DRAFT only if a named measured parameter bottleneck
            justifies a real treatment/control; otherwise evidence-backed
            NO_CHANGE. RUN-001 repeat-only series is SUPERSEDED.
```

Dependency rules:
- INT-001 is IN_PROGRESS on the owner-directed default Main 154177798. Preserve its exclusive Main Notebook writer scope through terminal acceptance; do not overlap another Notebook/kernel writer or reintroduce an owner-choice gate. DONE still requires the changed Main run and same-run readback in its packet.
- FIOO-008 is a separate branch after INT-001 establishes the integrated Main runtime: FIOO sponsor verifies controller/alias/model eligibility and delivers independent live Gemini and hosted Gemma same-turn calls in Main `154177798`. It is not blocked by the corpus/calibration branch; PG-Lab-specific evidence is component baseline only.
- EXP-004 is the producer prerequisite for EXP-003 and may not be dispatched until INT-001 is terminal and its Main Notebook writer is released. EXP-004 captures the source-complete pre-filter sequence through the ordinary Main monitor; it adds no owner-export prerequisite, alternate access route or second data plane.
- EXP-003 independently validates and pins the EXP-004 source-complete 30–50 post sequence; its target community `Это Кёниг, детка!` (owner `-128773382`) is already in Main state as `included` / `source_origin=manual`, so no owner export or Library search is needed. The current snapshot has no wall cursor and only 21 screened posts, not a contiguous 30–50 denominator. EXP-001's protocol/denominator contract is frozen; after EXP-003 validates the artifact, blinded labels/adjudication are applied to that exact corpus. EXP-002 requires the validated+labelled corpus, accepted INT-001 Main integration and FIOO-008/OpenCode live same-turn calls. No PIPE-002 or cross-kernel transport is used.
- SCREEN-001 requires accepted INT-001 Main runtime, FIOO-008's three live callers, EXP-002 paired calibration and the existing monitor baseline. EXP-004/003/001 are transitive through EXP-002; do not duplicate them as independent direct prerequisites.
- VK-001 → VK-002 is a conditional optional extension. It is not a dependency of core PROD-001 unless the Product Value Owner enables comment-context acquisition.
- PROD-001 requires INT-001, FIOO-008, EXP-002, SCREEN-001, METRIC-001 and the evidence-backed TUNE-001 disposition when applicable; at least two integrated cycles are required.


## Existing evidence and current limitations

- PG-001 is DONE for its scoped baseline: latest Dataset PostgreSQL was opened read-only in PG Lab kernel 155273942; three RU/DE/EN shared-CLI queries returned nine real passages. Bounded-candidate recall remains explicitly incomplete.
- Fresh official DevCoveer Kaggle CLI reads on 2026-12-30 used project `rkb-comment`, profile `zigomaro`, cwd `/home/dev/projects/rkb-comment`: Main 154177798 and PG Lab 155273942 both returned `KernelWorkerStatus.COMPLETE`. Main listed five monitor outputs dated 30-Dec 10:58 UTC; PG Lab listed thirteen PG/CLI/OpenCode outputs dated 29-Dec 18:48 UTC. These are separate component output sets, not co-location evidence.
- The current published Dataset still lists the exact PostgreSQL blob consumed by PG Lab v23: `pg-3eb13d3d20de2115a8c14f0034abea4d6a3ff592baaf6e7c1abb241bee0f6ada.blob`, 9,315,246,080 B. Dataset freshness is not the current integration blocker.
- Main's accepted v37 run had 20 RKB searches planned / 0 actual and ten `local_rkb_reader_not_bound` audit rows. Current monitor output and PG Lab output remain separate; no same-kernel integrated runtime is accepted.
- Main PR #12 and provider/CLI support PRs remain candidates where not merged/deployed. Supporting task DONE means scoped code/tests are accepted, not that those sources are present in the final Notebook/runtime.
- RKB-INT-000 is DONE and its Main-first recommendation is adopted as the implementation default. No owner kernel vote remains. INT-001 is IN_PROGRESS under one exclusive child; the changed `/39` Main push is accepted and RUNNING. Dataset attachment, imports, read-only PG startup and same-turn OpenCode result remain live acceptance results, not manual gates.
- FIOO-001/005 remain blocked on exact runtime/controller eligibility. The six provider keys are owner-confirmed present; this is not a missing-credentials task. Main is the default target under the owner's delegated engineering direction. After INT-001 qualifies and integrates Main, FIOO must re-evaluate controller/handler eligibility in that exact runtime; PG-Lab metadata is component evidence only and does not prove Main readiness.
- EXP-003 remains BLOCKED until EXP-004 produces a source-complete Main pre-filter capture; its target source is already `included` / `manual` in Main state. EXP-001's protocol and source-complete denominator contract are frozen, but corpus-specific admission and blinded labels/adjudication cannot finish until that artifact is validated. The owner-supplied export prerequisite is superseded; no further Library inventory is warranted. Verified denominator remains 0/30–50.
- VK-001 remains blocked on exact eligible positive post and authorized identity-preserving read receipt, but that branch is optional and does not block the core candidate registry unless enabled.
- FQO denominator review for METRIC-001 is complete: accepted v37/v38 outboxes contain 11 rows but only nine distinct native identities, all RKB-unavailable; precision/recall/FNR and exclusion safety are not estimable at a 0/30–50 verified-post denominator. UR-025 remains unchanged. METRIC-001 is NO_CHANGE after sponsor acceptance: the bounded metric contract is reconciled, with protected row-level queue/checkpoint identities explicitly UNKNOWN. No metric fix or TUNE hypothesis is inferred.
- DRAFT-001/DRAFT-002/LIVE-001 comment-authoring work is superseded and outside scope. No final integrated runtime, positive candidate registry, or two-cycle product acceptance is currently proven.


## Successor task register

| Task | Status | Depends on | Purpose | Real Kaggle evidence |
|---|---|---|---|---|
| INT-000 | DONE | PIPE-001 DONE architecture; PG-001 and Main accepted component evidence | Capability comparison completed; Main-first direction adopted by current owner instruction, no additional owner vote | Read-only official CLI/source/output receipts; no push/run or mutation |
| INT-001 | IN_PROGRESS | Owner-directed Main default target 154177798; changed Notebook attempt #1 has a task-specific Launcher writer in exclusive Source Handoff `src_596b169c84b26776178cb898` | Converge monitor/crawler, Dataset PostgreSQL, one shared CLI and OpenCode in Main kernel 154177798 | Same changed-Notebook acceptance: official Kaggle run, real Dataset/PG/CLI/OpenCode debugging and same-run readback |
| METRIC-001 | NO_CHANGE | Existing v37/v38 outputs and Notebook source; FQO denominator review COMPLETE; bounded non-SQLite scan complete | Sponsor accepted the bounded component metric contract; exact protected queue-row identities remain UNKNOWN under G1; no producer defect demonstrated | No code/Notebook/run change; revalidate the same metric contract in the Main-default integrated runtime |
| METRIC-002 | DRAFT | METRIC-001 proves an exact field-level instrumentation defect and pins source | Implement the smallest counter/metric fix and verify actual raw-to-emitted reconciliation | Required only if warranted: changed exact-SHA Notebook, official Kaggle run, in-Kaggle debug and same-run readback |
| TUNE-001 | DRAFT | METRIC-001 validates metrics and identifies a named existing parameter bottleneck/hypothesis | Controlled comparison of an existing monitor/crawler setting, or evidence-backed NO_CHANGE | Real treatment/control and readback only if a measured hypothesis warrants it |
| FIOO-008 | DRAFT | INT-001; FIOO sponsor confirms controller, alias and model eligibility in default target Main 154177798; FIOO-002/003 supporting contracts | Two independent live Gemini/Gemma native same-turn results through existing controller and CLI | Main kernel 154177798, two real provider turns, controller accounting, in-Kaggle debug and readback |
| EXP-004 | DRAFT | INT-001 terminal acceptance and release of the exclusive Main Notebook writer; existing target source is already present in Main state | Capture 30–50 consecutive original posts before filtering through the ordinary Main wall path; preserve page positions and row dispositions in the existing triage audit | Main 154177798; official Kaggle push/run/debug and exact same-run output readback; no new API, provider budget or database path |
| EXP-003 | BLOCKED | RKB-EXP-004 source-complete pre-filter capture from Main | Validate and pin the Main-produced consecutive corpus and sequence manifest; no owner export required | Source/run receipt, source-native continuity and corpus artifact validation |
| EXP-001 | BLOCKED | EXP-003 compliant corpus | Freeze verified_post admission, labels/adjudication, paired protocol, denominator and stop rule | Corpus source/continuity receipts; no live generation in this investigation |
| EXP-002 | DRAFT | EXP-001 + EXP-003; INT-001; OpenCode/Gemini/Gemma live same-turn paths; shared-controller policy | Paired three-path calibration on the same authorized corpus | Selected single runtime; real generations, usage/error ledger, false-negative audit and readback |
| SCREEN-001 | DRAFT | INT-001; FIOO-008; EXP-002; accepted monitor baseline | Persist the positive-only, evidence-backed original-post candidate registry | Selected kernel; actual candidates, idempotent checkpoint continuity, RKB provenance and in-Kaggle debug/readback |
| VK-001 | BLOCKED | Optional extension enabled; exact positive verified_post and approved identity-preserving comment-reader receipt | Bounded read-only comment/thread acquisition contract | Only one exact authorized target/read discriminator; no broad scan |
| VK-002 | DRAFT (optional extension) | VK-001 accepted; SCREEN-001 positive registry; INT-001 | Read comment/nested-reply context only for positive posts and attach exact IDs/text/pagination to parent candidates | Real authorized selected-kernel read and same-run readback; not a core PROD dependency |
| PROD-001 | DRAFT | INT-001; FIOO-008; EXP-002; SCREEN-001; METRIC-001; any warranted METRIC-002/TUNE-001 outcome | Core repeatable single-runtime positive-candidate-registry acceptance | At least two consecutive integrated cycles, same-run outputs/checkpoints, metric denominators and zero writes; VK-002 only if optional extension is enabled |

RKB-PIPE-002 is SUPERSEDED by the accepted one-runtime design. RKB-DRAFT-001, RKB-DRAFT-002 and RKB-LIVE-001 comment-authoring work are SUPERSEDED/out of scope. RKB-RUN-001 is SUPERSEDED as a repeat-only launch series. Do not dispatch, implement or treat these as dependencies.


## Mandatory Kaggle execution and real-debug policy

- **No standalone replay series:** RUN-001 is superseded. The already-started Main version `/38` used the unchanged v37 Notebook SHA and had no functional delta or metric-debug hypothesis; it may be read to terminal for audit but does not count as a value-bearing iteration. No further unchanged-source launch is authorized merely to accumulate run IDs. A no-change run is admissible only as a necessary matched control/repeatability/variance observation inside a named experiment, with a specific comparison and stop criterion.
- **Final product:** one integrated runtime, currently targeted at Main kernel 154177798 under the owner's default-target instruction; PG Lab 155273942 remains a retrieval/debug baseline only. INT-001, FIOO-008, EXP-002, SCREEN-001 and PROD-001 must target Main wherever runtime behavior is changed or accepted, unless fresh technical evidence proves Main infeasible or the owner explicitly changes direction. VK-002 uses the same runtime only if the optional comment-context extension is enabled.
- For each runtime-delivery change: use a genuinely changed exact-SHA-pinned Notebook, official DevCoveer/Kaggle push receipt, follow that operation to terminal, debug the actual failing stage inside Kaggle, and independently read back the same-run outputs/checkpoint. Capture Notebook SHA-256, Dataset identity, kernel/run/operation IDs, logs, output names/bytes/SHA-256, request/invocation IDs, actual passage/source IDs/pages and controller usage/accounting. Do not require a numeric Kaggle version metadata field.
- DevCoveer mock/fixture tests are supporting evidence only; they never replace actual Kaggle runtime behavior and readback.
- Respect configured VK/API rate limits, existing zero-cost/shared-controller policy, no DB writes, no VK writes and no raw-secret exposure. Never fabricate an observation or convert inaccessible output into zero.

## Invariants

One final production runtime, default target Main kernel 154177798 under current owner direction (reconsider only if technically infeasible or owner changes direction); one Dataset-backed read-only PostgreSQL data plane; one provider-neutral RKB CLI; required callers are OpenCode, standard Gemini GenerateContent and hosted Gemma GenerateContent; Gemini Live optional. UR-025 is immutable. Negative/uncertain posts stay in audit and never enter the positive candidate registry or trigger comment reads. Comment context is an optional extension; if enabled, comments are fetched only after a positive registry entry exists. The positive candidate registry is the product output. ChatGPT processing of that registry, comment/reply generation, draft records, review UI and VK publication are outside scope. VK writes=0, DB writes=0, raw secrets exposed=0. No permanent second data plane, bridge, MCP/HTTP/socket transport, second DB/CLI/controller, queue, daemon or service.

## Dispatch and completion

- RKB-RUN-001 is SUPERSEDED. Preserve the already-started Main version `/38` as a legacy observation; observe it to terminal once if needed, but do not launch another unchanged Notebook run.
- METRIC-001 is NO_CHANGE: accepted v37 raw JSON and Notebook source were directly re-read/hash-verified, v38 terminal evidence is supplementary, and the candidate→audit join plus logical/physical denominators are reconciled. Exact expired-claim row identities remain UNKNOWN under the protected `secret_path` boundary; G1 explicitly preserves such protected facts as UNKNOWN. No unchanged Kaggle run is authorized.
- TUNE-001 remains DRAFT: METRIC-001 found no demonstrated parameter bottleneck. Reopen only if new measured evidence supports a falsifiable treatment/control hypothesis.
- When TUNE-001 or another implementation packet becomes READY, use the mandatory immediate task-specific Launcher start on desktop/Маяк in that same window. No future-dated preclaims or self-execution substitution.
- Product completion requires PROD-001's actual two-cycle run and independent readback in the Main-default integrated runtime (or a technically justified supported single-runtime alternative), plus the separately accepted empirical operating chain. Task count, stale output, mocks, PRs or provider status are not completion.
