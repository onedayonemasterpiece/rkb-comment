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

## Статус на 24 декабря 2026 (Kaggle run timestamps in UTC)

> **Последний мониторинговый run — Kaggle kernel v18, COMPLETE.** Existing private kernel `zigomaro/rkb-vk-comments-monitor`, ID `154177798`; run `rkb-vk-comments-monitor-2612232330a63dfc`. Push принят в `23:31:06Z`; Kaggle перешёл в `RUNNING` в `23:35:19Z`, завершился `COMPLETE` в `23:45:50Z`; launcher закончил скачивание/readback в `23:48:22Z`. Inner monitor run `rkb-vk-monitor-20261223T233538Z`, `complete`, `stop_reason=completed`, `stop_stage=cycle_complete`. Это первый после v15 полноценный мониторинговый цикл с clean signed-out OpenCode.

> **OpenCode v18:** официальная установка v2.6.7 внутри Kaggle в новом чистом HOME, без `OPENCODE_API_KEY`, host `auth.json` или иного OpenCode auth. Первичная `opencode/big-pickle` модель дала один успешный ответ, затем один `provider_free_limit`; fallback на `opencode/deepseek-v4.1-flash-free` продолжил без авторизации. Всего 35 физических inference requests: 34 успешных, 1 quota rejection, 0 triage errors. Оценено 26 wall posts и 8 source samples; visual inference не вызывался. Каталог `/inference/v1/models` вернул HTTP 403, но проверенный fallback работал.

> **Результат triage:** 2 550 wall items fetched; 28 стен просмотрено; 27 новых постов; 26 прошли OpenCode assessment; 7 model keep, 5 maybe, 14 exclude и 1 prefilter reject. High-confidence gate пропустил 6 и отклонил 1; в Preview сохранено ровно 6 кандидатов:
> - `1497` — региональная киноистория / съёмки фильма в области (score 78);
> - `124` — Э. Т. А. Гофман и «Щелкунчик» (88);
> - `3183` — «Дом пожарных» на Литовском валу (93);
> - `503` — вилла Арон / ранний кинематограф Кёнигсберга (93);
> - `837` — храм в Правдинске / бывший Фридланд (80);
> - `398` — Роминтенская пуща / Красный лес (84).
> Все шесть остаются Preview/claim, не опубликованными комментариями.

> **SQLite readback:** v18 DB 872 448 bytes, SHA256 `47fefc0b55bc22afc6b2a7ca9643e7ba783c96d0ffbabca771a74babe6e42364`; последняя строка `runs` имеет статус `complete`, `metrics_json` в точности совпадает с `run-receipt.json`. Из v15 сохранены все 36 прежних post keys и 36 queue keys; добавлено по 6 новых, пропусков старых ключей нет. Таблицы `comment_threads` / `comment_replies` пусты; все 42 effect rows в режиме `preview` / `preview_reserved`; provider comment IDs = 0. `comments_or_posts_sent=false`, VK writes = 0.

> **Двухфазная очередь:** после классификации было 26 pending; Preview claim освободил семь записей из истёкшего claim от 22.12 и зарезервировал шесть новых кандидатов с lease до `2026-12-24T23:45:28Z`. Поэтому после claim в SQLite — 27 pending и 15 claimed. Это согласуется с `candidate_queue_pending_after=26` и `candidate_queue_pending_after_claim=27`; строки не потеряны.

> **Входной checkpoint:** v15 SQLite 819 200 bytes, SHA256 `413e3dbfb6ae7af57a1495bff3f005909b56bb1d6d45766857335612b26cd1f4`. Использовался ровно этот файл. Smoke v16/v17 были отдельными диагностическими versions того же kernel slug; v18 восстановил мониторинг на исходном checkpoint.

RKB-stage groundwork is now present in the branch: the first triage can prepare up to two targeted RKB queries, returned hybrid passages are validated against exact passage IDs, and a source-backed `maybe` can pass the shortlist gate. The local `RKB_LOCAL_SEARCH` runtime is **not bound yet**; an unavailable reader falls back to the existing strict textual gate. This is not a live acceptance of the RKB filter. v18 remains the latest live monitor run; no new Kaggle version was started.

The exact RKB PG input has now been identified and metadata-verified read-only: **zigomaro/rkb-pg-checkpoints, version 1164** (base_sequence 62462, schema 49, PostgreSQL 17.11, pgvector 0.8.4). RKB authentication uses its dedicated KAGGLE_RKB_USERNAME / KAGGLE_RKB_KEY pair from /home/dev/.env; the verified owner is zigomaro. The local reader is still unbound because the rkb-comment run-specific provider attestation and standalone restore/Stage0 wiring are not implemented or live-tested. Details and exact hashes: [RKB PG Dataset pin — 24.12.2026](docs/approaches/RKB_LOCAL_DATASET_PIN_20261224.md).

PR #1 остаётся открытым, не merged; production/schedule и VK write path остаются выключенными. Полные receipts и per-model ledger: [RESTORE_CONTEXT §9.18](RESTORE_CONTEXT.md#918-live-kaggle-monitor-v18-clean-signed-out-opencode--24122026), [OpenCode free-model inventory](docs/operations/OPENCODE_FREE_MODEL_INVENTORY.md).

### Новый live Kaggle triage — 22.12.2026

- Kernel: `zigomaro/rkb-vk-comments-monitor`, ID `154177798`, version 6, status `COMPLETE`.
- Kaggle run: `rkb-vk-monitor-20261222T212140Z`; DevCoveer job: `job_9667df2bac27c35a6d2feeac`.
- Реально прочитано 31 wall item / 30 новых записей источника `eto_koenig`; deterministic prefilter исключил 1 запись без текста и вложений.
- OpenCode v2.6.7 / `opencode/big-pickle` внутри Kaggle оценил 29: 18 `keep`, 2 `maybe`, 9 `exclude`. SQLite содержит только 20 выбранных записей, outbox IDs в точности совпадают с SQLite, исключённые не сохранялись.
- 4 из 20 имеют пустой `original_text`, но VK передал текстовое описание video attachment; до отдельного просмотра/проверки самого медиа комментарий по ним не писать.
- Independent SQLite readback: `sources=1`, `posts=20`, `candidate_queue=20`, `runs=1`, `comment_threads=0`, `comment_replies=0`. Ни одного VK write не отправлялось.
- Полные receipts и SQLite сохранены в RKB workspace: `artifacts/codex/kaggle/rkb-comment/rkb-vk-comments-monitor-26122221201b4a96/`.

### Калибровка после failed run v7 — 23.12.2026

- Kaggle kernel `zigomaro/rkb-vk-comments-monitor`, version 7, завершился `Failed`: OpenCode вернул `provider.free-limit`, HTTP 429, `retryAfterMs=3771000`. VK не был причиной отказа; Papermill остановил ячейку до финального outbox/receipt. Уже сохранённые SQLite-данные не потеряны.
- Из частичной SQLite восстановлены все **47 scan marks** (24 публичных сообщества) и перечитаны точные оригиналы VK по `owner_id + post_id`: ни одного отсутствующего оригинала. Ручная оценка: 7 `kept`, 12 `maybe`, 21 `excluded`, 7 `prefilter_excluded`. Важно: старый run receipt сообщал 46 новых постов; 47-й mark относится к частично обработанной последней стене, чьи локальные метрики старый аварийный путь не вернул в общий счётчик. Нельзя считать 46 и 47 одной метрикой.
- Подтверждённая ошибка качества: `https://vk.com/wall-229570191_352` («Багаж истории», Музей истории и культуры Славского района) — анонс выставки о жизни первых переселенцев Калининградской области был понижен до `maybe`. Для конкретной региональной исторической темы исправлены deterministic markers и prompt; generic museum events по-прежнему не должны проходить в `keep` автоматически.
- На этапе настройки Notebook формирует отдельный временный `triage-audit.json` для всех категорий и новых source samples. Это run artifact для ручной проверки, не постоянная SQLite. Перед production полный text audit должен быть выключен.
- Crawler ограничен: 20 источников/run, 1 новый пост на стену, 4 discovery pages по 25 ID, до 4 новых источников на sample (по 5 постов), максимум 24 OpenCode triage calls, 60 VK requests и jitter 2,0–4,5 сек. Сообщества — публичные member lists; профили — публичные followers/friends/subscriptions. Ротация чередует сообщества/профили и типы связей.
- При OpenCode quota/VK rate-limit уже обработанные результаты должны экспортироваться как `partial`; пост с незавершённым inference не получает scan mark.
- Изолированная локальная проверка затронутых Python-модулей и Notebook: **71/71 tests passed**. Это не GitHub Actions и не новый live Kaggle run. Производство, расписание и VK writes выключены.



### Полный разбор live Kaggle Notebook #8 и корректировки

- Kernel `zigomaro/rkb-vk-comments-monitor`, ID `154177798`, version **8**, run `rkb-vk-comments-monitor-261222231936df33` завершился `COMPLETE`. Все пять output-файлов (receipt, Preview, полный audit, SQLite, log) скачаны в RKB workspace.
- Wall triage: 20 источников / 20 новых постов; 1 пустой пост не прошёл prefilter; OpenCode оценил 19 (10 exclude, 9 maybe). **Новых keep — 0.** В outbox 7 старых кандидатов, пришедших из v7 checkpoint; не считать их новыми keep v8.
- Discovery: 4 страницы дали 71 новый ID; модель проверила 3 source sample (2 exclude, 1 review), ещё один профиль недоступен. Все три sample в v8 оказались из members: глобальный порядок pending source sample был смещён к меньшим ID. Исправлено: round-robin между members/followers/friends/subscriptions с курсором в имеющейся SQLite.
- Подтверждённый false negative: [пост о кирхе Побетена](https://vk.com/wall-43714477_1175) был снижен до maybe, потому что модель получила только короткую подводку. Повторный VK wall read обнаружил содержательный оригинал в `copy_history` — кирха XIV века, реставрация, старинные росписи. Теперь prefilter, prompt, candidate handoff и audit учитывают bounded text copy_history и сохраняют provenance исходного сообщения.
- Пустые записи без текста и текстового описания вложения теперь отсекаются до OpenCode; фото/видео-ID не считаются исторической информацией. Текст с конкретной исторической темой остаётся доступен OpenCode.
- Vision необязателен. По тексту уже должна быть местная историческая тема, anchor не ниже plausible и commentability не ниже medium; OpenCode сам выбирает конкретную задачу (опознать объект, прочитать надпись, изучить документ, архитектурную деталь). Только статичное фото, максимум два поста/run, файл до 3 MiB; blank/media-only, видео и аудио не отправляются. Если free vision route не работает, остаётся текстовый triage без остановки запуска.
- OpenCode Console сейчас перечисляет MiMo V2.6 Flash Free и Nemotron 3.5 Super VL Free, а CLI поддерживает `opencode run --file`. Issue #72062 содержит report об `unsupported_media` на free routes, но maintainer сообщил, что не воспроизвёл его на Linux и успешно описал тестовое фото; поэтому доступность следует считать переменной, не гарантированной и не заведомо сломанной.
- Полный аудит v8 показал отсутствие новых keep, поэтому этот запуск не подтверждает улучшение recall. Изменения сейчас закреплены regression tests; новая Kaggle версия ещё не загружена и live-проверки новой vision/repost ветки пока нет.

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

The local search contract now includes the native RKB `fused_search` result and a persistent async-loop bridge for the sync monitor. The latest tested code/test HEAD `6610577` passed compile and all unit tests in workflow `51504658864` (job `159171324949`). The first-stage triage also separates social fit from historical commentability. **The bridge is code/test groundwork; the exact version-pinned PG Dataset has been identified as `zigomaro/rkb-pg-checkpoints@1164`, but its consumer-run attestation and standalone restore/model inputs are not yet bound in this Notebook, so `RKB_LOCAL_SEARCH` remains disabled.** The last live monitor is still v18; no new Kaggle run or VK write occurred. PR #1 remains open and unmerged.


The first OpenCode triage records social fit separately from historical value (`appropriate` / `sensitive` / `intrusive` / `uncertain`). Explicitly intrusive personal-help contexts are not shortlisted or sent to RKB/vision review; sensitive cases remain reviewable, and heritage-restoration appeals are not automatically blocked.
