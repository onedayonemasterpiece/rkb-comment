## CURRENT PRODUCER-FIRST INPUT CLASSIFICATION — 2026-12-30

This correction supersedes only the historical statement that the owner must supply both a public-read receipt and a positive-post locator. It preserves the read-only scope, all identity/completeness requirements, the prohibition on alternate API probes, and the existing BLOCKED state. Task-specific correction claim: Slack `1798648486.737689` (Launcher window/job `c3d7cfdd-fc1e-417d-9f62-9aad67e6d88e`).

### A. Parent-post locator is a product-generated output, not an owner input

The exact eligible parent `(owner_id, post_id)`, permalink and captured original are produced by `RKB-SCREEN-001` when its positive evidence-backed registry is accepted. Its canonical packet requires full original text, native IDs, permalink, source/capture provenance, screening decision and RKB passage/source/page locators. Therefore:

- Do not ask the owner to supply a post locator, permalink or export.
- Do not invent a locator or read comments before the exact parent row exists in the positive registry.
- Treat that row as the upstream product dependency from SCREEN-001. Its absence today is not an external gate and does not make SCREEN-001's producer work an owner task.
- This remains a separate optional comment-context extension; it is not a prerequisite for SCREEN-001 or core product acceptance.

### B/C. Exact current read-capability boundary

The current registered provider-neutral inventory was rechecked without making a VK call:

- `social_content_thread` is exposed only as a generic summary reader explicitly described as returning comment/reaction summaries **without native identifiers**. Its visible contract does not establish exact comment/reply identity, parent linkage, pagination or completeness.
- `social_comment_hints_list` is a bounded notification/mention-hints page with opaque item/root refs; it is not a complete per-parent comment/reply listing.
- `social_content_search`, `social_content_feed` and `social_content_item` do not expose a complete identity-preserving per-post thread contract.
- VKCOM `wall.getComments` schema documents an API method and response shape, but it does not create an executable, currently authorized project route. A `read_access=public` enum or a schema declaration is not proof of the active principal's grant.
- No current redacted receipt proves an authorized public-read principal/route for a complete identity-preserving comment/thread read. The prior denied `social_capabilities(platform=vk)` route is exhausted and must not be repeated.

This is the actual remaining capability/authorization boundary under the currently supported surface; it is not evidence that a positive parent locator must come from the owner. Do not bridge to another provider/API, infer permission from tool presence, expose credentials, or change ACLs. Preserve exact UNKNOWNs until an existing approved reader and its current public-read authorization are source-proven.

### Reactivation condition

Re-evaluate this task only when both conditions are met:

1. SCREEN-001 has generated an exact positive registry row; use its own `(owner_id, post_id)`, permalink and provenance without requesting an owner export.
2. An existing supported route and current redacted authorization evidence establish an identity-preserving full comment/thread response with exact comment/reply IDs, parent relationships, pagination and completeness semantics.

Only then run the already-specified single bounded read-only discriminator against that exact positive post. Until both conditions are evidenced, make no VK request. The task remains `BLOCKED / INVESTIGATION / P1`; no implementation child is justified by the present evidence.

---

## CURRENT OWNER SCOPE OVERRIDE — 2026-12-30 — read-only context for positive candidates only

This task performs only bounded, read-only acquisition of comment/thread context for a parent post already admitted to the positive candidate registry by SCREEN-001. Preserve exact post/comment identities, full text, replies/ancestor relationships, timestamps, pagination and completeness/error provenance, and attach the resulting context to that parent candidate. This task does **not** select or rank reply opportunities, classify comments for reply usefulness, invoke RKB search for an individual comment, produce reply candidates, draft/generate comment text, create review artifacts, invoke ChatGPT or publish. This override supersedes older paragraphs below that describe comment selection, per-comment RKB retrieval or a reply-draft handoff; those are not current deliverables.

# RKB-VK-001 — Read-only comment/thread context for positively screened posts

**Task ID:** RKB-VK-001  
**Problem Key:** vk.comment-thread.post-qualified-scan  
**Normalized problem:** The product has no accepted, tested read-only contract for retrieving and analysing comments/replies on a post only after the post itself passes screening.  
**Task type:** INVESTIGATION  
**Priority:** P1  
**Status:** BLOCKED — source/contract investigation is complete to the current access boundary. A live discriminator is not safe: canonical approved artifacts contain no exact `verified_post` locator, and no currently exposed provider-neutral route proves identity-preserving public comment/thread retrieval with verified VK read authorization. The current immediate retry was started and claimed (details below); the older expired attempt remains preserved as history. This blocks only the live comment-read acceptance, not the owner requirement for public-wall reading. 
**Role sponsor:** Global Driver (product pipeline accountability)  
**Parent:** RKB-PIPE-001  
**Related tasks:** RKB-INT-001, RKB-SCREEN-001, RKB-VK-002; RKB-DRAFT-001 is historical post-field evidence only.  
**Canonical repository:** onedayonemasterpiece/rkb-comment, default branch main

## Owner-relevant outcome

Specify and prove the bounded second-stage read that acquires comments and nested replies only for a parent post already admitted to SCREEN-001's positive candidate registry. The output is an identity-preserving context snapshot attached to that parent candidate—not a selected comment, reply opportunity or draft.

## One primary question

Can the current authorized VK read path retrieve the exact comment list and relevant thread replies for a passed post, with enough native identity and pagination evidence to associate a proposed reply with the correct post and parent comment, without requiring community administration rights or any write permission?

## Person-level outcome, concrete gap and root

- **Who notices/how often:** the downstream consumer of each persisted positive post candidate that needs its original discussion context.
- **Concrete gap:** after SCREEN-001 admits a positive candidate, the product has no accepted, identity-preserving comment/thread snapshot attached to that parent post. Scanning unqualified posts would violate the positive-only gate and waste reads.
- **Root component:** missing authorized, post-qualified read acquisition and exact parent/comment/reply identity correlation; not comment relevance analysis or a publishing transport.

## Existing evidence and boundaries

The 22-Dec VK access audit distinguishes public-wall reading from administrator/publisher access and says the current destination resolver cannot serve an unrelated public community as a read-only feed source. It did not establish the live scopes of the current service/user tokens.

The official VK API schema lists wall.getComments with owner_id and post_id, pagination via offset/count (count maximum 100), sorting, preview_length (0 requests untruncated comment text), optional comment_id, and thread_items_count (maximum 10). The schema advertises user and service token types, but this does not prove that the project's actual token, host route or current provider scopes can call it:
https://github.com/VKCOM/vk-api-schema/blob/master/wall/methods.json

## Required investigation

1. Establish the exact gate: comment retrieval is allowed only after the parent post has a durable positive/eligible entry in SCREEN-001's candidate registry. Preserve the stable candidate ID, permalink, native `owner_id` and `post_id`.
2. Trace the existing project read path and its authorization semantics. Distinguish public post read, public comment-list read, nested thread/reply read, target-community administration and user-token write/comment permission. Do not infer one permission from another.
3. Verify from the current official API contract the exact `wall.getComments` request/response semantics, pagination, sorting, full-text options, top-level comment identifiers and nested thread representation. Specifically examine `comment_id`, `thread_items_count`, `start_comment_id`, `offset`, `count` and returned totals; do not assume one request retrieves every reply.
4. Determine whether the owner-preferred service principal can perform the read through an already-supported route. Do not read, print, copy or export raw token values. Any live capability evidence must be an existing authorized read surface with a redacted receipt.
5. Design handling for disabled/deleted comments, comments unavailable due to access policy, pagination changes, duplicate comments, nested replies, repost/post identity and comments arriving during the scan. Separate known-empty from read failure or incomplete thread read.
6. Determine the smallest reasonable scan budget and depth policy from measured volume and provider limits; do not hard-code a threshold equal to today's observation.
7. Define how the complete comment/thread snapshot is correlated to and attached to its parent positive candidate. Preserve exact comment IDs, `reply_to_comment`, `parents_stack`, timestamps and pagination; do not score, select or classify comments for a later reply.
8. Do not invoke RKB search for individual comments. Confirm that the parent candidate already carries its own screening/RKB evidence from SCREEN-001, and preserve that parent linkage unchanged when attaching comment context.
9. Design fixture-backed tests and one safe live read discriminator using an already-authorized positive candidate, with VK writes=0.

## Hypotheses, counterargument and cheapest test

- **Hypothesis:** `wall.getComments` or an already-supported reader wrapper can supply identity-preserving public comment data after a parent post is admitted to the positive registry.
- **Strongest counterargument:** the schema may advertise the method while the actual project service principal, installed wrapper or provider policy does not authorize the read; nested replies and pagination may also require separately bounded requests.
- **Cheapest discriminator:** once both prerequisites exist (an exact positive-registry parent locator and an already-authorized redacted public-read receipt), trace the existing wrapper and issue one bounded read-only request. Until then, do not probe another API or treat tool discovery as authorization.

## Deliverables

- A source-backed read/process map and field-level request/response specification for an identity-preserving comment/thread snapshot.
- A read-only principal/scope/host-route capability matrix, with UNKNOWN where runtime evidence is not exposed.
- A pagination, nested-thread and completeness strategy with exact parent/comment/reply identity correlation and rate-limit accounting.
- The positive-registry-entry → bounded comment/thread read → context snapshot attached to the same parent candidate sequence.
- A fixture plan and one safe live read discriminator using an exact positive candidate and an already-authorized public-read route.
- Exact implementation gaps/tests, if any, limited to this read-only context contract; no new transport or reply-generation feature.

## Explicit non-goals and safety

- No `wall.createComment`, `wall.post`, reply, edit, delete, reaction or any VK mutation.
- No comments/thread reads before the exact parent post is present in SCREEN-001's positive candidate registry.
- No reply-opportunity selection, comment relevance scoring/classification, per-comment RKB search, reply-candidate records, generated text, drafts, ChatGPT list-processing, owner-review workflow or publication.
- No raw tokens, credential changes, permission/ACL changes or direct-key/alternate-account bypass.
- No new HTTP bridge, MCP, queue, listener, second reader or duplicate API client if an existing route already does the job.
- Do not use a publisher/admin destination resolver as a substitute for public read access.

## Closure criteria

DONE only when the existing authorized read path and its principal are evidenced separately from publisher/admin permissions; exact parent post and comment/reply identities, full-text behavior, pagination and completeness semantics are independently tested; and a bounded real read is attached to the correct SCREEN-001 positive candidate with same-run readback. A schema page or mock fixture alone is not runtime acceptance. If access is not exposed, retain the exact owner-controlled boundary and do not invent a workaround.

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

VK-002 is registered as conditional DRAFT, dependent on this investigation's proof of the existing authorized identity-preserving public-read route and exact API/thread pagination semantics, plus SCREEN-001's positive-post gate and INT-001's selected single runtime. It reads comment context only for existing positive candidates and attaches that context to the parent record. Per-comment RKB retrieval is not part of VK-002. No VK writes.


## Read-only retrieval investigation — 2026-12-30 — immediate retry

### Execution and attempt history

- Current dispatch request_id: `rkb-vk001-comment-thread-read-retry-20261230-01`.
- Current Launcher job_id: `5c988794-df3c-4713-861f-b2c6f1a41e3f`; device `desktop` (Маяк); no `scheduled_at` was supplied.
- The exact job was reported `started` through `chatgpt_report`; the current registry snapshot recorded delivery `CLAIMED`. A task-specific Slack claim with the actual job ID was posted in the canonical thread at `1798623480.469189` (permalink: https://mira-projects.slack.com/archives/C0C8RT9JB2P/p1798623480469189?thread_ts=1798468236.395289&cid=C0C8RT9JB2P).
- Retained prior attempt unchanged: request `rkb-vk001-post-qualified-comment-scan-mayak-20261229-2300-01`, job `816860e8-fdfc-40d2-bc9f-bdadb761d03f`, scheduled 2026-12-29 23:00 Europe/Tallinn; terminal delivery `needs_review`, execution `unknown`, no chat ID, browser claim expired. It is attempt history, not a reservation for this read-only investigation.
- The current lifecycle's first owner directive explicitly allows an immediate repeat of a read-only INVESTIGATION after claim expiry; it requires a new request ID, `device_id=desktop`, and no future `scheduled_at`. The denied `social_capabilities(platform=vk)` call from the owner recovery conversation was not repeated.

### Existing approved candidate audit

- The canonical tree on `main` contains no qualifying original-post/corpus record. The prior FQO repository audit recorded `0 verified_post / target 30–50` after checking the corpus schema, TeleMax index, VK access audit and initial RKB evidence (Slack `1798590847.418019`).
- The ten TeleMax entries in `docs/research/2026-12-22-telemax-post-index.md` are explicitly `candidate_only`: no direct VK permalink, native owner/post IDs or complete original post text. They are not eligible read targets.
- `docs/research/initial-rkb-evidence.md` contains RKB source passages for several themes, but explicitly says no exact VK post was matched. The latest Main monitor receipt summarized in the active thread has four aggregate candidates but does not supply an exact candidate permalink + owner_id/post_id + captured original text in the approved artifacts inspected here.
- Therefore no exact eligible post was available for a bounded post-specific read. No synthetic owner_id, post_id, item_ref or permalink was constructed.

### Registered provider-neutral read surface — exact contract observed

The currently connected Events Bot provider-neutral tool inventory exposes these VK-relevant readers:

| Registered operation | Observed contract | Suitability for this task |
|---|---|---|
| `social_content_feed` | Bounded feed read through an opaque target reference; results include opaque item refs and post/message content. | Can acquire feed items where the target and authorization are already bound; does not itself specify per-post comments or reply-parent linkage. |
| `social_content_item` | Reads one already-bound opaque item reference; result includes an opaque item ref, kind, text, timestamp and target reference. | Reads a post/item, not its complete comment list or nested thread. |
| `social_content_thread` | Description: “Read comments or reaction summaries without native identifiers.” The advertised signature accepts a generic object and returns a generic object; no typed args/response fields are exposed. | A comments summary reader exists, but the currently visible contract cannot prove exact comment identity, parent linkage, pagination or completeness. It is insufficient as the accepted reply-target contract. |
| `social_comment_hints_list` | Bounded VK comment/mention notification page; typed result has `item_ref`, `root_item_ref`, `published_at`, `text`, and `kind=comment`. It accepts explicit authorization/read-access fields. | Notification hints only, not a complete per-post list; `root_item_ref` links a hint to a root item, but the schema does not expose a direct parent-comment/reply chain or total/page completeness for one post. |

`social_capabilities` was explicitly denied in the owner recovery conversation. No second capabilities probe was made. Tool presence and enum values such as `read_access=public` are not proof that the current principal has a public VK read grant. No approved current receipt proves that `social_content_thread`, `social_comment_hints_list`, or a direct `wall.getComments` adapter invocation is authorized for the exact target. No reader operation was called as a workaround for the denial.

The historical 22-Dec VibePublish audit is a separate boundary, not a comment-read receipt: its destination resolver required target-admin status and publish rights, and the exact community resolution failed `provider_access_denied` at `op_156efaeb55544aceadef4e3b4f631238`. That operation checked publish-destination eligibility, not permission to read a public wall's comments. The old browser profile was signed out. Neither result proves that a public read is denied; neither provides a usable read route.

### Owner permission versus actual runtime authorization

- Owner requirement UR-011 says public community reading and commenting should not depend on community administration; standalone post publishing remains restricted to owned destinations.
- Owner preference UR-012 is to read through the existing service VK token and reserve the existing user token for comment writing/publication. No raw token or secret was read.
- The current VKCOM schema lists `wall.getComments` token types `user` and `service`; this is an API-method contract, not evidence that the actual service token is configured, has `vk:read:public`, or is authorized for a particular community/post. The legacy `wall.getComment` method lists only `user` token type.
- No current redacted permission receipt, service-principal alias/presence receipt, target authorization receipt or successful public comment-read receipt was found in the approved project artifacts inspected.

### VK wall.getComments contract — source-backed, not runtime-proven

Current VKCOM schema files inspected: `wall/methods.json`, `wall/responses.json`, `wall/objects.json`, and `comment/objects.json` (schema version 5.199 at the inspected `master` snapshot):

- Parent wall-post identity is the pair `(owner_id, post_id)`. A community owner is represented by a negative `owner_id`; `post_id` is the wall post identifier. Do not substitute `from_id` (post author) for `owner_id` (wall owner).
- A comment's own identifier is `wall_wall_comment.id`. It is not the wall post ID. Comment records also expose `post_id` and `owner_id` as post context.
- Reply relation is distinct from identity: `reply_to_comment` identifies the comment being replied to; `parents_stack` carries an ancestor-ID stack; `reply_to_user` is the user being replied to, not the parent-comment ID. A reply is itself a comment with its own `id`.
- A comment may carry a `thread` object with `count` and `items`; the thread schema also has `can_post`, `show_reply_button`, `groups_can_post` and `author_replied`. A thread count larger than the returned thread items means the embedded thread sample is incomplete.
- Request parameters: `count` is capped at 100; `offset` selects a subset; `sort` accepts `asc`, `desc`, or `smart`; `preview_length` defaults to 90 and `0` requests untruncated comment text; `thread_items_count` defaults to 0 and is capped at 10; optional `comment_id` is a comment identifier; `start_comment_id` is present as a nonnegative integer.
- Response fields include `count` (total), `items`, and `current_level_count` (count at the current level), plus `can_post`, `show_reply_button`, `groups_can_post`; the extended response also carries `profiles`, `groups`, and `post_author_id`. `can_post`/`groups_can_post` are informational response fields, not a grant to write.
- The machine schema does not describe the precise interaction among `comment_id`, `thread_items_count`, `start_comment_id` and `offset`, nor does it declare a next-page cursor. It is therefore not safe to claim that setting `thread_items_count=10` retrieves an entire long thread or that `start_comment_id` behaves as a fully verified cursor. Test those semantics before claiming completeness. Use `count` plus stable sort/offset with deduplication as the known page contract; treat total changes during a scan as partial until reconciled.
- `api_error_wall_access_replies` is the schema's named error for replies inaccessible under the method. Distinguish it from a known-empty thread, deleted item or transient failure.

Primary sources:
- VKCOM method schema: https://github.com/VKCOM/vk-api-schema/blob/master/wall/methods.json
- VKCOM response schema: https://github.com/VKCOM/vk-api-schema/blob/master/wall/responses.json
- VKCOM wall comment object schema: https://github.com/VKCOM/vk-api-schema/blob/master/wall/objects.json
- VKCOM comment thread object schema: https://github.com/VKCOM/vk-api-schema/blob/master/comment/objects.json

### Decision

**No live discriminator was executed.** There was no approved exact post locator and no current permission receipt for a public, identity-preserving comment reader. Calling `social_comment_hints_list`, `social_content_thread`, `social_item_resolve` or another provider API without that target/authorization evidence would turn tool discovery into a permission workaround, which is expressly out of scope.

**No code child is justified yet.** The installed thread summary is not a typed/identity-preserving contract, but its actual returned shape and implementation route are not available in a current approved receipt; it is premature to decide whether to extend that operation or use an existing adapter. Existing `RKB-VK-002` remains conditional DRAFT and must not be promoted until this task's read route and SCREEN-001's positive post gate are evidenced. No new bridge, VK client, permission change or admin/publish dependency is proposed.

### Implementation-ready test and acceptance plan

1. **Eligibility gate:** given a post marked positive by SCREEN-001, permit exactly that post's comment read. For negative, uncertain, unavailable-provider or missing-locator cases, assert zero comment-read calls.
2. **Identity fixture:** use a known test fixture with a community post `(owner_id < 0, post_id > 0)`, top-level comment `id`, one reply with its own `id`, `reply_to_comment` pointing to the exact parent, `parents_stack` containing the ancestors, and `reply_to_user` set independently. Assert no post/comment ID namespace collision.
3. **Text fixture:** verify punctuation, line breaks and full comment text with `preview_length=0`; separately verify the default 90-character preview is marked truncated and never treated as full evidence.
4. **Pagination fixture:** exercise 0, 1, 100, 101 and multi-page comment sets; verify `count`, returned item count, offset progression, stable sort, deduplication and exact comment IDs. Simulate new comments appearing during the scan; reconcile totals or mark partial instead of claiming completeness. Test `start_comment_id` only as an explicit anchor experiment because the current schema does not define its full semantics.
5. **Thread fixture:** exercise no replies, exactly 10 replies and more than 10. Compare `thread.count` to embedded `thread.items`; when incomplete, test a separately bounded `comment_id` read and its pagination semantics. Until that is proven, retain `thread_incomplete` rather than inferring all replies were read.
6. **Failure fixture:** separately assert known-empty, inaccessible replies (`api_error_wall_access_replies`), deleted comments, disabled comments, inaccessible post, stale post, transient provider error and pagination inconsistency. Never silently coerce an error to an empty list.
7. **Authorization fixture/live discriminator:** use an already-authorized public read principal only; receipt must identify the route, principal alias/presence, public-read authorization outcome, target and bounded request without exposing a token. Do not require group-admin/publish rights. A single future live discriminator should use one exact `verified_post`, `count<=10`, `preview_length=0`, fixed sort, and `thread_items_count<=10`, then verify item IDs and completeness; no mutation endpoints.
8. **Parent evidence preservation:** do not invoke the RKB CLI for an individual comment. Assert that the parent positive candidate retains its SCREEN-001 RKB source/passage/page provenance and attach the comment snapshot to that same parent identity without changing or replacing its evidence.
9. **Safety assertions:** VK write operations = 0; database writes = 0; raw secrets logged = 0; no publish/admin destination resolver used as a read substitute.

### Exact remaining blocker and next action

The unavailable access surface is an **already-authorized VK public comment/thread read route for an exact parent post, with an identity-preserving response and a verifiable current read principal**. The project currently exposes a thread-summary tool without native identifiers and a notification-hints tool without full per-post thread semantics; no receipt connects either to the current public-read permission. Canonical approved artifacts also contain no exact positive-registry post locator. SCREEN-001's positive candidate entry is a mandatory gate before any live comment read.

Next action: obtain an existing approved, redacted public-read receipt/route for `wall.getComments` or the already-installed identity-preserving provider-neutral reader, and an exact SCREEN-001 positive candidate with permalink and captured `(owner_id, post_id)`. This is not a request to broaden scopes, rerun the denied capability probe, use another provider API, or reveal credentials. Only after both prerequisites exist should one bounded read-only discriminator be executed and its exact receipt/readback appended.

### Work performed / not performed

- Source/document reads: current main registry, this task packet, lifecycle first directive, first Handoff override, AGENTS.md, owner requirements UR-011/012/016/017, VK access audit, TeleMax candidate index, corpus schema, initial RKB evidence, and conditional VK-002/SCREEN-001/PIPE-001 packets.
- Tool-contract reads: current registered VK provider-neutral social readers and VKCOM schema 5.199 files listed above.
- Exact test operations: none; no project test or live VK read ran because the authorized target/read route preconditions are absent.
- External mutations: VK writes 0; DB writes 0; permission/ACL changes 0; secrets exposed 0; provider calls to VK 0; code changes 0; PR/merge/deploy 0.
- Owner scope alignment: this packet now limits the task to positive-candidate comment/thread context acquisition; comment relevance selection, per-comment RKB search, reply candidates and all comment-authoring/review work are explicitly out of scope. The task remains BLOCKED on the same missing authorized read route and exact positive-candidate locator.
- Shared artifacts intentionally untouched: task registry, shared Worklog and current Handoff. Only this task packet and the task Slack thread are in this result's write scope.