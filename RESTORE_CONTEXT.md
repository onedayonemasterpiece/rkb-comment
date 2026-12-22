# RESTORE_CONTEXT — rkb-comment

Последнее обновление: **22 декабря 2026**.

## 1. Назначение

Проект предназначен для подготовки интересных, полезных и фактологически обоснованных комментариев к реальным историческим публикациям Калининграда и Восточной Пруссии на основе Региональной базы знаний (РКБ). Это не только исследовательский архив: конечная задача — найти подходящие публикации, проверить их утверждения, подготовить уместный комментарий и, после приёмки этапов система должна автоматически публиковать комментарий к точно идентифицированному посту.

Главная ценность репозитория — непрерывность проекта. Новое окно сначала читает этот файл, затем [USER_REQUIREMENTS.md](docs/requirements/USER_REQUIREMENTS.md), [APPROACH_VARIANTS.md](docs/approaches/APPROACH_VARIANTS.md) и нужные исследовательские документы.



**Состояние: кодовая реализация расширена; фактический Kaggle/VK запуск ещё заблокирован отсутствием проверенного Kaggle runtime и доступных в нём VK sessions.** Не выдавать коммиты и fixture-тесты за live-read.

- **Требования:** [USER_REQUIREMENTS.md](docs/requirements/USER_REQUIREMENTS.md), UR-001—UR-022. UR-021 — сохранять post → exact project comment → replies. UR-022 — разнообразные естественные формулировки без AI-клише и повторяющихся речевых паттернов.
- **Текущая ветка:** `chatgpt/restore-kaggle-control-plane-20261222`, [PR #1](https://github.com/onedayonemasterpiece/rkb-comment/pull/1), не merged. Изменения текущей работы сделаны непосредственно в этой ветке.
- **Kaggle читает VK сам:** Notebook разрешает `eto_koenig` через VK API и читает `wall.get` внутри Kaggle runtime. Первая сессия — VK service token; optional personal VK session передаётся как fallback только при явной ошибке отсутствующего/недействительного токена. Privacy/access-denied не обходится заменой сессии. Секреты должны лежать в зашифрованном split-dataset payload; токены, cookies и plaintext payload не попадают в Git/output. VK service session — primary; optional VK user session — fallback только при явной auth error.
- **Первый срез:** до 30 последних последовательных доступных owner-wall постов; закреплённый пост исключается, порядок VK сохраняется, с точным текстом, permalink, owner_id/post_id, автором, датой, метриками и безопасными refs вложений. ChatGPT получает оригинал из one-off `preview-outbox.json`; первичное чтение стены через VibePublish не используется. Если VK вернул меньше 30 items, нельзя заявлять, что все 30 получены.
- **Публикации:** текущий Notebook только read-only. VibePublish остаётся отдельным writer-контуром; debug-публикация ещё не запускается. Не вызывать VibePublish write до проверки preview и отдельного точного target.
- **Код:** `prototype/vk_monitor.py` теперь включает fallback сессии при узкой auth-error классификации, полный снимок оригинала, запись comment/reply conversation и VK `wall.getComments` reader. `prototype/comment_quality.py` блокирует очевидные клише, пустую похвалу, near-duplicate и повторный opening. Это не «детектор ИИ», а редакторский фильтр. Style guide: [comment-style-guide.md](docs/research/comment-style-guide.md).
- **Тесты:** в коде сейчас 36 тест-кейсов (21 исходный + 9 новых VK/store/wall/reply + 6 style tests). После добавления они ещё не были выполнены; не считать их passed. Runtime tests и live VK thread read не проведены.
- **История переписки:** схемы `comment_threads` / `comment_replies` и методы persistence уже в Python; receipt реальной VibePublish публикации ещё не подключён к этой схеме. API schema VK описывает `wall.getComments`, `comment_id` и `thread_items_count` (до 10), но получение всех replies и pagination в реальном Kaggle runtime не подтверждены.
- **Границы интеграции:** Kaggle connector ранее вернул `Unauthenticated`; попытка авторизации была отклонена. Не повторять её и не обходить это другими токенами. Приватный Kaggle Notebook не создан/не запущен, VK sessions для него не подтверждены. DevCoveer incremental inbox пока не реализован; первый пилот использует Kaggle Notebook output, не долгосрочную автоматическую доставку.
- **Реальные данные:** verified corpus по последовательной выборке пока 0. Ни один пост из первой партии ещё не прочитан runtime Kaggle. Ни один комментарий VK в этой работе не отправлен.
- **Следующая фактическая точка отладки:** обеспечить уже существующие зашифрованные inputs Kaggle (service VK session, optional user VK session, Fernet key dataset, private checkpoint dataset) и запустить приватный Notebook вручную. Не публиковать токены/куки в чат или Git.

**Прочитать при продолжении:** сначала этот снимок, затем [USER_REQUIREMENTS.md](docs/requirements/USER_REQUIREMENTS.md), [архитектура и future incremental handoff](docs/approaches/2026-12-22-shared-state-and-scheduled-handoff.md), [one-off Preview prompt](docs/operations/CHATGPT_SCHEDULED_TASK.md), [корпус и история комментариев/replies](docs/research/corpus-schema.md), [редакторский стандарт](docs/research/comment-style-guide.md), [методика тестирования](docs/testing/2026-12-22-prototype-test-methodology.md).


- [USER_REQUIREMENTS.md](docs/requirements/USER_REQUIREMENTS.md) — единственный текущий реестр требований владельца. Дополнять только новыми требованиями/изменениями, которые владелец прямо сформулировал; не переносить туда решения, выводы, задачи реализации или журнал работы.
- [APPROACH_VARIANTS.md](docs/approaches/APPROACH_VARIANTS.md) — рабочая карта способов и альтернатив; не считать её источником требований.
- Пункты UR-001—UR-010 восстановлены из сохранённых сводок и помечены как пересказ: исходные полные транскрипты старых обсуждений не восстановлены. UR-011—UR-022 происходят из сообщений владельца 22.12.2026.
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

## 9. Следующие действия

1. Разблокировать авторизованный Kaggle connector/доступ к приватному Notebook и запустить один bounded read-only run для «Это Кёниг, детка!».
2. Реализовать узкий incremental inbox в существующем DevCoveer MCP: authenticated Kaggle batch ingest, ChatGPT claim и per-candidate review write. Проверить атомарную запись, same-key replay и поведение при падении kernel/task.
3. Подключить текущую SQLite checkpoint к private Kaggle Dataset и проверить сохранение/readback; настроить plaintext weekly backup в private Yandex bucket и проверить восстановление.
4. Получить первые 30–50 последовательных оригинальных permalink/texts, сохранить оригиналы и реальные read receipts; не учитывать TeleMax/snippets как verified corpus.
5. Сопоставить фактические claims из постов с полными источниками РКБ; оценить качество и полезность комментариев.
6. Завершить VibePublish PR #248 и live-приёмку exact post read, VK comment create/readback; отдельно проверить возможность читать полный comment thread/replies. Не включать production до доказанного результата.
7. Добавить сохранение фактической переписки: original post → project comment → replies. Автоответ через РКБ не внедрять.
8. После проверки source-backed Preview выполнить одну контролируемую debug-публикацию на другом посте, затем отдельно принять production flow и лимит 40/day.

## 10. Текущая архитектура monitoring и scheduled handoff

Актуальный документ: [общая архитектура и incremental handoff](docs/approaches/2026-12-22-shared-state-and-scheduled-handoff.md). Ранний документ [Kaggle/OpenCode](docs/approaches/2026-12-22-kaggle-monitoring.md) читать только исторически, с учётом позднейших решений.

- Единственная основная SQL-база — SQLite внутри private Kaggle Dataset; запросы к ней выполняются внутри Kaggle Notebook. DevCoveer не держит постоянную копию и не исполняет основную SQL.
- После commit каждой страницы VK Notebook формирует небольшой batch выбранных кандидатов и отправляет его в durable inbox уже работающего DevCoveer public MCP. Inbox — компактная delivery/review-запись, не вторая crawler DB.
- Scheduled ChatGPT task получает список постов как результат вызова rkb_comment_claim_batch(request_key, limit), а не из финального Notebook output. После анализа конкретного кандидата она сохраняет draft/abstain через rkb_comment_record_review(candidate_id, request_key, result). Эти MCP tools ещё не реализованы и не развёрнуты.
- Следующий Kaggle run синхронизирует inbox receipts/reviews назад в основную SQLite. DevCoveer очищает подробные inbox payloads только после подтверждённого checkpoint sync; стабильные target tombstones сохраняют запрет повторного использования owner_id + post_id.
- Еженедельная резервная копия — обычный SQLite-файл (без отдельного шифрования файла) в private Yandex Object Storage. DevCoveer не хранит backup базы.
- Основная SQLite также хранит original post → project comment → replies (UR-021). Чтение replies через VibePublish нужно проверить на реальном comment thread. Будущий auto-reply через РКБ пока не внедрять.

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
