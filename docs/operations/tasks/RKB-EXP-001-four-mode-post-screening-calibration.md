## CURRENT FQO SPONSOR ACCEPTANCE — 2026-12-31T02:14:08Z — protocol task DONE; live calibration remains downstream

**Lifecycle decision:** RKB-EXP-001 is **DONE for its defined INVESTIGATION deliverable**: the frozen three-caller protocol, gold-label/adjudication method, source-complete denominator acceptance contract, request accounting, measures, paired decision rule and stop criteria. This is not a claim that the live calibration ran or that any model quality was measured.

**Sponsor/claim:** FQO sponsor window/job `11453551-fb39-4ca5-a36a-18f8a92ef4de`; START + task claim Slack `1798683248.525499`. Canonical default-main packet before review: blob `611e280859a2466df1e8e1bd2bb9f7fb62f0ddac`; registry before review: `3e498994b9e085edd9ba17044cab8939460f8583`.

**Independent closure check against the packet's DONE criteria:**
1. Common corpus protocol: sections 241–245 define the 30–50-post chronological slice, verified-post schema, corpus manifest, provenance and continuity requirements. Sections 343–367 make the pre-filter producer boundary, page/continuation receipts, explicit `not_exposed` treatment and complete source-window accounting testable.
2. Gold labels/adjudication: sections 247–265 define two independent axes, derived classes, blind dual review, third adjudication and explicit `INDETERMINATE`; labels are frozen before model outputs. Separate `RKB-EXP-005` owns applying this method to the accepted corpus.
3. Three-caller paired protocol: sections 267–283 pin equivalent inputs/instructions and output semantics for native OpenCode, standard Gemini GenerateContent and hosted Gemma GenerateContent, preserve the existing three-field shared CLI contract, and require resolvable actual evidence before a POSITIVE counts.
4. Request budget/accounting: sections 285–293 count logical post×mode cells separately from all submitted model generations, function/tool calls, CLI invocations, retries, quota rejections and unavailable outcomes; the 50-generation-per-mode ceiling includes tool continuations and is subordinate to stricter controller limits.
5. Metrics/denominators: sections 295–317 define raw numerators/denominators for coverage, native tool success, CLI correlation, evidence return, schema validity, precision/recall/FNR, end-to-end useful-positive recall, abstention, unsupported positives, incomplete evidence, yield, conditional Precision@K, latency/usage/cost and sparse strata.
6. Paired decision and stop rule: sections 319–326 prescribe paired post-level comparisons, exact McNemar with Holm correction, paired bootstrap interval, guardrails, no-winner outcome, stop on terminal cells or 50 submitted generations per mode, and unchanged UR-025.
7. Implementation boundary and unknowns: section 330 records that no production-code delta is justified; sections 332–336 name both remaining product prerequisites and keep the live experiment explicitly unexecuted. Sections 339–370 supply the complete producer/decision join and acceptance equation. The follow-on producer, validation, blind-label and live-execution tasks are present in the canonical registry and their own packets (`EXP-004`, `EXP-003`, `EXP-005`, `EXP-002`).

**Strongest counterargument resolved:** the older `BLOCKED` wording describes the inability to execute live paired generations while corpus/callers are missing. That is not a missing deliverable in EXP-001's own closure criteria: the actual corpus-producing work is EXP-004→EXP-003, applying the frozen protocol is EXP-005, and paired live execution is EXP-002. Closing the protocol investigation does not advance or imply acceptance of any of those downstream tasks.

**Unchanged product facts:** admitted source-complete corpus remains `0/30–50`; no calibration provider/model requests were made; no precision/recall/FNR or winner is measured; live same-turn paths remain unaccepted. No code, filter, UR-025, Notebook, Kaggle, VK, DB/SQL, Dataset, controller, credential, PR, merge or deployment action was performed. No new implementation task was justified by this protocol review. Goal remains incomplete.

---
## CURRENT OWNER CORRECTION — 2026-12-30 — corpus is a product-generated pre-filter output

The latest owner directive in the active RKB Comments thread (Slack `1798639828.201149`, 2026-12-30T14:10:28Z) supersedes every lower instruction in this packet that asks the owner to supply a pre-existing gold-corpus export.

The 30–50 consecutive original posts are a **product output**. They must be captured through the ordinary authorized Main monitor/crawler path, not provided manually as a prerequisite. The complete consecutive sequence must be captured **before any screening/filter**, then have the screening decisions attached. A positives-only shortlist cannot form the calibration corpus because it excludes the negatives/uncertain cases needed to measure false negatives and recall.

Consequences for this task and its graph:
- The gold-label/adjudication **method**, common three-caller protocol, denominator, paired comparison, request budget and stop rule are specified in the protocol addendum below. Applying that method to the future SHA-pinned corpus is separately owned by `RKB-EXP-005`; keep annotation independent of live provider/caller readiness and Main runtime ownership.
- `RKB-EXP-003` must trace whether the target community is in the existing Main source registry and what the current crawler captures/persists; identify the earliest missing link in source inclusion → pre-filter original-post capture → durable full-text/provenance persistence → contiguous sequence/cursor receipt → later attachment of screening decisions. Stop repeating Library inventories and do not request an owner export.
- If the existing path does not preserve the required pre-filter sequence, EXP-003 must define the smallest missing capture/export prerequisite with a testable acceptance contract, linked to INT-001 and the existing owner/sponsor roles. No Main Notebook, kernel or runtime write may overlap the active INT-001 child; prepare and qualify the independent design now, then sequence any implementation after that writer releases the Main scope.
- Current admissible denominator remains **0/30–50** until an actual contiguous pre-filter sequence is produced and read back with native IDs, full text, permalink, timestamps, source receipt, page/cursor continuity and provenance. Do not treat the existing 4-item positive outbox, TeleMax snippets, RKB-only records or post-filter candidates as the gold sample.
- The paired live comparison also remains dependent on INT-001 and the separately accepted OpenCode, standard Gemini and hosted Gemma same-turn paths through the existing controller. No model request is authorized by this protocol addendum.

**Historical status interpretation (superseded by the sponsor acceptance at the top of this packet):** the prior `BLOCKED` label referred to live paired-execution readiness, now separately owned by EXP-002; it did not identify an unfinished protocol-design deliverable. The missing corpus is not an owner-controlled gate; it is an unfinished producer deliverable in EXP-003. The earlier packet text requiring an owner-provided export/receipt is superseded by this correction. No VK read/write, provider call/spend, SQL/DB/Dataset write, secret read, threshold change or UR-025 change is authorized or performed here.

---

## CURRENT OWNER CORRECTION — 2026-12-30 — three required text paths; Gemini Live optional

The mandatory calibration paths are OpenCode native tool, standard Gemini GenerateContent and hosted Gemma GenerateContent. Compare these three on the same verified consecutive 30–50-post gold corpus. Gemini Live is optional research only and is outside this P1 task's mandatory completion/selection decision; if included, report it as a separate exploratory arm. This correction supersedes older four-mode wording below. The ≤50 actual model-generation request ceiling and all stricter existing controller policy remain unchanged. This investigation itself makes no live provider calls.

# RKB-EXP-001 — Three-required-path post-screening calibration on a common gold corpus

**Task ID:** RKB-EXP-001  
**Problem Key:** screening.three-path-comparative-calibration  
**Normalized problem:** The project has three required text inference paths but no shared, denominator-backed experiment that compares their ability to identify useful commentable posts on the same verified corpus.  
**Task type:** INVESTIGATION  
**Priority:** P1  
**Status:** DONE — the FQO sponsor accepted the complete protocol/denominator investigation deliverable against its written closure criteria. Live calibration itself remains unexecuted and is owned by downstream RKB-EXP-002 after EXP-004→EXP-003, EXP-005, INT-001 and all three live caller prerequisites. 
**Role sponsor:** FQO (measurement/filter-quality accountability; no FQO role claim is implied)  
**Related tasks:** RKB-EXP-003; RKB-FIOO-001 through RKB-FIOO-006; RKB-PIPE-001  
**Canonical repository:** onedayonemasterpiece/rkb-comment, default branch main

## Owner-relevant result

Produce a reproducible comparative experiment plan that determines which post-screening inference mode(s) find genuinely useful historical/regional comment opportunities without losing valuable uncertain cases. During the initial calibration, compare all three required text paths on the same posts rather than giving each model a different sample. Gemini Live is optional and separately reported if explored.

The three required inference paths are:
1. OpenCode native tool calling the shared RKB CLI.
2. Standard Gemini GenerateContent function calling the same CLI.
3. Hosted Gemma GenerateContent function calling the same CLI.
Gemini Live is optional research only and does not participate in this mandatory three-path decision.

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


## FQO corpus-readiness audit — 2026-12-30 (evidence only; no task lifecycle transition)

**Question.** Does canonical `main` contain a usable gold corpus of 30–50 consecutive `verified_post` records satisfying `docs/research/corpus-schema.md` and this packet's admission rule (exact reproducible individual VK wall permalink plus captured original post text)?

**Finding.** No qualifying gold-corpus records are present in the canonical repository evidence inspected for this audit. This is a repository-evidence count, not a claim that no suitable VK posts exist outside the repository.

- Current default-branch recursive tree SHA: `1cadce08ad2625733a4354243552df26f91fe3ed`. The current tree contains 45 paths and no corpus, gold-set, or original-post record file. It also contains no `docs/operations/FILTER_QUALITY_ROLE.md`, although older role instructions refer to that document.
- `docs/research/2026-12-22-telemax-post-index.md` (current blob `ca690685b50f2a7c00aad91e33b888946c151321`) explicitly says no exact VK wall permalink, native owner/post IDs, or complete original post text were obtained. Its shortlist/topic and date information therefore does not qualify as corpus records.
- `docs/research/2026-12-22-vk-access-audit.md` (current blob `de13e149620d4b18ee503b94520de6171e4f5470`) records that 30–50 permalinks/texts were not verified and no exact-post-permalink read was tested. The community root URL is not an individual post permalink.
- `docs/research/initial-rkb-evidence.md` (current blob `c0c92d4bbd95bcee8f5c3faf5edd455ed1036e76`) explicitly distinguishes RKB source evidence from a verified VK post sample.
- `docs/research/corpus-schema.md` (current blob `fdaaa8d65649213350ac9618d95f2571b8c5398c`) requires an exact permalink and original captured text; snippets, TeleMax entries and RKB-only records do not count.

**Denominator result.** Canonical repository evidence currently contains **0 qualifying verified-post corpus records out of the required 30–50**. Therefore precision, recall, false-negative rate, stratified exclusion quality and shortlist precision cannot be estimated from the currently available canonical evidence. This does not imply zero eligible posts exist in VK or elsewhere.

**Decision / filter quality.** No filter, score, threshold, regex, hard-exclusion or UR-025 change is justified. Preserve UR-025 exactly: `decision=keep`; `history_relevance=strong`; `historical_anchor=strong`; `regional_relevance=explicit/implicit/comparison`; `commentability=high`; `media_unverified=false`. Do not turn missing corpus evidence into a negative label or an exclusion.

**Strongest counterargument.** Qualifying original posts and their captured bodies may exist in an authorized source outside this repository; this audit did not inspect private VK or Telegram inventories and makes no claim about their contents.

**Next executable action.** Obtain a read-only source receipt containing exact individual post permalinks, native owner/post IDs, original timestamps and captured original text through an already-authorized read surface; then freeze 30–50 consecutive records under the existing corpus schema, preserving media/context and source receipts. Only after labels/adjudication exist should the three required text paths be compared and false negatives measured. No VK write or provider inference is part of this prerequisite action.

**Dispatch/lifecycle.** The existing `RKB-EXP-001` attempt remains `DISPATCHED`: job `321015db-1693-4242-a85f-5cf8d25d4e62` returned `needs_review`, `execution=unknown`, no chat ID and “Browser delivery claim expired; no further submission permitted.” The empty-composer diagnostic is not proof of non-delivery. Do not resend, continue or create a replacement attempt from this audit. Task status and original request/job identifiers are unchanged.

**Scope.** This is an FQO evidence update only. No code, filter, Notebook, Kaggle, Dataset, database, provider, credential, controller, VK or PR mutation; no tests or runtime acceptance are claimed.

## RKB-EXP-001 replacement execution check — Launcher d8273d36-716d-4439-bd66-59559e8ca9ac

- **Disposition:** execution BLOCKED before calibration; this is not a model-quality result and does not close `RKB-EXP-001`. The canonical registry remains `DISPATCHED` (current `docs/operations/IMPLEMENTATION_TASKS.md` blob `42754f70550e45ee000e6b9ba1fc8107b614b8ea`). No evidence of an executor task claim or an already completed calibration was found.
- **Original delivery:** request `rkb-exp001-four-mode-calibration-mayak-20261229-2230-01`; job `321015db-1693-4242-a85f-5cf8d25d4e62`; latest exact Launcher state remains `needs_review` / `execution=unknown` / `chat_id=null` with “Browser delivery claim expired; no further submission permitted.” The empty-composer/zero-message diagnostic is not proof of non-delivery. Preserve prior execution as **UNKNOWN**; do not retry, continue, or submit a replacement.
- **One exact read-only reconcile:** request `rkb-exp001-reconcile-321015db-20261230-0308`; reconcile job `22f8b019-60ca-4908-95e4-7fbf870a2820`, `reconcile_of=321015db-1693-4242-a85f-5cf8d25d4e62`. Final reconcile readback: job `22f8b019-60ca-4908-95e4-7fbf870a2820` ended `status=read`, `reconcile_status=needs_review`, `reconcile_evidence=unconfirmed`; the owner Chrome scan inspected only the 12 most recent open ChatGPT conversations and was truncated. No decisive delivery evidence was found; original job `321015db-1693-4242-a85f-5cf8d25d4e62` remains `needs_review` / `execution=unknown` / `chat_id=null`. Do not repeat reconcile, retry, continue, or hand off blindly.
- **Gold corpus:** the current default-main recursive tree is `c23ca5d60f2ba22da036b00072294e25e8eca237` with 49 paths. The only corpus-named artifact is the schema `docs/research/corpus-schema.md` (blob `fdaaa8d65649213350ac9618d95f2571b8c5398c`); no gold-set or original-post data file is present. The schema requires an exact reproducible VK wall-post permalink and captured original text, and specifies 30–50 consecutive posts from «Это Кёниг, детка!». The current packet's earlier FQO audit likewise found 0 qualifying `verified_post` records. Repository-evidence count remains **0/30–50**, not a claim that no external posts exist.
- **Required callers:** exactly OpenCode native tool, standard Gemini GenerateContent function calling, hosted Gemma GenerateContent function calling. Gemini Live is optional and excluded from mandatory calibration. The current acceptance document (blob `d114f17a0ddeefe80998acc6d4a9d18a5cdd3df4`) records OpenCode mock/live technical evidence, Gemini/Gemma mock adapter evidence only, and the Gemini/Gemma live same-turn Dataset-backed cell as OPEN. Current FIOO source evidence leaves PG-Lab `google_ai` importability, secure-input presence, alias presence, dedicated controller readiness, model/quota state and live same-turn Gemini/Gemma results UNKNOWN (FIOO-001 blob `447586ba995abdc9503457fb982569c51bb857b6`; FIOO-005 packet blob `3f2b41fdf4bd312227fd06d8e95f0b2f4f568eee`). Existing OpenCode PG search receipts are not screening observations on the missing gold corpus.
- **Calibration accounting for this window:** qualifying posts admitted 0; logical post×mode screening invocations OpenCode 0 / Gemini 0 / Gemma 0; actual provider-generation requests OpenCode 0 / Gemini 0 / Gemma 0; retries 0; RKB CLI invocations for this calibration 0. The proposed per-mode ceiling remains at most 50 actual generations including retries/follow-up generations, subject to any stricter controller cap. No request cap was consumed. Precision, recall, false-negative rate, useful-candidate yield, shortlist precision, abstention and latency/cost comparisons are **NOT ESTIMABLE**. No winner or filter/UR-025 change is justified.
- **Safety/outcome:** no VK read or write, no posts/comments/replies, no DB/Dataset/SQL mutation, no production change, no secret/controller bypass, no provider inference/reservation/quota use, no PR merge/deploy. No results or call outcomes were fabricated. Next executable prerequisite: a source-backed, schema-compliant 30–50-post gold corpus with original text and exact locators; independently, the existing owner/controller path must provide an authorized redacted route-eligibility receipt before Gemini/Gemma live calls.



## Reverse-planned execution successor — 2026-12-30

EXP-002 is registered as a conditional DRAFT execution child. It depends on this packet's frozen corpus/labels/adjudication rules and on FIOO-008 proving all three required text callers live. It requires real paired generations and shared-CLI evidence in Kaggle with full denominators, actual debug logs and independent output readback. Gemini Live is optional.


## Retry result — 2026-12-30 — no admissible existing gold-corpus source

### Attempt and ownership

- Fresh owner-authorized request_id: rkb-exp001-postscreen-calibration-retry-20261230-01.
- Launcher job_id: d9e19fbd-39e1-41c7-b93e-45cdada1559b; device desktop / Маяк; the canonical registry records delivery SENT, model_status started, execution started, and chat_id 6b34d0bb-f004-83eb-b4e7-723549de6e84.
- The required task-specific Slack claim was posted in C0C8RT9JB2P, root 1798468236.395289; message ts 1798623442.491939: https://mira-projects.slack.com/archives/C0C8RT9JB2P/p1798623442491939?thread_ts=1798468236.395289&cid=C0C8RT9JB2P.
- Older attempt 321015db-1693-4242-a85f-5cf8d25d4e62 and its request history remain unchanged below as attempt history. It no longer reserves this read-only investigation.
- No sponsor role was acquired. No provider model generation, VK-provider call, VK write, SQL/database write, credential/secret read, controller bypass, filter/threshold change, UR-025 change, PR, merge or deployment occurred.

### Source inventory inspected

1. Canonical GitHub main: base readback commit d6ed09aa0959da2e339f7c34c9ce5e7363a9db3d; preceding tree readback 4b5afed02608903066f25518b0a0b21fd1f5e1ee contained 57 paths and no corpus or original-post dataset file. The registry blob before this result was c431261780a25b77956154f5b18bf1f9fd31ea2e; this packet's prior blob was 5b1ff8c34529d1afb98677e0c58591b69775c9fa.
2. Corpus contract: docs/research/corpus-schema.md, blob fdaaa8d65649213350ac9618d95f2571b8c5398c. Admission requires exact individual VK wall permalink, native vk_owner_id/vk_post_id, original published_at, captured_at, source_method, source_receipt, verified community title/handle, and exact text_original. Only verified_post counts; candidate_only and rkb_evidence_only do not.
3. TeleMax index: docs/research/2026-12-22-telemax-post-index.md, blob ca690685b50f2a7c00aad91e33b888946c151321. Ten candidate snippets are listed; the index has no individual wall permalink, native owner/post IDs or full original text, and the page redirects to a TeleMax login. Admitted count: zero.
4. VK access audit: docs/research/2026-12-22-vk-access-audit.md, blob de13e149620d4b18ee503b94520de6171e4f5470. Existing operation op_156efaeb55544aceadef4e3b4f631238 was BLOCKED/provider_access_denied while resolving the community root URL through a publisher/admin destination resolver. This does not prove a direct-post read is denied; however, no approved exact-post read receipt or public-read principal was evidenced, and the target alias was not in the destination allowlist.
5. Current VK-001 read-surface packet: blob 4e6810dcab09be6aeff5229b988e666bb71b608b. It records no live discriminator, no approved exact post locator, and no current permission receipt for an identity-preserving public comment reader. Installed summary/hints do not establish native post/comment/thread IDs plus complete pagination. Its decision boundary explicitly forbids using tool discovery or another provider API as a permission workaround.
6. Initial RKB evidence: docs/research/initial-rkb-evidence.md, blob c0c92d4bbd95bcee8f5c3faf5edd455ed1036e76. It contains RKB historical source evidence, not matched VK post originals or a post corpus.
7. Current four-path acceptance artifact: docs/operations/RKB_COMMENTS_FOUR_PATHS_ACCEPTANCE.md, blob d114f17a0ddeefe80998acc6d4a9d18a5cdd3df4. It confirms the three mandatory callers (OpenCode, standard Gemini GenerateContent, hosted Gemma GenerateContent); Gemini Live is optional.

### Main kernel/source/output readback

- Official Kaggle CLI was used with project=rkb-comment, profile zigomaro, cwd /home/dev/projects/rkb-comment. Kernel zigomaro/rkb-vk-comments-monitor (154177798) currently reports COMPLETE, but kernels files lists five outputs with creation date 2026-12-27 16:36 UTC; it does not show a new Dec 30 output.
- Exact Main Notebook readback SHA-256: cc9b8d00e174528c46b0a880bee7ed18dcad01dff04ecd42dae30f12ec2d4e95, 282422 bytes. It matches the Main v37 source pin in the RKB-MAIN-005 record. Kernel metadata SHA-256: 79a4104f2189ebebd902f9acf3a1e77b352c5017a29c550386a176da581818ea; kernel_sources is empty. The Notebook's opening contract says texts/attachments of posts not passing the high-confidence gate are not archived in SQLite; the run audit retains decisions/provenance, not full original text for every crawled post.
- Run receipt SHA-256: ddd2e93ce5964ec302ec6cdd2694961e20577205378242cf87df1a68ad18f4f3. Its metrics report crawler_sample_posts_fetched=90 (60 profiles + 30 communities), new_posts_seen=28, opencode_attempted=28, opencode_assessed=20, opencode_model_request_attempts=48, successful requests=39, quota rejections=9, and candidate_count=4. These counts are Main monitoring/triage activity, not common-corpus calibration calls.
- Triage audit SHA-256: 59384b8253313609aa3dc57d4bff107442d19c0416e3140febd39a7591af6dcd (148403 bytes). It has decision/provenance/post-locator fields but no original_text field. A full content search found zero occurrences of eto_koenig or 'Это Кёниг' in four Main JSON readback artifacts, across 468672 scanned bytes.
- Preview outbox SHA-256: 3a99fc7efaa581c816fced3a78341050ca2db75579f0a5a639dda33d16f9a7ce (24285 bytes). It contains four original_text records, for other sources (including Fort 1 Штайн, Studtur/Кирха Шёнвальде, Светлогорск and Черняховск/Инстербург); none is from the target community. The outbox is not a consecutive target-community corpus.
- OpenCode model inventory SHA-256: b4944a3e2fc8bc873f0e4a9b36c8ca71ef68776167af86ba11c7b7b00021565f; it is an inventory receipt, not post source data.
- The Main SQLite output file exists, but project_probe file_stat and file_sha256 returned the explicit safety result denied/secret_path. Its contents were not read or bypassed; any additional target rows inside that database remain UNKNOWN and are not counted as verified records.

### Exact denominator and paired-path accounting

| Source / class | Records observed | Admissible target verified_post records | Reason excluded |
|---|---:|---:|---|
| TeleMax/index shortlist | 10 candidate snippets | 0 | No exact wall permalink, native IDs or full original text |
| Main triage-audit JSON | 28 OpenCode attempts reported by run receipt | 0 | No original_text field; no target community identity match |
| Main preview outbox | 4 full original_text candidates | 0 | All four belong to other communities; not a consecutive target slice |
| Initial RKB evidence | RKB-only evidence items | 0 | No corresponding verified VK posts |
| Canonical main repository data files | 0 corpus files | 0 | No stored 30–50 original-post corpus |
| Main SQLite raw output | Present, not inspected | UNKNOWN | Safety guard denied file-level access; no alternate read attempted |
| **Admissible denominator** |  | **0 / 30 minimum (0 / 50 upper target)** | **Deficit: 30–50 consecutive originals** |

Calibration call accounting for this investigation: OpenCode logical post×mode calls=0 and model-generation requests=0; standard Gemini=0 and 0; hosted Gemma=0 and 0; tool-follow-up/retry generations=0; calibration RKB CLI calls=0. The Main receipt's 48 OpenCode attempts (39 successful, 9 quota rejected) belong to unrelated crawler/source/post triage and must not be reclassified as paired calibration.

No precision, recall, false-negative rate, shortlist precision, abstention rate, supported-evidence rate, latency or per-mode cost can be estimated with denominator zero. No winning mode or threshold decision is supported.

### Executability decision and exact blocker

The paired OpenCode / standard Gemini / hosted Gemma screening calibration is NOT executable now. There are two independent gates: (1) no admissible 30–50-post common corpus; (2) live standard Gemini and hosted Gemma same-turn Dataset-backed calls through the existing shared controller remain unaccepted (FIOO-001/FIOO-005 are BLOCKED and FIOO-008 remains DRAFT). OpenCode's PG Lab v25 live same-turn retrieval proof is a data-plane baseline, not a screening calibration result. No provider-generation request was attempted in this investigation.

Producer prerequisite (the current owner correction supersedes the earlier owner-supplied-export framing): after INT-001 releases the Main Notebook writer, RKB-EXP-004 must produce one read-only source receipt/artifact through the ordinary authorized Main monitor/crawler path, containing 30–50 consecutive original posts from the exact target community plus a sequence manifest proving one contiguous chronological slice. Each record must populate the schema fields above, especially exact permalink, vk_owner_id, vk_post_id, published_at, captured_at, source_method, source_receipt, verified community, and unmodified text_original. The artifact is a product-generated output, not an owner-controlled input, and must not contain credentials, cookies or secret values. No new VK-provider request or alternate provider route is authorized by this result.

RKB-EXP-003 validates and freezes the artifact produced by EXP-004; it is BLOCKED only on that product-generated producer deliverable and the INT-001 Main-writer release, not on an owner-supplied export. EXP-003 performs no VK provider call and does not infer missing fields. RKB-EXP-002 remains DRAFT and depends on EXP-003 plus the existing live-provider prerequisites.

### Safety and verification

- No social_capabilities(platform=vk) request was repeated; no alternate VK-provider API was used; no VK writes were issued.
- No database/SQL writes, raw secret reads, controller changes, filter/threshold edits or UR-025 changes occurred.
- No code tests were run because this was a read-only evidence investigation and no code changed. Official Kaggle status/files reads exited 0; Main artifact content searches completed with zero target-group matches.
- Shared Worklog and Handoff were not modified. No PR was opened, merged or deployed.

**Final disposition (current):** BLOCKED on the EXP-004 producer output and INT-001 Main-writer release, not on an owner-supplied artifact. After EXP-004 produces the complete pre-filter sequence, EXP-003 validates and pins it; paired model generations remain prohibited until the corpus/labels and all three required live caller paths are accepted under the existing controller ceilings.

## Protocol increment — 2026-12-30 — gold labels, paired accounting and decision rule

This addendum completes the currently independent experiment-design portion of EXP-001. It is a protocol specification only: it does not admit corpus records, call a model/provider, change UR-025, select a winner, or assert runtime acceptance. The source schema remains `docs/research/corpus-schema.md` (current source blob at review: `fdaaa8d65649213350ac9618d95f2571b8c5398c`).

### 1. Corpus freeze and annotation unit

- Freeze one chronological, contiguous slice of **30–50** original posts from the verified target community. Every record must satisfy the existing `verified_post` contract: exact direct permalink, native `vk_owner_id` / `vk_post_id` from trusted read provenance, `published_at`, `captured_at`, verified community, exact unmodified `text_original`, `source_method` and redacted `source_receipt`. Preserve attachments/context where captured; do not reconstruct missing text or identity.
- Before any model output is examined, freeze the selected record order and a corpus manifest: community identity; start/end post boundaries; ordered `corpus_id` + native post key list; post timestamps; source receipt references; corpus schema version; corpus artifact SHA-256. The manifest must attest continuity of the selected slice, not merely that 30–50 records were collected. Missing or unverifiable continuity means the sample is not admitted.
- Annotation unit is the post, with each factual assertion decomposed into atomic claims using the corpus schema. For every claim preserve the schema's `claim_status` values (Supported / contradicted / disputed / not found / non-factual), exact source/page/passage reference and rationale. A related passage does not support a different or compound claim by association.

### 2. Gold-label taxonomy and adjudication

Record two independent gold axes before deriving the overall target:

| Axis | Labels | Operational meaning |
|---|---|---|
| `commentability_gold` | `YES`, `NO`, `UNCERTAIN` | YES only when the original post contains a substantive subject for a useful, respectful, non-generic contribution; NO when it plainly does not; UNCERTAIN when text/context is incomplete or reasonable reviewers cannot determine it. |
| `rkb_support_gold` | `SUPPORTED`, `NOT_SUPPORTED`, `UNCERTAIN`, `UNAVAILABLE` | SUPPORTED when at least one material contribution can be grounded in actual RKB claim-level evidence; NOT_SUPPORTED only after the defined read/search was completed and no defensible RKB support exists; UNCERTAIN for ambiguity/conflicting or incomplete evidence; UNAVAILABLE only for a technical/access/retrieval failure that prevents the evidence check. |

Derived gold class:
- `USEFUL_POSITIVE`: `commentability_gold=YES` AND `rkb_support_gold=SUPPORTED`.
- `NOT_USEFUL`: `commentability_gold=NO` OR `rkb_support_gold=NOT_SUPPORTED`, provided neither axis is unresolved in a way that changes this result.
- `INDETERMINATE`: all other combinations, including either axis UNCERTAIN or RKB evidence UNAVAILABLE. Keep these records in the corpus and report them; do not coerce them into positives or negatives.

Review protocol:
1. Two reviewers independently label every post, blind to model/provider outputs and to each other's labels. They see the same frozen original text, captured context and the same RKB evidence bundle. Each records axis labels, atomic claims, rationale, supporting/contradicting source references and any missing-context flag.
2. A disagreement on either axis goes to a third independent adjudicator. Preserve both original labels and reasons, the adjudicator's label and rationale, and the final adjudicated result. No silent overwrite.
3. If the third reviewer cannot resolve the disagreement, retain `INDETERMINATE`; document the precise ambiguity. Media-only or attachment-dependent posts are UNCERTAIN unless the relevant media/context is actually available and reviewed. Do not infer image content from a filename or absent preview.
4. Freeze adjudicated labels before running the first model. A later correction requires a versioned annotation change with reason; never edit labels to align with model outputs.

### 3. Shared model input, tool contract and output record

All three required callers receive the same semantic task, exact post text, the same captured context/attachments that are actually available, and the same RKB source scope. Prompt versions, source scope, evidence availability and output schema are pinned before execution. Provider-specific function/tool transport may differ, but no mode receives extra historical context, hidden labels, extra searches or a different decision threshold. Gemini Live, if explored, is reported as a separately labelled optional arm and is excluded from all required three-way selection.

The only RKB search tool contract remains the existing provider-neutral CLI request with exactly `query`, `source_ids`, and `invocation_id`. Keep the model's invocation ID correlated to the CLI result and final response. A model must not invent a passage, source, book, printed page, quotation or provenance field.

The common decision record (experiment output, not a production schema or request to add state) contains:
- `decision`: POSITIVE / NEGATIVE / ABSTAIN;
- `commentability_assessment`: YES / NO / UNCERTAIN;
- `rkb_supportability_assessment`: SUPPORTED / NOT_SUPPORTED / UNCERTAIN / UNAVAILABLE;
- `reason` and `abstain_reason` where applicable;
- exact `rkb_queries` and corresponding `invocation_id` values;
- returned evidence references: document/book ID, passage ID, source ID, printed-page locator, excerpt and provenance;
- `completion_state`: COMPLETE / INCOMPLETE / UNAVAILABLE;
- caller/model and frozen prompt/schema version.

Keep the raw native tool/function-call receipt and raw correlated CLI response beside this normalized record. An evidence reference is valid only when it can be resolved to the actual tool response; model-written citations alone are not evidence. `POSITIVE` is admissible only when the result contains at least one relevant, valid RKB evidence reference and does not rely on an unsupported material factual assertion. Missing or invalid evidence forces the effective result to ABSTAIN/INCOMPLETE for evaluation, regardless of a model's self-reported confidence.

### 4. Logical and physical request accounting

For `N` admitted posts (30–50), the planned matrix contains `N × 3` logical post×mode cells: one each for OpenCode, standard Gemini GenerateContent and hosted Gemma GenerateContent. Each cell has one semantic outcome, while the actual number of physical model generations may exceed one because of tool/function-call cycles.

- Count every model-generation submission/attempt for a mode, including initial generations, tool-result continuations and retries, against that mode's **50 actual-generation ceiling**. Count conservatively when the request is submitted to the provider/controller, even if it is rejected or fails before a usable response. A local validation that is rejected before submission is not a provider generation.
- Never exceed 50 per mode. If the expected flow would exceed the ceiling, reduce the number of corpus posts before execution; do not truncate only one mode's sample. The configured shared-controller/provider cap always overrides this experiment ceiling.
- Count logical post×mode cells, actual generations, function/tool calls, CLI invocations, retries, quota rejections and unavailable outcomes in separate columns. CLI calls do not consume the model-generation ceiling.
- Do not retry around a quota/policy rejection or change controller limits. Preserve each attempt's receipt and status. An unattempted cell is NOT_STARTED, not a failure or a negative model decision.
- No live requests are authorized until the corpus/labels are frozen and each required route has independently passed normal shared-controller eligibility. This task itself sends zero requests.

### 5. Metric definitions and denominators

For each mode report raw counts and denominators, not percentages alone:

| Measure | Numerator | Denominator / treatment |
|---|---|---|
| Cell completion coverage | Cells with a completed, parseable model decision | All planned `N` post×mode cells. UNAVAILABLE / INCOMPLETE are uncovered, not negative semantics. |
| Native tool/function success | Cells with a valid native tool/function call | Cells in which a tool/function call was actually required; also show count / all planned cells. |
| CLI correlation success | Calls with matching `invocation_id` and a returned correlated result | Actual CLI invocations. |
| Real-evidence return rate | Completed cells with at least one valid resolved passage/source/page reference | All completed cells; separately report / all planned cells. |
| Schema validity | Completed outputs conforming to the frozen decision schema | Completed outputs; invalid outputs remain visible as invalid, not silently dropped. |
| Semantic precision / recall / FNR | TP/(TP+FP); TP/(TP+FN); FN/(TP+FN) | Only adjudicated determinate gold records and completed semantic decisions; ABSTAIN is a non-positive prediction and is also reported separately. |
| End-to-end useful-positive recall | Gold `USEFUL_POSITIVE` posts with a valid effective POSITIVE result | All adjudicated `USEFUL_POSITIVE` posts. ABSTAIN, INCOMPLETE and UNAVAILABLE count as not surfaced here, so service failures cannot disappear from the product-level outcome. |
| Correct abstention | Gold `INDETERMINATE` posts on which the mode abstains or marks unavailable/incomplete without making an unsupported positive claim | All adjudicated `INDETERMINATE` posts. Also report unnecessary abstentions on determinate gold records. |
| Unsupported-positive rate | Effective POSITIVE results with at least one material assertion lacking valid supporting evidence | All effective POSITIVE results. Also report absolute unsupported count. |
| Weak/incomplete evidence rate | Positive-intent results whose retrieved evidence is incomplete, disputed, unlocatable or insufficient for the asserted claim | All cells with a search/evidence attempt; distinguish retrieval failure from model claim error. |
| Yield | Valid useful-positive records | 50 posts, with actual `N` shown; do not extrapolate from a smaller corpus. |
| Precision@K | Gold useful positives among the first K ranked candidates | Only when a caller actually emits a comparable ranked list/score; otherwise mark N/A, do not invent ranks. |
| Latency / usage / cost | Observed timestamps and usage/accounting fields | Completed calls with source-backed timestamps/controller usage. Cost is UNKNOWN where the existing controller does not expose it; no estimate is substituted. |

For the semantic confusion matrix, positive means the mode returned an effective POSITIVE supported by resolved evidence; NEGATIVE and ABSTAIN are non-positive predictions. Indeterminate gold rows and unavailable cells are shown separately rather than silently mixed into binary precision/recall. Always accompany semantic metrics with the end-to-end recall and coverage measures above.

Report strata (language, topic, post/media type, historical period, source ambiguity and community) only with raw subgroup `n`; mark sparse or empty strata INSUFFICIENT rather than claiming a stable difference.

### 6. Paired comparison, selection and stop rule

- Primary objective is recall of adjudicated `USEFUL_POSITIVE` posts, consistent with the recall-first product requirement. Compare modes on the **same post IDs** and use paired post-level outcomes.
- For each pair of modes, show the paired hit/miss contingency table among determinate gold-positive posts and the absolute difference in end-to-end useful-positive recall. Use two-sided exact McNemar on discordant pairs; adjust the three pairwise comparisons with Holm's procedure. Show a 95% paired bootstrap interval for the recall difference, resampling posts (not tool calls) and preserving the pairing.
- Guardrails are precision, unsupported-positive rate, evidence validity/locator completeness, correct abstention, cell coverage, tool/CLI failures, latency and source-backed controller usage/cost. A faster response or larger candidate count cannot compensate for unsupported claims or a recall loss.
- Declare a mode the measured winner only if its recall advantage is supported by the predeclared paired analysis (Holm-adjusted p < 0.05 and the 95% paired interval excludes zero in the same direction) and it does not breach a guardrail relative to the alternatives. Otherwise the outcome is **NO WINNER / INSUFFICIENT EVIDENCE**. With a small positive denominator or sparse strata, this is an expected valid result, not a reason to lower the standard after seeing outputs.
- Stop when every frozen corpus cell has a terminal outcome or when any mode reaches 50 submitted model generations; do not exceed the ceiling. The paired comparison is inconclusive if a mode reaches the ceiling before completing the same post set; show the exact paired subset and uncovered cells. No unplanned sample expansion, prompt tuning or threshold change during the run.
- Preserve UR-025 verbatim and unchanged. Calibration outcomes inform a later sponsor decision; they do not themselves alter production filters, hard exclusions, thresholds or runtime configuration.

### 7. Implementation boundary and remaining gates

The protocol identifies no justified production-code delta at this point. Before any implementation is proposed, use the existing native callers and shared CLI; a distinguishing test should verify that the same post and frozen prompt/schema go to each caller, invocation IDs correlate tool results to the same turn, unavailable/abstain states remain distinct, and a positive decision without a resolvable source/passage/page reference cannot be counted as evidence-backed. Do not add a new experiment harness, queue, retry layer, database, metric service, registry, controller, transport, production flag or filter gate merely to carry out this study.

This protocol increment does not remove either live prerequisite:
1. After INT-001 releases the Main writer, `RKB-EXP-004` must produce the source-complete 30–50-post pre-filter artifact and continuity receipt; `RKB-EXP-003` then validates and pins it. This is a product-generated output, not an owner-supplied export. At current evidence, admitted denominator remains **0/30–50**.
2. `RKB-INT-001` must complete the changed Main runtime integration; `RKB-FIOO-001/005/008` must then establish normal shared-controller eligibility and the independent live Gemini/Gemma same-turn paths in Main. Open PRs, mocks, PG-Lab component receipts and model catalogues are not live Main acceptance.

**Disposition remains BLOCKED.** The protocol/annotation/metric decision portion is now explicit, but the paired experiment is not executable until both exact inputs above are evidenced. No claim is made that any provider was tested or any quality metric measured.


## 2026-12-30 — producer-complete pre-filter denominator contract

This is a benchmark-input acceptance clarification for the ordinary authorized source producer. It does not assign EXP-003's source-path investigation or Main runtime ownership to EXP-001, and it does not authorize any additional source access, production schema, database, queue, service or Notebook change. EXP-003 owns discovery of the actual acquisition/pagination mechanism and any justified capture prerequisite; this packet defines what EXP-001 can accept as a denominator-complete corpus.

### Source-window completeness

The frozen corpus must be a complete, chronological slice of originals captured at the producer's acquisition boundary **before screening, filtering, deduplication into the positive shortlist, or model adjudication**. The source receipt set must cover the entire selected window, not only rows that later pass the screen.

The sequence manifest must record, where exposed by the authorized source:
- the exact source/community identity, acquisition method and capture time;
- every source response/page receipt reference and its content hash or other stable receipt identity;
- source page/offset/continuation state at each boundary, including the input and returned cursor or next-page token when the source provides one;
- the provider-supported ordering key and ordered native `(vk_owner_id, vk_post_id)` identities, with first/last boundaries and per-page counts;
- the terminal/exhaustion signal for the selected window, and the total raw rows, unique native identities, duplicates and any source-reported skips;
- an explicit `not_exposed` plus reason for any page/cursor field the source does not provide. Do not invent cursor values or infer a gap-free sequence from timestamps or record counts alone.

Continuity is accepted only when the captured receipts and source-native ordering/boundary evidence establish that every page/batch in the selected window joins to the next without an unexplained gap or overlap. If the supported source has no cursor/page primitive, the producer must preserve its actual ordering/continuation primitive and explicitly state the limitation; the manifest must not claim stronger continuity than that evidence proves. Unknown or unverifiable continuity means the sample is not admitted.

### Complete decision join (no positives-only denominator)

For every unique original in the pre-filter source slice, retain exactly one identity-linked screening outcome (or an explicit absence of one): `POSITIVE`, `NEGATIVE`, `UNCERTAIN`, `UNAVAILABLE`, or `NOT_PROCESSED`. Join on the trusted native `(vk_owner_id, vk_post_id)` key and the frozen corpus record; preserve the decision/filter/model version and available invocation/receipt references. A missing decision is `NOT_PROCESSED`, never an omitted row.

The readback must reconcile:
`unique_pre_filter_originals = POSITIVE + NEGATIVE + UNCERTAIN + UNAVAILABLE + NOT_PROCESSED`
with mutually exclusive terminal categories and an explicit duplicate count outside that equation. Any mismatch, orphan decision, duplicate identity with conflicting original text, or source row missing from the denominator invalidates that corpus export until explained. Model outputs and RKB evidence are attached after this source-complete capture; they must not determine which originals enter the denominator.

### Distinguishing acceptance for EXP-003 → EXP-001

Admit a corpus only after independent readback verifies: (1) the full pre-filter original sequence and exact text/identities; (2) receipt-backed page/cursor or source-native continuation continuity, including an explicit explanation of non-exposed fields; (3) one-to-one post-screen outcome coverage for every original, including negatives and uncertain/unavailable/not-processed cases; and (4) reconciled counts and SHA-pinned manifest/export. A small fixture used by a future implementation must reject a missing page transition/receipt, a skipped original, an orphan decision, and a decision-only positive sample; it must accept an explicitly documented source with no cursor field only when its alternative source-native continuity evidence is sufficient.

No model calls, VK reads, database writes, Notebook/Kaggle operation or filter/UR-025 change are implied by this contract. The corpus denominator remains 0/30–50 until these producer outputs are actually generated and independently read back.


## 2026-12-30 — separate gold-label artifact prerequisite

The source-backed dependency review found that the protocol and adjudication method were already specified here, but `RKB-EXP-002` requires an actual blind-labelled artifact tied to the exact validated corpus before any model calls. No existing task owned producing that artifact. To avoid conflating protocol design with corpus annotation or holding annotation behind live caller readiness, the narrowly scoped `RKB-EXP-005` task was registered:

- Problem Key: `screening.gold-corpus.blind-label-adjudication`.
- Type/status/priority: `INVESTIGATION / DRAFT / P1`; sponsor: FQO (no sponsor-role takeover).
- Dependencies: this frozen EXP-001 protocol and the accepted EXP-003 corpus/sequence manifest.
- Output: a versioned, independently read-back gold-label sidecar tied to the exact corpus and manifest SHA; two blind labels per post, third-review adjudication for disagreements, and explicit unresolved `INDETERMINATE` cases.
- It does not create a new source acquisition route, database, service or runtime and it sends no provider calls.

**Responsibility boundary:** EXP-001 owns the frozen protocol and acceptance semantics. EXP-005 owns applying the method to the actual EXP-003 corpus. EXP-002 owns the subsequent paired three-caller live experiment after it receives that frozen label artifact and all runtime/caller prerequisites are accepted. EXP-001 remains `BLOCKED` for the live calibration chain; no corpus or model-quality result is claimed here.
