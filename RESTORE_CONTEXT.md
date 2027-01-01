## Latest execution snapshot — 2027-01-01T12:36Z

Canonical implementation/task index: `onedayonemasterpiece/rkb-comment@main`; active coordination thread `C0C8RT9JB2P / 1798653918.246599`. Persistent product goal remains enabled; full product acceptance is FALSE; `goal_done=false`.

### Current execution ownership
- Global Driver and PG Steward: recurring window/job `35607902-7df8-480b-b9b2-76c7a8b20516` (PG START Slack `1798806749.200319`; Global Driver START `1798806913.672319`). It owns observation of Main kernel `154177798` after one official `/59` push. Previous Global Driver receipt: `Kernel version 59 successfully pushed`; same-kernel readbacks QUEUED then RUNNING (Slack `1798806836.597399`). Do not duplicate its run.
- FIOO: released by window/job `9c7320a6-1b63-4dad-a0f2-d98d2ca401e1` at RESULT/HANDOFF Slack `1798807010.293879`; currently unheld. FQO has no located successor after `1798802035.263089`.
- The prior `9c7320a6...` window corrected its erroneous Global Driver/MAIN-010 claim at `1798806546.597189`; it made no Main write or runtime operation.

### RKB-FIOO-015
- P0 / RUNTIME_DELIVERY / FIOO; both task-index views agree on `IN_PROGRESS` after verified child task claim `1798805197.257839` and CHANGE START `1798805199.271879`.
- Exact child r4: job `83d3eb52-a08c-463e-9a5b-03a2366a71c2`; request `rkb-fioo015-live-sdk-materialization-e19d9c5b-r4`; chat `6b3794f1-4294-83eb-b71c-4fd7a2d18648`; operation `op_9b625ad79f5949cbd29583be`; selector `handoff:src_9ab08bb3d36e4bf1a3bb3a43`; detached base `3b6d303d81feb57e311117e0ecc4f3eb6e6518e8`.
- Latest original state: `sent / model_status=started / execution=unconfirmed`; last report `2027-01-01T11:58:54.221Z`; 0 action events / 0 server receipts. Saved selector last inspected clean at 12:26:56Z. Same-chat continuation was refused while unresolved.
- Read job `7646f825-8dd4-4ad7-9195-e0d0980c4492` had no readable transcript; reconcile job `4c97cbd6-5a9e-4c04-a881-7426f3601aa7` returned `unconfirmed`; open job `c90cc029-4006-4bc3-8c1b-c896aae12095` reopened the same chat; post-open read job `053c084e-aa3b-447f-9472-2141d32c2f12` completed with no text, `connection_lost=true`, no visible turns. No terminal failure/non-acceptance was established. Do not retry, duplicate the child, or restage.
- Offline Stage-B source-only scope remains Notebook cell 4 and `tests/test_rkb_google_ai_notebook_materialization.py`; no source/test changes or tests occurred in this window. Next FIOO window inspects the exact original r4 status and same chat/selector only after its execution boundary changes. Live controller admission and modality/time/cost accounting remain UNKNOWN; no Live provider send/session is authorized.

### Canonical continuity receipts
- FIOO-015 task packet commit `fd0c847d5f9c91f78faba832d1904a567be32c20`, blob `e172ab67c132a2b9bdbf81dc3c0540405ce4bb6f`.
- Task registry commit `e8dd8e1c8a58c23e1d5bdd3f6ce6cdb97faf5cf5`, blob `1599ec572847b97f52d3d0d4807ed465cb53371a`; both FIOO-015 index views are `IN_PROGRESS`.
- Root Worklog commit `11d49dfd80e0194a1f25e6e5cef48e2c52aca5ca`, blob `3310ca50716f34a10ccf24ea06191378818472ab`.
- Current Handoff first override commit `39692e24d9fbeebcdcd84071da968e768d21f046`, blob `7de14aa4c54bc2c1d0527cb12f6f52e9f9138663`.

---

# RESTORE_CONTEXT — rkb-comment

Последнее обновление: **1 января 2027**.

## 1. Назначение

Проект предназначен для подготовки интересных, полезных и фактологически обоснованных комментариев к реальным историческим публикациям Калининграда и Восточной Пруссии на основе Региональной базы знаний (РКБ). Это не только исследовательский архив: конечная задача — найти подходящие публикации, проверить их утверждения, подготовить уместный комментарий и, после явной команды владельца, отправить его к точному посту.

Главная ценность репозитория — непрерывность проекта. Новое окно сначала читает этот файл, затем [USER_REQUIREMENTS.md](docs/requirements/USER_REQUIREMENTS.md), [APPROACH_VARIANTS.md](docs/approaches/APPROACH_VARIANTS.md) и нужные исследовательские документы.

## 2. Требования владельца — отдельный неизменяемый слой

- [USER_REQUIREMENTS.md](docs/requirements/USER_REQUIREMENTS.md) — единственный текущий реестр требований владельца. Дополнять только новыми требованиями/изменениями, которые владелец прямо сформулировал; не переносить туда решения, выводы, задачи реализации или журнал работы.
- [APPROACH_VARIANTS.md](docs/approaches/APPROACH_VARIANTS.md) — рабочая карта способов и альтернатив; не считать её источником требований.
- Пункты UR-001—UR-010 восстановлены из сохранённых сводок и помечены как пересказ: исходные полные транскрипты старых обсуждений не восстановлены. UR-011—UR-015 происходят из сообщений владельца 22.12.2026.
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
- Не путать чтение, комментарий, публикацию поста и административные полномочия.
- Не публиковать комментарий без явной команды владельца и точной идентификации исходного поста.
- Не создавать дополнительные сервисы, БД, очереди, режимы или ручные recovery-процедуры без доказанной необходимости; соблюдать devserver-simplicity.
- Не выполнять развёртывание/изменение производственных credentials автоматически в рамках локальной доработки.

## 9. Следующие действия

1. Завершить review локального VibePublish diff, документацию и полный test run; сохранить все изменения только в относящейся к задаче ветке.
2. Подготовить PR для review, не выполнять production rollout/installation без отдельного согласованного шага.
3. Для включения runtime проверить наличие правильных уже существующих reader service и editor user credentials, не показывая значения токенов. Проверить чтение открытой чужой ленты и точного поста, а затем отдельную согласованную тестовую публикацию комментария. Никакой публикации постов в чужой паблик.
4. Получить первые 30–50 последовательных оригинальных permalink и полных текстов из «Это Кёниг, детка!»; фиксировать реальные provider receipts и attachments.
5. Разметить утверждения, привязать доказательства РКБ и альтернативные источники по [схеме корпуса](docs/research/corpus-schema.md).
6. Только после выборки сравнить подходы и фильтры. Обновлять рабочие документы, не мутируя требования владельца.

## 10. Мониторинг постов и OpenCode

Актуальная архитектурная постановка: [Kaggle-мониторинг исторических публикаций](docs/approaches/2026-12-22-kaggle-monitoring.md).

Зафиксированное решение MVP: один ежедневный приватный Kaggle Notebook; инкрементальное чтение выбранных публичных VK-пабликов с отдельными курсорами; SQLite внутри notebook; приватный versioned Kaggle Dataset для надёжного checkpoint; детерминированные фильтры до OpenCode; динамический список бесплатных моделей; экспорт ранжированного outbox в ChatGPT. Kaggle schedule заменяет cron. Нет PostgreSQL, WSS, отдельного worker или MCP на старте.

OpenCode делает только первичный triage. ChatGPT остаётся этапом проверки фактов по РКБ и подготовки индивидуального черновика. Kaggle ничего не публикует в VK. Явное подтверждение владельца и точная идентификация поста по UR-009 сохраняются.

Общий дневной лимит — максимум 40 опубликованных исторических комментариев на весь проект и все ChatGPT tasks/accounts. 20–40 — не обязательная квота. При выборе shortlist учитывать реальные просмотры поста и размер аудитории паблика, распределять кандидатов по разным пабликам вместо обработки строго по времени.

Снимок live OpenCode catalog на 22.12.2026: 10 моделей отмечены free в подключённом Zen-каталоге DevCoveer; только Big Pickle имела недавний успешный inference receipt. Это не Kaggle runtime test и не доказательство доступности всех моделей из notebook. Для unattended Kaggle потребуется OPENCODE_API_KEY в Kaggle Secrets. В текущем контексте Kaggle connector не был авторизован; scheduled handoff Kaggle → ChatGPT пока не проверен.

MCP очереди не создавать до проверки существующего Kaggle connector. Если он не обеспечивает стабильное чтение private outbox для scheduled ChatGPT task, добавить минимальный read-only интерфейс кандидатов поверх outbox, не перенося очередь в core РКБ. Другие темы в будущем поддерживать через topic profiles, но универсальный сервис до появления второго рабочего кейса не строить.

Соседние проекты не подключать: my-data-hub — более тяжёлая PostgreSQL/Kaggle control-plane платформа; my-daep — orchestration coding jobs OpenCode; kaggle-runtime пока не является обязательной production-зависимостью.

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


## 12. RKB shortlist — direct v18 readback and corrected Task Launcher goal — 24.12.2026

### Текущая идентичность цели и состояние launcher

- В актуальном контракте [SHORTLIST_GOAL.md на рабочей ветке PR #1](https://github.com/onedayonemasterpiece/rkb-comment/blob/chatgpt/restore-kaggle-control-plane-20261222/docs/operations/SHORTLIST_GOAL.md) канонический Goal ID уже изменён на **rkb-comments**. Регистрация **rkb-shortlist** была ошибочной; она остаётся paused/disabled и не должна возобновляться.
- Стартовый job ошибочной регистрации `39695959-2c1c-4026-924f-c0d65dbd98a7` теперь имеет `model_status=done`, `execution=done`, `goal_done=false`; итог окна записан в его `model_summary`. Цель этим не завершена.
- Связанный отдельный read-only job `6d90a457-6c2c-43ee-aafb-3c39b7dcafa2` завершился `needs_review` после тайм-аута браузерного чтения; его сообщение говорит, что prompt не отправлялся. Попытка штатной reconciliation отклонена, поскольку этот job имеет тип `read`, а не `start/continue`; операция не изменила состояние. Не повторять чтение вслепую и не считать этот job новой рабочей сессией.
- Правильная цель **rkb-comments**, lane `comments`, 30 минут, зарегистрирована, но при проверке оставалась paused с `run_count=0`. После терминализации стартового job ошибочной цели допустимо включить только эту уже существующую цель с тем же lane ID. Не создавать новую цель/дорожку и не включать `rkb-shortlist`.

### Прямая проверка Kaggle v18 и SQLite

- Текущее состояние приватного kernel проверено непосредственно через официальный Kaggle SDK в существующем DevCoveer workspace `regional-knowledge-base`: `zigomaro/rkb-vk-comments-monitor`, kernel ID `154177798`, latest version **18**, `is_private=true`, status **COMPLETE**, failure message отсутствует. Другой Kaggle connector не использовался.
- Launcher run: `rkb-vk-comments-monitor-2612232330a63dfc`; inner monitor run: `rkb-vk-monitor-20261223T233538Z`. Inner receipt: `complete`, `stop_reason=completed`, `stop_stage=cycle_complete`.
- Монитор: 28 wall sources scanned, 27 новых wall posts, 26 post triage assessments. Crawler: 4 discovery pages, 8 завершённых source samples, 39 sample posts fetched; source triage errors=0.
- OpenCode physical ledger: 35 requests = 34 successes + 1 `provider_free_limit`; post decisions=26; source decisions=8; vision requests=0. Ошибок triage нет. Это измерение одного запуска, не фиксированная квота и не оценка качества reasoning.
- VK: 52 API requests, rate limit=false, `vk_requests_made=true`; комментарии/посты не отправлялись, VK writes=0.
- Exact artifacts: `artifacts/codex/kaggle/rkb-comment/rkb-vk-comments-monitor-2612232330a63dfc/`. Preview содержит 6 кандидатов. Полный `triage-audit.json` содержит 27 post rows: keep=7, maybe=5, exclude=14, prefilter_excluded=1. Source audit: 8 samples — exclude=7, review=1 (community exclude=4; profile exclude=3, review=1).
- Все 6 Preview candidate keys совпали с audit rows и решением `keep`; каждая из этих шести записей проходит шесть полей UR-025: `decision=keep`, strong history relevance, допустимая regional relevance, strong historical anchor, high commentability, `media_unverified=false`. Разделение Preview: 4 community + 2 profile. Седьмой model `keep` — `vk:159429355:1558` — не был передан в shortlist из-за `media_unverified=true`; строгий gate не ослаблялся.
- Preview audit не равен полной визуальной приёмке: в полученном output доступны текст, ссылки и метаданные attachment IDs/types/titles, но фактические image/video payloads не были предоставлены для просмотра. Поэтому содержание медиа не подтверждено визуально. Кандидат `vk:-213111974:837` — просьба о пожертвованиях на ремонт исторического храма — требует отдельного downstream социального решения; сам факт сильной исторической темы не является разрешением писать публичный комментарий.
- Независимый SQLite readback выполнен в режиме `mode=ro` + `PRAGMA query_only=ON`: файл **872,448 bytes**, SHA-256 `47fefc0b55bc22afc6b2a7ca9643e7ba783c96d0ffbabca771a74babe6e42364`; ровно одна строка `runs` для inner run, `status=complete`, а `runs.metrics_json` в точности равен `metrics` из inner `run-receipt.json`. Таблица `candidate_queue` содержит 42 строки. Полный per-candidate claim/request-key reconciliation в этом окне не выполнялся.
- Важный незакрытый пункт metric contract: raw `opencode_model_usage` присутствует, но производная сводка **model_id × task_type/context × status** (успешные ответы, `provider_free_limit`, прочие ошибки) в receipt отсутствует. В следующем кодовом шаге добавить только вычисляемую агрегацию из raw ledger и тест её сверки; raw rows оставить источником истины.
- Текущий код/test baseline в PR #1 — commit `6610577008888c6bfc7586eb6c4b3964756f483c`; актуальный Notebook на ветке PR содержит эти source changes, включая social-fit. Его embedded `SOURCE_COMMIT` всё ещё указывает на `000b985b1cd88992c7b9e3d59a04d4dcade944d5`, то есть marker надо синхронизировать с фактическим source/test commit перед следующей загрузкой Notebook. Сам v18 использовал более ранний Notebook blob `74e70549a8f45a71f60bd95007dc06fa42c8e818` и module commit `000b985b1cd88992c7b9e3d59a04d4dcade944d5`; не приписывать v18 более поздний social-fit код.
- Код, Notebook и тесты остаются в открытом PR #1 (`chatgpt/restore-kaggle-control-plane-20261222`, проверенный head на момент этой записи: `e4b75f76fa33dc866fa0d8ac854310783718f69c`). На `main` этих файлов нет. Этот checkpoint добавлен только в `main/RESTORE_CONTEXT.md`; PR не смержен, deploy не выполнялся, code changes и новый Kaggle run v19 в этом окне не выполнялись.

### Следующий рабочий шаг

В правильной существующей цели `rkb-comments`: исправить derived model/task/status summary и stale Notebook source marker минимальным diff в текущем PR branch; добавить regression/wiring test; проверить актуальный HEAD и только затем через существующий DevCoveer launcher выполнить один v19 run, начиная от этой exact v18 SQLite checkpoint. До такого запуска не менять критерии UR-025, не считать неизвестные визуальные вложения просмотренными и не расходовать попытку на пустой smoke/status run.


## 13. Derived OpenCode usage summary and current verification boundary — 24.12.2026

### Minimal code change saved in PR #1

- The next action from §12 was completed on the existing PR branch `chatgpt/restore-kaggle-control-plane-20261222`, without merging or deploying:
  - `prototype/vk_monitor.py`: added pure `summarize_opencode_model_usage(rows)`, grouping physical rows by `model_id × task_type × status`; context categories are `rkb_evidence`, `vision`, `source`, `post`, `other`; returns `total_attempts` plus sorted groups. Commit `7fd7cb4ca5c166109a17856ad027dc5e6ce32dcc`, blob `1d304210321fcc5f7f9e8645c2b1697356dfe143`.
  - `notebooks/vk-monitor-prototype.ipynb`: embedded module replaced with exact saved module; `SOURCE_COMMIT` synchronized to `7fd7cb4...`; runtime API guard requires the helper; metrics now contain `opencode_model_usage_summary` next to the unchanged raw `opencode_model_usage`. Commit `440fb66b69f5b9d64ca69c1847803d425b9b2344`, blob `dea26f59f45e76dcc1daf2b76680dbf2ded8caf6`.
  - `tests/test_notebook_wiring.py`: added regression test for multiple model/task/status groups, count reconciliation and Notebook wiring. Commit `e8f45fa99bf85ad73cf0f6ef962018b7bd17f64a`, blob `4698c169ea1ed21237142633a7289ef69e9e0698`.
- Remote readback from PR branch verified the embedded module exactly matches the module file; marker points to the exact module commit; raw ledger remains; summary is wired into the metrics object; and test is present. Current PR head after worklog and handoff updates: `39f695831f87d3798239aa5475c20d1c70e9d4d7`. PR #1 remains open and unmerged.
- Regression test execution is **NOT RUN**. GitHub Actions has no run or combined status for these code/test commits. The previously observed run #266 targets the older `e4b75f76...` code and is not applicable evidence. The test must not be reported as passing.

### Retrospective grouping of the v18 physical ledger

The exact saved v18 `run-receipt.json` was re-read in two ranges and parsed as one JSON document. The 35 `opencode_model_usage` rows regroup to:

| model_id | task_type | status | attempts |
|---|---|---|---:|
| `opencode/deepseek-v4.1-flash-free` | post | inference_ok | 26 |
| `opencode/deepseek-v4.1-flash-free` | source | inference_ok | 7 |
| `opencode/big-pickle` | source | inference_ok | 1 |
| `opencode/big-pickle` | source | provider_free_limit | 1 |
| **Total** | | | **35** |

The 35 grouped attempts reconcile to the 35 raw rows (34 inference successes and one provider quota rejection). This is a retrospective calculation from v18 evidence; the old receipt was not changed and this is not yet a live receipt produced by the new helper.

### Runtime and continuity limits

- The retained v18 artifact tree currently contains `run-receipt.json`, `preview-outbox.json`, `triage-audit.json`, logs and model inventory, but not `output/vk-monitor.sqlite3`. §12 records the successful earlier independent DB readback: 872,448 bytes, SHA-256 `47fefc0b55bc22afc6b2a7ca9643e7ba783c96d0ffbabca771a74babe6e42364`. The previous readback remains historical evidence; the exact file bytes are not present in the retained run directory observed in this window. Do not start v19 from a filename or historical hash alone.
- DevCoveer lookup found no local `rkb-comment` checkout. The available `regional-knowledge-base` worktree is a separate repository on main HEAD `2fe836d741b45c821fbc4ebca245c6e269e0855f`, dirty with unrelated tracked changes and RKB artifacts; it was not edited or cleaned. An unrelated active book source-intake work item was left untouched.
- The current Task Launcher goal is active as `rkb-comments/comments`, 20-minute interval; job `c6ca578c-0638-4f5e-9faa-f9cde5945c10` is `sent/started`. Read-only history inspection of its chat returned `history_error` (inaccessible frame, `last_user_text=null`, `reply_generating=true`). This does not prove non-delivery; preserve the original job identity and do not resend it.
- The current live Kaggle kernel/run identity was not reverified here. No v19 run, VK write, comment, merge or deployment was performed.
- The current handoff and append-only memory were updated in the PR branch: handoff commit `39f695831f87d3798239aa5475c20d1c70e9d4d7`, readback blob `82882467b4bfb08ff5df8327060dbeab2e4112c9`; `RKB_COMMENTS_WORKLOG.md` was created because it was absent, commit `870022d5fd29afbfef75bf0c480b19f5beb8f33e`, readback blob `f96df711fdeaee833b2c4da76dad502465c06fb2`.

### Current decision and next action

The derived summary and Notebook wiring are saved and remotely verified, but are not tested or live-verified. The comments lane remains incomplete: only the v18 run is established here, not the required five comparable real runs or the remaining continuity, audit, throughput, backlog and shortlist criteria.

Next: reconcile the original Task Launcher job and obtain a fresh read-only live kernel/run status through the existing DevCoveer RKB launcher; recover and verify the exact v18 SQLite bytes; run the regression suite against the exact current PR code through a valid test path; only then consider one v19 run from the exact v18 checkpoint. No smoke run, resend, gate relaxation, merge or deployment.


## 14. RKB Comments live continuation checkpoint — 24 December 2026

This is a pointer checkpoint on `main`; the active RKB Comments lane's canonical operating memory remains on its unmerged PR branch. Do not copy the append-only Worklog or Handoff into a second main-branch copy, and do not merge/deploy PR #1 as part of the shortlist goal.

- Goal/lane: `rkb-comments` / `comments`; Task Launcher job `ad40db7c-02d7-4dd9-9ae0-47ba836a5b98`; goal remains enabled/active, 20-minute cadence.
- Canonical PR branch: `chatgpt/restore-kaggle-control-plane-20261222`, current head at checkpoint `fc60d88c69cb5a004cd9b1e9dbceb8cf9c3f70e3`.
- Canonical Handoff: [RKB_COMMENTS_HANDOFF.md](https://github.com/onedayonemasterpiece/rkb-comment/blob/chatgpt/restore-kaggle-control-plane-20261222/docs/operations/RKB_COMMENTS_HANDOFF.md); current saved blob `e7f461d2e4bdd521730a64fd70cc256804b90ec9`.
- Canonical append-only Worklog: [RKB_COMMENTS_WORKLOG.md](https://github.com/onedayonemasterpiece/rkb-comment/blob/chatgpt/restore-kaggle-control-plane-20261222/RKB_COMMENTS_WORKLOG.md); current saved blob `78c3756e44ee27f99a5056e8f66319d90aaff50b`.
- Current real run: DevCoveer job `job_b2271f2b65ede66854e8428e`, operation `op_f77854e495a1d3f87feda538`, run `rkb-vk-comments-monitor-26122411272456c2`, private kernel `zigomaro/rkb-vk-comments-monitor` (ID 154177798), version 19. The one actual push occurred at 2026-12-24T11:28:16.850218Z and counts as attempt **1/8**. Never repeat it.
- Last observed provider state: `QUEUED` through 2026-12-24T11:30:44Z, failure message empty; launcher job remained active/running. There was no terminal v19 receipt, metrics, Preview, triage audit or SQLite output at the last bounded read.
- Exact v18 starting checkpoint remained verified at 872,448 bytes, SHA-256 `47fefc0b55bc22afc6b2a7ca9643e7ba783c96d0ffbabca771a74babe6e42364`; only selected tuning is `discovery_pages_per_run=1`.
- Independent readback of v18's complete `preview-outbox.json` found six shortlist rows, but no original candidate media payloads in the retained run tree; every row has `visual_review=none`. The text-only audit in §9.33 does not close visual/manual acceptance. Do not infer media contents or loosen UR-025. Detailed evidence is in the canonical Worklog/Handoff linked above.
- Acceptance remains incomplete: no comparable terminal run yet, no five-run balanced-throughput/backlog window, no two consecutive final clean audited runs, and visual/manual review remains open. Next action is to follow this exact v19 job/run and inspect full artifacts only after meaningful progress/terminal state. No duplicate push, VK comment/post/write, merge or deployment.



## 15. RKB Comments — v19 terminal failure and post-fix verification checkpoint — 24.12.2026

This remains a pointer/checkpoint on main. The canonical append-only Worklog and live Handoff remain on the unmerged PR #1 branch; do not create duplicate copies on main and do not merge/deploy PR #1 as part of this shortlist goal.

- Goal/lane: rkb-comments / comments. Current window job: 0ba42fe4-2c0d-4d9b-9092-fbf350499490. Durable goal remains enabled/active, 20-minute cadence, run_count=7; no goal mutation was performed. Previous job 85feb2b1-eba1-4670-b97a-475a1b5b612d is no longer retrievable after Launcher compaction (Job not found); do not infer completion or resend it.
- Canonical PR branch: chatgpt/restore-kaggle-control-plane-20261222. Canonical Handoff blob: 66635367f632db970a75f0dc215731f9fa868b12 (commit 49620308657a7fa8e22043e11fbf2a0ebc7d4789). Canonical root Worklog blob: 469a8df6e31bcaec88ecaf3e976f18660c2d868b (commit 0d17ce7597c7bf888dcf0ae127399f649baf70b9). Both were read back from the PR branch after their writes.
- v19 run rkb-vk-comments-monitor-26122411272456c2, DevCoveer job job_b2271f2b65ede66854e8428e, operation op_f77854e495a1d3f87feda538, private kernel version 19, is confirmed terminal ERROR at 2026-12-24T11:40:32.462083Z. The single push is attempt 1/8; never repeat. No complete receipt, Preview or triage audit exists, so it is not comparable and its partial DB is not a valid checkpoint. Root failure was OpenCode Web Search during triage_post.
- Existing PR branch fix is remotely present: Notebook blob d85ebd09e2a6706e863933edcab2323f930e7b40 writes OpenCode V2 websearch=false and denies webfetch via permissions before CLI install/start; regression test blob 7fb0d72e5c8109e20343c24a887ec4e62bb668ee asserts the config and ordering. The module blob is 1d304210321fcc5f7f9e8645c2b1697356dfe143. Local RKB reader is still unbound and must report unavailable; no external web fallback.
- Current main at this checkpoint is 201ba5c602c4b400cbea2d86c3d6652ba1e0172e. PR branch code-bearing head was e2686f537fcf568e52d666955281ecaada4079da before Worklog/Handoff-only commits. Main has three commits since merge base 0328adca94e0947a089d6993a1c79e01f69dc223, all only RESTORE_CONTEXT.md; monitor source/Notebook/tests remain PR-branch-only. PR #1 remains open, unmerged and mergeable=false. No merge, rebase or deployment was attempted.
- Exact-head Actions lookup for e2686f5 returned no pull_request or push runs. DevCoveer cannot resolve rkb-comment as a local project, so no local suite was run in the separate regional-knowledge-base runtime workspace. No test/CI pass is claimed.

Next action: inspect the normal PR pull_request workflow after the latest documentation commits against the exact final branch head. Once the regression/full suite passes, re-attest the exact v18 checkpoint (872,448 bytes, SHA-256 47fefc0b55bc22afc6b2a7ca9643e7ba783c96d0ffbabca771a74babe6e42364) through the existing permitted launcher route before considering a single post-fix full run as attempt 2/8. All acceptance criteria remain incomplete: five comparable runs and sustainable backlog, exact metric/registry/UR-025 continuity, complete manual/visual audit, two consecutive clean final audits, operational handoff and a confirmed post-fix source-isolation run.


## 16. RKB Comments — final no-CI checkpoint — 24.12.2026

Pointer/checkpoint only. Canonical append-only Worklog and live Handoff remain on the unmerged PR #1 branch. Do not copy either document onto main and do not merge/deploy PR #1 as part of this shortlist goal.

- Goal/lane: rkb-comments / comments. Current window job 0ba42fe4-2c0d-4d9b-9092-fbf350499490; persistent goal active, 20-minute cadence, run_count=7. No goal setting or prompt was changed.
- Current canonical PR branch head: 3a8f8c5993be2c2fb5c395676ec2827ad81d8ce7. Current Handoff blob: 1752fd77ffde99aa20686c1af46eeff19095ec8e (commit 3a8f8c5993be2c2fb5c395676ec2827ad81d8ce7). Current root Worklog blob: e327c640c7385ef961e1bfff30641ea152541205 (last append commit c06be03113fdb7073e926d76ff4dbced9d5a6538). Both canonical files were read back after writing.
- v19 run rkb-vk-comments-monitor-26122411272456c2, job job_b2271f2b65ede66854e8428e, operation op_f77854e495a1d3f87feda538, private kernel v19, ended terminal ERROR at 2026-12-24T11:40:32.462083Z. The single push is attempt 1/8; never repeat. No complete receipt, Preview or triage audit exists; v19 is not comparable and its partial DB is not a valid checkpoint. Root failure: OpenCode Web Search during triage_post.
- Existing PR branch post-fix artifacts remain module blob 1d304210321fcc5f7f9e8645c2b1697356dfe143, Notebook blob d85ebd09e2a6706e863933edcab2323f930e7b40, test blob 7fb0d72e5c8109e20343c24a887ec4e62bb668ee. Notebook config disables Web Search and denies Web Fetch before CLI install/start. The exact regression test is present but NOT EXECUTED / NOT PASSED. The configured unit workflow offers pull_request and push-to-main triggers but no workflow_dispatch.
- Exact-head Actions queries for the earlier checkpoint heads 49620308657a7fa8e22043e11fbf2a0ebc7d4789 and 9215cc3c7372738fd4ad11abe32663ee67610e53 returned no pull_request/push runs; combined status was empty. No test result is claimed. No further docs-only PR commits should be created just to try to trigger Actions.
- PR #1 remains open, unmerged and mergeable=false. Current main remains separate; source, Notebook and tests stay PR-branch-only. No rebase, merge or deployment occurred.
- Exact known-good checkpoint lineage is v18: 872,448 bytes, SHA-256 47fefc0b55bc22afc6b2a7ca9643e7ba783c96d0ffbabca771a74babe6e42364, inner run rkb-vk-monitor-20261223T233538Z. Re-attest/reuse via the existing permitted launcher path before the next run; never reconstruct from hash or use the v19 partial DB.

Next action: inspect a real ordinary PR Actions run when the normal route produces one. Once the full suite passes and the v18 checkpoint is re-attested, consider one post-fix full Kaggle run as attempt 2/8. All lane acceptance criteria remain incomplete: metric/registry/UR-025 continuity, five comparable balanced runs and sustainable backlog, complete manual/visual audit, two consecutive final clean audited runs, operational handoff and a confirmed post-fix source-isolation run.


## 17. Final exact PR head status — 24.12.2026

- Exact current PR #1 branch head is 3a8f8c5993be2c2fb5c395676ec2827ad81d8ce7; PR head_sha matches. GitHub Actions lookup for this exact SHA returned no runs for pull_request or push, and combined commit status is empty. PR remains open, unmerged and mergeable=false.
- Current canonical Handoff blob on the PR branch is 1752fd77ffde99aa20686c1af46eeff19095ec8e; canonical append-only Worklog blob is e327c640c7385ef961e1bfff30641ea152541205. Their content was read back after writing. Do not copy these files to main.
- The configured PR unit-test workflow did not execute on the final head. The existing Web Search/Web Fetch regression test is present but unexecuted; no test/CI pass is claimed. Do not create further docs-only PR commits to manufacture a workflow event.
- v19 remains terminal ERROR, one push/attempt 1/8; no repeat. The next valid step is an ordinary PR Actions run when the normal route produces one, followed by exact v18 checkpoint re-attestation before considering run attempt 2/8. Lane acceptance remains incomplete.


## 18. Restore snapshot — 2026-12-28T06:42Z — Main P0 owner-boundary result

Launcher window/job: `a6d3ab11-750e-4109-ac95-825b00f8b96b`. This is a new evidence snapshot, not product completion.

- Canonical root Worklog append: commit `2cb19d965ade349883d0787dd9da8bc26d348d0b`, blob `ca19f64014e4d219514feb9f98aaa7392241a6ad`. Current Handoff override: commit `b45eb16b0f2c8ab39f3445d4dc102c19a660c15b`, blob `299ce2cacc8cb4700a62d138bc7f82b18b24553c`. Both files were written to canonical repository `onedayonemasterpiece/rkb-comment`, default branch `main`; the task registry had no lifecycle transition.
- Global Driver/Main-002 sponsor continuation was held by this window and is relinquished at exit; PG Steward, FIOO and FQO are unowned. `RKB-MAIN-002) and `RKB-PG-001) remain `IN_PROGRESS`; `RKB-PG-004) remains the sole `DISPATCHED/UNKNOWN` reservation. The complete Slack thread was read through all cursors before project action; START/takeover, independent Main/PG hourly alerts and evidence heartbeat/results are in root `C0C8RT9JB2P), messages `1798440083.772109`, `1798440085.933799`, and `1798440169.929139`.
- Main `zigomaro/rkb-vk-comments-monitor/37) official exact CLI readback = `KernelWorkerStatus.COMPLETE`; Notebook SHA-256 `581928654ae136bc70b6f4117cac8d276680e10ee49fd7167287c05a04109bae`. Product remains BLOCKED at missing PG saved output/manifest/export and absent Main `kernel_sources); actual model-originated RKB tool calls, executed SQL, passage/source IDs = 0. No Main /38 was pushed.
- Main primary worktree remains `/home/dev/projects/regional-knowledge-base`, `main@2fe836d741b45c821fbc4ebca245c6e269e0855f`, tracked digest `446cd704e138a692d284d63d9fc57d990e6246806c4642986858fe4141a27e4a`, existing 3 dirty tracked paths and incomplete untracked inventory preserved.
- Safe host inventory shows only registered `mcp` and `bge_controller); no checkpoint service or other Kaggle service. Safe MCP environment does not expose `RKB_KAGGLE_SOURCE_CONFIG`, `RKB_BGE_QUEUE_PATH) or selected `target.dataset_checkpoint). Complete post-restart 20-minute BGE-controller logs had 0 matches for `SourceDatasetCheckpoints`, `dataset_checkpoint), and `source_restore). Protected EnvironmentFiles were not read. The live snapshot-owner binding is UNKNOWN at safe surfaces, not absent; previous review establishes BGE /489 is not the primary publisher.
- PG Lab /18 is terminal COMPLETE but Stage-C failed before model tool execution: `base_sequence=70086) vs restored read-only SQL `applied_seq=70104`; model tool/SQL/passages/source IDs 0. Required saved output trio is absent. PG-004 remains the single original uncertain dispatch request `4a0f70d6-3f44-4c42-85b5-5c0d1db9f004) / job `18172ba9-6991-4d9d-ad45-a5e1af8ad8e`; Launcher returns Job not found, which is not proof of pre-delivery. Do not retry/duplicate or edit its reserved builder/verifier/export-candidate scope.
- One next action: obtain a non-secret readback of the existing snapshot-owner binding or reconcile PG-004's original delivery/output; after same-run output hashes exist, prove the actual Main kernel-source mount, 252-member fidelity and model-originated OpenCode local RKB retrieval. Main and PG P0s remain independent.
- Safety counts: source/Notebook edits 0, tests rerun 0, Kaggle push/run/cancel 0, Dataset/production PG writes 0, VK writes/posts/comments/replies 0, paid inference 0, credentials/ACL changes 0, merge/deploy 0. Persistent goal remains enabled and unaccepted: `goal_done=false`.


## 2026-12-28T09:05Z — Main P0 readback / Global Driver relinquished — Launcher 00055564-d41f-4061-96a9-74f981b4faab

Canonical Slack RESULT/HANDOFF: https://mira-projects.slack.com/archives/C0C8RT9JB2P/p1798448790025959?thread_ts=1798199123.337329&cid=C0C8RT9JB2P

- Global Driver + sponsor continuation `RKB-MAIN-002` were held only by this window and relinquished without successor; next eligible window takes Main P0 if no newer claim. Independent PG Steward is held by window `56f0974d-eed7-40b7-b18a-1894b6a6ddb1` (claim `1798448387.528909`, heartbeat `1798448666.973419`); do not overlap its PG-001 source/Notebook scope. FIOO/FQO were not claimed.
- Canonical task index remains `onedayonemasterpiece/rkb-comment@main`, blob `27007e1ada22c9f79970c7f4d95c39e228d86e2c`; task state unchanged: Main-002 IN_PROGRESS, PG-001 IN_PROGRESS, PG-004 DISPATCHED/UNKNOWN, Main-003 NO_CHANGE.
- Official DevCoveer CLI/profile `zigomaro`: exact Main `/37` status COMPLETE, exit 0. Exact `/37` saved outputs are only inventory, preview, run receipt, triage audit and SQLite; no PG source payload/manifest/export. Last changed run `2026-12-27T16:36:07.397Z`, Notebook SHA-256 `581928654ae136bc70b6f4117cac8d276680e10ee49fd7167287c05a04109bae`; inner run `rkb-vk-monitor-20261227T163630Z`, receipt SHA `ddd2e93ce5964ec302ec6cdd2694961e20577205378242cf87df1a68ad18f4f3`, PARTIAL / `completed_with_errors`.
- Same-run metrics: 28 posts seen, 20 assessed/28 attempted, 4 candidates (keep4/maybe7/exclude9/triage_error8), 90 sampled posts, 2,440 deferred and 0 fetched/resumed; 48 raw model attempts (39 inference_ok, 9 provider_free_limit); 20 RKB searches planned but 0 actual RKB search/tool calls, 0 local SQL and 0 passage/source IDs. VK writes=0.
- SQLite prior exact-run byte identity remains 3,219,456 B / SHA-256 `83b51420b0b9057acee442e292d7707d28609939ae8c3385155052474fbb1357`. This window re-requested the version-qualified output, exit 0, but DevCoveer direct database file metadata/hash probes were denied by `secret_path`; no bypass and no fresh hash claim.
- Main v38 quota proposal is NO_CHANGE, exact test op `op_86ec5eb16bd285b750f4a6e5` exit0/4 passed; no candidate Notebook exists and no no-op `/38` pushed. Main classification BLOCKED (not active/unknown, not ready), with `kernel_sources=[]` and no local RKB retrieval proof.
- PG Lab `/18` remains COMPLETE but Stage-C failed before tool invocation (`base_sequence=70086`, restored `applied_seq=70104`, no SQL/passages/source IDs). PG-004 remains the sole DISPATCHED/UNKNOWN exporter request/job `4a0f70d6-3f44-4c42-85b5-5c0d1db9f004` / `18172ba9-6991-4d9d-ad45-a5e1eaf8ad8e`; do not retry/duplicate or edit reserved paths. The current PG Steward traces source-owner selection through frozen `bge-launches/<run_id>/target.json`; exact safe binding remains UNKNOWN.
- Main checkout preserved `/home/dev/projects/regional-knowledge-base`, `main@2fe836d741b45c821fbc4ebca245c6e269e0855f`, tracked digest `446cd704e138a692d284d63d9fc57d990e6246806c4642986858fe4141a27e4a`; three dirty tracked paths and incomplete pre-existing untracked inventory preserved. No edits/tests/builds/provider runs/Dataset/PG writes/credential/ACL changes/merge/deploy; paid inference=0; VK writes=0.
- Next action: after the exact PG saved payload+manifest+export is available, next Global Driver verifies Main `kernel_sources` mount/hash, then Main-local read-only restore and actual OpenCode model tool → local CLI → real SQL → passage/source IDs/provenance. Until that export exists, no safe Main Notebook increment. Persistent objective remains enabled and unaccepted: `goal_done=false`.

## 19. Restore snapshot — 2026-12-28T09:18Z — PG checkpoint publisher active, capture failure unresolved

Launcher window/job 56f0974d-eed7-40b7-b18a-1894b6a6ddb1; canonical Slack RESULT/HANDOFF/relinquish: https://mira-projects.slack.com/archives/C0C8RT9JB2P/p1798449447166449?thread_ts=1798199123.337329&cid=C0C8RT9JB2P. Persistent product objective remains open: goal_done=false.

- PG Steward held only PG-001 and sponsor accountability, then relinquished without successor. Global Driver was relinquished at Slack 1798448790.025959; FQO at 1798448959.984579; FIOO previously at 1798445210.086759. Task states/index unchanged: Main-002 IN_PROGRESS, PG-001 IN_PROGRESS, PG-004 DISPATCHED/UNKNOWN, Main-003 NO_CHANGE.
- New verified source-runtime result: active regional-knowledge-base.service is configured with SourceDatasetCheckpoints and attempts capture for WSS run 4ca08a84-e2f5-43c5-a78d-ff18955aa347 / exact BGE provider zigomaro/rkb-bge-m3-cpu/490. Journal repeatedly records target_dataset_checkpoint state=pending reason=CheckpointPending cause_type=SnapshotError (09:06:11.137Z, 09:06:30.665Z, 09:13:08Z; last result_ack status checkpoint_pending). Publisher absent is no longer a valid hypothesis.
- Official authenticated DevCoveer CLI profile zigomaro: exact /490 remains KernelWorkerStatus.RUNNING. Exact files/output are empty; saved logs are not available while RUNNING. A bounded read-only kernels logs ... -f yielded no stdout and timed out after 15 seconds. Kaggle MCP returned Unauthenticated. The provider operation was not cancelled or duplicated.
- Exact native SnapshotError code is UNKNOWN: WSS worker catches capture errors and emits generic snapshot_capture_rejected, logging only exception type; publisher journal likewise discards exception args. Host inventory registers no permitted file roots (roots=[]); no environment/secret read or path-boundary bypass. Next discriminating action is to retrieve the exact /490 final provider log/output after it becomes terminal and compare the embedded source pins with producer fix 760c93f....
- PG checkout unchanged: /home/dev/projects/mira-rkb-local-binding-20261206, branch chatgpt/rkb-pg-opencode-stage-c-20261227, HEAD 8b8da6965f7f957b0dec6369b99e2e325287499b, tracked digest a2c3b99ba2af801627ffaa714bcc7fd1b06970a4f34a77f3ff9a9f720b75512a. Producer SHA 760c93f23275d869a4e9a7f64a514e314eeaf98864294c8fd930c8a0a8dc7eb3; focused regression SHA 6063882965c97012adbee405912318099464206eefd39eb2bdf40a25f41f6d71. No source/Notebook/worktree writes; prior test evidence not rerun on unchanged inputs.
- PG Lab /18 remains COMPLETE but Stage-C failed before the model tool; prior same-run values are base_sequence=70086, restored read-only applied_seq=70104, with no actual SQL/passage/source IDs. PG-004 remains the exclusive DISPATCHED/UNKNOWN exporter request 4a0f70d6-3f44-4c42-85b5-5c0d1db9f004 / job 18172ba9-6991-4d9d-ad45-a5e1af8ad8e; no retry, self-execution or reserved path writes.
- Safety: VK writes=0, paid inference=0, production PG writes=0, Dataset mutations=0, credentials/ACL changes=0, merge/deploy=0. Next arriving windows take unheld roles independently; Main remains the oldest independent P0.


## 20. Restore snapshot — 2027-01-01T08:18Z — Main /57 terminal; task graph refreshed

Canonical execution target: GitHub repository onedayonemasterpiece/rkb-comment, default branch main. Read the compact active Slack thread C0C8RT9JB2P / root 1798468236.395289; do not reread the 2,018-message archive root 1798199123.337329 wholesale.

### Latest Main operation and exact result
- Main kernel 154177798, Kaggle project rkb-comment, profile zigomaro. The source-restoration push /57 has terminal official CLI status KernelWorkerStatus.COMPLETE (exit 0; not timed out). Inner run rkb-vk-monitor-20270101T073857Z, status partial, stop_reason=completed_with_errors, stop_stage=cycle_finished_with_errors; 26 errors at post triage.
- Same-run: 28 wall pages / 2,513 wall items / 28 new posts; prefilter passed 28/28. Source triage attempted and assessed 20/20 with 0 source errors (2 include, 9 review, 9 exclude). Candidate count 0; no outbox candidates or VK writes. Pending-new-post deferred count 2,441.
- Exact stable output hashes: run receipt 31,926 B / d1eb70284fed7c29e32568faf9ab73fa20b94c26f108522c27d7e1dc5b90fbb3; audit 150,150 B / 932ffe462d8973c0f7a0cd044dec173cde097edb9108339dd9592eb484deae71; checkpoint manifest 396 B / 0f79f19fb2180020ef9681c1219eabcc7e58f23420a68c1cfcffb94503effe70; preview 294 B / d8fec7c9d8e7f41b45e34f7c82755970702b5bc3100d4a378b0042367f387384; monitor log 27,170 B / 46857a1fa534c27281038e1c4cf258afb5ef98cda81ea75d0039ad38c3fe339c. All reads stable. SQLite was not selected, fetched, opened, read or hashed.
- Natural M006 source-rate-limit discriminator: two source provider_rate_limit attempts on opencode/crux-alpha-free (source 2816414 / retry-after 6,523 ms; source 868977531 / 5,044 ms) both returned conservative review / opencode_provider_unavailable in the audit. Later source -93114971 succeeded; 20/20 source samples assessed and zero source errors. The accepted current Main handler matches merged PR #19; inherited focused test 4 passed and full tests 40 passed / 2 skipped. RKB-MAIN-006 stays IN_PROGRESS because independent SQLite checkpoint byte/SHA readback is still UNKNOWN after the protected-file hash was denied. Do not bypass the protected path or duplicate /57.
- The raw pulled /57 Notebook has a different file hash from canonical Git main only because Kaggle serializes cell source arrays as strings for cells 1,4,6,7. Normalized comparison confirmed all source text, cell boundaries/metadata and top-level metadata equal. No corrective push is justified.

### PG, FIOO and FQO boundaries
- Same-run Dataset zigomaro/rkb-pg-checkpoints, PostgreSQL 17.11, read-only SQL (83 rows), TCP disabled, DB/Dataset mutations 0. Shared CLI batch: 3 correlated queries / 3 responses / 6 passages in 2 responses, one RU query unavailable; status partial, all_passages_source_scoped=false, bounded_candidate_fusion_unverified. This is batch evidence, not native model-originated calls. Native OpenCode RKB tool calls/evidence/search requests are all 0. No Gemini, Gemma or Live calls.
- OpenCode ledger: 32 attempts, 21 source / 2 post / 9 RKB evidence; 20 inference_ok / 10 provider_free_limit / 2 provider_rate_limit. No provider cost metric in the run receipt.
- FQO evidence: 8 audit rows have blank original_text; no original_wall_sequence, target owner -128773382, page positions or NOT_PROCESSED dispositions. EXP-004 30–50-row prefilter-sequence acceptance remains unmet and its task stays IN_PROGRESS under FQO. Keep its saved handoff selector handoff:src_14d45bf1d24bf8e332c8aadc separate.
- SCREEN-004 is DONE in the canonical registry and task packet after the /56 negative by-ID result plus /57 source normalization check. Do not repeat the by-ID probe or source restore.
- A separate SCREEN-002 investigator owns only a read-only /50 audit in selector handoff:src_8509f13c427b9351a9e79321; do not enter it or take its task.
- RKB-MAIN-012 remains a separate PG component task; /57 does not demonstrate its required natural transient-5xx → same-GET retry sequence.

### Current ownership and next actions
- The 2027-01-01T08:18Z recurring comments window/job f315fd06-eed9-4901-bb0a-725ff347cdaa held Global Driver only and posted its [CHANGE START] plus per-role evidence in the active Slack thread. PG Steward, FIOO and FQO were not taken by that window; role evidence is in the shared thread and append-only root Worklog.
- Next Global Driver: do not duplicate /57. M006 checkpoint byte/SHA remains UNKNOWN pending an actually supported readback route; preserve the protected-file boundary. Keep Main P0 visible and only launch a genuinely changed authorized Main candidate after an exact prior operation is terminal.
- Next PG Steward: investigate the existing PG batch source-scope/evidence-shape/bounded-candidate-fusion limitations from the exact same-run receipts; do not create a second runtime or repeat the unchanged query batch.
- Next FIOO: independently qualify OpenCode native same-turn RKB, standard Gemini, hosted Gemma and Live through the existing shared controller; production remains one selected backend per post; preserve no-retry/no-fan-out/accounting rules.
- Next FQO: continue EXP-004 from its saved task-owned selector; preserve 30–50 consecutive source-native originals before filtering, with positions and processed/NOT_PROCESSED outcomes. /57 is not a benchmark pass.
- Whole product remains unaccepted: native caller path and four callers unqualified, no candidate draft, no POST→COMMENT-DRAFT commission or pipeline-level go-live. VK writes=0, SQL/DB/Dataset writes=0, goal_done=false.
- Append-only durable records: root Worklog blob 10d78bbaad9402ef640c019ef5ee1e1106764a21; M006 packet blob 584882b22b2f35a05b60d86d3f49c6d1f13ccff6; current Handoff contains the matching first CURRENT OVERRIDE. Current window's per-role Slack result message is 1798791833.375339.

