# RESTORE_CONTEXT — rkb-comment

Последнее обновление: **22 декабря 2026**.

> Актуальная корректировка UR-024: новый pipeline реально прошёл Kaggle live run version 6. 30 постов: 1 prefilter exclude, 29 OpenCode assessments, 18 keep, 2 maybe, 9 exclude, shortlist 20. OpenCode v2.6.7 исполнялся внутри Kaggle; независимый SQLite readback подтвердил 20/20 совпадающих shortlist ID. CI на актуальном HEAD `0a004bd` — 58/58. Старый v1 outbox остаётся диагностическим smoke-test, не shortlist.

## 1. Назначение

Проект предназначен для подготовки интересных, полезных и фактологически обоснованных комментариев к реальным историческим публикациям Калининграда и Восточной Пруссии на основе Региональной базы знаний (РКБ). Это не только исследовательский архив: конечная задача — найти подходящие публикации, проверить их утверждения, подготовить уместный комментарий и, после приёмки этапов система должна автоматически публиковать комментарий к точно идентифицированному посту.

Главная ценность репозитория — непрерывность проекта. Новое окно сначала читает этот файл, затем [USER_REQUIREMENTS.md](docs/requirements/USER_REQUIREMENTS.md), [APPROACH_VARIANTS.md](docs/approaches/APPROACH_VARIANTS.md) и нужные исследовательские документы.



**Состояние на 22.12.2026: первый общий приватный Kaggle Notebook РКБ реально выполнен через DevCoveer → RKB workspace → официальный Kaggle SDK.** `zigomaro/rkb-vk-comments-monitor`, kernel_id `154177798`, version 1, `private=true`, статус `COMPLETE`. Использована исключительно постоянная сессия `VK_USER_TOKEN_RKB_COMMENTS`, взятая из защищённого `/home/dev/.env` РКБ и переданная через encrypted private Dataset. Для первого live-прогона в конфиге задан один источник `eto_koenig`; Notebook не привязан к нему и принимает массив `sources` для сообществ и публичных профилей. Реально получено 31 wall item; 30 постов (24 текстовых, 6 media-only) были сохранены и заведены в очередь старым вариантом до UR-024. Это диагностический smoke-test; его 30 строк не являются shortlist и не должны передаваться как кандидаты в ChatGPT. Никаких VK-комментариев/постов не отправлено.

- **Требования:** [USER_REQUIREMENTS.md](docs/requirements/USER_REQUIREMENTS.md), UR-001—UR-024. UR-021 — сохранять post → exact project comment → replies. UR-022 — разнообразные естественные формулировки без AI-клише и повторяющихся речевых паттернов. UR-023 — использовать `VK_USER_TOKEN_RKB_COMMENTS` и один общий multi-source Notebook. UR-024 — выполнять soft-prefilter и OpenCode triage внутри Kaggle; не хранить тексты отклонённых постов.
- **Текущая ветка:** `chatgpt/restore-kaggle-control-plane-20261222`, [PR #1](https://github.com/onedayonemasterpiece/rkb-comment/pull/1), не merged. Изменения текущей работы сделаны непосредственно в этой ветке.
- **Kaggle читает VK сам:** один приватный Notebook `rkb-vk-comments-monitor` принимает массив `sources` в runtime config; каждая запись может быть сообществом или личным публичным профилем. `utils.resolveScreenName` разрешает тип и ID; `groups.getById` обрабатывает актуальную VK response envelope `groups/profiles`. Постоянная сессия — только `VK_USER_TOKEN_RKB_COMMENTS` из защищённого RKB окружения. Она передаётся в encrypted private input; токен не попадает в Git, Notebook output, receipt или логи.
- **Граница хранения:** wall items читаются в памяти Kaggle. Только `keep`/`maybe` после OpenCode записываются с оригинальным текстом, permalink, owner_id/post_id, автором, датой, метриками, attachment refs и triage; `exclude` не оставляет текстовой/медийной копии в SQLite. Первичное чтение стены через VibePublish не используется.
- **Публикации:** текущий Notebook только read-only. VibePublish остаётся отдельным writer-контуром; debug-публикация ещё не запускается. Не вызывать VibePublish write до проверки preview и отдельного точного target.
- **Код:** `prototype/vk_monitor.py` использует только выделенную `VK_USER_TOKEN_RKB_COMMENTS`, разрешает `screen_name` в community/profile через `utils.resolveScreenName`, разбирает актуальный VK `groups.getById` envelope и читает стены read-only. Также содержит persistence для comment/reply conversation и read-only `wall.getComments` reader. `prototype/comment_quality.py` блокирует явные клише, пустую похвалу, near-duplicate и повторные начала. Это не «детектор ИИ», а редакторский фильтр. Style guide: [comment-style-guide.md](docs/research/comment-style-guide.md).
- **Тесты:** GitHub Actions run `51175349357` на актуальном HEAD `0a004bd` завершился success: `compileall`, `Ran 58 tests` / `58 passed` на Python 3.12, включая компиляцию всех Python-ячеек и проверку line boundaries. Это fixture/unit evidence; live OpenCode inference отдельно принят run v6, reply-thread readback в live ещё не тестировался.
- **История переписки:** схемы `comment_threads` / `comment_replies` и методы persistence уже в Python; receipt реальной VibePublish публикации ещё не подключён к этой схеме. API schema VK описывает `wall.getComments`, `comment_id` и `thread_items_count` (до 10), но получение всех replies и pagination в реальном Kaggle runtime не подтверждены.
- **Границы интеграции:** запуск инициируется `DevCoveer project_action/job_start` в workspace `regional-knowledge-base`; официальный Kaggle SDK использует RKB `KAGGLE_RKB_USERNAME` / `KAGGLE_RKB_KEY`; VK session — исключительно `VK_USER_TOKEN_RKB_COMMENTS`. Live run `rkb-vk-comments-monitor-26122219579c9677` создал private inputs `zigomaro/rkb-vk-comments-secret-26122219579c9677` и `zigomaro/rkb-vk-comments-key-26122219579c9677`. DevCoveer incremental inbox пока не реализован; первый пилот использует Kaggle Notebook output.
- **Реальные данные (исторический smoke-test до UR-024):** live Kaggle read получил 30 wall items сообщества `eto_koenig` (24 с текстом, 6 media-only). Старый прототип сохранил 30 raw entries и 30 queue rows. Эти строки не являются shortlist и не должны разбираться как кандидаты; они не подтверждают новый процесс отбора. Новый Notebook пишет только `keep`/`maybe` после OpenCode.
- **Два live запуска:** прежний channel-specific kernel `zigomaro/rkb-comment-eto-koenig-private-vk-reader` v1 (`kernel_id=154172192`) завершился `ERROR` из-за неверного разбора `groups.getById`; полный Kaggle log сохранён в `artifacts/codex/kaggle/rkb-comment/rkb-comment-eto-koenig-26122219252e4797/`. Новый универсальный kernel `zigomaro/rkb-vk-comments-monitor` v1 (`kernel_id=154177798`) завершился `COMPLETE`. Его DevCoveer launcher job — `job_2a3656f7f0f0192df711667b`, run ID `rkb-vk-comments-monitor-26122219579c9677`. Артефакты: `artifacts/codex/kaggle/rkb-comment/rkb-vk-comments-monitor-26122219579c9677/` — status history, launcher events/receipt, Kaggle session log, `output/preview-outbox.json`, `output/run-receipt.json`, `output/vk-monitor.sqlite3`, `output/rkb-vk-comments-monitor.log`. Проведён независимый SQLite readback: `sources=1`, `posts=30`, `candidate_queue=30`, `runs=1`. Не отправлять VK-комментарии или посты.

**Прочитать при продолжении:** сначала этот снимок, затем [USER_REQUIREMENTS.md](docs/requirements/USER_REQUIREMENTS.md), [архитектура и future incremental handoff](docs/approaches/2026-12-22-shared-state-and-scheduled-handoff.md), [one-off Preview prompt](docs/operations/CHATGPT_SCHEDULED_TASK.md), [корпус и история комментариев/replies](docs/research/corpus-schema.md), [редакторский стандарт](docs/research/comment-style-guide.md), [методика тестирования](docs/testing/2026-12-22-prototype-test-methodology.md).


- [USER_REQUIREMENTS.md](docs/requirements/USER_REQUIREMENTS.md) — единственный текущий реестр требований владельца. Дополнять только новыми требованиями/изменениями, которые владелец прямо сформулировал; не переносить туда решения, выводы, задачи реализации или журнал работы.
- [APPROACH_VARIANTS.md](docs/approaches/APPROACH_VARIANTS.md) — рабочая карта способов и альтернатив; не считать её источником требований.
- Пункты UR-001—UR-010 восстановлены из сохранённых сводок и помечены как пересказ: исходные полные транскрипты старых обсуждений не восстановлены. UR-011—UR-023 происходят из сообщений владельца 22.12.2026.
- Не выдавать пересказ за дословное требование и не утверждать, что все старые варианты полностью восстановлены.

## 3. Цель и этапы проекта

Первая калибровочная выборка: **30–50 последовательных реальных постов** сообщества [«Это Кёниг, детка!»](https://vk.com/eto_koenig), с точными permalink и реальным текстом оригинальных публикаций.

Это начальный этап, необходимый для проверки методов и отбора, а не ограничение конечного проекта и не замена задаче комментирования.

Для каждой записи shortlist сохранять:
- точный VK permalink, дату/время, автора/сообщество;
- полный доступный текст и refs вложений;
- исходную оценку OpenCode и её короткое обоснование;
- после передачи в ChatGPT — отдельные проверяемые утверждения;
- поиск РКБ, точные запросы, источники, авторов, страницы и подтверждающие фрагменты;
- согласие/расхождение источников, альтернативные версии и пробелы;
- подходящую стратегию ответа и причины отказа;
- черновик комментария, риски и статус согласования/публикации.

Только после репрезентативной последовательной выборки оценивать детерминированные признаки и фильтры. Не подгонять фильтры под несколько удачных примеров.

## 4. Стратегии ответа

Ниже — рабочая выжимка из сохранённой сводки; точные формулировки прошлых обсуждений частично не восстановлены.

- **Дополнение:** «Можно добавить ещё один любопытный факт…» — только когда он действительно расширяет публикацию.
- **Альтернативная точка зрения:** «А есть и другое мнение…» — назвать источник/автора и объяснить, что конкретно расходится. Не объявлять одну из версий ошибкой без доказательств.
- **Хронологическое уточнение:** различать идею, проектирование, утверждение, начало работ, завершение этапов и эксплуатацию.
- **Контекст:** документально добавить фон, не обесценивая личное воспоминание.
- **Корректировка:** мягко уточнять проверяемую фактическую ошибку только при ясном превосходстве доказательств.
- **Вопрос/источник:** когда тема интересна, но ключевое утверждение пока не подтверждено.
- **Воздержание:** когда полезного доказуемого дополнения нет.

Не использовать однотипные «водяные» похвалы, искусственные вступления и механическое «можно дополнить» в каждом ответе. Подробнее — в [реестре вариантов](docs/approaches/APPROACH_VARIANTS.md).

## 5. Исправление прежней оценки исследования

Предыдущие ответы создавали впечатление, что уже была разобрана последовательная выборка реальных постов VK. Это не подтверждено.

Фактически:
- выполнялся тематический поиск и чтение фрагментов РКБ;
- использовались внешние поисковые/агрегаторные сведения о сообществе;
- не были собраны подряд тексты 30–50 оригинальных постов с точными permalink;
- не была выполнена разметка такой выборки;
- комментарии в VK не публиковались.

TeleMax 19–20 декабря показал кандидатов по заголовкам/фрагментам. Они записаны как `candidate_only`, без точных permalink и без зачёта в корпус. Пост об дубе у Бабушкино, датированный индексом 2 декабря, не является проверенным постом до получения оригинальной ссылки и текста.

## 6. VibePublish: требование и текущее состояние VK доступа

### Требование владельца от 22.12.2026

Читать и комментировать публичные сообщества VK можно независимо от того, является ли паблик собственным или администрируемым; самостоятельная публикация постов по-прежнему разрешена только в собственные/управляемые паблики. Предпочтительный split: service token для чтения, user token для комментариев и существующей публикации. Изменения должны быть аккуратными, без регрессий, с соблюдением [devserver-simplicity](https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md).

### Что сделано в исходниках 22.12.2026

В репозитории `onedayonemasterpiece/vibepublish` подготовлена чистая ветка непосредственно от актуального `main`:
- **PR:** https://github.com/onedayonemasterpiece/vibepublish/pull/248
- **Branch:** `chatgpt/vk-public-read-comments-clean`
- **Commit:** `d00574bc62e9e7f4f68fd7a66f803b5e1a9bb3ef`
- Compare с GitHub `main`: ahead by 1, behind by 0; ровно 18 файлов по задаче. Предыдущий PR #247 закрыт как superseded из-за унаследованных посторонних изменений; он не merged.
- public feed и точная VK wall-ссылка читаются через VK service/reader, без создания foreign destination binding;
- публичность группы и точная идентичность стены/поста проверяются до чтения/комментария;
- комментарий создаётся через user/editor методом `wall.createComment` с неизменным VK `guid`; точное подтверждение — через `wall.getComment`;
- comment ID сохраняется как `comment_id`, отдельно от ID поста; lost-ACK восстанавливается существующим worker same-attempt reconciliation с тем же `guid`, новый local retry loop не добавлялся;
- для reply используется узкое разрешение на одну операцию; постоянные права binding не расширяются;
- публикация самостоятельных постов остаётся в прежнем маршруте и проходит существующую проверку собственных прав;
- production bootstrap связывает `VK_SERVICE_TOKEN` с reader и актуальный main-approved `VK_USER_TOKEN1` с editor/media. Installer validator и source systemd unit требуют оба selector. Значения секретов не читались.

**Проверки после переноса на актуальный main:** выбранный regression/contract/deployment-набор завершился **167 passed, 187 subtests passed** за 31,49 секунды. Включены публичный feed/item, закрытая стена, точный comment readback, same-GUID lost-ACK recovery (один фактический комментарий), production credential split, сохранение старых own-alias reads, VK destination, URL schema и systemd installer validation.

Полный `pytest -q` в этом devserver ранее остановился при collection с 17 environment errors из-за отсутствующих `telethon` и `playwright`. Никакие зависимости не устанавливались для обхода этого ограничения.

**Текущий статус:** PR #248 открыт, не смержен; production unit не установлен и не перезапускался; реальные VK token scopes и live provider read/comment не проверялись. Никаких VK постов или комментариев не создавалось. Для live-приёмки потребуется отдельный согласованный тестовый пост и безопасная проверка существующих credentials.

Исходный аудит до внесения изменений остаётся здесь: [VK access audit — 22.12.2026](docs/research/2026-12-22-vk-access-audit.md). Его описание отсутствовавших методов относится к состоянию исходного кода до локальной ветки и не должно трактоваться как текущее состояние ветки.

## 7. Первоначальные материалы РКБ

Материалы по дубу в Бабушкино, Мазурскому каналу, послевоенному немецкому населению и спорной датировке церкви зафиксированы в [initial-rkb-evidence.md](docs/research/initial-rkb-evidence.md). Пока ни один из этих сюжетов не сопоставлен с проверенным исходным постом. Не готовить комментарий без такой связи.

## 8. Ограничения проекта

- Не использовать events-bot / events-bot MCP: это другой продукт и другой поток работы.
- Не подменять реальные VK-публикации поисковыми сниппетами, статистикой агрегаторов или результатами поиска РКБ.
- Не угадывать VK ID сообщества или post ID по названию/короткой ссылке.
- Не путать чтение, создание комментария, чтение replies, публикацию самостоятельного wall post и административные полномочия.
- Не обходить закрытые стены, followers/friends и недоступные API-методы.
- Development: сначала preview-only; debug publish — только одноразовая контролируемая проверка на новом посте, который ещё не получал preview/publish reservation.
- Production после приёмки: комментарии полностью автоматические, без per-comment approval; project-wide дедупликация по owner_id + post_id и максимум 40 опубликованных комментариев/день.
- Не включать auto-reply на ответы к комментариям: это будущее направление, не текущая функция.
- Не создавать дополнительные сервисы, БД, очереди, режимы или ручные recovery-процедуры без доказанной необходимости; соблюдать devserver-simplicity.
- Не развёртывать production credentials/units и не считать PR или тесты доказательством live-функции.



**Новый фактически принятый Kaggle run v6 (22.12.2026):** `rkb-vk-monitor-20261222T212140Z` завершился `COMPLETE`. Полный runtime log: `artifacts/codex/kaggle/rkb-comment/rkb-vk-comments-monitor-26122221201b4a96/output/rkb-vk-comments-monitor.log`. Run receipt: `.../output/run-receipt.json`; Preview: `.../output/preview-outbox.json`; SQLite: `.../output/vk-monitor.sqlite3`. Итоговые counts: `new_posts_seen=30`, `prefilter_excluded=1`, `opencode_assessed=29`, `keep=18`, `maybe=2`, `exclude=9`, `shortlisted_posts_saved=20`. Три независимых файла проверены, SQLite read-only readback выполнен.

## 9. Следующие действия

1. Провести RKB fact-check текущего shortlist из run `rkb-vk-monitor-20261222T212140Z`: проверить атомарные claims каждого из 20 выбранных постов и зафиксировать точные passages/страницы, расхождения и полезность комментария. Старый outbox `rkb-vk-comments-monitor-26122219579c9677` не использовать.
2. У четырёх shortlist-записей `original_text` пустой, но есть VK video description. До просмотра/проверки media-content не писать по ним комментарий; пометить `abstain` с точной причиной, если медиа недоступно.
3. Проверить shortlist по тематическому качеству: модель вернула `18 keep` / `2 maybe` / `9 exclude`; при ручной оценке учитывать, что региональная связь может быть implicit. Для последующих ChatGPT задач использовать только `keep`/`maybe` из v6 outbox.
3. Выбрать следующий публичный профиль/сообщество из реестра наблюдаемых источников и проверить multi-source конфиг тем же Notebook `rkb-vk-comments-monitor`; не создавать отдельный kernel на источник. Live group path принят; profile path пока подтверждён unit tests, но не отдельным live источником.
4. Реализовать и проверить round-trip долговременного SQLite checkpoint через private Kaggle Dataset version: upload, exact version readback и восстановление следующего run без потери cursor/дедупликации. До этого output текущего run — артефакт, не постоянное состояние.
5. Отдельно принять VibePublish writer path: точный новый target, create/readback комментария и реальное чтение reply thread через `wall.getComments`. Не тестировать на уже использованном посте и не публиковать без отдельной отладочной приёмки.
6. После нескольких Preview циклов оценить естественность/вариативность, затем проверить глобальные idempotency/cap/dedupe. Production и расписание не включать до отдельной приёмки.
7. Автоответы на replies остаются future-only. Никаких VK comments/posts не отправлять в read-only этапе.

## 9.1 Первый проход RKB fact-check для v6

Проведено 6 поисков по корпусу RKB (лимит одного прохода поиска/чтения соблюдён). Это предварительная проверка тематических кластеров, не закрытый факт-чек всех 20 постов:

- **883617 / 883592 — Дом пожарных и Литовский вал:** подтверждён контекст Закхаймских ворот на пересечении Московского проспекта и Литовского вала, а также историческое значение самого Литовского вала. В проверенных выдачах нет источника, подтверждающего историю именно Дома пожарных, его снос, аварийное состояние, параметры проекта или высотное ограничение 18 м. Не переносить сведения о воротах на здание.
- **883605 — дом на Пульвер-штрассе в Правдинске:** RKB подтверждает Фридланд/Правдинск как место сражения 14 июня 1807 года и отдельную туристическую точку «дом Наполеона». Но найденные passages не доказывают, что Наполеон останавливался именно в доме по указанному VK адресу после битвы в июне 1807 года. В корпусе есть другая запись о ставке Наполеона в Багратионовске 7–17 февраля 1807 года и отдельная запись о пребывании на улице Генеральштрассе 17–18 июня 1812 года; не смешивать эти сюжеты.
- **883590 — Мазурский канал:** подтверждены общая трасса от Мазурского поозерья к бассейну Преголи, история строительства/модернизации и 10 шлюзов 1934–1942 гг., незавершённость работ из-за войны. Номер шлюза у Озерков и перепад 15,5 м найденными passages не подтверждены.
- **883584 — кирха Рудау:** подтверждены остатки кирхи XIV века у нынешнего Мельниково; подпись к иллюстрации 2001 года показывает заложенные оконные и дверные проёмы. Найденные passages не подтверждают все заявленные сведения о нынешней реставрации, археологических находках и актуальном статусе ОКН.
- **883567 — дома Черняховска 1885 года:** RKB подтверждает в целом хорошо сохранившиеся районы застройки XIX века в Черняховске, но не два конкретных дома, год 1885 и адрес.
- **883523 / 883510 — Амалиенау и Ратсхоф:** подтверждены вилльные колонии начала XX века; Ратсхоф развивался по модели города-сада с 1906 года. Это подтверждает региональную/архитектурную релевантность тем, но не содержание приложенных к постам фотографий.

Остальные темы v6 пока не получили достаточной точечной RKB-поддержки в этом проходе. Следующий шаг — отдельно проверить конкретные утверждения и страницы источников по оставшимся постам; пока не писать комментарии. Четыре записи без original_text (883606, 883604, 883590, 883519) требуют отдельного просмотра media; текст описания видео — не замена просмотра самого видео.

## 10. Текущая архитектура первого пилота и future handoff

Первый пилот описан в [one-off Preview task](docs/operations/CHATGPT_SCHEDULED_TASK.md). Целевая архитектура будущего incremental handoff — в [общем документе](docs/approaches/2026-12-22-shared-state-and-scheduled-handoff.md).

- **Текущий рабочий путь:** один общий private Kaggle Notebook `rkb-vk-comments-monitor` принимает массив источников `sources` для сообществ и публичных профилей; разрешает screen_name через `utils.resolveScreenName`; читает `wall.get` с owner filter; держит каждый wall post в памяти, выполняет мягкий deterministic prefilter и OpenCode v2 inference внутри Kaggle. В SQLite/outbox попадают только `keep`/`maybe` с original_text, permalink, owner_id/post_id, метриками, attachment refs и triage rationale; `exclude` не сохраняются.
- **Session policy:** только постоянная `VK_USER_TOKEN_RKB_COMMENTS` из защищённого RKB `.env`, доставляемая через encrypted private Dataset. Никаких generic `VK_USER_TOKEN`/`VK_SERVICE_TOKEN`, session fallback или секретов в output.
- **Live evidence нового triage:** `zigomaro/rkb-vk-comments-monitor`, kernel ID `154177798`, version 6, `COMPLETE`; Kaggle run ID `rkb-vk-monitor-20261222T212140Z`; DevCoveer launcher job `job_9667df2bac27c35a6d2feeac`. Источник `eto_koenig`: 31 wall item fetched, 30 новых items returned, 1 deterministic prefilter exclusion, 29 OpenCode assessments (`18 keep`, `2 maybe`, `9 exclude`), 20 saved/enqueued. Runtime `opencode v2.6.7`, model `opencode/big-pickle`, VK session `VK_USER_TOKEN_RKB_COMMENTS`. Независимый SQLite readback: `sources=1`, `posts=20`, `candidate_queue=20`, `runs=1`; outbox/SQLite identity and triage match; excluded posts absent. 4 shortlisted posts have blank `original_text` but non-empty VK video description; they require media review/abstain before comment.
- **Current handoff:** `preview-outbox.json` нового run содержит только shortlist, если receipt подтверждает завершённый prefilter/OpenCode triage. Старый outbox run `rkb-vk-comments-monitor-26122219579c9677` сформирован до UR-024 и не подходит для RKB-фактчека. `run-receipt.json` и SQLite остаются в Kaggle run output; automatic private Dataset checkpoint versioning и DevCoveer inbox пока не реализованы.
- **Replies:** код содержит `wall.getComments` read-only adapter и conversation storage, но live format/fullness replies не проверены. Отсутствие replies фиксировать только после successful provider read.
- **Writer boundary:** VibePublish остаётся отдельным writer-контуром; исходные стены читаются напрямую из Kaggle. Ни comments/posts не отправлялись; auto-reply на replies не внедрять.
- **Future only:** incremental inbox в существующем DevCoveer public MCP может заменить one-off output, если будет доказана потребность. MCP tools/endpoint не реализованы; не добавлять второй сервис/очередь заранее.

## 11. Основные ссылки

- Репозиторий: https://github.com/onedayonemasterpiece/rkb-comment
- Восстановление контекста: https://github.com/onedayonemasterpiece/rkb-comment/blob/main/RESTORE_CONTEXT.md
- Требования владельца: [USER_REQUIREMENTS.md](docs/requirements/USER_REQUIREMENTS.md)
- Варианты подходов: [APPROACH_VARIANTS.md](docs/approaches/APPROACH_VARIANTS.md)
- Сообщество: https://vk.com/eto_koenig
- [VK access audit](docs/research/2026-12-22-vk-access-audit.md)
- [Initial RKB evidence](docs/research/initial-rkb-evidence.md)
- [Corpus schema, включая комментарии и replies](docs/research/corpus-schema.md)
- [Общая архитектура и incremental handoff](docs/approaches/2026-12-22-shared-state-and-scheduled-handoff.md)
- [Инструкция scheduled ChatGPT task](docs/operations/CHATGPT_SCHEDULED_TASK.md)
- [Методика тестирования](docs/testing/2026-12-22-prototype-test-methodology.md)
- [TeleMax candidate index](docs/research/2026-12-22-telemax-post-index.md)
