# Единое состояние и потоковая доставка кандидатов из Kaggle в ChatGPT

**Дата:** 22 декабря 2026  
**Статус:** целевой вариант долговременного incremental handoff после первого read/preview-пилота. Для первого прогона используется прямой Kaggle VK read и one-off `preview-outbox.json`; inbox ниже не реализован и не является блокером первого чтения. Этот документ не утверждает, что описанный inbox уже работает.

## 1. Основное хранение

Единственная основная SQL-база crawler — SQLite-файл vk-monitor.sqlite3 внутри приватного Kaggle Dataset. Запросы к этой базе выполняются только внутри Kaggle Notebook. DevCoveer не разворачивает SQL runtime и не хранит постоянную копию этой базы.

В основной SQLite остаются полный проектный state:
- портфель источников (сообщества и личные профили), их статусы и метрики;
- discovery offsets/cursors для каждой пары (root_owner_id, relation), глобально увиденные ID и все пути обнаружения;
- профильные samples, решения include/exclude/blocked;
- отдельные cursors/watermarks стен, исходные посты и метрики;
- очередь кандидатов, preview/debug/production эффекты, review по РКБ, история контактов и ротации;
- run receipts, подтверждения checkpoint и синхронизированные результаты ChatGPT;
- история переписки: снимок исходного поста, точный опубликованный комментарий проекта, provider comment ID и все полученные replies, связанные по parent/root IDs.

Никакая ChatGPT task не скачивает и не изменяет этот файл.

## 1.1 История комментариев и replies — постоянная часть основного состояния

По UR-021 основная Kaggle SQLite должна сохранять не только candidate и результат анализа, но и фактическую переписку после публикации.

Для одной цепочки хранятся:
- **исходная публикация:** owner_id/post_id, точный permalink, полный доступный текст, автор/сообщество, дата публикации и capture timestamp; доступные вложения/ссылки сохраняются как ссылки/метаданные источника;
- **комментарий проекта:** точный фактически отправленный текст, native VK comment_id, parent post identity, дата публикации, связанный publish/effect receipt и использованные RKB evidence references;
- **ответы на комментарий:** native reply ID, parent comment ID, root post ID, автор, дата, точный текст, доступные вложения/ссылки и время получения. Если VK возвращает вложенную структуру ответов, сохраняются также parent/reply связи, а не только плоский текст;
- **получение обновлений:** дата последней проверки цепочки и provider pagination/cursor, если он предусмотрен используемым VK/VibePublish read API. Это нужно, чтобы получать новые replies, не теряя уже сохранённые и не создавая дубликаты.

Каноническая долговременная копия этих данных находится в Kaggle SQLite вместе с остальным проектным состоянием. DevCoveer inbox предназначен для кратковременной доставки кандидатов и результатов анализа; он не становится архивом полных VK-переписок.

VibePublish остаётся единственным VK writer. Проверка и получение replies выполняются через существующую read-capability VibePublish, если она поддерживает точное чтение comment thread. Доступность конкретного метода чтения replies ещё должна быть проверена на реальном посте; не считать её доказанной по наличию wall.createComment или read post.

**Граница будущей функции:** сохранённая связь post → comment проекта → reply должна позволять в дальнейшем подготовить ответ на reply с проверкой фактов по РКБ. Но автоматическая генерация и публикация таких ответов сейчас не входят в MVP, не добавляются в scheduled task и не должны вызываться. На текущем этапе требование касается сохранения и получения переписки, а не автоответчика.

## 2. Зачем нужен отдельный inbox на DevCoveer

Один финальный Kaggle Notebook output — ненадёжная граница доставки. Kernel может упасть после того, как уже прочитал несколько страниц и подобрал полезные посты, но до создания/публикации финального output. При таком падении Kaggle Dataset может сохранить предыдущую версию БД, а финальный JSON не появится.

Поэтому в дополнение к основной Kaggle SQLite используется **маленький durable inbox**, размещённый в уже работающем devcoveer-public-mcp.service. Это не вторая crawler DB и не новый сервис. Inbox содержит только:
- компактные candidate records, отправленные Notebook порциями;
- batch receipts и stable idempotency keys;
- состояние claim/lease каждой записи;
- per-candidate draft/abstain и компактные ссылки на РКБ-пруфы;
- checkpoint sync/ack и уникальные tombstones для owner_id + post_id.

Он не хранит wall histories, полный текст постов, discovery списки, профили, исходники Notebook или основную SQLite. После подтверждения checkpoint подробные batch/review payloads можно удалить; остаётся минимальный уникальный target key, чтобы не выдать тот же пост снова. Основная история и review уже находятся в Kaggle Dataset.

Размер inbox масштабируется количеством действительно отобранных кандидатов, а не количеством просмотренных постов/подписчиков.

## 3. Поток из Kaggle: commit и доставка после каждой порции

После каждой успешно сохранённой страницы VK (а не в конце Notebook):
1. Notebook записывает все оригинальные посты страницы и следующий wall cursor в локальную внутри Kaggle SQLite одной транзакцией.
2. Из постов этой страницы детерминированно выбираются подходящие кандидаты; Notebook делает небольшой batch (ориентир — 10 записей, верхняя граница — 30) и фиксирует его локальный candidate reservation.
3. Notebook отправляет batch по HTTPS на существующий DevCoveer public MCP host:  
   POST https://identity.kenigevents.ru/devcoveer/rkb-comment/v1/batches.
4. Приёмник атомарно записывает пакет в свой маленький inbox и возвращает receipt: batch_id, payload_sha256, accepted_count, duplicate_count, received_at.
5. Только после receipt Notebook помечает batch как доставленный локально и продолжает читать следующие страницы.

Для batch используется детерминированный batch_id и SHA-256 payload. Повтор с тем же ID и тем же содержимым возвращает прежний receipt. Тот же ID с другим payload даёт conflict. Уникальность пары owner_id + post_id между batch-ами не допускает повторной выдачи поста даже после потери Kaggle checkpoint.

Машинная аутентификация отдельная:
- Kaggle получает в зашифрованном split-dataset payload только выделенный RKB_COMMENT_INGEST_TOKEN.
- На DevCoveer этот токен принадлежит отдельному техническому principal, ограниченному приёмом/синхронизацией inbox RKB-comment.
- Этот токен не является DevCoveer OAuth bearer, owner key, Kaggle API credential или токеном VibePublish. Он не даёт запускать Codex, читать проекты или выполнять произвольные действия DevCoveer.
- Приёмник находится в существующем public MCP процессе; отдельного порта, daemon, worker или reverse proxy не добавляется.

## 4. Как scheduled ChatGPT task получает посты — точный механизм

ChatGPT task не читает Kaggle Dataset и не ждёт завершения Notebook. Она вызывает два инструмента существующего подключённого DevCoveer MCP app:

**rkb_comment_claim_batch(request_key, limit)**

1. Инструмент атомарно выбирает ещё не обработанные кандидаты из inbox.
2. Закрепляет их за request key этой scheduled-task итерации и выдаёт lease.
3. Возвращает в tool response JSON с batch_id, candidate_id, owner_id, post_id, точным permalink, видом/названием источника, датой и метриками reach/rotation.
4. Именно этот JSON появляется в контексте scheduled ChatGPT task. В prompt не нужно вставлять список постов вручную. SQL-файл она не загружает.

**rkb_comment_record_review(candidate_id, request_key, result)**

После чтения одного поста ChatGPT сохраняет его результат отдельным вызовом:
- draft: текст комментария, quality score, factual claims, exact RKB passages/citations и выбранная стратегия;
- abstain: причина отсутствия достаточно сильной доказательной основы.

Запись review идемпотентна. Результат одного кандидата сохраняется сразу, а не после всей партии. Если scheduled task завершилась аварийно посередине, уже сохранённые результаты остаются, а следующий запуск забирает только незавершённые позиции после истечения lease. Повторная выдача уже reviewed/abstained candidate невозможна.

После получения JSON ChatGPT:
1. использует `original_text`, точный permalink и attachment references, уже полученные Kaggle напрямую из VK и включённые в candidate record; не повторяет чтение исходной стены через VibePublish;
2. извлекает атомарные фактические утверждения;
3. ищет релевантные материалы РКБ и читает полные passages/печатные страницы;
4. решает, есть ли полезное доказательное дополнение; при недостатке доказательств — abstain;
5. показывает в ответе scheduled task permalink, краткую доказательную основу и проект комментария либо причину abstain;
6. после каждого кандидата сразу записывает результат через rkb_comment_record_review.

Это — целевой future handoff, не действующий путь. Первый отладочный Preview получает candidate records из `preview-outbox.json` конкретного Kaggle run. Inbox строится отдельно только после доказанного сбоя one-off handoff и конкретного решения владельца о необходимости.

## 5. Как синхронизируется inbox обратно в основную Kaggle SQLite

При следующем Kaggle run, до нового crawling:
1. Notebook вызывает machine-authenticated GET /rkb-comment/v1/sync.
2. Приёмник возвращает все batch/review события, которые ещё не подтверждены checkpoint, с единым sync_id.
3. Notebook идемпотентно импортирует кандидатские reservations, результаты draft/abstain и receipts в основную Kaggle SQLite и сохраняет новый checkpoint Dataset.
4. Существующий DevCoveer Kaggle launcher (который и так публикует новую версию Dataset) после успешного upload/readback вызывает POST /rkb-comment/v1/sync-ack с этим sync_id. Он передаёт только короткую квитанцию; SQL на DevCoveer не открывает и не выполняет запросы.
5. Только после ack приёмник может компактировать старые payloads и review details, сохранив dedupe tombstones.

Если Kaggle упал до checkpoint upload, ack не отправляется. Те же события будут выданы при следующем Notebook run. Если ack-запрос потерял ответ, повтор того же sync_id идемпотентен.

## 6. Поведение при сбоях

| Момент сбоя | Что остаётся сохранным | Что происходит дальше |
|---|---|---|
| До commit VK-страницы | В inbox ещё нет batch; Kaggle checkpoint остаётся старым | Стена будет повторно прочитана с прежнего cursor |
| После commit страницы, до POST | Только временная Kaggle SQLite содержит новую страницу; inbox не менялся | При аварии страница перечитывается; target identity стабильна |
| POST принят, но ACK потерян | Batch уже сохранён в inbox | Тот же batch_id возвращает прежний receipt |
| Kaggle failed после нескольких успешных POST | Все принятые batches остаются в inbox | ChatGPT может обработать их до следующего Kaggle run |
| ChatGPT упал посередине партии | Уже сохранённые per-candidate reviews остаются в inbox | Следующий claim возвращает незавершённые кандидаты |
| Kaggle импортировал sync, но checkpoint не сохранён | Inbox не получил sync-ack | Следующий run повторяет тот же импорт идемпотентно |
| Checkpoint сохранён и readback успешен, ack выполнен | Основная Kaggle SQLite содержит sync; inbox хранит только dedupe tombstones | Подробные inbox payloads удаляются/компактируются |

Кандидат не считается доставленным по факту отправленного HTTP request; нужен durable receipt. Неизвестный POST outcome повторяется строго с тем же batch_id. Неизвестный provider publish outcome остаётся отдельной задачей VibePublish reconciliation.

## 7. Yandex backup и объём DevCoveer

- Основная SQLite остаётся в приватном Kaggle Dataset.
- Еженедельный backup — обычный, незашифрованный SQLite-файл в приватном Yandex Object Storage bucket; HTTPS и IAM/bucket policy ограничивают доступ. Шифруются credentials, не файл базы.
- DevCoveer не исполняет основную SQL, не хранит её copy и не получает полную историю стен. На DevCoveer остаётся только небольшой inbox отобранных кандидатов/результатов и уникальные target tombstones.
- Kaggle Dataset version update создаёт новую версию; при загрузке новой checkpoint версии использовать --delete-old-versions, чтобы не накапливать версии.

## 8. Текущая граница реализации

Первый live-пилот построен вокруг одного общего приватного Kaggle Notebook `rkb-vk-comments-monitor`; он поддерживает массив источников `sources`, как сообществ, так и публичных личных профилей. Имя/ID Notebook не содержит название канала. Первый runtime config содержал `eto_koenig` как единственный тестовый источник.

- постоянная VK-сессия берётся только из `VK_USER_TOKEN_RKB_COMMENTS` защищённого RKB окружения и передаётся через encrypted split-dataset input;
- `utils.resolveScreenName` определяет, является ли screen name группой или профилем; актуальная форма ответа `groups.getById` с контейнерами `groups/profiles` поддерживается adapter;
- Notebook читает соответствующую стену через `wall.get`, сохраняет оригиналы и безопасные ссылки вложений в private SQLite и формирует одноразовый `preview-outbox.json`.

Live run `rkb-vk-comments-monitor-26122219579c9677` завершился `COMPLETE`: 31 wall item получен, 30 сохранено и поставлено кандидатами. 24 записи имеют текст оригинала; 6 медиа-постов вернулись без текста. SQLite и preview сохранены в Kaggle run output. VibePublish остаётся отдельным writer-контуром; ни один VK comment/post не отправлен.

Предыдущая версия Notebook, имевшая имя с названием канала, завершилась `ERROR`. Kaggle log установил причину: adapter ожидал список от `groups.getById`, а VK вернул актуальный envelope `{groups, profiles}`; этот разбор исправлен и покрыт fixture-тестами.

В коде также подготовлены persistence helpers для цепочки post → published comment → replies и редакторский фильтр. Persistence helper пока не подключён к принятому provider publish receipt, а live reply-thread read через VK `wall.getComments` не проверен. Автоматический ответ на replies остаётся future-only.

**Не реализовано:** постоянное обновление private Kaggle checkpoint Dataset и DevCoveer durable inbox/MCP claim/review actions. Первый пилот использует one-off Kaggle run output.
