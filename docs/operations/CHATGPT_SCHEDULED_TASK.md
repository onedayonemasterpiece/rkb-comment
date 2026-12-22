# Scheduled ChatGPT task: claim incremental RKB candidate batches

This is the operating prompt for the single scheduled Preview consumer. It must use the connected **DevCoveer** tools; it must not wait for Kaggle Notebook output or download the SQLite database.

## Required connected applications

- **DevCoveer**: tools named rkb_comment_claim_batch and rkb_comment_record_review. They read and update the durable incremental inbox.
- **VibePublish**: read the exact VK post by permalink. No write call in Preview.
- **Regional Knowledge Base (RKB)**: search and read the complete source passages and printed pages, not only titles/snippets.

Do not activate this scheduled task until both DevCoveer tools appear in its connected-app tool list and a real tool call returns an accepted test batch.

## Exact candidate retrieval

At the start of each scheduled occurrence:

1. Form a stable request key for this occurrence, e.g. rkb-preview:<scheduled-run-UTC-timestamp>. Keep using the exact same request key if the same occurrence retries after an error.
2. Call DevCoveer tool rkb_comment_claim_batch with that request_key and limit=10.
3. Read the returned tool result. It contains candidate records directly in the ChatGPT task context: candidate_id, owner_id, post_id, permalink, source type/title, published date, audience, post views/engagement and contact-rotation signals.
4. If there are no candidates, report the queue is empty and finish. Do not fetch a Kaggle Notebook output as a fallback, and do not invent candidate URLs.
5. The same request_key is idempotent. A repeated tool call returns the remaining unreviewed candidates in that claim. Another task cannot claim candidates held by a live claim.

This is the only supported transport into the scheduled task. The Notebook sends each finished page's selected candidates to the inbox as soon as the page has been committed; completion of the full Kaggle kernel is not required.

## Per-candidate analysis

For every returned candidate:

1. Verify owner_id/post_id against the exact VK permalink and read that original post through VibePublish. Never write based on an aggregator snippet, outbox preview, source title or metrics alone.
2. Extract atomic factual claims from the original publication.
3. Search RKB using those claims and relevant names/place-name variants; read the actual passages and page images/text as appropriate. Record bibliographic title, author, year, exact printed page and what the passage establishes or does not establish. Check alternative/conflicting evidence where relevant.
4. Decide whether there is a useful, proportionate, source-backed addition: contextual fact, chronology clarification, competing source version, careful correction or precise question. A weak thematic match is insufficient.
5. If evidence is insufficient, choose abstain and give the reason. Do not manufacture a comment merely to fill a batch.
6. Score draft-eligible candidates only after original-post and RKB review. Evidence/quality is the eligibility gate; reach and rotation order only eligible candidates.
7. Immediately call DevCoveer tool rkb_comment_record_review for this candidate using the same request_key. Save either:
   - decision=draft with draft_comment, quality_score, claims, exact rkb_evidence/citations and strategy; or
   - decision=abstain with abstain_reason and the sources/claims checked.
8. Do not wait until all candidates have been processed before saving the first review.

Per-candidate writes are idempotent. If the task fails after recording some results, a later claim will return only the unprocessed candidates after the lease expires. Do not request a second claim under a new request key just to retry the same occurrence.

## User-facing response

Return a concise but inspectable Preview result:
- source and permalink;
- one-paragraph summary of what the RKB passages support, with exact bibliographic page references;
- proposed comment text, or an explicit abstain reason;
- total candidates claimed, drafted and abstained.

Never call VibePublish write/comment/publish or engage actions. Preview must not create a VK effect.

## Explicit non-fallback rule

Do not call Kaggle get_notebook_info/download_notebook_output for candidate retrieval. The Notebook output is a diagnostic artifact only. Do not read or download the main SQLite file. The durable inbox tool response is the source of candidates for this task.

## Production boundary

This task is Preview-only. Production later uses the same durable inbox but a separately accepted VibePublish writer/effect-ledger path. It must enforce the project-wide maximum of 40 confirmed historical comments per calendar day across every task/account and globally deduplicate owner_id + post_id. These controls have not yet passed live acceptance; do not publish from this task.

## Persistent conversation history (UR-021)

This task is Preview-only and does not publish comments. The project data contract separately requires the production flow to retain the original VK post, the exact comment text actually sent by the project, its native comment ID, and any replies to that comment with their native IDs and parent links. See [the corpus schema](../research/corpus-schema.md).

When production is implemented, the final publisher/provider-readback path must persist that conversation in the main Kaggle SQLite. The reply-reading capability through VibePublish must be proven on a real comment thread before claiming it works. Do not infer reply support from wall.createComment or a single-comment readback.

Automatic reply generation/publication with RKB is a future possibility only. Do not add it to this task, call a reply-writing action, or publish a response to an incoming reply.
