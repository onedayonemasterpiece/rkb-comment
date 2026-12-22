# RESTORE_CONTEXT — rkb-comment

Последнее обновление: **22 декабря 2026**.

## 1. Назначение

Проект предназначен для подготовки интересных, полезных и фактологически обоснованных комментариев к реальным историческим публикациям Калининграда и Восточной Пруссии на основе РКБ. Мониторятся как сообщества, так и личные стены пользователей. В development сначала работает preview-only: ChatGPT показывает текст комментария в ответе задачи; после перехода в production VibePublish публикует комментарии полностью автоматически, без согласования каждого текста.

Главная ценность репозитория — непрерывность проекта. Новое окно сначала читает этот файл, затем [USER_REQUIREMENTS.md](docs/requirements/USER_REQUIREMENTS.md), [APPROACH_VARIANTS.md](docs/approaches/APPROACH_VARIANTS.md) и нужные исследовательские документы.

## 2. Требования владельца — отдельный неизменяемый слой

- [USER_REQUIREMENTS.md](docs/requirements/USER_REQUIREMENTS.md) — единственный текущий реестр требований владельца. Дополнять только новыми требованиями/изменениями, которые владелец прямо сформулировал; не переносить туда решения, выводы, задачи реализации или журнал работы.
- [APPROACH_VARIANTS.md](docs/approaches/APPROACH_VARIANTS.md) — рабочая карта способов и альтернатив; не считать её источником требований.
- Пункты UR-001—UR-010 восстановлены из сохранённых сводок и помечены как пересказ: исходные полные транскрипты старых обсуждений не восстановлены. UR-011—UR-019 происходят из сообщений владельца 22.12.2026; UR-009 superseded прямым уточнением о полностью автоматическом production и preview-first development.
- Не выдавать пересказ за дословное требование и не утверждать, что все старые варианты полностью восстановлены.

## 3. Цель и этапы проекта

Первая калибровочная выборка: **30–50 последовательных реальных постов** сообщества [«Это Кёниг, детка!»](https://vk.com/eto_koenig), с точными permalink и реальным текстом оригинальных публикаций.

Это начальный этап, необходимый для проверки методов и отбора, а не ограничение конечного проекта и не замена задаче комментирования.

Для каждой записи сохранять:
- точный VK permalink, дату/время, автора/сообщество;
- полный доступный текст и вложения/ссылки;
- отдельные проверяемые утверждения;
- поиск РКБ, точные запросы, источники, авторов, страницы и подтверждающие фрагменты;
- согласие/расхождение источников, альтернативные версии и пробелы;
- подходящую стратегию ответа и причины отказа;
- текст preview/draft, доказательства, риски, stage и provider publish/readback receipt.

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

Читать открытые стены сообществ и личных профилей, а также писать комментарии на точные открытые публикации можно без требования владеть или администрировать источник. Самостоятельная публикация wall posts остаётся ограниченной собственными/управляемыми пабликами. Предпочтительный split: service token для чтения, user token для комментариев и существующей публикации. Для личных профилей дополнительно соблюдается provider privacy/access boundary: закрытые friends/followers/wall не обходятся. Изменения VibePublish должны быть аккуратными, без регрессий, с соблюдением [devserver-simplicity](https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md).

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

**Текущий статус:** PR #248 открыт, не смержен; production unit не установлен и не перезапускался; реальные VK token scopes и live provider read/comment не проверялись. Никаких VK постов или комментариев не создавалось. Для read-only приёмки нужен exact permalink. Для debug publish используется новый пост, который ещё не получал preview/publish reservation; отдельное согласование каждого текста в production не требуется.

Исходный аудит до внесения изменений остаётся здесь: [VK access audit — 22.12.2026](docs/research/2026-12-22-vk-access-audit.md). Его описание отсутствовавших методов относится к состоянию исходного кода до локальной ветки и не должно трактоваться как текущее состояние ветки.

## 7. Первоначальные материалы РКБ

Материалы по дубу в Бабушкино, Мазурскому каналу, послевоенному немецкому населению и спорной датировке церкви зафиксированы в [initial-rkb-evidence.md](docs/research/initial-rkb-evidence.md). Пока ни один из этих сюжетов не сопоставлен с проверенным исходным постом. Не готовить комментарий без такой связи.

## 8. Ограничения проекта

- Не использовать events-bot / events-bot MCP: это другой продукт и другой поток работы.
- Не подменять реальные VK-публикации поисковыми сниппетами, статистикой агрегаторов или результатами поиска РКБ.
- Не угадывать VK ID сообщества или post ID по названию/короткой ссылке.
- Не путать чтение, комментарий, публикацию поста и административные полномочия.
- На development сначала показывать preview в ответе ChatGPT без записи в VK; production публикует автоматически через VibePublish. Всегда требовать точную идентификацию исходного поста и общий dedupe/unknown-effect guard.
- Не создавать дополнительные сервисы, БД, очереди, режимы или ручные recovery-процедуры без доказанной необходимости; соблюдать devserver-simplicity.
- Не выполнять развёртывание/изменение производственных credentials автоматически в рамках локальной доработки.

## 9. Следующие действия

1. Завершить review локального VibePublish diff, документацию и полный test run; сохранить все изменения только в относящейся к задаче ветке.
2. Продолжить preview-first разработку и one-off test methodology; не включать recurring schedule во время отладки.
3. Для live read-only проверить существующие reader/editor credentials и точное чтение community и personal permalink; значения токенов не читать и не раскрывать.
4. После preview-оценки перейти к controlled debug publish только на новом, ранее не использованном посте. Сохранить idempotency, provider readback и unknown-outcome reconciliation; удалить неудачный тестовый комментарий можно только по отдельному решению владельца.
5. Получить 30–50 последовательных оригинальных публикаций как с личных стен, так и с сообществ; фиксировать provider receipts и доступные вложения.
6. Разметить claims, привязать доказательства РКБ и альтернативные источники по [схеме корпуса](docs/research/corpus-schema.md); затем калибровать filter/scoring/discovery budgets.
7. Перейти к fully automatic production только после shared global effect/quota ledger, общей dedupe между ChatGPT tasks/accounts и проверки лимита 40/day.

## 10. Мониторинг постов и OpenCode

**Актуальная архитектурная постановка:** [восстановление control plane, EventsBot secret handoff и ChatGPT queue](docs/approaches/2026-12-22-kaggle-control-plane-restore.md). Старое описание в этом разделе ниже сохранено для истории, но его упоминания о Kaggle schedule и Kaggle Secrets superseded и применять их нельзя.

**Текущее решение:** DevCoveer запускает один private Kaggle Notebook; Kaggle Schedule не используется. Notebook читает community и personal walls, постепенно обходит публичные members/followers/friends lists, хранит SQLite checkpoint и отдаёт компактный preview outbox. Runtime secrets поступают через private encrypted split datasets; Kaggle API credentials остаются на host. ChatGPT читает originals через VibePublish, проверяет claims в РКБ и в development показывает preview текстом. В production VibePublish публикует полностью автоматически.

Тестирование проходит последовательно: offline fixtures → one-off read-only Kaggle run → ChatGPT preview → controlled debug publish на новых постах → production. В отладке нет постоянного расписания и нет лимита 40/day; защита от дублей остаётся. Production cap 40/day действует на весь проект и все ChatGPT tasks/accounts. До его включения нужен shared atomic effect/quota ledger; локальный Kaggle SQLite этого не гарантирует.

Discovery охватывает публичные участники communities и открытых followers/friends profiles. Каждый список имеет cursor и общий seen-ID registry; все пути нахождения профиля сохраняются. Новые профили проходят ограниченный sample публичной стены и review для решения include/exclude. Закрытые ресурсы не обходятся.

Стартовый пилотный budget: 3 monitored sources/run, 1 wall page/source, 2 discovery pages/run, 5 profile samples/run × 5 posts. Это provisional defaults, а не окончательно подобранные значения. Ranking предварительно сочетает quality 55%, reach 30%, rotation 15% и diversity penalty; веса калибруются после реальных receipts.

Подробная методика: [staged testing methodology](docs/testing/2026-12-22-prototype-test-methodology.md). Архитектура и ограничения: [control-plane restore](docs/approaches/2026-12-22-kaggle-control-plane-restore.md).

## 11. Основные ссылки

- Репозиторий: https://github.com/onedayonemasterpiece/rkb-comment
- Восстановление контекста: https://github.com/onedayonemasterpiece/rkb-comment/blob/main/RESTORE_CONTEXT.md
- Требования владельца: [USER_REQUIREMENTS.md](docs/requirements/USER_REQUIREMENTS.md)
- Варианты подходов: [APPROACH_VARIANTS.md](docs/approaches/APPROACH_VARIANTS.md)
- Сообщество: https://vk.com/eto_koenig
- [VK access audit](docs/research/2026-12-22-vk-access-audit.md)
- [Initial RKB evidence](docs/research/initial-rkb-evidence.md)
- [Corpus schema](docs/research/corpus-schema.md)
- [TeleMax candidate index](docs/research/2026-12-22-telemax-post-index.md)


## 12. Точная точка остановки и восстановление 22.12.2026

Проверка GitHub и DevCoveer подтвердила:
- текущий `rkb-comment/main`: `0328adca94e0947a089d6993a1c79e01f69dc223`;
- Kaggle-архитектурный документ после `0df87ff2f34cd7d65bfe89e91f7a7e60bc2fd781` не обновлялся по решениям владельца о DevCoveer и EventsBot secret delivery;
- в `main` нет deployed мониторинга; в PR #1 есть offline prototype archive, но он не загружен в Kaggle и не запущен. Активной DevCoveer-задачи RKB-comment/Kaggle/VK monitoring нет;
- отдельного RKB-comment агента и расписания пока нет. На DevCoveer уже есть Agent-Crew minute tick + `interval_min`, способный запускать due agent pass; это инфраструктура для настройки, не активный Kaggle job;
- EventsBot encrypted split datasets проверены по `docs/operations/kaggle-secrets.md`, `source_parsing/telegram/service.py` и `audio_transcription/kaggle_backend.py`;
- VibePublish PR #248 открыт, не merged; исправленные регрессии прошли GitHub Actions run 51062578680 (6/6 jobs success). Live VK read/comment действий не подтверждено;
- Kaggle private Dataset connector не подтвердил чтение private outbox для scheduled ChatGPT task;
- текущий OpenCode catalog: 95 моделей, 10 `free=true`, но свежих inference receipts недостаточно; runtime provider и несколько free models показывали `quota_exhausted/probe_due`.

Продолжать с [актуального архитектурного дополнения](docs/approaches/2026-12-22-kaggle-control-plane-restore.md), а не восстанавливать старую схему из раздела 10. Требования владельца в `USER_REQUIREMENTS.md` не менялись. До live-приёмки не публиковать комментарии.


## 13. Research corpus and current acceptance state — 22.12.2026

Полная проверка всех 9 файлов репозитория main добавила важные ограничения:

- `docs/research/2026-12-22-vk-discovery-api.md`: карта шести read-only методов и privacy/offset-pagination границ; актуальная схема VK API 5.199 перечисляет service-token для всех шести методов. Реальные scopes настроенного токена ещё не проверены.
- `docs/research/2026-12-22-vk-access-audit.md`: предыдущая архитектура VibePublish не умела читать чужой public feed (resolver требовал publish/admin destination) и не имела VK comment action (нет `wall.createComment`, reply только MAX). Это причина работы PR #248.
- `docs/research/corpus-schema.md`: цель 30–50 последовательных реальных постов «Это Кёниг, детка!». Каждая запись должна иметь точный permalink, оригинальный текст и source receipt, а фактические утверждения разбиваются на отдельные claims, для которых фиксируются точные RKB passages, printed pages и альтернативы.
- `docs/research/2026-12-22-telemax-post-index.md`: TeleMax дал 10 темовых кандидатов (2–20 Dec 2026), но это aggregator snippets без оригинального текста, permalink и native IDs. Все они только `candidate_only`, не входят в verified corpus.
- `docs/research/initial-rkb-evidence.md`: есть исходные RKB evidence leads по дубу в Бабушкино (2017, стр.56; в т.ч. 600 лет и захоронение 1914 г.), Мазурскому каналу (Миловский 2010 стр.91; Кулаков 2000 стр.227; даты относятся к разным этапам), немецкому населению 1945–48 (Маркин 2009 стр.68; Костяшов 2009 стр.196), плюс неразрешённое расхождение дат исторической церкви. Ни один lead ещё не связан с конкретным проверенным VK постом.

Current evidence snapshot: **0 verified VK posts**, **10 TeleMax candidate_only records**, **3 substantive RKB evidence leads and 1 unresolved church-dating topic**. Do not invent a link between the sources and a post. See full source-derived details in [control-plane restore and research context](docs/approaches/2026-12-22-kaggle-control-plane-restore.md).

VibePublish #248 status after this context restore:
- PR remains open; new head `c94ea40e8db471ba460a4f3c2f783a12910d5061` contains two corrected regression fixtures and a changelog entry.
- Local focused tests passed (9); production credential test syntax compiles, but its full local execution needs `telethon`. The wider runtime set has 15 environment-specific SVG renderer failures with 32 passing.
- GitHub Actions run `51062578680` on VibePublish SHA `c94ea40e8db471ba460a4f3c2f783a12910d5061` completed **success**; all 6 jobs passed, including verify/Core recovery and Telegram P0 on Python 3.12/3.13. PR #248 remains open/unmerged and is not installed in production; live VK read/comment is not confirmed.
- Прототип Kaggle notebook уже подготовлен в приложенном архиве, но не загружен/не запущен в Kaggle. RKB-comment Agent-Crew agent и постоянное расписание не созданы; one-off DevCoveer→Kaggle launcher ещё не подключён.


## 14. Новые требования и кодовый MVP slice — 22.12.2026

Владелец уточнил UR-015—UR-020:
- мониторить личные стены наряду с пабликами; крупный профиль может быть выгоднее сообщества;
- ранжировать по содержательному качеству, ожидаемому охвату и давности предыдущего контакта, поддерживать ротацию источников;
- production публикация fully automatic, без per-comment approval;
- в development сначала preview text в ответе ChatGPT, затем one-off debug publish на новых постах, и только потом production;
- никогда не комментировать повторно тот же owner_id + post_id, даже при смене ChatGPT task/account или потере ACK;
- удаление тестового комментария — только по отдельному решению владельца;
- постепенно обходить публичные group members, profile followers/friends, сохранять все discovery paths, seen IDs и cursors; закрытые списки/стены не обходить;
- 40/day ограничивает только fully automatic production, суммарно по всем задачам и аккаунтам;
- весь crawler/outbox/review/effect state общий и долговременный, а не только счётчик публикаций (UR-020).

### Код проекта в PR #1

Исходники теперь находятся непосредственно в GitHub PR #1, не в отдельном архиве:
- `prototype/vk_monitor.py` — read-only VK API client, signed owner IDs, community/profile sources, discovery cursor/hits, sampled profiles, wall watermark, candidate queue/claim, preview reservation и effect ledger;
- `tests/test_vk_monitor.py` — **21 тест passed** на synthetic transport;
- `notebooks/vk-monitor-prototype.ipynb` — Kaggle Notebook с embedded source SHA, checkpoint restore, bounded VK collection, `preview-outbox.json` и weekly Yandex backup;
- `config.template.json` и `kernel-metadata.template.json` — несекретные шаблоны;
- `docs/operations/CHATGPT_SCHEDULED_TASK.md` — точная инструкция для scheduled ChatGPT task.

Notebook JSON и все code cells локально проверены; SHA embedded source сверяется с `prototype/vk_monitor.py`. Kaggle Notebook пока не загружен и не запускался. Live VK read не выполнялся. 21 тест — fixture-проверки, не live acceptance.

### Хранение SQL и резервная копия

Единственная постоянная SQLite-база находится в private Kaggle Dataset и исполняется внутри Kaggle Notebook. DevCoveer не держит постоянную копию базы и не выполняет SQL-запросы; его роль ограничена запуском и временной файловой передачей output в следующую версию Dataset с удалением старых версий. Недельная резервная копия — обычный SQLite-файл без отдельного клиентского шифрования, который Notebook отправляет напрямую в private Yandex Object Storage по HTTPS. Шифруются только credentials в уже принятом runtime secret payload; bucket защищён IAM/private policy. Сам факт live backup и восстановление ещё не приняты.

### Как scheduled ChatGPT task получает список постов

Это теперь описано не как гипотетический custom API, а как конкретный Kaggle connector handoff:
1. Notebook в одной сохраняемой SQLite-транзакции выбирает партию, вызывает `claim_pending_candidates("chatgpt:<run_id>")` и `reserve_claim_for_preview(...)`.
2. Notebook записывает только компактный `preview-outbox.json` в output: run_id, request_key, candidate_id, owner_id, post_id, точный permalink, source type/title и reach/rotation signals.
3. Scheduled ChatGPT task вызывает Kaggle `get_notebook_info({request:{userName,kernelSlug}})`, берёт номер последней завершённой версии и затем вызывает `download_notebook_output({request:{ownerSlug,kernelSlug,versionNumber,filePath:"preview-outbox.json",hasVersionNumber:true,hasFilePath:true}})`.
4. Задача получает JSON прямо в контекст, читает каждый оригинальный пост через VibePublish, проверяет claims по РКБ и возвращает draft/abstain в своём ответе. SQLite не скачивает, отдельный сервер не нужен.

**Фактическое состояние:** Kaggle connector в текущей сессии вернул `Unauthenticated`; приватного Notebook/output ещё нет; запланированная ChatGPT task с реальным `run_id` и candidate IDs не проверена и не создана. Поэтому описан точный механизм, но handoff пока не работает live. Обратная запись RKB review и решений по включению новых профилей из ChatGPT в SQLite также ещё не реализована.

Production не включать до live Kaggle checkpoint round-trip, реального scheduled output download и проверки общего effect/quota/readback через VibePublish. Никаких VK comments/posts не публиковалось. Продолжать с [общей архитектуры и scheduled handoff](docs/approaches/2026-12-22-shared-state-and-scheduled-handoff.md); не присылать владельцу ZIP вместо правок в репозитории.
