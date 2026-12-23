# One-off Preview: RKB VK source monitor

Этот файл описывает текущий отладочный запуск, а не постоянно действующее расписание. Первый запуск — чтение напрямую из VK внутри приватного Kaggle Notebook; публикаций и комментариев VK нет.

## Источник оригинала

- Один общий приватный Notebook `rkb-vk-comments-monitor` принимает массив источников `sources`: сообществ и публичных личных профилей. Для каждого screen_name вызывается `utils.resolveScreenName`; затем `groups.getById` / `users.get` и `wall.get` внутри Kaggle. ID Notebook не включает имя паблика или профиля.
- Первый live calibration source — публичное сообщество `eto_koenig`; это конфигурация текущего запуска, а не ограничение архитектуры.
- Используется только постоянная сессия `VK_USER_TOKEN_RKB_COMMENTS` из защищённого RKB окружения. Не использовать вместо неё generic `VK_USER_TOKEN` или `VK_SERVICE_TOKEN`.
- Текст каждого поста используется в памяти Kaggle. Сначала мягкий deterministic prefilter, затем OpenCode v2 inference внутри Kaggle. В постоянной SQLite/Preview записываются только high-confidence `keep` по UR-025. `maybe`, `exclude` и prefilter rejects представлены только минимальной ID-level scan mark; исходный текст не хранится в SQLite. Во время калибровки все категории решений дополнительно попадают в отдельный per-run `triage-audit.json` вместе с оригинальным текстом, текстовыми описаниями вложений, source, permalink и полным triage rationale. Это временный QA-артефакт запуска; перед production full audit export отключается. Media-only не превращаются в выводы о содержимом по ID/названию вложения.
- Секрет хранится только в зашифрованном split-dataset payload, смонтированном как Kaggle input. Не печатать токен, cookies или расшифрованный payload и не помещать его в notebook output.


## Фактический live run v6 — 22.12.2026

- Run `rkb-vk-monitor-20261222T212140Z`, kernel version 6, status `COMPLETE`; OpenCode v2.6.7 / `opencode/big-pickle` исполнялся внутри Kaggle.
- 30 новых записей источника: 1 исключена пустым prefilter, 29 оценены OpenCode, 18 keep / 2 maybe / 9 exclude; shortlist 20.
- SQLite independent readback подтверждает `posts=20`, `candidate_queue=20`, `runs=1`; Preview IDs и SQLite IDs совпадают, excluded records отсутствуют.
- Четыре из 20 записей имеют пустой `original_text`, но содержат VK video-description в refs вложений. Это не означает, что само видео просмотрено. Перед комментированием нужен media review; при недоступности — abstain.
- Artifacts: `artifacts/codex/kaggle/rkb-comment/rkb-vk-comments-monitor-26122221201b4a96/`.

## Калибровка v7 — 23.12.2026

- Kaggle version 7 / run `rkb-vk-monitor-20261222T221820Z` завершился `Failed` на OpenCode `provider.free-limit` / HTTP 429; `retryAfterMs=3771000`. VK-запросы не были причиной остановки.
- Все 47 scan marks восстановлены из частично сохранённой SQLite и проверены по оригинальным публичным VK-стенам: 7 keep, 12 maybe, 21 exclude, 7 prefilter_excluded. Один достоверный false negative — музейный анонс выставки о первых переселенцах Калининградской области; промпт и deterministic markers скорректированы.
- В текущей ветке Notebook создаёт полный per-run `triage-audit.json` для постов всех категорий и source samples. Это требование к калибровочным запускам; пока новый Notebook не загружен и не принят live в Kaggle.
- Crawler budgets: 20 wall sources/run, один пост/source, 4 discovery pages по 25 ID, до 4 source samples по 5 posts; максимум 24 OpenCode triage calls, 60 VK requests и jitter 2,0–4,5 s. Discovery использует публичные members для сообществ и followers/friends/subscriptions для профилей, с round-robin и глобальной дедупликацией.

## Получение Preview из Kaggle

1. Запустить приватный Notebook вручную, одноразово; расписание пока не создавать.
2. Убедиться, что Kaggle run завершился как `complete` или `partial` и создал `preview-outbox.json`, `run-receipt.json`, SQLite checkpoint и, пока идёт калибровка, `triage-audit.json`. У `failed` без receipt нельзя считать обработку завершённой; прочитать точный Kaggle session log и проверить частично сохранённую SQLite.
3. Получить `preview-outbox.json` через подключённое Kaggle действие `download_notebook_output`. В калибровочной фазе получить и `triage-audit.json`; не скачивать основную SQLite в ChatGPT и не использовать поисковые snippets вместо original text.
4. В ответе Kaggle должны быть `run_id`, статус, wall source/page/post counts, prefilter exclusions, OpenCode decisions по всем категориям, discovery pages/samples, число high-confidence keep, фактические версии OpenCode CLI/model и `vk_session_used=VK_USER_TOKEN_RKB_COMMENTS`. Для `partial` обязательно фиксировать `stop_reason` и `retry_after_ms`, если провайдер их вернул. Само значение сессии не выводится.
5. Запуск и чтение логов/статуса выполнять через DevCoveer API из workspace РКБ по существующему проектному механизму; не использовать Kaggle app connector как альтернативный путь. При `ERROR` читать exact session log этой версии и исправлять причину, а не останавливаться на факте push/queue.


## OpenCode: каталог, лимиты и fallback

Список фактически доступных моделей нужно получать **внутри того же Kaggle runtime и под тем же `OPENCODE_API_KEY`**, с которым работает Notebook. После установки OpenCode CLI выполнить key-bound `GET https://opencode.ai/inference/v1/models` (либо workspace-aware `/console/api/v1/models`, если есть право Models: Read). В inventory оставлять только безопасные поля: model ID/name, provider, type/modalities, input price и variants. Ключ, headers и secret payload не логировать. Подробный перечень публичных и DevCoveer-кандидатов, их происхождение и ограничения: [OpenCode free-model inventory](docs/operations/OPENCODE_FREE_MODEL_INVENTORY.md).

Для triage допускаются только доступные workspace chat-модели с текстовым input и нулевой входной ценой OpenCode provider. Публичный каталог и старая установка DevCoveer — источники кандидатов, не доказательство того, что модель доступна в этой Kaggle-сессии.

При `provider_free_limit` у основной модели не объявлять пост исключённым, не повторять тот же вызов в цикле и не принимать это за VK failure. Следующий вариант может быть использован только после runtime inventory и ограниченного реального text-inference smoke test. В audit/receipt фиксировать точный model ID, variant и статус каждого вызова. Все успешные ответы проходят обычную schema validation и неизменённый high-confidence gate; full audit всех решений остаётся обязательным по UR-027.

Если все доступные модели отказали или runtime inventory недоступен, run остаётся `partial`; незавершённый пост не получает scan mark и должен быть перечитан следующим циклом. Ошибка quota одной модели не доказывает независимость квот остальных: проверять это нужно последовательным запросом под тем же Kaggle key. Модели, перечисленные только как vision candidates (включая MiMo/Nemotron Super VL), не считаются text fallback без отдельного текстового вызова. Сам факт успешного вызова не является оценкой качества рассуждения.

**Текущий статус:** Kaggle #10 работал только с `opencode/big-pickle`; альтернативные модели там не вызывались. В текущей ветке Notebook добавлены key-bound inventory через OpenCode API, сохранение `opencode-model-inventory.json`, переход к следующей доступной free text chat model только при `provider_free_limit`, фиксация попыток и model provenance в receipt/audit. Это изменение исходников, а не live acceptance: до следующего Kaggle run нельзя утверждать, что список получен, fallback сработал или альтернатива качественна. Подробности: [OpenCode free-model inventory](docs/operations/OPENCODE_FREE_MODEL_INVENTORY.md).

## DevCoveer launch path and evidence

This project launches Kaggle **through the existing RKB DevCoveer workspace**, not through the Kaggle connector in ChatGPT.

- DevCoveer project: `regional-knowledge-base`, workspace `/home/dev/projects/regional-knowledge-base`.
- Use the existing RKB launcher and official Kaggle Python SDK/CLI. Preserve the private kernel identity `zigomaro/rkb-vk-comments-monitor`; upload a new version of that same kernel rather than creating a second notebook slug.
- The existing launcher loads `KAGGLE_RKB_USERNAME` and `KAGGLE_RKB_KEY` from `/home/dev/.env`; the dedicated VK session is `VK_USER_TOKEN_RKB_COMMENTS`; the OpenCode key is taken from the protected RKB/local OpenCode auth source. Never print or copy credential values into logs, Git, Notebook output or reports.
- Before a run, read the current RKB workspace `AGENTS.md`, `.agents/skills/kaggle-warm-debugging/SKILL.md`, and the skill references for RKB profile, lifecycle and evidence. Also follow the repo-level [AGENTS.md](../../AGENTS.md).
- Reconcile the exact kernel/version state and previous launcher receipt before starting. Never create a duplicate while a prior version is queued/running or its outcome is uncertain. After launch, read the exact version to terminal, then use the existing launcher to download that version's output manifest, log, receipt, audit, preview and SQLite checkpoint.
- Kaggle kernel status `COMPLETE` and monitor receipt status `partial` are not contradictory: the former means the notebook process terminated successfully; the latter means the monitoring/crawler stages intentionally stopped early.

A previous ChatGPT Kaggle-connector permission error is **not** a project access blocker. The valid RKB route uses DevCoveer and its configured Kaggle CLI/SDK credentials. Do not retry through the Kaggle connector or invent another credential/launch path.

## Per-run progress metrics (UR-029)

Every receipt must expose numeric values, including explicit zeros, for the current run and the before/after state where applicable. Keep these groups separate.

| Group | Required fields / interpretation |
|---|---|
| Configured and monitored roster | `guide_registry_communities_configured`, `guide_registry_profiles_configured`; `monitored_communities_total`, `monitored_profiles_total`, plus `*_total_after` |
| Monitored batch | `monitor_communities_selected`, `monitor_profiles_selected`, `monitor_communities_scanned`, `monitor_profiles_scanned`, and blocked counts |
| Crawler inventory | `crawler_communities_total`, `crawler_profiles_total`, new unique discoveries `crawler_communities_added`, `crawler_profiles_added`, before/after pending counts |
| Crawler roots/pages | `crawler_*_root_pages_attempted/scanned/blocked` split by community/profile, overall discovery pages and VK request count |
| Posts from monitored walls | `wall_items_fetched`, `new_posts_seen`, `wall_items_skipped`, `prefilter_passed`, `prefilter_excluded`, and `posts_fetched_total` |
| OpenCode post triage | `opencode_attempted`, `opencode_assessed`, model decisions `opencode_keep`, `opencode_maybe`, `opencode_decision_excluded`; gate outcomes `high_confidence_gate_passed/rejected`; downstream non-shortlist `opencode_excluded`; `opencode_triage_errors`, `shortlisted_posts_saved` |
| Crawler source analysis | sample attempts/completions, sampled posts, sample blocked/errors, source-triage attempts/assessments/errors, include/review/exclude/blocked, all split by community/profile |
| Candidate state | `candidate_queue_pending_before`, `candidate_rows_enqueued`, `candidate_queue_pending_after` (after triage, before Preview claim), `candidate_queue_claimed_in_run`, `candidate_queue_claim_status`, `candidate_queue_pending_after_claim`; crawler backlog before and after |
| OpenCode physical usage | actual attempts, successful requests, quota rejections and errors by model and task class (post/source/vision); preserve exact model IDs and attempt outcomes in the receipt |

| Stop, retry and VK I/O | explicit `stop_reason`, `stop_stage`, `retry_after_ms` (null when provider gave no retry interval), numeric `vk_requests_count`, boolean `vk_requests_made`, `vk_rate_limited`, `errors`, monitor receipt status |



**Shared-quota phase order (current experiment):** run up to four crawler discovery pages, then up to ten crawler source-sample decisions, then up to 28 monitored-wall post decisions. This is deterministic priority ordering inside the existing cycle, not a hard reservation of provider quota. A provider stop in the crawler phase preserves already discovered IDs and skips the later monitor phase. A provider stop in the monitor phase occurs after crawler sampling has had its opportunity. Always report the actual `stop_stage`.

Definitions matter:
- “Crawler total” is the count of unique discovered entities in the crawler registry, split by signed owner ID (negative = community; positive = personal profile). It is not the number of root sources whose public lists were scanned. Root/page counts are separate.
- A discovered entity may exist in crawler history and later also be part of the permanent monitored roster. Those are different stages; do not combine them into one count.
- Crawler sample posts are reported separately from monitored wall posts. Add them only in the explicitly named `posts_fetched_total`.
- OpenCode `keep` is the model's decision, not a saved candidate. `shortlisted_posts_saved` is counted only after the current high-confidence gate.
- `opencode_decision_excluded` is the model's literal `exclude` decision. `high_confidence_gate_rejected` counts a model `keep` that failed the downstream gate; `opencode_excluded` retains the historical downstream meaning “not shortlisted” and may therefore overlap with `opencode_keep`. Read the explicit decision/gate counters for mutually exclusive model outcomes.
- `vk_requests_count` is the exact number of VK API request attempts counted by the run's VKReader; `vk_requests_made` is only a boolean. Never infer the count from posts/pages or change the boolean into a numeric value.
- Logical decisions and physical model requests are different: one logical decision can generate several provider attempts during model fallback. Never label logical decisions as API request count.
- The queue is a two-phase handoff. `candidate_queue_pending_after` is measured after classification/enqueue but before the notebook calls `claim_pending_candidates`. The Preview cell then claims/reserves selected rows; report `candidate_queue_claimed_in_run` and `candidate_queue_pending_after_claim` separately. A database read taken after this later claim can legitimately show zero pending rows and newly claimed candidates; it does not contradict the earlier metric.
- The claim phase can also release rows from an older claim whose lease has expired. In that case `candidate_queue_pending_after_claim` may be greater than `candidate_queue_pending_after`: the latter is measured before the Preview claim/lease cleanup, while the former is after it. Reconcile this with `candidate_claims.status='expired'`, the prior request_key/lease_until, and the affected queue rows; do not treat the increase as new candidates or lost data.
- `crawler_*_sources_included/reviewed/excluded/blocked` are decisions/access outcomes for sampled entities, split by their signed VK owner type. `crawler_*_root_pages_blocked` is separate: it reports a blocked discovery root/page, not a sampled entity. Likewise sample attempts, completed samples, blocked samples, sample errors and sample posts are separate quantities.
- `stop_stage` identifies the stage that actually stopped (monitor wall triage, crawler discovery or crawler source sampling). A provider quota stop may still permit read-only discovery pages to advance; it does not mean source sampling ran. For a normal finish use `stop_reason=completed`, `stop_stage=cycle_complete`; if nonfatal errors occurred use `completed_with_errors`. Keep `retry_after_ms` null when absent rather than inventing an estimate.

- Zeros are valid but must be explainable by an empty queue, no new posts, blocked source, quota stop, request budget or a stage not reached. Do not fabricate activity or force every metric to be non-zero in a single run.

## Initial empirical budget — experiment 1

Observed receipts provide a starting point, not a universal quota guarantee:

- v7 completed 39 successful `big-pickle` post assessments before the next request returned `provider.free-limit` with `retryAfterMs=3771000`.
- v8 completed 19 post assessments plus 3 crawler source decisions (22 logical text decisions) without a quota stop.
- v10 completed zero triage decisions because the first post request hit the prior `big-pickle` quota state. It is not evidence that the per-run capacity is zero.

Initial split for the next calibration iteration: **up to 28 monitored wall/source slots** (one new post per source, so no more than 28 logical post decisions) and **up to 10 crawler source samples** (no more than 10 logical source decisions). Keep the existing 4 discovery pages. With the existing sample flow this estimates up to 28 wall reads + 4 discovery reads + 20 profile/group-and-wall sample reads = 52 VK requests, within the current 60-request ceiling.

**Important scheduling caveat:** these are upper bounds, not protected reservations. The current execution order is monitored walls first, discovery pages second, crawler source-sample triage last. If OpenCode raises a stop during monitored triage, discovery pages still advance and new IDs can enter the crawler backlog, but source-sample triage is skipped for this run. Therefore 28/10 does not yet guarantee that both model-driven streams get decisions before the quota is exhausted. v11 is the first live run that will show whether the split works with the current fallback. This caveat must be considered when interpreting zeros and deciding the next iteration's ordering/fair-share policy.

This is an experimental split. Prefilter rejects and blocked samples can make actual model usage lower; fallback can make physical requests higher than logical decisions; optional vision calls are measured separately. After each real run, compare per-task and per-model requests, successful decisions, quota stops, shortlisted posts, source inclusions and crawler backlog. Adjust only from those receipts over successive iterations, not from assumptions. No production guarantee is claimed.


## Аудит всех решений во время калибровки

В калибровочной фазе ChatGPT обязан просматривать **все строки** `triage-audit.json`, а не только high-confidence Preview:

1. `keep`: проверять, что есть конкретный исторический anchor и что комментарий может добавить новый факт/контекст.
2. `maybe`: искать missed positives — например, музейные/архивные анонсы с конкретной регионально-исторической темой, краткие тексты и неявные топонимы. Для неоднозначности из-за фото/видео не домысливать медиа.
3. `exclude`: проверять, не отрезан ли подходящий исторический сюжет; фиксировать ложные исключения отдельно от верных.
4. `prefilter_excluded`: сверять с оригиналом, что у него действительно нет ни текста, ни вложений. Никакой ключевой термин не должен быть жёстким фильтром сам по себе.
5. `source_samples`: проверять решения `include/review/exclude` по доступным пяти постам и контексту источника, не включать источник только по числу подписчиков/названию.

После каждого калибровочного запуска записывать false positives/false negatives и конкретные примеры, затем менять deterministic markers, prompt или cap only where evidence justifies it; добавлять regression test на каждый найденный тип ошибки. В production full audit export отключается — это не постоянный архив VK.

## Работа ChatGPT с каждым кандидатом

1. Для каждой shortlist-записи проверить `original_text`, `opencode_triage`, вложения и точный `permalink`. Это только тематический отбор OpenCode; он не доказывает историческую точность и не означает, что комментарий уместен. Для первичной проверки не делать повторный read через VibePublish.
2. Если `original_text` пустой или запись имеет статус media-only/empty, не придумывать содержание по ID/названию вложения и не писать комментарий. Сначала требуется отдельная возможность реально просмотреть/получить медиа; иначе `abstain` с причиной `source_content_unavailable`.
3. Разобрать конкретные утверждения исходного текста. Не приписывать автору утверждений, которых он не делал.
4. Искать РКБ по каждому релевантному утверждению; открывать полные passages/страницы, сохранять автора, название, год, печатную страницу и границы доказательства.
5. Выбрать полезную стратегию: добавить факт, уточнить хронологию, дать контекст, сопоставить версии, аккуратно поправить подтверждённое утверждение, задать точный вопрос или воздержаться.
6. Сначала доказательства, затем текст комментария. Не выдумывать факт ради комментария и не подменять отсутствие данных общими словами.
7. Применять [редакторский стандарт естественности и разнообразия](../research/comment-style-guide.md). Не повторять одинаковые начала и синтаксис; избегать нейросетевых клише, пустой похвалы, искусственных вступлений и одинакового ритма. Варьировать подачу по содержанию конкретного поста, а не механически чередовать шаблоны.
8. Возвращать inspectable Preview: permalink, суть evidence с библиографией/страницей, draft_comment или обоснованный abstain.

## Безопасность текущего этапа

- Только read-only VK run и Preview текстом.
- Не использовать VibePublish для чтения исходной стены: в текущей архитектуре это чтение внутри Kaggle напрямую через VK API.
- Не вызывать VibePublish write/comment/publish/engage.
- Не публиковать комментарии, не тестировать автоответы на replies.
- Не создавать повторный preview для уже зарезервированной пары owner_id + post_id.
- Не включать расписание или production режим.

## Разнообразие и анти-клише

Низкое качество нельзя компенсировать красивой фразой. Пустая похвала, универсальное начало, повтор первого оборота или почти дословный дубль требуют переписывания. Системный style-guard ловит очевидные шаблоны и повторения, но не доказывает «человеческое авторство»; финальная смысловая проверка делается по редакторскому стандарту.

## Как фиксировать реальную отладку

Отдельно фиксировать:
- Kaggle run receipt и факт чтения из VK внутри Kaggle;
- число реально возвращённых записей стены (не считать total count числом прочитанных);
- наличие полнотекстового original_text и permalink;
- ошибки/сессии VK по кодам, без значений токенов;
- OpenCode decisions по всем категориям (keep/maybe/exclude/prefilter), вручную проверенные false positives и false negatives, а также корректировки prefilter/prompt/thresholds;
- количество кандидатов с сильной РКБ-опорой, draft и abstain;
- тесты естественности: пропущенные клише, повторяющиеся начала, близкие дубли;
- отсутствие VK write effects в этом Preview запуске.

Нельзя считать все прочитанные wall items кандидатами. В Preview/candidate queue должны попасть только high-confidence `keep`, прошедшие strong historical-anchor и high-commentability gate. `maybe` и `exclude` не передаются в окна ChatGPT; в калибровке их полный текст доступен через временный `triage-audit.json`, а в production от них остаются только ID-level marks. Нельзя писать «прочитано 30 последовательных постов», если API вернул меньше 30 записей либо не подтверждено, что это исходный список постов без закреплённых/удалённых/недоступных элементов.
