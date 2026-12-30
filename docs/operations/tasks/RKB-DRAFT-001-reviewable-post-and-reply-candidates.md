# RKB-DRAFT-001 — Evidence-backed comment and reply drafts for owner review

**Task ID:** RKB-DRAFT-001  
**Problem Key:** comment.reviewable-evidence-backed-candidate  
**Normalized problem:** The product needs a reviewable shortlist that shows the exact original post (text and permalink) beside an evidence-backed proposed comment, and a distinct reply candidate attached to a specific existing comment.  
**Task type:** INVESTIGATION  
**Priority:** P1  
**Status:** DISPATCHED — original Launcher attempt is `needs_review`; delivery/execution UNKNOWN; chat_id is null; reconcile this exact attempt before any restart; no further submission is permitted. 
**Role sponsor:** Global Driver (product-value and end-to-end integration accountability)  
**Parent:** RKB-PIPE-001  
**Related tasks:** RKB-VK-001, RKB-PG-001, RKB-EXP-001 (FQO/measurement), RKB-FIOO-001, RKB-LIVE-001  
**Canonical repository:** onedayonemasterpiece/rkb-comment, default branch main

## Owner-requested result

Define the candidate output that lets the owner read the original post text and link and immediately judge the proposed comment. For a reply, show the exact existing comment being answered, its identity and its relationship to the original post, together with the proposed reply. This phase produces drafts only; it must not publish or send anything to VK.

## One primary question

What is the smallest source-backed candidate record and review presentation that unambiguously identifies the post/comment target, explains why the suggested text is useful, exposes its exact RKB evidence, and lets the owner approve, revise or abstain without risking accidental publication?

## Person-level outcome, concrete gap and root

- **Who notices/how often:** the owner when opening every shortlisted candidate for review.
- **Concrete gap:** a model's generated text alone is not actionable or auditable without the exact post text/permalink, RKB source passages and (for a reply) the exact existing comment being addressed.
- **Root component:** missing reviewable output contract and post/comment provenance linkage; not a need for a VK write operation.

## Existing evidence to reuse

- docs/research/corpus-schema.md already includes the exact permalink, original text, VK native identifiers, source receipt, claims, RKB sources, strategy, draft_comment, abstain_reason and review_status.
- UR-009 requires an explicit owner command before publication. UR-016 and UR-017 clarify that this current phase creates candidates only and scans comments only after the post passes screening.
- Existing RKB search/CLI and Dataset-backed PG acceptance are already present; do not create a second retrieval engine or duplicate a result schema without identifying a concrete missing field.

## Required investigation

1. Inspect the current corpus schema, candidate/outbox/report outputs and acceptance docs. Map existing fields to the owner-facing review need before adding anything.
2. Specify a post-level draft record with at least:
   - stable candidate ID and current candidate/review status;
   - exact permalink, native VK owner/post IDs, community and post date;
   - complete original post text (not a snippet), and clearly marked attachment descriptions/references where applicable;
   - post-level screening decisions/reasons and selected inference mode(s);
   - proposed comment text, response strategy and a concise explanation of its value;
   - exact RKB document/book/source/passage IDs, printed page/locators, relevant excerpt and provenance;
   - uncertainties, disputed claims, abstain reason and evidence incompleteness.
3. Specify a separate reply-level draft attached to:
   - the exact parent post identity/permalink;
   - exact target comment ID and its full captured text;
   - parent/thread relationship and any relevant existing reply context;
   - proposed reply text and RKB support/provenance;
   - an explicit reason why this reply adds something not already said by the post or thread.
4. Design a review presentation that keeps the original text, source link and proposed wording adjacent and readable; distinguish post drafts from comment-reply drafts. State exactly which fields a reviewer must see without opening logs.
5. Reuse the current schema where possible. If it lacks a material field, state the observed failure that field prevents and propose the smallest extension; do not invent review statuses, queues, flags or database tables.
6. Define quality checks: factual support for every substantive statement, no citation without source evidence, no overstated certainty, strategy diversity, useful non-duplicative contribution, correct language/tone, and abstention where evidence is weak.
7. Decide how to represent draft generation from standard Gemini/Gemma/OpenCode versus the optional Gemini Live drafting experiment; keep this independent of the three-required-path text-screening decision.
8. Define read-only export/preview acceptance: each candidate must be independently traceable to original post and exact RKB provenance, and no path from viewing a candidate can call a VK write method.

## Hypotheses, counterargument and cheapest test

- **Hypothesis:** the existing corpus schema is close to sufficient; a disciplined review view and exact comment target link may deliver the main value without a new persisted workflow.
- **Strongest counterargument:** existing output artifacts may not retain full original post text, thread parent identity or all RKB provenance needed for a reliable review; a compact schema extension may be justified.
- **Cheapest discriminator:** map the existing schema and one representative captured post plus one nested comment fixture to the required review fields. Identify exact missing fields before proposing changes.

## Deliverables

- A field-level post-draft and reply-draft contract mapped to existing corpus-schema.
- A review-screen/list or deterministic export mock specification, with a concrete example containing original post text, permalink and proposed text.
- A source/provenance and uncertainty display contract.
- A no-publication/no-VK-write safety boundary for the entire current review path.
- A bounded read-only acceptance test and implementation deltas/tests to hand to RKB-PIPE-001. Do not register development tasks before the end-to-end architecture is synthesized.

## Explicit non-goals and safety

- No VK comments/replies/posts and no publish operation of any kind.
- No real provider inference or cost during this investigation.
- No changes to the existing publication route, write scopes, tokens or ACL.
- No new queue, scheduler, review state machine or duplicate corpus schema without an observed need.
- Do not infer owner approval from a generated draft, a high score or a review list entry.

## Closure criteria

DONE only when the exact record and presentation contracts are specified, existing-field reuse/gaps are evidenced, post and reply targets are unambiguous, RKB evidence is auditable, and a test proves the candidate export contains original text/permalink/proposed text while invoking zero VK write operations. Any justified implementation task must be registered separately on main.

## Devserver simplicity

The user-visible failure is an incomplete or unverifiable draft that cannot be reviewed as a real proposed comment. Reuse the existing corpus/outbox and add nothing whose failure is not demonstrated. Later development must read:
https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md


## Launcher dispatch record — 2026-12-29

- request_id: rkb-draft001-reviewable-comment-candidates-mayak-20261229-2330-01
- job_id: f0a837b6-8a93-4898-bc78-938c54481373
- device: desktop / Маяк
- scheduled_at (Europe/Tallinn): 2026-12-29T23:30:00+02:00
- scheduled_at (UTC): 2026-12-29T21:30:00Z
- delivery at dispatch: QUEUED
- model_status: not_started
- chat_id / chat_url: not yet assigned; do not infer delivery or model start
- task-specific Slack claim: pending; remain DISPATCHED until model start and exact claim are observed
- Idempotency: never repeat this request with a new request_id; reconcile this exact job only


## Launcher reconciliation — 2026-12-30 — attempt-level delivery needs review

Exact original job `f0a837b6-8a93-4898-bc78-938c54481373` now returns delivery `needs_review`, execution `unknown`, chat_id `null`, with message “Browser delivery claim expired; no further submission permitted.” The browser diagnostic showed an empty composer and no user/assistant messages; that does not prove non-delivery. Do not resend, continue or create a new job blindly. Reconcile this exact attempt before restarting the candidate-design investigation. The canonical registry preserves the original request/job IDs and needs_review state.


## Reverse-planned implementation successor — 2026-12-30

DRAFT-002 is registered as conditional DRAFT. It depends on this packet's post/reply field and review contract, SCREEN-001 and VK-002's exact reply-target identity. It must create real post-level and reply-level drafts with latest-Dataset evidence, run changed Notebooks in Main 154177798 and PG Lab 155273942 as applicable, debug generation/persistence in Kaggle and independently read back both records. No VK publication.
