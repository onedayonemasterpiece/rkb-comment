## CURRENT OWNER PRODUCT GATE CORRECTION — 2026-12-30 — optional positive-post context extension

The product's core output is the positive evidence-backed post-candidate registry. The owner-level plan says the product **may also** attach comment/nested-reply context, only for posts already admitted by SCREEN-001. Therefore RKB-VK-001/002 form a conditional optional extension, not a prerequisite for RKB-PROD-001's core registry acceptance. Do not fetch any comments unless the Product Value Owner has enabled this extension and VK-001's exact authorized read route/verified target are accepted. When enabled, this packet's positive-only, identity-preserving and read-only requirements remain mandatory.

---

## CURRENT OWNER SCOPE OVERRIDE — 2026-12-30 — read-only context for positive candidates only

This task performs only bounded, read-only acquisition of comment/thread context for posts already admitted to the positive candidate registry by SCREEN-001. It does not select reply opportunities, classify comments with a model, draft replies, generate comment text, call ChatGPT or publish anything. The full comment data is context attached to the parent post candidate; it is not a second reply-candidate registry.

# RKB-VK-002 — Read comment threads only for positively screened posts

**Task ID:** RKB-VK-002  
**Problem Key:** vk.comment-thread.post-qualified-scan  
**Task type:** NOTEBOOK_CODE / P1  
**Status:** DRAFT — not READY until VK-001 proves the existing authorized identity-preserving read route and exact API/thread semantics, and RKB-INT-001 provides the integrated runtime.  
**Role sponsor:** Global Driver  
**Dependencies:** VK-001 authorized route and exact post locator; SCREEN-001 positive candidate registry; RKB-INT-001 single-runtime convergence. No ChatGPT or draft-generation dependency.  
**Target:** the exact PIPE-001-selected final runtime. Main 154177798 remains the natural first candidate; no separate PG-Lab receiver or bridge.

## Outcome

For every positive post candidate selected by SCREEN-001, read its comments/nested replies through the already-authorized public read route and persist a complete, identity-preserving snapshot of the thread context with the parent candidate. Never read comments for negative, excluded, uncertain or unavailable posts.

## Entry conditions

VK-001 must prove:
- the existing public-read route and authorization separately from admin/publisher/write permissions;
- exact post identity binding: owner_id, post_id and permalink;
- full-text response behavior, pagination inputs and returned totals;
- nested reply identity and parent/ancestor relationships;
- known-empty, deleted/disabled, denied, truncated, transient and partial/error semantics.

SCREEN-001 must produce a positive registry entry with exact owner_id/post_id and a stable candidate ID. A post-level positive gate is necessary but does not authorize reading unrelated posts or broad feeds. Do not infer access from schema documentation or a publisher resolver.

## Implementation

- Read only parent posts currently present in the positive candidate registry. Enforce the positive eligibility predicate before the first comment API call.
- Reuse the approved existing VK reader/credential provider with tokens opaque. No admin/publish resolver, alternate API workaround, scope expansion or write operation.
- Preserve full comment text, exact comment_id, parent post identity, reply_to_comment, parents_stack/ancestor relationship, timestamps and any native permalink/reference fields the route provides.
- Preserve requested page/cursor/offset, returned count, provider total count, page count, nested reply count and source receipt. Deduplicate pages without dropping new comments.
- Distinguish complete, known-empty, access-denied, deleted/disabled, transient, pagination-incomplete, budget-limited and partial/error states. Do not call an absent comment list "complete empty" without a positive completeness receipt.
- Attach the read-only snapshot and provenance to the parent candidate using existing persistence. Do not create a queue or a separate generated reply-candidate table.
- Continue unrelated crawler progress when one thread read fails.

## Mandatory Kaggle execution

Use a changed exact-SHA-pinned Notebook in the PIPE-001-selected runtime, run the exact same official Kaggle operation to terminal, debug actual authorized comment reads/pagination inside Kaggle, and independently read back the same-run candidate/thread outputs and checkpoint. Mock response and API schema are not runtime acceptance.

## Acceptance

Only positive registry posts trigger comment reads; a real thread and nested reply are returned with exact native IDs, full text and parent chain; pagination totals/completeness are reconciled; errors remain explicit; comment data is attached to the correct parent post candidate; unrelated crawler work continues; VK/DB writes remain zero.

## Closure

DONE only when actual authorized read-only Kaggle execution plus focused tests proves positive-only gating, exact identity correlation, pagination completeness and same-run persistence. No reply drafting, ChatGPT consumption or VK publishing.
