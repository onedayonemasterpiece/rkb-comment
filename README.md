# rkb-comment

Проект подготовки полезных, разнообразных и фактологически обоснованных комментариев к историческим публикациям Калининграда и Восточной Пруссии на основе Региональной базы знаний (РКБ).

## Точка входа

**Калибровка triage и краулер источников:** [исторический отбор + guide registry crawler](docs/approaches/2026-12-22-triage-calibration-and-guide-crawler.md).

**Для восстановления контекста в новом окне:** [RESTORE_CONTEXT.md](RESTORE_CONTEXT.md)

**Историческая фиксация DevCoveer run/secrets:** [ранняя контрольная заметка](docs/approaches/2026-12-22-kaggle-control-plane-restore.md). Handoff и общее состояние описаны в следующем, более позднем документе.

**Целевая архитектура durable handoff:** [Kaggle SQLite + incremental inbox DevCoveer](docs/approaches/2026-12-22-shared-state-and-scheduled-handoff.md) — не реализована; первый пилот пока получает outbox из Kaggle run output.

**Базовое техническое решение:** [ранний документ Kaggle/OpenCode](docs/approaches/2026-12-22-kaggle-monitoring.md) — частично superseded корректировкой выше.

## Требования и рабочие решения

- [USER_REQUIREMENTS.md](docs/requirements/USER_REQUIREMENTS.md) — требования владельца, актуальные UR-001—UR-028. UR-021 описывает post → project comment → replies; UR-022 — естественность и вариативность; UR-023 — выделенную сессию `VK_USER_TOKEN_RKB_COMMENTS` и общий Notebook; UR-024/025 — triage и high-confidence shortlist; UR-026 — реестр и ограниченный crawler; UR-027 — обязательный полный аудит всех решений в калибровочной фазе; UR-028 — необязательная gated vision-проверка с текстовым историческим якорем.
- [APPROACH_VARIANTS.md](docs/approaches/APPROACH_VARIANTS.md) — отдельный рабочий реестр подходов, альтернатив и открытых решений. Это не источник требований.
- [Целевая архитектура handoff](docs/approaches/2026-12-22-shared-state-and-scheduled-handoff.md) — future incremental inbox в DevCoveer; текущий crawler получает предыдущую SQLite через private Kaggle input Dataset, а автоматическое сохранение/версирование следующего checkpoint ещё требует отдельной приёмки.
- Сохранённые сводки прежних обсуждений не являются полным оригинальным транскриптом. Восстановленные из них пункты требований явно помечены как пересказ.

## Статус на 23 декабря 2026

> Live Kaggle Notebook #8 завершился `COMPLETE`: 20 стен, 1972 wall items, 20 новых постов, 1 deterministic prefilter exclusion, 19 OpenCode assessments (10 exclude / 9 maybe), **0 новых keep**. Семь записей в Preview были унаследованы из v7, это не результат v8. Discovery: 4 страницы, 71 новый ID, 3 source samples (2 exclude / 1 review), один закрытый профиль. Ни rate-limit, ни VK writes не было. Ручной разбор выявил пропущенный текст в `copy_history` у репоста о кирхе XIV века; это исправлено. Добавлены fair sampling по типам discovery relation и необязательная vision-проверка с текстовым anchor gate. Изолированная проверка текущего Notebook и модулей: **81/81 тестов passed**. Kaggle Version #9 (run `rkb-vk-comments-monitor-2612230009b7a751`) реально запустился, но завершился `ERROR`: embedded source cell объявляла module source строками и не исполняла их, поэтому ячейка цикла упала с `NameError: Portfolio is not defined`. VK API calls не начались; независимый readback показал SQLite v9 идентичной v8 по семи таблицам/counters. Исправление: execute both embedded modules in their own module namespace and export `Portfolio`, `VKReader`, `run_preview_cycle`, `collect_wall`; добавлен regression-test, который исполняет embedded cell. Kaggle Version #10 загружена: run `rkb-vk-comments-monitor-26122300221f71d7`, status `QUEUED`, failure_message пустой; использует новый executable-embedded Notebook blob `806598003e6fef68baae2037c450dcad998dc8ab` и module commit `4c50824d1f5f314307da8e662745127c87097e11`, state dataset побайтно равен v8 checkpoint. Runtime acceptance v10 ещё не засчитана.


- Цель проекта — рабочий процесс фактологически обоснованного комментирования; исследование первых 30–50 последовательных реальных постов — этап калибровки, а не предел проекта.
- Первый live Kaggle run общего Notebook `zigomaro/rkb-vk-comments-monitor` v1 завершился `COMPLETE` до внедрения тематического triage. Это был технический smoke-test чтения: VK вернул 31 запись, 30 были сохранены как диагностический corpus (24 с текстом, 6 media-only). Эти 30 записей не являются shortlist и не считаются кандидатами для окон ChatGPT.
- Материалы РКБ по трём темам найдены (дуб в Бабушкино, хронология Мазурского канала, немецкое население 1945–1948); расхождение дат исторической церкви остаётся нерешённым. Новые 20 shortlist ещё не прошли fact-check по РКБ, поэтому verified RKB claim/post pairs пока 0. TeleMax дал 10 `candidate_only` тем, но не предоставил прямые permalink и оригинальные тексты.
- В VibePublish открыт [PR #248](https://github.com/onedayonemasterpiece/vibepublish/pull/248), HEAD `c94ea40e8db471ba460a4f3c2f783a12910d5061`; не смержен и не установлен. Исправлены два устаревших regression fixtures. Локально 9 targeted public-read tests passed; credential test прошёл `py_compile`, полный локальный запуск заблокирован отсутствующим `telethon`; широкий локальный runtime-набор также выявил 15 отдельных SVG/resvg environment failures при 32 passing. GitHub Actions run [51062578680](https://github.com/onedayonemasterpiece/vibepublish/actions/runs/51062578680) на этом HEAD завершился **success**: все 6 jobs passed (verify/Core recovery и Telegram P0 на Python 3.12/3.13). Live read exact permalink и production rollout по-прежнему не проверены.
- Никаких VK-комментариев и постов в рамках этой работы не отправлялось. Kaggle run: `rkb-vk-comments-monitor-26122219579c9677`; private kernel `zigomaro/rkb-vk-comments-monitor` v1, kernel_id `154177798`; session `VK_USER_TOKEN_RKB_COMMENTS`.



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
