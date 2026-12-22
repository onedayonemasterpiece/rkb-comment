# Единое состояние проекта и handoff в scheduled ChatGPT task

**Дата:** 22 декабря 2026  
**Назначение:** актуальная архитектура SQLite checkpoint, VK crawler, Kaggle output и передачи кандидатов ChatGPT. Это описание уже подготовленного кода и ещё не пройденных live-проверок; оно не объявляет интеграцию работающей до реального run/readback.

## 1. Где живёт SQL-база

Единственная постоянная SQLite-база проекта — `vk-monitor.sqlite3` внутри **private Kaggle Dataset**. SQLite работает внутри Kaggle Notebook. Девковер не хранит постоянную копию БД и не выполняет запросы к ней.

После Notebook run существующий DevCoveer launcher выполняет только файловый перенос: забирает output с `vk-monitor.sqlite3`, публикует его как следующую версию того же private Dataset с `kaggle datasets version --delete-old-versions`, затем удаляет временный transfer-файл. Это не второй экземпляр БД и не SQL runtime на DevCoveer. На хосте остаётся только конфигурация запуска и обычные короткие run receipts без содержимого базы.

Kaggle Dataset immutable/versioned: новая версия создаётся при каждом обновлении; `--delete-old-versions` удаляет старые версии, чтобы не накапливать историю. Это поддерживается официальным Kaggle CLI. Источник: https://github.com/Kaggle/kaggle-cli/blob/main/docs/datasets.md.

## 2. Что хранится в общей БД

Это не «счётчик 40/day», а долговременное состояние всего crawler/outbox/effect процесса.

| Область | Данные |
|---|---|
| Портфель источников | Seed, паблики и личные профили; signed `owner_id`; название, аудитория, included/excluded/blocked, last checked и last contact |
| Discovery | Cursor/offset каждой пары `(root_owner_id, relation)`; global seen user IDs; каждый discovery path с root/relation/page/time; sample и решение по профилю |
| Стены VK | Отдельный cursor/watermark на каждый `owner_id`, overlap для изменяющейся ленты и последняя проверка |
| Корпус | Уникальная пара `(owner_id, post_id)`; permalink, дата, исходный текст, attachments/ссылки, source receipt, метрики, время захвата |
| Очередь кандидатов | Стабильный candidate_id, pending/claimed/reviewed/abstained, request key и lease |
| RKB review | Claims, запросы и passages/citations РКБ, страницы, альтернативные источники, quality score, стратегия, draft или abstain |
| Контакты и эффекты | История фактических комментариев, target identity, preview/debug/production intent, request key, provider ID и readback |
| Эксплуатация | Run receipts, ошибки/latency/обработанные страницы, отметка последней резервной копии |

Транзакционные границы: discovery page вместе со всеми IDs/provenance и новым offset; wall page вместе с исходными постами и watermark; batch claim вместе с request key и reservations. Курсор не продвигается до фиксации данных страницы.

## 3. Резервная копия в Яндекс

**Сам файл SQL backup не шифруется.** Kaggle Notebook раз в семь дней создаёт consistent SQLite snapshot и загружает его напрямую из Kaggle в private Yandex Object Storage по HTTPS. Он не проходит через постоянное хранилище DevCoveer.

Для подключения нужны Yandex S3 access key, secret key и bucket. Ключи находятся в уже принятом encrypted split runtime payload; это шифрование учётных данных, а не файла базы. В `put_object` не задаются SSE/customer-encryption параметры: в приватный bucket загружается обычный `vk-monitor.sqlite3`. Bucket должен быть закрыт от public access, с минимальными IAM/bucket-policy правами.

Путь бэкапа содержит год и номер недели. Versioning/lifecycle можно настроить на стороне Yandex Object Storage для возврата к предыдущей недельной копии и удаления слишком старых версий; сам backup остаётся plaintext. Документация Yandex: [versioning](https://yandex.cloud/en/docs/storage/concepts/versioning) и [lifecycle](https://yandex.cloud/en/docs/storage/operations/buckets/lifecycles).

В run receipt статусы различаются: `uploaded`, `failed`, `not_configured`. Пока bucket/credentials не настроены и фактический restore не проверен, backup не считается принятым.

## 4. Как scheduled ChatGPT task получает список постов

**ChatGPT task читает не SQLite и не Dataset, а один output-файл Notebook напрямую через подключённое Kaggle app.** Это существующие действия Kaggle connector, отдельный сервер, MCP endpoint и custom API не нужны.

Последовательность:

1. Агент DevCoveer запускает Kaggle Notebook как обычно; Notebook читает private checkpoint Dataset, делает ограниченный VK crawl и собирает очередь кандидатов.
2. Notebook вызывает `claim_pending_candidates("chatgpt:<run_id>")`, затем `reserve_claim_for_preview(...)`. Операции сохраняются в SQLite до передачи; каждая пара `owner_id + post_id` резервируется от повторной выдачи.
3. Notebook записывает `preview-outbox.json` в собственные outputs. В нём только `run_id`, `request_key`, `candidate_id`, exact VK permalink, source type/title, дата и reach/rotation signals. Полный текст поста и SQL-база в outbox не передаются.
4. Запланированная ChatGPT task использует приложение Kaggle:
   - `get_notebook_info({request: {userName, kernelSlug}})` — узнаёт последнюю завершённую версию Notebook;
   - `download_notebook_output({request: {ownerSlug, kernelSlug, versionNumber, filePath: "preview-outbox.json", hasVersionNumber: true, hasFilePath: true}})` — скачивает только этот JSON output.
5. ChatGPT разбирает JSON, получает оригинальную публикацию по permalink через VibePublish, извлекает claims, ищет и читает точные материалы РКБ, затем возвращает draft/abstain и доказательства в ответе scheduled task.

Таким образом, прямой ответ на вопрос владельца: **список постов придёт в контекст запланированной задачи как результат вызова Kaggle `download_notebook_output` для `preview-outbox.json`.** Scheduled tasks поддерживают connected tools/apps, доступные соответствующему чату; задача в существующем чате сохраняет контекст предыдущих прогонов. Источник: https://learn.chatgpt.com/docs/automations?surface=app.

### Как не обрабатывать один run дважды

Используется один выделенный scheduled ChatGPT task как единственный consumer проекта. Его режим — existing chat: задача хранит последний обработанный `run_id`, получает latest completed output, а если `run_id` уже был обработан, завершает run без повторной выдачи draft. При ошибке чтения повторно скачивается тот же Notebook output/version; не запускается новая ручная передача и не снимается reservation.

Notebook до handoff уже сохраняет preview reservation в SQLite. Поэтому новый Kaggle run не может повторно отдать ту же пару `owner_id + post_id`, даже при истечении lease. Это обеспечивает dedupe для выделенного потока; дополнительные ChatGPT tasks/accounts не должны самостоятельно читать тот же outbox.

### Что task пока не записывает обратно

В MVP ChatGPT показывает результаты Preview в собственной истории scheduled task. Обратная запись RKB review/quality/draft в SQLite пока не подключена. Это отдельно обозначенная незакрытая функция; не делать вид, что JSON-download автоматически сохраняет review в Kaggle DB. Для production VibePublish остаётся единственным writer, и его общий effect/quota/readback путь должен быть принят отдельно.

## 5. Актуальные блокеры live handoff

- В текущем ChatGPT сеансе Kaggle connector вернул `Unauthenticated` на `search_notebooks`; поиск private datasets также не дал подтверждённого доступа. Значит, наличие Kaggle app в tool catalog ещё не является успешным чтением.
- Private Notebook и checkpoint Dataset пока не созданы/не загружены в Kaggle; нет фактического owner username/kernel slug для task prompt.
- Scheduled ChatGPT task не создана: сначала нужен live успешный download `preview-outbox.json` через то же подключённое приложение и task context.
- Результат review пока остаётся в task response, а не в SQL review table.
- Shared production effect/quota policy по всем accounts/tasks и VibePublish readback ещё не приняты. Production не включать.

## 6. Приёмка

1. Kaggle run сохраняет `vk-monitor.sqlite3`, `preview-outbox.json` и `run-receipt.json`.
2. Следующая версия private Dataset содержит тот же state: проверены cursors, seen IDs, posts, claims и effects; старые версии очищены.
3. ChatGPT task через Kaggle app скачивает именно `preview-outbox.json`, возвращает тот же `run_id` и реальные candidate IDs. Повторный запуск в той же task не повторяет обработанный run.
4. Недельный plaintext Yandex backup загружен, скачан обратно и SQLite проходит `PRAGMA integrity_check`.
5. Для production отдельно приняты global dedupe, дневной предел 40, unknown outcome reconciliation и provider readback через VibePublish.
