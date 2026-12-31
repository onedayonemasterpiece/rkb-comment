# RKB Comments — product completion plan

## CURRENT OWNER DIRECTIVE — 2026-12-31 — four inference callers and owner-reviewed draft-pair phase

This directive supersedes every older statement below that describes only three required screening callers, makes Gemini Live optional, or excludes comment-draft generation from RKB Comments.

**Four required screening callers:** OpenCode native tool, standard Gemini GenerateContent, hosted Gemma GenerateContent, and Gemini Live 1. Each independently receives a natural candidate post, may originate its own native `rkb_search` call to the one shared RKB CLI, and must receive real Dataset-backed passages/source IDs/locators/provenance in the same model turn. Gemini Live uses the already selected `gemini-live-1` / Live Interactions v1beta WebSocket / discrete-text-input / native `function_call` + `function_result` contract. Its controller authorization, usage accounting, cost limits and Main co-location are mandatory production gates; discarding audio does not make audio output free. Never synthesize microphone input or bypass the existing shared controller.

**Drafting is in scope, publishing is not yet enabled.** After a post enters SCREEN-001's positive evidence-backed registry, Gemini Live also generates one proposed supplemental comment for that original post using the original text and the actual RKB evidence. The RKB output is a deterministic, durable list of **post → comment-draft pairs** for the owner to inspect. Each draft preserves exact post identity/permalink, original text, model/session/invocation provenance, exact RKB source/passage/page references, rationale, uncertainty and abstention. No reply drafts. No draft for a negative, uncertain, unavailable or unsupported post. A comment must add grounded context rather than merely repeat the post.

**Mandatory next phase: owner-supervised real-corpus debugging.** The owner reviews the post→draft pairs on the validated real corpus (30–50 original posts), records corrections/acceptance/rejection, and the team fixes demonstrated prompt/code/provenance defects and repeats the distinguishing checks. This phase must finish with explicit owner acceptance before any publication work is proposed. Current delivery remains draft-only: **VK writes = 0**. Actual VK posting can be considered only as a later, separately scoped and authorized owner-approved phase after this debugging gate; it is not automatic and is not part of current acceptance.

The positive candidate registry and the draft-pair list are distinct product outputs. SCREEN-001 owns screening and candidate persistence; LIVE-001 owns Gemini Live draft generation; DRAFT-002 owns durable post→draft pair persistence/list output; DRAFT-003 owns owner-supervised debugging on the actual corpus. EXP-002 calibrates four screening callers, not the draft-authoring quality gate. All source, tests, packets and PRs remain in `onedayonemasterpiece/rkb-comment`; the one Main runtime, shared CLI, read-only Dataset/PostgreSQL and current security/cost invariants remain unchanged.


## CURRENT OWNER CORRECTION — 2026-12-31 — RKB provider implementation boundary

RKB Comments is implemented in `onedayonemasterpiece/rkb-comment`; sibling applications are not implementation targets. `events-bot-new` contains a generic GoogleAIClient provider client and is a read-only technical reference only. FIOO-002/004/012 record work performed in that sibling application; their completion is not RKB code delivery, not proof that the client package is available in Kaggle Main, and not a dependency that may trigger further work in that repository. FIOO-003 defines the RKB-native Gemini/Gemma handler contract. RKB-FIOO-013 has delivered the exact handler and focused test blobs to canonical `rkb-comment/main` through PR #13 (merge commit `38ec0bbd197aadef23064028075f8a27e6a91350`); PR #8 remains OPEN/DRAFT/UNMERGED and is not the accepted mainline delivery. RKB-FIOO-014 owns the missing RKB-native structured GoogleAIClient package source. FIOO-010/011 consume both accepted source deliveries, then independently prove exact package import/dependency delivery and live same-turn behavior in the RKB-owned Main runtime before any provider send. All RKB source, tests and PRs stay in `rkb-comment`. Preserve the existing shared-controller reservation/cost policy.

## OWNER DIRECTIVE — 2026-12-31 — atomic product outcomes, one task registry, continuous integration

RKB-INT-001 has been retired as an active task. Its broad outcome is **not** an umbrella status or release gate. Reuse-first outcomes now separate the remaining work: MAIN-009 ports the already accepted PG-001/006/008 Dataset→read-only PostgreSQL→persistent shared CLI component into the Main Notebook; MAIN-010 uses the already accepted MAIN-004 OpenCode adapter and MAIN-008 attribution support for the remaining ordinary same-turn Main caller proof; FIOO-010 and FIOO-011 independently verify standard Gemini and hosted Gemma in Main, consuming the FIOO-003 handler contract, FIOO-013's accepted handler source-mainline delivery, FIOO-014's RKB-owned structured provider-client package and the existing shared-controller contract. FIOO-002/004 provider-client code in `events-bot-new` remains read-only reference, not a delivery dependency. EXP-004 → EXP-003 → EXP-005 produce, validate and label the real pre-filter corpus; EXP-002 calibrates the independent callers; SCREEN-001 and PROD-001 deliver the candidate registry and repeatable product. FIOO-005 is a read-only topology investigation independent of Main Notebook writing. Existing MAIN-008 and FIOO-009 remain separate bounded tasks.

This plan is the product outcome/architecture/acceptance contract only. **All active task IDs, Problem Keys, statuses, owners, dependencies, task selection and next actions are held in one place only:** `docs/operations/IMPLEMENTATION_TASKS.md` on default `main`. Do not use the historical decomposition snapshot or this plan as a parallel task register. Task packets define their own deliverables and evidence; the registry links them.

`main` is the canonical continuously integrated product baseline. Every independently useful slice that passes its focused tests and is integration-ready must be merged into `main` during the same work window or immediately after its exact blocker clears; do not hold complete, tested work in long-lived branches, PRs or handoffs while waiting for unrelated tasks. Never merge incomplete or untested work. After each merge, verify the merge commit and run relevant tests against the merged `main`; next work starts from the latest `main`. A branch-local PASS is not delivery. This is continuous integration, not permission to merge a broken candidate.

The latest observed Main `/43` and `/44` still resolve to one inner run, not two. That run opened Dataset/PostgreSQL read-only but made zero monitor-native RKB calls and produced zero candidates. No full caller acceptance or two-cycle product acceptance is claimed by this decomposition. Do not start a no-op Main run, use provider probes, or touch protected handoffs merely to change a task status.

---

**Updated:** 2026-12-31 — owner scope correction, value-bearing delivery and FQO lifecycle reconciliation. Canonical repository: `onedayonemasterpiece/rkb-comment`, default branch `main`. This is a static product/dependency plan, not a scheduler, queue, lease, role registry or service.

## HISTORICAL LIFECYCLE NOTE — 2026-12-31T02:45Z — superseded by owner directive above

RKB-EXP-003 is DRAFT: the 30–50-post corpus is a product output from EXP-004, which has its own exclusive Main Notebook writer slot and does not wait for an umbrella integration task or any model caller. The current corpus is 0/30–50, so validation is not READY yet. RKB-EXP-001 is DONE for its frozen protocol/measurement-method deliverable; corpus, gold labels and paired live calibration remain separate downstream work. Preserve the historical FQO sponsor evidence in the EXP-003 packet and Worklog.

## HISTORICAL OWNER DECISION — 2026-12-31T01:12Z — Main default; superseded task graph

Main kernel zigomaro/rkb-vk-comments-monitor / 154177798 remains the owner-directed default integration target because it owns the monitor/crawler and resumable SQLite/checkpoint/outbox state. PG Lab 155273942 remains a component/debug baseline only. No further owner target-selection vote is required.

The exact Main /43 ERROR and /44 COMPLETE outer versions resolve to one inner run `rkb-vk-monitor-20261231T003719Z`, not two cycles. Same-run Dataset/PostgreSQL read-only open passed (Dataset `zigomaro/rkb-pg-checkpoints`, PostgreSQL 17.11, read-only default true, TCP disabled, 83-row inventory, 1,739 extracted files / approximately 9.31 GB, zero DB/Dataset mutations). The standalone OpenCode test returned a passage in its harness but lacks authenticated model/tool-turn correlation; it is not ordinary monitor-turn acceptance. The monitor itself made zero RKB searches/native calls and produced zero candidates. Notebook SHA-to-original-provider-push correlation remains UNKNOWN.

The broad RKB-INT-001 parent has since been retired as SUPERSEDED. RKB-INT-002 is NO_CHANGE only for internal PG/shared-CLI repair. MAIN-009 is the bounded port of already-tested PG Lab data-plane components into Main; MAIN-010 is the separate OpenCode same-turn caller; FIOO-010 and FIOO-011 are separate standard Gemini and hosted Gemma callers. FIOO-005 is their independent read-only topology investigation. The separate corpus path is EXP-004 → EXP-003 → EXP-005; EXP-002 then performs paired calibration. FIOO-009 remains ordinary-run provider availability evidence. This plan no longer defines a task register or second decomposition inventory; only `IMPLEMENTATION_TASKS.md` on default `main` carries active task state and selection.

## HISTORICAL PRODUCER-FIRST PROVIDER-EVIDENCE NOTE — 2026-12-30 — provider tasks since split

Main-specific controller eligibility, alias selection and usage/accounting evidence are product-generated by the ordinary standard Gemini and hosted Gemma turns in RKB-FIOO-010 / RKB-FIOO-011. They are not owner-supplied inputs and do not require a separate readiness receipt, preflight reservation, credential inventory, `get_secret_pool()` call or PG-Lab output-read route. The existing GoogleAIClient uses the strict shared controller and reserves before secret retrieval, mark-sent and provider send; a successful `google_ai.reserve_ok` is the authoritative safe evidence for that request's selected alias/model, quota scope/buckets/limits and post-reservation usage, followed by redacted call/finalize/usage evidence. A strict initialization or reservation failure must fail closed before provider send.

Dependency interpretation: FIOO-001 supplies source/controller contract evidence; FIOO-005 independently qualifies the native handler/CLI same-process topology in Main; FIOO-003 defines the handler contract; FIOO-013 delivers that exact handler/test source to canonical RKB `main`; FIOO-014 delivers the RKB-owned structured provider-client package. FIOO-010 owns standard Gemini's live same-turn proof and FIOO-011 owns hosted Gemma's separate live same-turn proof. They depend on FIOO-005, FIOO-003, FIOO-013, FIOO-014 and PG-001/006/008 component evidence. FIOO-014 is source delivery only: each runtime task must independently prove actual package import/version delivery in Main, strict zero-cost controller eligibility, and its own ordinary same-turn result. FIOO-001's Main-specific eligibility evidence is read from those ordinary turns and is not a separate pre-call gate; neither caller depends on an INT-001 parent acceptance. This does not relax controller policy, provider cost limits, source/runtime acceptance or safety.

---

---

## Final product result

For every normal monitoring cycle, the product produces a fresh, durable, machine-readable **registry of original VK posts that passed positive screening and are suitable for later comment composition**. Each record is independently traceable to exact native post identity, permalink, full original text, attachments/references, community and timestamps, capture provenance, screening decision/reason/model path, actual RKB document/book/passage/source IDs, printed-page locators, excerpts, uncertainty and incomplete/abstention semantics. Candidate records are idempotently persisted and survive subsequent cycles.

The product may also acquire and attach exact comments/nested replies to a candidate post, but **only after that parent post passed the positive screen and entered the candidate registry**. It preserves exact comment IDs, full text, parent/reply identity, timestamps, pagination and completeness/error metadata.

The positive registry is the screening output. A downstream RKB-owned phase consumes only positive rows and produces a second durable output: a list of exact **original post → proposed supplemental comment** pairs for owner inspection. This is not ChatGPT list-processing, not reply drafting, and not VK publication. The owner reviews and debugs these pairs on the validated real corpus before any separately authorized publishing phase.

The required inference callers for post screening are exactly four: OpenCode native tool, standard Gemini GenerateContent function calling, hosted Gemma GenerateContent function calling, and Gemini Live 1 through Live Interactions v1beta. Each independently initiates the same provider-neutral RKB CLI when evidence retrieval is needed and receives real results in that same model turn. Gemini, Gemma and Gemini Live use the existing shared controller/accounting path; Live-specific model/alias/quota/usage accounting and same-process Main topology must be proven before provider send.

## Architecture decision: one runtime; Main is the default integration target

The final product must converge the monitor/crawler, latest Dataset-backed read-only PostgreSQL, one shared RKB CLI and all required native model callers into **one cohesive Kaggle runtime**. The one-runtime topology is accepted. Under the current owner instruction, Main kernel 154177798 is the default integration target; this is a target-selection direction, not same-run runtime acceptance.

Two candidates have non-overlapping accepted evidence:
- Main kernel 154177798 owns the monitor/crawler and has five current monitor outputs. A fresh official CLI read on 2026-12-30 returned `KernelWorkerStatus.COMPLETE`; its output listing is the monitor bundle only.
- PG Lab kernel 155273942 proves the Dataset→read-only PostgreSQL→shared CLI→OpenCode path: PG-001 v23 Notebook SHA-256 `aee1ce994ecf04452e6ef58784ad8f116ed335fb8a0ab6b26c9a11c4a8e85128`, three RU/DE/EN queries and nine real passages. A fresh official CLI read on 2026-12-30 returned `KernelWorkerStatus.COMPLETE`; its output listing is the PG/CLI/OpenCode bundle only.

Neither status nor either output listing proves that one kernel already hosts both sets of components plus live Gemini/Gemma. Main is the default integration target because it owns the monitor; PG Lab is the strongest retrieval baseline. The target direction is explicit, but the integrated runtime remains unproven.

**Historical decision record:** RKB-PIPE-001 is DONE for architecture; RKB-INT-000 is DONE / INVESTIGATION / P0 for the source-backed Main-first target comparison. The former INT-001 parent and `/39` execution references below are historical only; INT-001 is now SUPERSEDED. Current Main caller outcomes and their status/dependencies are defined only by MAIN-009, FIOO-010 and FIOO-011 rows in `IMPLEMENTATION_TASKS.md`.

RKB-PIPE-002 is SUPERSEDED. No Main-to-PG-Lab transfer, cross-kernel bridge, second DB/CLI/controller, MCP/HTTP/socket service, kernel_sources code bundle, local Dataset copy, queue, daemon or service is required or permitted. PG Lab remains a temporary debug baseline; reconsider the production target only if fresh technical evidence proves Main infeasible, and choose the least-risk supported single-runtime alternative autonomously under the same product contract.


## Product acceptance gates

| Gate | Required evidence | Work |
|---|---|---|
| G0 — Value-bearing runtime delivery | Every real Kaggle run carries a functional integration/fix, a concrete instrumentation change, or a predeclared controlled experiment; accepted components are carried forward; affected stages are debugged; same-run outputs/checkpoints are independently read back | Existing NOTEBOOK_CODE / RUNTIME_DELIVERY tasks |
| G1 — Metric integrity | Stage counters reconcile to raw same-run evidence; logical/physical denominators and partial/missing semantics are validated; unresolved protected-checkpoint facts remain UNKNOWN | METRIC-001; METRIC-002 is NO_CHANGE on the accepted component evidence and reactivates only for a newly proven integrated-Main field-level defect |
| G2 — Effective operating settings | Existing operational parameters are compared under a named measured hypothesis, or evidence proves NO_CHANGE | TUNE-001 only when a real measured bottleneck warrants it |
| G3 — Main data-plane port | Reuse PG-001 v23 and exact PG-006/008 source/test evidence; place the same Dataset/read-only PostgreSQL/shared-CLI path in Main 154177798. Run the three already-proven RU/DE/EN queries in Main and read back actual passages/source/pages. Preserve the truthful partial-recall flag. | PG-001 + PG-006 + PG-008 → MAIN-009; no reimplementation of the accepted components |
| G4 — Four native screening inference turns | OpenCode, standard Gemini GenerateContent, hosted Gemma GenerateContent and Gemini Live each independently use the same Main-local CLI and receive actual Dataset-backed evidence in their own same model turn. Reuse MAIN-004/008 for OpenCode; FIOO-003/013/014 for standard Gemini/Gemma; FIOO-006/007 for the Live Interactions contract/adapter. FIOO-010/011/015 separately prove their own Main import, controller authorization/accounting and live same-turn result. | MAIN-009 → MAIN-010; MAIN-009 + FIOO-005/013/014 → FIOO-010 and FIOO-011; MAIN-009 + FIOO-006/007 → FIOO-015. All four callers have separate receipts. |
| G5 — Positive post candidates | Four-way recall-first calibrated decisions; a Main-produced 30–50-post pre-filter sequence is validated, independently gold-labelled and calibrated before positive, evidence-supported posts are persisted; negatives/uncertainties remain in audit. | EXP-004 → EXP-003 → EXP-005; EXP-001 + EXP-007 protocol → EXP-002 four-caller calibration. |
| G6 — Owner-reviewable comment drafts | For each eligible positive candidate, Gemini Live produces one grounded supplemental comment draft. Persist a durable one-to-one post→draft pair list with exact post identity, source/passage/page references, model/invocation provenance, uncertainty and abstention. No replies and no VK writes. | SCREEN-001 + FIOO-015 → LIVE-001 generation → DRAFT-002 pair-list persistence. |
| G7 — Owner-supervised real-corpus debugging | Owner inspects and debugs the actual post→draft pairs on the validated 30–50-post corpus; demonstrated factual, citation, duplication, output or persistence defects are fixed and rechecked. Owner acceptance is an explicit gate. | EXP-003/005 real corpus + LIVE-001 + DRAFT-002 → DRAFT-003. VK writes remain zero. |
| G8 — Optional comment-context extension | Only when enabled: posts already present in the positive registry may trigger authorized read-only comment/nested-reply reads with exact identity, full text, pagination and completeness readback. | VK-001 → VK-002; optional and not a core draft-pair dependency. |
| G9 — Core repeatable product | At least two sequential normal cycles in the selected single runtime; fresh same-run outputs/checkpoints; four caller outcomes; correct counters; persistent positive candidates and owner-reviewable post→draft pairs; real-corpus owner debugging accepted. | PROD-001; VK comment publication is a later separately authorized phase, not this gate. |



## Product execution dependencies (conceptual; task state is registry-only)

```text
ALREADY ACCEPTED COMPONENTS — REUSE, DO NOT REBUILD
  PG-001: PG Lab v23: latest Dataset -> read-only PostgreSQL -> shared CLI;
          3 source-scoped RU/DE/EN queries -> 9 actual passages
  PG-006: shared CLI source + focused regression; 19 passed on accepted head
  PG-008: persistent CLI process + request-local stage timings; 20 passed
  MAIN-004: native OpenCode rkb_search adapter; same three source blobs
          passed PG Lab v25 native suite (2 passed / 0 skipped)
  MAIN-008: tool-turn attribution candidate; offline matcher regression passed
  FIOO-002 / 004: sibling-app structured GenerateContent + candidate Content reference; not RKB implementation until Main import/package path is proven;
          exact-head client suites 88 passed and 87 passed
  FIOO-003: bounded native Gemini/Gemma CLI handler contract; 5 mock tests passed
  These are component/source contracts, not same-process Main acceptance.
  The corresponding PRs were reported open/unmerged; recheck current heads and
  integrate tested sources into their owning main branches before port/use.

MAIN RUNTIME INTEGRATION
  PG-001 + PG-006 + PG-008
       -> MAIN-009: port exact accepted data plane into ONE Main Notebook;
          inspect and reuse existing /44 Dataset + read-only PG startup;
          add only absent CLI wiring; run the same 3 RU/DE/EN queries in Main
          -> 9 real passage responses (reference), source/page/provenance,
             invocation receipts, request-local stage timings
             Preserve result_incomplete=true / bounded_candidate_fusion_unverified.

  MAIN-009 + MAIN-004 + MAIN-008
       -> MAIN-010: one normal OpenCode native same-turn Main result;
          reuse existing adapter/attribution, prove only live callback/runtime
          and ordinary monitor-caller integration.

  MAIN-009 + FIOO-005 + FIOO-003 handler contract
       + FIOO-013 accepted handler source delivery
       + FIOO-014 RKB-owned structured provider-client package
       -> FIOO-010: one ordinary standard Gemini same-turn Main result
       -> FIOO-011: one separate ordinary hosted Gemma same-turn Main result
  FIOO-002/004/012 in events-bot-new remain read-only source references only.
          each uses existing client/handler/controller and shared CLI;
          zero-cost guarded send only; no provider probes or paid inference.

INDEPENDENT CORPUS / MEASUREMENT OUTCOME
  EXP-004: Main pre-filter capture of 30-50 consecutive originals
       -> EXP-003: validate native identity, text, source/page sequence and dispositions
       -> EXP-005: two independent blind labels + adjudication, frozen to corpus SHA
  EXP-001: frozen baseline protocol for the original three text callers
  EXP-007: required extension of calibration protocol for Gemini Live as caller four

CALIBRATION AND FINAL PRODUCT
  MAIN-010 + FIOO-010 + FIOO-011 + EXP-003 + EXP-005 + EXP-001
       + EXP-007: Live fourth-path calibration protocol extension
       -> EXP-002: paired four-caller calibration on the same validated corpus
       -> SCREEN-001: durable, positive-only evidence-backed post registry
       -> LIVE-001: Gemini Live supplemental-comment draft generation
       -> DRAFT-002: durable post -> comment-draft pair list for owner inspection
       -> DRAFT-003: owner-supervised real-corpus debugging and explicit acceptance
       -> PROD-001: >=2 consecutive normal Main cycles, checkpoints, denominators,
                   positive registry + post/draft pairs, accepted owner debug,
                   zero DB/Dataset/VK writes

OPTIONAL ONLY
  VK-001 -> VK-002: authorized read-only comment context for positive registry rows;
                    not a core product dependency unless explicitly enabled
  METRIC-002 / TUNE-001: only if a new exact field-level defect / measured bottleneck
                         is independently demonstrated; otherwise retain NO_CHANGE
```

The arrows above express only technical prerequisites between deliverables. They are not a second task index. The active status, owner, priority, task packet, exact dependency row and selection order for every task are held only in `IMPLEMENTATION_TASKS.md`. Independent caller and corpus tasks do not wait for an umbrella integration status. The Main Notebook is a shared write resource and must be serialized: one task-specific writer at a time, without converting serialization into a product dependency on another task's acceptance.

## Existing evidence and current limitations

- PG-001 is DONE for its scoped baseline: latest Dataset PostgreSQL was opened read-only in PG Lab kernel 155273942; three RU/DE/EN shared-CLI queries returned nine real passages. Bounded-candidate recall remains explicitly incomplete.
- Fresh official DevCoveer Kaggle CLI reads on 2026-12-30 used project `rkb-comment`, profile `zigomaro`, cwd `/home/dev/projects/rkb-comment`: Main 154177798 and PG Lab 155273942 both returned `KernelWorkerStatus.COMPLETE`. Main listed five monitor outputs dated 30-Dec 10:58 UTC; PG Lab listed thirteen PG/CLI/OpenCode outputs dated 29-Dec 18:48 UTC. These are separate component output sets, not co-location evidence.
- The current published Dataset still lists the exact PostgreSQL blob consumed by PG Lab v23: `pg-3eb13d3d20de2115a8c14f0034abea4d6a3ff592baaf6e7c1abb241bee0f6ada.blob`, 9,315,246,080 B. Dataset freshness is not the current integration blocker.
- Main's accepted v37 run had 20 RKB searches planned / 0 actual and ten `local_rkb_reader_not_bound` audit rows. Current monitor output and PG Lab output remain separate; no same-kernel integrated runtime is accepted.
- Main PR #12 and provider/CLI support PRs remain candidates where not merged/deployed. Supporting task DONE means scoped code/tests are accepted, not that those sources are present in the final Notebook/runtime.
- RKB-INT-001 has been retired as a live task; its history remains in its packet. The /44 correlation closes a source-to-bundle-to-inner-run uncertainty only; it does not prove a monitor-native call or two independent cycles.
- FIOO-005 is an independently executable read-only topology investigation. FIOO-013 has completed delivery of the accepted handler/test blobs to RKB `main`; FIOO-014 supplies the separate RKB-owned structured provider-client package. Standard Gemini and hosted Gemma remain separate outcomes FIOO-010 and FIOO-011; each must prove its own Main import/dependency delivery, same-turn result and strict zero-cost controller accounting. FIOO-009 remains a separate ordinary-run provider-availability investigation; do not use it as a blanket gate.
- EXP-004 is the independent product producer for the 30–50-post corpus. It uses one serialized Main Notebook writer slot but does not wait for INT-001 or any caller acceptance. EXP-003 validates its exact output; EXP-005 produces blinded labels; EXP-002 uses the accepted corpus/labels and all three independent caller outcomes. Verified denominator remains 0/30–50 until the actual capture exists.
- VK-001 remains blocked on exact eligible positive post and authorized identity-preserving read receipt, but that branch is optional and does not block the core candidate registry unless enabled.
- FQO denominator review for METRIC-001 is complete: accepted v37/v38 outboxes contain 11 rows but only nine distinct native identities, all RKB-unavailable; precision/recall/FNR and exclusion safety are not estimable at a 0/30–50 verified-post denominator. UR-025 remains unchanged. METRIC-001 is NO_CHANGE after sponsor acceptance: the bounded metric contract is reconciled, with protected row-level queue/checkpoint identities explicitly UNKNOWN. No metric fix or TUNE hypothesis is inferred.
- DRAFT-001 remains historical investigation only. RKB-LIVE-001 (Gemini Live draft generation), RKB-DRAFT-002 (post→draft pair persistence/list) and RKB-DRAFT-003 (owner-supervised real-corpus debugging) are restored as required downstream product tasks. No final integrated runtime, positive candidate registry, draft-pair list, owner debug acceptance or two-cycle product acceptance is currently proven.


## Task state and selection authority

There is no task register in this plan. The single canonical task registry is [`docs/operations/IMPLEMENTATION_TASKS.md`](IMPLEMENTATION_TASKS.md) on default `main`. Read it for all task IDs, Problem Keys, current status, sponsor, priority, exact dependencies, packet paths, execution reservations and next actions. Do not duplicate its rows here or create another task-inventory/decomposition document. This plan records product outcomes, architecture, acceptance gates, and technical dependency meaning only.

## Mandatory Kaggle execution and real-debug policy

- **No standalone replay series:** RUN-001 is superseded. The already-started Main version `/38` used the unchanged v37 Notebook SHA and had no functional delta or metric-debug hypothesis; it may be read to terminal for audit but does not count as a value-bearing iteration. No further unchanged-source launch is authorized merely to accumulate run IDs. A no-change run is admissible only as a necessary matched control/repeatability/variance observation inside a named experiment, with a specific comparison and stop criterion.
- **Final product:** one integrated runtime, currently targeted at Main kernel 154177798 under the owner's default-target instruction; PG Lab 155273942 remains a retrieval/debug baseline only. MAIN-009, FIOO-010, FIOO-011, EXP-002, SCREEN-001 and PROD-001 must target Main wherever runtime behavior is changed or accepted, unless fresh technical evidence proves Main infeasible or the owner explicitly changes direction. VK-002 uses the same runtime only if the optional comment-context extension is enabled.
- For each runtime-delivery change: use a genuinely changed exact-SHA-pinned Notebook, official DevCoveer/Kaggle push receipt, follow that operation to terminal, debug the actual failing stage inside Kaggle, and independently read back the same-run outputs/checkpoint. Capture Notebook SHA-256, Dataset identity, kernel/run/operation IDs, logs, output names/bytes/SHA-256, request/invocation IDs, actual passage/source IDs/pages and controller usage/accounting. Do not require a numeric Kaggle version metadata field.
- DevCoveer mock/fixture tests are supporting evidence only; they never replace actual Kaggle runtime behavior and readback.
- Respect configured VK/API rate limits, existing zero-cost/shared-controller policy, no DB writes, no VK writes and no raw-secret exposure. Never fabricate an observation or convert inaccessible output into zero.

## Invariants

One final production runtime, default target Main kernel 154177798 under current owner direction; one Dataset-backed read-only PostgreSQL data plane; one provider-neutral RKB CLI; four required screening callers: OpenCode, standard Gemini GenerateContent, hosted Gemma GenerateContent and Gemini Live. UR-025 is immutable. Negative/uncertain/unavailable posts stay in audit and never enter the positive registry. For positive candidates Gemini Live generates one supplemental comment draft; DRAFT-002 persists the list of post→comment pairs; DRAFT-003 requires owner-supervised debugging on the validated real corpus. No reply drafts. The current phase is draft-only: VK writes=0, DB writes=0, raw secrets exposed=0. Any future VK comment publication requires successful owner-supervised real-corpus debugging and a separate explicit owner authorization/task; it is not automatic or part of current PROD-001 acceptance. No permanent second data plane, bridge, MCP/HTTP/socket transport, second DB/CLI/controller, queue, daemon or service.

## Dispatch and completion

- RKB-RUN-001 is SUPERSEDED. Preserve the already-started Main version `/38` as a legacy observation; observe it to terminal once if needed, but do not launch another unchanged Notebook run.
- METRIC-001 is NO_CHANGE: accepted v37 raw JSON and Notebook source were directly re-read/hash-verified, v38 terminal evidence is supplementary, and the candidate→audit join plus logical/physical denominators are reconciled. Exact expired-claim row identities remain UNKNOWN under the protected `secret_path` boundary; G1 explicitly preserves such protected facts as UNKNOWN. No unchanged Kaggle run is authorized.
- TUNE-001 remains DRAFT: METRIC-001 found no demonstrated parameter bottleneck. Reopen only if new measured evidence supports a falsifiable treatment/control hypothesis.
- When TUNE-001 or another implementation packet becomes READY, use the mandatory immediate task-specific Launcher start on desktop/Маяк in that same window. No future-dated preclaims or self-execution substitution.
- Product completion requires PROD-001's actual two-cycle run and independent readback in the Main-default integrated runtime (or a technically justified supported single-runtime alternative), plus the separately accepted empirical operating chain. Task count, stale output, mocks, PRs or provider status are not completion.


## 2026-12-30 — explicit blind gold-label producer in G5

The previous graph described protocol design and paired live calibration but did not assign a task to create the adjudicated gold-label artifact that EXP-002 explicitly requires before provider calls. `RKB-EXP-005` now owns that bounded pre-call deliverable. It depends only on the frozen EXP-001 method and the actual EXP-003 validated corpus, allowing annotation to proceed as soon as the corpus is ready even if one of the three live callers remains unqualified. No new runtime or data service is introduced.
