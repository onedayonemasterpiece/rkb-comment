# Единое состояние проекта и handoff в scheduled ChatGPT task

**Дата:** 22 декабря 2026  
**Назначение:** исправленная модель checkpoint, discovery, outbox и ChatGPT handoff. Это рабочее архитектурное решение; оно не означает, что соответствующий код или live-проверки уже выполнены.

## 1. Главное решение

Нужен один долговременный state всего проекта, а не отдельный shared counter для 40 комментариев. Все Kaggle runs и все запланированные ChatGPT tasks должны видеть согласованное состояние одного мониторингового процесса.

Хранилище — один SQLite-файл в приватном Kaggle Dataset. DevCoveer остаётся единственным writer/control plane: запускает Notebook, забирает output, проверяет SQLite, обновляет тот же Dataset и предоставляет ChatGPT-задачам узкий интерфейс чтения/изменения состояния. Не создавать отдельный PostgreSQL, сервер, queue service, MCP или второй timer.

Kaggle Dataset — долговременный файловый checkpoint, но не транзакционная БД общего доступа. Kaggle Dataset versioning создаёт новую версию; CLI поддерживает `--delete-old-versions`, чтобы не накапливать старые версии. Поэтому все записи сериализуются одним writer-потоком на DevCoveer. Два kernel/host update не должны параллельно публиковать производные от одной версии Dataset.

## 2. Что хранится в общей БД

| Область | Данные, которые должны переживать любой run/task |
|---|---|
| Портфель источников | Seed и включённые паблики/профили; signed `owner_id`; название, аудитория, статус include/exclude/blocked, last checked и last contact |
| Discovery | Cursor/offset по каждой паре `(root_owner_id, relation)`; completion/blocked; глобально увиденные user IDs; все пути discovery с root, relation, страницей/offset и временем; результаты sample и решение по профилю |
| Стены VK | Отдельный cursor/watermark на каждый `owner_id`, overlap для изменяющейся ленты и последняя проверка |
| Корпус | Уникальная пара `(owner_id, post_id)`; permalink, дата, исходный текст, доступные attachments/ссылки, source receipt, метрики и время захвата |
| Очередь кандидатов | Стабильный candidate_id, состояние, время постановки, назначенная задача/запрос, lease и результат handoff |
| RKB review | Claims, точные запросы и passages/citations РКБ, страницы, альтернативные источники, quality score, стратегия, draft или причина abstain |
| История контактов | Сколько и когда проект уже комментировал каждый профиль/паблик; данные для rotation |
| Effects | Уникальный target `(owner_id, post_id)`, preview/debug/production intent, request key, provider comment ID, результат и readback |
| Эксплуатация | Run receipts, результат checkpoint readback, ошибки/latency/обработанные страницы, schema version и backup receipt |

Нельзя создавать отдельную локальную «мини-базу» для каждого запуска или ChatGPT task. Это разные клиенты одного project state.

## 3. Транзакционные границы

1. **Discovery page:** сохранить все полученные IDs, все пути discovery и новый offset в одной SQLite-транзакции. Cursor не продвигать, пока страница не записана.
2. **Wall page:** сохранить исходные посты и dedupe вместе с продвижением watermark/cursor. При сбое страницы предыдущая позиция остаётся доступной для безопасного повторного чтения с overlap.
3. **Candidate claim:** одна транзакция назначает конкретную партию одному task request и возвращает её. Повтор того же request key возвращает ту же партию; конкурирующая задача не может получить те же незавершённые candidates.
4. **Review result:** draft/abstain, RKB evidence и quality assessment сохраняются по candidate_id. Preview reservation фиксируется один раз на target post и больше не выдаётся как новый кандидат.
5. **Publish:** reservation дневного production cap и запись publish intent атомарны с проверкой уникального `(owner_id, post_id)`. После внешнего вызова результат подтверждается чтением provider-side comment; lost ACK сверяется по исходному request key, а не создаёт вторую публикацию.

## 4. Как SQLite живёт в Kaggle Dataset

1. Notebook получает текущую версию private checkpoint Dataset как input, копирует `state.sqlite3` в `/kaggle/working`, делает один ограниченный цикл VK read/discovery и сохраняет готовую БД как output.
2. Существующий DevCoveer one-off launcher скачивает конкретный notebook output, проверяет `PRAGMA integrity_check` и run manifest, затем загружает output как следующую версию того же private Dataset.
3. Предыдущие версии Dataset удаляются штатной Kaggle CLI опцией `--delete-old-versions`. Каждое обновление всё равно создаёт новую версию; это не in-place write.
4. Новый notebook run не стартует, пока previous output не прочитан и не зафиксирован в checkpoint Dataset. Это единственный writer path для state.
5. Раз в неделю существующий DevCoveer control plane делает зашифрованную резервную копию SQLite в уже используемое хранилище Яндекса. Backup хранится отдельно от Kaggle checkpoint; восстановление периодически проверяется в изолированное место без provider write calls.

Это целевой процесс, не уже завершённая интеграция. Точные Yandex path/credential и Kaggle output→Dataset round-trip должны быть проверены на живом запуске. Не выдавать COMPLETE kernel за сохранённую БД.

## 5. Как scheduled ChatGPT task получает список постов

**Не получает автоматически.** Kaggle output, файл в Kaggle Dataset и текст внутри ChatGPT Project не появляются сами в контексте запланированной задачи.

У scheduled task должен быть подключённый app action, который она реально вызывает. Документация OpenAI описывает использование подключённых приложений задачами, но файлы внутри ChatGPT Project не становятся автоматически доступными такой задаче:
https://help.openai.com/en/articles/10291617-scheduled-tasks-in-chatgpt

Минимальный контракт в уже существующем DevCoveer app connection:

- `claim_pending_candidates(request_key, limit)` — один короткий read/claim вызов к единому state. Возвращает компактный JSON: candidate_id, owner_id, post_id, точный permalink, тип/имя источника, дата публикации и reach/rotation signals. Claim атомарен и идемпотентен для request_key.
- `record_candidate_review(candidate_id, request_key, result)` — сохраняет claims, ссылки на точные passages РКБ, оценку качества, стратегию и draft/abstain. Это не writer в VK.
- Не добавлять отдельный write API в Kaggle. VK-комментарии по-прежнему отправляет только VibePublish.

Действия scheduled task:
1. Вызвать `claim_pending_candidates`, получить непересекающуюся партию.
2. Для каждого permalink прочитать оригинал через VibePublish; не полагаться на сниппет или текст кандидата из очереди.
3. Проверить атомарные фактические утверждения публикации по РКБ и сохранить точные источники/страницы.
4. Сформировать полезный комментарий или abstain. Качество/доказательность — обязательное условие; reach и rotation ранжируют только пригодные кандидаты.
5. В Preview показать permalink, доказательства и текст комментария в ответе задачи; записать preview result через `record_candidate_review`. В Debug/production передавать публикацию VibePublish с общим effect key и provider readback.

### Текущая реальность

На момент этой записи:
- private Kaggle outbox не был прочитан ни одним подтверждённым ChatGPT app action;
- в DevCoveer app connection нет `claim_pending_candidates` и `record_candidate_review`;
- scheduled ChatGPT run, который получает candidate IDs из сохранённой SQLite, не выполнялся;
- VibePublish PR #248 ещё не merged/installed; live exact-permalink read не принят.

Поэтому сегодня запланированная ChatGPT task **не получает** от проекта список постов. Перед тем как считать handoff рабочим, нужно реализовать app action в существующем подключении и получить receipt реального one-off scheduled run с candidate IDs из checkpoint. Не считать наличие Kaggle Dataset, коннектора или текста в prompt достаточным доказательством.

## 6. Порядок MVP-приёмки

1. Внести мониторинг, state schema и notebook в GitHub; прогнать offline tests из репозитория.
2. Подключить один private Kaggle checkpoint Dataset и доказать round-trip: seed state → notebook output → следующая Dataset version → новый kernel читает те же данные и продолжает cursors.
3. Запустить ограниченное read-only VK чтение: community wall и profile wall; затем одну страницу discovery для каждой разрешённой relation. Проверить реальные IDs, offset, duplicates и privacy errors.
4. Реализовать claim/review actions в существующем DevCoveer app connection; проверить one-off ChatGPT task на сохранённой партии, включая второй вызов с тем же request key и конкурирующий request key.
5. Включить Preview только после live VibePublish exact-permalink read и RKB evidence read. Отладочную публикацию проверить отдельно на новом post; production не включать до полного shared-effect/cap/readback acceptance.

Ни один шаг не считается пройденным только по CI, состоянию kernel COMPLETE или наличию строки в локальном SQLite. Для каждого внешнего перехода нужен проверяемый receipt и readback именно сохранённого результата.
