# rkb-comment

Проект подготовки полезных, разнообразных и фактологически обоснованных комментариев к историческим публикациям Калининграда и Восточной Пруссии на основе Региональной базы знаний (РКБ).

## Точка входа

**Калибровка triage и краулер источников:** [исторический отбор + guide registry crawler](docs/approaches/2026-12-22-triage-calibration-and-guide-crawler.md).

**Бесплатные OpenCode-модели и проверка fallback:** [inventory и статус доступности](docs/operations/OPENCODE_FREE_MODEL_INVENTORY.md).

**Правила для всех агентов:** [AGENTS.md](AGENTS.md) — контекст, DevCoveer/Kaggle control plane, метрики и handoff.

**Для восстановления контекста в новом окне:** [RESTORE_CONTEXT.md](RESTORE_CONTEXT.md)

**Историческая фиксация DevCoveer run/secrets:** [ранняя контрольная заметка](docs/approaches/2026-12-22-kaggle-control-plane-restore.md). Handoff и общее состояние описаны в следующем, более позднем документе.

**Целевая архитектура durable handoff:** [Kaggle SQLite + incremental inbox DevCoveer](docs/approaches/2026-12-22-shared-state-and-scheduled-handoff.md) — не реализована; первый пилот пока получает outbox из Kaggle run output.

**Базовое техническое решение:** [ранний документ Kaggle/OpenCode](docs/approaches/2026-12-22-kaggle-monitoring.md) — частично superseded корректировкой выше.

## Требования и рабочие решения

- [USER_REQUIREMENTS.md](docs/requirements/USER_REQUIREMENTS.md) — требования владельца UR-001—UR-029. UR-029 задаёт обязательную прозрачность per-run metrics для постоянного мониторинга, crawler, публикаций и реального OpenCode usage.
- [APPROACH_VARIANTS.md](docs/approaches/APPROACH_VARIANTS.md) — отдельный рабочий реестр подходов, альтернатив и открытых решений. Это не источник требований.
- [Целевая архитектура handoff](docs/approaches/2026-12-22-shared-state-and-scheduled-handoff.md) — future incremental inbox в DevCoveer; текущий crawler получает предыдущую SQLite через private Kaggle input Dataset, а автоматическое сохранение/версирование следующего checkpoint ещё требует отдельной приёмки.
- Сохранённые сводки прежних обсуждений не являются полным оригинальным транскриптом. Восстановленные из них пункты требований явно помечены как пересказ.

## Статус на 23 декабря 2026

> **Последний завершённый live run — Kaggle Notebook #14: kernel COMPLETE / monitor receipt PARTIAL (23.12.2026 21:33:04Z).** Run rkb-vk-comments-monitor-261223212642e90a. Crawler-first order фактически отработал: 4 discovery pages, 70 новых ID (22 communities/48 profiles), первый community sample прочитал 5 постов; первый OpenCode source request сразу получил provider_free_limit. Monitor wall stage не запускался. OpenCode: 1 попытка /0 успешных /1 quota rejection, Big Pickle. VK request count=6, rate limit false, VK writes=0. Preview=0; post triage=0. Новые decision/gate counters присутствуют в receipt, vk_requests_count — numeric, vk_requests_made — boolean. runs.metrics_json в SQLite в точности совпадает с receipt.

> **v14 SQLite checkpoint:** 819200 bytes, SHA256 5dcf608ebb7cfa1d1a3207877d8dff731d31ff54ccb6d67035396a1dcce8e626. Кандидатная очередь: 16 claimed /20 pending. 20 pending — возврат предыдущего 20-кандидатного claim после истечения lease 21:30:52Z, а не новые кандидаты v14. Четыре v13 candidates и их claims сохранены.

> **Quota finding:** v13 (27m до v14) сделал 25 успешных Big Pickle calls и затем получил provider_free_limit; v14 первой же source inference попыткой снова получил provider_free_limit. Retry interval provider не выдал. Это подтверждает, что лимит не является фиксированной квотой на отдельный run; провайдерский пул оставался исчерпанным/был использован другим трафиком. Немедленный v15 не запускать, чтобы не расходовать бесполезные попытки; проверить capacity перед следующим run.

> **Inventory diagnostic:** v14 сохранил только `error_type=HTTPError`, без собственного numeric HTTP status. Последующий отдельный read-only GET к тому же `/inference/v1/models` на DevCoveer с тем же сохранённым OpenCode API credential source, который использовал v14 launcher, вернул **HTTP 403** (request-id `a6eaaba85ee4ebb6-YYZ`). По [документации OpenCode](https://opencode.ai/docs/console/api/models/) это означает, что ключу не разрешено перечислять модели; для service account и Custom keys требуется `Models: Read`. Это подтверждённая проблема прав каталога в credential-контексте, но не запись HTTP-кода из самого Kaggle v14. PR #1 добавляет безопасное сохранение `http_status`; response body, headers и credentials не сохраняются. Правка ещё не загружена в Kaggle, v15 не запускался.

> **v14 build/runtime:** Kaggle version 14 использовал Notebook blob `4cd7e3b7c30e8776f192c4979e1e8590207d315c` и embedded module commit `000b985b1cd88992c7b9e3d59a04d4dcade944d5`. Crawler-first phase order: discovery → up to 10 crawler source samples → up to 28 monitor wall decisions; caps unchanged 28/10/4. Roster 209 (110/99), private inputs READY. Последняя code/test revision в открытом PR #1 — `eadebecdae7481a967d475038fdc64dd1ae6edbc`, Notebook blob `ccb6ecc1026a5a4ce3f0c7ef94281eb805e8af66`; GitHub Actions run [51448658725](https://github.com/onedayonemasterpiece/rkb-comment/actions/runs/51448658725) на этом точном source/test revision завершился success (compile + unit tests). Текущий PR branch HEAD — `b2e7809cbf1154855903072ac206c74e41be21dd`; шесть коммитов после проверенной source/test revision меняют только README и операционные handoff-документы, не Notebook и тесты. Диагностическая правка ещё **не загружена в Kaggle**. [Полный v14 receipt, hashes и SQLite evidence](RESTORE_CONTEXT.md#915-kaggle-version-14--crawler-first-live-acceptance-provider-quota-exhausted-at-first-source-decision--23122026).

PR #1 открыт, не merged; production/schedule/VK writes выключены.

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
