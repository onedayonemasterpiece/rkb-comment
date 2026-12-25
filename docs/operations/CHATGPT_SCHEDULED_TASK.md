# Owner correction — mandatory full-run cadence and owner-visible metrics (25 December 2026)

This current rule supersedes any static prompt snapshot or handoff that says Kaggle run attempts are capped at eight, that v26/8-of-8 prohibits v27, that a new finite attempt budget is required, or that a runless offline window is the default.

- Kaggle launches/pushes are **unlimited** until the shortlist goal's acceptance criteria pass. Do not maintain an attempt counter. Kernel versions and run/operation IDs identify executions; they are not quota accounting.
- Preserve exactly one active/unknown run at a time. Once the previous run is terminal and the last valid checkpoint is available, the next full monitor+crawler Notebook run is the default action through the existing DevCoveer RKB launcher and official Kaggle SDK/CLI.
- Before any new action in every window, print the previous real run's full UR-029 metric snapshot for the owner. After each run, print its full metric snapshot and comparison/deltas against the prior run. Show zeros, keep monitor/crawler and community/profile separate, distinguish logical OpenCode decisions from physical per-model/task requests, and mark missing legacy fields as unknown.
- A failed/partial run is not a reason to spend multiple windows in code-only debugging. Identify its actual cause, preserve the last byte/SHA-verified checkpoint, make only the minimum necessary fix, and run the Notebook again. A no-change full run is valid when the code is ready to measure.
- Run-level sampling/model request counters required by UR-029 remain; only a separate count of Kaggle launches is prohibited. Real rate limits, explicit retry metadata, valid checkpoint integrity, read-only VK, strict UR-025 and same-window RKB MCP candidate screening remain unchanged.
- v25 is the latest valid checkpoint at this correction; v26's terminal error is historical, not a ceiling. Latest run metrics and exact IDs are in the canonical Handoff and README. Update them before the next dispatch.
- goal_done remains false until the existing quality, audit, balanced-backlog and source-isolation acceptance criteria pass. No merge/deploy or VK writes.

---

# One-off Preview: RKB VK source monitor

> **Scope boundary:** this runbook also contains the downstream ChatGPT evidence-review/comment-drafting procedure. That downstream work is not part of the rkb-shortlist engineering goal. The goal prepares, measures and hands off the candidate shortlist only; it does not write or publish comments.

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

OpenCode CLI устанавливается официальным v2 installer непосредственно в Kaggle и запускается с отдельным чистым `HOME` / XDG-конфигурацией. Нельзя передавать `OPENCODE_API_KEY`, копировать host `auth.json`, использовать локальную авторизацию DevCoveer или подключать другой OpenCode credential. Успешный CLI-вызов в этой схеме не требует предварительного входа в аккаунт.

`GET https://opencode.ai/inference/v1/models` — только вспомогательный снимок каталога, не prerequisite и не тест CLI inference. HTTP 403 означает, что этот API-запрос не дал список; он **не доказывает**, что OpenCode CLI не может вызвать бесплатную модель. Не требовать права `Models: Read` / `Models: Request`, не переключать ключ и не останавливать triage из-за одной ошибки catalogue endpoint. В inventory отдельно хранить статус HTTP-каталога и список fallback-кандидатов, прошедших реальный smoke test в чистом Kaggle runtime.

Для triage использовать primary `opencode/big-pickle`, затем только экспериментально проверенные бесплатные text chat models. В текущем clean signed-out smoke v16/v17 реально ответили: `opencode/big-pickle`, `opencode/deepseek-v4.1-flash-free`, `opencode/mimo-v2.6-flash-free`, `opencode/nemotron-3.5-lightning-free`, `opencode/nemotron-3.5-super-vl-free`, `opencode/muse-ember-1.1-free`, `opencode/flint-v1.1-free`, `opencode/hy4-flash-free`. Эти ID — проверенный runtime allowlist, а не гарантия постоянной доступности или качества; новые модели нельзя добавлять в automatic fallback только по каталогу.

При `provider_free_limit` у основной модели не объявлять пост исключённым и не повторять тот же вызов в цикле. Последовательно пробовать оставшиеся проверенные модели; каждый физический запрос и точный model ID/status писать в model usage audit/receipt. На успехе ответ проходит обычную JSON/schema validation и неизменённый high-confidence gate. Не менять prompt, критерии keep, crawler budget или очередь ради выбора модели. Ошибки, отличные от явного `provider_free_limit`, не должны запускать слепой fallback. Полный QA audit всех решений остаётся обязательным по UR-027.

Если все проверенные варианты исчерпаны или inference недоступен, run остаётся `partial`; незавершённый пост не получает scan mark и должен быть перечитан следующим циклом. Успешный smoke подтверждает только доступность/ответ CLI, а не качество исторического triage. Сравнительное качество моделей проверяется отдельно на фиксированном вручную размеченном наборе; до этого все fallback остаются `quality unknown`. Подробный реестр: [OpenCode free-model inventory](docs/operations/OPENCODE_FREE_MODEL_INVENTORY.md).

**Live evidence 24.12.2026:** clean signed-out v16/v17 подтвердили восемь бесплатных text models без OpenCode key/auth.json. Полный monitor v18 (`rkb-vk-comments-monitor-2612232330a63dfc`, kernel #18) тоже завершился `COMPLETE`: 35 физических inference requests, 34 успеха, один `provider_free_limit` у Big Pickle; после него fallback `opencode/deepseek-v4.1-flash-free` завершил цикл. 26 post assessments, 8 source samples, 6 high-confidence Preview candidates, zero VK writes. Каталог `/inference/v1/models` вернул HTTP403, но CLI inference продолжился. Полный per-model ledger, SQLite и queue lease evidence: inventory §16 и RESTORE_CONTEXT §9.18.

## DevCoveer launch path and evidence

This project launches Kaggle **through the existing RKB DevCoveer workspace**, not through the Kaggle connector in ChatGPT.

- DevCoveer project: `regional-knowledge-base`, workspace `/home/dev/projects/regional-knowledge-base`.
- Use the existing RKB launcher and official Kaggle Python SDK/CLI. Preserve the private kernel identity `zigomaro/rkb-vk-comments-monitor`; upload a new version of that same kernel rather than creating a second notebook slug.
- The existing launcher loads only `KAGGLE_RKB_USERNAME` and `KAGGLE_RKB_KEY` from `/home/dev/.env` for Kaggle control-plane access; the dedicated VK session is `VK_USER_TOKEN_RKB_COMMENTS` and is passed as the existing encrypted private input. OpenCode receives no API key or host `auth.json`: it is installed with a fresh signed-out HOME inside Kaggle. Never print or copy credential values into logs, Git, Notebook output or reports.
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

## Live monitor v18 — 23.12.2026 (read-only preview)

This run confirms that the existing Kaggle monitor and clean signed-out OpenCode fallback work together in one full cycle.

- Kernel: existing private `zigomaro/rkb-vk-comments-monitor`, ID `154177798`, version #18; no new slug.
- Run: `rkb-vk-comments-monitor-2612232330a63dfc`; inner monitor `rkb-vk-monitor-20261223T233538Z`.
- Kaggle `COMPLETE` at `2026-12-23T23:45:50.274059Z`; inner receipt `complete`, `stop_reason=completed`, `stop_stage=cycle_complete`.
- OpenCode v2.6.7 ran with a fresh HOME/XDG tree; no `OPENCODE_API_KEY`, host `auth.json` or OpenCode login/auth. The encrypted private credential input contained only the existing `VK_USER_TOKEN_RKB_COMMENTS`.
- Primary Big Pickle produced one successful inference, then one `provider_free_limit`; fallback to `opencode/deepseek-v4.1-flash-free` continued. Physical requests=35, successful=34, quota rejection=1, triage errors=0. Post inference=26; source inference=9; vision inference=0.
- Monitoring: 2,550 wall/sample posts fetched; 28 wall sources scanned; 27 new wall posts; 8 source samples completed; 26 post triage assessments; 6 passed the high-confidence gate.
- Preview: six candidates; no comments or posts sent. VK requests=52, rate limit=false, VK writes=0.
- SQLite exact readback: 872,448 bytes, SHA256 `47fefc0b55bc22afc6b2a7ca9643e7ba783c96d0ffbabca771a74babe6e42364`; latest run status `complete`, DB `metrics_json` exactly equals the inner receipt.
- v15 checkpoint continuity: all 36 prior posts and 36 prior queue keys preserved; six new rows added. The Preview claim phase released seven entries from an expired 22-Dec lease and claimed the six new Preview candidates: pre-claim pending=26, post-claim pending=27, claimed=15. This is the expected two-phase queue behavior documented above, not data loss.
- Outputs: `artifacts/codex/kaggle/rkb-comment/rkb-vk-comments-monitor-2612232330a63dfc/`. Detailed ledger and hashes: [RESTORE_CONTEXT §9.18](../../RESTORE_CONTEXT.md#918-live-kaggle-monitor-v18-clean-signed-out-opencode-fallback---24122026) and [OpenCode inventory §16](OPENCODE_FREE_MODEL_INVENTORY.md#16-live-monitor-v18-fallback-executed-in-the-full-clean-signed-out-kaggle-cycle--24122026).

**Boundary remains unchanged:** this is a read-only VK monitor and a Preview handoff. Do not send comments/posts from this monitor; VibePublish remains the only provider writer. Production scheduling and writer activation remain disabled.


## Проверка РКБ перед подготовкой комментария

`rkb_screening.status=supported` — это только предварительный фильтр. Открой полные passages по source/passage ID в РКБ и проверь прямую связь с постом, страницу и библиографию, даты, имена и контекст вокруг цитаты. Не делай окончательный вывод по короткому excerpt.

`not_found_in_checked_queries` означает только неудачу до двух предварительных запросов. Выполни собственный адресный поиск по вариантам названия, написания, исторического имени и смежным формулировкам. Если прямой опоры нет, не подменяй её общим региональным фоном — abstain.

При `partial` проверь конкретные неподтверждённые утверждения; при `unavailable`, `not_searchable` или отсутствии RKB-данных выполни собственный поиск. Ошибка локального reader не является доказательством отсутствия материала.

ChatGPT отвечает за полную фактологическую проверку, актуальность текущей темы и социальную уместность ответа автору. Notebook не пишет финальный комментарий и не публикует его в VK.


## Final ChatGPT evidence and social-suitability gate

The Notebook shortlist is a routing aid, not permission to comment. For every candidate selected for a scheduled ChatGPT review:

The triage JSON also carries `social_fit` (`appropriate`, `sensitive`, `intrusive`, `uncertain`) and `social_fit_reason`. Treat this as a routing signal, not as historical evidence: an `intrusive` personal-appeal context normally means abstain; `sensitive` requires closer reading; an appeal to preserve/restore the exact heritage object may still be directly relevant. Re-evaluate from the full post, source thread and actual purpose; do not blindly copy the model label.

1. Read the full current VK post and its original repost/source context. Preserve the exact publication timestamp; resolve relative dates such as “today”, “last year” or “on this day” against that timestamp, not the review date.
2. Search RKB using the planned queries and inspect the actual returned source passages. Confirm the identity of the exact building, person, event, institution or object. A different building in the same district, a general city history passage or a similar-sounding title is context only, not direct support. Record real source/passage references; do not cite passage IDs that were not returned.
3. Treat retrieval states precisely: direct same-subject evidence may support a draft; context-only/incidental overlap cannot support a factual claim about the target; an empty bounded top-k result means only “not found in the checked queries”; failed/incomplete retrieval means “unavailable/partial”, never “RKB has no material”. If the local reader is unbound, use the existing full RKB search route rather than accepting an empty local result.
4. Verify names, dates, locations, chronology, historical attribution and the current factual premise against the source itself. Separate facts established by RKB from background context and from modern claims in the VK post. Do not turn a source title, search snippet, image caption or model inference into a verified fact.
5. Make a separate social decision. Abstain when a historical aside would intrude on a direct donation request, urgent appeal, tragedy, grief, personal emergency or another post whose primary purpose is not historical discussion, unless the historical material directly helps the post's purpose. A technically correct fact is not automatically an appropriate public comment.
6. Draft only when the comment adds one specific, useful fact or perspective that the post does not already say. Keep the hook natural and concrete; avoid generic praise, repeated post copy, speculative correction, filler and inflated exposition. Otherwise return abstain with the exact reason (unsupported subject identity, insufficient source, stale/currentness issue, unverified media, or poor social fit).

This gate is the final human-facing quality boundary. Neither OpenCode's keep/maybe nor an RKB supported result alone can authorize publication. The scheduled task drafts or abstains only; it does not post, reply or write to VK.
