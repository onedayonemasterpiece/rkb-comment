# VK post corpus schema

Target initial calibration corpus: 30–50 consecutive, real posts from the seed community «Это Кёниг, детка!». The ongoing monitoring portfolio is broader: it includes public community walls and public personal profile walls. Profile/community sources may be discovered through public group members, profile followers and friends, with bounded sampling before inclusion.

No record should be admitted to the corpus without a direct, reproducible post permalink and captured text. Search snippets and aggregate statistics are discovery hints, not corpus records. Do not bypass closed lists or walls.

## Per-post record

| Field | Meaning |
|---|---|
| corpus_id | Stable local id, e.g. eto-0001. |
| permalink | Exact VK wall-post permalink. Required. |
| source_type | community or profile. |\n| vk_owner_id, vk_post_id | Native identifiers, if returned from trusted VK read. Negative owner_id denotes a community; positive owner_id denotes a personal profile. |
| published_at | Original post timestamp and timezone if available. |
| captured_at | When this sample was read. |
| source_method | Exact API/tool/browser method used. |
| source_receipt | Read receipt / operation id, with secrets removed. |
| source_title | Verified community title or profile display name. |\n| discovery_origin | For discovered profiles: first root source/relation and all additional discovery paths (group members, profile followers, profile friends). |
| text_original | Exact captured text; preserve punctuation and line breaks. |
| attachments | Available photos, scans, maps, links and attachment references. |
| historical_entities | People, places, buildings, dates, institutions, events. |
| claims | Atomic factual claims extracted from the post. |
| claim_status | Supported / contradicted / disputed / not found / non-factual. |
| rkb_queries | Exact RKB search queries used. |
| rkb_sources | Citation, author, year, printed page, passage id and exact support. |
| alternative_sources | Independent or conflicting sources and their precise differences. |
| strategy | Add fact / alternative view / chronology / context / correction / question / abstain. |
| draft_comment | Candidate reply. Empty if abstaining. |
| abstain_reason | Why comment would be weak or unsafe. |
| review_status | Unreviewed / evidence checked / previewed / debug publish intent / published / readback verified / abstained. |

## Claim granularity

Split compound prose into claims that can be assessed independently. Example:
- “The building dates to 1901.”
- “The architect was X.”
- “It served as a hospital in year Y.”

Do not mark all claims supported because one related book was found.

## Status labels

- verified_post: direct permalink and original text captured.
- candidate_only: topic found in external snippets or prior conversation, no post permalink.
- rkb_evidence_only: source evidence exists but no matching VK post.
- reviewed: evidence and caveats have been examined.
- abstain: no defensible contribution.
- ready_for_preview: draft ready to be shown in ChatGPT task output; not posted.
- previewed: draft shown in task output; the exact post is reserved against reuse by a later task.
- debug_publish_intent: one-off test publish reserved on a new post; unknown outcomes are reconciled, never blindly retried.
- posted: actual VK mutation confirmed by provider readback.

Only verified_post records count toward the 30–50 post target.

## Corpus-level analysis after 30–50 posts

Only after enough records exist, assess:
- share of posts with RKB evidence;
- most common factual claim types and historical themes;
- recurring ambiguity and disagreement patterns;
- useful evidence density and retrieval quality;
- false-positive search results;
- best response strategy by situation;
- abstention causes;
- what a deterministic filter can safely detect versus what needs semantic judgement.

Do not design or tune the advanced filter based on a handful of anecdotal cases.


## Personal profile walls and discovery

The schema treats a personal wall as a first-class source, not a special attachment to a community. Preserve the positive VK owner_id and exact profile permalink. A profile is included in the permanent monitoring portfolio only after a bounded sample of its public wall has been evaluated.

The discovery registry should contain:
- profile user_id (globally unique);
- every root community/profile and relation through which it was found;
- first_seen timestamp and page cursor/offset for each root relation;
- sample timestamp and a small set of public post IDs/permalinks/engagement signals;
- decision: new / included / excluded / blocked, reviewer and reason;
- whether its public wall is accessible.

Store all discovery paths even when the same user ID appears in multiple groups or profile networks. Do not repeat completed list scans by default. Closed followers/friends/walls are recorded as blocked and are not bypassed.

## Effect deduplication

The effect identity is the pair (vk_owner_id, vk_post_id), not ChatGPT task ID, account ID, or comment text. The same candidate cannot be previewed/published again through another task. A lost provider ACK leaves an unknown effect for reconciliation. Deleting a comment by owner decision does not free the post for a second comment.

## Project comment history and replies (UR-021)

The post corpus remains the source record for the original publication. When the project actually publishes a comment, preserve a linked conversation record rather than replacing the candidate with a final text or keeping only the provider receipt.

### Original post snapshot

Retain the exact source identity and the content that was commented on:
- native VK `owner_id + post_id` and exact permalink;
- source type/title and author/community identity;
- published timestamp and capture timestamp;
- exact available post text and available attachment/link references;
- the read receipt or source reference that produced the snapshot.

### Project comment record

For each actual project comment, retain:
- native VK `comment_id` and parent `owner_id + post_id`;
- exact text that was sent (not a later regenerated draft);
- provider operation/effect request key and confirmed publish/readback receipt;
- sent/readback timestamps;
- RKB claim/evidence references and the draft/review record that produced it.

Preview drafts and abstentions remain distinguishable from actual published comments. A preview is not a published comment and must not be presented as one.

### Replies to the project comment

Store each retrieved reply as its own record, linked to the exact project comment and root post:
- native reply/comment ID;
- parent comment ID and root post owner_id/post_id;
- author identity as returned by VK;
- created timestamp and retrieval timestamp;
- exact available reply text and attachment/link references;
- provider read receipt and pagination/cursor position when exposed by the read API.

Preserve nested parent-child relationships if the provider exposes them. Deduplicate by provider-native reply identity, not by text or author. Keep the saved original comment text unchanged even if the project later replies to a reply.

The record must make it possible to answer: which original post was commented on, exactly what the project wrote, whether anyone replied to that comment, who replied, what they wrote, and whether later replies were added.

### Planned, not implemented: RKB-assisted replies

A future stage may analyse replies and prepare an answer grounded in RKB. The saved relationship between original post, project comment and incoming replies must not prevent this extension. **Do not implement automatic reply generation or publication in the current MVP.** No automatic response to incoming replies is authorized by this schema update; it records the future direction only.
