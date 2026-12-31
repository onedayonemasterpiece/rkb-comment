## OWNER DIRECTIVE — 2026-12-31 — owner-directed retirement of INT-001 and single-registry atomic split — explicit atomic product dependencies

SCREEN-001 persists the positive-only candidate registry; it is not blocked by a broad INT-001 parent. Its technical inputs are independently accepted: MAIN-009 Main Dataset/PG/shared-CLI data-plane port; MAIN-010 OpenCode same-turn Main evidence; FIOO-010 standard Gemini same-turn evidence; FIOO-011 hosted Gemma same-turn evidence; EXP-002 paired calibration on the validated gold corpus; and the accepted monitor/checkpoint baseline plus METRIC-001 revalidation. EXP-004/003/005 supply the source-complete benchmark corpus/labels for EXP-002. Each input must have its own task/receipt in the one canonical registry.

Keep UR-025 unchanged; preserve all original post identity/text/provenance, passage/source/page evidence and uncertainty. Only a genuinely positive, evidence-backed post enters the durable registry; negatives, uncertain and unavailable decisions remain auditable outside it. No comment-generation, owner UI or VK write. This packet is the product acceptance for SCREEN-001 only, not a parent that other tasks wait for.

---

## CURRENT OWNER SCOPE OVERRIDE — 2026-12-30 — persisted post-candidate registry; no comment authoring

The product output is a durable, machine-readable **registry of original VK posts eligible for later comment composition**. It is not a generated-comment queue. Store each positively screened, evidence-supported post using existing candidate/SQLite/checkpoint/outbox persistence where possible. Preserve stable candidate identity/upsert deduplication, exact native owner/post IDs, permalink, full original text, attachments/references, community and timestamps, capture provenance, screening decision/reason/model provenance, actual RKB document/book/passage/source IDs, printed-page locators, excerpts, uncertainty and incomplete/abstention semantics. Negative and uncertain outcomes remain in the audit trail and do not enter the positive candidate registry.

The registry is available for a separate downstream workflow, but this product does not read it with ChatGPT, ask ChatGPT to write comment text, store post-comment/reply drafts, build an owner-review UI or publish. Those activities are outside scope. Only posts admitted to this positive registry may trigger the separate bounded read-only comment/thread acquisition in RKB-VK-002.

Main kernel `154177798` is the default integrated runtime under INT-000 and the owner's explicit engineering direction; PG Lab `155273942` is a retrieval component baseline only. No owner kernel vote remains. Preserve UR-025 exactly. No new queue, DB table, dashboard, metric service or second data plane without a demonstrated defect and a separate accepted packet.

# RKB-SCREEN-001 — Persist recall-first positive post candidates

**Task ID:** RKB-SCREEN-001  
**Problem Key:** screening.monitor-to-ranked-shortlist  
**Task type:** NOTEBOOK_CODE / P0  
**Status:** DRAFT — wait for accepted MAIN-009 data-plane port, MAIN-010/FIOO-010/FIOO-011 live callers, EXP-002 paired calibration (including EXP-004→EXP-003 corpus and EXP-001 labels/protocol), and the monitor baseline.  
**Role sponsor:** Global Driver; FQO quality review  
**Dependencies:** RKB-MAIN-009 Main integrated data plane; RKB-MAIN-010 OpenCode caller; RKB-FIOO-010 standard Gemini; RKB-FIOO-011 hosted Gemma; EXP-002 paired calibration (which consumes EXP-004→EXP-003 and EXP-001); accepted monitor baseline. METRIC-001 provides component counter definitions and must be revalidated against same-run integrated evidence; it does not replace screening-quality gates. RKB-RUN-001 is SUPERSEDED and is not a dependency.  
**Target:** integrated Main kernel `154177798` by default; PG Lab `155273942` remains a retrieval/debug component baseline only. Reconsider Main only on fresh technical infeasibility evidence or an explicit owner direction change.

## Outcome

Every normal monitoring cycle produces a fresh, queryable, durable positive candidate registry of original VK posts for which screening and real RKB evidence support a useful later comment. The registry survives later cycles, preserves exact native post identity and provenance, and can be consumed independently by a future workflow without making that workflow part of this product.

## Implementation

- Reuse the current candidate, SQLite/checkpoint and outbox schema before adding fields or persistence. Stable idempotent key is the existing native post identity (owner_id, post_id); preserve the current candidate ID contract if already present.
- Persist only positively eligible posts in the comment-candidate registry. Eligibility requires the accepted recall-first post screen and actual evidence state; model unavailable, uncertain, incomplete or disputed evidence must not become a positive by default.
- Store exact full original text, permalink, native owner/post IDs, community, published/captured timestamps, capture/source method and receipt, attachments/references, screening decision/reason, inference model/path/invocation, actual RKB queries and evidence: document/book, source/passage IDs, printed page/locator, excerpt and provenance. Retain uncertainty and incomplete indicators.
- Negative, excluded, uncertain, abstained and unavailable cases remain in existing audit/output so denominators and false negatives can be measured; they are not positive registry entries and must not trigger comment reads.
- Upsert idempotently; later cycle re-observation updates existing records under the existing contract instead of duplicating a post. Preserve checkpoint continuity and distinguish new, updated, duplicate and carried-forward candidates.
- Preserve immutable UR-025 exactly: decision=keep; history_relevance=strong; historical_anchor=strong; regional_relevance=explicit/implicit/comparison; commentability=high; media_unverified=false.
- Do not add post-comment generation, reply generation, ChatGPT list-processing, draft persistence, review status machine, owner-review interface or VK publication.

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

DONE only after focused tests and a changed real Kaggle run in the PIPE-001-selected final kernel prove the positive registry is durable, correctly qualified, idempotent and independently readable with actual RKB source/page provenance. Comment text generation and ChatGPT consumption remain out of scope.
