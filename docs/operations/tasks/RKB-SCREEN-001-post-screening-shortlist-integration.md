## 2027-01-02 — serialized screening-module extraction dependency

`RKB-SCREEN-005` is a disjoint supporting-code task that extracts the current 366-line `RKB_SCREENING_SOURCE` embedded in Main Notebook cell 1 into `scripts/production/rkb_screening.py`, with a focused offline test of the existing evidence-assessment contract. It owns only `scripts/production/rkb_screening.py` and `tests/test_rkb_screening.py`; it does not own or edit the Notebook.

The SCREEN-001 Main integration imports `scripts/production/rkb_screening.py` through the existing pinned `scripts.production.*` source materialization path (cell 4), sets `sys.modules["rkb_screening"]`, and imports the public helpers in cell 5. RKB-SCREEN-005 supplies the module and assessment validator; RKB-SCREEN-006 supplies the strict positive-evidence admission predicate. SCREEN-001 must apply `is_positive_evidence_candidate()` at the existing positive-candidate admission point so only complete, supported, direct-subject RKB evidence that also passes UR-025 is enqueued; unavailable, uncertain, incomplete, negative, and unsupported outcomes remain in the existing audit. No new queue/table is permitted. The Main Notebook integration is serialized after the original FIOO-020 work item `work_8588c74fb04618fcdfd2f696` explicitly completes/releases `notebooks/main/rkb-vk-comments-monitor.ipynb`. This integration-specific prerequisite does not block unrelated SCREEN-001 preparation. No FIOO-020 reservation or ownership is changed.


## Supporting-code dependency — RKB-SCREEN-006

RKB-SCREEN-006 (`screening.ur025-positive-evidence-admission`, SUPPORTING_CODE / P0) is the independent pure-helper prerequisite for positive-only admission. It adds `is_positive_evidence_candidate()` and offline regression tests in `scripts/production/rkb_screening.py` and `tests/test_rkb_screening.py`; it does not edit the Notebook or any FIOO-020 path. The predicate must reject RKB `unavailable`, `not_checked`, `not_applicable`, non-searchable, unsupported, partial, missing-evidence, and incomplete outcomes. SCREEN-001's candidate-registry integration consumes this helper only after SCREEN-006 is DONE and the exact FIOO-020 Main Notebook work item has released the physical Notebook. Other SCREEN-001 planning/preparation is not gated.

---
## CURRENT OWNER CLARIFICATION — 2027-01-01 — one production runner, lab-only fan-out

The operational candidate registry consumes one selected provider result per original post, chosen by RKB-INFER-001. Do not require all four caller results on every production post. The same original is independently sent to all four only in EXP-002 laboratory mode. A provider review, abstention, definitive unavailable outcome or error is retained without discarding the original; only safe pre-send/terminal-unavailable failures may fall through to the next provider. A valid review is terminal, not a reason to query another model for a keep.

Store the selected production provider/model and its actual invocation/CLI/controller evidence on the existing candidate/audit record. Preserve UR-025. No new queue/table or additional caller fan-out.

---
## OWNER DIRECTIVE — 2026-12-31 — owner-directed retirement of INT-001 and single-registry atomic split — explicit atomic product dependencies

SCREEN-001 persists the positive-only candidate registry from the live Main monitor/crawler stream. The crawler continues acquiring fresh originals from its expanding configured set of real public VK profiles/communities; do not hardcode a single community or cap the operational stream at 30–50 posts. SCREEN-002 first recovers the source-native raw originals from existing Main SQLite/audit/outbox outputs. The same original input is available to the one production caller selected by RKB-INFER-001; each caller is independently tested on the same benchmark in EXP-002, where no caller waits for another caller's positive verdict. A valid production `review`/abstention is terminal. Only definitive pre-send denial/unavailability or a terminal accounted provider-unavailable result may fall through to the next provider; ambiguous potentially billed outcomes remain UNKNOWN until reconciled. In EXP-002, each of the four independent lab outcomes is retained without gating another caller. EXP-004/003/005/002 form a separate bounded 30–50-real-post screening benchmark; that benchmark is not the operational post→draft corpus and does not block the first real positive candidates or pairs.

Keep UR-025 unchanged; preserve all original post identity/text/provenance, passage/source/page evidence and uncertainty. The raw monitor original is an input artifact, not a positive candidate. In production, the single backend selected by RKB-INFER-001 evaluates each original; all four callers receive the same post only in EXP-002 lab mode. Do not gate a caller on another caller's `keep`. Only a genuinely positive post for which actual RKB evidence is useful enters the registry; negative, uncertain, unavailable, incomplete, duplicate and unsupported decisions remain auditable. SCREEN-001 owns candidate persistence only; LIVE-001/DRAFT-002 own the pair output; DRAFT-003 owns commissioning; VK-003 owns later publication. No draft or write is implemented here.

---

## CURRENT OWNER SCOPE OVERRIDE — 2026-12-31 — live positive candidate feed; draft pairs are downstream

The product screening output is a durable, machine-readable registry of original VK posts captured by the normal expanding monitor/crawler and positively screened with useful real RKB evidence. Preserve exact identity, permalink, full original text, attachments/references, community, timestamps, capture provenance, model decision/path/invocation, actual RKB sources/passages/printed pages, excerpts, uncertainty and incomplete/abstention semantics. Negative, uncertain, unavailable and unsupported decisions remain in the audit and never become positive candidate rows.

This task does not generate comment text or publish. It exposes the positive candidate records to the separate RKB-owned LIVE-001/DRAFT-002 flow, which creates the owner-review POST→COMMENT-DRAFT corpus from fresh real posts. VK-003 later publishes only owner-approved drafts after DRAFT-003 acceptance. The 30–50 records from EXP-004/003 are a separate screening benchmark sample, not the live owner-review corpus.

Main kernel `154177798` is the default integrated runtime under INT-000 and the owner's explicit engineering direction; PG Lab `155273942` is a retrieval component baseline only. No owner kernel vote remains. Preserve UR-025 exactly. No new queue, DB table, dashboard, metric service or second data plane without a demonstrated defect and a separate accepted packet.

# RKB-SCREEN-001 — Persist recall-first positive post candidates

**Task ID:** RKB-SCREEN-001  
**Problem Key:** screening.monitor-to-ranked-shortlist  
**Task type:** NOTEBOOK_CODE / P0  
**Status:** DRAFT — one source-native original from SCREEN-002 v52 is enough to start the selected-runner screening path (20 full-text originals are already available). Do not wait for the separate SCREEN-002 8-textless-row / protected-SQLite closure to begin first caller/screening work or first owner-review pairs. Still require MAIN-009, independently accepted caller capabilities, RKB-INFER-001's safe one-provider route and the monitor/crawler baseline. Full source identity/text/provenance remains a G5/final-production acceptance requirement. EXP-002 is a lab quality gate before VK-003 publication, not a prerequisite for first live draft pairs.  
**Role sponsor:** Global Driver; FQO quality review  
**Dependencies:** one usable original from SCREEN-002 v52 (20 complete originals already available; full 8-textless-row / protected-SQLite closure remains a parallel G5 data-quality requirement); RKB-MAIN-009 Main integrated data plane; RKB-INFER-001 single-provider production route; accepted monitor/crawler source-acquisition baseline; METRIC-001 same-run revalidation. EXP-002 is a parallel screening-quality benchmark and becomes a prerequisite to VK-003 publication, not to initial production of owner-review pairs. RKB-RUN-001 is SUPERSEDED.  
**Target:** integrated Main kernel `154177798` by default; PG Lab `155273942` remains a retrieval/debug component baseline only. Reconsider Main only on fresh technical infeasibility evidence or an explicit owner direction change.


## Input deblocking — v52 originals are sufficient to start; not full-source acceptance

Main v52 contains 20 complete source-native original bodies with exact body-hash continuity from v50. Use one of these to begin selected-runner screening implementation and the first value-bearing candidate test when INFER-001 is ready. Do not block this task's initial work on the eight other rows whose bodies remain empty or on the protected SQLite byte/integrity readback that SCREEN-002 cannot currently perform. This is only an execution-seed decision: final candidate acceptance must still preserve the exact required native identity, full original text, permalink, community/timestamps, capture/source receipt, attachments/references and per-post provenance. Keep SCREEN-002 BLOCKED for its own remaining source-completeness/readback contract; do not lower SCREEN-001's final data requirements or invent missing provenance.

## Outcome

Every normal monitoring cycle produces a fresh, queryable, durable positive candidate registry of original VK posts for which screening and real RKB evidence support a useful later comment. The registry survives later cycles, preserves exact native post identity and provenance, and can be consumed independently by a future workflow without making that workflow part of this product.

## Implementation

- Reuse the current candidate, SQLite/checkpoint and outbox schema before adding fields or persistence. SCREEN-002 establishes where the exact raw original and its provenance already live; SCREEN-001 consumes that record rather than inventing a second intake store. Stable idempotent key is the existing native post identity (owner_id, post_id); preserve the current candidate ID contract if already present.
- Persist only positively eligible posts in the comment-candidate registry. Eligibility requires the accepted recall-first post screen and actual evidence state; model unavailable, uncertain, incomplete or disputed evidence must not become a positive by default.
- Store exact full original text, permalink, native owner/post IDs, community, published/captured timestamps, capture/source method and receipt, attachments/references, screening decision/reason, inference model/path/invocation, actual RKB queries and evidence: document/book, source/passage IDs, printed page/locator, excerpt and provenance. Retain uncertainty and incomplete indicators.
- Negative, excluded, uncertain, abstained and unavailable cases remain in existing audit/output so denominators and false negatives can be measured; they are not positive registry entries and must not trigger comment reads. In lab mode, one caller's `UNAVAILABLE` does not discard the shared raw original or block other callers. In production, fallback is handled only by RKB-INFER-001.
- Upsert idempotently; later cycle re-observation updates existing records under the existing contract instead of duplicating a post. Preserve checkpoint continuity and distinguish new, updated, duplicate and carried-forward candidates.
- Preserve immutable UR-025 exactly: decision=keep; history_relevance=strong; historical_anchor=strong; regional_relevance=explicit/implicit/comparison; commentability=high; media_unverified=false.
- Do not implement comment text generation or VK writes in SCREEN-001; hand positive eligible records to LIVE-001/DRAFT-002. No reply generation.

## Mandatory Kaggle execution

Use a genuinely changed exact-SHA-pinned Notebook in the exact PIPE-001-selected final kernel, official Kaggle push/run receipt, follow the same operation to terminal, debug the real screening and candidate persistence behavior inside Kaggle, and independently read back same-run outputs/checkpoint. Capture the Notebook SHA, Dataset identity, operation/run IDs, logs, actual model/tool/CLI invocations, candidate records/counts and output/checkpoint hashes. DevCoveer mocks/fixtures are supporting evidence only.

## Acceptance

A fresh integrated run:
- persists positive, evidence-backed post candidates with exact native IDs and full source provenance;
- keeps negative/uncertain/unavailable cases in the auditable decision output but out of the positive candidate registry;
- demonstrates correct idempotent insert/update/dedup and checkpoint continuity across subsequent cycles;
- includes tests that a negative/uncertain/unavailable post never enters the candidate registry and never triggers a comment read;
- preserves UR-025 and item-local failure isolation;
- records candidate-registry counts against actual source/screen denominators;
- performs zero DB writes, zero VK writes and exposes zero raw secrets.

## Closure

DONE only after focused tests and a changed real Main Kaggle run prove the positive registry is populated from fresh posts across the live configured source set, qualified by the selected production caller and useful RKB evidence, durable, idempotent and independently readable with exact source/page provenance. Four independent same-post results belong to the separate EXP-002 lab. The operational owner-review corpus is produced downstream by LIVE-001/DRAFT-002; the fixed 30–50 EXP sample is for separate calibration.


## CURRENT SOURCE ROUTE CORRECTION — 2027-01-02 — strict Main gate is a disjoint source/test child

The canonical Notebook blob `13732c4e00529a49b756611dddc94dd9cb7a2501` shows the exact production call path: cell 1 executes embedded `RKB_SCREENING_SOURCE` into `sys.modules["rkb_screening"]` before executing `VK_MONITOR_SOURCE`; cell 6 attaches `rkb_screening` in `triage_post()` and then makes the positive-save decision. The older cell-4 `scripts.production.*` materialization description above is not the current gate's call path and must not be used to select its source location.

The permissive pre-RKB visual-refinement call must remain unchanged because it runs before the RKB result exists. RKB-SCREEN-007 is a linked NOTEBOOK_CODE/P0 source/test child: it wires the existing `is_positive_evidence_candidate()` helper only to the post-RKB candidate admission and legacy pending-row reconciliation. Its exact write set is Notebook cell 1 + cell 6 and a new focused offline test; it does not touch cell 4, cell 5/7, the FIOO-020 history test, or any FIOO workspace. It uses a separate task-owned Source Handoff from current main. The active FIOO workspace is not entered or mutated; independent task branches may edit disjoint Notebook cells and reconcile only real merge conflicts after refreshing main.

RKB-SCREEN-007 is a source/test prerequisite consumed by SCREEN-001, not a substitute for RKB-INFER-001, the accepted monitor/crawler baseline, or real Main same-run acceptance. SCREEN-001 remains DRAFT until its full packet criteria are met. No new queue/table or runtime action is authorized by this split.


## CURRENT SEARCH/WORKER DEPENDENCY — 2027-01-02 — RKB-SCREEN-008

The positive candidate registry must consume the Notebook-scoped RKB search lifecycle and recall-first adaptive retrieval from **RKB-SCREEN-008** in addition to the strict post-RKB admission wiring from **RKB-SCREEN-007**. SCREEN-008 removes the unmeasured two-query and six-passage implementation ceilings, preserves every correlated real tool result, and keeps one existing OpenCode/plugin/RKB CLI/BGE worker resident for the whole Notebook execution when the pinned OpenCode runtime's supported persistent/attach mode permits it. It must not add a custom daemon, listener, transport, queue or service. SCREEN-001 remains DRAFT until SCREEN-007, SCREEN-008 and the pre-existing selected-runner/Main acceptance dependencies are satisfied; no positive candidate may be created from incomplete or unsupported retrieval.


## CURRENT OWNER ARCHITECTURE CORRECTION — 2027-01-02 — RKB-SCREEN-008 is inference-provider-neutral

RKB-SCREEN-008 owns the shared RKB search architecture consumed by every available inference backend; it is not an OpenCode-specific BGE lifecycle task. BGE is the shared semantic encoder used by the RKB retrieval engine. The current upstream `regional_knowledge.kaggle_search.fused_search()` already runs lexical candidate retrieval and dense/BGE retrieval for the same query, then fuses the ranks; this behavior is the canonical contract to preserve.

The confirmed lifecycle defect is that OpenCode's plugin, the standard Gemini/Gemma GenerateContent helper, and Gemini Live each independently start and stop a child `rkb_pg_search_cli.py` process. That CLI loads BGE once per child process, so BGE and the read-only reader connection are not shared across providers/posts or owned by the Notebook execution. RKB-SCREEN-008 must deliver one Notebook-run-owned, provider-neutral RKB search runtime (one BGE load and one PG reader connection) used by all adapters as thin clients. No inference provider owns BGE. A valid search call from any selected backend must pass through the same fused lexical+dense engine. The existing per-post single-selected-backend production rule remains unchanged; no provider fan-out is allowed.

The task must review adaptive repeated tool calls for all available adapters, including the standard Gemini handler's current one-batch/tool-disabled-final behavior, and must measure rather than assume the rationale for `top_k=3`, candidate budget 100, timeout and output limits. Existing EXP-002 remains the recall/false-negative benchmark. Do not select an OpenCode server as the RKB runtime owner or introduce a new transport before the architecture audit justifies it.
