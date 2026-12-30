## CURRENT OWNER CORRECTION — 2026-12-30 — three required text paths; Gemini Live optional

The mandatory calibration paths are OpenCode native tool, standard Gemini GenerateContent and hosted Gemma GenerateContent. Compare these three on the same verified consecutive 30–50-post gold corpus. Gemini Live is optional research only and is outside this P1 task's mandatory completion/selection decision; if included, report it as a separate exploratory arm. This correction supersedes older four-mode wording below. The ≤50 actual model-generation request ceiling and all stricter existing controller policy remain unchanged. This investigation itself makes no live provider calls.

# RKB-EXP-001 — Three-required-path post-screening calibration on a common gold corpus

**Task ID:** RKB-EXP-001  
**Problem Key:** screening.four-mode-comparative-calibration  
**Normalized problem:** The project has three required text inference paths but no shared, denominator-backed experiment that compares their ability to identify useful commentable posts on the same verified corpus.  
**Task type:** INVESTIGATION  
**Priority:** P1  
**Status:** DISPATCHED — original Launcher attempt is `needs_review`; delivery/execution UNKNOWN; chat_id is null; reconcile this exact attempt before any restart; no further submission is permitted. 
**Role sponsor:** FQO (measurement/filter-quality accountability; no FQO role claim is implied)  
**Related tasks:** RKB-FIOO-001 through RKB-FIOO-006; RKB-PIPE-001  
**Canonical repository:** onedayonemasterpiece/rkb-comment, default branch main

## Owner-relevant result

Produce a reproducible comparative experiment plan that determines which post-screening inference mode(s) find genuinely useful historical/regional comment opportunities without losing valuable uncertain cases. During the initial calibration, compare all three required text paths on the same posts rather than giving each model a different sample. Gemini Live is optional and separately reported if explored.

The three required inference paths are:
1. OpenCode native tool calling the shared RKB CLI.
2. Standard Gemini GenerateContent function calling the same CLI.
3. Hosted Gemma GenerateContent function calling the same CLI.
4. Gemini Live native session/function calling, covered at the screening boundary by RKB-FIOO-006.

The owner's proposed initial ceiling is **up to 50 actual provider/model inference-generation requests per mode**. Count every billable or controller-accounted model generation: initial generation, retry, continuation and any additional model turn required after a tool/function response. Treat this as a temporary experiment design parameter, not a permanent production limit or an override of the shared controller's configured quotas, cost policy or request accounting. Any stricter real controller/provider cap wins. Also count logical post×mode screening invocations separately. RKB CLI/database calls are measured separately from model-generation requests. A multi-generation flow consumes more of the 50-request ceiling, so the number of distinct posts must be reduced as needed.

## One primary question

On a common, sequential, verified corpus of 30–50 original VK posts, how accurately and consistently do the three required text paths determine (a) whether the post has a substantive commentable subject and (b) whether RKB evidence can support a useful contribution?

## Person-level outcome, concrete gap and root

- **Who notices/how often:** the owner reviewing candidate post shortlists, for each post selected by the monitoring/filter pipeline.
- **Concrete gap:** mode coverage is being implemented, but no common labelled benchmark and no comparison of useful-candidate yield, false negatives, abstention, evidence support, latency or cost has been accepted.
- **Root component:** missing experiment design, gold labels and denominator-backed evaluation; not a reason to build a fifth inference route or change the search engine.

## Scope and method

1. Reuse the existing corpus contract in docs/research/corpus-schema.md. Only a verified original post with an exact permalink, native identity and captured original text counts. Search snippets, TeleMax entries and RKB-only records are not gold-corpus posts.
2. Use 30–50 consecutive verified posts from the target source, preserving chronological selection. Record source receipt, original text, date, attachments/context where available, and exact post identity.
3. Run the same eligible post through OpenCode, standard Gemini GenerateContent and hosted Gemma GenerateContent with the same semantic instructions, the same provider-neutral RKB CLI contract, the same evidence availability and the same output-decision schema. Treat Gemini Live as an optional separate arm only. Keep provider-specific transport differences explicit; do not silently give one mode extra context.
4. Design an adjudicated gold label set before comparing model outcomes. Define labels for commentability, whether an RKB-backed useful comment is supportable, uncertainty, and abstention. Specify how to handle disagreements, ambiguous posts, media-only posts and incomplete source evidence. Consider independent double-review for a stratified subset and record how adjudication resolves disagreements.
5. The initial evaluation ceiling is at most 50 actual model-generation requests per mode, including retries and additional generations after tool/function responses. Track logical post×mode screening invocations separately; prefer one logical invocation per post per mode, but lower the post count when a mode needs more than one generation. RKB CLI calls have their own count and do not consume the model-generation ceiling. Do not send live provider requests in this investigation.
6. Keep the three required text paths separate in the report. An unavailable route is UNKNOWN/unavailable, not a zero-quality model. Report any optional Gemini Live result separately; it does not affect the required comparison. Mock/contract pass is not live same-turn acceptance.
7. Preserve UR-025 exactly: decision=keep; history_relevance=strong; historical_anchor=strong; regional_relevance=explicit/implicit/comparison; commentability=high; media_unverified=false. This task must not change prefilters, thresholds, hard exclusions or the live filter behavior.

## Required measures

Design and define the denominator for each:
- attempted logical post×mode invocations and provider-generation attempts;
- native tool/function-call success, CLI correlation success and real evidence returned;
- response-schema/parse validity;
- precision, recall and false-negative rate for commentability and RKB-supportable usefulness;
- useful candidates per 50 posts and precision@K of the proposed shortlist;
- correct abstention and unsupported-assertion rates;
- result-incomplete/weak-evidence rate;
- latency and actual controller-accounted cost/usage where lawfully available;
- quality by meaningful strata (language, topic, post type/media, historical period, source ambiguity, and community where sample size permits).

Do not select a winning mode based only on response speed, successful HTTP status, model self-confidence or raw candidate volume. Specify a decision rule with uncertainty bounds and a clear “insufficient evidence/no winner” outcome.

## Hypotheses, counterargument and cheapest discriminator

- **Hypothesis:** quality and tool reliability differ materially across the modes; the best mode for screening may not be the best for evidence-backed comment generation.
- **Strongest counterargument:** differences may be small or driven mainly by the selected models, prompts, post mix or incomplete RKB retrieval rather than the inference interface.
- **Cheapest discriminator:** design one shared labelled 30–50 post corpus and one common request/output contract, then compare paired post×mode outcomes with adjudicated labels. Keep transport failure, retrieval failure and semantic decision quality as separate columns.

## Deliverables

- A frozen, reproducible corpus-selection and label/adjudication protocol.
- A per-mode experiment matrix, exact logical/physical request-counting rules and the proposed 50-per-mode initial ceiling.
- A common screening input/output contract and prompt-equivalence rules.
- A denominator-backed metrics table and decision/stop criteria.
- An experiment execution plan that names which live provider routes remain UNKNOWN and the required controller eligibility before any call.
- List evidence-backed implementation deltas and distinguishing tests for RKB-PIPE-001. Do not register implementation tasks in this investigation; the architecture synthesis creates justified development tasks after comparing all research outputs.

## Explicit non-goals and safety

- No live provider calls, quota consumption, paid inference, secret-value reads or controller bypass.
- No changes to RKB search algorithms, provider adapters, model routes, filter thresholds, UR-025 or the monitor Notebook.
- No VK reads/writes, comments, posts, reply attempts, or publication.
- No new queue, scheduler, limiter, retry system, cache, database, registry or production mock flag.
- No model winner selected before measurements.

## Closure criteria

DONE only when the common corpus protocol, label/adjudication method, paired three-required-path experiment design, request budget, metrics/denominators and decision rule are complete and independently reviewable; every material UNKNOWN is explicit and any justified development task has been registered. A test plan alone that omits the gold-label process or false-negative measurement is not closure.

## Devserver simplicity

This is research-only. The owner-requested result is an evidence-led comparison, not a production feature. Who notices and the per-post decision gap are stated above. No production state, mode, flag, retry, limit or gate is to be added in this task. If a later child proposes code, it must read the Devserver simplicity skill and include the one distinguishing test, net production LOC, and what was deliberately not added:
https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md


## Launcher dispatch record — 2026-12-29

- request_id: rkb-exp001-four-mode-calibration-mayak-20261229-2230-01
- job_id: 321015db-1693-4242-a85f-5cf8d25d4e62
- device: desktop / Маяк
- scheduled_at (Europe/Tallinn): 2026-12-29T22:30:00+02:00
- scheduled_at (UTC): 2026-12-29T20:30:00Z
- delivery at dispatch: QUEUED
- model_status: not_started
- chat_id / chat_url: not yet assigned; do not infer delivery or model start
- task-specific Slack claim: pending; remain DISPATCHED until model start and exact claim are observed
- Idempotency: never repeat this request with a new request_id; reconcile this exact job only


## Launcher reconciliation — 2026-12-30 — attempt-level delivery needs review

Exact original job `321015db-1693-4242-a85f-5cf8d25d4e62` now returns delivery `needs_review`, execution `unknown`, chat_id `null`, with message “Browser delivery claim expired; no further submission permitted.” The browser diagnostic showed an empty composer, zero user messages and zero assistant messages; this is not proof the prompt was never sent. Do not resend, continue or create a new job blindly. Reconcile this exact attempt from available task/chat/report evidence before restarting the investigation. The canonical registry preserves this state and the original request/job IDs.
