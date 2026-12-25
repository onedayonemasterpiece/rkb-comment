# rkb-comment

> **Active Task Launcher goal:** `rkb-comments`. Read and continuously update the [canonical handoff](docs/operations/RKB_COMMENTS_HANDOFF.md) and append discoveries/decisions to the [worklog](docs/operations/RKB_COMMENTS_WORKLOG.md); read the [goal contract](docs/operations/SHORTLIST_GOAL.md) each window. Task Launcher interval: 20 minutes with prompt-level overlap checks. The goal prepares the shortlist only; final comment writing and publishing are downstream.


> **Active engineering goal:** prepare and balance the durable VK post shortlist only. Scope, required per-run metrics and finite acceptance criteria: [SHORTLIST_GOAL.md](docs/operations/SHORTLIST_GOAL.md). Live context and continuously saved decisions: [RKB_COMMENTS_HANDOFF.md](docs/operations/RKB_COMMENTS_HANDOFF.md) and [RKB_COMMENTS_WORKLOG.md](docs/operations/RKB_COMMENTS_WORKLOG.md). Final comment writing and publishing are downstream and out of scope.


Проект подготовки полезных, разнообразных и фактологически обоснованных комментариев к историческим публикациям Калининграда и Восточной Пруссии на основе Региональной базы знаний (РКБ).

## Точка входа

**Калибровка triage и краулер источников:** [исторический отбор + guide registry crawler](docs/approaches/2026-12-22-triage-calibration-and-guide-crawler.md).

**Бесплатные OpenCode-модели и проверка fallback:** [inventory и статус доступности](docs/operations/OPENCODE_FREE_MODEL_INVENTORY.md).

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

## Статус на 25 декабря 2026 (Kaggle run timestamps in UTC)

> **Последний валидный checkpoint — v25; последняя попытка — v26 / 8 из 8.** v25 run `rkb-vk-monitor-20261224T181807Z`: provider COMPLETE / inner monitor PARTIAL; SQLite 1,220,608 bytes, SHA-256 `6666976f1edab41b29f94b9036c39516ecc3abdfa39fd1b54bfb95f2164f289d`; attestation `op_ac7fdd5f4f92d13cfccd6d7c` 11/11; official SDK Dataset v2 readback `op_df2cb3d1f9ae9ef14441eeb8` matched. v26 was terminal ERROR / outer TIMEOUT (operation `op_77c48928ccbd492f8482a4cb`, job `job_019b5e04e875f130eab3729c`); five required outputs absent. No retry, v27 or ninth push.

> **PR #1 live HEAD at the start of Window54:** `897a8f4d2c31450131a2e58c9605646df650793a`, OPEN / unmerged, branch `chatgpt/restore-kaggle-control-plane-20261222`. Current executable blobs remain module `a9006ea98ca6226d3985d61ba0c15857c6841c3c`, Notebook `134599830c487c7b317a9667843951cd692ac268`, monitor tests `7947a8c2f8802b66c056653582b6ae5daa5ea9d5`, wiring tests `7d845781a0d9f61edfb49cffb5259b1fadb1d52e`. The full exact-blob suite previously passed 132/132 (Window51); the focused replay regression passed 1/1 in Window54. No CI or live-runtime result is implied.

> **v25 interrupted crawler sample re-attestation:** SQLite bytes and SHA matched the accepted checkpoint; `integrity_check=ok`, read-only/query_only. Row `(-216591354,14434964,subscriptions)` remains `state=new`, `reviewed_at=NULL`; actual `sample_json` is 710 bytes (not 660), SHA-256 `99824483860e5a83a9959bc5dfde728cb413a226a7311f9282bc79139016006e`. It stores five post IDs/dates/text lengths/attachment counts only. The v25 `triage-audit.json` preserves transient texts of 278, 1,190 and 542 characters and records `triage_error/opencode_timeout`.

> **Replay result and limitation:** current PR code reuses persisted `sample_json` without repeating VK reads; `test_pending_source_sample_is_reused_after_interrupted_triage` passed 1/1. This only proves no-refetch behavior. The replay path does not load text excerpts from `triage-audit.json`, so resumed OpenCode receives metadata-only evidence, not the same text context as the interrupted attempt. This remains a source-triage quality gap. Do not mutate v25 or persist raw post text to conceal it.

> **Last real-run metrics remain v25:** 11 VK requests; monitor walls scanned 0/0 and new posts 0; one community root page; 21 new profile IDs; sample attempts 5 / assessed 4 / error 1; communities pending 89→88, profiles 321→339; candidate queue pending 12→12; Preview 0 and RKB calls due 0. OpenCode usage 6 physical requests (4 successes, 1 free-limit, 1 timeout), 7-model pool. No new real-run metric row this window.

> **Acceptance remains incomplete.** Five comparable accepted cycles, two consecutive clean audits, final-five backlog non-growth by source type, post-fix runtime Web Search/Web Fetch isolation, live eight-model distribution and same-window RKB receipts for every future Preview remain unproven. Historical RKB evidence covers 25 candidates / 47 of 47 successful authorized searches. Kaggle attempt budget is exhausted at 8/8; continue offline-only. VK writes=0; no RKB/VK write, merge or deploy; `goal_done=false`.


> **Window55 offline validation and crawler contract finding:** PR #1 live HEAD at window start was 0b9aa9eb79862f6998004d4828ae003b573355f3 (OPEN / unmerged). A fresh snapshot of exact-ref files passed full pytest -q tests **132/132** (operation op_b18af864ee232dedfd3d076e); focused replay regression 1/1 (op_3c39c2f0f05a394155374ebe). Exact-module experiment op_201f66dfed53500d59b5f346 proved resumed source triage receives metadata without text_sample and that a review decision is not requeued for reassessment. No runtime code was changed; the defect needs a single policy-compatible fix that preserves metadata-only SQLite and UR-026. No new run metrics; v25 remains latest valid data, v26 exhausted 8/8, no Kaggle/VK/RKB writes or deployment.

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

The monitor has a two-stage historical-basis filter: OpenCode proposes up to two precise RKB queries, the existing RKB hybrid result is compared to the exact post subject, and only direct same-subject support can promote a suitable `maybe`. Context-only matches (another building in the same city/district, generic district history, another film) cannot be marked `supported`.

The local search contract includes the native RKB `fused_search` result and a persistent async-loop bridge for the sync monitor. **The bridge remains code/test groundwork; the exact version-pinned PG Dataset is `zigomaro/rkb-pg-checkpoints@1164`, but consumer-run attestation and standalone restore/model inputs are not bound in the Notebook, so `RKB_LOCAL_SEARCH` remains disabled.** The v23 Preview nevertheless received six successful ChatGPT-side RKB MCP searches and 18 passages; see [candidate evidence](docs/research/RKB_PREVIEW_EVIDENCE_v23_20261224.md). The latest pushed attempt is v26 / 8 of 8. The provider reached terminal ERROR after the monitor had begun; the supplemental recovered SQLite is diagnostic only, while the official manifest lacks the required receipt, Preview and audit, so v25 remains the last valid checkpoint. The specific post-triage failure was an OpenCode JSON parser ValueError escaping the existing partial-stop handler; current PR #1 maps non-vision `invalid_json` to `TriageUnavailable` without weakening UR-025 or changing model rotation. The tested code-bearing revision was `9b2b7821e992387711679a71da4963673010010b`; the PR subsequently advanced through docs-only commits, leaving Notebook blob `017242bf2eb9b3e6da96149b34ede5f3d3496f32` and wiring-test blob `8b57bcaffd983347a5aaade8c9eb9f7ac17aca6e` unchanged at the pre-sync live head. The exact-revision isolated suite passed 129/129 tests plus compileall. An additional offline integration executed the actual `rkb-preview-output` cell after an `invalid_json` partial stop and verified the audit, required outputs, SQLite integrity and exact metrics/receipt match. GitHub Actions has no run/status and no post-fix live Kaggle run is allowed because attempt 8/8 exhausted the push budget. PR #1 remains open/unmerged; VK writes remain zero.


The first OpenCode triage records social fit separately from historical value (`appropriate` / `sensitive` / `intrusive` / `uncertain`). Explicitly intrusive personal-help contexts are not shortlisted or sent to RKB/vision review; sensitive cases remain reviewable, and heritage-restoration appeals are not automatically blocked.
