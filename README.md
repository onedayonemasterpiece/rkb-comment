> **Current operational handoff — 26 December 2026, window 91c8648a-bf9e-4ac9-b976-bee6a0f061ed:** PR #1 OPEN/unmerged; live branch HEAD at this update is 085e73a10c59b2905432240e880310ebaf3cf65a. Existing monitor kernel zigomaro/rkb-vk-comments-monitor ID154177798/version32 remains provider COMPLETE / inner PARTIAL at monitor_wall_triage/opencode_invalid_output (post3184 mismatched post_id); job job_e5cb4e010390c6c6dc42a92c / operation op_f522b33b146dc87489078635. Latest resumable state Dataset zigomaro/rkb-vk-comments-state-26122416448f1c3e@8 READY; official SDK readback exact 1,949,696 bytes / SHA-256 1d70448d75936fd3ceee1339b28f9516964412efd451fcc41b67f996c0fec96d, integrity OK and metrics exact. This is not a full cycle. Global Driver/PG steward window cd5686d0-53cc-4fe6-baf2-c258a43c1a2f is reconciling UNKNOWN operation op_af12268caf11256be88915fe; recovery guard safe_to_start_new_side_effect=false. PG NOT READY; candidate vk:-182466768:1390 remains pending/unavailable.

FQO v29-v32 audit: 76 rows, 12 strict UR-025 positives among triaged posts, two existing media-only/no-text exclusions both UNKNOWN. Shadow rule flags 21 additional routed rows; four holdout maybe cases are video-only/uninspected, so no hard reject or filter change. Raw audit retention UNKNOWN; no raw-text holdout. FIOO NOT GRADUATED: host catalogue nine free-marked candidates have runtime unknown; in-Notebook inventory HTTP403, fallback pool8; no pool change. Task Launcher remains in owner-approved 12-minute / 15-start pilot. VK writes0. See [Worklog §9.131](RKB_COMMENTS_WORKLOG.md), [current Handoff](docs/operations/RKB_COMMENTS_HANDOFF.md), [Restore Context](RESTORE_CONTEXT.md), and [acceptance contract](docs/operations/SHORTLIST_GOAL.md). goal_done=false.
---

> **Superseded operational handoff — 26 December 2026, window ece7dfe0-6d19-441f-93b2-db195a76cfa4:** PR #1 OPEN/unmerged; resolve live docs branch HEAD from GitHub. The v31 payload used executable source HEAD `2f7a4349d81813615398c6cffcff2c3538d4cfb9`; subsequent changes are docs-only. Repaired the existing one-time DevCoveer registry snapshot (209 VK sources, profiles99/communities110, SHA `ac2eec34…`) and removed the repeated RunCoveer SSH/SQLite dependency from the staged v31 launcher. No further RunCoveer access or production cleanup. Real Kaggle kernel v31 push recorded at 13:04:43 UTC; provider RUNNING as of 13:15:48 UTC (not terminal). v30/Dataset v6 remains the latest valid checkpoint; PG NOT READY, FIOO NOT GRADUATED, VK writes0. See [Worklog §9.118](RKB_COMMENTS_WORKLOG.md), [current Handoff](docs/operations/RKB_COMMENTS_HANDOFF.md), [Restore Context](RESTORE_CONTEXT.md). Goal active; goal_done=false.

---


> **Superseded operational handoff — 26 December 2026, window c0ea5ab7-f9f8-4f8e-b0c0-ea5ab7-f9f8-4fce-8532-1002085b1692 (superseded by SDK schema review):** Latest monitor remains v30 / Dataset v6 READY (provider COMPLETE, inner monitor PARTIAL at provider_free_limit); no new run/checkpoint. PG remains NOT READY. KaggleHub v0.4.2's lower-level resolver does expose provider mountSlug/versionNumber but performs `AttachDatasourceUsingJwtRequest`; it is not read-only and calling it would risk a prohibited second attach. Public `dataset_download()` discards version; internal result is not a signed/controller-owned receipt; installed version and mountSlug==dataset_slug are UNKNOWN. Do not call it or weaken native path/hash guards. Accept only an authenticated read-only observation of an existing mount or a supported receipt from the original attach, bound to exact run/nonce/incarnation/Notebook version and canonical mount path. Local PG16 planned /0 actual calls /0 executions /0 passages; four Preview candidates pending/unavailable. FIOO NOT GRADUATED. PR #1 remains open/unmerged; docs-only update, no new CI claim. No Kaggle/Dataset/inference/PG/SQL/VK API or write actions this window; VK requests/writes0. Goal active; `goal_done=false`. See [current handoff](docs/operations/RKB_COMMENTS_HANDOFF.md), [Worklog §9.114](RKB_COMMENTS_WORKLOG.md), [Restore Context](RESTORE_CONTEXT.md), and [acceptance contract](docs/operations/SHORTLIST_GOAL.md).

---

> **Superseded operational handoff — 26 December 2026, window a8773343 (superseded by window ${job}):** Full canonical Slack root read and PG/FIOO/global role takeover completed. Independent upstream producer/consumer review at `regional-knowledge-base/main@3094559c08d260266079f854112a73fc498547aa` confirms the current controller/WSS/dispatcher path does not provide the run-bound mounted Dataset version observation required by the native PG consumer. PG remains NOT READY; do not fake attestation or weaken native verification. Latest monitor remains v30 / Dataset v6 READY, provider COMPLETE / inner PARTIAL at provider_free_limit; launcher receipt SHA `ecffca2b...`, SQLite 1,572,864 bytes / SHA-256 `2da5273146163a4e653578b7c0490b476ea8aa2ecf2904835a1d825bc23253e4`. Local PG16 planned /0 actual calls /0 executions /0 passages; four Preview candidates pending/unavailable. FIOO NOT GRADUATED (no new ordinary workload receipt; catalogue runtime remains unverified). No code/test/Notebook change, Kaggle run, Dataset mutation, inference, PG/SQL, VK API or write action; VK current-window requests/writes0. PR #1 open/unmerged. Goal active; `goal_done=false`. See [current handoff](docs/operations/RKB_COMMENTS_HANDOFF.md), [Worklog §9.113](RKB_COMMENTS_WORKLOG.md), [Restore Context §9.113](RESTORE_CONTEXT.md), and [acceptance contract](docs/operations/SHORTLIST_GOAL.md).

---

---

> **Superseded operational handoff — 26 December 2026, window 5989510a (superseded by window 54ed8cde):** Independent source review confirms the existing RKB controller/WSS path still lacks a provider-originated exact mounted-Dataset version observation bound to this consumer run; the dispatcher provides download_ticket only, while native PG restore requires dataset_base + dataset_observation. PG remains NOT READY; four UR-025 candidates remain pending and local PG calls/passages remain 0. Independently reviewed FIOO strict-catalogue fix dc0820e00b0dc2c72bccfdb8f1695782bd949f77; exact CI #352 51893663014 / job 160440709982: compileall and 144/144 tests passed. No live monitor/inference run or new checkpoint. Latest data remains v30 / Dataset v6, provider COMPLETE / inner PARTIAL; FIOO NOT GRADUATED; VK writes0. See [current handoff](docs/operations/RKB_COMMENTS_HANDOFF.md), [Worklog §9.106](RKB_COMMENTS_WORKLOG.md), [Restore Context §9.106](RESTORE_CONTEXT.md), and [acceptance contract](docs/operations/SHORTLIST_GOAL.md). Goal active; goal_done=false.

---

> **Current operational handoff — 26 December 2026, superseded window 7bb3e925:** Latest valid private monitor checkpoint is still v30 / state Dataset v6 READY; provider COMPLETE but inner monitor PARTIAL at `provider_free_limit`, so v30 is not a full acceptance cycle. SQLite is 1,572,864 bytes / SHA-256 `2da5273146163a4e653578b7c0490b476ea8aa2ecf2904835a1d825bc23253e4`, exact official SDK readback, SQLite integrity and receipt↔metrics match verified. Local PG is NOT READY (16 planned / 0 actual OpenCode calls / 0 PG executions / 0 passages; four Preview rows pending). Independent upstream source review identifies a controller producer/consumer gap: the dispatcher sends only `download_ticket`, while the pinned native consumer requires a genuine same-run `dataset_base` + `dataset_observation`. Host OpenCode catalogue lists 96 models / nine free-marked, but runtime status is unknown for all and no inference-verification receipt exists; FIOO remains ungraduated. Peer v31 is stale staging, not a run. PR #1 remains open/unmerged; VK writes remain zero. See [current handoff](docs/operations/RKB_COMMENTS_HANDOFF.md), [Worklog §9.101](RKB_COMMENTS_WORKLOG.md), [Restore Context §9.101](RESTORE_CONTEXT.md), and [acceptance contract](docs/operations/SHORTLIST_GOAL.md). Goal active; `goal_done=false`.

---

## Historical monitor / PG / FIOO checkpoint (superseded by window 54ed8cde) — 26 December 2026 (window 58991a6e)

PR #1 is OPEN/unmerged at HEAD `e0b26a5dbb5ff28e93636991686931f7374f8f6f`. The latest valid run remains v30 / state Dataset v6: provider COMPLETE, inner monitor PARTIAL at provider_free_limit; exact SQLite is 1,572,864 bytes / SHA-256 `2da5273146163a4e653578b7c0490b476ea8aa2ecf2904835a1d825bc23253e4`. v30 is not a full comparable cycle. Peer v31 staging is stale by 69 PR commits: its Notebook/module blobs differ from current executable pins, and it has no launch intent or provider receipt. Do not push it.

The four source-state crawler telemetry counters are supported by independent review, with pre-sample state capture and blocked/TriageUnavailable reconciliation tests. No code or runtime change was made. PG remains NOT READY (16 planned local queries, 0 actual calls/PG executions/passages); FIOO NOT GRADUATED. VK writes0; no merge/deployment. See Worklog §9.100 and current Handoff.

## Historical monitor / PG / FIOO checkpoint (superseded by window 58991a6e) — 26 December 2026 (window 365c20d7)

PR #1 remains OPEN/unmerged; entry HEAD was `02a1991c2258ad9d5463c9cf01722b2a4a5c33e8`. This is a documentation-only evidence checkpoint; no executable code, Notebook, tests, model, prompt, routing, budget or runtime configuration changed. Exact executable pins remain module `325771531ec6f5e9f41788ce3adca4b0a50cc31a`, Notebook `4c69ab07bfb22883e31ec7257807f3d79a98e264`, monitor tests `a5a4d45e3e5ea7fae65f5fed9fc5d2fdad944242`, and Notebook wiring tests `1020bc206975c73f2420905be0e3d6fe8f071f58`. The accepted executable anchor `a3d8e0ddef6b981fad541b50e0be34990b088b99` still has its existing exact-anchor CI evidence (compileall + 142/142 tests); no new CI is claimed.

Latest actual monitor remains v30 / state Dataset v6 READY, provider COMPLETE / inner PARTIAL at `monitor_wall_triage/provider_free_limit`; SQLite remains 1,572,864 bytes / SHA-256 `2da5273146163a4e653578b7c0490b476ea8aa2ecf2904835a1d825bc23253e4`. No new full monitor cycle or valid checkpoint. Peer-owned v31 is staging only and remains untouched.

**PG remains NOT READY**, now independently re-reviewed against live upstream `regional-knowledge-base/main@3094559c08d260266079f854112a73fc498547aa`: current dispatcher sends only a signed `download_ticket`, not the `dataset_base` + `dataset_observation` pair; the exact test `test_exact_dataset_prepare_uses_versioned_download_without_mount_attestation` asserts this. The consumer's pair is bound to its own configured factory run/nonce/incarnation and DB/writer generation; the source restore owner is bound to its own `writer.run_id`. Notebook fields, checkpoint metadata or a second KaggleHub attach cannot substitute for controller-issued identity/provider observation. Local PG funnel remains 16 intents planned / 0 actual OpenCode local calls / 0 PG executions / 0 passages; four UR-025 candidates remain pending/unavailable, never `not_found`. A controller-owner proposal is awaiting independent peer review; no implementation is authorized or claimed.

FIOO remains NOT GRADUATED: 96 host catalogue entries / nine free-marked are not runtime, price, task-capability or quality proof; v30's in-Notebook inventory was HTTP403 and used the strict fallback. No model or quota probe was performed. Crawler new-vs-review telemetry proposal remains pending independent review. No Kaggle, Dataset, inference, PG/SQL/restore/BGE, VK API/write, ACL/credential, merge or deployment side effect. VK requests=0; VK writes/comments/posts/replies=0. UR-025 and all acceptance criteria remain unchanged; `goal_done=false`.

Details: [Worklog §9.99](RKB_COMMENTS_WORKLOG.md), [current handoff](docs/operations/RKB_COMMENTS_HANDOFF.md), [Restore Context](RESTORE_CONTEXT.md), and [Shortlist acceptance](docs/operations/SHORTLIST_GOAL.md).

---

## Historical monitor / PG / FIOO checkpoint (superseded by window 58991a6e) — 26 December 2026 (window 3fc28806)

PR #1 remains OPEN/unmerged; this documentation-only checkpoint descends from entry HEAD `c6b7e3035db23925784fa84ce74b16b106e0bcc3`. Executable anchor `a3d8e0ddef6b981fad541b50e0be34990b088b99`, its exact 142/142 CI evidence, and all Notebook/module/test pins are unchanged. Latest real monitor remains v30 / state Dataset v6 READY, provider COMPLETE / inner PARTIAL at `provider_free_limit`; no new Kaggle run. Peer-owned v31 staging remains untouched and has no valid launch receipt.

FIOO read-only reconciliation: the general DevCoveer host catalogue returns 96 OpenCode models / nine `free=true`, all reasoning+tool-call capable in catalogue metadata but runtime unknown, verification null and no cost/modalities fields. A provider-filtered catalogue call returned `catalog_unavailable`; the registered OpenCode service is running. This does not establish effective zero billing or runtime capability. The exact Notebook dynamic text pool is unbounded on a successful Kaggle inventory response and enforces explicit zero prices + text modalities; v30 inventory HTTP403 used a conservative eight-model primary+fallback pool. Its ledger was 49 attempts = 37 success / 8 quota / 2 timeout / 2 invalid JSON. Vision remains statically restricted to two candidates because current catalogue lacks image-price/modality evidence. FIOO NOT GRADUATED; no probe or paid call made.

PG remains NOT READY: producer still lacks actual same-run mounted Dataset observation + pin; local funnel 16 planned / 0 actual local calls / 0 PG executions / 0 passages; four candidates pending/unavailable. UR-025 and all acceptance criteria remain unchanged. No Kaggle/Dataset/inference/PG/VK API/write/ACL/merge/deploy side effect; VK requests0/writes0; `goal_done=false`.

Details: [Worklog §9.98](RKB_COMMENTS_WORKLOG.md), [current handoff](docs/operations/RKB_COMMENTS_HANDOFF.md), [Restore Context §9.98](RESTORE_CONTEXT.md), [Free Model Inventory §24](docs/operations/OPENCODE_FREE_MODEL_INVENTORY.md).

## Historical monitor / PG / FIOO checkpoint (superseded by window 58991a6e) — 26 December 2026 (window 9366d89e)

PR #1 remains OPEN/unmerged at exact HEAD `a4d8df892cc5a16f7eabc5635968cc8316e32e0f`; the six commits after the accepted executable anchor are docs-only. Executable Notebook/module/test pins are unchanged; no new CI or run acceptance is claimed. Latest run remains v30 / Dataset v6 READY, provider COMPLETE / inner PARTIAL at `provider_free_limit`; v31 is peer-owned staging with no launch intent/receipt.

FIOO independent review: the two-model vision cap and missing quota failover are confirmed, but the current proposal needs a billing-schema correction before implementation. Published OpenCode model-list docs show text input/output/cache prices and multipliers, plus image MIME modalities; they do not document `cost.image.input.price`. Missing image price is UNKNOWN, not free. Establish effective image input/default-variant cost, then require zero-cost and runtime/capability/quality receipts. Current fallback IDs are unverified; when price/catalog evidence is missing, preserve `visual_pending`. Keep the two-post batch slice and all UR-025 gates.

PG NOT READY: 16 planned / 0 actual local OpenCode calls / 0 PG executions / 0 passages; four Preview rows pending/unavailable. No Kaggle/Dataset/inference/PG/VK API/write/ACL/merge/deploy action; VK requests0/writes0. Goal active; `goal_done=false`. See [Worklog §9.95](RKB_COMMENTS_WORKLOG.md), [current handoff](docs/operations/RKB_COMMENTS_HANDOFF.md), and [Restore Context §9.95](RESTORE_CONTEXT.md).

## Historical monitor / PG / FIOO checkpoint (superseded by window 58991a6e) — 26 December 2026 (window 64489f44)

PR #1 remains OPEN/unmerged at entry HEAD 38853712b0b7eae78058cb621cabba38c312d404. Executable anchor a3d8e0ddef6b981fad541b50e0be34990b088b99 and exact workflow 51864760873 / job 160347774925 remain unchanged (compileall + 142/142 tests); this window makes only docs/evidence updates. Latest real data remains v30 / Dataset v6 READY, provider COMPLETE / inner monitor PARTIAL at provider_free_limit; no new run or metrics.

PG NOT READY: 16 planned / 0 actual local OpenCode calls / 0 PG executions / 0 passages; four Preview rows pending/unavailable. FIOO NOT GRADUATED: fresh host OpenCode catalogue 96 / 9 free-marked, all unverified and runtime unknown with no price/modality evidence; text pool is dynamic on successful catalogue refresh, but vision remains hard-capped at two with no quota failover. A bounded vision-pool proposal awaits independent review (Slack 1798245844.383889); no code or inference probe this window. visual_pending remains resumable. Peer-owned v31 staging untouched. VK requests0/writes0; no Kaggle, PG, ACL, merge or deploy action. Goal active; goal_done=false. See Worklog §9.94 and current Handoff.


## Historical monitor / PG / FIOO checkpoint (superseded by window 58991a6e) — 26 December 2026 (window 96b2950c)

PR #1 remains OPEN/unmerged; this docs-only checkpoint descends from entry HEAD `7eef285fbe1cbf4f6cccff44626e3180f6cbf00e`. Executable anchor `a3d8e0ddef6b981fad541b50e0be34990b088b99` remains unchanged; no new tests or CI are claimed. Latest run remains v30 / Dataset v6 READY, provider COMPLETE / inner monitor PARTIAL at provider_free_limit. Peer v31 artifacts have no launch intent/receipt and remain untouched staging.

PG NOT READY: public KaggleHub dataset_download discards resolver version; lower-level resolver has a possible version+mount response but installed runtime package, non-null response version and exact native-verifier path remain unproven. Current dispatcher still omits actual run-bound Dataset observation and the existing consumer's pin+observation pair. Local funnel 16 planned / 0 actual local calls / 0 PG executions / 0 passages; four UR-025 Preview rows remain pending/unavailable.

FIOO NOT GRADUATED: Notebook text-pool code is dynamically unbounded when catalogue retrieval succeeds, with primary+seven historical models only as fallback; latest v30 catalogue HTTP403 retained fallback. Vision is still a static max-two explicit-model pool without fair fallback. Catalogue inventory is not runtime/capability/quality proof; post-fix ordinary receipts and PG tool calls remain absent. No Kaggle, inference, PG/SQL, VK API/write, ACL/credential, merge or deploy side effects; VK requests0/writes0. Goal active; goal_done=false. See Worklog §9.93 and current Handoff.

## Historical monitor / PG / FIOO checkpoint (superseded by window 58991a6e) — 26 December 2026 (window f96aefb1)

PR #1 remains OPEN/unmerged; executable code anchor a3d8e0ddef6b981fad541b50e0be34990b088b99 (142/142 tests on exact code head). Latest run remains v30 / Dataset v6 READY, provider COMPLETE / inner monitor PARTIAL at provider_free_limit; no new run. Monitor/crawler metrics and queue decisions are unchanged from the prior checkpoint.

PG NOT READY: current producer still dispatches only download_ticket, while the existing consumer's fail-closed DatasetBasePin/native restore path requires actual same-run provider Dataset ref/version, Notebook version, run ID and exact mount path observation. Target checkpoint already reaches the worker; producer observation is missing. KaggleHub attach result is a possible source, not runtime proof: installed version and mountSlug→/kaggle/input/<dataset_slug> equality are UNKNOWN. No restore or PG calls. Local funnel16 planned / 0 actual OpenCode calls / 0 PG executions / 0 passages; four candidates pending/unavailable.

FIOO NOT GRADUATED: host catalogue96 / nine free-marked, but runtime/cost/capabilities are unverified; v30 raw49 calls predate task_type telemetry and post-fix ordinary receipt remains outstanding. No inference probe. Shared dirty workspace and peer v31 staging untouched. No Kaggle/Dataset/PG/SQL/VK/ACL/credential/merge/deploy side effects; VK writes0. Goal active; goal_done=false. See Worklog §9.92 and current Handoff.

# rkb-comment

> **Active Task Launcher goal:** `rkb-comments`. Read and continuously update the [canonical handoff](docs/operations/RKB_COMMENTS_HANDOFF.md) and append discoveries/decisions to the [worklog](docs/operations/RKB_COMMENTS_WORKLOG.md); read the [goal contract](docs/operations/SHORTLIST_GOAL.md) each window. Task Launcher interval: 12 minutes for the owner-approved 15-start pilot; overlapping windows and shared-thread handoff are intentional. The pilot is evaluated against the preceding 15 starts; restore 15 minutes if useful flow does not improve without coordination/conflict cost. The goal prepares the shortlist only; final comment writing and publishing are downstream.


> **Active engineering goal:** prepare and balance the durable VK post shortlist only. Scope, required per-run metrics and acceptance criteria: [SHORTLIST_GOAL.md](docs/operations/SHORTLIST_GOAL.md). Live context and continuously saved decisions: [RKB_COMMENTS_HANDOFF.md](docs/operations/RKB_COMMENTS_HANDOFF.md) and [RKB_COMMENTS_WORKLOG.md](docs/operations/RKB_COMMENTS_WORKLOG.md). Final comment writing and publishing are downstream and out of scope.


Проект подготовки полезных, разнообразных и фактологически обоснованных комментариев к историческим публикациям Калининграда и Восточной Пруссии на основе Региональной базы знаний (РКБ).

## Точка входа

**Калибровка triage и краулер источников:** [исторический отбор + guide registry crawler](docs/approaches/2026-12-22-triage-calibration-and-guide-crawler.md).

**Бесплатные OpenCode-модели и проверка fallback:** [inventory и статус доступности](docs/operations/OPENCODE_FREE_MODEL_INVENTORY.md).
**Временный владелец результата по бесплатному inference:** [OpenCode Free Inference Utilization Owner](docs/operations/OPENCODE_FREE_INFERENCE_ROLE.md) — обязательная ротация каждые три окна до приёмки.

**Правила для всех агентов:** [AGENTS.md](AGENTS.md) — контекст, DevCoveer/Kaggle control plane, метрики и handoff.

**Для восстановления контекста в новом окне:** [RESTORE_CONTEXT.md](RESTORE_CONTEXT.md)

**Точный RKB PG input и pin:** [верифицированный Dataset и условия локального reader](docs/approaches/RKB_LOCAL_DATASET_PIN_20261224.md).

**Историческая фиксация DevCoveer run/secrets:** [ранняя контрольная заметка](docs/approaches/2026-12-22-kaggle-control-plane-restore.md). Handoff и общее состояние описаны в следующем, более позднем документе.

**Целевая архитектура durable handoff:** [Kaggle SQLite + incremental inbox DevCoveer](docs/approaches/2026-12-22-shared-state-and-scheduled-handoff.md) — не реализована; первый пилот пока получает outbox из Kaggle run output.

**Базовое техническое решение:** [ранний документ Kaggle/OpenCode](docs/approaches/2026-12-22-kaggle-monitoring.md) — частично superseded корректировкой выше.

## Требования и рабочие решения

- [USER_REQUIREMENTS.md](docs/requirements/USER_REQUIREMENTS.md) — требования владельца UR-001—UR-029. UR-029 задаёт обязательную прозрачность per-run metrics для постоянного мониторинга, crawler, публикаций и реального OpenCode usage.
- [APPROACH_VARIANTS.md](docs/approaches/APPROACH_VARIANTS.md) — отдельный рабочий реестр подходов, альтернатив и открытых решений. Это не источник требований.
- [Целевая архитектура handoff](docs/approaches/2026-12-22-shared-state-and-scheduled-handoff.md) — future incremental inbox в DevCoveer; текущий crawler получает предыдущую SQLite через private Kaggle input Dataset, а автоматическое сохранение/версирование следующего checkpoint ещё требует отдельной приёмки.
- Сохранённые сводки прежних обсуждений не являются полным оригинальным транскриптом. Восстановленные из них пункты требований явно помечены как пересказ.

## Previous monitor / PG / FIOO checkpoint — 26 December 2026 (window adbce011; superseded by f96aefb1)

PR #1 remains OPEN/unmerged. Accepted executable anchor remains `a3d8e0ddef6b981fad541b50e0be34990b088b99` (GitHub Actions run `51864760873`, job `160347774925`, compileall +142/142 tests). The code now writes per-call `task_type` and `variant=null` to raw OpenCode attempts; **v30 is a pre-fix receipt** and all 49 historical raw rows lack task_type. Its 49-attempt rollup totals 37 success / 8 quota / 2 timeout / 2 invalid JSON with aggregate task split source25/post22/vision2. Post-fix raw-row behavior still needs a real workload receipt.

Latest actual monitor remains v30 / state Dataset v6 READY, provider COMPLETE / inner PARTIAL at `provider_free_limit`; SQLite 1,572,864 bytes / SHA-256 `2da5273146163a4e653578b7c0490b476ea8aa2ecf2904835a1d825bc23253e4`. No new monitor/crawler run this window.

PG is NOT READY: upstream main `3094559c08d260266079f854112a73fc498547aa` still lacks a provider-originated mounted Dataset observation for the run-bound native consumer; 16 intents planned / 0 actual local OpenCode calls / 0 PG executions / 0 passages; four candidates pending/unavailable. A bounded proposal reuses the existing `dataset_verify` maintenance job/result for version-qualified KaggleHub attach, but it is unreviewed and unimplemented. The actual installed KaggleHub version and `mountSlug`/`/kaggle/input/<dataset_slug>` equivalence remain UNKNOWN. FIOO is NOT GRADUATED: v30 inventory HTTP403, fallback candidates lack full price/runtime evidence; no probes/paid calls.

No Kaggle, inference, PG/SQL/restore, VK API/write, ACL, merge or deployment action occurred; VK writes=0. Shared dirty DevCoveer state and peer-owned v31 staging were not touched. UR-025/acceptance unchanged; `goal_done=false`. See [Worklog §9.90](RKB_COMMENTS_WORKLOG.md), [current handoff](docs/operations/RKB_COMMENTS_HANDOFF.md), [Restore Context §9.90](RESTORE_CONTEXT.md) and [Shortlist status](docs/operations/SHORTLIST_GOAL.md).

## Historical monitor/PG/FIOO checkpoint — window d5d2cce3 (superseded by current status above)

PR #1 remains OPEN/unmerged at exact HEAD `a3d8e0ddef6b981fad541b50e0be34990b088b99`. Raw OpenCode attempts now retain explicit per-call task_type and `variant=null` at all physical terminal branches; aggregation uses model×variant×task×status and Notebook request counters use explicit task_type. Exact module/Notebook/wiring-test blobs: `325771531ec6f5e9f41788ce3adca4b0a50cc31a` / `4c69ab07bfb22883e31ec7257807f3d79a98e264` / `1020bc206975c73f2420905be0e3d6fe8f071f58`; Notebook SOURCE_COMMIT `3aae0a0afa5bdf6b84bf93676e442d354ddd6069`. Exact-head GitHub Actions run `51864760873` / job `160347774925`: terminal success, compileall success and 142/142 unit tests passed.

This iteration did not execute a monitor/crawler run. Latest data remains v30 / Dataset v6 READY, provider COMPLETE / inner monitor PARTIAL at `provider_free_limit`; SQLite 1,572,864 bytes / SHA-256 `2da5273146163a4e653578b7c0490b476ea8aa2ecf2904835a1d825bc23253e4`, with previous exact SDK readback, integrity and runs.metrics_json verification. The v30 49-call raw/grouped ledger now has explicit task attribution; variant remains null because the CLI did not request one; token/cost/provider latency remain UNKNOWN. FIOO is not graduated: 96 catalogue rows / 9 free-marked, runtime unverified and no price evidence.

PG remains NOT READY: producer path at `regional-knowledge-base/main@3094559c08d260266079f854112a73fc498547aa` still omits independent run-bound mounted Dataset observation needed by the native consumer. Local funnel 16 planned / 0 actual local OpenCode calls / 0 PG executions / 0 passages; four candidates pending/unavailable. No Kaggle, inference, PG/SQL/restore, VK API/write, ACL, merge or deployment occurred; VK requests=0/writes=0. Peer-owned v31 staging is untouched. UR-025 and all goal acceptance criteria remain unchanged; `goal_done=false`.

See [Worklog §9.89](RKB_COMMENTS_WORKLOG.md), [current Handoff](docs/operations/RKB_COMMENTS_HANDOFF.md), [Restore Context §9.89](RESTORE_CONTEXT.md) and [Shortlist Goal](docs/operations/SHORTLIST_GOAL.md).

## Статус на 25 декабря 2026 (Kaggle run timestamps in UTC)

## Current PG→OpenCode / Free Inference checkpoint — 25 December 2026, 23:54 EET

Latest data remains v30 / state Dataset v6 READY. The provider completed, but the inner monitor stopped PARTIAL at `monitor_wall_triage/provider_free_limit`; v30 is not a full comparable cycle. Exact SQLite readback: 1,572,864 bytes / SHA-256 `2da5273146163a4e653578b7c0490b476ea8aa2ecf2904835a1d825bc23253e4`. Four UR-025-valid Preview rows remain pending/unavailable because the current upstream WSS dispatcher sends only a signed `download_ticket`, while the native consumer requires an independent run-bound mounted Dataset observation. Local model-originated OpenCode calls, PG executions and passages remain 0. Keep PG NOT READY until trusted exact-version observation and native restore are proven.

The host OpenCode catalogue shows 96 models / nine marked free, but all 96 runtime states are unknown and all nine free candidates have no verification receipt. The host router's eight suggestions include `iceman-free`, while v30's fallback pool includes `nemotron-3.5-super-vl-free` and omits Iceman; v30's in-Notebook model catalogue request returned HTTP403. This is a discovery/pool divergence, not Kaggle runtime, all-zero cost, task-capability or quality proof. FIOO remains NOT GRADUATED. See the latest [canonical handoff](docs/operations/RKB_COMMENTS_HANDOFF.md), [Worklog §9.83](RKB_COMMENTS_WORKLOG.md) and [Restore Context §9.83](RESTORE_CONTEXT.md).

## Current status — 25 December 2026

PG to OpenCode current evidence (25 December 2026, 23:25 EET): the active BGE controller release and current RKB main have identical inspected controller/WSS/dispatch/native code. KaggleHub source exposes provider-resolved Dataset version through an internal tracker, but Docker requirements are only kagglehub>=0.4.2; the installed package version and image digest are absent from the full v30 receipt and safe service metadata. The current WSS ATTACH still carries no mounted Dataset observation. PG remains NOT READY: 0 local OpenCode tool calls, 0 PG executions, 0 passages; four Preview rows remain pending/unavailable. No restore or query was attempted.

**Latest real run:** existing private kernel `zigomaro/rkb-vk-comments-monitor` / ID 154177798, Kaggle version **30**; outer `rkb-vk-comments-monitor-261225v30bfc620`, inner `rkb-vk-monitor-20261225T162847Z`. Provider **COMPLETE**; inner monitor **PARTIAL** at `monitor_wall_triage/provider_free_limit`. Observer job `job_07df84b87ae16e8daea1d552` succeeded.

> **Latest persisted checkpoint:** SQLite **1,572,864 bytes**, SHA-256 `2da5273146163a4e653578b7c0490b476ea8aa2ecf2904835a1d825bc23253e4`. All five required outputs exist; launcher receipt has no missing files/download error, exact receipt match and one matching SQLite run row. This DB is state Dataset **v6 READY**, published/read back through official Kaggle SDK with byte/hash exactness, `sqlite_integrity=ok`, `runs_metrics_exact=true`, `delete_old_versions=false`. Publisher job `job_9303a0420faf03213032478a`. v30 is partial, not complete; use v6 as next input.

> **Monitor:** guide registry209 (110 communities/99 profiles); permanent roster communities122→123 (+1), profiles98→99 (+1); selected/scanned/blocked communities14/10/0 and profiles14/9/0; wall19 pages / 1,900 items / 21 skipped / 19 new; prefilter19/0; triage19/18/1; keep/maybe/exclude4/4/10; high-confidence4/0; Preview4.

> **Crawler and queues:** registry communities112→130 (+18), profiles436→436 (0); 18 communities/0 profiles added; monitoring selections1/1. Community roots0/0/0; profiles1/1/0. Community samples7/7/0 blocked/35 posts, triage7/7/0 (1 include/3 review/3 exclude); profile samples13/12/1 blocked/55 posts, triage12/12/0 (1 include/7 review/4 exclude/1 blocked). Total20 attempts/19 complete/1 blocked/90 posts. Backlog community new69→80/review3→6 (effective72→86,+14); profile new343→333/review31→35 (effective374→368,−6). Per-run discovery limits were 1 page,20 IDs,1 post/source. Candidate queue31 before,4 enqueued/claimed,37 after claim,35 after; Preview4.

> **OpenCode:** 49 physical requests = 37 success / 8 quota / 2 timeout / 2 invalid JSON; task split source25/post22/RKB0/vision2; logical post triage19/18/1 and source19/19/0. Pool8 all used/exhausted; inventory HTTP403. Vision2 considered/reviewed,0 complete/2 unavailable; cap2. Per-run logical budgets monitor28/crawler20/total48.

> **Mandatory local RKB evidence:** 16 intents planned / **0 actual local OpenCode tool calls** / **0 PG searches** / 0 passages. Four Preview rows pass UR-025 but remain `unavailable/local_rkb_reader_not_bound`; do not mark `not_found` or evidence-complete. External ChatGPT MCP is supplementary only and does not replace the required same-Notebook local PG/OpenCode stage.

> **FIOO engineering update (25 December 2026 20:42 EET):** PR #1 exact HEAD 37561cf2d8a990fcdd264071814c420fb0d18b4e (OPEN/unmerged). Dynamic catalogue classifier remains Notebook/test blobs 8c9be40b9b2eddbacd61f7526da76fa1412b7cbc / 5431d1060e925165a7ad1968f1583d612c8288d3. The existing Unit tests workflow ran on this exact branch SHA: [GitHub Actions run #267](https://github.com/onedayonemasterpiece/rkb-comment/actions/runs/51829961400), job success, compileall + **133/133 tests** (Ran 133 tests in 0.580s, OK), including both dynamic catalogue and fallback tests. One-line push-filter update makes feature-branch commits trigger the existing workflow; PR remains unmerged. This is repository unit/CI evidence only: zero-cost candidate models have not yet been runtime-qualified, v30 inventory GET was HTTP403, and no new Kaggle inference was performed. Details: [inventory §23](docs/operations/OPENCODE_FREE_MODEL_INVENTORY.md), [Worklog §9.68](RKB_COMMENTS_WORKLOG.md), [current handoff](docs/operations/RKB_COMMENTS_HANDOFF.md).

> **Safety and acceptance:** VK requests60; VK writes/comments/posts/replies0. v30 is partial and not counted as a comparable full run. Five comparable accepted runs, two consecutive clean post-tuning audits, final-five per-type backlog non-growth, runtime Web Search/Web Fetch isolation audit and real local PG restore/query acceptance remain outstanding. PR #1 open/unmerged; no merge/deployment; `goal_done=false`.
## Рабочие принципы

1. Сначала оригинальная публикация и её точные утверждения; поисковые сниппеты и агрегаторы — только подсказки для поиска.
2. Проверять каждый факт отдельно по источникам РКБ, различать подтверждённое, спорное, неполное и неподтверждённое.
3. Подбирать стратегию к конкретному случаю: дополнение, альтернативная версия, хронологическое уточнение, контекст, корректировка, вопрос или отказ.
4. Не представлять расхождение источников как установленную ошибку автора.
5. На этапах разработки сначала использовать preview-only и показывать комментарий текстом; после перехода в production публиковать автоматически без per-comment согласований. Всегда сохранять точную идентификацию поста и project-wide защиту от дублей.
6. Не использовать events-bot как writer или исполнитель. Единственное узкое исключение для мониторинга — launcher делает read-only SQL snapshot канонического `guide_source` в production Events Bot (`platform='vk' AND enabled=1`); RKB-comment не меняет его данные и не читает общую таблицу `vk_source`.

## Архитектурное решение по мониторингу

- Один приватный Kaggle Notebook `rkb-vk-comments-monitor` сам обращается к VK API. Он принимает список `sources` для сообществ и личных публичных профилей; имя Notebook не связано с отдельным каналом. Постоянная сессия — только `VK_USER_TOKEN_RKB_COMMENTS` из защищённого RKB `.env`; значение остаётся в зашифрованном private Dataset и не попадает в Git/output.
- Новый pipeline прошёл live-приёмку в Kaggle run `rkb-vk-monitor-20261222T212140Z`: 30 wall items, 1 prefilter exclusion, 29 OpenCode assessments (`18 keep`, `2 maybe`, `9 exclude`), shortlist **20**. OpenCode v2.6.7 / `opencode/big-pickle` исполнялись внутри Kaggle. Независимый SQLite readback: `sources=1`, `posts=20`, `candidate_queue=20`, `runs=1`; ID Preview и SQLite совпадают, в БД нет `exclude`.
- ChatGPT получает Preview из `preview-outbox.json` Kaggle и проверяет оригинальный текст по РКБ. VibePublish не используется как источник исходной стены; он остаётся единственным writer-контуром для будущих controlled debug/production комментариев.
- Durable DevCoveer inbox и sync/review actions пока не реализованы/не используются в первом пилоте. Пока используется one-off notebook output. Расписание и production отключены.
- История точного опубликованного комментария и replies заложена в схеме Kaggle SQLite, но publish receipt ещё не подключён, а VK reply-thread read не принят live.
## Прототип и тестирование

- [Методика тестирования](docs/testing/2026-12-22-prototype-test-methodology.md): offline → one-off read-only → preview → controlled debug publish → automatic production.
- [Актуальная архитектура и точка остановки](docs/approaches/2026-12-22-kaggle-control-plane-restore.md).
- Кодовый MVP slice находится в PR #1: `prototype/vk_monitor.py`, `prototype/comment_quality.py`, tests и общий Kaggle Notebook `rkb-vk-comments-monitor`. Новые тесты покрывают мягкий prefilter, OpenCode JSON и порядок prefilter → inference → persistence; GitHub Actions run [51165728382](https://github.com/onedayonemasterpiece/rkb-comment/actions/runs/51165728382) на актуальном code/Notebook HEAD `7e18e0c` завершился success: compileall + **57/57 тестов**, включая компиляцию всех Python-ячеек Notebook.
- Предыдущий smoke-test `rkb-vk-comments-monitor-26122219579c9677` (`kernel_id=154177798`, v1) предшествует UR-024: 30 строк `candidate_queue` из него не считаются shortlist и не должны идти на RKB fact-check. Новый live run — `rkb-vk-monitor-20261222T212140Z`, Kaggle Notebook version 6, run output сохранён в RKB `artifacts/codex/kaggle/rkb-comment/rkb-vk-comments-monitor-26122221201b4a96/`. Использован действующий сохранённый OpenCode API profile из защищённого окружения; ключ не выводился.
- Один общий Notebook принимает список `sources` для сообществ и публичных профилей. Первый live-прогон проверил community path; profile resolution/read покрыты fixture tests, отдельный live profile source ещё не запускался.
- Private Kaggle output содержит `preview-outbox.json`, `run-receipt.json` и SQLite. Automatic checkpoint Dataset versioning и durable DevCoveer inbox пока не реализованы; Preview handoff one-off. OpenCode должен быть установлен последней доступной v2 прямо в Kaggle, версия CLI сохраняется в receipt.
- История переписки: в коде есть таблицы для exact post/comment/replies, но publish receipt и live thread readback ещё не связаны и не проверены. Автоответы не внедряются.
- Естественность комментариев: UR-022 и [редакторский стандарт](docs/research/comment-style-guide.md); механический guard — только частичный фильтр, не детектор AI.

## Текущая схема мониторинга (после аудита v8 и исправлений)

- Стартовый roster — действующий `events-bot.guide_source`: проверено 209 VK identities (99 profiles + 110 communities), без неразрешённых ID и дубликатов по типу/ID. Отдельная SQLite может содержать дополнительные уже известные сообщества; состав реестра и счётчик источников в ней не смешивать.
- На один run: до 20 текущих источников с чередованием communities/profiles; один новый пост на каждую стену; до 4 discovery pages; до 4 новых профилей/сообществ для source sample, до 5 публичных постов на sample. OpenCode upper bound — 24 вызова (20 post triage + 4 source triage).
- Community discovery читает только небольшие страницы публичного member list — 25 ID за страницу; не обходит список целиком. Personal profile discovery использует доступные followers/friends/subscriptions. Discovery jobs и source sample review чередуют members/followers/friends/subscriptions; для sample review сохраняется последняя обработанная relation, чтобы большие очереди не вытесняли остальные. Глобальные ID, пути, курсоры и scan marks дедуплицируются в существующей SQLite.
- VK read budget — максимум 60 запросов/run, jitter 2,0–4,5 секунды. На VK 6/9/429 — stop без token fallback и retry. На OpenCode provider quota — partial result; обработанные результаты экспортируются, незавершённый пост не помечается scanned.
- Во время калибровки Kaggle export содержит per-run `triage-audit.json`: оригинальный текст, доступные текстовые attachment descriptions, source, deterministic signals и полный OpenCode decision для keep/maybe/exclude/prefilter; аналогично сохраняется source sample для новых источников. Это временный QA output, не долговременный архив в SQLite. Перед production full audit export отключается.
- SQLite хранит только high-confidence `keep` посты с оригинальным текстом, а для maybe/exclude/prefilter — минимальный `owner_id, post_id, timestamp, decision, checked_at`. Pinned posts не используются как обычные новые записи.
- Publishing, replies and RKB fact-check отсутствуют в этом проходе. Writer остаётся VibePublish, Kaggle только read-only. Production и scheduling disabled.

## Исследовательский журнал

- [Аудит доступа к VK до доработки](docs/research/2026-12-22-vk-access-audit.md)
- [VK API методы для discovery личных профилей и сообществ](docs/research/2026-12-22-vk-discovery-api.md)
- [Первоначальные материалы РКБ и правила их трактовки](docs/research/initial-rkb-evidence.md)
- [Схема корпуса публикаций, включая комментарии и replies](docs/research/corpus-schema.md)
- [Редакторский стандарт естественности и вариативности комментариев](docs/research/comment-style-guide.md)
- [Инструкция scheduled ChatGPT task](docs/operations/CHATGPT_SCHEDULED_TASK.md)
- [Кандидаты из индекса TeleMax — не подтверждённые оригиналы VK](docs/research/2026-12-22-telemax-post-index.md)

Каждый существенный шаг фиксировать в рабочем журнале и обновлять [RESTORE_CONTEXT.md](RESTORE_CONTEXT.md), не изменяя требования владельца.


## RKB second-stage screening — current engineering status

The local Kaggle Notebook PG stage is mandatory for each suitable Preview candidate. It requires run-scoped attestation for the exact version-qualified PG Dataset, mounted byte/SHA checks, native verified restore and a read-only `rkb_reader` pool. OpenCode must invoke actual local PG tools and record executed calls, results and passage/source locators; planned query intents alone do not count.

At v30, `RKB_LOCAL_SEARCH` is still not bound: 16 intents planned, but actual local OpenCode tool calls and PG searches were both **0**. All four active Preview rows are `unavailable/local_rkb_reader_not_bound`, with no passages. They satisfy UR-025 but are not evidence-complete and cannot be called `not_found`. Persisted checkpoint is state Dataset v6; v30 itself remains partial at provider quota.

ChatGPT-side MCP searches may be supplementary context only. They are never a substitute for, or count toward, the required Kaggle-local OpenCode→PG stage. The PG steward must complete supported controller-issued attestation/restore/read-only reader composition and exercise actual SQL/search against v18 gold set before marking the path READY. Until then, preserve each candidate as pending/unavailable.

The first OpenCode triage records social fit separately from historical value (`appropriate` / `sensitive` / `intrusive` / `uncertain`). Explicitly intrusive personal-help contexts are not shortlisted or sent to RKB/vision review; sensitive cases remain reviewable, and heritage-restoration appeals are not automatically blocked.

## Current PG→OpenCode integration status — 25 December 2026

The latest checkpoint is still v30 (provider COMPLETE, inner PARTIAL) with existing state Dataset v6 READY. Four UR-025-valid Preview rows remain `unavailable/local_rkb_reader_not_bound`; v30 had 16 planned RKB query intents but **0 actual local OpenCode tool calls, 0 PG executions and 0 passages**.

The current RKB source architecture requires run-scoped Dataset attestation, mounted byte/SHA verification and the existing authenticated WSS native restore owner before `TargetRuntime` exposes its single `rkb_reader` pool. Stage0 does observe Dataset metadata before launch and the lower-level worker can verify a mounted DatasetBasePin, but the current production WSS dispatcher intentionally sends a signed download_ticket instead; test_kaggle_recovery_phases.py explicitly asserts dataset_base/dataset_observation are absent. The controller does not produce the separate run-scoped mounted attestation required by comments acceptance. OpenCode V2 officially documents `mcp.servers` with local stdio and remote Streamable HTTP; a same-process Notebook loopback endpoint is only a candidate, pending exact OpenCode 2.6.7 discovery and model-originated invocation testing. Do not count Python prefetch or external ChatGPT MCP as local PG evidence.

The full dated source trace and next checks are in [RKB_COMMENTS_WORKLOG.md §9.65](RKB_COMMENTS_WORKLOG.md). The goal remains active; no PG/VK writes, new Kaggle run, merge or deploy.


## Previous continuation checkpoint — 26 December 2026 (superseded by f96aefb1)

Latest real monitor remains v30 / Dataset v6 (provider COMPLETE, inner monitor PARTIAL at provider_free_limit). Exact-source review found no new cursor/retry/fairness defect; current stable-ID resume and source/relationship rotation tests remain in place. V30 crawler effective pending backlog rose by 8 because 18 new community sources were discovered while seven community samples were assessed; profile backlog fell by 6. Preserve crawler-first scheduling and resumable queues; do not tune from one partial run.

PG remains NOT READY pending actual same-run provider Dataset mount observation via existing dataset_verify. FIOO remains NOT GRADUATED pending a post-fix raw-call receipt and runtime/cost/capability evidence. See Worklog §9.91, current handoff and Restore Context §9.91. Goal active; goal_done=false.


## Latest continuation checkpoint — 26 December 2026 (window f96aefb1)

The independent PG review confirms a producer→consumer gap: the existing native consumer is fail-closed and ready to consume an independently attested DatasetBasePin, but the current dispatcher sends only a signed download_ticket. A version-qualified KaggleHub ATTACH_DATASOURCE response may expose actual versionNumber and mountSlug; installed version and exact native mount-path equality remain unknown. PG stays NOT READY; no implementation or restore occurred. FIOO remains NOT GRADUATED pending live zero-cost/task-specific evidence. See [RKB_COMMENTS_WORKLOG.md §9.92](RKB_COMMENTS_WORKLOG.md) and current handoff. Goal active; goal_done=false.
