# rkb-comment

> **Active Task Launcher goal:** `rkb-comments`. Read and continuously update the [canonical handoff](docs/operations/RKB_COMMENTS_HANDOFF.md) and append discoveries/decisions to the [worklog](docs/operations/RKB_COMMENTS_WORKLOG.md); read the [goal contract](docs/operations/SHORTLIST_GOAL.md) each window. Task Launcher interval: 15 minutes; overlapping windows and shared-thread handoff are intentional. The goal prepares the shortlist only; final comment writing and publishing are downstream.


> **Active engineering goal:** prepare and balance the durable VK post shortlist only. Scope, required per-run metrics and acceptance criteria: [SHORTLIST_GOAL.md](docs/operations/SHORTLIST_GOAL.md). Live context and continuously saved decisions: [RKB_COMMENTS_HANDOFF.md](docs/operations/RKB_COMMENTS_HANDOFF.md) and [RKB_COMMENTS_WORKLOG.md](docs/operations/RKB_COMMENTS_WORKLOG.md). Final comment writing and publishing are downstream and out of scope.


Проект подготовки полезных, разнообразных и фактологически обоснованных комментариев к историческим публикациям Калининграда и Восточной Пруссии на основе Региональной базы знаний (РКБ).

## Точка входа

**Калибровка triage и краулер источников:** [исторический отбор + guide registry crawler](docs/approaches/2026-12-22-triage-calibration-and-guide-crawler.md).

**Бесплатные OpenCode-модели и проверка fallback:** [inventory и статус доступности](docs/operations/OPENCODE_FREE_MODEL_INVENTORY.md).
**Временный владелец результата по бесплатному inference:** [OpenCode Free Inference Utilization Owner](docs/operations/OPENCODE_FREE_INFERENCE_ROLE.md) — обязательная ротация каждые три окна до приёмки.

**Правила для всех агентов:** [AGENTS.md](AGENTS.md) — контекст, DevCoveer/Kaggle control plane, метрики и handoff.

**Для восстановления контекста в новом окне:** [RESTORE_CONTEXT.md](RESTORE_CONTEXT.md)

**Точный RKB PG input и pin:** [верифицированный Dataset и условия локального reader](docs/approaches/RKB_LOCAL_DATASET_PIN_20261224.md).

**Историческая фиксация DevCoveer run/secrets:** [ранняя контрольная заметка](docs/approaches/2026-12-22-kaggle-control-plane-restore.md). Handoff и общее состояние описаны в следующем, более позднем документе.

**Целевая архитектура durable handoff:** [Kaggle SQLite + incremental inbox DevCoveer](docs/approaches/2026-12-22-shared-state-and-scheduled-handoff.md) — не реализована; первый пилот пока получает outbox из Kaggle run output.

**Базовое техническое решение:** [ранний документ Kaggle/OpenCode](docs/approaches/2026-12-22-kaggle-monitoring.md) — частично superseded корректировкой выше.

## Требования и рабочие решения

- [USER_REQUIREMENTS.md](docs/requirements/USER_REQUIREMENTS.md) — требования владельца UR-001—UR-029. UR-029 задаёт обязательную прозрачность per-run metrics для постоянного мониторинга, crawler, публикаций и реального OpenCode usage.
- [APPROACH_VARIANTS.md](docs/approaches/APPROACH_VARIANTS.md) — отдельный рабочий реестр подходов, альтернатив и открытых решений. Это не источник требований.
- [Целевая архитектура handoff](docs/approaches/2026-12-22-shared-state-and-scheduled-handoff.md) — future incremental inbox в DevCoveer; текущий crawler получает предыдущую SQLite через private Kaggle input Dataset, а автоматическое сохранение/версирование следующего checkpoint ещё требует отдельной приёмки.
- Сохранённые сводки прежних обсуждений не являются полным оригинальным транскриптом. Восстановленные из них пункты требований явно помечены как пересказ.

## Статус на 25 декабря 2026 (Kaggle run timestamps in UTC)

## Current status — 25 December 2026

**Latest real run:** existing private kernel `zigomaro/rkb-vk-comments-monitor` / ID 154177798, Kaggle version **29**; outer run `rkb-vk-comments-monitor-261225v29bfc620`, inner run `rkb-vk-monitor-20261225T144813Z`. Provider **COMPLETE** at 15:11:51.668825Z; inner monitor **PARTIAL** at `monitor_wall_triage/provider_free_limit` (post34667). Observer job `job_c2f4cce98a7953f99c909658`.

> **Latest valid checkpoint:** SQLite **1,503,232 bytes**, SHA-256 `b7dacfc2f0da953e406566d3e4bdc7177f048257872180fa23182d89123f271e`. All five required outputs exist; launcher receipt reports no missing files/download error, exact receipt match, one matching SQLite run row and exact `runs.metrics_json` equality. Read-only SQLite integrity is `ok`. This exact output has been published as version **5 READY** of the existing private state Dataset `zigomaro/rkb-vk-comments-state-26122416448f1c3e`; official Kaggle SDK download/readback is byte/hash exact, `runs_metrics_exact=true`, and `delete_old_versions=false`. Publisher job `job_70a31e587b5667eb268fe37d`. Version 5 is the next input; do not fall back to v4.

> **Run metrics:** Guide registry209 (110 communities/99 profiles); monitor roster communities119→122, profiles98→98. Selected/scanned/blocked communities14/14/0 and profiles14/14/0; wall28 pages / 2,786 items /35 skipped /28 new posts; prefilter27 pass/1 reject; post triage27 attempted/26 assessed/1 error; keep/maybe/exclude3/7/16; UR-0253 pass/0 reject; 3 saved/enqueued. Candidate queue pending22 before,31 after claim/enqueue snapshot,25 after; claimed3; Preview3.

> **Crawler:** registries communities112→112, profiles436→436; roots communities0/0/0, profiles1/1/0; unique new IDs0. Community sampling6/6 complete/30 posts/0 blocked, source triage6/6/0 (3 included,0 review,3 excluded). Profile sampling14/12 complete/36 posts/2 blocked, source triage12/12/0 (0 included,9 review,3 excluded,2 blocked). Total sample attempts20, completions18, posts66. Effective backlog communities78→72 (−6), profiles379→374 (−5).

> **OpenCode:** 53 physical attempts:44 inference_ok,8 provider_free_limit,1 invalid_json (vision); logical monitor27/26/1 and source18/18/0. Text pool8; all eight models were used and exhausted in this run; rotation next index5. Raw and grouped model usage both total53. Stop at post34667. Kaggle-local RKB counters:14 planned/0 local MCP; unavailable8, not-searchable2, not-recorded2, not-applicable16.

> **Mandatory RKB evidence:** Five actual authorized same-window `Kalinigrad_base.search` calls succeeded for all three Preview candidates. Two direct-support, one contextual-only. Candidate IDs: `vk:-43714477:1174` (Kulakov 2000, p.146; contextual), `vk:15628854:3041` (Bakhtin et al. 2011, pp.216–217; direct), `vk:16830151:23748` (Bakhtin et al. 2011, pp.182–183; direct). Do not turn contextual-only material into direct proof. VK API requests69; rate_limited=false; VK writes/comments/posts/replies0.

> **Acceptance remains active/incomplete:** v29 is a partial run, not a full comparable cycle. v27 remains the latest known complete comparable cycle. Five comparable full runs, two consecutive post-tuning clean audits, final-five community/profile backlog non-growth and runtime invocation-level Web Search/Web Fetch isolation remain outstanding. v29 backlog deltas are encouraging but are one partial observation; unique crawler discovery was 0. Continue from Dataset v5, keep UR-025 unchanged and preserve one active/unknown Kaggle run. PR #1 remains open/unmerged; no merge/deployment; goal_done=false.

## Рабочие принципы

1. Сначала оригинальная публикация и её точные утверждения; поисковые сниппеты и агрегаторы — только подсказки для поиска.
2. Проверять каждый факт отдельно по источникам РКБ, различать подтверждённое, спорное, неполное и неподтверждённое.
3. Подбирать стратегию к конкретному случаю: дополнение, альтернативная версия, хронологическое уточнение, контекст, корректировка, вопрос или отказ.
4. Не представлять расхождение источников как установленную ошибку автора.
5. На этапах разработки сначала использовать preview-only и показывать комментарий текстом; после перехода в production публиковать автоматически без per-comment согласований. Всегда сохранять точную идентификацию поста и project-wide защиту от дублей.
6. Не использовать events-bot как writer или исполнитель. Единственное узкое исключение для мониторинга — launcher делает read-only SQL snapshot канонического `guide_source` в production Events Bot (`platform='vk' AND enabled=1`); RKB-comment не меняет его данные и не читает общую таблицу `vk_source`.

## Архитектурное решение по мониторингу

- Один приватный Kaggle Notebook `rkb-vk-comments-monitor` сам обращается к VK API. Он принимает список `sources` для сообществ и личных публичных профилей; имя Notebook не связано с отдельным каналом. Постоянная сессия — только `VK_USER_TOKEN_RKB_COMMENTS` из защищённого RKB `.env`; значение остаётся в зашифрованном private Dataset и не попадает в Git/output.
- Новый pipeline прошёл live-приёмку в Kaggle run `rkb-vk-monitor-20261222T212140Z`: 30 wall items, 1 prefilter exclusion, 29 OpenCode assessments (`18 keep`, `2 maybe`, `9 exclude`), shortlist **20**. OpenCode v2.6.7 / `opencode/big-pickle` исполнялись внутри Kaggle. Независимый SQLite readback: `sources=1`, `posts=20`, `candidate_queue=20`, `runs=1`; ID Preview и SQLite совпадают, в БД нет `exclude`.
- ChatGPT получает Preview из `preview-outbox.json` Kaggle и проверяет оригинальный текст по РКБ. VibePublish не используется как источник исходной стены; он остаётся единственным writer-контуром для будущих controlled debug/production комментариев.
- Durable DevCoveer inbox и sync/review actions пока не реализованы/не используются в первом пилоте. Пока используется one-off notebook output. Расписание и production отключены.
- История точного опубликованного комментария и replies заложена в схеме Kaggle SQLite, но publish receipt ещё не подключён, а VK reply-thread read не принят live.
## Прототип и тестирование

- [Методика тестирования](docs/testing/2026-12-22-prototype-test-methodology.md): offline → one-off read-only → preview → controlled debug publish → automatic production.
- [Актуальная архитектура и точка остановки](docs/approaches/2026-12-22-kaggle-control-plane-restore.md).
- Кодовый MVP slice находится в PR #1: `prototype/vk_monitor.py`, `prototype/comment_quality.py`, tests и общий Kaggle Notebook `rkb-vk-comments-monitor`. Новые тесты покрывают мягкий prefilter, OpenCode JSON и порядок prefilter → inference → persistence; GitHub Actions run [51165728382](https://github.com/onedayonemasterpiece/rkb-comment/actions/runs/51165728382) на актуальном code/Notebook HEAD `7e18e0c` завершился success: compileall + **57/57 тестов**, включая компиляцию всех Python-ячеек Notebook.
- Предыдущий smoke-test `rkb-vk-comments-monitor-26122219579c9677` (`kernel_id=154177798`, v1) предшествует UR-024: 30 строк `candidate_queue` из него не считаются shortlist и не должны идти на RKB fact-check. Новый live run — `rkb-vk-monitor-20261222T212140Z`, Kaggle Notebook version 6, run output сохранён в RKB `artifacts/codex/kaggle/rkb-comment/rkb-vk-comments-monitor-26122221201b4a96/`. Использован действующий сохранённый OpenCode API profile из защищённого окружения; ключ не выводился.
- Один общий Notebook принимает список `sources` для сообществ и публичных профилей. Первый live-прогон проверил community path; profile resolution/read покрыты fixture tests, отдельный live profile source ещё не запускался.
- Private Kaggle output содержит `preview-outbox.json`, `run-receipt.json` и SQLite. Automatic checkpoint Dataset versioning и durable DevCoveer inbox пока не реализованы; Preview handoff one-off. OpenCode должен быть установлен последней доступной v2 прямо в Kaggle, версия CLI сохраняется в receipt.
- История переписки: в коде есть таблицы для exact post/comment/replies, но publish receipt и live thread readback ещё не связаны и не проверены. Автоответы не внедряются.
- Естественность комментариев: UR-022 и [редакторский стандарт](docs/research/comment-style-guide.md); механический guard — только частичный фильтр, не детектор AI.

## Текущая схема мониторинга (после аудита v8 и исправлений)

- Стартовый roster — действующий `events-bot.guide_source`: проверено 209 VK identities (99 profiles + 110 communities), без неразрешённых ID и дубликатов по типу/ID. Отдельная SQLite может содержать дополнительные уже известные сообщества; состав реестра и счётчик источников в ней не смешивать.
- На один run: до 20 текущих источников с чередованием communities/profiles; один новый пост на каждую стену; до 4 discovery pages; до 4 новых профилей/сообществ для source sample, до 5 публичных постов на sample. OpenCode upper bound — 24 вызова (20 post triage + 4 source triage).
- Community discovery читает только небольшие страницы публичного member list — 25 ID за страницу; не обходит список целиком. Personal profile discovery использует доступные followers/friends/subscriptions. Discovery jobs и source sample review чередуют members/followers/friends/subscriptions; для sample review сохраняется последняя обработанная relation, чтобы большие очереди не вытесняли остальные. Глобальные ID, пути, курсоры и scan marks дедуплицируются в существующей SQLite.
- VK read budget — максимум 60 запросов/run, jitter 2,0–4,5 секунды. На VK 6/9/429 — stop без token fallback и retry. На OpenCode provider quota — partial result; обработанные результаты экспортируются, незавершённый пост не помечается scanned.
- Во время калибровки Kaggle export содержит per-run `triage-audit.json`: оригинальный текст, доступные текстовые attachment descriptions, source, deterministic signals и полный OpenCode decision для keep/maybe/exclude/prefilter; аналогично сохраняется source sample для новых источников. Это временный QA output, не долговременный архив в SQLite. Перед production full audit export отключается.
- SQLite хранит только high-confidence `keep` посты с оригинальным текстом, а для maybe/exclude/prefilter — минимальный `owner_id, post_id, timestamp, decision, checked_at`. Pinned posts не используются как обычные новые записи.
- Publishing, replies and RKB fact-check отсутствуют в этом проходе. Writer остаётся VibePublish, Kaggle только read-only. Production и scheduling disabled.

## Исследовательский журнал

- [Аудит доступа к VK до доработки](docs/research/2026-12-22-vk-access-audit.md)
- [VK API методы для discovery личных профилей и сообществ](docs/research/2026-12-22-vk-discovery-api.md)
- [Первоначальные материалы РКБ и правила их трактовки](docs/research/initial-rkb-evidence.md)
- [Схема корпуса публикаций, включая комментарии и replies](docs/research/corpus-schema.md)
- [Редакторский стандарт естественности и вариативности комментариев](docs/research/comment-style-guide.md)
- [Инструкция scheduled ChatGPT task](docs/operations/CHATGPT_SCHEDULED_TASK.md)
- [Кандидаты из индекса TeleMax — не подтверждённые оригиналы VK](docs/research/2026-12-22-telemax-post-index.md)

Каждый существенный шаг фиксировать в рабочем журнале и обновлять [RESTORE_CONTEXT.md](RESTORE_CONTEXT.md), не изменяя требования владельца.


## RKB second-stage screening — current engineering status

The monitor has a two-stage historical-basis filter: OpenCode proposes up to two precise RKB queries, the existing RKB hybrid result is compared to the exact post subject, and only direct same-subject support can promote a suitable `maybe`. Context-only matches (another building in the same city/district, generic district history, another film) cannot be marked `supported`.

The local search contract includes the native RKB `fused_search` result and a persistent async-loop bridge for the sync monitor. **The bridge remains code/test groundwork; the exact version-pinned PG Dataset is `zigomaro/rkb-pg-checkpoints@1164`, but consumer-run attestation and standalone restore/model inputs are not bound in the Notebook, so `RKB_LOCAL_SEARCH` remains disabled.** v27 is now the latest accepted checkpoint (provider COMPLETE / inner complete) and is saved as existing private state Dataset v3; exact SQLite is 1,339,392 bytes / SHA-256 0dcffe54842f86e8259abc45c4b65f34cd4c01997735fa16ada4c9745041111a, with official SDK readback, SQLite integrity and runs.metrics_json receipt match verified. The v27 Preview received 27 real same-window ChatGPT-side RKB MCP searches across six candidates; three have direct historical support (Brachert museum, Grolman bastion, Rauschen/Svetlogorsk), and three remain insufficient/contextual-only. See [v27 candidate evidence](docs/research/RKB_PREVIEW_EVIDENCE_v27_20261225.md). A v28 full monitor+crawler run has now been pushed to the existing kernel from state Dataset v3: outer run rkb-vk-comments-monitor-261225v28a91c6d, observer job job_56369bbb04b7cb327e771078, operation op_4d9baca23933f3b6ee744e9f. Provider advanced QUEUED → RUNNING; latest poll 2026-12-25T12:19:54Z with no failure_message. Required outputs are not yet present; v27 remains the latest accepted checkpoint. v27 remains the latest accepted checkpoint until v28 terminal outputs and byte/SHA/metrics readback are verified. Before dispatch, a read-only audit found 43/43 active candidate_queue rows pass all six UR-025 conditions; separate social_fit counts are 20 appropriate, 1 sensitive, 22 legacy missing, 0 intrusive. The earlier helper's extra social-fit requirement was corrected without weakening UR-025. v28 static validator passed 23/23 against live PR HEAD 9ff88fc804e34ee38e2f4acb0a92d956a98cb74c; Notebook blob remains 00a8ed076e7de27814335a70dd9d05b2a5b057e0, module blob b6807078bf7a7164a0415b0b95db5bb59ae1a4f5. No second push or new Dataset was made; VK writes remain zero. PR #1 remains open/unmerged; goal remains incomplete.


The first OpenCode triage records social fit separately from historical value (`appropriate` / `sensitive` / `intrusive` / `uncertain`). Explicitly intrusive personal-help contexts are not shortlisted or sent to RKB/vision review; sensitive cases remain reviewable, and heritage-restoration appeals are not automatically blocked.
