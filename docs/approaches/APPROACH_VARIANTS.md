# Реестр вариантов и решений — рабочий документ

Этот документ ведёт исполнитель. Он **не является перечнем требований владельца** и не заменяет docs/requirements/USER_REQUIREMENTS.md.

## Правило происхождения

Полный текст ранних обсуждений с перечислением всех вариантов сейчас не восстановлен. Поэтому документ содержит только:
1. варианты, которые удаётся подтвердить сохранённым контекстом;
2. явно обозначенные дополнительные варианты для оценки, которые нельзя приписывать владельцу.

Не считать этот список полной дословной реконструкцией прежней беседы. Не переносить пункты отсюда в требования без прямого указания владельца.

## 1. Доступ к публикациям VK

### Подтверждённое предпочтение владельца

| Способ | Роль | Статус |
|---|---|---|
| VK service token | Чтение публичных community walls и доступных personal walls | Предпочтение владельца, 22.12.2026 |
| Существующий VK user token | Создание комментариев | Предпочтение владельца, 22.12.2026 |
| Существующий VK user token / текущий publish route | Публикация постов только в собственные паблики | Ограничение владельца, 22.12.2026 |

### Другие способы получить исходные посты

| Вариант | Что даёт | Ограничение / статус |
|---|---|---|
| Официальный VK API через VibePublish reader route | Полный текст, идентификаторы, дату, пагинацию, точные ссылки | Основной кандидат для реализации; требуется проверка фактических credentials и ответа API |
| Авторизованный VK UI/browser | Позволяет видеть интерфейс и оригинальные публикации | Ранее сохранённый профиль оказался неавторизованным; это не подтверждённый источник данных на данный момент |
| TeleMax или другой агрегатор | Быстрый список тем, заголовков, примерных дат и статистики | Только discovery/index; не заменяет оригинальный VK пост и не засчитывается в корпус |
| Ссылки или выгрузки, предоставленные владельцем | Точный исходный материал при наличии прямого permalink/экспорта | Резервный способ, если API/UI путь недоступен |
| Поисковые сниппеты | Тематические зацепки | Не подходят как полная цитата публикации или доказательство её точного текста |

## 2. Написание и отправка комментариев

### Технический маршрут

- Комментарий должен создаваться именно как VK comment, а не как wall post или публикация в собственном сообществе.
- Автор комментария — текущий VK user account.
- Чтение исходного поста и проверка публичности сообщества — отдельные операции от создания комментария.
- Перед подтверждением результата требуется удостовериться, что проверяется комментарий с ожидаемыми owner/post/comment ID и текстом.
- Сервисный read token не должен использоваться для записи.

### Решение владельца от 22.12.2026 — staged development, automatic production

| Этап | Режим | Статус |
|---|---|---|
| Разработка | Preview-only: ChatGPT показывает текст в ответе, не пишет в VK | Прямое указание владельца |
| Отладка writer | Одноразовые controlled publish тесты на новых постах; лимит 40/day не применяется, dedupe остаётся | Прямое указание владельца |
| Production | Полностью автоматическая публикация без согласования каждого комментария | Прямое указание владельца |

Нельзя повторно использовать тот же owner_id + post_id после preview/publish reservation, даже в другой ChatGPT task или аккаунте. Потерянная квитанция требует reconciliation, а не новой отправки. Удаление тестового комментария — только по отдельному решению владельца; удаление не освобождает исходный пост для повторного комментария.
## 3. Содержательные стратегии комментариев

Эти стратегии перечислены в сохранённой сводке прежних обсуждений как подходы, которые пользователь хотел оценивать на реальных публикациях. Формулировки — пересказ, не дословный список из оригинального чата.

| Стратегия | Применение | Контроль качества |
|---|---|---|
| Дополнение («Можно добавить…») | Новый факт, который расширяет уже опубликованное | Факт действительно новый и относится к теме |
| Альтернативная версия («А есть и другое мнение…») | Источники расходятся по датировке/интерпретации | Назвать автора и источник, объяснить различие |
| Хронологическое уточнение | Разделить замысел, проектирование, утверждение, строительство, завершение и эксплуатацию | Не переносить дату одного этапа на другой |
| Исторический контекст | Связать локальное событие с более широким периодом | Не обобщать единичные воспоминания |
| Корректировка факта | Уточнить ошибочное утверждение | Использовать только при ясном превосходстве доказательств |
| Вопрос / просьба об источнике | Ключевое утверждение пока не подтверждено | Не выдавать гипотезу за факт |
| Воздержание | Нет полезного, доказуемого дополнения | Предпочтительнее натянутого комментария |

## 4. Работа с источниками РКБ

Варианты/уровни доказательств, которые следует различать:
- первичный документ или непосредственное свидетельство;
- архивная/научная публикация;
- краеведческое исследование или справочник;
- устное воспоминание;
- поздняя журналистская публикация;
- агрегаторный сниппет или пересказ.

Возможные режимы:
- один точный источник с прозрачной оговоркой;
- несколько независимых источников, взаимно подтверждающих факт;
- несколько источников с конкурирующими версиями;
- источник найден, но его формулировка не подтверждает конкретное утверждение;
- доказательств недостаточно — воздержаться.

Не приравнивать количество найденных источников к качеству доказательства.

## 5. Выборка и фильтры

Подтверждённый порядок из сохранённого контекста: сначала последовательная выборка 30–50 оригинальных постов (исходный seed — «Это Кёниг, детка!»), затем расширение на личные стены и другие подходящие сообщества через discovery и проверка детерминированных фильтров.

Возможные аналитические подходы после корпуса:
- ручная разметка и сводка частот тем/утверждений;
- детерминированные признаки по структуре текста/объектам/датам;
- поиск РКБ по нескольким именам, вариантам написания и географическим синонимам;
- ранжирование найденных доказательств по прямоте и надёжности;
- порог достаточности доказательств и воздержание;
- сочетание детерминированного отбора с семантической проверкой релевантности.

Это кандидаты для сравнения, а не указание внедрять все механизмы.

## 6. Модель данных корпуса

В текущем репозитории используется схема статусов:
- verified_post — оригинальный permalink и текст получены;
- candidate_only — найден лишь заголовок/сниппет или вторичный индекс;
- rkb_evidence_only — источник РКБ найден, но конкретный пост не сопоставлен.

Подробные поля и правило зачёта приведены в [corpus-schema.md](../research/corpus-schema.md).

## 7. Что остаётся незакрытым

- Полный перечень вариантов, описанных владельцем в ранних сообщениях, из доступной истории не восстановлен.
- Нельзя задним числом приписывать владельцу архитектуру API, схему таблиц, методы VK или конкретную стратегию авторизации, если это не было им явно заявлено.
- Способы пакетного подтверждения, автоматизации, оценки/ранжирования черновиков и интерфейса остаются предметом отдельного согласования.


## 8. Мониторинг VK через Kaggle и DevCoveer — актуальная корректировка 22.12.2026

Эта секция заменяет прежнюю передачу через финальный Kaggle output. Полный протокол и границы live-реализации: [shared state и incremental handoff](2026-12-22-shared-state-and-scheduled-handoff.md).

### Выбранный контур

- Единственная основная SQL-база — SQLite внутри private Kaggle Dataset. DevCoveer не разворачивает SQL runtime и не хранит постоянную копию базы.
- Kaggle Notebook после каждой успешно сохранённой страницы стены формирует компактную партию кандидатов и отправляет её в durable inbox уже работающего DevCoveer public MCP. Если kernel позже завершится с ошибкой, принятые batches остаются доступными.
- Inbox — небольшой delivery state: candidate records, receipts, claim/review results и dedupe identity. Он не содержит crawler history, полные стены, профили или основную SQLite.
- Scheduled ChatGPT task забирает посты через connected MCP tool rkb_comment_claim_batch(request_key, limit), а после анализа каждого сохраняет draft/abstain через rkb_comment_record_review(candidate_id, request_key, result). Список кандидатов в prompt вручную не вставляется; финальный Notebook output не является handoff.
- Следующий Kaggle run импортирует inbox events в основную SQLite. DevCoveer compacts detailed inbox payloads только после подтверждённого checkpoint sync; дедупликационные tombstones сохраняют запрет повторного использования owner_id + post_id.
- Техническая идентичность Kaggle — отдельный least-privilege machine token на ingest/sync, не DevCoveer owner OAuth и не user bearer. Использовать текущую локальную interservice policy; не добавлять публичный proxy/tunnel или новый сервис.
- Недельный Yandex backup — обычный SQLite-файл в private Object Storage, без отдельного клиентского шифрования файла. Шифруются credentials; данные защищаются приватным bucket/IAM.
- Основная SQLite также хранит фактическую переписку post → project comment → replies по UR-021. VibePublish comment-thread readback пока не проверен на реальном посте. Автоответ через РКБ — только будущая возможность, не часть MVP.
- Preview/debug не расходуют production cap, но target dedupe действует во всех режимах. Production cap — максимум 40 фактически опубликованных исторических комментариев/день по всему проекту и всем tasks/accounts.

### Что уже есть и чего нет

- В PR #1 находятся prototype/vk_monitor.py, tests/test_vk_monitor.py, notebooks/vk-monitor-prototype.ipynb и документация.
- В текущем test file 21 fixture test functions. Последний зафиксированный локальный прогон дал 20 passed до добавления последнего reservation test; повторный прогон нужен.
- Durable DevCoveer inbox endpoint/tools для потоковой передачи review ещё не реализованы; это отдельный future handoff, не текущий путь. При этом **Kaggle launch/control plane уже работает через DevCoveer RKB workspace**: официальный Kaggle SDK/CLI, protected inputs и стабильный private kernel zigomaro/rkb-vk-comments-monitor. Run v6, v8, v10 реально завершались в Kaggle; в v10 получены terminal status, receipt, audit, Preview, SQLite и log. Исторический Unauthenticated от ChatGPT Kaggle connector относился только к этому connector и не является блокером DevCoveer route.
- Старый preview-outbox.json оставлен только как диагностический output; он не является устойчивым транспортом и не должен описываться как рабочий scheduled handoff.

## 9. Discovery и портфель наблюдаемых источников

Подробная карта методов и ограничений: [VK discovery API map](../research/2026-12-22-vk-discovery-api.md).

Мониторинг не ограничивается пабликами: источник может быть сообществом или личной стеной. Owner ID VK кодирует тип: отрицательный для сообщества, положительный для профиля.

Подтверждённые read-only API-кандидаты:
- groups.getMembers — открытые списки участников сообщества;
- users.getFollowers — публично доступные подписчики личного профиля;
- friends.get — доступный список друзей личного профиля;
- wall.get — чтение открытой стены сообщества или профиля.

Каждый список получает независимый cursor. Общий реестр seen user IDs предотвращает повторный sampling; отдельный discovery_hits сохраняет все причины/пути, по которым профиль был найден. Для нового профиля берутся только несколько последних публичных постов; ChatGPT решает include/exclude. Закрытые списки/стены отмечаются blocked и не обходятся.

Исторический ранний бюджет (2 discovery pages / до 5 samples) заменён текущим экспериментом №1: до 4 discovery pages, до 28 wall/source slots и до 10 crawler source samples; VK request ceiling 60. Это ограничение/сплит ещё надо принять по live receipt с раздельными метриками monitoring и crawler; не считать постоянной квотой.

## 10. Тестовые этапы и текущий кодовый MVP-slice

Подробная методика: [docs/testing/2026-12-22-prototype-test-methodology.md](../testing/2026-12-22-prototype-test-methodology.md).

Код теперь находится непосредственно в PR #1, не в отдельном архиве:
- prototype/vk_monitor.py — read-only VK reader, source portfolio, cursors/discovery, post corpus, queue/claims, preview/effect ledger;
- tests/test_vk_monitor.py — 21 fixture test functions;
- notebooks/vk-monitor-prototype.ipynb — bounded Kaggle read-only notebook;
- kernel-metadata.template.json и config.template.json — templates без секретов;
- docs/operations/CHATGPT_SCHEDULED_TASK.md — Preview task prompt для connected DevCoveer inbox;
- docs/research/corpus-schema.md — исходные посты, RKB evidence, опубликованные комментарии и replies.

Состояние на 23.12.2026: unit tests и wiring tests выполняются в GitHub Actions; фактическое CI подтверждается run для точного HEAD. Live Kaggle run v10 через DevCoveer завершился COMPLETE, а monitor receipt — partial: 100 wall items, один post triage остановлен на provider_free_limit, VK rate limit не было. Это подтверждает работающий DevCoveer→Kaggle SDK/CLI route; ChatGPT Kaggle connector не используется. Durable inbox/per-candidate review write по-прежнему не реализованы. Ни одного комментария VK не опубликовано.

## 11. Прозрачные метрики и первый эксперимент баланса — 23.12.2026

UR-029 требует считать отдельно состояние roster, выборку этого запуска, результат чтения, post triage, crawler discovery/source triage и физические model requests.

Текущая базовая арифметика:
- permanent guide roster на v10: **110 сообществ + 99 личных профилей**;
- crawler totals — unique discovered IDs, отдельно по знаку owner_id; корневые discovery pages считаются отдельно;
- v7: 39 успешных post assessments до следующего provider_free_limit (retryAfterMs 3,771,000);
- v8: 19 post assessments + 3 crawler source decisions = 22 logical text decisions, без quota stop;
- v10: 0 assessments, потому что первая попытка попала в уже исчерпанный big-pickle limit; это не оценка ёмкости нового запуска.

Эксперимент №1: **28 мониторинговых wall/source slots + 10 crawler source samples**, один новый post на monitored source, 4 discovery pages, 60 VK requests. Полные 10 crawler samples требуют до 20 VK API calls (profile/group read + wall read), плюс до 28 wall reads и 4 discovery reads — ориентир 52 из 60. Логические решения и физические OpenCode model requests (с fallback и optional vision) должны учитываться отдельно.

Смысл первой итерации — не доказать квоту числом 38, а получить измерение в одном run и проверить, растут ли оба потока. **Текущий код выполняет monitor triage раньше crawler source-sample triage**: если monitor достигает quota stop, discovery pages ещё могут добавить IDs, но source sampling в этом запуске пропускается. Поэтому 28/10 пока означает caps, а не гарантированную долю модели для каждого потока. Если receipt v11 покажет, что crawler triage регулярно не доходит до исполнения, следующая итерация должна менять порядок или ввести простую fair-share подачу в существующем цикле, прежде чем менять числа. Следующие корректировки — только по реальным receipt: доля использованной квоты по каждой модели и task type, количество успешных post/source decisions, include/shortlist, backlog до/после и stop reason. Подробные определения метрик и control-plane находятся в [UR-029](../requirements/USER_REQUIREMENTS.md), [runbook](../operations/CHATGPT_SCHEDULED_TASK.md) и [RESTORE_CONTEXT](../../RESTORE_CONTEXT.md).


## 12. Live calibration v11: empirical throughput and metrics closure — 23.12.2026

Kaggle version #11 реально завершился через DevCoveer existing RKB launcher: kernel COMPLETE, monitor receipt complete. При cap 28 monitored sources + 10 crawler sample attempts выполнено 35 успешных OpenCode inference: 28 post decisions и 7 new-source decisions. Все 35 запросов ушли в opencode/big-pickle; quota rejection и triage errors — 0. Из предыдущей истории v7 известны 39 последовательных успешных post decisions до следующего вызова с provider.free-limit / HTTP429 / retryAfterMs 3,771,000. Это только наблюдённые точки: бесплатная квота не является доказанным фиксированным числом, а один run с 35 успешными запросами не доказывает safe upper bound.

Решение на следующую калибровку:
- Не повышать cap после одного удачного run. Сохранить 28 monitor / 10 crawler / 4 discovery pages ещё на нескольких сравнимых запусках.
- Фиксировать отдельно logical decisions и physical inference requests; model id, context/task и результат каждого вызова должны оставаться в receipt. Успешные обращения к одной модели не подтверждают доступность других.
- Key-bound GET /models в v11 завершился HTTPError, inventory status=unavailable, models_count=0. Fallback models не тестировались и не должны считаться доступными. Основная big-pickle модель отработала без quota rejection.
- Monitor-first execution order в v11 не вытеснил crawler: 28 post decisions +7 source decisions. Discovery добавил 69 ID (20 communities,49 profiles), 35 sample posts were read, source triage decisions were include=1, review=3, exclude=3, with 3 blocked profile samples. Если последующие receipts покажут квотное вытеснение crawler, менять fair-share/order минимально, а не создавать новый scheduler/service.
- Следующий run должен использовать v11 SQLite checkpoint, а не v10; точный checkpoint SHA и размер указаны в RESTORE_CONTEXT.md §9.9.

Readback v11 выявил фазовую семантику candidate queue: pending_after в конце triage вычисляется до отдельного Preview claim. После claim эти строки переходят в claimed, что объясняет различие между run receipt и финальным SQLite. Поэтому в обновлённом Notebook добавлены candidate_queue_pending_before, candidate_queue_claimed_in_run, candidate_queue_claim_status и candidate_queue_pending_after_claim; receipt и runs.metrics_json синхронизируются после claim.

UR-029 metric closure после v11 также разбивает crawler decisions/errors/posts by community/profile, отдельно фиксирует попытки/успешные/blocked discovery root pages, sample blocked/errors и stop_reason/stop_stage/retry_after_ms. Текущий код и Notebook прошли wiring source sync; live acceptance новой версии и CI на новом PR HEAD остаются отдельными проверками. Подробные run artifacts, метрики, hashes и список точных изменений — RESTORE_CONTEXT.md §§9.9–9.10.


## 13. Live calibration v12 and metric semantics correction — 23.12.2026

Kaggle version #12 completed via the same DevCoveer existing launcher and continued from the exact v11 SQLite checkpoint. It used the same comparison caps (28 monitored wall slots, 10 crawler sample slots, 4 discovery pages). Both streams progressed; stop reason was `completed`, stop stage `cycle_complete`, retry_after_ms null, VK rate limit false.

Measured v12:
- Monitor: 28 wall pages; 2,717 wall items fetched; 16 skipped; 28 new posts; prefilter 28 pass /0 reject; audit decisions: keep=3, maybe=8, literal exclude=17. Two candidates passed the high-confidence gate and were saved; one keep (post 9843) was rejected at the gate because its media remained unverified.
- Crawler: four discovery pages, 48 new IDs (23 communities /25 profiles); 10 sample attempts /9 completed; 45 sample posts. Source audit: community 3 exclude; profiles 5 exclude +1 review; no includes; one profile sample blocked. One community discovery root was blocked, while all three profile roots were scanned. Crawler pending rose 38→58 communities and 88→106 profiles.
- OpenCode physical usage: 38/38 inference_ok, 0 quota rejection, 0 errors. Text: 28 posts +9 new sources =37 `opencode/big-pickle` calls. Vision: one `opencode/mimo-v2.6-flash-free` call succeeded on post2398; this is a separate task class and not text fallback throughput. `/models` inventory remained unavailable (HTTPError; no model list). Nemotron was not used.
- Preview: two candidates, both verified in SQLite `posts` and `candidate_queue`; both queue rows have status claimed and exact v12 request key. SQLite is 651,264 bytes, SHA256 recorded in RESTORE_CONTEXT.md §9.11. The `runs.metrics_json` row equals the run receipt. No comments/posts were sent.
- Candidate queue two-phase lifecycle is explicit: pending before=0; two rows enqueued; pending after classification=2; claimed in run=2; pending after claim=0.

**Metric semantics found by v12 audit:** 28 post audit rows have decision counts 3 keep +8 maybe +17 exclude. The v12 legacy metric `opencode_excluded=18` also counted the one keep decision that failed the downstream high-confidence gate, so it was a shortlist rejection count rather than the literal model exclude count. This is not a classification mismatch in the audit; it is an ambiguous metric name/semantics. The follow-up PR code adds `opencode_decision_excluded`, `high_confidence_gate_passed` and `high_confidence_gate_rejected`; `opencode_excluded` keeps its legacy downstream meaning for compatibility.

The v12 Notebook also converted the numeric `reader.request_count` into boolean `vk_requests_made`, losing the exact API count in the receipt. Follow-up code/Notebook now emit numeric `vk_requests_count` plus boolean `vk_requests_made`. Regression tests cover both semantics. The v12 receipt itself has no recoverable numeric VK request count; do not infer it from pages or sample totals.

Empirical free-quota evidence now includes v11 35 successful Big Pickle text requests and v12 37 successful Big Pickle text requests, no quota rejection in either; historical v7 had 39 successful post decisions before the next request failed with 429/provider.free-limit (retryAfterMs 3,771,000). This still gives no guaranteed fixed quota. Keep 28+10 caps for at least one further comparable run; optional vision remains separate. Update only from actual receipts and backlog/quality evidence.


## 14. Live v13 quota boundary and crawler-first fair-share policy — 23.12.2026

Kaggle v13 ended with kernel `COMPLETE` / monitor receipt `partial`, stop reason `provider_free_limit`, stop stage `monitor_wall_triage`, retry_after_ms null. All 26 model calls were `opencode/big-pickle` post attempts: 25 successes, one provider quota rejection. The monitor assessed 25 posts: 4 keep /6 maybe /15 literal exclude, plus one triage_error. Four keep posts passed the gate and were saved to Preview. The gate-counter aggregator was incomplete; the follow-up code now initializes and aggregates all decision/gate counters at run level.

Crawler discovery ran after the monitor stop and added 64 IDs (17 communities/47 profiles) from four pages, but **zero of the ten source samples were attempted**. The pending queue was not empty; sample triage had simply not been reached. This demonstrates that monitor-first ordering starved the crawler source-analysis stream when the shared provider quota ran out.

The current PR changes only ordering inside the existing `run_preview_cycle`: (1) up to four crawler discovery pages; (2) up to ten crawler source-sample decisions; (3) up to 28 monitored-wall decisions. Both streams still share one dynamic provider pool, so this is not a hard reservation. If the quota ends during crawler sample triage, the discovered IDs remain stored and monitor triage is skipped; if it ends in monitor triage, crawler has already had its configured opportunity. No new scheduler/service/queue is introduced. Caps remain 28/10/4.

The v13 numeric VK counter passed live: 30 VK requests, rate limit false. SQLite and run receipt were reconciled exactly; preview had four candidates, all present in posts/candidate_queue and claimed under the current run. See RESTORE_CONTEXT.md §9.13. The next live run v14 will test the new crawler-first order starting from the exact v13 SQLite checkpoint.


## 15. Live v14: crawler-first order accepted; shared OpenCode free pool still exhausted — 23.12.2026

Kaggle v14 used the current PR Notebook/module and continued from exact v13 SQLite. Kernel COMPLETE, monitor receipt PARTIAL. The fixed phase order was executed:
1. crawler discovery: all 4 pages scanned, 70 new IDs (22 communities/48 profiles);
2. crawler sample: one community sample completed, 5 public wall posts fetched;
3. OpenCode source triage: the first Big Pickle request for source -211726961 returned provider_free_limit; source remains state=new and retryable;
4. monitored wall phase was correctly skipped after the crawler-stage quota stop.

The source-level retry failure is not misclassified as exclude/review. Receipt shows source_sample_attempts=1, source_samples=1, source_triage_attempted=1, source_triage_assessed=0, source_triage_errors=1. Monitor: selected 14 communities/14 profiles, scanned 0, wall pages=0, post attempts=0. The source-stage stop is explicit: stop_reason=provider_free_limit, stop_stage=crawler_source_sampling, retry_after_ms=null, model_stop_reason=provider_free_limit.

This is the intended priority result, but not a successful inference-capacity test: v14 had exactly one Big Pickle physical attempt, 0 successes and 1 quota rejection. It followed v13 (~28 minutes later), whose first provider stop occurred after 25 successful Big Pickle post calls. The quota was therefore still unavailable at the next run or had been consumed by other usage; no reset time was returned. Do not treat 25 calls as a fixed per-run quota, do not infer a 24h reset, and do not send repeated quota probes. Keep the 28 monitor /10 crawler /4 discovery caps; do not launch another immediate run while the model returns provider_free_limit.

Metric contract live accepted in v14:
- opencode_decision_excluded and high_confidence_gate_passed/rejected are present as numeric counters in the final run receipt (all zero because the monitor wall phase did not run);
- vk_requests_count=6 is numeric, vk_requests_made=true is boolean;
- receipt metrics exactly match SQLite runs.metrics_json;
- candidate queue pending_after_claim=20 is explained by one older 20-candidate claim whose lease expired at 21:30:52Z. The v14 claim phase released those older rows to pending; 20 were not created by this run.
- Preview candidate_count=0 and no VK comments/posts were sent. The four v13 claimed candidates remain in SQLite.

V14 SQLite checkpoint: 819,200 bytes, SHA256 5dcf608ebb7cfa1d1a3207877d8dff731d31ff54ccb6d67035396a1dcce8e626. This is the latest saved state. Do not revert to v13 or older; however, defer the next live run until there is evidence that provider capacity is available. Full receipts and database reconciliation: RESTORE_CONTEXT.md §9.15.


## Двухэтапная историческая опора через РКБ

Первый OpenCode triage формирует не более двух адресных `rkb_queries`; отдельный запрос к модели для планирования не нужен. При наличии результата локального hybrid search OpenCode получает до шести source-bound passages (до 1200 символов каждый) и классифицирует прямую связь с сюжетом, силу опоры и комментируемость. Ответ валидируется по точным passage ID: модель не может сослаться на passage, которого не было в выдаче.

Gate сохраняет строгий прежний `keep` при недоступности reader, но разрешает подходящему `maybe` пройти только при `supported`, сильном RKB-якоре и высокой комментируемости. `partial`, `not_found_in_checked_queries` и `not_searchable` отклоняются. Неуспешный поиск никогда не превращается в «источников нет».

**Граница текущего состояния:** orchestration, bounded result contract, gate и тесты подготовлены; `RKB_LOCAL_SEARCH` пока не подключён к уже работающему локальному PG/BGE runtime. Поэтому новый этап пока не является live-фильтром. До привязки и проверки reader он возвращает `unavailable`; никакой новый Kaggle run этой правкой не выполнялся.


## Синхронный monitor и асинхронный RKB fused_search — 24.12.2026

Наблюдаемый стык: `run_preview_cycle()/collect_wall()` синхронны, а штатный RKB `kaggle_search.fused_search` асинхронен и должен выполнять PG-pool lease и BGE encode на одном event loop. Передача напрямую возвращает coroutine вместо SearchResult и фильтр никогда не срабатывает. В `prototype/rkb_screening.py` добавлен компактный in-process `AsyncSearchBridge`: один постоянный loop/thread, сериализованные вызовы, bounded timeout, отмена и fail-closed после внешнего timeout. Notebook binder создаёт PG/model runtime внутри того же loop и закрывает там же. Никакой новый сервис, очередь или async-переделка всего monitor не добавляется.

Точный PG Dataset pin пока не получен; reader остаётся unbound. Bridge contract/unit tests доказывают только async execution/lifecycle, не live PG/BGE integration. Раздел требований владельца не меняется.


## 16. RKB PG input pin identified; local reader binding remains pending — 24.12.2026

The old uncertainty about the PG Dataset slug/version is resolved by a read-only check through the RKB publisher's own dedicated Kaggle identity: zigomaro/rkb-pg-checkpoints@1164, base_sequence=62462, database generation rkb-v4-587309a3-a972-4084-89c3-f0f7ef54fe50, schema 49, PG 17.11, pgvector 0.8.4. Manifest and source-control bytes were verified by the publisher; the 8.29 GB archive itself was not downloaded.

The RKB current/successor controller targets v458/v459 had already frozen Dataset v1163, so those targets were not changed. The new reader must pin v1164 independently to the exact rkb-comment consumer notebook version/run using the existing Stage0 version-qualified Dataset mechanism; a floating slug is not acceptable. The tested async bridge remains unbound until the actual run attestation, native PG restore, pinned BGE runtime, gold-set comparison and RSS/disk/latency acceptance pass. See [RKB_LOCAL_DATASET_PIN_20261224.md](RKB_LOCAL_DATASET_PIN_20261224.md) for hashes and the exact implementation boundary.


## 17. Social suitability as a separate pre-search triage axis — 24.12.2026

The first OpenCode pass now emits a validated \`social_fit\` / \`social_fit_reason\` independently from historical anchor and commentability. Explicitly intrusive personal-help/emergency/condolence contexts are stopped before optional vision review and RKB search, saving model/search work and keeping the candidate funnel socially appropriate. \`sensitive\` is not auto-rejected; it remains a final ChatGPT decision. Heritage-restoration appeals are not automatically intrusive when the historical context is directly tied to the appeal. No publisher or VK writer is added.
