# RKB-FIOO-001 — Connect Gemini and Gemma through the existing shared controller to the RKB CLI

**Task ID:** `RKB-FIOO-001`  
**Problem Key:** `inference.gemini-gemma-shared-controller-rkb-tool`  
**Task type:** `INVESTIGATION`  
**Priority:** P0 (required multi-provider path to the same RKB knowledge search)  
**Status:** DISPATCHED — bounded one-shot investigation; no code implementation is authorized by this packet alone  
**Role sponsor:** FIOO (rotating inference result owner)  
**Canonical task source:** `onedayonemasterpiece/rkb-comment`, default branch `main`.

## Owner intent and current correction

The owner previously requested Gemini and Gemma access in addition to OpenCode. That requirement was not withdrawn. The owner now confirms:
- Six provider keys already exist in the shared `.env`.
- All six can be issued/used through the existing shared rate-limit/controller path.
- The common controller is responsible for limits/accounting; do not invent a separate local limiter, controller or key-rotation scheme.
- Do not ask the owner for new keys or report credentials missing.
- Never reveal key values in messages, GitHub, source, notebooks, logs, receipts or outputs. Inventory provider/key aliases only; actual credential material must flow opaquely through the existing controller/secure secret mechanism.

The required architecture is provider-neutral:

```
OpenCode ─┐
Gemini ───┼──> shared RKB CLI ───> PostgreSQL data downloaded from latest Kaggle Dataset
Gemma ────┘                               │
       <──── real passages, passage/source IDs, book/page locators and provenance
```

The models initiate their own tool/function calls. Results return to the same requesting model turn. OpenCode is a supported option and comparison baseline, not the only provider. The CLI/database task is separately scoped by RKB-PG-001; this investigation must reuse that single CLI, not build another retrieval engine.

## Historical source trail

The former Slack root `1798199123.337329` has 2,018 messages and is now an archive. The current compact coordination root is https://mira-projects.slack.com/archives/C0C8RT9JB2P/p1798468236395289.

Curated older references:
- Owner created a temporary RKB Retrieval Model Lab result-owner workstream and listed Gemini Flash-Lite, Gemma 4 26B A4B IT, OpenCode baseline and optional Gemini Live: https://mira-projects.slack.com/archives/C0C8RT9JB2P/p1798366422419039?thread_ts=1798199123.337329
- Exact historical model/API candidates and function-calling distinction: https://mira-projects.slack.com/archives/C0C8RT9JB2P/p1798366730395379?thread_ts=1798199123.337329
- Correction distinguishing Gemini Developer API Free Tier from Google Cloud MaaS/PayGo routes: https://mira-projects.slack.com/archives/C0C8RT9JB2P/p1798366861555839?thread_ts=1798199123.337329
- A historical pre-correction note said Google credentials were missing: https://mira-projects.slack.com/archives/C0C8RT9JB2P/p1798400652107519?thread_ts=1798199123.337329. This is superseded by the owner's 2026-12-28 confirmation that six keys exist and can be issued through the common controller. Do not repeat its old "missing credential" conclusion.

The earlier lab charter existed on a feature branch, not as the current main task index. Do not use that feature-branch copy as canonical. Bring forward useful route/model distinctions, but the latest owner contract and existing controller take precedence over the charter's old access blockers.

## One primary question

What is the smallest supported configuration/adapter path that lets the six existing .env-backed provider keys be issued by the current shared controller and lets Gemini/Gemma initiate function/tool calls to the same RKB CLI, receive actual passages/source IDs, and return them in their own model turn?

## Bounded investigation

1. Read the current Slack root, task index, this packet and first Handoff CURRENT OVERRIDE. Do not reread the 2,018-message historical root wholesale.
2. Locate the existing shared controller and its actual Google/Gemini provider bindings, key aliases, limits and accounting path. Inventory aliases/provider mappings without emitting values or secret-derived strings. The owner says six keys exist; verify the safe metadata and explain any mapping gaps without asking for new credentials.
3. Identify the existing secure issuance path from .env-backed credentials into the runtime. Reuse it. Do not copy raw values into Kaggle metadata, notebooks, source, logs, artifacts or Slack. Do not bypass the controller or add a new rate limiter.
4. Verify the currently configured Gemini and Gemma API routes and model IDs, with function-calling support. Historical candidate names include `gemini-3.5-flash-lite` and Gemma 4 26B A4B IT, but validate actual configured routes rather than assuming old availability. Keep AI Studio Developer API and Google Cloud MaaS/PayGo distinct; use only routes permitted by the shared controller's active policy and limits. Gemini Live is optional audio/transcription and outside required text acceptance.
5. Inspect current OpenCode adapter and shared RKB CLI contract. Propose the smallest adapter integration for each Google provider using the same CLI interface; do not write an alternative retriever.
6. Coordinate with RKB-PG-001's Dataset/CLI owner. Once the CLI has real Dataset-backed retrieval, run model-originated function/tool calls from each connected Google provider and capture actual returned book/document ID, passage ID, source ID, page/locator, excerpt and provenance in the same model turn.
7. Compare actual provider/tool success, source-grounding, quotas/controller accounting, usage/cost and error/fallback behavior. Separate verified support from unsupported/unavailable paths. Do not claim success from a key existing, model catalogue entry, mock, provider COMPLETE or direct SQL outside the CLI.

## Non-goals and safety

- No new controller, gateway, key-rotation mechanism, limiter, queue, registry, lease, service or retry layer.
- No direct provider calls that bypass the existing controller.
- No secret values in any output or repository artifact.
- No paid route unless the existing controller's active policy explicitly authorizes it; do not weaken limits or switch product routes to avoid them.
- No database writes; use the shared CLI read-only against the latest downloaded Dataset.
- No VK writes/comments/posts/replies; no provider call to a Live audio route for text-search acceptance.
- No changes to unrelated credentials, ACLs or production services.

## Distinguishing evidence and closure

The investigation is DONE when it provides:
1. A safe alias-only inventory/mapping of the six .env-backed keys to existing provider/controller scopes (or an exact evidence-backed explanation for any unmapped key).
2. The exact existing controller issuance/API route and current per-provider limit/accounting behavior.
3. A route matrix for Gemini and Gemma identifying configured model IDs, function-calling support and active policy eligibility.
4. The minimal adapter changes needed to call the same RKB CLI, with linked child implementation packets registered in canonical `main` when needed.
5. An acceptance test specification for actual model-originated calls that requires returned passages and source IDs from the downloaded Dataset.
6. Any actual provider calls are made only through the controller and produce auditable same-turn receipts; no raw credential material is part of evidence.

A report that merely says "credentials unavailable" is not closure: first reconcile the owner's six-key statement against the existing controller safely. If controller or provider evidence proves a real external blocker, state exact resource/route/limit and next action, then close the investigation with the appropriate child task(s) registered.

## Required continuity

Post `[TASK CLAIM RKB-FIOO-001]` in the active Slack thread before starting substantive work. Use a persistent-goal window or a one-shot investigation executor; record exact job/chat IDs if one-shot. Update this packet and `IMPLEMENTATION_TASKS.md` only on real lifecycle transitions. Read and obey Devserver simplicity before any code changes.

## Dispatch record

- `request_id`: `f17a9d2c-8e61-4d70-9b57-3a4cb6d8e2f1`
- `job_id`: `45e8ba40-ae71-4248-9945-df21b6fa3f88`
- Created: `2026-12-28T14:37:24.563Z`
- Launcher delivery at latest reconciliation: `QUEUED`; `model_status=not_started`; `chat_id=null`; `chat_url=null`.
- Reconcile this exact job only. Do not retry while delivery remains uncertain/queued.
