# rkb-comment

> **Active Task Launcher goal:** `rkb-comments`. Read and continuously update the [canonical handoff](docs/operations/RKB_COMMENTS_HANDOFF.md) and append discoveries/decisions to the [worklog](docs/operations/RKB_COMMENTS_WORKLOG.md); read the [goal contract](docs/operations/SHORTLIST_GOAL.md) each window. Task Launcher interval: 15 minutes; overlapping windows and shared-thread handoff are intentional. The goal prepares the shortlist only; final comment writing and publishing are downstream.


> **Active engineering goal:** prepare and balance the durable VK post shortlist only. Scope, required per-run metrics and acceptance criteria: [SHORTLIST_GOAL.md](docs/operations/SHORTLIST_GOAL.md). Live context and continuously saved decisions: [RKB_COMMENTS_HANDOFF.md](docs/operations/RKB_COMMENTS_HANDOFF.md) and [RKB_COMMENTS_WORKLOG.md](docs/operations/RKB_COMMENTS_WORKLOG.md). Final comment writing and publishing are downstream and out of scope.


Проект подготовки полезных, разнообразных и фактологически обоснованных комментариев к историческим публикациям Калининграда и Восточной Пруссии на основе Региональной базы знаний (РКБ).

## Точка входа

**Калибровка triage и краулер источников:** [исторический отбор + guide registry crawler](docs/approaches/2026-12-22-triage-calibration-and-guide-crawler.md).

**Бесплатные OpenCode-модели и проверка fallback:** [inventory и статус доступности](docs/operations/OPENCODE_FREE_MODEL_INVENTORY.md).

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

**Latest validated run:** Kaggle v27 (rkb-vk-comments-monitor-2612251200bfee60, kernel ID 154177798), inner run rkb-vk-monitor-20261225T101400Z. Provider **COMPLETE** / inner monitor **complete**, stopped at cycle_complete / completed. Existing DevCoveer observer job job_fee6eedde782a38cc34978f7 succeeded with exit 0.

> **Latest valid checkpoint:** SQLite **1,339,392 bytes**, SHA-256 `0dcffe54842f86e8259abc45c4b65f34cd4c01997735fa16ada4c9745041111a`. Launcher receipt SHA-256 `0e878a054c1dd51d639a0580c89bdcf99a848df68b87d6e2b8523916092a875c`; receipt verifies all five required outputs, a single matching SQLite run row, exact runs.metrics_json / run-receipt equality, and `missing_required_files=[]`. v27 reused the exact verified v25 SQLite input (1,220,608 bytes / SHA-256 `6666976f1edab41b29f94b9036c39516ecc3abdfa39fd1b54bfb95f2164f289d`). The output is now also verified in version 3 of the existing private state Dataset through official SDK download/readback; the readback has the same byte count and hash, SQLite integrity is `ok`, and `runs_metrics_exact=true`; version 2 is retained. v26 remains a historical invalid provider ERROR.

> **Run metrics:** Guide registry 209 (110 communities / 99 profiles); monitored roster communities 113→115, profiles 98→98. Monitor selected/scanned/blocked 14/14/0 communities and 14/14/0 profiles; 28 wall pages, 2,680 wall items fetched, 48 skipped, 28 new posts; prefilter 26 pass / 2 reject; post triage 26 attempted / 26 assessed / 0 errors; 6 keep / 6 maybe / 14 exclude; UR-025 6 pass / 0 reject; 6 saved/enqueued. Candidate queue pending 12→22 after claim→18 after processing, claimed 6. All six Preview entries pass the stored UR-025 gate predicates.
>
> Crawler registry communities 112→112, profiles 393→413 (+20). State=new pending communities 88→81 and profiles 339→347; state=review pending communities 2→3 and profiles 15→18. Effective new+review backlog: communities 90→84 (−6), profiles 354→365 (+11). Community roots 1/1/0 attempted/scanned/blocked; profile roots 0/0/0; 20 new profile IDs. Community samples 7 attempts / 7 complete / 35 posts, triage 7/7/0, decisions 2 included /1 review /4 excluded. Profile samples 13 attempts /10 complete /50 posts, blocked 3; triage 10/10/0, decisions 0 included /4 review /6 excluded /3 blocked. Total samples 20 attempts /17 complete /85 posts; source triage 17/17/0, decisions 2 included /5 review /10 excluded. Keep crawler sample posts separate from monitor wall posts.
>
> OpenCode physical requests 45 = 43 success / 2 timeout / 0 quota rejection; logical 26 post decisions +17 source decisions; vision 0. Eight verified text model IDs were all used; raw and derived model×task×status ledger both total 45; no model exhausted. RKB local counters inside Kaggle: 22 queries planned / 0 local MCP calls; unavailable 11, not-searchable 1, not-recorded 2, not-applicable 14. Separate same-window ChatGPT RKB stage: **27 real Kalinigrad_base.search calls** across six Preview candidates; 3 direct-support outcomes, 3 insufficient/contextual-only. VK API requests 69; errors 0; blocked 3; rate limited=false; VK writes/comments/posts/replies 0.

> **RKB evidence:** Brachert museum, Grolman bastion and Rauschen/Svetlogorsk candidates have direct historical passages. The Aliyev/“Янтарный соловей” result is an unrelated amber-souvenir phrase match; hydrant history was not found in checked queries; museum-seminar results were contextual only. Full query plans, passage IDs, bibliographies, locators, excerpts and classifications: [v27 Preview RKB evidence](docs/research/RKB_PREVIEW_EVIDENCE_v27_20261225.md).

> **Acceptance remains active/incomplete:** one valid post-fix cycle now exists; five comparable accepted runs and two consecutive post-tuning clean audits remain outstanding. Profile effective new+review backlog grew by 11, so final-five per-type non-growth is not yet demonstrated. The downloaded v27 runtime config confirms `websearch=false` and explicit deny rules for `webfetch:*`, `websearch.use:*`, `tool.use:websearch:*` and `tool.use:webfetch:*`; per-inference invocation tracing remains open. Same-window RKB evidence has now been completed for every v27 Preview candidate; three remain insufficient_basis and are not comment-ready. The v27 SQLite has already been propagated to version 3 of the existing private state Dataset and exact SDK readback is verified. The next full v28 run is not dispatched: fresh recovery state still reports `safe_to_start_new_side_effect=false` because unrelated work remains active in the shared workspace. The current v28 builder helper has not passed a post-edit generation check and still pins an older PR HEAD; reconcile the shared-workspace guard, refresh the exact live PR HEAD and rebuild/validate the launcher before one full run. goal_done=false. Kaggle launches have no owner-defined ceiling; preserve one active/unknown execution at a time. PR #1 remains open/unmerged. No VK write, merge or deployment.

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

The local search contract includes the native RKB `fused_search` result and a persistent async-loop bridge for the sync monitor. **The bridge remains code/test groundwork; the exact version-pinned PG Dataset is `zigomaro/rkb-pg-checkpoints@1164`, but consumer-run attestation and standalone restore/model inputs are not bound in the Notebook, so `RKB_LOCAL_SEARCH` remains disabled.** v27 is now the latest accepted checkpoint (provider COMPLETE / inner complete) and is saved as existing private state Dataset v3; exact SQLite is 1,339,392 bytes / SHA-256 0dcffe54842f86e8259abc45c4b65f34cd4c01997735fa16ada4c9745041111a, with official SDK readback, SQLite integrity and runs.metrics_json receipt match verified. The v27 Preview received 27 real same-window ChatGPT-side RKB MCP searches across six candidates; three have direct historical support (Brachert museum, Grolman bastion, Rauschen/Svetlogorsk), and three remain insufficient/contextual-only. See [v27 candidate evidence](docs/research/RKB_PREVIEW_EVIDENCE_v27_20261225.md). A v28 full monitor+crawler run has now been pushed to the existing kernel from state Dataset v3: outer run rkb-vk-comments-monitor-261225v28a91c6d, observer job job_56369bbb04b7cb327e771078, operation op_4d9baca23933f3b6ee744e9f. Provider advanced QUEUED → RUNNING; latest poll 2026-12-25T12:18:08Z with no failure_message. Required outputs are not yet present; v27 remains the latest accepted checkpoint. v27 remains the latest accepted checkpoint until v28 terminal outputs and byte/SHA/metrics readback are verified. Before dispatch, a read-only audit found 43/43 active candidate_queue rows pass all six UR-025 conditions; separate social_fit counts are 20 appropriate, 1 sensitive, 22 legacy missing, 0 intrusive. The earlier helper's extra social-fit requirement was corrected without weakening UR-025. v28 static validator passed 23/23 against live PR HEAD 9ff88fc804e34ee38e2f4acb0a92d956a98cb74c; Notebook blob remains 00a8ed076e7de27814335a70dd9d05b2a5b057e0, module blob b6807078bf7a7164a0415b0b95db5bb59ae1a4f5. No second push or new Dataset was made; VK writes remain zero. PR #1 remains open/unmerged; goal remains incomplete.


The first OpenCode triage records social fit separately from historical value (`appropriate` / `sensitive` / `intrusive` / `uncertain`). Explicitly intrusive personal-help contexts are not shortlisted or sent to RKB/vision review; sensitive cases remain reviewable, and heritage-restoration appeals are not automatically blocked.
