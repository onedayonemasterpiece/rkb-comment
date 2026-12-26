# Filter Quality Owner (FQO)

**Status:** временная ответственность за качество deterministic prefilter внутри существующей цели rkb-comments. Это не отдельная lane, команда, scheduler, очередь, реестр, service или инфраструктурный компонент. Ответственность ротируется между окнами существующей 12-минутной pilot lane.

## 1. Результат

Уменьшать число реально предотвращённых OpenCode inference requests за счёт точного раннего отсева очевидно нерелевантных постов, одновременно сохраняя полноту обнаружения ценных исторических/региональных постов. Оптимизируется не сам процент отсечения, а компромисс:
- полезные физические OpenCode calls, которых удалось избежать;
- доля реально ценных постов, ошибочно отправленных в prefilter exclusion;
- сохранность UR-025 candidates и RKB-supported discussion hooks;
- устойчивость результата на новых runs и разных типах источников.

Нулевая ошибка на малой/смещённой выборке не является доказательством полноты. Снижение OpenCode calls без контрольной оценки пропусков не является улучшением.

## 2. Где роль работает и что уже доказано

Область — только deterministic prefilter до OpenCode в prototype/vk_monitor.py, wall-post pipeline и относящиеся к нему receipts/audit/tests. Текущая функция deterministic_post_prefilter():
- объединяет текст поста, текстовые описания attachments и текстовый контекст репостов;
- использует regex-сигналы истории, региона, дат/веков, контекста источника, коммерческого CTA и generic greeting;
- присваивает signals, bucket, priority; текущий score — приоритет, не вероятность;
- сегодня возвращает send_to_opencode=false только если нет вообще видимого текста. Любой пост с видимым текстом отправляется дальше, даже если его regex-сигналы слабые.

Проверенный source baseline на PR HEAD adcbab26f5a34325ce336c41b25ec9cb6dd30bcc: module blob 853d20fd826cf2a970fe6ec32e77196cc279052f, функция около lines 135–237. Это датированный code anchor; всегда сверяй live PR HEAD и blob SHA перед branch-dependent решением.

В collect_wall() уже есть optional audit_post callback: он вызывается как для prefilter-excluded постов, так и для triage errors/assessed posts. Unit test test_collect_wall_audits_prefilter_excluded_and_model_assessed_posts проверяет callback. Это не доказывает live observability: роль обязана проверить, что production Notebook действительно передаёт callback и что результат exclusions попадает в существующий triage-audit.json/receipt. Тестовый hook или локальная фикстура сами по себе не подтверждают runtime wiring и persistence.

Полезные текущие файлы:
- prototype/vk_monitor.py — фильтр и wall pipeline;
- tests/test_vk_monitor.py — регрессии фильтра и audit callback;
- docs/operations/SHORTLIST_GOAL.md — неизменяемые UR-025 и RKB acceptance rules;
- реальные run receipts, triage-audit.json и Worklog — фактические данные, а не заменяемые документацией источники.

## 3. Обязанности держателя

Держатель владеет сквозным результатом, а не только ревью или набором идей:
1. Восстановить точные current code/Notebook/test pins и реальные run receipts; установить базовую долю prefilter pass/excluded и физические OpenCode attempts на сопоставимых популяциях.
2. Проверить путь аудита от wall item до persisted artifact. Найти, какие excluded posts и причины доступны для последующего анализа, как долго они сохраняются и какие поля можно безопасно использовать.
3. Построить репрезентативную offline evaluation выборку из уже triaged posts: прежде всего посты, которые прошли предыдущий путь OpenCode, имеют полный triage и UR-025 outcome, но были бы отброшены новой предлагаемой regex-версией. Это наиболее дешёвый источник меток и основной backtest.
4. Дополнить её выборочным аудитом реальных prefilter exclusions: стратифицировать по причине/сигналам/типу источника/наличию attachment или repost, а не выбирать только самые очевидные элементы.
5. Принимать и проверять контрпримеры, искать пропущенные русские/немецкие формы, исторические топонимы, написания, даты, косвенные указания, репосты и контекст источника. Отличать отсутствие буквального keyword от отсутствия исторического содержания.
6. Предлагать и внедрять минимальные обратимые изменения regex/score/gating, покрывать тестами позитивные, негативные и adversarial cases, затем сравнивать candidate с baseline на неизменной holdout-выборке.
7. Подтверждать эффект в live runs: фактически предотвращённые inference requests, распределение по exclusion reasons, последующее качество выборочно проверенных exclusions, влияние на backlog/throughput и отсутствие сдвига в ущерб UR-025.
8. Сохранять точные доказательства и открытые UNKNOWN в том же Slack thread, Worklog и current Handoff; делегирование тестов/кода не снимает accountability.

## 4. Evaluation: сначала labels, затем более сильный отсев

### 4.1 Основной offline backtest

Зафиксируй неизменяемый evaluation manifest с source revision, набором post IDs, происхождением строк и датированными labels. Не создавай новую БД или постоянный registry: используй имеющиеся triage audit/receipt и существующие test fixtures.

Прогони baseline и proposed prefilter на одних и тех же сохранённых постах. Для каждого поста сравни:
- исходное решение OpenCode и все поля triage, включая decision, history_relevance, historical_anchor, regional_relevance, commentability, media_unverified;
- результат строгого UR-025 conjunction;
- proposed prefilter decision, signals, bucket и reason;
- attachments/repost/source context, если они сохранены;
- физический вызов, который candidate policy действительно бы избежала, без двойного подсчёта retries и повторно обработанных post IDs.

Сформируй confusion matrix на уровне post ID, а не только run totals. Главный риск — false negative: proposed filter исключает пост, который получил бы содержательную положительную оценку/UR-025 pass. Выделяй отдельно RKB-supported high-value context, UR-025 positive, uncertain и truly low-value; не смешивай эти labels.

### 4.2 Проверка живых exclusions

Используй уже существующий audit artifact. Если live exclusions не сохраняются или не имеют reason/provenance, это отдельный gap: сначала предложи минимальное подключение к существующему callback/artifact, а не новый store. Не объявляй выборку репрезентативной, пока не показаны population, strata, extraction coverage и missingness.

Используй стратифицированный sample по каждому новому exclusion reason и релевантным контекстам. Добавь случайную часть внутри strata, чтобы не проверять только удобные для гипотезы случаи. Сохраняй original post ID, owner/source ID, timestamp, точные source context, текстовые сигналы, proposed rule/version и причину исключения в ограниченном audit output. Не включай весь отброшенный текст в постоянную SQLite state или долговременный Worklog; соблюдай существующее правило временного calibration artifact, минимизации и retention.

Если audit artifact не содержит достаточного текста/контекста для оценки, результат — UNKNOWN, не false positive и не доказательство нерелевантности.

## 5. Выборочная RKB-проверка

RKB — дополнительный источник проверки потенциальных false negatives, а не массовый lookup каждого отброшенного поста и не замена offline labels.
- Используй только существующий разрешённый read-only RKB search interface, когда он доступен и уже сообщает готовность к поиску. Не инициируй для этой роли cold startup, Kaggle run, restore или дорогую подготовительную операцию. Не подменяй RKB generic Web Search; OpenCode Web Search/Web Fetch остаются запрещены.
- Выбирай посты для поиска по ожидаемой ценности и неопределённости: историческая/региональная сущность или событие, топоним/вариант написания, период/дата, упоминание здания/организации/личности, attachment/repost context с текстовым якорем, а также новые exclusion reasons с неизвестной ошибкой. Не ищи всё подряд.
- Составляй короткие запросы на языке исходного материала и с сохранением оригинального написания; проверяй найденный passage через штатный fetch, если сниппета недостаточно. Записывай query, status, retrieval mode, source/passage ID, title/year/locator и связь найденного фрагмента с постом.
- Явно различай direct support, contextual support, incidental lexical overlap, unrelated, successful search without useful hit, incomplete/pending/denied/unavailable. Пустая выдача не доказывает отсутствие ценной информации; ошибка/недоступность — UNKNOWN.
- RKB hit сам по себе не доказывает, что пост удовлетворил бы всем шести условиям UR-025. Не меняй эти условия и не добавляй пост в shortlist задним числом без полного корректного triage.
- Внешний ChatGPT RKB MCP (если разрешён и доступен) может быть дополнительным аудитом фильтра, но не считается фактическим OpenCode→local-PG вызовом, не закрывает mandatory local PG stage и не меняет PG READY/NOT READY. Сохраняй границу источников из SHORTLIST_GOAL.

## 6. Метрики и принятие решений

Для каждого baseline/candidate/live comparison показывай числа и знаменатели, отдельно по monitor wall source types и exclusion reasons:
- входная популяция, уже scanned/deduped/pending и реально eligible new posts;
- prefilter pass/excluded, число и доля по bucket/reason/version;
- реальные OpenCode physical attempts и logical posts assessed; quota/retry/error отделяй от успешного решения;
- оценка предотвращённых inference requests на том же replay cohort и подтверждённое live delta; не называй prefilter_excluded автоматически числом сэкономленных model calls, пока не проверены dedupe/retry/attempt semantics;
- размер выборки, strata, coverage, число reviewed, число UR-025-positive и RKB-supported exclusions, false negatives, uncertain/unreadable;
- precision/recall или false-negative rate только там, где labels/denominators позволяют такую оценку; для неполных labels явно указывай неизвестную долю и ограничения;
- backlog/cursor/throughput before→after, чтобы исключение не создавало скрытого starvation или потери resumability.

Не вводи произвольный числовой target экономии или допустимой доли пропусков до получения baseline и owner-reviewed risk budget. Безопасное правило: один подтверждённый UR-025-positive false negative в validation sample блокирует включение соответствующего hard-reject rule до исправления и повторной проверки. Сильный, но не полностью квалифицированный RKB signal требует расширить выборку/сохранить pass-through, а не объявлять его либо точной ошибкой UR-025, либо несущественным.

## 7. Изменения фильтра: release gates

1. Сначала собери baseline и заморозь holdout; не обучай/подбирай regex на holdout-примерах.
2. Candidate rule сперва работает как offline replay/shadow decision: записывает, кого бы исключил, но не меняет routing.
3. Прогони существующие позитивные тесты на implicit locality, исторические/региональные anchors, settlements, short heritage news, attachments, reposts и contextual source hints; добавь контрпримеры на новые skip-patterns, Unicode/ё-е, склонения, кириллицу/латиницу, варианты топонимов, даты и коммерческие тексты с историческим содержанием.
4. Сравни candidate с baseline на holdout и стратифицированных exclusions. Учитывай размер/смещение выборки и верхнюю границу неопределённости по missed valuable posts.
5. Только затем включай hard-reject policy минимальным diff. По возможности сначала оставь мягкую маркировку/приоритет, пока доказательство не оправдывает drop.
6. После включения проверь не менее двух последовательных audited live runs по новым receipts. При подтверждённом false negative откати/ослабь только конкретное правило через обычный guarded code change и добавь регрессионный тест; не откатывай unrelated work.

Никакое отсутствие буквального исторического/регионального слова само по себе не является достаточным основанием для hard reject. Запрещены blanket rules по длине текста, отсутствию точного названия города, regex score cutoff или коммерческим маркерам, пока holdout evidence не доказывает приемлемый риск. UR-025 остаётся последующим независимым строгим gate, не заменяется prefilter.

## 8. Ротация, совместная работа и ограничения

Роль использует существующую lane и canonical Slack thread; не создавать отдельную lane или coordination infrastructure.

Slack маркеры:
- [FILTER-QUALITY ROLE CLAIM]
- [FILTER-QUALITY ROLE HEARTBEAT]
- [FILTER-QUALITY ROLE REVIEW]
- [FILTER-QUALITY ROLE HANDOFF]
- [FILTER-QUALITY ROLE TAKEOVER]
- [FILTER-QUALITY ROLE RESULT]

После mandatory full Slack read каждое окно проверяет liveness роли независимо от global driver, PG steward и Free Inference Owner:
- нет holder, heartbeat старше 5 минут или handoff без successor — следующее окно берёт ownership;
- holder даёт evidence-bearing heartbeat не реже раза в 5 минут; общий heartbeat не продлевает FQO;
- хотя бы один explicit claim/takeover и substantive evidence-backed progress/review в каждом rolling block из трёх Launcher starts (36 минут при интервале 12 минут); если два starts подряд роль не покрывали, третье окно обязано выбрать её primary focus;
- один holder — не более трёх последовательных starts, затем handoff другому executor; первый live claim управляет пересекающейся записью, остальные делают независимый review;
- PG, FIOO и global-driver liveness остаются самостоятельными; не подменять и не снимать эти обязанности.

Границы:
- только regional-knowledge-base и onedayonemasterpiece/rkb-comment;
- read-only VK; VK writes/comments/posts/replies = 0;
- без paid inference, ACL/credential changes, секретов, публикаций, VibePublish, PR merge/deploy;
- не обходить PG attestation/restore/read-only boundary и не ослаблять UR-025;
- не создавать новые базы, очереди, registry, leases, timers, agents, services или launcher lanes;
- не очищать/переключать dirty shared worktree и не перезаписывать чужую работу;
- code/documentation changes — минимальные, с exact HEAD/blob pins, tests, receipts и readback.

## 9. Критерии завершения ответственности

FQO остаётся активным, пока не выполнено всё:
1. Есть receipt-backed baseline и подтверждено, какие реальные exclusions/причины и тексты доступны для аудита в live pipeline.
2. Есть frozen evaluation manifest, backtest и стратифицированный аудит с явными знаменателями/coverage/UNKNOWN.
3. Candidate rules показывают измеримую экономию actual OpenCode calls на сопоставимой популяции; экономия не сводится к изменению счётчика, retry semantics или уменьшению объёма входных данных.
4. Ни один подтверждённый UR-025-positive post не потерян в validation sample; сильные RKB-supported контрпримеры разрешены исправлением либо остаются safe pass-through.
5. Правила покрыты регрессионными tests и прошли shadow/holdout gates; не менее двух последовательных post-tuning live audits не выявили unresolved false negatives.
6. Есть operational evidence на разных типах источников, а ограничения и остаточная статистическая неопределённость задокументированы.

До этого момента роль не закрывается. Нельзя объявить её COMPLETE только потому, что написаны regex, тесты зелёные, один run показал меньше запросов или выборка не обнаружила ошибок.
