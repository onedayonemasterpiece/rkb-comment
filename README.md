# rkb-comment

Проект подготовки полезных, разнообразных и фактологически обоснованных комментариев к историческим публикациям Калининграда и Восточной Пруссии на основе Региональной базы знаний (РКБ).

## Точка входа

**Калибровка triage и краулер источников:** [исторический отбор + guide registry crawler](docs/approaches/2026-12-22-triage-calibration-and-guide-crawler.md).

**Для восстановления контекста в новом окне:** [RESTORE_CONTEXT.md](RESTORE_CONTEXT.md)

**Историческая фиксация DevCoveer run/secrets:** [ранняя контрольная заметка](docs/approaches/2026-12-22-kaggle-control-plane-restore.md). Handoff и общее состояние описаны в следующем, более позднем документе.

**Целевая архитектура durable handoff:** [Kaggle SQLite + incremental inbox DevCoveer](docs/approaches/2026-12-22-shared-state-and-scheduled-handoff.md) — не реализована; первый пилот пока получает outbox из Kaggle run output.

**Базовое техническое решение:** [ранний документ Kaggle/OpenCode](docs/approaches/2026-12-22-kaggle-monitoring.md) — частично superseded корректировкой выше.

## Требования и рабочие решения

- [USER_REQUIREMENTS.md](docs/requirements/USER_REQUIREMENTS.md) — требования владельца, актуальные UR-001—UR-026. UR-021 описывает сохранение цепочки post → project comment → replies; UR-022 требует естественной вариативной подачи; UR-023 фиксирует постоянную сессию `VK_USER_TOKEN_RKB_COMMENTS` и общий Notebook; UR-024 — мягкий prefilter + OpenCode внутри Kaggle и хранение только shortlist; UR-025/026 уточняют high-confidence shortlist и guide-registry crawler.
- [APPROACH_VARIANTS.md](docs/approaches/APPROACH_VARIANTS.md) — отдельный рабочий реестр подходов, альтернатив и открытых решений. Это не источник требований.
- [Целевая архитектура handoff](docs/approaches/2026-12-22-shared-state-and-scheduled-handoff.md) — future incremental inbox в DevCoveer; текущий crawler получает предыдущую SQLite через private Kaggle input Dataset, а автоматическое сохранение/версирование следующего checkpoint ещё требует отдельной приёмки.
- Сохранённые сводки прежних обсуждений не являются полным оригинальным транскриптом. Восстановленные из них пункты требований явно помечены как пересказ.

## Статус на 22 декабря 2026

> Последняя корректировка отбора: v6 показал, что OpenCode переоценил одно лишь название места/района и фотографии. Поэтому `keep` теперь требует сильного исторического якоря и высокой комментируемости; `maybe` не попадает в очередь ChatGPT. v7 в Kaggle (версия 7 общего Notebook) запущен на действующем реестре 209 VK-источников, 99 профилей + 110 сообществ; завершение и readback описываются только после получения terminal receipt.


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

## Текущая схема мониторинга (после калибровки v6)

- Стартовый roster — все включённые VK-источники из `events-bot.guide_source`: проверено 209 записей, 99 личных профилей и 110 групп; 0 неразрешённых ID и 0 дублей. Это не все 427 записей общей event-таблицы `vk_source`.
- За запуск ротируется ограниченная партия до 24 источников и до двух новых постов на источник. Граф discovery: участники групп, друзья и подписки личных профилей; новые профили/группы проходят отдельный source-triage `include/review/exclude`, автоматически включается только `include`.
- Публикация постов и комментариев выключена. Обращения к РКБ и фактчекинг не входят в этот проход.
- VK pacing: случайная задержка 2,0–4,5 с между запросами, максимум 60 read requests за запуск, немедленный stop на VK error 6/9 или HTTP 429; никаких повторов для обхода ограничения.
- Raw текст и attachments остаются в памяти до prefilter/OpenCode. SQLite получает только высокоуверенные `keep` с оригинальным текстом; `maybe`/`exclude` представлены только `owner_id`, `post_id`, timestamp, decision и checked_at. Для discovery samples текст тоже не сохраняется.
- OpenCode запускается внутри Kaggle, CLI v2 проверяется; используется только `VK_USER_TOKEN_RKB_COMMENTS` и OpenCode key из encrypted private input.

## Исследовательский журнал

- [Аудит доступа к VK до доработки](docs/research/2026-12-22-vk-access-audit.md)
- [VK API методы для discovery личных профилей и сообществ](docs/research/2026-12-22-vk-discovery-api.md)
- [Первоначальные материалы РКБ и правила их трактовки](docs/research/initial-rkb-evidence.md)
- [Схема корпуса публикаций, включая комментарии и replies](docs/research/corpus-schema.md)
- [Редакторский стандарт естественности и вариативности комментариев](docs/research/comment-style-guide.md)
- [Инструкция scheduled ChatGPT task](docs/operations/CHATGPT_SCHEDULED_TASK.md)
- [Кандидаты из индекса TeleMax — не подтверждённые оригиналы VK](docs/research/2026-12-22-telemax-post-index.md)

Каждый существенный шаг фиксировать в рабочем журнале и обновлять [RESTORE_CONTEXT.md](RESTORE_CONTEXT.md), не изменяя требования владельца.
