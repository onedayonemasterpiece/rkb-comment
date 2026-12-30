## CURRENT OWNER SCOPE OVERRIDE — 2026-12-30 — optional comment drafting is out of scope

**Current disposition: SUPERSEDED.** Gemini Live comment-draft generation is a comment-authoring workflow and is outside the product scope. Gemini Live may remain optional research only for post screening where separately authorized; this packet must not be used to add comment-writing to the candidate-registry product. Preserve this packet and Launcher attempt history; do not dispatch or retry.

# RKB-LIVE-001 — Evaluate Gemini Live as an optional comment-drafting path

**Task ID:** RKB-LIVE-001  
**Problem Key:** inference.gemini-live.comment-draft-generation  
**Normalized problem:** It is unknown whether a Gemini Live session produces better or more useful reviewable comment drafts than standard text generation once the RKB passages are already available.  
**Task type:** INVESTIGATION  
**Priority:** P2  
**Status:** SUPERSEDED — Gemini Live comment drafting is outside product scope; preserve the historical delivery attempt and do not retry.
**Role sponsor:** Global Driver (product choice); FIOO is a read-only technical collaborator for existing Live/controller behavior  
**Parent:** RKB-DRAFT-001 / RKB-PIPE-001  
**Related task:** RKB-FIOO-006 (post-screening Live route; separate active packet and executor—do not duplicate or edit it)  
**Canonical repository:** onedayonemasterpiece/rkb-comment, default branch main

## Separate owner request

Investigate Gemini Live as an **optional second use**: generate the text of a proposed public comment or reply after the system already has the original post/comment and relevant RKB passages. This is separate from RKB-FIOO-006, which evaluates Gemini Live for deciding whether a post has a commentable subject and making native RKB CLI calls during screening.

The outcome remains a text draft for owner review. No audio is played or stored, and no VK comment is published.

## One primary question

Does a supported, controller-authorized Gemini Live route produce a materially better or faster Russian text draft than standard Gemini GenerateContent when given the same exact post/comment context and the same retrieved RKB passages, at an acceptable total cost and with reliable structured text extraction?

## Person-level outcome, concrete gap and root

- **Who notices/how often:** the owner reviewing each proposed comment/reply for shortlisted posts.
- **Concrete gap:** the product owner asked to consider Live for drafting, but its output modality, transcript billing, quality advantage and controller eligibility are unverified for this non-voice text task.
- **Root component:** mismatch risk between a real-time audio-oriented Live session and a text-only drafting workflow, not a missing microphone or a missing text-generation model.

## Current API evidence to validate, not assume

Google's current Live API documentation describes text input and native function calling, but Live response modalities and model IDs vary by API surface/version. Current docs describe audio output and optional text transcription; a December 2026 Google team response in the developer forum says that for Live models where TEXT response modality is rejected, the transcript is a side channel and billing may include both generated audio and transcription text. Google suggests a standard streaming text model when the intended workload is strictly text-in/text-out.

Sources to re-check in the investigation:
- https://docs.cloud.google.com/gemini/platform/models/live-api
- https://docs.cloud.google.com/gemini/platform/models/live-api/configure-gemini-capabilities
- https://discuss.ai.google.dev/t/title-gemini-3-8-live-gemini-4-live-docs-say-output-text-and-audio-but-the-live-api-rejects-text-is-a-text-only-response-possible/212432

Do not infer that a particular Live model or cloud route is enabled for the project's existing Google controller. Distinguish Google AI Studio Developer API from Google Cloud MaaS/Vertex paths and verify the current controller alias/model/cost policy without reading secret values.

## Required investigation

1. Reconcile RKB-FIOO-006's exact current API/model/SDK and session findings by reading its packet/result; do not edit or duplicate its session/post-screening implementation.
2. Establish the current supported model IDs and API surfaces for Live, the required response modality, text-transcription behavior, native function call/response events, session limits and close semantics.
3. Determine whether the Live output can be extracted as a reliable plain-text draft without storing/playing audio; distinguish text transcription from a true TEXT response modality.
4. Calculate the complete marginal cost of a Live draft if audio and text-transcription output are both billed. Compare that with standard Gemini GenerateContent / streaming text using identical inputs.
5. Trace the existing shared Google controller/model registry and confirm whether the candidate Live route is eligible/accounted for there. If this is not provable, keep it UNKNOWN and specify the controller owner's smallest safe read-only evidence request; no reservation call as a read probe.
6. Design a paired comparison on identical post/comment + RKB passage inputs. Measure factual correctness, citation fidelity, unsupported assertions, originality/non-duplication, Russian style, schema validity, latency, full billed usage and owner preference.
7. Evaluate whether Live adds any actual product value over standard text generation for this one-shot draft task. A negative decision is valid and may be preferable if Live only adds audio cost/complexity without better drafts.
8. If an implementation experiment is justified, define a later mock-first test with the SDK/session boundary mocked and the common RKB evidence fixture held fixed. Pass the proposed implementation delta and acceptance test to RKB-PIPE-001; do not register development tasks here. Any real provider smoke is a separately authorized stage after controller eligibility is proven.

## Hypotheses, counterargument and cheapest test

- **Hypothesis:** Live may produce a more conversational or context-sensitive draft, but audio output plus transcription may make it unnecessarily expensive for a text-only result.
- **Strongest counterargument:** Live session context/tool follow-up may improve drafts enough to justify the extra cost or support a useful voice review path later.
- **Cheapest discriminator:** compare official modality/pricing behavior first, then run a paired same-input mock design; request an actual live smoke only if the existing controller has a redacted, approved model/cost route and the sponsor authorizes it.

## Deliverables

- A model/API/SDK/options comparison that is current and sourced.
- A plain-text-vs-audio-transcription capability and billing assessment.
- A controller eligibility/accounting assessment with explicit UNKNOWNs.
- A paired quality/cost/latency test plan against standard GenerateContent.
- A GO / NO-GO / OPTIONAL decision for Live comment drafting, with evidence and the smallest justified follow-up tasks.

## Explicit non-goals and safety

- Do not change or take over RKB-FIOO-006 or the shared FIOO-002/004 source/PR scopes.
- No live provider call, spend, secret read, direct-key use, quota reservation probe or controller mutation.
- No new controller, limiter, audio gateway, MCP/HTTP wrapper, CLI fork, fake microphone stream or persistent session service.
- No audio recording/playback, VK write, comment publication, Notebook/Dataset/DB mutation or deployment.

## Closure criteria

DONE only when the Live-vs-standard text comparison is evidence-backed, total cost and output modality are explicit, controller eligibility is either proven or precisely UNKNOWN, and a defensible decision is made about whether to retain Live as a drafting option. A model catalogue entry or an API capability page alone is not acceptance.

## Devserver simplicity

The owner-relevant failure would be adding a more expensive audio session without a drafting-quality benefit. Keep this study read-only. Any later code task must state the concrete measured value, use one distinguishing test and obey:
https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md


## Launcher dispatch record — 2026-12-29

- request_id: rkb-live001-gemini-live-draft-eval-mayak-20261230-0000-01
- job_id: bbd7b7ac-16d4-4d6c-b55c-caf04384a898
- device: desktop / Маяк
- scheduled_at (Europe/Tallinn): 2026-12-30T00:00:00+02:00
- scheduled_at (UTC): 2026-12-29T22:00:00Z
- delivery at dispatch: QUEUED
- model_status: not_started
- chat_id / chat_url: not yet assigned; do not infer delivery or model start
- task-specific Slack claim: pending; remain DISPATCHED until model start and exact claim are observed
- Idempotency: never repeat this request with a new request_id; reconcile this exact job only


## Launcher reconciliation — 2026-12-30 — optional P2 attempt needs review

Exact original job `bbd7b7ac-16d4-4d6c-b55c-caf04384a898` now returns delivery `needs_review`, execution `unknown`, chat_id `null`, with message “Browser delivery claim expired; no further submission permitted.” This optional experiment is not a core product dependency. Do not resend, continue or create a new job blindly; reconcile this exact attempt only if/when the owner chooses to pursue optional Live drafting.
