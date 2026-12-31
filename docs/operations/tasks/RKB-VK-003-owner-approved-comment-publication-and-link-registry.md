# RKB-VK-003 — Autonomous publication of grounded historical comments and link reporting

**Task ID:** RKB-VK-003  
**Problem Key:** vk.comment.autonomous-publish-and-link-registry  
**Task type:** NOTEBOOK_CODE / P1  
**Priority:** P1  
**Status:** DRAFT — publication is disabled until the single DRAFT-003 pipeline-commissioning acceptance and owner go-live enablement are recorded.  
**Role sponsor:** Global Driver / Product Value Owner  
**Dependencies:** DRAFT-003 explicit one-time pipeline acceptance; DRAFT-002 durable POST→COMMENT-DRAFT pair persistence; LIVE-001 Gemini Live draft generator; SCREEN-001 exact positive candidate/post identity; FIOO-015 Live path accepted; EXP-002 four-caller screening calibration; existing authorized VK write route and shared policy/controller.  
**Target:** one integrated Main runtime `154177798`; use the already supported VK client/adapter path, no new bridge or service.  
**Canonical repository:** `onedayonemasterpiece/rkb-comment`, default branch `main`.

## Outcome

After one-time commissioning has demonstrated that the pipeline reliably selects commentable posts and writes good historical-context comments, the owner enables autonomous production mode once. From then on, the normal scheduled monitor/crawler cycles publish each eligible comment automatically under its exact original VK post. There is no per-pair approval queue and no requirement for the owner to approve each generated comment.

The standard production cycle is:

`scheduled source sweep → fresh posts from expanding source set → filter/screen → useful RKB evidence → Gemini Live historical comment → automated quality/grounding guards → VK comment write → durable POST→PUBLISHED-COMMENT report with direct URL`.

The same durable pair record retains the original post and final comment. The reporting artifact lets the owner inspect the exact post/comment pair and click directly to the live VK comment.

## One-time go-live gate

Before first autonomous publication:
- DRAFT-003 records owner acceptance of the **pipeline as a whole**, based on successful commissioning with real pairs across multiple normal cycles.
- Owner enables the production publication mode once, with the accepted model/controller policy, configured public-source set, schedule and rate limits recorded.
- EXP-002 four-caller screening benchmark is accepted; the accepted caller set includes Gemini Live.
- The current authorized VK comment-write capability, scopes and supported existing adapter are proven. No alternative API route, direct token, raw secret read or controller bypass.
- Existing duplicate/idempotency and uncertain-write reconciliation behavior is tested before first live production write.

This is a one-time transition gate. After production mode is enabled, no owner approval is required per post, pair, comment or schedule run.

## Per-candidate automated guardrails

For every natural monitored post:
- Recheck exact current `owner_id/post_id`, canonical permalink and stable pair/candidate identity.
- Require positive commentability and useful, actual RKB evidence whose passages support the material draft claims.
- Require valid structured output, no unsupported factual statement, no mere repetition/paraphrase, appropriate language and quality-rule compliance.
- Abstain/skip when evidence is weak, conflicting, incomplete for the intended claim, irrelevant or unavailable; preserve the reason in the report.
- Publish only the validated current draft associated with that exact post. A failed gate does not wait for owner review and does not stop unrelated candidates.
- Enforce existing VK/API limits and the configured maximum work per cycle.

No manual approval action is inserted into the per-candidate production flow. The one-time commissioning gate is the owner's approval boundary.

## Write contract and idempotency

- Write one supplemental historical-context comment to the exact original post.
- One pair can produce at most one published comment for the active generated draft revision that passes the accepted automated quality/grounding guards. Re-observation must reuse the existing publication outcome rather than duplicate it. No human approval is requested for this individual pair after one-time go-live.
- Use an idempotency key tied to `owner_id/post_id/draft_revision` where supported by the existing integration.
- If the write response is uncertain or times out, reconcile the exact provider/post state before retrying. Never blindly repeat a possibly accepted write.
- Never publish for negative, uncertain, unavailable, abstained, deleted/edited target, unsupported or malformed pairs.
- No replies, likes, reposts, edits to original posts, or unrelated VK writes.

## Published-comment report and link registry

On confirmed successful write, update the existing pair record in place with:
- publication state and exact published comment text/revision;
- original native `owner_id/post_id` and actual VK comment ID;
- canonical clickable comment permalink/URL verified from the supported VK response/client route;
- publication timestamp and result status;
- exact published text/content hash;
- idempotency key plus redacted request/response/operation receipt;
- source, model/session/invocation/controller and actual RKB evidence provenance.

The production report is a durable list of **POST → PUBLISHED COMMENT** pairs. Each row exposes the original post link and direct link to the comment under it. Where a canonical comment URL cannot be verified from the supported response, preserve the actual comment ID and report URL as UNKNOWN; never invent a link.

Abstained/skipped/failed rows remain visible with reason and do not receive a published-comment URL. The report accumulates across scheduled cycles and supports an operational summary: sources swept, posts acquired, duplicates, posts screened, RKB evidence hits, drafts generated, comments published, abstentions, failures, latency and controller usage/cost.

## Scheduled production operation

**Schedule status at packet creation: UNKNOWN** — repository search has not established the exact current schedule configuration or its authoritative owner/platform surface. First inspect the selected platform's supported scheduling capability and the current monitor configuration. Reuse an existing supported scheduler when present; if no schedule is configured, apply the smallest native schedule configuration available for the selected Main runtime so it performs **multiple normal source-sweep cycles per day**. Do not add a custom queue, daemon, worker fleet, timer service or second runtime. Each run is idempotent and checkpoints acquisition so restart/missed schedule does not create duplicate posts/comments or silently lose backlog. A missed/failed run is surfaced in the operational report; later runs resume from the accepted checkpoint.

The configured cadence, scheduler identity/configuration, last successful cycle, next scheduled cycle, exact kernel/Notebook SHA and output/checkpoint identities must be inspectable. Do not invent or hardcode exact wall-clock times in this packet; record the actual selected supported cadence at enablement. If the platform cannot schedule the Main runtime multiple times per day, record the exact limitation and propose the least-complex supported alternative within the same product runtime; do not quietly substitute an external unowned service.

## Runtime and safety

Use the same Main kernel/runtime and current persisted pair list. No second runtime, DB, CLI, queue, daemon, HTTP/MCP bridge or provider/controller. DB/Dataset writes remain zero. VK writes are enabled only after one-time DRAFT-003 owner acceptance and go-live enablement; after that, each write is authorized by the recorded production-mode policy and automated per-candidate guardrails, not by a manual per-pair click. No raw secrets in logs or outputs.

## Acceptance

- One-time owner go-live acceptance is recorded before the first VK comment write.
- Scheduled source sweeps run multiple times per day from the existing supported scheduler and cover the configured expanding source set.
- Eligible candidates are processed automatically without per-pair or per-cycle owner approval.
- Comments are grounded, useful, non-duplicative and linked to exact original posts.
- Confirmed writes persist actual VK comment IDs, canonical clickable URLs, timestamps, text hashes and idempotent receipts on the same pair records.
- Unknown write outcomes are reconciled before any retry; no duplicate published comments.
- Failed, denied, unavailable or unsupported rows remain unposted with explicit status and reason.
- Owner can inspect the accumulating POST→PUBLISHED-COMMENT report and open both the source post and live comment.
- Exact Notebook SHA, schedule configuration, operation/run IDs, post/comment IDs, response receipt/hash and independent same-run pair-registry readback are preserved.

## Closure

DONE only after the autonomous scheduled production mode is enabled through the one-time owner gate, multiple daily runs are proven, all successful comments have independently verified IDs/links on their original pair records, failures/abstentions are truthfully reported, and idempotency/restart recovery are demonstrated. This task does not authorize replies or any other VK writes.


## CURRENT SCHEDULER QUALIFICATION — 2026-12-31 — public capability read; Main configuration remains UNKNOWN

- Official Kaggle Notebook documentation was consulted in this task window: time-based Notebook scheduling is described with recurrence choices `daily`, `weekly` and `monthly`; a Dataset-update trigger runs at most once per day even if the Dataset is updated more frequently. The documentation locates scheduling in Notebook Editor/Viewer Settings and describes an Active Events pane for scheduled Notebooks. Source: https://www.kaggle.com/docs/notebooks.
- The current official Kaggle CLI kernel reference lists `kernels list/files/init/push/pull/output/status/logs/delete/topics`; it documents no `kernels schedule` command. A search of that kernel-specific reference for `schedule` returned no match. A schedule-related mention elsewhere in the CLI source belongs to the competition-launch command, not kernel scheduling. Source: https://github.com/Kaggle/kaggle-cli/blob/main/skills/references/kernels.md.
- Exact read-only Main Notebook metadata via the connected Kaggle `get_notebook_info` route for `zigomaro/rkb-vk-comments-monitor` was denied with `Permission 'kernels.get' was denied`. The connected ChatGPT browser had no originating user tab; the local browser session loaded the exact notebook URL anonymously (`pageUserIsAnonymous=true`), returned 404 / “We can't find that page” and exposed a reCAPTCHA marker. The Kaggle browser backend was disabled. No CAPTCHA, credential or alternate account route was attempted.
- **Decision / evidence boundary:** current public documentation establishes the built-in recurrence vocabulary and the once-per-day Dataset-change trigger. It does **not** establish whether multiple separate daily time-based events can be configured for one Notebook. No authenticated readback of this Main Notebook's Settings or Active Events was available, so the exact existing schedule, number of events and ability to achieve multiple daily cycles remain **UNKNOWN**. Do not interpret connector permission denial or anonymous 404 as a Kaggle runtime outage or proof that scheduling is unsupported.
- **Safety / lifecycle:** no schedule was created, changed or deleted. RKB-VK-003 remains DRAFT; the one-time DRAFT-003 pipeline acceptance and owner go-live enablement remain prerequisites before any VK publication. No VK write, provider request, Kaggle push/run, Notebook edit, DB/Dataset write, new scheduler/service/timer, or code change occurred.
- **Next discriminator:** obtain an authorized authenticated read-only view of the existing Main Notebook's Settings / Active Events, or a documented authoritative scheduler API response for this exact kernel. Determine whether multiple separate daily events are supported before deciding whether the existing native scheduler suffices. Do not add an external scheduler, recurring process or second runtime.
