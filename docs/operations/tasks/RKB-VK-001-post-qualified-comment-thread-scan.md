# RKB-VK-001 — Read-only comment-thread scan after post screening

**Task ID:** RKB-VK-001  
**Problem Key:** vk.comment-thread.post-qualified-scan  
**Normalized problem:** The product has no accepted, tested read-only contract for retrieving and analysing comments/replies on a post only after the post itself passes screening.  
**Task type:** INVESTIGATION  
**Priority:** P1  
**Status:** DISPATCHED — original Launcher attempt is `needs_review`; delivery/execution UNKNOWN; chat_id is null; reconcile this exact attempt before any restart; no further submission is permitted. 
**Role sponsor:** Global Driver (product pipeline accountability)  
**Parent:** RKB-PIPE-001  
**Related tasks:** RKB-MAIN-002, RKB-MAIN-004, RKB-DRAFT-001, RKB-PG-001  
**Canonical repository:** onedayonemasterpiece/rkb-comment, default branch main

## Owner-relevant outcome

Specify and test-plan the second-stage flow that first confirms a post is suitable, then reads that post's existing comments and reply threads to identify a specific comment where additional RKB-backed context would be useful. The output is a reply-candidate for owner review, not a published VK reply.

## One primary question

Can the current authorized VK read path retrieve the exact comment list and relevant thread replies for a passed post, with enough native identity and pagination evidence to associate a proposed reply with the correct post and parent comment, without requiring community administration rights or any write permission?

## Person-level outcome, concrete gap and root

- **Who notices/how often:** the owner reviewing each post that passes the post-level filter and is considered for an evidence-backed contribution.
- **Concrete gap:** the product can identify candidate posts, but it does not yet have an accepted downstream comment-thread read/analysis contract. Reading every raw post's comments would waste calls and mix irrelevant discussions into prefiltering.
- **Root component:** missing post-qualified comment retrieval and parent-comment identity mapping; not a need for a new publishing transport.

## Existing evidence and boundaries

The 22-Dec VK access audit distinguishes public-wall reading from administrator/publisher access and says the current destination resolver cannot serve an unrelated public community as a read-only feed source. It did not establish the live scopes of the current service/user tokens.

The official VK API schema lists wall.getComments with owner_id and post_id, pagination via offset/count (count maximum 100), sorting, preview_length (0 requests untruncated comment text), optional comment_id, and thread_items_count (maximum 10). The schema advertises user and service token types, but this does not prove that the project's actual token, host route or current provider scopes can call it:
https://github.com/VKCOM/vk-api-schema/blob/master/wall/methods.json

## Required investigation

1. Establish the exact gate: comment retrieval is allowed only after the parent post has a positive/eligible post-screening result. Preserve the post's candidate ID, permalink, owner_id and post_id.
2. Trace the existing project read path and its authorization semantics. Distinguish:
   - public post read;
   - public comment-list read;
   - nested thread/reply read;
   - target community administration;
   - user-token write/comment permission.
   Do not infer one permission from another.
3. Verify from the current official API contract the exact wall.getComments request/response semantics, pagination, sort choices, full-text options, top-level comment identifiers and nested thread representation. Specifically examine how comment_id, thread_items_count, start_comment_id, offset, count and the returned total interact; do not assume one request retrieves every reply.
4. Determine whether the owner-preferred service token can perform the read through an already-supported route. Do not read, print, copy or export raw token values. A later live capability check must use an existing authorized read surface and retain a redacted receipt.
5. Design handling for disabled/deleted comments, comments unavailable due to access policy, pagination changes, duplicate comments, nested replies, repost/post identity and comments arriving during the scan. Separate a known-empty list from a read failure or incomplete thread read.
6. Determine the smallest reasonable scan budget and depth policy from measured volume and provider limits; do not hard-code a threshold equal to today's observation.
7. Define how a relevant comment is selected for reply-candidate generation: exact comment text and ID, its parent/post context, whether it asks a factual question or makes a relevant claim, and whether RKB can add non-duplicative useful information. Avoid generating replies to every comment.
8. Define the handoff to RKB search: use the same shared read-only RKB CLI and its exact request contract. A proposed reply must be supported by actual source/passages/page locators and provenance.
9. Design a fixture-backed test and one safe live read discriminator using an already-authorized public post, with VK writes=0.

## Hypotheses, counterargument and cheapest test

- **Hypothesis:** wall.getComments or an already-supported reader wrapper can supply the needed public comment data after a post passes the screen.
- **Strongest counterargument:** the schema may advertise the method while the actual project service token, VibePublish wrapper or provider policy denies it; nested reply retrieval may also require separate requests or inaccessible parameters.
- **Cheapest discriminator:** trace the existing public-read wrapper and verify its current route/scope metadata, then test one bounded read-only request against a known public post after explicit authorization. Do not use any create/edit/delete action.

## Deliverables

- A source-backed retrieval/process map and field-level request/response specification.
- A read-only token/scope/host-route capability matrix, with UNKNOWN where not exposed.
- A pagination/thread/reply completeness strategy and rate-limit accounting.
- The post-pass → comment scan → relevant-comment detection → shared CLI evidence → reply-draft handoff sequence.
- A fixture corpus plan and one safe live read-only acceptance test.
- List exact implementation deltas and tests for RKB-PIPE-001. Do not register implementation tasks in this investigation; defer development-task creation to the architecture synthesis.

## Explicit non-goals and safety

- No wall.createComment, wall.post, reply, edit, delete, reaction or any VK mutation.
- No broad feed scanning of comment threads before the parent post passes.
- No raw tokens, credential changes, permission/ACL changes or direct-key/alternate-account bypass.
- No new HTTP bridge, MCP, queue, listener, second reader or duplicate API client if an existing route already does the job.
- Do not use a publisher/admin destination resolver as a substitute for public read access.

## Closure criteria

DONE only when the exact authorized read path, scopes/permissions, comment and nested-thread retrieval semantics, completeness limits, parent identity correlation, cost/rate budget and distinguishing mock/live read test are evidenced. If live access is not exposed, record precisely which existing owner-controlled read capability is missing and create only the justified follow-up; do not claim a schema page proves runtime access.

## Devserver simplicity

This is research-only. It must identify the consumer, observed missing behavior and the root component before proposing a code change. Reuse the existing reader and platform pagination. No added state, retries, caches, gates, queues or second transport without a concrete counterexample. Later implementation prompts must link and obey:
https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md


## Launcher dispatch record — 2026-12-29

- request_id: rkb-vk001-post-qualified-comment-scan-mayak-20261229-2300-01
- job_id: 816860e8-fdfc-40d2-bc9f-bdadb761d03f
- device: desktop / Маяк
- scheduled_at (Europe/Tallinn): 2026-12-29T23:00:00+02:00
- scheduled_at (UTC): 2026-12-29T21:00:00Z
- delivery at dispatch: QUEUED
- model_status: not_started
- chat_id / chat_url: not yet assigned; do not infer delivery or model start
- task-specific Slack claim: pending; remain DISPATCHED until model start and exact claim are observed
- Idempotency: never repeat this request with a new request_id; reconcile this exact job only


## Launcher reconciliation — 2026-12-30 — attempt-level delivery needs review

Exact original job `816860e8-fdfc-40d2-bc9f-bdadb761d03f` now returns delivery `needs_review`, execution `unknown`, chat_id `null`, with message “Browser delivery claim expired; no further submission permitted.” The browser diagnostic showed an empty composer and no user/assistant messages; this does not prove non-delivery. Do not resend, continue or create a new job blindly. Reconcile this exact attempt before restarting the read-route investigation. No VK write occurred.


## Reverse-planned implementation successor — 2026-12-30

VK-002 is registered as conditional DRAFT, dependent on this investigation's proof of the existing authorized public read route and exact API/thread pagination semantics plus SCREEN-001's positive-post gate. It requires one actual bounded public comment-thread read/debug/readback in Main Kaggle kernel 154177798; PG Lab 155273942 is also required wherever comment-level RKB retrieval executes. No VK writes.
