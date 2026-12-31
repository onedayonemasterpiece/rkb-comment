# RKB-DRAFT-003 — Iteratively debug real POST→COMMENT-DRAFT pairs with the owner

**Task ID:** RKB-DRAFT-003  
**Problem Key:** comment.post-to-draft-pair.owner-supervised-real-corpus-debug  
**Task type:** RUNTIME_DELIVERY / P1  
**Priority:** P1  
**Status:** DRAFT — requires a populated live pair list from DRAFT-002 and a validated real monitoring feed.  
**Role sponsor:** Global Driver / Product Value Owner; FQO provides independent quality review  
**Dependencies:** RKB-SCREEN-001 (live positive candidates); RKB-LIVE-001 (Gemini Live draft outputs); RKB-DRAFT-002 (durable pair list); FIOO-015 (Live model/controller path accepted); real Main monitor/crawler source-acquisition path.  
**Output consumer:** RKB-VK-003 publication gate.  
**Target:** integrated Main kernel `154177798`; canonical pair list persisted by DRAFT-002.  
**Canonical repository:** `onedayonemasterpiece/rkb-comment`, default branch `main`.

## Owner-visible result

The owner inspects actual pairs generated from fresh originals gathered by the ordinary Main monitor/crawler across its expanding configured public-source set:

**original post → proposed supplemental comment**

This live accumulating POST→COMMENT-DRAFT list is the real operational corpus. It is not a fixed 30–50-post export or synthetic benchmark. The 30–50-post EXP-004/003 sample is a separate four-caller screening-calibration benchmark and does not define or cap the owner-review corpus.

The owner reviews pairs over successive normal monitoring cycles and supplies per-pair approve / revise / reject / abstain feedback. The team fixes demonstrated defects and returns revised pairs into the same list, preserving revisions and provenance. The process repeats until the owner explicitly accepts the real-pair quality and operational behavior.

## Review and debug dimensions

For each reviewed pair, check:
- exact original post identity, full text, permalink, community and source provenance;
- whether the post is genuinely commentable under the unchanged UR-025 rules;
- whether the retrieved RKB material is directly useful to this post and adds context not already present;
- factual accuracy, no unsupported statements, no fabricated dates/names/quotes;
- source/passage/page locator fidelity and whether every material draft claim can be traced to supplied RKB evidence;
- language, tone, readability, usefulness and non-redundancy;
- abstention on incomplete, contradictory, weak or non-useful evidence;
- correlation between exact post, candidate, Live interaction, CLI invocation and draft;
- duplicate suppression, revision tracking, stable pair identity and persistence across cycles;
- Live controller usage/cost, latency and item-local error behavior.

## Iterative workflow

1. Read the actual current pair list and its exact Main run/checkpoint/hash receipts.
2. Present pairs in source order with the full original post, draft and evidence together; do not choose only high-quality or convenient examples.
3. Capture owner dispositions on the exact pair identity and revision.
4. For rejected/revised pairs, classify the demonstrated defect and patch only the responsible prompt, code, provenance, correlation or persistence behavior. Register a separate task only when the fix has a genuinely distinct implementation boundary.
5. Re-run the distinguishing case on fresh natural monitored posts and preserve the before/after pair, exact inputs, evidence and result receipts.
6. Continue across several real monitoring iterations until the owner explicitly accepts the quality and operational stability.

No artificial post, fixture-only pass, or fixed sample count can substitute for owner review of actual pairs. Calibration metrics from EXP-002 support the screening-quality decision but do not replace draft-specific review.

## Owner acceptance gate

Closure requires a recorded owner decision that:
- the inspected pairs are useful, accurate, grounded and complementary;
- abstention behavior is appropriate when RKB evidence is not useful or is incomplete;
- remaining defects have either been fixed and rechecked or explicitly accepted as known limitations;
- the pair list remains correct/idempotent across successive monitor cycles;
- the owner approves transition from demonstration mode to the separate VK-003 publication phase.

Until this gate is recorded, VK comment writes remain zero. DRAFT-003 itself never posts comments.

## Acceptance

- Real source-derived pairs are inspected, not synthetic replacements.
- Owner dispositions are tied to exact pair IDs/revisions.
- Demonstrated defects have before/after evidence and focused verification.
- Several successive real monitoring iterations show stable grounded drafts, honest abstentions and no duplicate pair records.
- The owner explicitly approves the transition to VK-003, or records that more iterations are required.
- No VK comment writes, DB/Dataset writes or raw secret exposure occurred in this task.

## Closure

DONE only after the owner has explicitly accepted the real monitored POST→COMMENT-DRAFT corpus for publication. Until then VK-003 remains gated and no publish operation is authorized.
