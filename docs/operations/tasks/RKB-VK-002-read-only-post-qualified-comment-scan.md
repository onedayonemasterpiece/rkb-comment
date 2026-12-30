# RKB-VK-002 — Implement post-qualified read-only comment/thread acquisition

**Task ID:** RKB-VK-002  
**Problem Key:** vk.comment-thread.post-qualified-scan  
**Task type:** NOTEBOOK_CODE / P1  
**Status:** DRAFT — not READY until VK-001 proves the existing authorized read route and exact API/thread semantics.  
**Role sponsor:** Global Driver  
**Dependencies:** VK-001; SCREEN-001 positive post gate; PIPE-002 if handoff is needed; PG-001 and FIOO-008 for comment-level evidence.

## Outcome

For each post that passes screening, retrieve public comments/nested replies, identify one specific comment where RKB adds non-duplicative value and preserve exact post/comment/thread IDs for a reply draft.

## Entry conditions

VK-001 must prove existing public-read route and scope separately from admin/write permissions; pin pagination, nested replies, comment_id, thread_items_count, offsets/totals, deleted/disabled and completeness behavior. SCREEN-001 must supply a positive gate and candidate identity. Do not infer access from schema docs or request broader write permissions.

## Implementation

Reuse existing VK reader/credential provider with tokens opaque. Read threads only after a positive post screen. Preserve full comment text, IDs, parent/reply relationship, timestamps and page/cursor metadata. Distinguish complete, known-empty, access-denied, deleted/disabled, truncated/budget-limited and partial/error. Deduplicate pages without dropping new comments. Identify only factual questions/relevant claims where RKB can add value. Use the shared CLI for comment-level evidence and preserve invocation/source/passages/page locators/provenance. Test duplicate/reordered pages, missing parent, empty list, access errors and changing totals; prove no write API called.

**Mandatory Kaggle:** changed Main Notebook, actual bounded authorized public-thread read, kernel 154177798, in-Kaggle debug and independent readback. Run/read back PG Lab 155273942 when comment evidence query executes there. Mock response and API schema are not runtime acceptance.

## Acceptance

Only positive posts trigger comment reads; a real thread and nested reply are read and correlated exactly; pagination completeness and error states are truthful; shared CLI returns source-backed evidence when applicable; VK/DB writes 0; unrelated crawler progress continues.

## Closure

DONE only when fixture tests and actual read-only Kaggle execution prove route, identity correlation, pagination completeness and evidence handoff.
