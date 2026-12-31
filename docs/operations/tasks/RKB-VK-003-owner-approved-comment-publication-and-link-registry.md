# RKB-VK-003 — Publish owner-approved supplemental comments and persist live links

**Task ID:** RKB-VK-003  
**Problem Key:** vk.comment.publish.owner-approved-draft-and-link  
**Task type:** NOTEBOOK_CODE / P1  
**Priority:** P1  
**Status:** DRAFT — not dispatchable until DRAFT-003 records explicit owner acceptance on the real live POST→COMMENT-DRAFT corpus, EXP-002 screening calibration is accepted, and the owner enables publication.  
**Role sponsor:** Global Driver / Product Value Owner  
**Dependencies:** RKB-DRAFT-003 explicit owner acceptance; RKB-DRAFT-002 durable current pair list; RKB-LIVE-001 accepted draft generator; RKB-SCREEN-001 exact positive candidate/post identity; EXP-002 accepted four-caller screening benchmark; existing authorized VK write route and credentials/controller policy (without reading or exposing raw secrets).  
**Target:** one integrated Main runtime `154177798`; use the already supported VK client/adapter path, no new bridge or service.  
**Canonical repository:** `onedayonemasterpiece/rkb-comment`, default branch `main`.

## Outcome

After the owner approves the real POST→COMMENT-DRAFT pairs across the iterative DRAFT-003 phase and explicitly enables this publication phase, RKB writes the approved supplemental comment under the exact original VK post. It updates the same pair registry so the owner can inspect both the original post and the actual posted comment, including a direct clickable link to the live VK comment.

The lifecycle is:

`fresh monitored post → filter/screen → useful RKB evidence → draft pair → owner review/iterations → owner acceptance → VK comment write → published comment ID + URL on same pair`.

No publication is performed during screening, draft generation, pair persistence or owner-debug iterations.

## Pre-write gates

Before any VK write:
- DRAFT-003 has an explicit, recorded owner acceptance tied to the accepted pair-list/corpus revision and Main checkpoint/hash.
- The owner explicitly enables VK-003 publication mode for the approved set/batch. DRAFT acceptance alone does not silently enable writes.
- The source post remains positive and eligible; exact `owner_id/post_id`, permalink and candidate identity are re-read from the current pair record.
- The exact draft revision approved by the owner is the text to be published; if the draft changes after approval, approval is invalidated and must be renewed.
- The current authorized VK comment-write capability, scopes and supported existing adapter are proven; do not use alternate API routes, direct tokens or secret output. Respect rate limits and existing item-local failure handling.
- The task has a bounded approved set/count and stable idempotency key before the first write. Do not post the entire registry by default.

## Write contract and idempotency

- Write only the exact owner-approved supplemental comment text to its exact original post.
- One pair can produce at most one published comment. Use a deterministic idempotency key tied to `owner_id/post_id/draft_revision` where supported by the existing integration.
- If the write response is uncertain or times out, reconcile the exact provider/post state before retrying. Never blindly repeat a possibly accepted write; no duplicate comments.
- Never publish for negative, uncertain, unavailable, abstained, deleted/edited target, unsupported or unapproved pairs.
- No replies, likes, reposts, edits to original posts, or unrelated VK writes.

## Published-comment link registry

On confirmed successful write, update the existing pair record in place with:
- publication state and exact approved draft revision;
- actual VK comment ID and original post native ID;
- canonical clickable comment permalink/URL verified from the supported VK response/client route;
- publication timestamp and result status;
- exact published text/content hash;
- idempotency key plus redacted request/response/operation receipt.

The owner-facing pair list keeps the original post permalink and draft text and adds a direct link to the live published comment. The owner can open the pair and jump to the published comment under that post. If the provider does not return or the existing client cannot construct a verified canonical comment URL, retain the exact comment ID and report the URL as UNKNOWN; do not invent one.

## Runtime and safety

Use the same Main kernel/runtime and current persisted pair list. No second runtime, DB, CLI, queue, daemon, HTTP/MCP bridge or provider/controller. DB/Dataset writes remain zero. VK writes are enabled only inside this task after all pre-write gates; every write must have a per-pair authorization decision and immutable receipt. No raw secrets in logs or outputs.

## Acceptance

- Owner acceptance and publication enablement are recorded before the first write.
- Only exact owner-approved draft revisions are posted to their exact positive source posts.
- Successful responses are verified and persisted in the same pair registry with actual comment IDs and a canonical clickable URL when verifiable.
- Unknown write outcomes are reconciled before any retry; no duplicate published comments.
- Failed, denied, unavailable or unsupported rows remain unposted with explicit status and reason.
- Owner can inspect the resulting POST→COMMENT pair and open the exact live VK comment via its stored link.
- Exact Notebook SHA, operation/run IDs, post/comment IDs, response receipt/hash and independent same-run pair-registry readback are preserved.

## Closure

DONE only after the owner-approved batch is published, every successful comment has an independently verified ID/link on its original pair record, every failed/unknown outcome has a truthful disposition, and idempotency is demonstrated. This task does not authorize replies or any other VK writes.
