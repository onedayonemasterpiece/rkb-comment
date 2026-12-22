# rkb-comment

Проект подготовки полезных, разнообразных и фактологически обоснованных комментариев к историческим публикациям Калининграда и Восточной Пруссии на основе Региональной базы знаний (РКБ).

## Точка входа

**Для восстановления контекста в новом окне:** [RESTORE_CONTEXT.md](RESTORE_CONTEXT.md)

**Историческая фиксация DevCoveer run/secrets:** [ранняя контрольная заметка](docs/approaches/2026-12-22-kaggle-control-plane-restore.md). Handoff и общее состояние описаны в следующем, более позднем документе.

**Целевая архитектура durable handoff:** [Kaggle SQLite + incremental inbox DevCoveer](docs/approaches/2026-12-22-shared-state-and-scheduled-handoff.md) — не реализована; первый пилот пока получает outbox из Kaggle run output.

**Базовое техническое решение:** [ранний документ Kaggle/OpenCode](docs/approaches/2026-12-22-kaggle-monitoring.md) — частично superseded корректировкой выше.

## Требования и рабочие решения

- [USER_REQUIREMENTS.md](docs/requirements/USER_REQUIREMENTS.md) — только требования владельца, актуальные UR-001—UR-023. UR-021 описывает сохранение цепочки post → project comment → replies; UR-022 требует естественной вариативной подачи; UR-023 фиксирует постоянную сессию `VK_USER_TOKEN_RKB_COMMENTS` и общий Notebook для сообществ/профилей.
- [APPROACH_VARIANTS.md](docs/approaches/APPROACH_VARIANTS.md) — отдельный рабочий реестр подходов, альтернатив и открытых решений. Это не источник требований.
- [Целевая архитектура handoff](docs/approaches/2026-12-22-shared-state-and-scheduled-handoff.md) — future incremental inbox в DevCoveer; для первого пилота используется одноразовый Kaggle output. Постоянное обновление private Kaggle Dataset пока не подключено.
- Сохранённые сводки прежних обсуждений не являются полным оригинальным транскриптом. Восстановленные из них пункты требований явно помечены как пересказ.

## Статус на 22 декабря 2026

- Цель проекта — рабочий процесс фактологически обоснованного комментирования; исследование первых 30–50 последовательных реальных постов — этап калибровки, а не предел проекта.
- Первый live Kaggle run общего Notebook `zigomaro/rkb-vk-comments-monitor` v1 завершился `COMPLETE`. Для пилотного источника `eto_koenig` получено и сохранено 30 последовательных доступных записей стены; все имеют точный owner/post ID и permalink. Из них 24 содержат текст, 6 — media-only без текстового поля. Это ещё не фактологически проверенная по РКБ редакторская выборка; проверку нельзя приравнивать к самому факту чтения VK.
- Материалы РКБ по трём темам найдены (дуб в Бабушкино, хронология Мазурского канала, немецкое население 1945–1948); расхождение дат исторической церкви остаётся нерешённым. Ни один материал пока не сопоставлен с конкретной проверенной VK-публикацией. TeleMax дал 10 `candidate_only` тем, но не предоставил прямые permalink и оригинальные тексты; verified VK corpus сейчас 0.
- В VibePublish открыт [PR #248](https://github.com/onedayonemasterpiece/vibepublish/pull/248), HEAD `c94ea40e8db471ba460a4f3c2f783a12910d5061`; не смержен и не установлен. Исправлены два устаревших regression fixtures. Локально 9 targeted public-read tests passed; credential test прошёл `py_compile`, полный локальный запуск заблокирован отсутствующим `telethon`; широкий локальный runtime-набор также выявил 15 отдельных SVG/resvg environment failures при 32 passing. GitHub Actions run [51062578680](https://github.com/onedayonemasterpiece/vibepublish/actions/runs/51062578680) на этом HEAD завершился **success**: все 6 jobs passed (verify/Core recovery и Telegram P0 на Python 3.12/3.13). Live read exact permalink и production rollout по-прежнему не проверены.
- Никаких VK-комментариев и постов в рамках этой работы не отправлялось. Kaggle run: `rkb-vk-comments-monitor-26122219579c9677`; private kernel `zigomaro/rkb-vk-comments-monitor` v1, kernel_id `154177798`; session `VK_USER_TOKEN_RKB_COMMENTS`.

## Рабочие принципы

1. Сначала оригинальная публикация и её точные утверждения; поисковые сниппеты и агрегаторы — только подсказки для поиска.
2. Проверять каждый факт отдельно по источникам РКБ, различать подтверждённое, спорное, неполное и неподтверждённое.
3. Подбирать стратегию к конкретному случаю: дополнение, альтернативная версия, хронологическое уточнение, контекст, корректировка, вопрос или отказ.
4. Не представлять расхождение источников как установленную ошибку автора.
5. На этапах разработки сначала использовать preview-only и показывать комментарий текстом; после перехода в production публиковать автоматически без per-comment согласований. Всегда сохранять точную идентификацию поста и project-wide защиту от дублей.
6. Не использовать events-bot MCP: он не является источником данных или исполнителем этого проекта.

## Архитектурное решение по мониторингу

- Один приватный Kaggle Notebook `rkb-vk-comments-monitor` сам обращается к VK API. Он принимает список `sources` для сообществ и личных публичных профилей; имя Notebook не связано с отдельным каналом. Постоянная сессия — только `VK_USER_TOKEN_RKB_COMMENTS` из защищённого RKB `.env`; значение остаётся в зашифрованном private Dataset и не попадает в Git/output.
- Первый одноразовый пилот читает стену `eto_koenig` напрямую из Kaggle, начиная с последних 30 последовательных доступных постов, и сохраняет полный текст, owner_id/post_id, дату, автора, метрики, permalink и безопасные ссылки на вложения в SQLite run output. Новый version private checkpoint Dataset пока автоматически не создаётся.
- ChatGPT получает Preview из `preview-outbox.json` Kaggle и проверяет оригинальный текст по РКБ. VibePublish не используется как источник исходной стены; он остаётся единственным writer-контуром для будущих controlled debug/production комментариев.
- Durable DevCoveer inbox и sync/review actions пока не реализованы/не используются в первом пилоте. Пока используется one-off notebook output. Расписание и production отключены.
- История точного опубликованного комментария и replies заложена в схеме Kaggle SQLite, но publish receipt ещё не подключён, а VK reply-thread read не принят live.
## Прототип и тестирование

- [Методика тестирования](docs/testing/2026-12-22-prototype-test-methodology.md): offline → one-off read-only → preview → controlled debug publish → automatic production.
- [Актуальная архитектура и точка остановки](docs/approaches/2026-12-22-kaggle-control-plane-restore.md).
- Кодовый MVP slice находится в PR #1: `prototype/vk_monitor.py`, `prototype/comment_quality.py`, tests и общий Kaggle Notebook `rkb-vk-comments-monitor`. Последний GitHub Actions run `51154864422` прошёл: `compileall` success, **46/46 тестов**. Это fixture/unit evidence; live run также выполнен.
- Через DevCoveer из workspace РКБ запущен private kernel `zigomaro/rkb-vk-comments-monitor` v1 (`kernel_id=154177798`), status `COMPLETE`. Использована только `VK_USER_TOKEN_RKB_COMMENTS` из защищённого RKB окружения. Run `rkb-vk-comments-monitor-26122219579c9677` прочитал 31 wall item и сохранил 30 постов и 30 candidates. SQLite readback подтвердил `sources=1`, `posts=30`, `candidate_queue=30`, `runs=1`. Из постов 24 с текстом, 6 media-only. VK comments/posts не отправлялись.
- Один общий Notebook принимает список `sources` для сообществ и публичных профилей. Первый live-прогон проверил community path; profile resolution/read покрыты fixture tests, отдельный live profile source ещё не запускался.
- Private Kaggle output содержит `preview-outbox.json`, `run-receipt.json` и SQLite. Automatic checkpoint Dataset versioning и durable DevCoveer inbox пока не реализованы; Preview handoff one-off.
- История переписки: в коде есть таблицы для exact post/comment/replies, но publish receipt и live thread readback ещё не связаны и не проверены. Автоответы не внедряются.
- Естественность комментариев: UR-022 и [редакторский стандарт](docs/research/comment-style-guide.md); механический guard — только частичный фильтр, не детектор AI.

## Исследовательский журнал

- [Аудит доступа к VK до доработки](docs/research/2026-12-22-vk-access-audit.md)
- [VK API методы для discovery личных профилей и сообществ](docs/research/2026-12-22-vk-discovery-api.md)
- [Первоначальные материалы РКБ и правила их трактовки](docs/research/initial-rkb-evidence.md)
- [Схема корпуса публикаций, включая комментарии и replies](docs/research/corpus-schema.md)
- [Редакторский стандарт естественности и вариативности комментариев](docs/research/comment-style-guide.md)
- [Инструкция scheduled ChatGPT task](docs/operations/CHATGPT_SCHEDULED_TASK.md)
- [Кандидаты из индекса TeleMax — не подтверждённые оригиналы VK](docs/research/2026-12-22-telemax-post-index.md)

Каждый существенный шаг фиксировать в рабочем журнале и обновлять [RESTORE_CONTEXT.md](RESTORE_CONTEXT.md), не изменяя требования владельца.
