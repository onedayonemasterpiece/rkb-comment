## CURRENT OWNER SCOPE OVERRIDE — 2026-12-30 — ChatGPT comment/reply generation is outside product scope

**Current disposition: SUPERSEDED.** This product stops at the durable, positive post-candidate registry and (where enabled) read-only comment/thread context for its positive parent posts. It does not generate post-comment or comment-reply text, persist drafts, ask ChatGPT to process the registry or implement an owner-review UI. A separate later ChatGPT workflow may consume the registry, but it is not an RKB Comments product dependency. Preserve this packet as historical scope only; do not dispatch or implement it.

# RKB-DRAFT-002 — Deliver evidence-backed post/reply drafts and owner review

**Task ID:** RKB-DRAFT-002  
**Problem Key:** comment.reviewable-evidence-backed-candidate  
**Task type:** NOTEBOOK_CODE / P1  
**Status:** SUPERSEDED — comment/reply text generation and owner-review output are outside product scope.  
**Role sponsor:** Global Driver  
**Dependencies:** DRAFT-001 contract; RKB-INT-001; SCREEN-001 eligible post and evidence; VK-002 exact reply target; FIOO-008 live providers. PG-001 is a temporary evidence baseline; PIPE-002 is superseded.

## Outcome

The owner can inspect a durable review item with exact post text/permalink/native IDs, proposed comment, real RKB sources and uncertainties. A reply draft additionally shows the exact target comment text/ID, parent/thread link and proposed reply.

## Implementation

Map the agreed field-level records onto existing corpus-schema and output artifacts; add only proven missing fields. Generate post drafts only for eligible screened posts with supporting passages; generate replies only for a specific comment selected by VK-002. Persist stable candidate ID, exact original text/IDs, permalink/timestamp/community, decision rationale, selected model, invocation IDs, document/source/passage IDs, printed pages/locators, excerpts/provenance, uncertainty and abstain reason. Make review state explicit/idempotent using existing persistence (no new queue). Provide the smallest owner-facing review view or deterministic export, with sources next to text and no path to VK write. Test missing/disputed evidence, partial retrieval, duplicate candidate and edited/deleted comments.

**Mandatory Kaggle:** actual changed Notebook push/run in the exact PIPE-001-selected final kernel. Both original post and nested comment, the latest Dataset/PostgreSQL, shared CLI, native provider turns, draft persistence and owner-review output must execute in that same runtime. Debug generation, correlation, provenance, persistence and review rendering inside Kaggle, then independently read back same-run outputs/checkpoint. Main 154177798 is the natural first candidate; PG Lab 155273942 remains temporary unless selected as the one integrated runtime with monitor migration. UI/mock tests are supplementary only.

## Acceptance

Real post-level and reply-level drafts both persisted and read back, with exact targets and source passages/IDs/printed locators/provenance; review state survives later cycle without duplicates; weak evidence produces abstention; no VK publishing or DB writes.

## Closure

DONE only when both draft types are owner-reviewable and independently read back with full provenance and zero write/publication operations.
