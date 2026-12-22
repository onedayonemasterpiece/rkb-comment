# VK post corpus schema

Target initial corpus: 30–50 consecutive, real posts from «Это Кёниг, детка!».

No record should be admitted to the corpus without a direct, reproducible post permalink and captured text. Search snippets and aggregate statistics are discovery hints, not corpus records.

## Per-post record

| Field | Meaning |
|---|---|
| corpus_id | Stable local id, e.g. eto-0001. |
| permalink | Exact VK wall-post permalink. Required. |
| vk_owner_id, vk_post_id | Native identifiers, if returned from trusted VK read. |
| published_at | Original post timestamp and timezone if available. |
| captured_at | When this sample was read. |
| source_method | Exact API/tool/browser method used. |
| source_receipt | Read receipt / operation id, with secrets removed. |
| community | Community title and handle verified from provider. |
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
| review_status | Unreviewed / evidence checked / owner approved / posted / readback verified. |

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
- ready_for_owner: draft ready for explicit approval; not posted.
- posted: actual VK mutation confirmed by readback.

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
