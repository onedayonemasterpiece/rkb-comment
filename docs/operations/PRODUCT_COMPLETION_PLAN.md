# RKB Comments — product completion plan

## OWNER DIRECTIVE — 2026-12-31 — atomic product outcomes, one task registry, continuous integration

RKB-INT-001 has been retired as an active task. Its broad outcome is **not** to be treated as an umbrella status or release gate. The remaining product work is represented as separately acceptable caller and corpus outcomes: RKB-MAIN-009 (OpenCode native same-turn Main retrieval); RKB-FIOO-010 (standard Gemini same-turn Main retrieval); RKB-FIOO-011 (hosted Gemma same-turn Main retrieval); RKB-EXP-004 → EXP-003 → EXP-005 (Main-produced source-complete corpus, validation and blinded labels); EXP-002 (paired calibration); SCREEN-001 (durable positive candidate registry); PROD-001 (final repeatable product). RKB-FIOO-005 is a read-only topology investigation independent of Main integration. Existing RKB-MAIN-008 and FIOO-009 remain separate bounded tasks.

This plan is the product outcome/architecture/acceptance contract only. **All active task IDs, Problem Keys, statuses, owners, dependencies, task selection and next actions are held in one place only:** `docs/operations/IMPLEMENTATION_TASKS.md` on default `main`. Do not use the historical decomposition snapshot or this plan as a parallel task register. Task packets define their own deliverables and evidence; the registry links them.

`main` is the canonical continuously integrated product baseline. Every independently useful slice that passes its focused tests and is integration-ready must be merged into `main` during the same work window or immediately after its exact blocker clears; do not hold complete, tested work in long-lived branches, PRs or handoffs while waiting for unrelated tasks. Never merge incomplete or untested work. After each merge, verify the merge commit and run relevant tests against the merged `main`; next work starts from the latest `main`. A branch-local PASS is not delivery. This is continuous integration, not permission to merge a broken candidate.

The latest observed Main `/43` and `/44` still resolve to one inner run, not two. That run opened Dataset/PostgreSQL read-only but made zero monitor-native RKB calls and produced zero candidates. No full caller acceptance or two-cycle product acceptance is claimed by this decomposition. Do not start a no-op Main run, use provider probes, or touch protected handoffs merely to change a task status.

---

**Updated:** 2026-12-31 — owner scope correction, value-bearing delivery and FQO lifecycle reconciliation. Canonical repository: `onedayonemasterpiece/rkb-comment`, default branch `main`. This is a static product/dependency plan, not a scheduler, queue, lease, role registry or service.

## CURRENT LIFECYCLE CORRECTION — 2026-12-31T02:45Z — FQO sponsor review

RKB-EXP-003 is DRAFT: the 30–50-post corpus is a product output from EXP-004 after INT-001 releases the Main Notebook writer. This is an internal producer dependency, not an external permission/capability boundary; the current corpus is 0/30–50, so validation is not READY yet. RKB-EXP-001 is DONE for its frozen protocol/measurement-method investigation; that does not mean the corpus, gold labels or paired live calibration are complete. FQO sponsor START/TAKEOVER is recorded in Slack `1798685071.265229`; the detailed disposition and evidence are in the EXP-003 packet and current Worklog entry.

## CURRENT OWNER DECISION — 2026-12-31T01:12Z — Main default; integrated runtime and full product still open

Main kernel zigomaro/rkb-vk-comments-monitor / 154177798 remains the owner-directed default integration target because it owns the monitor/crawler and resumable SQLite/checkpoint/outbox state. PG Lab 155273942 remains a component/debug baseline only. No further owner target-selection vote is required.

The latest official Main read is terminal COMPLETE. Kaggle outer versions /43=ERROR and /44=COMPLETE resolve by identical receipt hashes to one inner run rkb-vk-monitor-20261231T003719Z, cycle_complete; they are not two cycles. Same-run Dataset/PG read-only open passed (Dataset zigomaro/rkb-pg-checkpoints, PostgreSQL 17.11, read-only default true, TCP disabled, 83-row inventory, 1,739 files / 9.31 GB, zero DB/Dataset mutations). The standalone OpenCode test returned a real passage in its test harness, but lacks exact provider/assistant/tool IDs and is not normal monitor-turn acceptance. The monitor itself made zero RKB searches/native calls and produced zero candidates. The candidate Notebook SHA to provider-run correlation remains UNKNOWN.

RKB-INT-002 is closed NO_CHANGE for internal PG/shared-CLI/fused-search repair; it did not close parent RKB-INT-001. INT-001 remains P0 / IN_PROGRESS. No new Main push/run/cancel/retry is authorized without a new tested, genuinely changed value-bearing candidate and a clear same-run acceptance condition. Provider/model availability belongs to FIOO-009; Gemini/Gemma live same-turn belongs to FIOO-008 after FIOO-005 qualifies the Main handler/CLI/controller topology. FQO corpus/labels/calibration remains a parallel downstream stream after Main writer release.

Use [RKB_COMMENTS_TASK_DECOMPOSITION_2026-12-31.md](RKB_COMMENTS_TASK_DECOMPOSITION_2026-12-31.md) for the complete 33-task inventory, core/optional dependency graph, role boundaries, evidence/UNKNOWN register and next executable order. The registry and individual packets remain authoritative for status, acceptance and detailed attempt history.

## CURRENT PRODUCER-FIRST PROVIDER-EVIDENCE CORRECTION — 2026-12-30

Main-specific controller eligibility, alias selection and usage/accounting evidence are product-generated by the ordinary standard Gemini and hosted Gemma turns in RKB-FIOO-008. They are not owner-supplied inputs and do not require a separate readiness receipt, preflight reservation, credential inventory, `get_secret_pool()` call or PG-Lab output-read route. The existing GoogleAIClient uses the strict shared controller and reserves before secret retrieval, mark-sent and provider send; a successful `google_ai.reserve_ok` is the authoritative safe evidence for that request's selected alias/model, quota scope/buckets/limits and post-reservation usage, followed by redacted call/finalize/usage evidence. A strict initialization or reservation failure must fail closed before provider send.

Dependency interpretation: FIOO-001 supplies source/controller contract evidence; FIOO-005 qualifies the native handler/CLI same-process topology in the integrated Main runtime; FIOO-008 owns the two live provider turns and their same-run proof. FIOO-001's Main-specific eligibility evidence is read from those ordinary turns and is not a separate pre-call gate. FIOO-008 remains gated by terminal INT-001 Main acceptance and explicit writer release, post-INT-001 FIOO-005 topology/source qualification, exact source pins, and the existing FIOO-002/FIOO-003 plus PG-001 component evidence. This does not relax controller policy, provider cost limits, source/runtime acceptance or safety.

---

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
| G1 — Metric integrity | Stage counters reconcile to raw same-run evidence; logical/physical denominators and partial/missing semantics are validated; unresolved protected-checkpoint facts remain UNKNOWN | METRIC-001; METRIC-002 is NO_CHANGE on the accepted component evidence and reactivates only for a newly proven integrated-Main field-level defect |
| G2 — Effective operating settings | Existing operational parameters are compared under a named measured hypothesis, or evidence proves NO_CHANGE | TUNE-001 only when a real measured bottleneck warrants it |
| G3 — Runtime data plane | Main 154177798 is the default target; attach the latest Dataset, open PostgreSQL read-only and return real passages/source/page locators through the existing shared CLI. PG-001 remains the component baseline; Main proof is obtained within each caller's own task. | RKB-MAIN-009 / RKB-FIOO-010 / RKB-FIOO-011 each provide an independent same-run Main result; no INT-001 umbrella task |
| G4 — Native model turns | OpenCode, standard Gemini and hosted Gemma each independently call the same local CLI and receive actual evidence in their own same model turn; Gemini/Gemma use the existing strict shared controller and zero-cost eligibility. | MAIN-008 attribution support → MAIN-009 OpenCode result; FIOO-005 topology → FIOO-010 Gemini and FIOO-011 Gemma, alongside FIOO-002/003 contract evidence |
| G5 — Positive post candidates | Recall-first calibrated decisions; a Main-produced 30–50-post pre-filter sequence is validated, independently gold-labelled and calibrated before positive, evidence-supported posts are persisted; negatives/uncertainties remain in audit. | EXP-004 → EXP-003 → EXP-005, with EXP-001 protocol → EXP-002 calibration. EXP-004 has its own serialized Main writer slot and does not wait for INT-001. |
| G6 — Optional comment-context extension | Only when enabled: posts already present in the positive registry may trigger authorized read-only comment/nested-reply reads with exact identity, full text, pagination and completeness readback | VK-001 → VK-002; optional and not a core registry-acceptance dependency |
| G7 — Core repeatable product | At least two sequential normal cycles in the selected single runtime; fresh same-run outputs/checkpoints; correct counters; persistent positive candidates with actual RKB provenance and no duplicate loss | PROD-001; if G6 is enabled, include its separate positive-only acceptance |



## Product execution dependencies (conceptual; task state is registry-only)

```text
ACCEPTED COMPONENT BASELINES
  PG-001: Dataset -> read-only PostgreSQL -> shared CLI; 3 RU/DE/EN queries;
          9 real passages in the PG Lab component baseline
  PG-008: request-local shared-CLI stage timing diagnostics
  FIOO-002/003: structured Google client and native handler contract tests
  MAIN-008: OpenCode model/tool-turn attribution support (sponsor VERIFY)

INDEPENDENT CALLER OUTCOMES IN THE SAME MAIN RUNTIME
  OpenCode: MAIN-008 support -> MAIN-009
       one normal Main turn -> native rkb_search -> shared CLI -> real passage
       + source/document/book + printed page + same-turn provenance receipt

  Gemini: FIOO-005 read-only Main topology qualification
       + FIOO-002/003 + PG-001 -> FIOO-010
       one normal zero-cost guarded Gemini turn -> shared CLI -> real passage
       + source/document/book + printed page + controller/accounting receipt

  Hosted Gemma: FIOO-005 read-only Main topology qualification
       + FIOO-002/003 + PG-001 -> FIOO-011
       one normal zero-cost guarded Gemma turn -> shared CLI -> real passage
       + source/document/book + printed page + controller/accounting receipt

INDEPENDENT CORPUS / MEASUREMENT OUTCOME
  EXP-004: Main pre-filter capture of 30-50 consecutive originals
       -> EXP-003: validate native identity, text, source/page sequence and dispositions
       -> EXP-005: two independent blind labels + adjudication, frozen to corpus SHA
  EXP-001: frozen calibration/admission/label protocol

CALIBRATION AND FINAL PRODUCT
  MAIN-009 + FIOO-010 + FIOO-011 + EXP-003 + EXP-005 + EXP-001
       -> EXP-002: paired three-caller calibration on the same validated corpus
       -> SCREEN-001: durable, positive-only evidence-backed post registry
       -> PROD-001: >=2 consecutive normal Main cycles, checkpoints, denominators,
                   positive registry with RKB provenance, zero DB/Dataset/VK writes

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
- FIOO-005 is an independently executable read-only topology investigation. Standard Gemini and hosted Gemma are separate outcomes FIOO-010 and FIOO-011, each subject to the existing strict shared controller and zero-cost-only policy. FIOO-009 remains a separate ordinary-run provider availability investigation; do not use it as a blanket gate.
- EXP-004 is the independent product producer for the 30–50-post corpus. It uses one serialized Main Notebook writer slot but does not wait for INT-001 or any caller acceptance. EXP-003 validates its exact output; EXP-005 produces blinded labels; EXP-002 uses the accepted corpus/labels and all three independent caller outcomes. Verified denominator remains 0/30–50 until the actual capture exists.
- VK-001 remains blocked on exact eligible positive post and authorized identity-preserving read receipt, but that branch is optional and does not block the core candidate registry unless enabled.
- FQO denominator review for METRIC-001 is complete: accepted v37/v38 outboxes contain 11 rows but only nine distinct native identities, all RKB-unavailable; precision/recall/FNR and exclusion safety are not estimable at a 0/30–50 verified-post denominator. UR-025 remains unchanged. METRIC-001 is NO_CHANGE after sponsor acceptance: the bounded metric contract is reconciled, with protected row-level queue/checkpoint identities explicitly UNKNOWN. No metric fix or TUNE hypothesis is inferred.
- DRAFT-001/DRAFT-002/LIVE-001 comment-authoring work is superseded and outside scope. No final integrated runtime, positive candidate registry, or two-cycle product acceptance is currently proven.


## Task state and selection authority

There is no task register in this plan. The single canonical task registry is [`docs/operations/IMPLEMENTATION_TASKS.md`](IMPLEMENTATION_TASKS.md) on default `main`. Read it for all task IDs, Problem Keys, current status, sponsor, priority, exact dependencies, packet paths, execution reservations and next actions. Do not duplicate its rows here or create another task-inventory/decomposition document. This plan records product outcomes, architecture, acceptance gates, and technical dependency meaning only.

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


## 2026-12-30 — explicit blind gold-label producer in G5

The previous graph described protocol design and paired live calibration but did not assign a task to create the adjudicated gold-label artifact that EXP-002 explicitly requires before provider calls. `RKB-EXP-005` now owns that bounded pre-call deliverable. It depends only on the frozen EXP-001 method and the actual EXP-003 validated corpus, allowing annotation to proceed as soon as the corpus is ready even if one of the three live callers remains unqualified. No new runtime or data service is introduced.
