## CURRENT OWNER SCOPE OVERRIDE — 2026-12-30 — historical draft/review investigation superseded

**Current disposition: SUPERSEDED.** The product requirement is a positive, evidence-backed post-candidate registry, not generated post/reply drafts or an owner-review interface. Reuse the historical findings about existing post native IDs, permalink and full-text fields in RKB-SCREEN-001. The later ChatGPT process that may read the registry and attempt to write comments is outside scope. No further work, retry or implementation is required under this task; retain all evidence and historical attempt IDs below.

# RKB-DRAFT-001 — Evidence-backed comment and reply drafts for owner review

**Task ID:** RKB-DRAFT-001  
**Problem Key:** comment.reviewable-evidence-backed-candidate  
**Normalized problem:** The product needs a reviewable shortlist that shows the exact original post (text and permalink) beside an evidence-backed proposed comment, and a distinct reply candidate attached to a specific existing comment.  
**Task type:** INVESTIGATION  
**Priority:** P1  
**Historical status at last investigation:** BLOCKED. **Current disposition:** SUPERSEDED by the positive candidate-registry scope correction above.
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


## Investigation result — 2026-12-30 — artifact-backed post/reply contract

**Current disposition:** BLOCKED only at the missing real target post/comment fixture required to exercise the read-only export and zero-write acceptance test. This is not a request for a new Launcher attempt. Existing attempts and their IDs remain in the reconciliation history above.

### Exact Main artifact evidence

Read-only official DevCoveer CLI:
- Project/cwd: `rkb-comment` / `/home/dev/projects/rkb-comment`; authenticated profile `zigomaro`.
- Command: `kernels output zigomaro/rkb-vk-comments-monitor/37 --file-pattern '^(preview-outbox|triage-audit)\\.json$' --path .rkb-draft001-readback`; exit 0.
- Inner run: `rkb-vk-monitor-20261227T163630Z`; embedded source commit `79f4010ca709f190078fbb9fc2dd221c2682c672`.
- `preview-outbox.json`: 24,285 bytes; SHA-256 `3a99fc7efaa581c816fced3a78341050ca2db75579f0a5a639dda33d16f9a7ce`.
- `triage-audit.json`: 148,403 bytes; SHA-256 `59384b8253313609aa3dc57d4bff107442d19c0416e3140febd39a7591af6dcd`.
- Run log: 4,564 bytes; SHA-256 `cc61d75b34bd89072af401ccc4ac1bebd797b07228aa6ae354e42677c268f11f`; states candidate_count=4 and “No VK comments or posts were sent.”

The exact outbox contains four **post shortlist** records. Each has `candidate_id`, native `owner_id/post_id`, `permalink`, full `original_text`, attachments, `published_at`, `source_title/source_type`, and nested OpenCode decision/reason/model/query data. All four have `comments: 0`; complete searches of the outbox and audit found no target handle `eto_koenig` or title «Это Кёниг». Their nested `rkb_screening` is unavailable with reason `local_rkb_reader_not_bound`.

Complete content searches over both JSON outputs (172,688 bytes) found no `draft_comment`, `draft_reply`, `comment_id`, `reply_to_comment`, `parents_stack`, `rkb_sources`, `source_receipt`, `captured_at`, or `source_method`. Thus the current emitted output is neither a post draft nor a reply candidate and carries no RKB passage/source/page proof. Do not label these four candidates owner-reviewable or synthesize missing drafts.

### Field mapping and minimum contract

**Post-level:** retain the existing `candidates` shape and reuse the post corpus fields already defined in `docs/research/corpus-schema.md`: `permalink`, `vk_owner_id/vk_post_id`, `published_at/captured_at`, `source_method/source_receipt`, `community`, `text_original`, `attachments`, `strategy`, `draft_comment`, `rkb_queries/rkb_sources` (citation, author, year, printed page, passage ID and exact support), `abstain_reason`, and `review_status`. The current outbox already supplies the native post key, link, full text and attachment references, but it does not populate the schema's capture receipt, draft text or RKB source fields. No additional post-level field or post review state is justified by this evidence; populate the existing contract.

**Reply-level:** the existing post corpus schema and Main outputs have no comment identity, full comment text, reply-parent chain or reply draft. UR-017 and the exact observed absence justify one distinct `reply_candidates` collection in the review/export artifact while leaving the existing post `candidates` collection unchanged. It is a projection, not a new database table, queue or state machine. Minimum fields:
- deterministic candidate identity derived from `(vk_owner_id, vk_post_id, comment_id)`, plus a link to the parent post `candidate_id`;
- exact parent post identity, permalink and full original text for review context;
- exact target `comment_id`, full `text_original`, `reply_to_comment` and `parents_stack` (never infer the target from `reply_to_user`);
- the existing `source_method/source_receipt` semantics and original page parameters/completeness needed to know which thread was actually read;
- `draft_reply`, strategy/value rationale, `rkb_queries/rkb_sources`, uncertainty and `abstain_reason`;
- reuse the existing `review_status` vocabulary; do not add a reply-only state machine or treat “owner approved” as permission to publish (UR-009 still requires a separate explicit owner command).

**Review presentation:** show post drafts and reply drafts as distinct items. A post item places exact full post text/permalink/native IDs beside proposed comment and its actual RKB excerpt, source/passage ID, printed page/locator and provenance. A reply item additionally places the exact target comment ID/full text and parent/thread chain beside the proposed reply and the evidence supporting that reply. Show uncertainty and abstention plainly. The current review path has no publish operation.

### Hypothesis, counterargument and discriminator

- **Supported hypothesis:** post-level identity/text is already present in the Main preview record; the persisted post corpus schema already defines draft and RKB-evidence fields, so no additional post fields are needed.
- **Observed gap:** those draft/evidence fields are not emitted in the inspected Main outputs, and there is no comment-level shape at all.
- **Strongest counterargument:** this is one historical Main v37 run, its four posts are from other communities, and it does not prove what a future integrated runtime will emit. The absence claim is limited to these exact output bytes and the canonical schema.
- **Cheapest next test:** when VK-001 supplies one real target `verified_post` plus a nested-comment read receipt with exact IDs/text/parent chain and pagination completeness, exercise the read-only exporter with real RKB source evidence; assert exact post permalink/full text/proposed text, exact reply comment linkage and source/page/provenance, and zero VK writer calls. Do not invent a fixture, comment, citation or proposal.

No source or Notebook code was changed. No Kaggle push/run, provider generation, VK read/write, DB/Dataset write, PR, merge or deployment occurred in this investigation.