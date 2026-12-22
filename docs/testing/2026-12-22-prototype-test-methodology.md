# Методика тестирования и запуска VK-мониторинга

**Дата:** 22 декабря 2026  
**Статус:** OpenCode soft-triage принят live в Kaggle version 6 (`rkb-vk-monitor-20261222T212140Z`, COMPLETE). Старый v1 запуск остаётся историческим smoke-test без тематического отбора.

## 1. Режимы работы

**Корректировка 22.12.2026 (UR-024):** wall read count — это не число кандидатов. Полные тексты обрабатываются в памяти Kaggle; OpenCode внутри Kaggle выполняет только тематический triage. SQLite и ChatGPT outbox получают лишь `keep`/`maybe`. Старый run ниже — smoke-test до triage, не доказательство shortlist.

| Этап | Что выполняется | Что может попасть в VK |
|---|---|---|
| 0. Offline | Unit-тесты на фикстурах, проверка SQLite, scoring, discovery, дедупликации | Ничего |
| 1. One-off read-only | DevCoveer инициирует Kaggle через workspace РКБ и официальный Kaggle SDK; Notebook читает открытые стены по конфигу sources, сохраняет SQLite/receipt/Preview | Ничего |
| 2. Preview | ChatGPT использует доступный original_text из Kaggle run output, проверяет факты РКБ, показывает draft или abstain; media-only без доступного содержания пропускается | Ничего |
| 3. Debug publish | Отдельный одноразовый тест публикации через VibePublish на новом, ранее не использованном посте | Только конкретный тестовый комментарий |
| 4. Production | Полностью автоматический мониторинг, проверка фактов, подбор и публикация | Автоматические комментарии без согласования каждого текста |

Переходы между этапами — режим всего процесса, а не approval на каждую публикацию. В production нет ручного подтверждения каждого комментария. Владелец наблюдает за разработкой и отладкой; preview-этап нужен, чтобы оценивать тексты и корректировать алгоритм до включения реальной публикации.

Пока идёт разработка, постоянное расписание не создаётся. Каждый тестовый прогон — отдельный запуск с конкретным временем, run_id и квитанцией результата. Kaggle Schedule не используется: запуском управляет DevCoveer через существующую host-side Kaggle API-конфигурацию.

**Текущий launcher:** DevCoveer `project_action/job_start` запускает Python launcher в workspace `regional-knowledge-base`; тот использует защищённый RKB `/home/dev/.env` для Kaggle account и dedicated `VK_USER_TOKEN_RKB_COMMENTS`, создаёт encrypted private inputs, выполняет `kernels_push`, опрашивает точную версию каждые 5 секунд и сохраняет stdout/stderr, status history, Kaggle session log, output files и receipt. Это уже проверено live. Само расписание ещё не включено.

## 2. Этап 0 — локальная проверка

Fixture-набор использует синтетический VK transport. Реальный Notebook использует VK read-only methods и не содержит методов записи.

Проверяются:
- идентичность публикации owner_id + post_id, включая отрицательный owner_id для сообщества и положительный для профиля;
- чтение через конечный allowlist методов VK API;
- groups.getMembers, users.getFollowers, friends.get и хранение cursor/offset;
- сохранение всех путей discovery для одного профиля и глобальная дедупликация его ID;
- остановка при закрытом списке/стене без обхода ограничений приватности;
- малая выборка открытых профильных публикаций и решение включить/исключить профиль;
- инкрементальное чтение стен и восстановление курсора;
- ранжирование по качеству, ожидаемому охвату и давности контакта;
- ротация авторов и сообществ;
- отсутствие повторного preview/publish intent для одного поста;
- сохранение unknown после потерянной квитанции без новой попытки под другим request key;
- резервирование production-слотов при конкурирующих операциях и учёт публикации, подтверждённой уже после полуночи.

GitHub Actions run `51165728382` для актуального кода/Notebook HEAD `7e18e0c` завершился success: compileall + **57 тестов** на Python 3.12; дополнительно компилируется каждая code cell Notebook. Fixture tests не заменяют live OpenCode inference внутри Kaggle.

Важные регрессии:
- каждый preview candidate резервируется в local checkpoint до выдачи outbox. Следующий run или другая task не может повторно забрать ту же пару owner_id + post_id;
- profile sampling возвращает ChatGPT небольшой сохранённый фрагмент открытого текста (до 2 000 символов на sampled post), чтобы решение include/exclude опиралось не только на просмотры/счётчики. Полные стены в ChatGPT не передаются.

## 3. Этап 1 — one-off read-only Kaggle запуск для первого паблика

### Принятый live Kaggle/OpenCode run v6 (22.12.2026)

- Kernel `zigomaro/rkb-vk-comments-monitor`, ID `154177798`, version 6, `COMPLETE`; run ID `rkb-vk-monitor-20261222T212140Z`.
- OpenCode `v2.6.7` / `opencode/big-pickle` установлен и вызван внутри Kaggle. VK использовал только `VK_USER_TOKEN_RKB_COMMENTS`.
- 30 новых post records; 1 deterministic prefilter exclusion; 29 OpenCode assessments: 18 keep, 2 maybe, 9 exclude; saved shortlist=20.
- SQLite independent readback: sources=1, posts=20, candidate_queue=20, runs=1. Preview/SQLite owner_id+post_id и triage совпадают; нет exclude и записей без triage.
- Четыре selected entries имеют пустой original_text и VK video description; медиа не просматривалось. До comment draft — media review, иначе abstain.
- Runtime files: `artifacts/codex/kaggle/rkb-comment/rkb-vk-comments-monitor-26122221201b4a96/`.

### Исторический smoke-test до UR-024


Первый live-прогон выполнен 22.12.2026:
1. DevCoveer job `job_2a3656f7f0f0192df711667b` запустил launcher из RKB workspace; Kaggle owner `zigomaro` получен из защищённого `/home/dev/.env`.
2. В Kaggle передана только dedicated session `VK_USER_TOKEN_RKB_COMMENTS` в encrypted private Dataset `zigomaro/rkb-vk-comments-secret-26122219579c9677`; Fernet key передан отдельным private Dataset `zigomaro/rkb-vk-comments-key-26122219579c9677`.
3. Notebook identity — общий `zigomaro/rkb-vk-comments-monitor`, kernel_id `154177798`, version 1, `private=true`. Конфиг первого запуска содержал один source `eto_koenig`, но код принимает массив сообществ и публичных профилей.
4. Kaggle status history: `QUEUED → RUNNING → COMPLETE`. Вызовы VK прошли; receipt использует `VK_USER_TOKEN_RKB_COMMENTS`, `wall_total=96562`, `wall_items_fetched=31`, `wall_items_returned=30`. В старом pre-triage коде были `posts_saved=30`, `candidates_enqueued=30`; это не shortlist и не число постов, пригодных для ChatGPT.
5. Независимый SQLite readback старого прототипа подтвердил `sources=1`, `posts=30`, `candidate_queue=30`, `runs=1`. Эти 30 строк были сохранены до UR-024 и не должны трактоваться как кандидаты. В новом потоке в SQLite записываются только `keep`/`maybe`; 24 text / 6 media-only — диагностическая статистика прежнего чтения, не будущая квота или ожидание.
6. `preview-outbox.json`, `run-receipt.json`, SQLite и Kaggle session log сохранены в `artifacts/codex/kaggle/rkb-comment/rkb-vk-comments-monitor-26122219579c9677/`. VK writes не было.
7. Automatic private Dataset checkpoint versioning и durable DevCoveer inbox пока не реализованы; SQLite текущего run — output artifact, а не ещё восстановленное долговременное состояние.

Notebook остаётся read-only. VibePublish — единственный VK writer. Секреты в kernel выводятся только как факт наличия; их значения не логируются.

### Начальные ограниченные бюджеты

| Операция | Начальный лимит на один запуск |
|---|---:|
| Стены уже включённых источников | 3 источника |
| Страницы стены на источник | 1 × 100 записей |
| Discovery pages всего | 2 × до 100 ID |
| Новые профили для sample | 5 |
| Публикаций на один profile sample | 5 последних открытых |
| Inbox batch size | 10 кандидатов, максимум 30 |
| Методы записи VK из Notebook | 0 |

Фактические лимиты должны быть подтверждены live receipts и требованиями API. Увеличивать порцию следует только после наблюдения времени ответа, ошибок/429, прироста новых ID, числа новых качественных источников и размера checkpoint.

### Что происходит при падении kernel

- До commit страницы: её cursor не продвинут; следующая попытка перечитает страницу.
- После commit страницы, но до inbox POST: Kaggle checkpoint может остаться старым, но страница перечитается; candidate key стабилен.
- После inbox commit, но до ответа Kaggle: повтор с тем же batch_id возвращает прежний receipt, уникальный owner_id + post_id не создаёт вторую запись.
- После нескольких успешных inbox POST и затем kernel failure: уже принятые batches остаются доступными ChatGPT, не ждут финального Notebook output.
- Если DevCoveer временно недоступен: незавершённый batch не помечается delivered. Notebook прекращает продвижение cursor за предел этой страницы или оставляет локальный batch pending до следующего run.

Важное условие: inbox receipt фиксируется на DevCoveer до следующей страницы и независимо от итогового статуса kernel.

### Содержимое run receipt

Обязательно сохранять без токенов и полного текста личных публикаций:
- run_id, notebook/version, время начала/окончания и статус;
- какие сообщества/профили были прочитаны;
- страницы/offsets, прочитанные записи и новые deduplicated IDs;
- число найденных профилей, новых профилей, sampled, included/excluded/blocked;
- число новых и уже известных постов;
- сколько batches и кандидатов отправлено, batch IDs и receipt IDs;
- sync_id, импортированный из inbox и ожидающий checkpoint acknowledgement;
- ошибки VK/HTTP, status/code, задержки и незавершённые cursors;
- SHA-256 исходника/manifest/выходных файлов.

COMPLETE Kaggle kernel без dataset checkpoint readback не считается успешным checkpoint. При этом принятые DevCoveer inbox batches остаются durable независимо от failed/timeout kernel.

## 4. Этап 2 — одноразовый ChatGPT Preview из Kaggle output

Новый Preview разрешён только из `preview-outbox.json` нового Kaggle run, в котором receipt подтверждает prefilter и OpenCode inference. Outbox исторического smoke-test `rkb-vk-comments-monitor-26122219579c9677` содержит raw wall posts до UR-024 и **не является допустимым shortlist**. Постоянное расписание и DevCoveer inbox пока не используются.

1. ChatGPT получает именно `preview-outbox.json` из output конкретного Kaggle run.
2. Каждый shortlist record содержит точный permalink, полный `original_text`, owner_id/post_id, дату/автора/метрики, `opencode_triage` и доступные attachment references.
3. Не подменять оригинальный текст сниппетом, не перечитывать исходную стену через VibePublish и не загружать SQLite целиком в ChatGPT.
4. Извлечь атомарные factual claims, проверить каждый по РКБ, прочитать точные passages и зафиксировать автора, год, печатные страницы, альтернативы/пробелы.
5. Выбрать draft или abstain; draft должен проходить [редакторский стандарт](../research/comment-style-guide.md), включая отсутствие повторяемых клише и одинаковых начал.
6. Вернуть permalink, подтверждённые сведения и комментарий либо конкретную причину abstain. Никакого VibePublish writer вызова нет.

Это one-off preview, поэтому повторное получение того же outbox не должно означать повторную публикацию; Notebook резервирует `owner_id + post_id` в SQLite. При повторном run тот же пост не должен становиться новым preview-кандидатом.

**Ключевая проверка:** candidate JSON должен быть получен из output именно того Kaggle run, а receipt должен подтверждать фактический `wall.get` в Kaggle. Само наличие notebook-кода или Dataset не является доказательством live-read.

Подробная инструкция: [CHATGPT_SCHEDULED_TASK.md](../operations/CHATGPT_SCHEDULED_TASK.md).

## 5. Этап 3 — контролируемые debug-публикации

После того как preview/read path и тексты проверены, можно проверять сам writer через VibePublish.

- Каждый debug publish — одноразовый запуск на новом посте, который ранее не получал ни preview reservation, ни publish intent проекта.
- Перед внешним эффектом фиксируется стабильный request/idempotency key и durable publish_intent.
- При потерянном ACK или неизвестном результате повторное создание запрещено: сначала VibePublish/provider readback по исходной identity и тому же ключу.
- Новый request key, второй аккаунт или другая ChatGPT task не могут обойти блокировку того же owner_id + post_id.
- Лимит 40/day на этапе тестирования не применяется, но защита от дублей остаётся обязательной.
- Если опубликованный тестовый комментарий оказался неудачным, удаление возможно только по отдельному решению владельца для конкретного comment ID. Автоматического удаления или автоматического повторного размещения нет. Удаление не освобождает исходный пост для второго комментария.

Критерии прохождения debug publish: VibePublish accepted receipt, exact target identity, provider-side comment ID, readback того же комментария и повторный запрос не вызывает второго эффекта. Нельзя считать HTTP 200 или локальную запись доказательством публикации.

## 6. Этап 4 — production, полностью автоматический

В production владелец не согласует каждый текст. Полный процесс выполняет автоматический цикл: discovery/monitoring → read → RKB evidence → scoring/abstain → publish through VibePublish → provider readback.

Ограничение UR-015:
- максимум 40 фактически опубликованных исторических комментариев за календарные сутки на весь проект, все задачи и аккаунты ChatGPT;
- Минимальной дневной цели и плановой квоты нет: публиковать следует только качественные пригодные комментарии, даже если их меньше 40; 40 — только общий максимум.
- при недостатке качественных кандидатов публиковать меньше;
- отладочные запуски не входят в этот лимит.

Счётчик использует единую временную зону проекта (для первых receipts — Europe/Berlin) и считает provider-confirmed публикации плюс зарезервированные текущие/неизвестные production intents для предотвращения гонок. После подтверждения публикация учитывается по фактическому времени публикации, в том числе если исходный intent был зарезервирован накануне.

**Блокирующее условие production:** локальный SQLite Kaggle checkpoint не обеспечивает глобальный лимит между независимыми notebook runs, ChatGPT tasks и аккаунтами. До production необходим один shared atomic effect/quota ledger, связанный с VibePublish/центральным control plane. Все задачи должны резервировать глобальный слот и уникальную пару owner_id + post_id через один источник истины. До доказательства этого ledger production mode не включать.

## 7. Методика приоритизации и разнообразия

Сначала ChatGPT проверяет содержательность и доказательность. Только после этого среди пригодных кандидатов рассчитывается приоритет.

Прототип использует временную стартовую формулу (её веса подлежат калибровке):
- 55% — quality score: точность, полезность, релевантность исторического дополнения, опора на РКБ, отсутствие натяжек;
- 30% — ожидаемый reach: аудитория автора/сообщества, просмотры поста, вовлечённость (комментарии/репосты/реакции);
- 15% — rotation: сколько дней не было контакта, сколько комментариев уже было у источника за последние 30 дней.

Далее применяется мягкий penalty за повтор одного и того же источника и отдельно за доминирование одного типа источника. Личная стена с большой аудиторией может обойти паблик. Давно не охваченный автор может получить приоритет перед постоянно лидирующим пабликом, если качество и охват сопоставимы. Нельзя выбирать слабый комментарий только ради ротации.

Эта формула — начальная гипотеза для эксперимента, не постоянное требование. В receipts сохраняются сигналы и итоговый rank; веса калибруются после реальных выборок и ручного просмотра preview.

**Граница текущего кода:** OpenCode выполняет только тематический отбор `keep`/`maybe` и не выставляет итоговую пригодность комментария/качество фактов. В принятом run OpenCode отобрал 20 из 30. ChatGPT должен проверить эти записи по РКБ; при этом 4 video posts с пустым original_text не комментировать без проверки самих медиа. Ранжирование по содержательности/охвату применяется только после RKB fact-check. Старый collector superseded.

## 8. Discovery: постепенное расширение портфеля

Обход начинается от seed-сообществ и уже включённых профилей:
- для сообщества — открытый список участников через groups.getMembers;
- для личного профиля — публично доступные подписчики через users.getFollowers и друзья через friends.get;
- каждый найденный user ID сохраняется глобально, а отдельная таблица хранит все пути обнаружения: исходный профиль/сообщество, relation и дату первого нахождения;
- discovery cursor хранится отдельно для каждого (root_id, relation);
- новому профилю читаются только несколько последних открытых постов; ChatGPT получает небольшой sample и решает, включать ли профиль в постоянный monitoring portfolio;
- excluded profile не остаётся в активном источнике; его sample-тексты удаляются из рабочего корпуса, сохраняется только запись о решении и discovery identity;
- закрытые/недоступные списки и стены отмечаются blocked; нет обхода приватности, браузерных обходов login-wall или подмены токена.

VK API использует offset pagination, поэтому список может изменяться между страницами. Cursor/overlap и фактическую полноту последовательного обхода нужно проверить на живых списках до заявления о гарантированном полном проходе. Уже увиденные ID дедуплицируются даже если API повторно вернул их на другой странице или по другому пути.

## 9. Что должно быть доказано перед переходом дальше

| Переход | Минимальная приёмка |
|---|---|
| Offline → one-off live read | Все offline-тесты зелёные; Kaggle private encrypted VK-session inputs доступны; Notebook получает реальный VK read receipt |
| One-off read → регулярные one-off tests | VK receipts показывают корректные owner IDs, возвращённые wall items, exact text/permalink, SQLite output и checkpoint round-trip |
| Read-only → preview | ChatGPT получает exact permalink и полный original_text из того же Kaggle run output, РКБ-проверка читается, повторный Preview не дублирует candidate |
| Preview → debug publish | Владелец просмотрел несколько preview результатов; каждый реальный тест идёт на новом post; provider comment readback доказан |
| Debug → production | Shared global ledger / cap / idempotency работает через все accounts/tasks; automatic publish path tested; daily cap enforced; unknown outcomes do not duplicate; receipts audited |

## 10. Текущий статус реализации

Код находится непосредственно в GitHub PR #1, не в отдельном архиве:
- `prototype/vk_monitor.py` — read-only multi-source monitor/discovery, SQLite portfolio, wall/discovery cursors, candidate queue/claim, preview/effect ledger;
- `tests/test_vk_monitor.py` и `tests/test_notebook_wiring.py` проверяют актуальную форму VK API, разрешение community/profile, dedicated session и generic Notebook; последний GitHub Actions run `51154864422` завершился success: **46 tests passed**, compileall passed;
- `notebooks/vk-monitor-prototype.ipynb` — общий private Kaggle Notebook `rkb-vk-comments-monitor`, источники задаются runtime config, используется только `VK_USER_TOKEN_RKB_COMMENTS`;
- `kernel-metadata.template.json` — общий Notebook ID/title/slug, не привязанный к одному паблику;
- `docs/operations/CHATGPT_SCHEDULED_TASK.md` — одноразовый Preview prompt по Kaggle run output; DevCoveer inbox пока не используется.

Kaggle Notebook реально запущен через DevCoveer job в workspace RKB. Live kernel `zigomaro/rkb-vk-comments-monitor` v1 (`kernel_id=154177798`) завершился `COMPLETE`. Его run receipt подтверждает `VK_USER_TOKEN_RKB_COMMENTS`, 30 сохранённых постов и 30 кандидатов. Независимый SQLite readback подтвердил таблицы `sources=1`, `posts=30`, `candidate_queue=30`, `runs=1`. Из 30 постов 24 содержат текст, 6 — media-only. Все реальные outputs находятся в RKB workspace в каталоге run ID `rkb-vk-comments-monitor-26122219579c9677`.

Первый channel-specific Notebook завершился `ERROR` из-за неверного разбора VK `groups.getById` response wrapper; причина исправлена. Live comment write и reply-thread readback не выполнялись. Первый пилот использует `preview-outbox.json` как one-off handoff; SQLite checkpoint пока не отправляется автоматически в новую версию private Dataset.

VibePublish PR #248 открыт и не установлен. В исходниках подготовлены VK read и comment create/readback, но live provider acceptance не выполнена; получение полной reply thread ещё не проверено. Ни одного VK комментария или поста не опубликовано, production schedule не включён.

## 11. История фактических комментариев и replies — UR-021

Для каждого фактически опубликованного комментария production flow должен сохранять:
- исходную публикацию с exact permalink, native owner_id/post_id, текстом и доступными attachment references;
- точный текст реально отправленного комментария, native comment_id, parent post identity и provider readback receipt;
- все полученные replies: native reply ID, parent comment ID, root post ID, author, timestamp, exact text и доступные attachment references;
- связи post → project comment → reply и время/позицию последнего чтения, если provider read API предоставляет cursor/pagination.

Планируемая долговременная копия этих данных находится в Kaggle SQLite; первый пилот пока записывает SQLite только в Kaggle run output. Текущий Preview task не отправляет комментарии, поэтому не создаёт фактических comment/reply records. VibePublish reply-thread readback должен быть проверен отдельно; wall.getComment одного комментария не доказывает чтение всех replies.

Автоматическая подготовка и публикация ответов на replies с опорой на РКБ — только будущее направление. В текущую реализацию/Preview task не добавлять auto-reply.



## Дополнение 22.12.2026: прямое чтение VK внутри Kaggle

Первый live-read этап выполняется из одного общего Kaggle Notebook `rkb-vk-comments-monitor`, а не через VibePublish. Он принимает массив `sources` для сообществ и публичных профилей. Для всех запусков используется только постоянная сессия `VK_USER_TOKEN_RKB_COMMENTS` из защищённого RKB окружения; общие `VK_USER_TOKEN` / `VK_SERVICE_TOKEN` и session fallback не используются. Сессия передаётся только в encrypted private Dataset. Live run 22.12.2026 успешно прочитал 30 записей `eto_koenig`, сохранил оригиналы/permalink/metadata в SQLite и сформировал `preview-outbox.json`.

Проверять отдельно: фактическое количество wall.get items, порядок/полноту первых 30 элементов, полный текст без усечения, точный owner_id/post_id в permalink, факт записи SQLite checkpoint и наличие output файла. Полный `count` стены не равен числу прочитанных элементов. Если фактически возвращено меньше 30 записей, receipt должен показывать `partial`, а не `complete`.

## Дополнение 22.12.2026: естественность комментариев (UR-022)

Проверять шесть вещей: конкретность привязки к посту, фактологическую точность, неповторяющиеся начала, отсутствие пустой похвалы/клише, различие синтаксиса и ритма, естественность при чтении вслух. Механический style-guard покрывает только очевидные фразы и дубли; он не является детектором AI. См. `docs/research/comment-style-guide.md`.
