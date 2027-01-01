## CURRENT OWNER CLARIFICATION — 2027-01-01 — draft from the selected per-post inference

LIVE-001 remains the supplemental comment-generation stage, but the production provider is selected once per post by RKB-INFER-001. The selected runner's same logical post execution produces the screening decision and, when positive RKB evidence supports a useful supplement, the optional comment draft. Do not make a second independent model call to a different provider solely for drafting, and do not run all four in production. Gemini Live is the preferred multi-step research-capable fallback after OpenCode; when selected, one persistent interaction may issue multiple RKB CLI tool calls before writing its draft. The other accepted callers use their own supported tool/function contract and the same output/evidence schema.

The pair must record which provider/model actually prepared it. If the selected runner returns review, abstention, unsupported evidence or no useful addition, no draft is emitted. Provider fallback semantics belong to RKB-INFER-001; this task must not implement a second router or bypass the shared controller.

---
## CURRENT OWNER DIRECTIVE — 2027-01-01 — supplemental draft from the one selected inference backend

## CURRENT OWNER OPERATING CLARIFICATION — draft during commissioning, then autonomous publish

LIVE-001 is the generation stage of the autonomous historical-comment conveyor. It emits a grounded draft to DRAFT-002 during commissioning so the owner can evaluate the machine over several real iterations. Once DRAFT-003 records one pipeline-level acceptance and VK-003 is enabled, this same generated result is passed automatically to VK-003 for guarded publication. No one approves each comment after go-live. LIVE-001 itself never writes to VK; publication remains VK-003's responsibility.



This directive supersedes the older SUPERSEDED / optional-research / out-of-scope text below. RKB-LIVE-001 is restored as a required product implementation task.

# RKB-LIVE-001 — Generate grounded supplemental-comment drafts through the selected inference backend

**Task ID:** RKB-LIVE-001  
**Problem Key:** inference.selected-runner.comment-draft-generation  
**Task type:** NOTEBOOK_CODE / P1  
**Priority:** P1  
**Status:** DRAFT — requires RKB-INFER-001's single-backend route, SCREEN-001's positive records, and independently qualified production caller paths. When the selected backend is Live, FIOO-015/FIOO-018 Live acceptance is also required.  
**Role sponsor:** Global Driver / Product Value Owner; FIOO owns the Live inference implementation contract  
**Dependencies:** RKB-INFER-001; RKB-SCREEN-001; MAIN-009 shared Dataset/PostgreSQL/CLI; accepted selected caller route(s). If the selected backend is Gemini Live, also require FIOO-015 and FIOO-018.  
**Output consumer:** RKB-DRAFT-002.  
**Canonical repository:** `onedayonemasterpiece/rkb-comment`, default branch `main`.

## Owner-visible result

For each original post selected by RKB-INFER-001, the selected inference runner produces one concise, factual supplemental comment draft only when its positive screening result and actual RKB evidence contain useful information that can supplement the post. The output is not a generic summary and must add grounded context the original post does not already state. The same selected backend handles this post's screening and draft; do not launch a second model provider for drafting.

The draft is linked to the exact original native VK post identity and full original text, and to the exact RKB passages/source/page locators used. The result is handed to DRAFT-002 as one POST→COMMENT-DRAFT pair. The accumulating list of pairs created from fresh posts in the normal monitor/crawler feed is the real operational corpus for the owner's inspection. It is not a fixed 30–50-post batch and is not limited to one hardcoded public community.

For a positive candidate where the retrieved RKB material does not add a relevant fact, the material is incomplete/disputed, or source attribution cannot be proven, return explicit abstention; do not generate filler or invent a draft. Negative, uncertain, unavailable, duplicate and unsupported posts never receive a publishable draft.

## Model/session and retrieval contract

- Use the provider/model selected for this post by RKB-INFER-001. When that provider is Gemini Live 1, use Live Interactions API v1beta over one persistent WebSocket interaction with the discrete text-input path and the FIOO-015/FIOO-018 shared-controller/session integration.
- Provide the original post's unmodified text and metadata together with the actual RKB evidence produced by screening. When further retrieval is materially needed, use the native Live `rkb_search` function call against the one shared provider-neutral RKB CLI in the same Main process/context.
- Every CLI request retains the exact three-field JSONL contract `query`, `source_ids`, `invocation_id`; the generated invocation UUID is distinct from the Live `call_id`. Correlate the returned result and accept citations only when the exact source_id/passage_id/locator tuple appears in that invocation's result.
- Preserve the selected provider/model ID, controller reservation/call/finalize/usage receipts, invocation UUIDs and the exact candidate identity; additionally preserve Live session/interaction/tool-call IDs when Gemini Live is selected.
- Do not use microphone PCM, store/play audio, create a second provider client/controller/CLI, bypass the existing controller, issue standalone provider probes or invent a provider fallback. Discard output audio if the API emits it, but account for actual billable usage.

## Draft quality and abstention

A generated comment must:
- be a relevant addition to the exact original post, not a paraphrase or duplicate of its text;
- make only claims supported by the actual passages supplied/returned for that post;
- preserve exact meaning and source uncertainty; avoid claiming exhaustive retrieval where the CLI reports incomplete/bounded results;
- be concise and suitable as a public VK comment, in the post's language unless the owner-directed product prompt says otherwise;
- include no fabricated quotation, date, source or page reference;
- abstain when evidence is weak, contradictory, incomplete for the intended claim, or not materially useful.

No reply generation or reply-opportunity selection is part of this task.

## Implementation and runtime boundary

Reuse the already accepted caller handlers and shared RKB CLI. If Live is the selected backend, use the FIOO-018 multi-tool single-interaction handler; do not create an alternate Live loop. Add only the narrow drafting prompt/output validation and the required Main-runtime wiring. Reuse existing candidate, triage-audit, SQLite/checkpoint/outbox and model-result persistence before introducing a new structure. DRAFT-002 owns the durable list/pair record; this task owns only the generation result and its exact evidence/provenance.

The production target is one integrated Main kernel `154177798` with the latest mounted Dataset PostgreSQL queried read-only. Any changed Notebook or supporting source must be pinned, tested, pushed through the official Kaggle route when runtime behavior changes, followed to terminal and independently read back from the same run.

**VK writes are zero in RKB-LIVE-001.** This task only generates a draft; no direct comment write, no publication attempt and no reply write. During commissioning the draft is shown to the owner through DRAFT-002. After one pipeline-level go-live acceptance, VK-003 consumes eligible LIVE-001 results automatically under its production guardrails; there is no per-pair approval.

## Acceptance

- A natural, fresh post from the expanding normal monitor/crawler source set passes SCREEN-001 and has actual useful RKB evidence.
- The selected backend returns one structured supplemental comment draft for the eligible post, with exact provider/model/invocation/controller receipts.
- If an additional RKB search is needed, the selected backend invokes the one shared CLI; returned evidence is correlated to that same caller turn. When Live is selected, multiple dependent calls must stay in the same Live interaction and preserve each call_id.
- One pair can be emitted for the exact stable native post identity; duplicate/reobserved posts do not produce duplicate drafts.
- Unsupported/no-value/incomplete cases abstain and retain their auditable reason without producing a draft.
- The result is independently read back in the same Main run and can be consumed by DRAFT-002.
- VK writes = 0; DB/Dataset writes = 0; raw secrets exposed = 0.

## Closure

DONE only when real Main/Kaggle evidence proves the Live draft output and same-run readback for natural monitored posts, with exact source provenance, controller accounting, abstention and idempotency. A mock pass, a fixture, an unmerged PR or a Live screening result alone is not acceptance.

## Historical evidence — previous optional evaluation and delivery attempt

The original task was an optional Live-vs-standard text-draft evaluation. Its old Launcher request/job remains attempt history only: request `rkb-live001-gemini-live-draft-eval-mayak-20261230-0000-01`, job `bbd7b7ac-16d4-4d6c-b55c-caf04384a898`, delivery `needs_review/unknown`. Do not replay or continue this expired/unknown attempt. The current task is the owner-restored product requirement above, not a retry of that evaluation.
