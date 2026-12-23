# Калибровка исторического triage и ограниченный guide crawler

**Обновлено:** 23 декабря 2026  
**Текущий PR:** [#1 — Kaggle-local OpenCode triage](https://github.com/onedayonemasterpiece/rkb-comment/pull/1)  
**Состояние:** разработка / калибровка, production и расписание выключены.

## 1. Зачем разделены отбор и фактчек

Первичный triage внутри Kaggle отвечает только на два вопроса: относится ли публикация к истории Калининградской области / Восточной Пруссии и есть ли в ней предмет для содержательного исторического комментария. Он не проверяет достоверность утверждений по РКБ и не пишет комментарии.

В shortlist для следующего этапа передаётся только high-confidence публикация: `keep`, сильная историческая опора, региональная связь, высокая комментируемость и отсутствие зависимости от непросмотренного медиа. `maybe` и `exclude` не становятся кандидатами для окон ChatGPT.

## 2. Что показал v6

Live Kaggle Notebook `rkb-vk-comments-monitor`, version 6, run `rkb-vk-monitor-20261222T212140Z`, источник `eto_koenig`:

- 31 запись стены получена, 30 новых;
- 1 запись не прошла deterministic prefilter (нет текста и вложений);
- OpenCode оценил 29: 18 `keep`, 2 `maybe`, 9 `exclude`;
- старое правило сохраняло в shortlist `keep` и `maybe`, то есть 20 записей.

Ручной разбор shortlist показал, что модель переоценивает упоминание района, объекта и количество фотографий. Название «Ратсхоф» или сезонная прогулка по Амалиенау сами по себе не доказывают, что у конкретного поста есть историческая опора. Поэтому правило передачи ужесточено: нужны одновременно сильный historical anchor и высокая commentability. Сам по себе балл `score` — лишь эвристика, а не вероятность.

## 3. Разбор всех результатов v7

Live run `rkb-vk-monitor-20261222T221820Z` / Kaggle Notebook version 7 реально завершился ошибкой. OpenCode вернул `provider.free-limit` / HTTP 429 с `retryAfterMs=3771000`; ячейка Notebook прервалась до финальных `preview-outbox.json` и `run-receipt.json`. VK в этом запуске не был причиной отказа.

В частично сохранённой SQLite было 47 `scan_marks`. Для всех 47 пар `owner_id + post_id` я повторно прочитал исходные записи из их публичных VK-стен по точному ID и сопоставил текст, текстовые описания вложений, название источника и решение triage. Все 47 оригиналов найдены, недостающих ID нет. Текст/описание видео не выдавались за просмотр самого видео; содержимое пикселей вложений не проверялось.

| Состояние в SQLite | Количество | Вывод ручной проверки |
|---|---:|---|
| `kept` | 7 | Все семь имеют конкретную историческую опору и потенциал полезного дополнения |
| `maybe` | 12 | Большинство правильно оставлено неопределёнными; для ряда записей нужен просмотр медиа |
| `excluded` | 21 | Исключения в основном верны: объявления, продажи, корпоративные/бытовые сюжеты и реклама без исторической темы |
| `prefilter_excluded` | 7 | Все семь оригиналов действительно пустые: нет текста и вложений |
| **Всего** | **47** | **Все отметки проверены по оригинальным VK-записям** |

Метрики run при этом показывают 46 новых постов: 39 OpenCode assessments и 7 prefilter exclusions. SQLite имеет 47 marks. Последняя запись относится к частично обработанному источнику в конце запуска; старый код не вернул метрики прерванного `collect_wall` в общий run receipt. Поэтому нельзя подменять эти значения друг другом: 47 — точное число проверенных marks, 46 — агрегированный счётчик старого run, который потерял локальные метрики незавершённой стены.

### Единственный подтверждённый содержательный false negative

Пост `https://vk.com/wall-229570191_352` от сообщества «Музей истории и культуры Славского района» получил `maybe`. На деле это анонс выставки «Багаж истории» о жизни первых переселенцев Калининградской области. Здесь назван не просто музей или мероприятие: явно обозначена региональная историческая тема, по которой можно добавить контекст, не пересказывая дату открытия. Такой материал должен получать сильный исторический якорь и высокую комментируемость даже в формате анонса.

Это отклонение исправляется отдельно от рекламных и бытовых объявлений: музейный статус площадки сам по себе не повышает оценку, а конкретная тема региональной истории — повышает.

## 4. Корректировки triage

1. Deterministic history markers включают `переселен*`, `первопоселен*`, `освоен*`, `репатриац*`, а также формулировки про старые планы и карты. Это не hard filter: сигнал лишь помогает префильтру передать пост OpenCode.
2. Промпт OpenCode явно говорит, что музейная выставка, архивная публикация, книга или исследовательский проект с конкретно названной темой региональной истории могут иметь `history_relevance=strong` и `historical_anchor=strong`, даже если публикация — короткий анонс. Для выставки о первых переселенцах региональная связь явная.
3. Обычное объявление в музее, общий призыв прийти на мероприятие, упоминание старинного замка или набор фотографий без конкретной исторической темы не становятся `keep` только по названию места или источника.
4. Высокоуверенный gate не ослабляется: для candidate queue по-прежнему требуются `keep`, `strong` historical anchor, `high` commentability, подходящая regional relevance и `media_unverified=false`.
5. Для исключения зависимости от зрения: если текстовой опоры недостаточно и решение зависит от того, что показано на фото/видео, модель должна оставить неопределённость. Текст attachment description — текстовый сигнал, но не доказательство визуального содержания видео.

## 5. Полный QA-аудит на фазе настройки

До выхода в production нужно проверять не только shortlist, но и все решения:

- каждый `keep` — не ложноположительный ли он и действительно ли можно добавить новый факт;
- каждый `maybe` — не спрятан ли там сильный музейный/архивный/краеведческий сюжет;
- каждый `exclude` — не отрезан ли полезный местный исторический материал;
- каждый deterministic prefilter reject — подтверждено ли, что у исходной записи действительно нет текста и вложений;
- каждый новый найденный профиль/паблик — оправдано ли `include/review/exclude`.

Для этого Kaggle Notebook в калибровочной фазе выдаёт отдельный per-run файл `triage-audit.json`. В нём для каждого поста есть оригинальный текст, текстовые описания вложений, ссылка, источник, deterministic signals и полный ответ OpenCode; для новых источников сохраняются в рамках того же audit sample-посты и source decision. В `run-receipt.json` записываются имя audit-файла и счётчики решений.

Этот QA-файл не является долговременной SQLite и не заменяет shortlist. Он нужен, пока мы настраиваем фильтр и проверяем полноту. При переходе в production экспорт полного текста для `maybe`/`exclude` и full `triage-audit.json` должен быть выключен; остаётся минимальный ID-only scan state и сохранение только высокоуверенных `keep` в соответствии с UR-024/025.

При ошибке OpenCode, provider quota, VK flood-control или исчерпании request budget запуск должен завершиться как `partial`: уже сделанные решения и audit экспортируются, а пост, по которому inference не завершился, не получает scan mark и может быть безопасно рассмотрен в следующем запуске. Provider quota не должна приводить к потере уже сохранённого shortlist.

## 5.1. Что показал live run v8 и какие ошибки исправлены

Kaggle Notebook version **#8** завершился `COMPLETE`; run ID `rkb-vk-monitor-20261222T232447Z`. Выходные файлы были скачаны из Kaggle: receipt, outbox, полный `triage-audit.json`, SQLite и log.

**Wall triage v8:**

- просмотрено 20 источников и получено 1972 wall items; среди них 20 новых постов;
- 1 запись ушла в deterministic `prefilter_excluded` (пустая), OpenCode оценил 19;
- 10 решений `exclude` и 9 `maybe`; **новых `keep` не было** (`shortlisted_posts_saved=0`);
- `preview-outbox.json` содержал 7 кандидатов из checkpoint v7, это не новые результаты v8;
- ошибок VK и rate-limit не было; 32 read-запроса, jitter 2,0–4,5 секунды. Ни одного комментария/поста VK не отправляли.

**Discovery v8:**

- 4 страницы discovery дали 71 новый ID;
- 3 новых профиля прошли sample и source decision: 2 `exclude`, 1 `review`; ещё один аккаунт оказался закрытым/недоступным;
- все три модельных sample попали из relation `members`, хотя ID также пришли из `followers` и `subscriptions`. Причина — `pending_profiles()` глобально сортировал очередь по времени/ID, поэтому меньшие ID из одной relation вытесняли остальные. Исправление: round-robin выборки между `members`, `followers`, `friends` и `subscriptions` с сохранением последней обработанной relation в уже существующей SQLite. При `profile_samples=0` очередь корректно отключена без исключения.

### Подтверждённый false negative из-за неполного текста поста

Публикация Сергея Привалова [«Ещё один исторический объект области обретает новую жизнь»](https://vk.com/wall-43714477_1175) получила `maybe`, так как короткая подводка не содержала подробной истории. Повторное чтение оригинальной VK-записи показало, что в `copy_history` лежал исходный пост о кирхе Побетена в Романово: XIV век, новая кровля и пол, восстановленные стены, тяжёлая башенная конструкция и сохранённые остатки старинной росписи. Это сильная историческая опора; модель её не получила на вход.

Исправление в `prototype/vk_monitor.py` и Kaggle Notebook:

- префильтр, текстовый prompt и QA audit теперь учитывают bounded `copy_history` (до трёх исходных постов и ограниченного объёма текста);
- в candidate Preview сохраняются короткая подводка, текст исходного репоста и permalink исходного сообщения, а происхождение текста остаётся явным;
- только high-confidence `keep` попадает в SQLite; полный текст всех решений остаётся временным calibration audit, не постоянной копией стены.

### Точная граница для vision

OpenCode Console на 23.12.2026 перечисляет бесплатные `opencode/mimo-v2.6-flash-free` и `opencode/nemotron-3.5-super-vl-free`; CLI официально поддерживает `opencode run --file`. Но поддержка фото не гарантирована только по каталогу: в issue #72062 автор сообщил об `unsupported_media` у нескольких free vision моделей (включая эти две), а maintainer затем сообщил, что не смог воспроизвести это на Linux и успешно описал тестовое фото; issue закрыт как not planned. Это указывает на непостоянное поведение конкретного маршрута/среды, а не на доказанную постоянную поломку. Поэтому vision — необязательная попытка после текстового triage, с fallback к исходному текстовому решению.

Правила текущей реализации:

1. Публикация без текста и без текстового описания вложения не отправляется в OpenCode только ради фото. Для неё остаётся ID-level `prefilter_excluded`; никаких изображений по таким записям не загружаем.
2. OpenCode может запросить visual review только для `identify_site`, `read_inscription`, `inspect_document` или `architectural_detail`, когда текст уже содержит региональный исторический контекст, исторический якорь хотя бы уровня `plausible` и commentability не ниже `medium`.
3. Реализация ограничена одним статичным фото из VK CDN на пост; видео/аудио не передаются. Проверяется разрешённый CDN-host, MIME type и размер файла до 3 MiB. За один run визуально проверяется не более двух постов.
4. Первая необязательная модель — MiMo V2.6 Flash Free; Nemotron 3.5 Super VL Free используется как ограниченная альтернатива при явном отказе `unsupported_media`. При quota/timeout/любой иной недоступности сохраняется исходное текстовое решение; весь run и VK crawler продолжаются.
5. Изображение само по себе не датирует здание и не доказывает его происхождение. Визуальный этап ценен только конкретной зацепкой, которая помогает сформулировать поиск/проверку в РКБ: опознанный объект, читаемая надпись или уникальная деталь. Обычная фотография фасада без идентификатора не повышает confidence.

Полный per-run audit v8 позволил разделить безопасные исключения от сомнительных `maybe`: например, пустой репост/фото и короткий ролик без исторического текста не должны инициировать vision; прогулка по Марауненхофу или экскурсия по Правдинску/Железнодорожному может заслужить дополнительную визуальную проверку только при конкретном textual anchor и содержательной фотографии.

## 6. Ограничения времени crawler

Один запуск ограничен фиксированной партией и верхней границей inference, а не размером реестра:

| Участок | Максимум за один run |
|---|---:|
| Стеновые источники из постоянного реестра | 20 (ротация групп и личных профилей) |
| Новых постов на одну стену | 1 |
| Новых страниц discovery | 4 по 25 ID каждая |
| Новых найденных профилей/сообществ для sample и source decision | 4 |
| Постов в одном sample нового источника | 5 |
| OpenCode triage-вызовов для стен | 20 |
| OpenCode triage-вызовов для новых источников | 4 |
| **Максимум OpenCode triage-вызовов** | **24** |
| VK read requests | 60 |
| Пауза между VK-запросами | 2,0–4,5 секунды |

Сообщества расширяются через небольшие страницы доступного публичного списка участников: 25 ID на страницу и не более четырёх discovery pages за запуск. Полный список сообщества не обходится. Для личных профилей используются доступные публичные followers, friends и subscriptions. Порядок ротации чередует сообщества с профилями; discovery чередует members/followers/friends/subscriptions, чтобы одна большая категория не вытесняла остальные.

Повторы ограничиваются текущей SQLite: уникальными source ID, `seen_profiles`, курсорами по паре root/relation, `discovery_hits` и `scan_marks(owner_id, post_id)`. Один и тот же найденный профиль хранится один раз, но все пути обнаружения можно сохранить. Повторный запуск не должен снова вызывать OpenCode для уже отмеченного поста. При VK 6/9/429 не менять token, не повторять запрос и не запускать параллельный crawler для обхода ограничения.



## 7.1. Live submission v9 — 23.12.2026

- Kaggle generic kernel `zigomaro/rkb-vk-comments-monitor`, kernel ID `154177798`, Version #9 принят; run ID `rkb-vk-comments-monitor-2612230009b7a751`.
- Private input Datasets: `zigomaro/rkb-vk-comments-secret-2612230009b7a751`, `zigomaro/rkb-vk-comments-key-2612230009b7a751`, `zigomaro/rkb-vk-comments-state-2612230009b7a751`. Все три подтвердили ожидаемые файлы.
- Checkpoint источник: v8 SQLite `artifacts/codex/kaggle/rkb-comment/rkb-vk-comments-monitor-261222231936df33/output/vk-monitor.sqlite3`, 471040 bytes. До отправки подтверждены SQLite counts: sources=210, posts=27, candidate_queue=27, scan_marks=67, effects=27, comment_threads=0, comment_replies=0.
- Точная загрузка: Notebook blob SHA `809b0248ad0043c2c3554c039c993ef5258f96ae`; embedded source commit `4549c0165468e9d7a10664acde7c03b20b6d5d66`. OpenCode API key и dedicated VK session присутствовали; значения секретов не раскрывались.
- Run #9 перешёл `QUEUED → RUNNING → ERROR`. В Kaggle log точный traceback: `NameError: name 'Portfolio' is not defined` в cell In [4] при создании `store`. Причина: embedded cell `rkb-embedded-sources` определяла `COMMENT_QUALITY_SOURCE`/`VK_MONITOR_SOURCE` как строки, но не исполняла их и не экспортировала symbols. OpenCode v2.6.7 установился и VK session loaded, однако VK wall requests не начались.
- После terminal state проверить audit v9 целиком: post decisions включая `copy_history`, relation distribution source samples, visual requests/results/unavailable counters, inherited Preview vs new keep, SQLite readback, no comments/posts sent.

## 7.2. Причина ошибки v9 и correction в Notebook — 23.12.2026

### Точная ошибка

Kaggle v9 действительно начал исполняться после очереди: OpenCode v2.6.7 установился, dedicated VK session загрузилась, но papermill завершил `ERROR` на cell In [4] с `NameError: name 'Portfolio' is not defined`. Проблема была до первого VK API вызова и не связана с OpenCode inference, изображениями, free-tier quota или VK rate limit.

Embedded cell `rkb-embedded-sources` содержала `COMMENT_QUALITY_SOURCE` и `VK_MONITOR_SOURCE` как строки и печатала их hash, но не исполняла. В ячейке цикла следующий код обращался к `Portfolio`, которого в global namespace не существовало.

### Исправление

В embedded cell добавлено:

1. Создание `types.ModuleType` для `comment_quality` и `vk_monitor` и регистрация в `sys.modules`.
2. Исполнение exact embedded source через `exec(compile(...))` в отдельном `__dict__`. Это сохраняет совместимость с `from __future__ import annotations` и относительным/резервным импортом `comment_quality`.
3. Экспорт API модуля в Notebook globals; обязательное наличие `Portfolio`, `VKReader`, `run_preview_cycle` и `collect_wall` проверяется прямо при выполнении cell, до загрузки/анализа стены.
4. Regression test не просто ищет embedded source, а исполняет саму cell в чистом namespace и проверяет четыре runtime symbols.

Независимый readback SQLite v9 совпал с checkpoint v8 по таблицам и счётчикам: sources=210, posts=27, candidate_queue=27, scan_marks=67, effects=27, comment_threads=0, comment_replies=0. Ошибка произошла до VK requests; реальных comment/post writes не было. Выгружены только SQLite и Kaggle log; receipt/outbox/audit отсутствуют.

Изолированная локальная проверка после исправления: **81/81 tests passed**. Это локальная проверка нового Notebook wiring, не live Kaggle acceptance.

## 7.3. Kaggle Version #10 submission — 23.12.2026

- Generic kernel `zigomaro/rkb-vk-comments-monitor`, kernel ID `154177798`, **Version #10** принят Kaggle.
- Run ID: `rkb-vk-comments-monitor-26122300221f71d7`; последний poll возвращал `QUEUED`, failure_message empty. Launcher остаётся на одном run, дубликат не создавался.
- Точный Notebook blob: `806598003e6fef68baae2037c450dcad998dc8ab`; module commit внутри: `4c50824d1f5f314307da8e662745127c87097e11`.
- Private inputs готовы: `zigomaro/rkb-vk-comments-secret-26122300221f71d7`, `zigomaro/rkb-vk-comments-key-26122300221f71d7`, `zigomaro/rkb-vk-comments-state-26122300221f71d7`.
- Checkpoint state: 471040 bytes, взят из v9 error output, чья SQLite была проверена byte-identical v8 (SHA256 `77569a519b99b67baecb6f3dd1d34dbf7a23f5223c3ac757f82519e7f284c9b3`). Предварительные counts: 210 sources, 27 posts, 27 candidate queue, 67 scan marks, 27 effects, 0 threads/replies.
- Перед Kaggle submit исполнили embedded cell в изолированном namespace; она экспортировала `Portfolio`, `VKReader`, `run_preview_cycle`, `collect_wall`. Launcher и все Notebook code cells compiled; Git blob SHA совпал.
- Это подтверждает submission и preflight, но не runtime execution. После перехода в RUNNING сначала проверить Kaggle log на `runtime_api_loaded=true`, затем OpenCode/VK progress. Terminal audit должен отдельно подтвердить copy_history, source sample rotation, visual review counters, old vs new Preview, DB readback and no writes.

## 7. Статус реализации и проверок

В PR #1 обновлены `prototype/vk_monitor.py`, общий Kaggle Notebook, tests. Текущие изменения локально проверены на изолированной копии исходников из этой ветки: **81/81 тестов passed**, включая фактическое исполнение embedded cell и экспорт runtime API. Live Kaggle v8 успешно разобран. Kaggle v9 завершился `ERROR` из-за отсутствующего выполнения embedded module source; SQLite осталась равна checkpoint v8, VK requests не начались. Исправление проверено новым wiring test. Kaggle Version #10 загружена, run `rkb-vk-comments-monitor-26122300221f71d7`, last known status `QUEUED`, no failure. Runtime acceptance пока не засчитана.

Не выполнялось: RKB fact-check всех семи сохранённых v7 keep, live sampling личного профиля, Dataset checkpoint round-trip, чтение реальных reply threads, публикация VK-комментариев/постов, production rollout и расписание. Не считать PR, локальные тесты или v7 partial run доказательством этих функций.
