## CURRENT OWNER CLARIFICATION — 2027-01-01 — provider attribution for one selected runner

A production post uses one selected inference backend for its screening and optional supplemental comment draft. The same backend/model attribution is carried into the POST→COMMENT-DRAFT pair; do not imply that four models prepared each operational post. Four-way same-original execution is confined to EXP-002 lab mode. For Gemini Live, preserve its one session/interaction ID and every tool-call/CLI invocation correlation; for one-shot callers, keep their provider/model/request IDs. Persist only the existing pair/audit/outbox shape; add no new table or queue.

---
## CURRENT OWNER DIRECTIVE — 2026-12-31 — durable live POST→COMMENT-DRAFT corpus and published-comment links

## CURRENT OWNER OPERATING CLARIFICATION — finite commissioning, then unattended production

DRAFT-002 is the durable pair/report output for an autonomous product, not an endless owner approval queue. The owner inspects POST→COMMENT-DRAFT pairs only during the finite DRAFT-003 commissioning phase. After one pipeline-level acceptance and one-time VK-003 go-live enablement, the same records are updated automatically to POST→PUBLISHED COMMENT with actual VK comment ID and verified direct URL. No per-pair, per-comment or per-run approval is required after go-live. The current scheduler continues multiple sweeps per day; DRAFT-002 reports results and exceptions.



This directive supersedes the older SUPERSEDED / ChatGPT-out-of-scope / reply-draft contract below. RKB-DRAFT-002 is restored as a required RKB product output. It does not publish comments itself.

# RKB-DRAFT-002 — Persist the owner-review POST→COMMENT-DRAFT list

**Task ID:** RKB-DRAFT-002  
**Problem Key:** comment.post-to-draft-pair.owner-review  
**Task type:** NOTEBOOK_CODE / P1  
**Priority:** P1  
**Status:** DRAFT — depends on SCREEN-001's positive routed candidate records and RKB-INFER-001's per-post route; LIVE-001 supplies the draft path only when the selected provider is Gemini Live.  
**Role sponsor:** Global Driver / Product Value Owner  
**Dependencies:** RKB-SCREEN-001 (positive candidate from the selected provider with exact original identity and RKB evidence); RKB-INFER-001 (one-provider production route); RKB-LIVE-001 only when Live is selected; MAIN-009 persistence/checkpoint baseline.  
**Related later phase:** RKB-DRAFT-003 one-time pipeline commissioning; RKB-VK-003 autonomous comment publication after go-live.  
**Canonical repository:** `onedayonemasterpiece/rkb-comment`, default branch `main`.

## Owner-visible result

The owner sees one durable, continuously growing list of exact pairs:

**original VK POST → proposed supplemental COMMENT**

The pairs come from fresh real posts acquired by the normal expanding monitor/crawler source set, not from synthetic fixtures or a fixed 30–50-post sample. The operational live pair list itself is the real corpus for owner demonstration/debugging. Each row makes it possible to inspect the exact post and its proposed context addition together, with the supporting RKB evidence.

This task does not generate text (LIVE-001 does), decide screening eligibility (SCREEN-001 does), or publish (VK-003 does). It does not create reply drafts.

## Pair record contract

Each pair must preserve at minimum:
- stable candidate/pair ID and exact native VK `owner_id/post_id`;
- canonical source post URL/permalink, community/profile identity, publication/capture time, full original text and content hash;
- positive screening decision/reason and evidence that RKB has useful material capable of supplementing this specific post;
- exact proposed supplemental comment text, or explicit abstention/reason (no placeholder text);
- exact RKB query/CLI invocation UUID, document/book/source/passage IDs, printed page/locator, excerpt and provenance that support the draft;
- selected provider/model/version and route tier; each attempted provider/admission outcome and exact pre-send fallback reason; provider request/interaction and controller reservation/call/finalize/usage receipts; each distinct RKB CLI invocation UUID and evidence provenance; generation timestamp. For Gemini Live, additionally record the one session/interaction ID and every tool-call/function-result correlation;
- uncertainty/incomplete retrieval flags, draft revision/version and commissioning/production state;
- after the one-time VK-003 go-live gate: publication status, actual VK comment ID, canonical clickable comment URL/permalink, published timestamp, exact comment content hash and idempotent write receipt. This status is machine-updated; it does not wait for pair-level approval.

A draft must add relevant grounded context, not repeat or merely paraphrase the source post. An abstention is a valid result and must remain visible as an abstention rather than being dropped from review/denominator accounting.

## Implementation boundary

- Reuse the existing candidate, SQLite/checkpoint/outbox and triage-audit records where possible. Add only fields demonstrably missing from the existing row contract. No separate queue, service, DB table, dashboard or review platform unless an exact persistence/visibility defect requires it and has its own approved packet.
- One active pair per original native post identity. Re-observation updates the same pair under a deterministic/idempotent upsert; it must not create duplicates.
- The owner-facing list preserves negative/uncertain/unavailable decisions in audit; only positive candidates with useful real RKB evidence receive a comment draft.
- The pair list grows as the crawler acquires fresh posts across its configured and expanding public-source set. Do not restrict it to one hardcoded community or the EXP-004 benchmark sample.
- During commissioning, the output is a reviewable POST→COMMENT-DRAFT list/export with original post, draft and evidence together. After go-live, DRAFT-002 reports POST→PUBLISHED COMMENT with actual ID/URL.
- VK writes remain zero during DRAFT-002 and DRAFT-003 commissioning. VK-003 later performs unattended writes after one-time pipeline acceptance; do not require pair-level owner approval.

## Acceptance

- Real source-derived positive candidates and the same selected provider's optional draft result produce a durable POST→COMMENT-DRAFT list; do not invoke a second model solely for drafting.
- Every pair has exact post identity/full text/permalink and traceable RKB source/page provenance plus one selected provider/model/tier and controller/invocation metadata. Any pre-send fallback attempts are recorded; a valid review/abstention is terminal. Live pairs preserve one session and all tool calls.
- No pair is generated for negative, uncertain, unavailable, duplicate or evidence-unsupported posts; abstention/reason is recorded.
- Repeated monitoring cycles are idempotent: one original post maps to one active pair; a revised draft updates the same pair with revision/provenance, not a duplicate row.
- The owner can inspect the complete actual pair list and distinguish commissioning draft, abstention, failed/skipped and (after VK-003) published states; these statuses are persisted automatically after go-live without manual item approvals.
- Same-run Main outputs/checkpoint and exact hashes are independently read back.
- VK writes = 0; DB/Dataset writes = 0; no reply drafts; raw secrets exposed = 0.

## Closure

DONE only when the Main runtime repeatedly emits the durable, owner-inspectable live pair list from natural fresh monitored posts with exact RKB evidence/provenance, idempotent readback and truthful abstentions. DRAFT-003 is a one-time pipeline-level commissioning/go-live gate; publishing/link persistence is the automated VK-003 production phase. No per-pair approvals after go-live.

## Historical packet preserved

The older packet described post/reply drafts, ChatGPT list-processing and owner-review UI as out of scope. That scope was superseded by the explicit owner direction on 2026-12-31. Reply generation remains out of scope; the restored requirement is only one supplemental comment draft per eligible original post.
