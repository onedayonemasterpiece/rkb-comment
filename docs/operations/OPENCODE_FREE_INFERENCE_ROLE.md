# Временная роль: OpenCode Free Inference Utilization Owner

**Статус:** активная временная роль результата внутри существующей цели `rkb-comments`. Это не новая команда, агент, scheduler, очередь или сервис. Роль ротируется между окнами Task Launcher и действует до выполнения критериев завершения ниже.

**Результат роли:** максимально использовать весь реально доступный в текущем Kaggle/OpenCode runtime бесплатный inference для полезной обработки постов и источников, а также для локального RKB PostgreSQL-пути: подготовки/уточнения запросов, вызова PG tools и понимания/классификации найденных passages. Увеличивать полезную пропускную способность без платных моделей, выдуманных квот, искусственного ограничения числа моделей/постов/запросов и без ухудшения качества shortlist.

## 1. Границы ответственности

Роль — **владелец сквозного результата**, а не только аналитик доступности или автор правок. Её держатель отвечает за:
1. Инвентаризацию всех бесплатных кандидатов OpenCode и доказательство того, какие модели/варианты доступны именно существующему Kaggle runtime и для каких типов задач.
2. Устранение искусственных ограничений в discovery и model pool; справедливое распределение реальной доступной бесплатной пропускной способности.
3. Подключение соответствующих моделей к реальным задачам: monitor wall-post triage, crawler/source triage, разрешённая vision review, локальный RKB PG query/refinement, OpenCode tool invocation и интерпретация результатов.
4. Измерение успешного полезного inference, квот, latency/ошибок, незавершённых задач и влияния на очереди; отделение model availability от качества рассуждения.
5. Реализацию/координацию, тесты, live Kaggle acceptance, воспроизводимые receipts и эксплуатационную процедуру. Делегирование кода не снимает с держателя ответственность за результат целиком.

**Не смешивать роли:** global coordination driver отвечает за следующий общий шаг; постоянный PG→OpenCode steward — за snapshot/manifest/coverage, локальный PG read-only path и реальный OpenCode→CLI→SQL→passages результат (без per-user RKB OAuth/ReadAuthority для изолированного consumer); временный Free Inference Owner — за максимальное полезное использование бесплатного OpenCode inference во всех задачах, включая задачи PG. Один исполнитель может временно совмещать роли, но обязанности, heartbeats и handoffs учитываются отдельно. PG authority/restore boundary не обходить.

## 2. Подтверждённая исходная точка

Исторический baseline v29 (25.12.2026; retained for longitudinal comparison, not the current runtime baseline):
- Физический ledger: **53 attempts = 44 `inference_ok` + 8 `provider_free_limit` + 1 `invalid_json` (vision)**. Raw и grouped model×task×status ledger сходились.
- Text pool size **8**: primary `opencode/big-pickle` плюс семь fallback IDs. Все восемь использованы; все восемь были помечены exhausted к концу этого run. Следующий rotation index — 5.
- Логические решения: monitor **27 attempted / 26 assessed / 1 error**; crawler/source **18 / 18 / 0**. Run завершился partial по `provider_free_limit` на post 34667.
- Kaggle-local RKB funnel: **14 planned query strings / 0 actual local search calls**. PG/OpenCode tool path тогда ещё не был подключён; 14 нельзя считать выполненными запросами.
- Текущий executable Notebook blob `4c69ab07bfb22883e31ec7257807f3d79a98e264` имеет два разных пути. Для text он инициализирует primary + семь исторически smoke-tested fallback IDs; если `/inference/v1/models` успешно читается, `_opencode_catalog_models()` формирует все OpenCode chat candidates с явной нулевой text input/output ценой, без явно ненулевых text/cache/variant цен, валидной структурой variants и text input/output modalities. `_opencode_text_model_pool()` включает все такие записи без числового потолка; при ошибке каталога сохраняется восьми-ID fallback. Поэтому прежнее утверждение о фильтрации каталога через `verified_ids` и последующей перезаписи статическим allowlist неверно. При этом catalogue candidate не равен runtime-verified, tool/vision-capable или quality-qualified модели: v30 получил HTTP 403 и оставил fallback; успешный post-fix catalogue refresh в реальном run ещё не подтверждён.
- Vision остаётся отдельным неподтверждённым ограничением: конфигурационные IDs либо два фиксированных default IDs дедуплицируются и обрезаются `[:2]`; вызовы с изображением передают явную модель и обходят обычный text round-robin/failover. Dynamic cost/runtime/capability-qualified vision pool и fair vision routing ещё не доказаны. Не смешивать text и vision статусы или объявлять роль принятой.

Подробные исторические smoke/model statuses и run receipts остаются в [OPENCODE_FREE_MODEL_INVENTORY.md](OPENCODE_FREE_MODEL_INVENTORY.md) и Worklog; не считать датированный список вечным. По каждой новой модели отдельно различать:
- catalogued/free candidate;
- runtime-accessible и реально ответившая в текущем clean signed-out Kaggle runtime;
- capability-verified для конкретной задачи (text, JSON/schema, vision, tool/MCP calls, context/variants);
- quality-qualified для исторического triage по одинаковой размеченной выборке.


## Текущая подтверждённая Main runtime-точка — v36 (27.12.2026)

- Main kernel `zigomaro/rkb-vk-comments-monitor` / ID `154177798`, version36; outer run `rkb-vk-comments-monitor-261227v36aaaf76d`; inner run `rkb-vk-monitor-20261227T113818Z`. Executable Notebook blob `90c8456fc776ce43b9c60b6b4ccbc6eb11ce93ad`, source commit `79f4010ca709f190078fbb9fc2dd221c2682c672`. Provider COMPLETE, inner PARTIAL / `completed_with_errors`.
- Последний принятый checkpoint: SQLite 2,936,832 B / SHA256 `2025075c7920a3027338a08b0d78cbf3becd3219bd32bd64cf3dd134360957bd`; existing state Dataset v12 READY/readback-exact. v36 не повторять, v12 не публиковать повторно.
- Raw FIOO ledger v36: **48 physical attempts =39 `inference_ok` +9 `provider_free_limit`**. Exact inventory SHA256 `c0ea60dc1a6eb92437bfdaa319581e21c9fe0176851bdb5179d01ec92fbe2b48` contains nine `zero_text_cost=true` / `free_text_candidate=true` IDs; all nine exhausted only within v36. Это не доказывает постоянное/provider-wide исчерпание.
- Точные candidate IDs: `opencode/big-pickle`, `opencode/mimo-v2.6-flash-free`, `opencode/deepseek-v4.1-flash-free`, `opencode/iceman-free`, `opencode/nemotron-3.5-super-vl-free`, `opencode/nemotron-3.5-lightning-free`, `opencode/hy4-flash-free`, `opencode/muse-ember-1.1-free`, `opencode/flint-v1.1-free`.
- v36 planned 27 local RKB queries, but actual local `rkb_search`=0, SQL=0, passages/source IDs=0: audit reason `unavailable/local_rkb_reader_not_bound`. Это PG Stage-C integration gap, owned by PG Steward, а не доказательство недоступности Main text/source inference.
- В точном Main Notebook `OPENCODE_EXHAUSTED_MODELS=set()` и rotation index 0 инициализируются при запуске нового process, не восстанавливаются из SQLite/Dataset. Следующая новая Notebook execution заново проверяет существующий pool; отдельная десятая модель не является prerequisite.
- Отдельный DevCoveer host catalogue (96 rows /9 free=true, `verifiedAt=null`) не является clean signed-out Kaggle runtime receipt. Big Pickle host success `2026-12-27T10:59:22.763Z` тоже не является Kaggle inference attempt.

v29 выше остаётся исторической baseline для сравнения, а не текущим run state. Для текущей эксплуатации использовать exact version-qualified v36 run/ledger и более новые receipts.
## 3. Обязательные технические принципы

- **Максимальный pool без hard-coded ceiling.** Ни `8`, ни другое фиксированное число не является пределом числа моделей. Обнаруживать все кандидаты, которые можно безопасно подтвердить для текущего workspace/runtime; учитывать все действительно доступные free IDs и варианты. Модель из каталога — только кандидат, не доказательство доступности.
- **Только бесплатный inference.** Проверять тарифные поля/variant/модельные ограничения по доступным актуальным данным. Когда cost metadata доступна, для zero-cost маршрута удостоверяться, что запрос не создаёт плату за вход/выход/вариант/мультипликатор. Не включать paid модели даже ради fallback. Документация: [OpenCode model list API](https://opencode.ai/docs/console/api/models/) и [Free models](https://opencode.ai/docs/models/).
- **Не менять credential boundary для внешней model inference.** Эти требования относятся к provider/model API вызовам, а не к локальному PG SQL consumer. Использовать существующий clean signed-out Kaggle HOME и штатный OpenCode CLI; не копировать host `auth.json`, не передавать `OPENCODE_API_KEY`, не просить менять ACL/permissions, не помещать секреты в Notebook. HTTP 403 у информационного каталога не доказывает невозможность CLI inference. Не строить платный или credential-dependent обход.
- **Capability-aware dispatch.** Разделять pool по подтверждённым возможностям задачи: text/source, structured JSON, multimodal/vision, tool calling для локального PG и достаточное context window. Нельзя отправлять tool-required RKB задачу модели, чья tool-call capability не подтверждена. Не считать просто успешный текстовый smoke доказательством tool/vision support.
- **Fair scheduling.** Для каждой task-compatible группы использовать round-robin или измеренно лучший справедливый диспетчер по всем runtime-verified бесплатным моделям. Не оставлять модель без трафика только потому, что она не стоит первой в статическом fallback list. Собирать latency/success/quota per model×task, не объявлять независимость квот до наблюдений.
- **Quota handling.** На явном `provider_free_limit` сохранить физический отказ, пометить только эту модель exhausted на текущий run и продолжить с другой пригодной моделью. Уважать `retry_after_ms`; не повторять тот же model/context после quota, не делать слепых probes на timeout/no-route/unknown. Новая реальная run-сессия заново проверяет доступность — прошлый quota state не вечный.
- **Польза, не сжигание вызовов.** Цель — максимум полезных завершённых решений и обработанных постов/источников/PG evidence tasks, а не искусственное увеличение request counter. Один обычный call на логическое решение — baseline; дополнительный multi-model adjudication включать точечно для ambiguity/contradiction/quality risk, не дублировать каждый пост всеми моделями без доказанной пользы.
- **Качество не ослаблять.** UR-025, social-fit, evidence requirements, schema validation и abstention остаются неизменными. Никакая новая модель не получает автоматический допуск к качественному shortlist только по факту наличия в каталоге или успешного smoke; применять одинаковую calibration/gold-set/UR-027 проверку. При исчерпании всех подходящих free моделей не маркировать незавершённый пост как exclude/scanned: завершать run partial и сохранять очередь/cursor/checkpoint для продолжения.
- **PG synergy.** Владелец inference совместно с PG steward обеспечивает, чтобы query planning, tool calls и интерпретация PG passages потребляли тот же максимально полный бесплатный pool. Actual OpenCode tool invocations и actual PG executions/passages учитываются раздельно. `queries_planned` не является фактическим запросом. Внешний ChatGPT MCP не засчитывается как локальное PG использование.


## 3a. Правильная runtime-проверка после run-local quota exhaustion

Запрет на standalone smoke/quota probes означает **не сжигать inference calls отдельными пробами без полезной workload**. Он не означает ожидание новой модели или запрет на следующий нормальный Main monitor/crawler run. Это различие обязательно:

- `provider_free_limit` помечает exhausted только соответствующую модель **в текущей Notebook execution**. После этого продолжать на других eligible free candidates; уважать `retry_after_ms`, не повторять тот же model/context в том же run.
- Следующая новая guard-valid Main Notebook execution — это правильный workload-level тест текущей zero-cost capacity: она заново начинает с пустого run-local exhausted set и использует существующий динамический strict zero-cost pool. Не ждать «десятую модель», host-catalogue `verifiedAt`, quota-reset report или отдельный inference receipt до такого запуска.
- Если inventory endpoint недоступен/HTTP 403, использовать существующий clean signed-out historical fallback, а не credentials/host auth. Успешный catalogue refresh может расширить pool без hard-coded ceiling; не трактовать отсутствие refresh как отказ CLI inference.
- FIOO **не владеет Main kernel dispatch**: Main Notebook собирает, проверяет и запускает Global Driver. FIOO готовит cost/capability критерии, source/test review и после запуска принимает raw model×task×variant ledger, logical task totals, quota/errors, backlog resume и actual usefulness. Не объявлять Main BLOCKED/NOT RUN-READY только потому, что новая модель не найдена или старый run исчерпал свой in-memory pool.
- Если Main не может быть безопасно запущен, Global Driver должен назвать отдельный точный source/checkpoint/workspace/quality/provider guard и конкретное действие его снятия. FIOO сохраняет runtime UNKNOWN до нового workload receipt, но это UNKNOWN **не является самостоятельным launch gate**.

Избегать обеих ошибок: не отправлять бессмысленные quota probes и не оставлять продукт без новой runtime-проверки, ссылаясь на запрет таких probes.
## 4. Обязательная ротация и защита от сиротства

Роль существует в той же lane `comments` постоянной цели `rkb-comments`; активный Launcher interval — **10 минут**. Старый 12-минутный / 15-start pilot является только историей и не задаёт текущий график. Её держатель не совпадает обязательно с Global Driver или PG Steward.

Slack-маркеры в едином каноническом треде:
- `[FREE-INFERENCE ROLE CLAIM]` — взять полный ownership;
- `[FREE-INFERENCE ROLE HEARTBEAT]` — фактический progress/evidence, текущий шаг и next action;
- `[FREE-INFERENCE ROLE REVIEW]` — независимый evidence-backed review;
- `[FREE-INFERENCE ROLE HANDOFF]` — передать следующему конкретному окну;
- `[FREE-INFERENCE ROLE TAKEOVER]` — обязательное принятие сиротской роли;
- `[FREE-INFERENCE ROLE RESULT]` — acceptance или точная причина незавершённости.

После обязательного полного Slack read каждое окно проверяет Free Inference Owner независимо от global driver и PG steward:
- Нет holder, heartbeat старше 5 минут или handoff без successor — следующее окно **ОБЯЗАНО** сразу взять роль, даже если global driver и PG steward живы.
- Активный holder пишет evidence-bearing heartbeat не реже раза в 5 минут. Пустой heartbeat не продлевает ownership.
- **Гарантированная ротация:** в каждом скользящем блоке из трёх последовательных Launcher window starts (30 минут при активном интервале 10 минут) должен быть хотя бы один явный Free Inference claim/takeover и substantive evidence-backed progress/review. Если два старта подряд прошли без такого выбора, третье входящее окно обязано взять роль как primary focus. Один holder не остаётся единственным steward дольше трёх последовательных window starts: к следующему трёхоконному интервалу он передаёт роль другому доступному исполнителю или следующий window делает takeover.
- При одновременных claims первый ещё live claim владеет следующим overlapping write; остальные переходят к независимому review/непересекающейся работе. Один writer на конкретный shared file/code area.
- Роль фиксируется только в существующих Slack, AGENTS, current Handoff, Worklog и этой role spec. Не создавать role registry, таблицу назначений, lease, очередь, бота, scheduler, таймер или сервис.

## 5. Метрики роли

Каждый реальный run/калибровочный checkpoint показывает, с нулями и explicit unknowns:
- catalogued free candidates; runtime-smoke passed/failed/unknown; число моделей в общем и task-specific pool; capability coverage и список причин исключения;
- физические inference attempts/successes/quota/rate-limit/timeouts/invalid-json/other failures по точному model ID × variant × task; `retry_after_ms`; latency и token usage — только если реально доступны из provider/CLI;
- active models / eligible runtime-verified models; модели с успешным вызовом / eligible models; успешные free calls и завершённые logical decisions; posts assessed, source samples assessed, high-confidence candidates;
- OpenCode RKB tool invocations, actual PG executions, successful searches, passages/source IDs returned, incomplete/errors и evidence interpretation tasks — отдельно от planned query strings и внешних MCP calls;
- backlog/cursor до и после run, posts not assessed due to model quota и продолжение из exact checkpoint;
- точный CLI/runtime version, source/Notebook blob pins, модельный inventory receipt, raw usage ledger и derived rollup; totals обязаны сходиться.

Базовая метрика — **полезные завершённые inference tasks / successful zero-cost calls** и throughput по task types. Не оптимизировать число попыток за счёт повторных квотных ошибок, лишних повторов или ухудшения качества. Не утверждать, что весь provider free capacity исчерпан, если нет доказательства всех eligible models/tasks.

## 6. Критерии завершения временной роли

Роль остаётся активной до всех пунктов:
1. Все обнаруживаемые текущие free candidates классифицированы: runtime-verified, no-route/unavailable, quota-limited, task-incompatible, quality-unqualified либо unknown с конкретным следующим тестом; новые free модели не пропускаются из-за статического allowlist.
2. Dynamic task-compatible pools не ограничены числом 8 и включают все реальные verified zero-cost модели; каждый доступный совместимый model получает fair traffic, когда существует соответствующая незавершённая работа.
3. OpenCode model tool path для local PG использует free model pool и реально выполняет discovery/tool invocation → PG query → passages → model interpretation; все IDs/receipts записаны. Без live PG integration этот пункт NOT READY.
4. Не менее пяти сопоставимых полных реальных runs с reconciled raw/grouped ledgers; нет unexplained model/task pool gaps, где совместимая бесплатная модель простаивала при наличии подходящей очереди. Сравнить throughput с v29 baseline (44 successes/53 attempts) и показывать различия task mix/квот; не обещать фиксированный рост, если provider capacity объективно ограничена.
5. Два последовательных post-tuning audited runs сохраняют текущие UR-025/quality requirements и не содержат unresolved false positives/false negatives; per-task tool/vision capability подтверждена соответствующими tests.
6. Quota exhaustion не теряет посты, source samples или RKB search tail: всё незавершённое сохраняется для resume; нет искусственного потолка на число моделей, постов или запросов.

После доказанной приёмки временная роль закрывается через `[FREE-INFERENCE ROLE RESULT]`; принятый model scheduler/inventory остаётся частью обычной эксплуатации, а текущая driver/team responsibility возвращается к гибкому выбору наиболее важного bottleneck. Роль не закрывать по факту написания дизайна, правки документа или успешного smoke test.

## 7. Запреты

No paid inference, no new credentials/ACL, no new OpenCode account, no secrets in Notebook/artifacts, no model claims without runtime receipts, no per-run request cap disguised as a total cap, no false exclusion/scan mark on quota stop, no UR-025/social-fit relaxation, no Web Search/Web Fetch, no VK writes, no RKB corpus writes, no duplicate Kaggle launch, no PR merge/deploy.