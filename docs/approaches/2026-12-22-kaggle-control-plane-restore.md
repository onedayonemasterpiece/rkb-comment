# Восстановление архитектуры Kaggle-мониторинга — контроль, секреты и handoff

**Дата проверки:** 22 декабря 2026  
**Статус:** актуальное дополнение к архитектуре. Оно имеет приоритет над противоречащими формулировками в раннем документе `2026-12-22-kaggle-monitoring.md` и в разделе 10 старой версии `RESTORE_CONTEXT.md`. Требования владельца не меняются.

**Новое уточнение от владельца 22.12.2026:** разделы о checkpoint, outbox/handoff и общей БД ниже superseded документом [«Единое состояние проекта и handoff в scheduled ChatGPT task`](2026-12-22-shared-state-and-scheduled-handoff.md). Именно он является текущим источником для полной общей state-модели, Kaggle Dataset versioning/backup и механики выдачи кандидатов запланированной задаче.

## 1. Актуальная точка состояния

Этот документ сохраняет историю раннего решения по DevCoveer-controlled Kaggle run и передаче runtime secrets. Он **не является текущим нормативным описанием checkpoint/outbox/handoff**: для них использовать [новую модель единого состояния и incremental inbox](2026-12-22-shared-state-and-scheduled-handoff.md).

Состояние репозитория после продолжения работ 22.12.2026:
- PR #1 остаётся открытым, не merged. В branch находятся prototype/vk_monitor.py, tests/test_vk_monitor.py, notebooks/vk-monitor-prototype.ipynb, templates и актуальные проектные docs.
- Suite содержит 21 fixture test functions; последний записанный локальный прогон дал 20 passed до добавления последнего reservation test. Полный повторный прогон после этого изменения ещё нужен.
- DevCoveer incremental inbox и MCP tools rkb_comment_claim_batch / rkb_comment_record_review пока не реализованы/не установлены.
- Kaggle connector в последней проверке ответил Unauthenticated; private notebook не создан и не запускался. Live VK post read и candidate delivery не подтверждены.
- Yandex backup по актуальному решению — обычный SQLite-файл в private Object Storage без отдельного клиентского шифрования файла. Старое упоминание зашифрованного backup ниже считать superseded.
- UR-021 требует сохранять исходный пост, точный опубликованный комментарий и полученные replies. Схема — в corpus-schema.md. Автоответ по РКБ пока только план, не реализовывать.

Всё, что ниже описывает старую финальную передачу Kaggle output, прежнюю оценку отсутствия кода или зашифрованный backup, является историческим снимком и не должно использоваться для запуска текущего MVP.

## 2. Управление запусками: DevCoveer, не Kaggle schedule

**Решение владельца:** запуск и расписание контролирует DevCoveer; notebook не должен самостоятельно планировать следующий запуск через Kaggle schedule.

Подтверждённая возможность на текущем хосте:
- В существующем `agent-crew` используется `agent-crew.timer` с минутным tick. Tick проверяет, кому пора выполнять проход; сама модель между проходами не работает.
- В разработке/отладке не настраивается `interval_min` и не включается повторяющееся расписание: выполняются только назначенные одноразовые прогоны.
- Команда `codex-wake arm --after ...` пробуждает нативную Codex-сессию, но сама по себе не запускает Kaggle notebook и пока не подключена к RKB-comment.
- Для production после успешной отладки можно настроить существующий Agent-Crew на интервал около 720 минут. Это период от предыдущего прохода, не гарантия двух точных часов запуска.

Сейчас у RKB-comment нет работающего агента и одноразового DevCoveer→Kaggle launcher. До первого live-run нужно подключить одну безопасную host-side операцию, которая в назначенное время вызывает Kaggle API, сохраняет run receipt и проверяет результат/checkpoint. Kaggle API keys остаются в защищённом `/home/dev/.env`; notebook их не получает. Не добавлять новый systemd service, timer, cron, очередь или supervisor.

Источники: `agent-crew/README.md` (описание `bin/tick`, `agent-crew.timer`, `interval_min` и OpenCode executor); журнал действующего `agent-crew.service` подтверждает регулярные tick-проходы на хосте.

## 3. Секреты: повторить EventsBot encrypted split datasets

Для запуска kernel через Kaggle API **не полагаться на Kaggle Secrets UI**. Проверенный в EventsBot production-паттерн:

1. На DevCoveer собрать минимальный runtime secret payload.
2. Зашифровать весь payload Fernet.
3. Подготовить два приватных Kaggle Dataset:
   - cipher dataset: `secrets.enc` и при необходимости только несекретный `config.json`;
   - key dataset: только `fernet.key`.
4. Подключить оба приватных Dataset к приватному kernel через `dataset_sources`.
5. В notebook расшифровать payload в памяти; не печатать secret/config, не писать plaintext в output и не делать kernel/datasets публичными.

Прямые референсы в EventsBot:
- `events-bot-new/docs/operations/kaggle-secrets.md` — нормативное описание ограничения и encrypted split datasets;
- `source_parsing/telegram/service.py::_prepare_kaggle_datasets` — создание cipher/key datasets, readiness checks и version update;
- `audio_transcription/kaggle_backend.py` — тот же принцип для audio jobs;
- `source_parsing/telegram/split_secrets.py` — Fernet encrypt/decrypt.

Разделение ролей:
- Kaggle API credential, которым DevCoveer создаёт datasets, обновляет их версии и запускает kernel, остаётся только на DevCoveer в защищённой конфигурации. Не передавать долгоживущий Kaggle API key в notebook.
- Runtime payload содержит только то, что действительно нужно notebook: VK service-token для чтения; OpenCode provider key — только если triage выполняется внутри Kaggle. Значения не записывать в репозиторий, логи, notebook metadata или открытые артефакты.
- Не использовать Kaggle Secrets как основной канал API-запусков. Наличие и точные имена host-side credential проверить при приёмке, не раскрывая значения.

Схема двух Dataset сама по себе не доказывает правильность обновления checkpoint. Эту часть нужно отдельно проверить на последовательных реальных запусках.

## 4. Checkpoint, курсоры и восстановление

Остаётся выбранным один notebook и SQLite, без PostgreSQL/WSS/нового сервера.

Обязательные свойства:
- отдельный watermark/cursor на каждый выбранный источник: сообщество или личный профиль. VK owner_id отрицательный для сообщества и положительный для профиля;
- стабильный ключ публикации `owner_id + post_id`;
- оригинальный пост сохраняется до продвижения курсора;
- повторное чтение с ограниченным overlap безопасно дедуплицируется;
- сбой фильтра или модели оставляет кандидата в повторно обрабатываемом состоянии и не теряет сохранённый оригинал;
- у каждого запуска есть стабильный `run_id`, manifest, число прочитанных/сохранённых/отфильтрованных записей и receipt checkpoint.

Нельзя считать `/kaggle/working` долговременным состоянием между kernels. Контрольная точка должна жить в private versioned Dataset. Предпочтительный для проверки путь: notebook создаёт законченный output/SQLite artifact, DevCoveer забирает output через Kaggle API, проверяет manifest и публикует следующую версию private checkpoint Dataset. Следующий kernel подключает конкретный сохранённый checkpoint. Это **планируемый data flow**, а не уже доказанная реализация: первая приёмка должна проверить download output → upload next private dataset version → read-back exact version. Не давать notebook Kaggle API key только ради того, чтобы он сам обновлял Dataset.

Запуск считается успешным не по факту выхода kernel в COMPLETE, а по read-back доказательствам: версия checkpoint, курсоры, записи оригиналов, candidate IDs и повторный запуск без потерь/дубликатов.

## 5. Outbox и передача в ChatGPT

Внутренний checkpoint хранит исходные snapshots, метрики, результаты фильтров, историю попыток и статусы. Но **пакет для ChatGPT должен быть компактным**: стабильный `candidate_id` + точный VK permalink; при необходимости — минимум метрик/почему кандидат попал в shortlist. Не дублировать в prompt полный текст поста, если VibePublish может прочитать именно этот пост по permalink.

План обработки:
- одна ChatGPT-задача получает непересекающуюся партию кандидатов;
- по permalink читает оригинальную публикацию через VibePublish;
- проверяет утверждения и источники через РКБ;
- оценивает качество и готовит индивидуальный draft или abstain с обоснованием;
- на этапе preview показывает комментарий текстом в ответе ChatGPT и не пишет в VK;
- на этапе debug/production writer вызывается только через VibePublish, никогда из Kaggle notebook.

В debug можно выполнить реальные публикации на новых, ранее не использованных постах без production cap, но не повторять тот же post после preview/публикации. Unknown effect сначала reconcile. Удаление — только по отдельному решению владельца для конкретного comment ID.

В production публикация полностью автоматическая: никакого согласования каждого комментария. Preview/отладочный контроль — стадия разработки, а не постоянная approval-пауза.

**Handoff пока не решён live-проверкой.** Попытка чтения private Kaggle datasets через доступный в этой сессии Kaggle connector не вернула подтверждённого доступа к private outbox (ответ на запрос `MyPrivate` был пустым). Наличие инструмента в списке не доказывает, что scheduled ChatGPT task сможет читать Dataset.

Порядок выбора транспорта:
1. Проверить, может ли scheduled ChatGPT task читать компактный outbox через уже подключённый private GitHub/Kaggle connector без ручной пересылки текста.
2. Если connector не подходит, только тогда добавить самый узкий read-only handoff с двумя операциями: `list_pending_candidates` и `get_candidate`. Не добавлять методы публикации в этот интерфейс и не помещать очередь в ядро РКБ.
3. До появления этой проверки не утверждать, что ChatGPT task уже может получить список кандидатов.

VibePublish exact-permalink reader — отдельная зависимость. [PR #248](https://github.com/onedayonemasterpiece/vibepublish/pull/248) открыт, не смержен и не установлен в production. После исправления двух устаревших regression fixtures ветка обновлена коммитом `c94ea40e8db471ba460a4f3c2f783a12910d5061`. Узкий локальный набор `test_vk_public_permalink_does_not_create_foreign_group_binding` + весь `test_vk_public_read_comments.py` прошёл: 9 passed. Production credential test проходит `py_compile`; локально запустить его полностью не удалось из-за отсутствующего `telethon`. Полный runtime набор в текущем host environment также упёрся в 15 ошибок `SVG renderer failed` / `carousel_svg_invalid` при 32 passing — это отдельный resvg/native-renderer environmental failure, не доказанная регрессия VK reader. GitHub Actions run `51062578680` на SHA `c94ea40e…` завершился success: все шесть jobs прошли, включая verify/Core recovery и Telegram P0 на Python 3.12/3.13. PR всё ещё открыт и не установлен. Зелёный CI не заменяет live read exact permalink; до отдельной live-приёмки маршрут нельзя считать доступным для ChatGPT task.

## 6. Общий лимит и защита от дублей

Лимит UR-015 остаётся одним общим лимитом проекта: максимум 40 **опубликованных** исторических комментариев в сутки на все задачи и аккаунты. Минимальной дневной цели и плановой квоты нет: публиковать следует только качественные пригодные комментарии, даже если их меньше 40.

Защита от дублей действует во всех режимах, включая preview и debug: стабильный ключ строится от `owner_id + post_id`, и один пост получает не более одной reservation проекта. Повторный запуск или другая ChatGPT task не могут создавать новый ключ для обхода уже существующего эффекта. После lost ACK состояние остаётся unknown до provider readback; blind retry запрещён.

Production enforcement требует общего источника состояния для всех задач и аккаунтов:
- стабильный candidate_id и общий `owner_id + post_id` effect key;
- lease/reservation, чтобы две задачи не взяли один кандидат одновременно;
- состояния pending → assigned → drafted/abstained → previewed или publish_intent → unknown/published;
- published ставится только после provider-side подтверждения и readback;
- ежедневный лимит считается один раз на весь проект, а не отдельно по аккаунтам ChatGPT.

40/day применяется только к полностью автоматическому production. В preview/debug лимит не применяется, но dedupe/unknown protection остаются. Локальный Kaggle SQLite checkpoint — только прототипный ledger и не обеспечивает общую атомарность между независимыми запусками/задачами; production не включать до интеграции общего VibePublish/control-plane ledger.

## 7. Текущий OpenCode catalog — не inference benchmark

На текущем live DevCoveer/OpenCode catalog:
- 95 записей всего, 10 помечены `free=true`: Big Pickle, DeepSeek V4.1 Flash 1214 Free, Flint 1.1 Free, Hy4 flash Free, Iceman Free, MiMo-V2.6-Flash Free, Muse Ember 1.1 Free, Nemotron 3.5 Lightning Free, Nemotron 3.5 Super VL Free, SubQ Savant 1.4 Free (beta).
- OpenCode provider подключён, но общий runtime status был `probe_due` после `quota_exhausted`; у Big Pickle, DeepSeek, MiMo и Nemotron Lightning последние статусы тоже показывали исчерпание квоты. У остальных нет свежего runtime receipt.
- Для Big Pickle в истории был успешный inference, но последняя проверка уже завершилась quota exhausted. Каталог не доказывает текущую доступность модели.
- Само чтение каталога не запускало inference: `probesPerformed=false`, подтверждённого текущего benchmark receipt нет.

Поэтому не объявлять победителя и не запускать массовую проверку моделей на синтетических данных. Сначала получить 30–50 последовательных оригинальных постов и ручную разметку; затем сравнить модели на одном и том же наборе по точности тематической классификации, abstention, структурированности, фактической осторожности, latency и устойчивости к ошибкам.

## 8. Следующий порядок работ

1. VibePublish PR #248: CI на HEAD `c94ea40e…` уже зелёный (6/6 jobs). Осталось review/merge в штатном процессе и отдельно доказать live read точного VK permalink. Никаких комментариев во время read-приёмки.
2. Сохранить preview-first: локальные 15 тестов проходят, но это не live acceptance. Перенести prototype module/tests/notebook в branch и проверить checksum.
3. Подключить DevCoveer one-off Kaggle launcher (без периодического расписания) и доказать один private read-only run с readback checkpoint Dataset.
4. Проверить encrypted split datasets/private settings на самом kernel, не передавая Kaggle API key внутрь notebook.
5. Доказать checkpoint round-trip на двух одноразовых запусках и сценарий прерывания/повтора.
6. Получить последовательные оригинальные посты как с личных стен, так и с сообществ; собрать 30–50 verified posts и ручную разметку.
7. Калибровать profile/community discovery budgets, quality/reach/rotation scoring и бесплатные OpenCode модели на одной размеченной выборке.
8. Проверить ChatGPT outbox handoff и подключить единый effect/quota ledger через VibePublish/control plane. Только если имеющийся private connector не подходит — рассматривать узкий read-only interface.
9. Последовательно пройти preview → controlled debug publish (новые posts) → fully automatic production. Не включать production schedule раньше общей dedupe/quota приёмки.

**Итог:** один private Kaggle Notebook читает публичные community и personal walls, постепенно обходит публичные members/followers/friends lists, хранит cursors/checkpoint и готовит preview outbox. DevCoveer управляет одноразовыми development runs и, после приёмки, production interval; Kaggle Schedule не используется. Runtime secrets поступают через EventsBot encrypted split datasets; Kaggle API keys остаются на host. ChatGPT сначала показывает preview текстом, а в production полностью автоматически вызывает VibePublish. Production cap 40/day и защита от дублей требуют shared global ledger; local SQLite не является достаточным. Никаких новых сервисов, очередей или MCP заранее не создаётся.

## 9. Исследовательский контекст: что уже найдено, а что ещё не является корпусом

В `rkb-comment/main` на 22.12.2026 обнаружены четыре research-файла, которые должны оставаться частью постановки:

- `docs/research/2026-12-22-vk-access-audit.md` — исходная диагностика VibePublish: feed resolver требовал существующий publish/admin destination; публичный источник нельзя было создать через этот путь; VK comment action отсутствовал, поскольку `wall.createComment` не был в allowlist/adapter, а reply был ограничен MAX. Это и объясняет объём PR #248: отдельный owner-authorized public reader плюс user-token comment, не расширяющий постоянные права на чужую группу.
- `docs/research/corpus-schema.md` — начальный корпус должен содержать 30–50 последовательных реальных постов сообщества «Это Кёниг, детка!». Каждая запись требует точный VK permalink, оригинальный текст, native IDs (если выданы), timestamp, capture timestamp, источник/receipt, вложения, атомарные claims, ссылки РКБ и их точную поддержку, альтернативные источники, стратегию и статус проверки. Только `verified_post` с прямым permalink и оригинальным текстом считается частью целевой выборки. Внешние snippets не считаются.
- `docs/research/2026-12-22-telemax-post-index.md` — TeleMax показал shortlist 10 темовых записей за 2–20 декабря 2026 г. по сообществу «Это Кёниг, детка!» (дуб у Бабушкино, мостовая в Ясном, Мазурский канал, устные воспоминания о послевоенном сосуществовании, фартовщики 1970-х, вилла на Тельмана 17, музейная коллекция 1991 года, Wiekauer Teich, строительство Центрального гастронома и церковь памяти королевы Луизы). В индексе были просмотры/реакции, но это third-party aggregator; его страница в момент проверки перенаправляла на login. Ни оригинальные тексты, ни точные VK permalink/native IDs не получены. Все десять записей — `candidate_only`, ни одна не включена в corpus 30–50.
- `docs/research/initial-rkb-evidence.md` — реальные RKB passages по отдельным темам, ещё не сопоставленные с конкретными VK публикациями. Они являются evidence leads, а не comment drafts.

### Конкретные RKB evidence leads

1. **Дуб в Бабушкино.** А. В. Гриднев, В. В. Гусев, А. Е. Зуева и др., `Природа Калининградской области. Старые парки и растения — региональные памятники природы` (2017), печатная стр. 56: Quercus robur L., указанный возраст 600 лет, диаметр ствола 180 см, высота 25 м; местоположение — Нестеровский район, пос. Бабушкино, 0,6 км от посёлка. Источник также описывает под кроной объект культурного наследия — захоронение русских и немецких солдат, погибших в августе–ноябре 1914 года; на странице приведены числа 121 русский и 79 немецких солдат и дата 12 ноября 1914 г. Эти сведения нельзя переносить в комментарий, пока не найден точный пост и пока дополнение действительно уместно в его теме.

2. **Хронология Мазурского канала.** В. А. Миловский, `60 краеведческих маршрутов по Калининградской области` (2010), стр. 91: последняя модернизация 1934–1942 гг., десять современных шлюзов (пять на нынешней российской стороне и пять в Польше), работы не завершены из-за войны; в январе 1945 года канал использовался как оборонительный рубеж, мосты взрывались. В. И. Кулаков, `Дорогами Ульмеригии` (2000), стр. 227: более широкая сеть каналов описана как начатая в 1764–1767 гг.; участок у Алленбурга завершён в конце XIX века; видимая система шлюзов датирована 1922–1923 гг. Ключевое ограничение: не переносить дату ранней сети каналов на утверждение/начало строительства конкретного проекта Мазурского канала. Различать замысел сети, этап отдельного участка, создание шлюзов и последнюю модернизацию.

3. **Немецкое население 1945–1948 гг.** Д. Г. Маркин, `Немцы Калининграда: опыт взаимоотношения с местными властями (1945–1948 гг.)` (2009), стр. 68 и далее: в статье говорится примерно о 139 тыс. немецких граждан, остававшихся в советской части Восточной Пруссии после боевых действий; автор рассматривает политику органов власти и органов безопасности в условиях прибытия советских возвращенцев и переселенцев. Ю. В. Костяшов, `Секретная история Калининградской области. Очерки 1945–1956 гг.` (2009), стр. 196: голод послевоенного времени затронул область и имел региональные причины/формы. Эти материалы не доказывают ни всеобщего добрососедства, ни всеобщей враждебности; устные свидетельства, государственная политика и архивные исследования — разные типы источников.

4. **Датировки исторической церкви.** В начальном исследовании замечено расхождение дат в справочной литературе, но оно не разрешено по полным пассажам/первичному материалу. Не использовать даты в комментарии до установления того, какую фазу описывает каждый источник (первая церковь, перестройка, освящение, здание-преемник).

### Практический порядок исследования

Сначала получить из VK прямой permalink и точный оригинальный текст. Затем извлечь атомарные claims, искать подтверждение в РКБ, читать полные passages и фиксировать автора/год/печатную страницу/ограничения. Если даты расходятся, объяснять, какое событие датирует каждая версия, а не объявлять пост ошибочным. Не создавать комментарий «по теме» только потому, что похожий материал найден в РКБ. При отсутствии точного сопоставления — abstain.

**Текущее состояние корпуса:** verified VK posts = 0 подтверждённых в этих research-файлах; TeleMax shortlist = 10 candidate_only; RKB evidence leads = 3 содержательно проработанные темы + 1 нерешённое расхождение дат. 30–50 corpus target ещё не достигнут.


## 10. Уточнения владельца 22.12.2026: тестирование, автоматизация и discovery

Текущая версия требований UR-015—UR-019 находится в [USER_REQUIREMENTS.md](../requirements/USER_REQUIREMENTS.md). Эти пункты supersede старые предложения о per-comment owner approval и только пабликах.

- Мониторятся личные стены и сообщества. Reach-score личного автора может быть выше community reach.
- Приоритет — сначала качество/доказательность комментария, затем ожидаемый охват и ротация. Важны followers/members, views, engagement и давность предыдущего контакта с источником.
- Discovery постепенно обходит открытых участников communities, followers и friends профилей. Для нового профиля берётся малый sample последних публичных постов; решение include/exclude принимает ChatGPT. IDs, все пути discovery и cursors сохраняются, повторный обход завершённых страниц не делается.
- В разработке/отладке используются одноразовые запуски по назначенному времени, без повторяющегося расписания. Сначала preview-only; далее controlled debug publish на новом посте; затем fully automatic production.
- Production не имеет per-comment approvals. 40/day действует только production и только как общий project-wide cap.
- Один пост нельзя повторно комментировать после preview или publish reservation; lost ACK требует reconciliation, а не новой попытки под другим ключом.

### Discovery budgets и scoring — provisional

Prototype defaults на первом pilot: 3 monitored sources/run, 1 wall page/source, 2 discovery pages total/run, 5 profile samples/run × 5 recent posts/profile. Одна API page ограничена 100 элементами в prototype. Эти значения выбраны как стартовый low-risk бюджет; оптимум устанавливается по фактическим receipts, API latency/rate errors, новых unique IDs, пригодным профилям и размеру outbox.

Предварительная формула после ChatGPT quality assessment: 55% quality, 30% reach (audience/views/engagement), 15% rotation (days since last contact / contacts in 30 days), плюс мягкий diversity penalty за повтор одного source и перекос в один source type. Веса не являются утверждёнными постоянными требованиями и будут калиброваться.

Текущая граница: `rank_candidates()` реализует и тестирует эту формулу, но `run_preview_cycle()` пока не вызывает её, поскольку quality_score появляется только после ChatGPT read/evidence review. Collector пока отдаёт до 30 свежих eligible posts с reach/rotation inputs; ChatGPT Preview должен присвоить quality_score и выбрать top-N среди доказательно пригодных. Сквозная автоматическая выдача уже ранжированного top-N ещё не принята.

### Offline-прототип (архив-приложение к работе)

- `prototype/vk_monitor.py` — конечный VK read-only allowlist, community/profile source registry, discovery cursors/hits, sampled profiles, wall watermarks, candidate ranking и preview/debug/production effect ledger.
- `tests/test_vk_monitor.py` — 15 offline fixture tests.
- `notebooks/vk-monitor-prototype.ipynb` — read-only Kaggle notebook, без VK write methods.
- `kernel-metadata.template.json` — шаблон private kernel + private cipher/key/checkpoint datasets.
- `README.md` — setup и ограничения.

Архив `rkb-comment-vk-monitor-prototype.zip` приложен отдельно; файлы пока не закоммичены в GitHub. PR #1 содержит документацию, требования и методику. Offline-тесты пройдены локально. Kaggle notebook не загружен/не запущен, live VK read не выполнялся. One-off DevCoveer→Kaggle launcher и shared global VibePublish effect/quota ledger ещё не приняты live. Это не production и не разрешение на размещение комментариев.

