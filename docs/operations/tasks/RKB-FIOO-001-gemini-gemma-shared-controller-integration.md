## CURRENT OWNER TARGET CORRECTION — 2026-12-30 — Main default; no owner-choice gate

The owner's explicit direction delegates ordinary engineering/runtime selection to RKB executors. Main kernel `zigomaro/rkb-vk-comments-monitor` / `154177798` is the default integrated target because it already owns the monitor/crawler and resumable state; RKB-INT-000's comparison recommends Main first. PG Lab `155273942` / PG-001 v23 remains a retrieval component baseline, not a second production runtime. Do not ask the owner to choose or wait for approval.

FIOO-001/005/008 must qualify the existing Gemini/Gemma caller and shared-controller path against Main once INT-001 pins compatible inputs and integrates the Dataset/CLI/monitor. Until then, continue safe, disjoint source/contract work that does not require the live target; do not treat PG-Lab-specific receipts or denied PG-Lab access routes as Main evidence, and do not retry those historical routes.

- Verify the existing GoogleAIClient, SecretsProvider, shared controller, limiter/accounting, configured Gemini Developer API vs hosted Gemma model route, alias presence and normal policy/quota eligibility using supported evidence in Main. Keep the six aliases opaque; never read or reveal credential values.
- No Gemini/Gemma provider request before the normal existing controller route and eligibility are established in the actual target runtime. No direct-key bypass, new keys, controller, limiter, transport or Dataset copy.
- Each provider must independently call the shared RKB CLI in the same Dataset-bearing runtime and return real passages/source IDs/locators/provenance to its own model turn.
- The default target does not waive exact source/input pins, one-writer coordination, safety checks, real same-run acceptance or any actual technical prerequisite.

This override supersedes every lower paragraph that requires a Product Value Owner kernel vote. It changes no provider policy or acceptance criterion and does not claim live provider acceptance.
---

## CURRENT OWNER PRODUCT ACCEPTANCE CORRECTION — 2026-12-30 — three required callers; Gemini Live optional

The current RKB Comments product acceptance has exactly **three required inference callers**:

1. OpenCode native custom tool/plugin.
2. Standard Gemini GenerateContent native function calling.
3. Hosted Gemma GenerateContent native function calling.

Each caller must independently invoke the one shared provider-neutral RKB CLI and receive actual latest-Dataset-backed PostgreSQL passages, source IDs, locators and provenance in its own same model turn. Gemini and Gemma must retain the existing shared controller and accounting path.

**Gemini Live is optional audio/transcription experimentation.** It is not a required fourth caller, not part of mandatory text calibration, not a P0/P1 prerequisite for the core product, and must not displace or block standard Gemini/Gemma GenerateContent work. RKB-FIOO-006/007 remain optional Live-specific investigation/supporting work; their status does not change the three-caller acceptance.

This 2026-12-30 correction supersedes the lower 2026-12-29 section titled “OWNER CORRECTION — Gemini Live is a required fourth inference mode”. Preserve that older section as historical evidence, but do not follow its conflicting requirement. The canonical registry's CURRENT PRODUCT ACCEPTANCE OVERRIDE and the current active Slack owner direction are authoritative.

---

## CURRENT OWNER ARCHITECTURE OVERRIDE — 2026-12-29 — native function handlers call CLI directly

Gemini and Gemma must each use their native function-calling interface. Their function-call handlers invoke the single shared provider-neutral RKB CLI directly and return its actual correlated passages/source IDs/locators/provenance to the same requesting model turn. The handler retains the existing shared rate-limit/controller path for provider inference; the CLI remains the one search/database boundary.

Do not insert MCP, an MCP server, MCP stdio, or another protocol wrapper between Gemini/Gemma and the CLI. Do not add provider-specific search implementations or alter the three-field CLI request contract (`query`, `source_ids`, `invocation_id`). OpenCode uses the same CLI via its own native custom tool/plugin API. Preserve all existing shared-controller reservation/accounting/cost rules; this correction changes only the model→CLI invocation boundary.

This owner correction supersedes lower text if it implies MCP is required.

## OWNER CORRECTION — 2026-12-29 — Gemini Live is a required fourth inference mode

The owner has explicitly added Gemini Live to the same end-to-end product outcome as a fourth inference type (distinct from standard Gemini GenerateContent and hosted Gemma GenerateContent). The earlier scope note describing Gemini Live as optional audio/transcription and outside required text acceptance is superseded.

- Live task: RKB-FIOO-006, Problem Key inference.gemini-live.rkb-cli-post-screening, linked to this parent. It owns Live API model/API selection, text-vs-audio behavior, native tool-call/session lifecycle, shared-controller eligibility/accounting, Kaggle-local CLI topology, post-screening result contract and implementation breakdown.
- Official Live API documentation currently demonstrates text input and native function calling for Gemini Live 1; therefore do not create fabricated microphone audio by default. If audio output is emitted, consume/discard it without recording or playback.
- Required Live acceptance is two separate cells: mock Live session/tool-call → fake CLI child → same-turn response; and real gemini-live-1 through the existing shared controller → same CLI → latest Dataset PostgreSQL inside Kaggle → actual evidence in the same Live turn.
- Six proof cells now span four inference modes. The original OpenCode and standard Gemini/Gemma requirements remain unchanged. Global Driver remains Product Value Owner; FIOO owns Live implementation and shared-controller integration.
- Do not bypass the existing controller, read secrets, mutate PG/Dataset/VK, add a CLI fork/MCP/HTTP wrapper or use local PostgreSQL. See RKB-FIOO-006 and the updated RKB_COMMENTS_FOUR_PATHS_ACCEPTANCE.md.


## CURRENT OWNER CORRECTION — 2026-12-29 — RKB-FIOO-002 is no longer blocked by local worktree tooling

The prior RKB-FIOO-002 `BLOCKED` decision was too broad. The failed DevCoveer managed-worktree create/adopt calls prove only that those local helper routes cannot produce the requested exact-main worktree from the dirty canonical checkout. They do not block the code change.

A supported isolated route is now registered and dispatched: GitHub remote branch created from the freshly observed exact `events-bot-new/main` SHA, sequential Contents API updates to the four allowed paths, then an unmerged PR whose existing `python-ci` workflow runs the provider-path audit and `tests/test_google_ai_client.py`. No local checkout/worktree or Source Handoff is required or to be touched.

Canonical child packet `RKB-FIOO-002` is now `DISPATCHED`, not `BLOCKED`:
- packet READY correction commit `4926721bda4936a6464eb9791d1dc27ffb127534`; blob `eef72c971d9cb822708e734ace615ab361f6ad81`;
- latest dispatch request `rkb-fioo002-remote-gh-branch-mayak-20261229-0030`, Launcher job `d2369630-f5b7-4fc9-b345-51e4be42bfa2`, Маяк/desktop;
- Launcher now confirms `SENT`, chat `6b330029-0138-83eb-a734-8921711a2fcd`, `model_started_at=2026-12-29T00:35:00.363Z`, and executor task claim Slack `1798504530.173789`; child lifecycle is `IN_PROGRESS`. The executor is reviewing the canonical packet/skill before branch creation. Do not duplicate the job.
- The previous local worktree/source-handoff errors remain attempt-level history only. No source changes/provider calls occurred in the new attempt at the time of this correction.

This does not close the parent investigation or establish model-originated RKB acceptance. The actual remaining FIOO work is safe redacted live-controller metadata for alias/provider/quota-scope/model eligibility/caps/usage, then same-turn Gemini and Gemma calls through the common controller and the shared CLI once Dataset-backed PG acceptance is ready. Keep all existing secret and cost boundaries intact.

---


# RKB-FIOO-001 — Connect Gemini and Gemma through the existing shared controller to the RKB CLI

**Task ID:** `RKB-FIOO-001`  
**Problem Key:** `inference.gemini-gemma-shared-controller-rkb-tool`  
**Task type:** `INVESTIGATION`  
**Priority:** P0 (required multi-provider path to the same RKB knowledge search)  
**Status:** BLOCKED — Main is the default target, but INT-001 must first pin compatible Main source/Notebook/Dataset inputs and qualify the integrated runtime. Then validate the existing shared-controller route/eligibility and same-turn handler topology in Main. No owner kernel selection is pending; PG-Lab-only receipt and denied `kernels.get` routes remain historical and must not be retried. Parent sponsor remains FIOO.  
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

## Local mock-first provider/adapter development

The owner additionally directs that Gemini/Gemma (and the parallel OpenCode adapter) can be developed on DevCoveer against one shared RKB CLI protocol using recorded RKB search responses; no local PostgreSQL startup is required for these adapter tests.

A current real RKB search/fetch has already supplied a fixture candidate: Karl Faber, *Die Haupt- und Residenz-Stadt Königsberg in Preußen* (1840), source/document ID `3b415103-a921-4008-b5d6-b0d418b06588`; query `торговля шерстью и сахарные рафинадные заводы Кёнигсберга`; actual passage ID `c44b4edc-c544-5fe9-9d42-ad578af43485`; printed pages 309/317; observed data/projection sequence 74618. Exact excerpt, locators and provenance are recorded in the active Slack thread's mock-first evidence message and Handoff section. This live query confirms the existing RKB search service is working; it does not yet prove the Dataset-direct CLI.

Use one source-backed golden fixture shared across providers. Preserve exact request query, document/source IDs, passage ID, verbatim excerpt, locators, provenance, completeness and observed sequence. Synthetic fixtures may cover transport errors, empty results and cancellation only; do not invent corpus passages or mix synthetic text into a positive gold answer.

Existing local CLI unit seam: `scripts/production/rkb_pg_search_cli.py` `search_request(..., search_impl=None)` allows fake search injection; existing `tests/test_rkb_pg_search_cli.py` test `test_search_request_returns_actual_passage_and_source_ids` uses that seam. For Gemini/Gemma, stub provider SDK/client transport to return a function/tool call, route it through a mocked/fixture-backed CLI boundary, and return the fixture result to the same model turn. A live provider smoke must go through the existing common controller and its configured limits; no direct-key bypass. No local PG or local BGE installation is needed for these adapter tests. OpenCode should mock its subprocess boundary in tests; no production mock mode is needed.

Keep mock/contract passes distinct from final product acceptance. Final acceptance still requires all connected models to call the same CLI against PostgreSQL downloaded from the latest Kaggle Dataset and receive actual DB-backed passages/source IDs in their own model turn. Do not edit the PG Steward's dirty worktree from this investigation.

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


## Latest dispatch reconciliation

The original one-shot attempt remains the only attempt:
- request_id `f17a9d2c-8e61-4d70-9b57-3a4cb6d8e2f1`
- job_id `45e8ba40-ae71-4248-9945-df21b6fa3f88`
- Its first exact status read returned `QUEUED`, `model_status=not_started`, `chat_id=null`.
- A later exact lookup returned `Job not found`. This does not prove unsent/expired and does not prove a model started; current delivery is **UNKNOWN** and no chat ID has been returned.
- Preserve both IDs. Do not duplicate or claim delivery failed solely from `Job not found`; reconcile only if a later authoritative delivery receipt appears.

Local mock-first work is now in scope, as described above; it can proceed in a separate worktree while this one-shot delivery remains uncertain.


## Linked supporting implementation — RKB-FIOO-002

`RKB-FIOO-002` (`inference.googleai.generate-content-function-call-preservation`) is a P0 `SUPPORTING_CODE` child for the verified text-only response-parser gap in the existing ordinary Gemini/Gemma `GoogleAIClient`. It is registered and dispatched from canonical `rkb-comment/main`; the packet defines a mock-only, backward-compatible structured response change. It does not implement the RKB CLI/tool loop and does not prove a live RKB consumer, key-alias pool or provider/account/model policy. Track it in the canonical task index and child packet; parent investigation remains open.

One-shot request `81e3e32e-8c57-49d2-bf31-718f4f12e002`; job `bebbcc6c-8906-4375-b061-4897caf15242`; initial Launcher state `QUEUED/not_started`, no `chat_id`. No duplicate or retry.

## Sponsor route/API evidence — 2026-12-28T18:35Z

### Shared SDK backend selected by current source

- Exact target `onedayonemasterpiece/events-bot-new` `origin/main` remains `b4730f870f83738fe6d0d1d2ce00df1d21b52855`; `google_ai/client.py` blob `93307d8ccc74fb278dc65f4bb7b862590fb2f156`.
- `GoogleAIClient._call_provider` constructs `new_sdk.Client(api_key=api_key, **client_kwargs)` with no explicit `enterprise=True`, `vertexai=True`, GCP project or location. The official current Python SDK documents `genai.Client(api_key=...)` as the Gemini Developer API constructor, whereas Gemini platform (formerly Vertex AI) uses the explicit `enterprise=True, project=..., location=...` configuration. Therefore the source-level default route is Gemini Developer API / AI Studio, not Cloud MaaS/PayGo. This is a source-level default only; runtime environment override has not been verified.
- Current official SDK reference: https://github.com/googleapis/python-genai/blob/main/README.md (Create a client / API Selection); implementation docs: https://github.com/googleapis/python-genai/blob/main/google/genai/client.py. Current docs say the Interactions API is recommended for new code, but this repository's current client intentionally invokes GenerateContent; this task must preserve that existing API rather than migrate transports in the function-call parser task.

### Official model support vs actual runtime configuration

- Google’s current Gemini 3.5 Flash-Lite model page lists `gemini-3.5-flash-lite` and marks Function calling supported: https://docs.cloud.google.com/gemini/platform/models/gemini/3-5-flash-lite.
- Current Gemma deployment docs show Gemini API hosted Gemma 4 `gemma-4-31b-it` and `gemma-4-26b-a4b-it`, and a Python GenerateContent `response.function_calls` example exposing `fc.name`, `fc.id` and `fc.args`: https://gemma.ai/deployment/gemini-api/.
- These are provider capability facts, not proof those model IDs are selected by the live RKB configuration or admitted by the active controller. In this repository `gemma-4-31b-it` appears as a configured default in multiple non-RKB consumers, and Gemini 3.5 Flash-Lite appears in historical fallback/guide material, but no current RKB model-route selection was found in the default-main source reads.

### Exact safe-config boundary and remaining UNKNOWNs

- DevCoveer host inventory for `events-bot-new` at `2026-12-28T18:29:39.877547Z` reports config sources `operator_env` and `product_env`, no registered runtime/service/log roots.
- `config_metadata(source=product_env, keys=[TG_MONITORING_TEXT_MODEL, TG_MONITORING_VIDEO_MODEL, EVENT_TOPICS_MODEL, SMART_UPDATE_PRIMARY_MODEL, GOOGLE_AI_FALLBACK_MODELS, GOOGLE_AI_NORMAL_KEY_ENVS])` failed `FileNotFoundError: /home/dev/projects/events-bot-new/.env`. This is a local checkout/config-source fact only; it is **not** evidence that the owner's six keys are missing from the active RunCoveer/controller environment.
- `config_metadata` and `config_presence` for the same provider route/pool names under `operator_env` both returned exact `target_denied: one or more config keys are not allowlisted`. No secret values were read. Do not probe by printing environment values or broaden to raw secret sources.
- The owner's directive that six key aliases exist and must flow through the shared controller remains binding. What is still unknown is the safe active mapping alias → provider/controller quota scope, the active runtime model override/fallback chain, and policy eligibility for each chosen model. Current local read APIs cannot provide that mapping; do not infer it from the historical `fly.toml` (project AGENTS states Fly is retired; production is RunCoveer) or the mere presence of provider keys/model IDs.

### Hypothesis, counterargument, cheapest discriminator

Hypothesis: Gemini 3.5 Flash-Lite and hosted Gemma 4 (31B IT / 26B A4B IT) support the required GenerateContent function-call protocol, and the current source default uses Gemini Developer API through the existing GoogleAIClient. Strongest counterargument: active RunCoveer runtime could supply an explicit SDK backend/model/fallback override, and the controller may map aliases to distinct scopes or project limits differently from the source defaults. Cheapest safe discriminator is a controller-owned redacted metadata view returning provider × key alias × model × quota scope × configured limits/accounting, plus active model-route metadata without secret values. No live provider call, credential inspection or controller change was performed.

The child `RKB-FIOO-002` is now dispatched to a newly preflight-verified executor; that child covers response-structure preservation only. Parent investigation remains open until the shared controller's redacted alias/provider/model/limit evidence and, after PG/CLI readiness, actual same-turn Gemini/Gemma calls returning Dataset-backed RKB passages/source IDs are proven.

## Shared-controller registry and model quota evidence — 2026-12-28T18:40Z

Read-only source retrieval from exact `onedayonemasterpiece/events-bot-new` default `main` (`origin/main=b4730f870f83738fe6d0d1d2ce00df1d21b52855`) found the following canonical migrations and current repository contract:

- `supabase/migrations/20260803084716_google_ai_distinct_project_scopes.sql`, blob `f107b9fa83ebdab9e88572d7aee574a45f1d1d74`, explicitly requires six Google env aliases and maps each to a distinct quota scope, based on the recorded operator-confirmed project split dated 2026-08-03:
  - `GOOGLE_API_KEY` → `google:operator-project-key1-20260803`
  - `GOOGLE_API_KEY2` → `google:operator-project-key2-20260803`
  - `GOOGLE_API_KEY3` → `google:operator-project-key3-20260803`
  - `GOOGLE_API_KEY4` → `google:operator-project-key4-20260803`
  - `GOOGLE_API_KEY5` → `google:operator-project-key5-20260803`
  - `GOOGLE_API_KEY6` → `google:operator-project-key6-20260803`
- The same migration rewrites historical request/attempt/cooldown rows onto those scopes, so project/model atomic admission is intended to count across sibling keys in each actual project rather than per key.
- Initial alias seed is `supabase/migrations/20260731170100_google_ai_limiter_registry_seed.sql`, blob `425c666f4d77e66b80be9ae5c1f1d9cb6ba68fb4`; KEY6 registration is `supabase/migrations/20260731194800_google_ai_key6_registry.sql`, blob `012f9cff3292525c9fa55291668fd03c0b184674`. KEY6 is recorded as operator-confirmed fresh quota lane at that migration point; the later distinct-project migration normalizes all six final scopes.
- `supabase/migrations/20260924164000_google_ai_owner_model_limits_full_reconcile.sql`, blob `2dc43dd48fc2729208c338da4a6b1ad5beee7324`, provides the current checked-in model-limit contract: `gemma-4-31b` and `gemma-4-26b-a4b` each `30 RPM / 16,000 TPM / 14,400 RPD`; `gemini-3.1-flash-lite` and `gemini-3.5-flash-lite` each `13 RPM / 240,000 TPM / 450 RPD`.
- `supabase/migrations/20260924173000_google_ai_flash_lite_exact_owner_limits.sql`, blob `39c223249614fd3a38040aef82cf38d5d9fb40d9`, subsequently sets Flash-Lite `3.1` and `3.5` to the exact recorded owner/API Studio cap `15 RPM / 250,000 TPM / 500 RPD` per project.
- `docs/features/llm-gateway/README.md`, blob `d0f5a7b920c82fbe4e8d8879c8073404045d065c`, describes the six redacted scopes and the limitations: registry counters are application admission, not proof of provider billing tier, active provider-side quota, spend limit or entitlement.

### Evidence boundary

This proves the checked-in canonical controller metadata and owner-confirmed historical mapping. It does NOT prove that these migrations are applied to the currently serving Supabase database, that all six rows remain active there, that runtime environment aliases resolve in the RunCoveer process, or that each external project quota remains available. The safe DevCoveer `product_env` source is absent locally (`/home/dev/projects/events-bot-new/.env` FileNotFoundError); `operator_env` metadata/presence reads for provider names are denied by the exact key allowlist. No DB query or raw environment/credential read was made. Do not equate repository migration state with current live controller state.

### Parent investigation update

Hypothesis refined: the source-level default Google SDK backend is Gemini Developer API/AI Studio; all six aliases have a checked-in, operator-confirmed distinct project scope map; the existing shared controller has finite model limits for Gemini Flash-Lite and hosted Gemma 4. Strongest counterargument remains deployment drift: current live database rows, runtime alias availability, active model overrides and provider entitlement may differ from repository migrations. Cheapest next discriminator is a controller-owned redacted metadata read from the active production controller returning `key_alias`, `env_var_name`, `quota_scope`, `is_active`, provider/model limit rows and recent usage/accounting summaries, without environment secret access. Only then can actual alias × model route use be proven through the controller.

Related child `RKB-FIOO-002` did receive a task claim but was blocked before edits: documented DevCoveer `managed_worktree(mode=create)` creates from the canonical checkout's current branch/HEAD, while that checkout is dirty on another feature branch; no exact-main worktree could be created. Child packet/index are BLOCKED; exact evidence is in its packet and Worklog. Parent remains DISPATCHED/UNKNOWN and accountable; no provider call.

## Sponsor route verification — 2026-12-29T00:00:01Z — FIOO role window c230a4a0-77e3-430e-8edf-538ce8dd2d08

The sponsor took FIOO with task claim in the current thread at Slack ts 1798501879.103389. This is substantive sponsor investigation in the persistent-goal window; the original one-shot FIOO-001 job 45e8ba40-ae71-4248-9945-df21b6fa3f88 remains attempt-level UNKNOWN (prior QUEUED; later Job not found), not a duplicate lock.

### Confirmed Developer API route for both model families

- Gemini 3.1 Flash-Lite and Gemini 3.5 Flash-Lite model cards explicitly list Function Calling support on Gemini Developer API: https://ai.google.dev/gemini-api/docs/models/gemini-3.1-flash-lite and https://ai.google.dev/gemini-api/docs/models/gemini-3.5-flash-lite.
- Important Gemma route correction: current official Google Gemma docs in google-gemma/docs explicitly document hosted Gemma 4 via the Gemini Developer API: model IDs `gemma-4-31b-it` and `gemma-4-26b-a4b-it`; Google AI Studio Gemini API key; Python `google.genai.Client()`; `client.models.generate_content(...)`; REST endpoint `generativelanguage.googleapis.com/v1beta/models/{model}:generateContent`; and `response.function_calls` carrying function name, ID and args. Sources: https://gemma.ai/deployment/gemini-api/ and https://github.com/google-gemma/docs/blob/main/docs/deployment/gemini-api.md.
- Therefore Gemini and Gemma can share the existing Developer API transport and the existing GoogleAIClient/controller ledger. Cloud MaaS model ID `gemma-4-26b-a4b-it-maas` is a distinct optional route, not a prerequisite. Its Cloud API/IAM/ADC/Billing prerequisites must not be added to the baseline Developer API path. Google Cloud MaaS docs: https://docs.cloud.google.com/gemini/platform/models/maas/capabilities/function-calling.
- Source inspection of `GoogleAIClient._call_provider` confirms the default current SDK branch constructs `google.genai.Client(api_key=...)` and calls `aio.models.generate_content`; there is no `vertexai=True`, Cloud project/location or MaaS Chat Completions transport in that client. The existing ledger remains `google_ai_reserve → google_ai_mark_sent → provider → google_ai_finalize`, requiring `google_ai_project_model_atomic_v1` and `rolling_60s_pacific_day_v2`.
- This route proof establishes compatible provider capability and the source-level default transport. It does NOT prove that current RunCoveer has these model IDs selected, that each alias is active, or that its live quota/accounting policy currently admits every model.

### Live runtime and credential-evidence boundary

- `events-bot-new/AGENTS.md` on main identifies production as RunCoveer and its environment file as `/opt/runcoveer/events/.env.production`; Fly is retired, so `fly.toml` is not production route evidence.
- The DevCoveer local `product_env` presence probe for the six alias names failed because `/home/dev/projects/events-bot-new/.env` does not exist. The corresponding `operator_env` query was denied by the exact key allowlist. No key value was read or emitted. This does not contradict the owner's confirmation that six aliases exist in the shared environment.
- The canonical migrations already map all six alias names to six distinct quota scopes and specify model caps. That is repository policy/history, not proof of current live Supabase rows, RunCoveer environment aliases, active model overrides or recent controller accounting.
- Current production alias → quota-scope → is_active → model/cap/usage mapping remains UNKNOWN because no safe redacted production-controller metadata surface was available in this window. Do not read or print `.env.production`, do not request new keys, and do not infer active eligibility from migrations or legacy Fly config.

### Existing code defect and current task boundary

The source-level defect remains the child task's exact scope: the current text extractor drops provider function-call parts; a tool-only response reaches the empty-text error path. FIOO-002 preserves structured GenerateContent function-call data while maintaining the legacy text+UsageInfo tuple. That alone does not execute the RKB CLI or prove same-turn passage/source IDs. The later Google adapters must use the same provider-neutral CLI and return the actual Dataset-backed passages, source IDs, locators and provenance to the initiating model turn.

### Hypothesis / counterargument / cheapest next discriminator

Hypothesis now supported: Gemini 3.1/3.5 Flash-Lite and Gemma 4 26B/31B can all use one Gemini Developer API client path with the six-key shared controller; no MaaS-only route is required. Strongest counterargument: current RunCoveer configuration/controller rows may override or disallow an otherwise compatible model. Cheapest discriminator: obtain a controller-owned redacted metadata read for alias name, quota_scope, is_active, active model override, effective model caps and recent usage/accounting counters from the production RunCoveer controller, without exposing environment values. No provider request, spend, secret read, source edit or DB write occurred.

FIOO-001 remains IN_PROGRESS. Closure still requires live controller metadata and, after PG Dataset/CLI readiness, same-turn Gemini and Gemma tool calls returning actual Dataset-backed passages/source IDs. Sponsor result Slack: https://mira-projects.slack.com/archives/C0C8RT9JB2P/p1798502401671129?thread_ts=1798468236.395289.


## Linked supporting implementation — RKB-FIOO-003

Canonical child packet: [RKB-FIOO-003 — native Gemini/Gemma function-call loop to shared RKB CLI](RKB-FIOO-003-gemini-gemma-native-cli-tool-turn.md).

The new child owns only the product-side, mock-first same-turn function handler in rkb-comment. It depends on the shared CLI in PR #6 and the structured GenerateContent client from FIOO-002. Additional hard requirement identified during sponsor review: preserve and resend the original provider-native candidate Content, including Gemini 3 thoughtSignature metadata, as an opaque transient value. The current draft FIOO-002 response shape (name/args/id only) does not yet satisfy that continuation contract; the child must fail closed before CLI execution until candidate_content is available. The FIOO-002 executor/repository/PR/controller remain outside this child’s write scope. Task status is READY pending its separate task-specific one-shot dispatch.


## Current child dispatch — RKB-FIOO-003 — 2026-12-29

- Child packet: RKB-FIOO-003-gemini-gemma-native-cli-tool-turn.md.
- Problem Key: inference.gemini-gemma.native-rkb-cli-tool-turn.
- Status: DISPATCHED; exact request rkb-fioo003-native-gemini-cli-mayak-20261229-0130; Launcher job a9008540-7ceb-4999-9195-54e0d3dd6855; Маяк/desktop; initial QUEUED, execution not_started, chat_id not yet returned.
- Scope: only a native mock-first same-turn function-call adapter and focused test in rkb-comment, reusing PR #6 shared CLI and injected GoogleAIClient.
- Critical extension to the parent acceptance: the Google function-call roundtrip must preserve the original provider-native candidate Content, including Gemini 3 thoughtSignature metadata, exactly. Current draft PR #1168 does not yet expose this object; its current name/args/id result is insufficient for a safe Gemini 3 turn. Child must fail closed before CLI process creation if opaque candidate_content is unavailable.
- The FIOO-003 executor must not change events-bot-new, PR #1168, GoogleAIClient source, provider controller, secrets or the active parser executor's worktree. FIOO sponsor remains responsible for coordinating the candidate_content interface and acceptance.
- This child is mock/contract implementation only; it does not prove live controller eligibility, latest-Dataset-backed retrieval or a real Gemini/Gemma provider call. Parent RKB-FIOO-001 remains IN_PROGRESS.


### RKB-FIOO-003 delivery readback — 2026-12-29T01:33Z

- Child Launcher job a9008540-7ceb-4999-9195-54e0d3dd6855 is SENT/model-started in chat 6b330dd7-1de4-83eb-844d-89fcca6905b0 at 2026-12-29T01:33:23.705Z, on Маяк/desktop.
- Child registry remains DISPATCHED pending its own task-specific Slack claim; no FIOO role claim is inferred.
- PR #6 shared CLI branch was synced after dispatch. The exact branch head for the adapter executor is now daddeae19ee4548c28427ccb52f0b16b901e64c0, current main 941996ef769e1174eb86d2d6ef81fadd2f435f87; compare 15 ahead / 0 behind, exactly the same three shared CLI paths. Re-read before creating the isolated adapter branch.


### RKB-FIOO-003 shared CLI base refresh — 2026-12-29T01:38Z

- The PR #6 branch was synchronized to latest main after task/worklog records: exact current CLI branch head observed before this packet/index commit is 7cf79f771d1f030bac838d36fda85870ff92f9b3.
- PR #6 base was main@dacab9e11d531cca57f2e950ce18bd531edca575; compare 16 ahead / 0 behind; exactly 3 unchanged source/test/fixture paths; PR open/draft/unmerged and mergeable.
- FIOO-003 has SENT/model-started chat 6b330dd7-1de4-83eb-844d-89fcca6905b0; exact job a9008540-7ceb-4999-9195-54e0d3dd6855. It remains DISPATCHED pending the executor's own task-specific Slack claim.


### Sponsor source review — 2026-12-30 — default-main provider route and remaining PG-Lab discriminator

This is a FIOO sponsor evidence update for parent RKB-FIOO-001, not a child task dispatch, not a provider request, and not a lifecycle transition. The parent remains IN_PROGRESS.

**Exact current source pins**
- onedayonemasterpiece/events-bot-new/main google_ai/client.py blob: 93307d8ccc74fb278dc65f4bb7b862590fb2f156. The current _call_provider uses google.genai.Client(api_key=...) and client.aio.models.generate_content(...); it does not set enterprise=True, vertexai=True, GCP project or location. This is source-level evidence for the Gemini Developer API/AI Studio client path in this source version, not proof of which provider route or model is configured in PG Lab kernel 155273942.
- The same default-main tree's google_ai/secrets.py blob is fbc47f15fc1eacabc80c8a648c5f3960d74b1376; google_ai/limiter_supabase.py blob is 7d54d8a01ff49861bab333bf1274ba492b2c82de. These are existing reusable SecretsProvider and strict shared Supabase limiter mechanisms. Their presence in the repository does not establish that the package, secure inputs, alias map or dedicated limiter configuration are present in PG Lab.
- events-bot-new PR #1168 remains OPEN / non-draft / UNMERGED at 031f01209aec17aece040649bc975f844946e3bb. Its current google_ai/client.py blob is dba3f62b5441fefd5b61a6a83a2139daf1c61472 and test blob is 0eb00f98244c8a35bb2af32051bf2124889f9871. Exact-head test receipt: pytest -q tests/test_google_ai_client.py — 88 passed in 1.73s, exit 0, operation op_2aa0c22222e7ba611aefa414. The change preserves the legacy public signature/tuple while exposing structured function calls and original candidate Content identity. This is mock/code evidence only; no live provider call.
- RKB rkb-comment PR #8 remains OPEN / DRAFT / UNMERGED at cd0c9384d60f316c5a47a7f4188ad3d590198951. Its handler's source boundary is a local adjacent rkb_pg_search_cli.py subprocess using JSONL query/source_ids/invocation_id and correlated invocation IDs, so the native Gemini/Gemma caller/handler and CLI must coexist in the Dataset-bearing PG-Lab runtime. Existing mock receipt (5 passed) belongs to historical task commit 20274794d2bd88f649a4f672c9a96680cc46d3dd, operation op_3e486cb474e895d5a2be3ed4; the current branch head was source-read but not retested in this window.
- The only accepted PG data plane remains kernel 155273942 with latest Dataset and read-only PostgreSQL; PG-001 evidence is 3 RU/DE/EN queries and 9 real passages. Existing OpenCode same-turn receipt remains d760c931c246312264b11ab1129bdd7532e93d0a98839ad71b82f17daf99876b, passage c44b4edc-c544-5fe9-9d42-ad578af43485, source/document 3b415103-a921-4008-b5d6-b0d418b06588, pages 309/317; preserve result_incomplete=true.

**Model and provider distinction**
- Current main source contains Gemini model-chain references such as gemini-3.1-flash-lite and repository examples of Gemma 4 models, but these references are from other consumers/features. They do not prove the configured RKB Gemini/Gemma model IDs, provider route, function-call support, key aliases or policy eligibility in PG Lab. Historical candidates gemini-3.5-flash-lite and gemma-4-26b-a4b-it must not be treated as validated current selections.
- Owner-confirmed six provider keys remain an existing controller-managed resource. No key value was read, copied or emitted. No new key is requested. Provider × key alias × model × task attempt evidence, controller accounting, current caps/usage and actual same-turn source evidence remain absent for the RKB PG-Lab path.
- Current top-level product acceptance continues to require exactly three callers: native OpenCode, standard Gemini GenerateContent and hosted Gemma GenerateContent. Gemini Live is optional.

**Discriminating result and boundary**
- The existing official PG-Lab outputs/logs confirm Dataset mount, PostgreSQL 17.11 read-only, shared CLI and OpenCode result, but contain no Gemini/Gemma runtime receipt.
- Prior Kaggle MCP reads of the existing small PG-Lab receipts returned Permission 'kernels.get' was denied. The prior official DevCoveer CLI output attempt failed locally before returning bytes with [Errno 122] Disk quota exceeded; this is not a Kaggle-runtime failure and no retry/storage inspection is justified.
- The original RKB-FIOO-005 executor remains job 2e569ced-f201-41a6-9fa3-f2f5a12a605d / chat 6b340d64-66d4-83eb-9e56-1ba9dca2972f, SENT / execution=unconfirmed; no executor task claim or terminal result exists. Preserve DISPATCHED; do not resend, continue or issue another read-reply/reconcile.
- The cheapest remaining discriminator is an already-existing, owner-provided redacted PG-Lab runtime/config receipt showing only google_ai importability, secure-input presence, alias names/presence flags and dedicated-controller readiness, OR explicit owner authorization to read the already-existing small output receipts through the current kernels.get surface. No raw secrets, provider request/reservation, ACL change or alternate transport.
- Until that discriminator is available, no provider send is justified. Next action is to obtain that existing sanitized evidence/authorization, then validate the exact controller-configured Gemini and hosted Gemma routes and independently produce live Dataset-backed same-turn receipts. No new adapter/controller/bridge or code child is justified by this source review alone.

No provider request/reservation/spend, secret read, controller/ACL mutation, Kaggle/Notebook/Dataset/DB/SQL mutation, VK write, PR merge or deployment occurred in this update. Overall goal_done=false.



## Sponsor role review — 2026-12-30T01:56Z — current provider PR/CI and live runtime discriminator

- Window/job: `41ffa84c-80f2-4f79-a4ec-05d34ba9484f`; ROLE REVIEW; FIOO only; Маяк/`desktop`. START and parent task claim in compact Slack thread at `1798595761.749679`.
- Role audit: Global Driver relinquished at `1798595345.138839` and was not taken; PG Steward relinquished at `1798594552.818499` and was not taken; FIOO last relinquished at `1798594077.575139` and was taken by this window; FQO remained unheld after `1798590847.418019`. Main `154177798` remains BLOCKED/not RUN-READY; PG Lab `155273942` Dataset→read-only PostgreSQL→shared CLI/OpenCode acceptance remains the existing accepted baseline. No other role was taken.
- Canonical registry: `IMPLEMENTATION_TASKS.md` main blob `70e59de18b9fcf1ca0feca34f8604e6b1c0a9fc8`; no actionable READY implementation row. `RKB-FIOO-005` remains DISPATCHED/UNKNOWN, original job `2e569ced-f201-41a6-9fa3-f2f5a12a605d` / chat `6b340d64-66d4-83eb-9e56-1ba9dca2972f`; no resend, continue, new read-reply/reconcile, or lifecycle transition. Parent `RKB-FIOO-001` remains IN_PROGRESS; sponsor accountability taken over, not child-executor ownership.
- Fresh GitHub readback: RKB PR #8 remains OPEN/DRAFT/UNMERGED, head `cd0c9384d60f316c5a47a7f4188ad3d590198951`, base `chatgpt/rkb-pg-cli-source-main-20261229`; no workflow runs returned for this head. Events-bot-new PR #1168 remains OPEN/non-draft/UNMERGED, head `031f01209aec17aece040649bc975f844946e3bb`, base `main` at `cb37b77d72b7c6f6d935bf9b63dfa0e515362c04`; changed paths are exactly `CHANGELOG.md`, `docs/features/llm-gateway/README.md`, `google_ai/client.py`, and `tests/test_google_ai_client.py`.
- Exact PR #1168 workflow run `52646196776`: `Static collections quality E2E` `52646196667` succeeded; `python-ci` job `162919991331` failed only at repo-wide `audit_google_ai_provider_paths.py` after 626 tests passed in 80.13s. Audit summary: approved_gateway=10, approved_dependency_probe=3, allowlisted_debt=0, unapproved=18, unreadable_files=0. All 18 hits are confined to two unchanged files outside the PR diff: nine in `kaggle/GuideExcursionsMonitor/guide_excursions_monitor.ipynb` and nine in `kaggle/TelegramMonitor/telegram_monitor.ipynb`. This is a repository-wide audit failure on unrelated Notebook code, not a failing GoogleAIClient test; however, no exact-base audit run was available, so do not claim a green or independently reproduced base baseline. Do not expand this RKB provider task into edits of unrelated Kaggle consumers.
- Remaining core P0 blocker is still the exact PG-Lab runtime/config discriminator: `google_ai` importability, secure-input presence, alias names/presence flags, dedicated shared-controller readiness, configured Gemini/Gemma model route and policy eligibility inside kernel `155273942` remain UNKNOWN. Current code topology (native Gemini/Gemma handler → existing GoogleAIClient/controller → adjacent local shared RKB CLI) is source-supported, but source/CI does not prove deployment or a live same-turn result. Previous `kernels.get` denial and previous Launcher read/reconcile failures remain attempt-level evidence; do not retry them.
- Next valid step: obtain the existing redacted PG-Lab runtime/controller receipt with only importability, presence flags, alias names and controller/model eligibility; alternatively obtain explicit owner authorization for the already-existing `kernels.get` read surface (authorization does not guarantee the connector will permit it). Then verify standard Gemini and hosted Gemma through the existing controller and capture independent latest-Dataset-backed same-turn receipts. No new adapter/controller/transport or implementation child is justified by this review alone.
- No code/Notebook/Dataset/DB/SQL/provider/controller/credential/ACL/VK/PR/merge/deployment mutation; no provider request, reservation or spend; no tests run in this window. `goal_done=false`.


---

## Sponsor source/runtime contract update — 2026-12-30T02:20:53.692Z — exact existing GoogleAIClient factory pinned

This is a FIOO sponsor evidence update, not a lifecycle transition or provider request. Parent remains IN_PROGRESS. No implementation child is justified by this finding.

### Fresh default-main source pins (read-only upstream dependency inspection)

Repository: `onedayonemasterpiece/events-bot-new`, default branch `main`.

- `region_talk_llm_runtime.py`, blob `6f54af9a68391abb227543f375b80617b9126d49`, lines 300–338: `build_supabase_rest_client()` calls the existing `build_google_ai_limiter_supabase_client(..., require_configured=True)` with a REST client factory; `build_google_ai_client()` constructs `GoogleAIClient` with that client and `SecretsProvider()`, supplies the consumer and caller-provided `default_env_var_name`, uses only the configured account alias names `GOOGLE_API_LOCALNAME_REGION_TALK` / `GOOGLE_API_LOCALNAME`, configures the model from `REGION_TALK_LLM_MODEL` or the existing constant, and explicitly disables reserve/local-limiter fallback flags (lines 331–333).
- `google_ai/client.py`, blob `93307d8ccc74fb278dc65f4bb7b862590fb2f156`, lines 2981–2985: current SDK branch invokes `gen_client.aio.models.generate_content(...)`. The source-level transport is the Gemini Developer API client path previously pinned; this is not evidence of the PG-Lab configured model or eligibility.
- `google_ai/secrets.py`, blob `fbc47f15fc1eacabc80c8a648c5f3960d74b1376`, lines 4–6, 24 and 116–124: existing `SecretsProvider` resolution order is environment, Kaggle Secrets, then encrypted private Dataset bundle. No value or decrypted material was read.
- `google_ai/limiter_supabase.py`, blob `7d54d8a01ff49861bab333bf1274ba492b2c82de`, lines 48–56 and 80–93: the existing helper has a `require_configured` mode and fails closed when dedicated limiter configuration is absent; the source does not prove live PG-Lab values or active database policy.

### Decision, competing hypothesis and exact boundary

- **Supported H1 refinement:** the existing provider client already has a code-supported construction pattern for a native handler co-located with the shared CLI: `GoogleAIClient` + `SecretsProvider` + dedicated Supabase limiter, with no local limiter fallback. The provider model call can remain outbound through the existing Developer API route while the handler invokes the adjacent CLI in the Dataset-bearing Kaggle process.
- **Strongest counterargument:** this factory belongs to an existing sibling consumer. It does not prove that kernel `155273942` has the `google_ai` package/imports, required secure inputs, the six alias names/presence, the dedicated limiter pair/contract, the exact Gemini and hosted-Gemma model settings, or policy eligibility/available quota.
- **Cheapest discriminator:** an already-existing, safe redacted PG-Lab runtime/config receipt showing only package importability, secure-input presence, alias names/presence flags, dedicated limiter readiness, configured models and active eligibility. Do not retry the earlier denied `kernels.get` read or the earlier failed local output download; do not use an alternate transport or inspect DevCoveer/production secret stores.
- **Task disposition:** keep `RKB-FIOO-001` IN_PROGRESS and `RKB-FIOO-005` DISPATCHED/UNKNOWN. The exact child attempt remains request `rkb-fioo005-provider-runtime-topology-20261229-2139-01`, job `2e569ced-f201-41a6-9fa3-f2f5a12a605d`, chat `6b340d64-66d4-83eb-9e56-1ba9dca2972f`; no resend, continuation, read-reply, reconciliation or lifecycle edit occurred in this window. Parent remains sponsor-owned.
- **Acceptance remains open:** no live Gemini or hosted-Gemma model-originated function call, no actual latest-Dataset-backed passage/source ID returned in those model turns. OpenCode and PG v25 remain the accepted baseline; Gemini Live is optional. No provider request/reservation/spend, raw credential access, source/Notebook/Dataset/DB/SQL/controller/ACL/VK/PR/merge/deployment mutation or test was performed.

Window: Launcher job `c610794c-05b6-4e49-9524-3ea638a1e616`; role claim Slack `1798597106.340329`; CHANGE START Slack `1798597221.669569`. `goal_done=false`.


### Window closeout — 2026-12-30T02:21:46.288Z

- Exact `[FIOO RESULT / HANDOFF / RELINQUISH]` Slack message ts: `1798597291.233839`.
- FIOO relinquished without successor at close. Only FIOO was held in this window; Global Driver, PG Steward and FQO scopes remained separate.
- Documentation evidence commit: `5e26def4d35a3f91aa93784d37e0d68386d3400f`; default `main` ref read back at that exact SHA. Three-path fetch-back verified. No executable implementation, tests, provider request or runtime operation.
- Parent `RKB-FIOO-001` remains IN_PROGRESS; child `RKB-FIOO-005` remains DISPATCHED/UNKNOWN. Overall product acceptance remains open; `goal_done=false`.


## Sponsor result — 2026-12-30T02:32:24Z — exact-head mock regression verified; PG-Lab live runtime still UNKNOWN

- Launcher window/job: `86ecff8a-05cf-4076-9155-10fbc961db0d`; FIOO-only sponsor/task claim Slack `1798597719.250699`; [CHANGE START] Slack `1798597944.551449`.
- Canonical target remains `RKB-FIOO-001` IN_PROGRESS. No registry lifecycle transition. Child `RKB-FIOO-005` remains DISPATCHED/UNKNOWN, request `rkb-fioo005-provider-runtime-topology-20261229-2139-01`, job `2e569ced-f201-41a6-9fa3-f2f5a12a605d`, chat `6b340d64-66d4-83eb-9e56-1ba9dca2972f`; no resend, continuation, read-reply or reconciliation.
- Fresh isolated exact-head regression of the existing RKB Gemini/Gemma native handler: PR #8 `onedayonemasterpiece/rkb-comment`, OPEN/DRAFT/UNMERGED, HEAD `cd0c9384d60f316c5a47a7f4188ad3d590198951`. Handoff `src_8ae43695e1c6b2509504b39b`, project selector `handoff:src_8ae43695e1c6b2509504b39b`, exact base, clean workspace digest `1a1bc1204e50d15f429ff9aad9ef00b64f19e213ede37c736cc72e6d92d7d1d3`. Handler file SHA-256 `a0b95917da5cf5d6866b3268a1e3dc3272c6ab8aa628f69c0056c1aef2899829`; focused test file SHA-256 `8871fe05954816e8fa8e4fc4f3a209d3d04679f5841c9387449a2922fe11508e`. Command `pytest -q tests/test_rkb_googleai_rkb_cli_tool_turn.py --disable-warnings`, executable `/usr/bin/python3`, exit 0, **5 passed in 0.15s**, operation `op_ce6251e2e98e40b7cdfb6968`.
- Provider-client dependency: PR #1168 in `onedayonemasterpiece/events-bot-new` remains OPEN/non-draft/UNMERGED, exact HEAD `031f01209aec17aece040649bc975f844946e3bb`. Its recorded exact-head focused client suite is **88 passed**; associated workflow run `52646196776` is FAILURE on this same SHA, after the test job completed, due repo-wide provider-path audit findings (18 unapproved references in two unchanged Kaggle notebook files outside the PR diff). Do not claim CI green, merge or deploy. This confirms the structured candidate-Content contract is present in the PR candidate, not deployed mainline.
- Interpretation: the mock-first provider handler and structured client contracts both have current source/test evidence. They still do not establish that PG Lab kernel `155273942` has the required `google_ai` runtime, secure-input/alias presence, dedicated shared-controller readiness, configured Gemini/Gemma model routes or active policy/quota eligibility. The real same-turn Dataset-backed Gemini and hosted-Gemma responses remain absent.
- Hypothesis: the documented H1 co-located Kaggle process can satisfy direct CLI invocation while the existing GoogleAIClient uses its shared controller. Strongest counterargument: the exact PG-Lab runtime configuration is still UNKNOWN; tests here mock provider transport and CLI, and sibling consumer precedent is not runtime proof for this kernel.
- Next discriminator: an already-existing safe redacted PG-Lab runtime/controller receipt showing importability, secure-input presence, alias names/presence flags, dedicated limiter readiness, configured models and active eligibility; alternatively, explicit owner authorization to use the already-existing `kernels.get` read surface for that existing small receipt. Prior denied read and local output-download failure are closed attempts; no retry or alternate transport.
- Safety: no provider request/reservation/spend, secret-value read, controller/ACL change, PG Lab/Main Notebook, Dataset, database, SQL, Kaggle, VK, PR merge or deployment mutation. Net production LOC 0; no flags, retries, gates, services, bridges or new implementation task added. Overall `goal_done=false`.


## Sponsor result — 2026-12-30 — P0 blocked on owner-authorized PG-Lab runtime evidence

- **Current window:** Launcher job `a31c4cbd-acb2-480d-8248-026a2a9c7dfc`; lane `comments`; device Маяк/`desktop`; TASK. FIOO-only role/task claim Slack `1798620791.992119`; [CHANGE START] Slack `1798620816.159549`.
- **Role audit:** Global Driver last relinquished at `1798595345.138839`; PG Steward at `1798594609.766149`; FIOO at `1798598002.418499`; FQO at `1798590847.418019`. This window takes only FIOO sponsor/result-owner. Main kernel `154177798`, PG Lab kernel `155273942`/Dataset/DB/Notebook and UR-025 scopes are not taken.
- **Lifecycle:** parent `RKB-FIOO-001` changes `IN_PROGRESS → BLOCKED` because its next discriminating action requires an owner-provided safe redacted PG-Lab runtime/controller receipt or explicit authority for the already-existing read surface. Child `RKB-FIOO-005` remains `DISPATCHED/UNKNOWN`: request `rkb-fioo005-provider-runtime-topology-20261229-2139-01`, job `2e569ced-f201-41a6-9fa3-f2f5a12a605d`, chat `6b340d64-66d4-83eb-9e56-1ba9dca2972f`. No resend, continuation, read-reply, reconciliation or lifecycle edit to the child.
- **Evidence preserved:** RKB PR #8 exact-head handler mock test: `pytest -q tests/test_rkb_googleai_rkb_cli_tool_turn.py --disable-warnings`, exit 0, 5 passed in 0.15s, operation `op_ce6251e2e98e40b7cdfb6968`, HEAD `cd0c9384d60f316c5a47a7f4188ad3d590198951`. events-bot-new PR #1168 exact-head Google client tests: 88 passed at `031f01209aec17aece040649bc975f844946e3bb`; workflow `52646196776` remains FAILURE due 18 repository audit hits in two unchanged notebooks outside the PR diff. Neither candidate proves live model execution or same-turn Dataset-backed evidence.
- **Product boundary:** PG-001 and PG Lab OpenCode are accepted baselines; standard Gemini and hosted Gemma same-turn real passages/source IDs are still missing. Gemini Live is optional. Required three callers remain OpenCode, standard Gemini GenerateContent and hosted Gemma GenerateContent.
- **Hypothesis / counterargument:** source topology supports native handlers co-located inside PG Lab, existing GoogleAIClient/controller for provider inference, and adjacent local CLI for Dataset-backed read-only search. Strongest counterargument is that the exact PG-Lab kernel still has no verified Google AI package importability, secure-input/alias presence, strict limiter readiness, configured models or active policy/quota eligibility.
- **Exact owner input:** provide the existing safe redacted PG-Lab runtime/controller receipt containing only package importability, secure-input presence, alias names/presence flags, dedicated limiter readiness, Gemini/Gemma model configuration and active eligibility; **or** explicitly authorize use of the already-existing kernels.get read surface for that existing small redacted receipt. The previous kernels.get permission denial and local output-download disk-quota failure are closed attempts. Do not retry them, inspect raw secret values, use alternate transports, or send a provider request merely to probe configuration.
- **Next executable action after input:** independently verify standard Gemini and hosted Gemma through the existing shared controller + shared RKB CLI, each returning actual latest-Dataset-backed passages/source IDs/locators/provenance in its own model turn. No controller bypass or new transport.
- **Safety:** no provider request/reservation/spend, secret-value read, controller/ACL mutation, source/Notebook/Dataset/DB/SQL/Kaggle/VK/PR/merge/deployment change. Net production LOC 0; documentation lifecycle only. No tests because no executable artifact changed. `goal_done=false`.


## Sponsor evidence update — 2026-12-30T09:05Z — owner confirms keys; local redacted config probe unavailable

This is a sponsor evidence update for the existing Problem Key. It does not change the task lifecycle or authorize a new transport.

- **Owner instruction in current persistent-goal window:** the six provider keys already exist in `.env`; use them only through the existing shared rate-limit/controller path and its configured accounting/limits. Do not request new keys, report credentials missing, inspect or disclose raw values, bypass the controller, or invent a second limiter.
- **Existing source mechanism (read-only, sibling repository):** `events-bot-new/main` `region_talk_llm_runtime.py` blob `6f54af9a68391abb227543f375b80617b9126d49` constructs `GoogleAIClient` with `SecretsProvider` and `build_google_ai_limiter_supabase_client(require_configured=True)`, then disables reserve/local limiter fallbacks. Supporting source blobs: `google_ai/client.py` `93307d8ccc74fb278dc65f4bb7b862590fb2f156`; `google_ai/limiter_supabase.py` `7d54d8a01ff49861bab333bf1274ba492b2c82de`; `google_ai/secrets.py` `fbc47f15fc1eacabc80c8a648c5f3960d74b1376`. This confirms that the existing shared controller/secret-provider mechanism is implemented; it does not prove that PG Lab kernel `155273942` has the package or configuration.
- **Adjacent-consumer model evidence, not RKB runtime config:** `events-bot-new/main` `kaggle/TelegramMonitor/telegram_monitor.py` blob `c0d1129978ef8d3804b422e08494f66b67e0b26e` defaults that separate consumer to `models/gemma-4-31b-it` with Gemini 3.5 Flash-Lite fallback; its default alias is `GOOGLE_API_KEY3` and account alias `GOOGLE_API_LOCALNAME3`. `region_talk_llm_runtime.py` defaults its separate consumer to `gemini-3.5-flash-lite` with `gemini-3.1-flash-lite` fallback. These are source defaults for different consumers only. Do not infer PG Lab's active Gemini/Gemma model, alias mapping, route or policy from them.
- **Safe local configuration probe:** DevCoveer host inventory for `events-bot-new` exposed `operator_env` and `product_env` config-presence sources. The `product_env` presence probe failed before reading any values because `/home/dev/projects/events-bot-new/.env` does not exist. The `operator_env` presence probe was denied because one or more requested keys are not allowlisted. `rkb-comment` host inventory exposes no configured safe config-presence source. No raw environment values, secret values or secret-derived strings were read or emitted. These local DevCoveer results do **not** establish whether PG Lab Kaggle runtime inputs are present or absent.
- **Workspace preservation:** the selected local `rkb-comment` checkout was `chatgpt/rkb-main004-opencode-fixture-backed-adapter` at HEAD `fade449786267f5f3a89d6b2dc627755f3076991`, with no staged/unstaged changes and numerous existing untracked runtime/readback artifacts. No file was written, cleaned, stashed, reset or switched.
- **Provider integration candidates:** RKB PR #8 remains OPEN/DRAFT/UNMERGED at `cd0c9384d60f316c5a47a7f4188ad3d590198951`; events-bot-new PR #1168 remains OPEN/non-draft/UNMERGED at `031f01209aec17aece040649bc975f844946e3bb`. Their code/mock coverage is not a live provider request and does not prove a Dataset-backed same-turn result.
- **Current disposition:** the owner instruction supersedes any claim that new keys are needed. The remaining blocker is specifically a safe, existing PG-Lab runtime/controller receipt (importability, secure-input presence, alias names/presence flags, dedicated limiter readiness, configured Gemini/Gemma models and active eligibility) or explicit authorization to use the already-existing `kernels.get` read surface for that small redacted receipt. The previous denied `kernels.get` call remains closed; no alternate route is introduced. Parent remains `BLOCKED`; child `RKB-FIOO-005` remains `DISPATCHED/UNKNOWN` and is not resent, continued or re-read.
- **No provider/runtime side effect:** no provider request, reservation, inference spend, raw credential access, controller/ACL mutation, Kaggle/Notebook/Dataset/DB/SQL mutation, VK write, PR merge or deployment occurred. Net production LOC 0; no test was needed because no executable artifact changed. `goal_done=false`.
- **Next action once the existing runtime receipt/read authority is available:** use the configured shared controller for a standard Gemini and hosted Gemma native function-call turn, each invoking the one shared RKB CLI and returning actual latest-Dataset-backed passages/source IDs/locators/provenance to its own same model turn. Do not copy adjacent-consumer defaults or add another retrieval/controller/transport path.


## Reverse-planned runtime successor — 2026-12-30

FIOO-008 is registered as the conditional live runtime child. It depends on this parent's PG-Lab-specific safe runtime/controller eligibility and FIOO-005's exact co-location topology. FIOO-008 must prove separate Gemini and hosted Gemma native same-turn calls through the existing shared controller and local shared RKB CLI with actual latest-Dataset passages/source IDs in PG Lab kernel 155273942. Official Kaggle push/run, in-Kaggle debugging and independent readback are mandatory.


## Sponsor evidence update — 2026-12-30T09:38Z — current adapter PRs, fresh CI failure classification, and FIOO-005 execution

This is a FIOO sponsor evidence update to the existing Problem Key. It does not change the parent lifecycle or authorize provider inference, Kaggle mutation, a new transport, or PR merge/deployment.

### Ownership and exact child delivery

- Sponsor window/job: `14b0da35-ebac-44b8-9bd6-54e9ea414cb8`; FIOO-only role claim in the active Slack thread at `1798623323.936179`. Global Driver's root-task dispatch work remains disjoint; no Global Driver, PG Steward or FQO role was claimed.
- Child `RKB-FIOO-005`: request `rkb-fioo005-provider-runtime-topology-retry-20261230-01`; Launcher job `925de682-7741-4136-856e-ab464f2ac698`; delivered `SENT`; chat `6b34d09c-5b60-83eb-a45a-b2afab5275ae`; `model_started_at=2026-12-30T09:36:42.810Z`; execution `started`. The executor's exact `[TASK CLAIM RKB-FIOO-005]` is in Slack at `1798623416.733739`. Its scope is the read-only topology investigation described in its packet. Sponsor ownership does not transfer; this window did not continue/resend/reconcile the child or write its packet/worktree.
- Child transition is supported by the exact executor claim. After that claim, the canonical `docs/operations/IMPLEMENTATION_TASKS.md` row was atomically transitioned from `DISPATCHED` to `IN_PROGRESS` on default `main`: commit `63dec2b36e780fcf87b6ed0972df623b70040c35`, new index blob `8ccf07b68224e599f782b74675da0410403a373a`. This is not completion; the executor is still investigating.

### Fresh exact-head provider integration evidence

1. **RKB Comments PR #8 (FIOO-003 adapter):** latest GitHub metadata read at head `cd0c9384d60f316c5a47a7f4188ad3d590198951`, base branch `chatgpt/rkb-pg-cli-source-main-20261229` at `9c8c9a4f1dcce21875135d67cdfe8fe6883e375b`; OPEN, DRAFT, unmerged. GitHub currently reports 12 changed paths and 300 commits (+3368/-16), not the original two-file snapshot. It remains a stacked candidate on the PG CLI branch, not a change integrated into default `main`. Its body reports the focused mock suite `5 passed` (operation `op_3e486cb474e895d5a2be3ed4`). This confirms the mock contract only; no live Gemini/Gemma request or Dataset-backed same-turn result.
2. **events-bot-new PR #1168 (FIOO-002/004 structured client):** latest head `031f01209aec17aece040649bc975f844946e3bb`, base `main@cb37b77d72b7c6f6d935bf9b63dfa0e515362c04`; OPEN, non-draft, unmerged; exactly four changed paths (`google_ai/client.py`, its focused test, gateway README and changelog). Its description records exact-head `pytest -q tests/test_google_ai_client.py` = 88 passed; this is mock/code-contract evidence, not live inference.
3. **New CI run on that exact head:** workflow run `52646196776` completed FAILURE. `python-ci` job `162919991331` failed at step 11, `Enforce shared Google AI limiter contracts`. Before that gate, `Run incident regression tests` completed with `626 passed in 80.13s`. The failing audit scanned 1,268 files and reported `unapproved=18`, all 18 hits in two notebook paths: `kaggle/GuideExcursionsMonitor/guide_excursions_monitor.ipynb` and `kaggle/TelegramMonitor/telegram_monitor.ipynb`. Neither notebook is among PR #1168's four changed paths. The failure is therefore outside this PR's diff; without an exact-base audit run, do not claim whether the findings predate the PR. No out-of-scope notebook cleanup was attempted.
4. The other jobs in run `52646196776` succeeded (`smart-update-identity-state-machine`, `static-browser-release-gate`, `guide-visual-delivery`). Separate `Static collections quality E2E` run `52646196667` also succeeded. Combined commit status API returned no individual statuses. Do not call PR #1168 repository CI green.

### Decision, dissent and exact next action

- **Supported:** source/mock topology already shows a thin Gemini/Gemma native handler can call the adjacent shared RKB CLI and return its correlated result to the same turn; the structured Google client uses the existing reserve → mark-sent → provider → finalize controller lifecycle. Sister Kaggle consumers establish a supported in-process GoogleAIClient + SecretsProvider + strict shared-limiter pattern.
- **Not proven:** exact PG Lab kernel `155273942` runtime importability, secure-input presence, alias/presence metadata, dedicated limiter readiness, configured Gemini and hosted Gemma models, active policy eligibility, and real same-turn Dataset-backed results. Owner-confirmed six keys are not a missing-credentials blocker; no raw values were accessed.
- **Strongest counterargument:** the two candidate PRs are still unmerged, and the fresh audit gate is red. But that gate's 18 hits are in two unmodified notebooks, not the four PR paths; the exact-base baseline is absent. This does not justify changing those unrelated notebooks from the FIOO sponsor window.
- **Cheapest discriminator:** let the already-started FIOO-005 executor complete its bounded source/runtime topology investigation, and obtain an already-existing safe redacted PG-Lab runtime/controller receipt or explicit owner authorization for the already-existing `kernels.get` read surface. The prior denial and local disk-quota failure remain closed; no alternative read transport, secret read, provider probe, or new permission is introduced.
- **Next product acceptance:** once runtime eligibility is proven, execute standard Gemini GenerateContent and hosted Gemma GenerateContent separately through the existing shared controller and the same RKB CLI inside PG Lab, then verify actual latest-Dataset-backed passages/source IDs/locators/provenance in each provider's own model turn.
- **No side effect in this sponsor window:** no code/Notebook/Dataset/DB/SQL/Kaggle/VK change, provider request/reservation/spend, secret read, controller/ACL mutation, PR update/merge or deployment. Net production LOC 0. No executable test was run because no source artifact changed. Parent product goal remains incomplete; `goal_done=false`.


## Executor evidence update — 2026-12-30T13:33:18Z — source/controller contract and adapter-stack qualification

This is a task-scoped, read-only source qualification for the existing Problem Key. It does not change the BLOCKED lifecycle, assert Main runtime readiness, or authorize provider inference, runtime mutation, PR integration, or deployment.

### Ownership and target boundaries

- Launcher window/job: `cf27ba56-4019-4348-bc9c-da8dfc084b25`; lane `tasks`.
- Exact task claim posted in the active thread at Slack `1798637598.567719`. The current INT-001 CHANGE START at `1798637462.822949` is a distinct Notebook/integration documentation scope and was not touched. FIOO-005's fresh claim at `1798637223.925779` owns the bounded Main `run-receipt.json` read and was not touched.
- Canonical RKB main observed at `f595bf1232b74316e17302f4d26a6c9c7cd4445c`; registry blob at selection `c93d9dac5ec3e120b27f1d0fb8da16a94111cf5d`; this packet blob at selection `1d43bc4ce4a1ddc019798567bca214cd04036908`.
- Main kernel `154177798` remains the default integrated target. PG Lab `155273942` remains a component/debug baseline only. No FIOO sponsor-role or runtime/kernel write ownership was taken.

### Source examination and decisive findings

1. **Existing provider client contract — source read.** In `events-bot-new`, base `cb37b77d72b7c6f6d935bf9b63dfa0e515362c04`, `google_ai/client.py` blob `93307d8ccc74fb278dc65f4bb7b862590fb2f156`, `google_ai/limiter_supabase.py` blob `7d54d8a01ff49861bab333bf1274ba492b2c82de`, and `google_ai/secrets.py` blob `fbc47f15fc1eacabc80c8a648c5f3960d74b1376` were read. The existing GoogleAIClient already centralizes provider requests and reservation/accounting. The structured API candidate shares the same internal request core as the legacy tuple API; a second provider client/controller is not justified by this contract.
2. **Structured function-call result — source read.** Provider PR #1168 is OPEN, non-draft, unmerged at head `031f01209aec17aece040649bc975f844946e3bb`; exact `google_ai/client.py` blob `dba3f62b5441fefd5b61a6a83a2139daf1c61472`. `generate_content_structured_async` delegates to `_generate_content_result_async` with `capture_function_calls=True`; the original text-only API continues to share that internal core. The PR description reports exact-head `pytest -q tests/test_google_ai_client.py`: 88 passed. This is mock/source evidence, not live inference or runtime acceptance.
3. **Strict shared limiter and secret-provider contract — source read.** The Supabase limiter builder requires the dedicated URL/service-key pair as an atomic configuration; partial configuration fails closed, and `require_configured=True` rejects missing configuration rather than selecting a legacy fallback. A separate existing consumer helper in `region_talk_llm_runtime.py` blob `6f54af9a68391abb227543f375b80617b9126d49` constructs `GoogleAIClient` with `SecretsProvider` and the strict limiter, then explicitly disables reserve/local-limiter fallback flags. This establishes a reusable source pattern only; it is not evidence that RKB Main has those inputs or settings. No secret values or secret-derived strings were read.
4. **RKB native adapter — source/PR read.** RKB PR #8 is OPEN, DRAFT, unmerged at head `cd0c9384d60f316c5a47a7f4188ad3d590198951`, base branch `chatgpt/rkb-pg-cli-source-main-20261229` at `9c8c9a4f1dcce21875135d67cdfe8fe6883e375b`. Its body documents a thin native Gemini/Gemma function handler over the one shared RKB CLI, original candidate Content preservation, and a bounded two-generation turn; its 5-test mock receipt is historical supporting evidence only. No new controller/transport is needed in that adapter.
5. **Current CLI integration seam — GitHub compare.** RKB PR #6 currently points to `09da12ccf41f67fffe9550505c9f4fe32f023d33`, containing exactly the three CLI/process-contract paths. Comparing current main `f595bf1232b74316e17302f4d26a6c9c7cd4445c` to that head reports `diverged`, 20 commits ahead / 575 behind, merge base `96faefd0823d789543cdd8561e7f50ad555bef13`; PR #6 remains OPEN/DRAFT and GitHub reports mergeable=false. PR #8's base `9c8c9a4f...` is 294 commits behind the PR #6 head. Therefore PR #8 is a candidate built on a stale CLI branch, not an accepted/current-main integrated runtime component. Do not automatically rebase, merge, or rewrite either PR from this investigation.
6. **Main-specific runtime gate — UNKNOWN.** The safe source pattern does not prove that Main has an importable structured client, strict limiter configuration, opaque alias-presence metadata, configured Gemini/Gemma model routes, or normal controller/policy/quota eligibility. INT-001 has the fresh Main compatibility/integration scope; FIOO-005 has the fresh output-receipt read. This window did not duplicate either action and did not inspect the receipt, runtime secrets, environment values or provider settings.

### Decision, dissent and exact next action

- **Decision:** retain the existing GoogleAIClient/shared-controller architecture and thin native adapter; do not add another limiter, controller, transport, direct-key path or retry layer. The structured API is a source-supported contract, but neither open PR is equivalent to deployed/integrated runtime acceptance.
- **Strongest counterargument:** the supporting code and focused mocks are already present, and adjacent consumer code demonstrates a strict configured shared-limiter pattern. That is insufficient because both RKB PR #8 and upstream PR #1168 remain unmerged, PR #6 is diverged from current main, and Main runtime eligibility has not been established.
- **Next executable action:** after INT-001 pins and integrates compatible Main Dataset/CLI/client inputs, obtain a safe redacted read of the existing Main controller/SecretsProvider/limiter configuration and model/alias eligibility. Only after that normal-path eligibility is evidenced, run separate standard Gemini GenerateContent and hosted Gemma GenerateContent native turns through the existing shared controller and shared CLI, with real latest-Dataset-backed passage/source IDs/locators and same-run readback.
- **Safety and side effects:** no provider request/reservation/spend; no credential/secret read; no controller/ACL mutation; no Notebook/Kaggle/Dataset/DB/SQL/VK operation; no PR update/rebase/merge; no deployment. No code or executable artifact changed, so no test was run. Production LOC delta 0. Status remains BLOCKED; product and task-goal completion remain false.


## Sponsor evidence update — 2026-12-30 — current PR #8 / CLI ancestry and same-turn provider contract

This is a FIOO sponsor/source reconciliation, not a lifecycle transition. The parent stays BLOCKED pending the integrated Main runtime and the live FIOO-008 acceptance. It supersedes the older source-trail assertion that PR #8 was hundreds of commits behind PR #6.

### Exact current source pins and ancestry

- Canonical RKB default `main` at this read: `022eb3a8e30a3e6ab8b33ea240718e9fe9a3da41`; registry blob `ffc02eedcad09e46919600415a738683553c831d`.
- RKB PR #6 (shared CLI) remains OPEN / DRAFT / UNMERGED at exact head `09da12ccf41f67fffe9550505c9f4fe32f023d33`.
- RKB PR #8 (native Gemini/Gemma turn adapter) remains OPEN / DRAFT / UNMERGED at exact head `cd0c9384d60f316c5a47a7f4188ad3d590198951`, base branch `chatgpt/rkb-pg-cli-source-main-20261229`, base SHA `9c8c9a4f1dcce21875135d67cdfe8fe6883e375b`. Its current handler blob is `7c12c54298a26e13d8ed451b8b43e4c0c7f4d8ae` (`scripts/production/rkb_googleai_rkb_cli_tool_turn.py`, 187 lines); focused test is the second adapter-specific path (252 lines).
- Exact compare PR #6 head → PR #8 head: **ahead 6 / behind 0**, exactly two added paths: the native handler and `tests/test_rkb_googleai_rkb_cli_tool_turn.py`. Thus the earlier statement that PR #8's base was 294 commits behind PR #6 is stale and is corrected here; PR #8 contains the current PR #6 CLI ancestry.
- Exact compare current Main `022eb3a8e30a3e6ab8b33ea240718e9fe9a3da41` → PR #8 head: **diverged, ahead 26 / behind 619**. The candidate stack is coherent relative to PR #6, but it is not integrated into current Main. No PR rebase, merge, branch mutation or deployment is authorized or performed by this reconciliation.
- Upstream `onedayonemasterpiece/events-bot-new` PR #1168 remains OPEN / non-draft / UNMERGED at head `031f01209aec17aece040649bc975f844946e3bb`. Exact `google_ai/client.py` blob: `dba3f62b5441fefd5b61a6a83a2139daf1c61472`.

### Same-turn call and accounting contract

The current RKB handler is a thin native Gemini/Gemma function-call adapter. It accepts the existing `GoogleAIClient.generate_content_structured_async` interface by injection; it does not instantiate a second provider SDK client or controller. For each model turn it batches independent `rkb_search` calls, invokes the adjacent shared `rkb_pg_search_cli.py` child process using the existing three-field JSONL contract (`query`, `source_ids`, `invocation_id`), correlates the result by invocation ID, forwards the original provider candidate Content unchanged, and allows one final generation with function calling disabled. The exact source pin is the current PR #8 handler blob above; historical PR body/test receipts remain mock-only.

PR #1168 adds the structured sibling API while preserving the legacy text/usage tuple method. Its structured call delegates into the same existing GoogleAIClient request core and preserves the original first-candidate SDK Content object by identity when function calls are present. The existing reserve → mark-sent → provider → finalize accounting path remains shared. This is a source contract, not proof that the candidate is merged, deployed, or callable from Main.

The new FIOO-005 producer-first result (packet blob `7d1105fd977d732697deb687ea5bf26aae0e52a9`, registry blob `ffc02eedcad09e46919600415a738683553c831d`) resolves the old request for a separate preflight/readiness receipt: the normal Gemini and hosted-Gemma turns themselves are the authoritative producer of safe `reserve_ok`, `call_ok`, usage and quota/accounting evidence. Do not make a separate test reservation, call `get_secret_pool`, inspect credential values, or add an endpoint/controller/transport. Read back only already-redacted event metadata and the provider/CLI receipts created by those ordinary product turns.

### Hypothesis, counterargument and discriminating acceptance

- **Hypothesis:** the current PR #6 CLI and PR #8 native handler form a source-compatible same-runtime path when co-located with the Dataset and injected with the already-existing shared GoogleAIClient. No additional retriever, controller, limiter or transport is needed.
- **Strongest counterargument:** source ancestry and mock tests do not establish that the exact Main runtime contains the integrated Dataset, PostgreSQL, CLI, client, existing controller configuration, eligible aliases/models or an executed same-turn callback. PR #8 and PR #1168 remain unmerged.
- **Cheapest discriminating test:** after INT-001's exact Main /39 run reaches terminal state and its same-run Dataset/PG/CLI/OpenCode outputs and checkpoint are independently read back, verify the existing Main caller/controller path using the normal provider request—not a separate preflight. Then FIOO-008 performs separate standard Gemini and hosted Gemma turns, each invoking the same CLI and returning actual latest-Dataset-backed passages/source IDs/page locators/provenance to its own model turn, with same-run reservation, mark-sent, call, finalize, usage and output readback.

### Runtime boundary and disposition

Main `zigomaro/rkb-vk-comments-monitor` / kernel `154177798` is the single integrated target. The one authorized version-39 push was accepted at Slack `1798641490.132919`; the latest Global Driver report available during this review (Slack `1798641784.892609`, cited by the FQO heartbeat at `1798641849.496169`) reports the same operation RUNNING. The INT-001 child remains the exclusive Main candidate writer (job `0dbb19f1-d766-4872-9076-42b1f28262ab`, request `7b4a12d8-6c47-4dca-bd31-90b3ddad6e32`, handoff `src_596b169c84b26776178cb898`). This FIOO review did not poll, duplicate, cancel or mutate that operation.

FIOO-001 therefore remains **BLOCKED** pending terminal Main integration/readback and release of its exclusive writer, after which FIOO-005 topology is rechecked and FIOO-008 can run the two ordinary provider turns. No live provider request/reservation/spend, secret-value read, controller/ACL change, Notebook/Kaggle operation, PostgreSQL/SQL/Dataset/DB mutation, VK write, PR update/merge or deployment occurred in this sponsor review. Production LOC delta: 0. Overall goal remains open; `goal_done=false`.
