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

> **Последняя попытка — Kaggle kernel v24, ERROR до запуска monitor; последняя пригодная точка данных — v23.** Existing private kernel `zigomaro/rkb-vk-comments-monitor`, ID `154177798`; v24 run `rkb-vk-comments-monitor-26122416448f1c3e`, attempt 6/8. Root cause: JSON source array of the 15 KB `rkb-filter-and-opencode` Notebook cell collapsed to one line without newlines and began with a Python comment, so the monitor body was commented out and `run_result` was never assigned. v24 has no monitor receipt/Preview/audit/SQLite and no monitor metrics. Continue from v23 SQLite (1,200,128 bytes; SHA-256 `5c2d78bf78bac078b4419fd664f70cced93f778499884e4fbc79e048ad296bcc`). PR #1 remains open/unmerged; no VK writes.

> **Последняя пригодная точка данных — v23 (provider COMPLETE, inner monitor PARTIAL); v24 — ERROR до monitor.** Roster: 209 guide sources (110 communities / 99 profiles); permanent monitor after run: 113 communities / 98 profiles; crawler registry: 112 communities / 372 profiles. Monitor selected/scanned/blocked: communities 14/10/0; profiles 14/9/0. Wall: 19 pages, 1,596 items, 33 skipped, 19 new posts. Deterministic filter: 19 pass / 0 reject (audit-derived); OpenCode: 19/19 assessed, 0 errors; 3 keep / 3 maybe / 13 exclude; high-confidence gate 3 pass / 0 reject. Three Preview candidates all pass UR-025.
> **Crawler v23:** 25 unique IDs discovered. Communities: 1/1/0 root pages; 7/7 samples, 35 posts, 7 triaged (1 included, 6 excluded); pending backlog 96→89 (−7). Profiles: 0/0/0 root pages; 13 attempted / 8 completed / 5 blocked, 32 posts, 8 triaged (2 reviewed, 6 excluded); 25 added to crawler registry; pending backlog 309→321 (+12). Total crawler sample posts 67, separate from 1,596 monitor wall items.
> **Queue v23:** 57 physical candidate rows = 12 pending + 25 claimed + 20 legacy abstained. All 37 active rows pass UR-025; all three Preview IDs match active claims. Do not count the 20 abstained legacy rows as active.
> **OpenCode v23 / live boundary:** 34 physical model requests, all 34 successful on DeepSeek, no quota rejection. This was before the round-robin code change; multi-model distribution remains unvalidated live because v24 failed before inference. Web Search is off and Web Fetch denied, with zero observed calls. Kaggle-local RKB reader unavailable/0 requests, but the separate authorized ChatGPT RKB MCP stage completed 6/6 searches / 18 passages for the v23 Preview. VK reads 60; VK writes/comments/posts/replies 0.
> **Checkpoint v23:** SQLite 1,200,128 bytes, SHA-256 `5c2d78bf78bac078b4419fd664f70cced93f778499884e4fbc79e048ad296bcc`; run receipt has 142 metrics and exact SQLite `runs.metrics_json` equality; all 11/11 output files verified. v21 and v22 remain the two full `cycle_complete` runs (2/5); v23 is a real partial monitor+crawler result.

**Текущая code-граница:** code-bearing repair commit `e12397a70cecffdfbe42b8d84f4944a6a157e78d`; Notebook blob `aa9db9d2db0f0e2c95f1ed5ea0640665560e0ac3`; wiring-test blob `21e5bc0872f6c08fabbbf89150ad57c5ebfd9c01`. The Notebook cell is line-split (295 JSON source-line entries / 296 physical lines), binds `run_result` before claim cell use and has `max_requests=80`. It also contains multi-model round-robin. The PR has subsequently advanced through docs-only commits; fetch live PR #1 HEAD for every test/code action. No exact-latest-head test/Actions result is claimed. Next step: run focused wiring regression and full suite against exact fetched HEAD; only then re-attest v23 and consider v25 / attempt 7/8. v24 remains invalid and must not be repeated.

**Текущая code-граница:** v22 использовал module commit `4318ca767e2069f82ffb47535545ced684373601` и Notebook blob `1377018e8ff0ef413372b3c3becec2b8fc4d91c5`. После v22 PR HEAD продвинут до `228c8e38f618e1187bb3d0224513407e693c13d2`: parent `9f4d632f814e15a3ec8367ad0d8ca9c878bb46d5` увеличивает существующий bounded crawler sampling/decision cap 10→20; HEAD обновляет wiring tests. Это изменение ещё не прошло точный unit suite и не исполнялось в Kaggle. Предыдущий suite 99/99 относится к commit `4318ca7`, а не к новому HEAD.

Полный актуальный handoff: [RKB_COMMENTS_HANDOFF.md](docs/operations/RKB_COMMENTS_HANDOFF.md); append-only журнал: [RKB_COMMENTS_WORKLOG.md](RKB_COMMENTS_WORKLOG.md); receipts, hashes и метрики: [RESTORE_CONTEXT.md §9.39](RESTORE_CONTEXT.md#939-v24-serialization-failure-rkb-candidate-enrichment-and-model-pool-update--2026-12-24). Следующий шаг — получить live PR #1 HEAD через GitHub, подтвердить неизменность Notebook blob `aa9db9d...` и wiring-test blob `21e5bc0...`, затем выполнить focused Notebook-wiring regression и полный suite на этом точном SHA. Только после успешных тестов и повторной проверки v23 checkpoint можно рассматривать v25 / attempt 7/8; v24 не повторять. До этого нового Kaggle push нет; VK writes=0.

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

The local search contract includes the native RKB `fused_search` result and a persistent async-loop bridge for the sync monitor. **The bridge remains code/test groundwork; the exact version-pinned PG Dataset is `zigomaro/rkb-pg-checkpoints@1164`, but consumer-run attestation and standalone restore/model inputs are not bound in the Notebook, so `RKB_LOCAL_SEARCH` remains disabled.** The v23 Preview nevertheless received six successful ChatGPT-side RKB MCP searches and 18 passages; see [candidate evidence](docs/research/RKB_PREVIEW_EVIDENCE_v23_20261224.md). The latest v24 push failed before the monitor because Notebook JSON serialization collapsed the main code cell into a single comment line; v23 remains the last valid partial checkpoint. Current PR HEAD `e12397a70cecffdfbe42b8d84f4944a6a157e78d` contains the repaired line-split cell, `run_result` wiring test and round-robin model pool, but exact-head tests and live validation are pending. PR #1 remains open and unmerged; no VK write occurred.


The first OpenCode triage records social fit separately from historical value (`appropriate` / `sensitive` / `intrusive` / `uncertain`). Explicitly intrusive personal-help contexts are not shortlisted or sent to RKB/vision review; sensitive cases remain reviewable, and heritage-restoration appeals are not automatically blocked.
