# rkb-comment

Проект подготовки полезных, разнообразных и фактологически обоснованных комментариев к историческим публикациям Калининграда и Восточной Пруссии на основе Региональной базы знаний (РКБ).

## Точка входа

**Для восстановления контекста в новом окне:** [RESTORE_CONTEXT.md](RESTORE_CONTEXT.md)

**Историческая фиксация DevCoveer run/secrets:** [ранняя контрольная заметка](docs/approaches/2026-12-22-kaggle-control-plane-restore.md). Handoff и общее состояние описаны в следующем, более позднем документе.

**Единое состояние и handoff в scheduled ChatGPT task:** [Kaggle SQLite + incremental durable inbox DevCoveer](docs/approaches/2026-12-22-shared-state-and-scheduled-handoff.md)

**Базовое техническое решение:** [ранний документ Kaggle/OpenCode](docs/approaches/2026-12-22-kaggle-monitoring.md) — частично superseded корректировкой выше.

## Требования и рабочие решения

- [USER_REQUIREMENTS.md](docs/requirements/USER_REQUIREMENTS.md) — только требования владельца, актуальные UR-001—UR-021. UR-021 добавляет сохранение исходного поста, точного опубликованного комментария и replies как связанной переписки; автоответ через РКБ пока только планируется.
- [APPROACH_VARIANTS.md](docs/approaches/APPROACH_VARIANTS.md) — отдельный рабочий реестр подходов, альтернатив и открытых решений. Это не источник требований.
- [Единое состояние и scheduled ChatGPT handoff](docs/approaches/2026-12-22-shared-state-and-scheduled-handoff.md) — актуальная модель Kaggle checkpoint, инкрементального inbox в DevCoveer и синхронизации review. Постоянная история post → project comment → replies остаётся в основной Kaggle SQLite.
- Сохранённые сводки прежних обсуждений не являются полным оригинальным транскриптом. Восстановленные из них пункты требований явно помечены как пересказ.

## Статус на 22 декабря 2026

- Цель проекта — рабочий процесс фактологически обоснованного комментирования; исследование первых 30–50 последовательных реальных постов — этап калибровки, а не предел проекта.
- Проверенная последовательная выборка оригинальных VK-постов пока не получена. Мониторинг должен охватывать и сообщества, и личные стены. Сниппеты и TeleMax-кандидаты не считаются оригиналами и не засчитываются в корпус.
- Материалы РКБ по трём темам найдены (дуб в Бабушкино, хронология Мазурского канала, немецкое население 1945–1948); расхождение дат исторической церкви остаётся нерешённым. Ни один материал пока не сопоставлен с конкретной проверенной VK-публикацией. TeleMax дал 10 `candidate_only` тем, но не предоставил прямые permalink и оригинальные тексты; verified VK corpus сейчас 0.
- В VibePublish открыт [PR #248](https://github.com/onedayonemasterpiece/vibepublish/pull/248), HEAD `c94ea40e8db471ba460a4f3c2f783a12910d5061`; не смержен и не установлен. Исправлены два устаревших regression fixtures. Локально 9 targeted public-read tests passed; credential test прошёл `py_compile`, полный локальный запуск заблокирован отсутствующим `telethon`; широкий локальный runtime-набор также выявил 15 отдельных SVG/resvg environment failures при 32 passing. GitHub Actions run [51062578680](https://github.com/onedayonemasterpiece/vibepublish/actions/runs/51062578680) на этом HEAD завершился **success**: все 6 jobs passed (verify/Core recovery и Telegram P0 на Python 3.12/3.13). Live read exact permalink и production rollout по-прежнему не проверены.
- Никаких VK-комментариев и постов в рамках этой работы не отправлялось.

## Рабочие принципы

1. Сначала оригинальная публикация и её точные утверждения; поисковые сниппеты и агрегаторы — только подсказки для поиска.
2. Проверять каждый факт отдельно по источникам РКБ, различать подтверждённое, спорное, неполное и неподтверждённое.
3. Подбирать стратегию к конкретному случаю: дополнение, альтернативная версия, хронологическое уточнение, контекст, корректировка, вопрос или отказ.
4. Не представлять расхождение источников как установленную ошибку автора.
5. На этапах разработки сначала использовать preview-only и показывать комментарий текстом; после перехода в production публиковать автоматически без per-comment согласований. Всегда сохранять точную идентификацию поста и project-wide защиту от дублей.
6. Не использовать events-bot MCP: он не является источником данных или исполнителем этого проекта.

## Архитектурное решение по мониторингу

- Выбран один приватный Kaggle Notebook и private checkpoint Dataset; запуск контролирует DevCoveer, а не Kaggle Schedule. В разработке — одноразовые прогоны, без recurring schedule. Runtime secrets передаются двумя private encrypted split datasets; Kaggle API credentials остаются на host. Notebook только читает и готовит preview outbox; ChatGPT читает личные стены и сообщества через VibePublish, проверяет факты РКБ и сначала показывает комментарий текстом. В production публикация автоматическая через VibePublish, с лимитом 40/day только на уровне всего проекта и shared dedupe/quota ledger. Live handoff и checkpoint round-trip ещё не приняты.

## Прототип и тестирование

- [Методика тестирования](docs/testing/2026-12-22-prototype-test-methodology.md): offline → one-off read-only → preview → controlled debug publish → automatic production.
- [Актуальная архитектура и точка остановки](docs/approaches/2026-12-22-kaggle-control-plane-restore.md).
- Кодовый MVP slice находится в PR #1: `prototype/vk_monitor.py`, `tests/test_vk_monitor.py`, `notebooks/vk-monitor-prototype.ipynb` и шаблоны. В suite 21 fixture-тест; последний зафиксированный локальный прогон дал 20 passed до добавления последнего теста, повторный прогон нужен. Kaggle Notebook не загружен/не запускался; live VK reads и comments не выполнялись. `preview-outbox.json` теперь только диагностический артефакт, не транспорт к ChatGPT.
- Основная SQLite хранится и исполняется только в private Kaggle Dataset. DevCoveer не держит её копию; целевой handoff — небольшие batches после каждой обработанной страницы в durable inbox существующего DevCoveer public MCP. Inbox tools ещё не реализованы/не установлены. Scheduled ChatGPT task должна получать посты через `rkb_comment_claim_batch`, а записывать per-post result через `rkb_comment_record_review`. Kaggle connector в последней проверке отвечал `Unauthenticated`, live run не выполнен. Недельный backup планируется как обычный файл в private Yandex Object Storage, без шифрования самой SQLite.
- Приоритетная формула 55/30/15 пока реализована как offline helper: collector отдаёт до 30 свежих кандидатов с метриками, а quality-score и финальный top-N отбор должны выполняться после Preview/проверки РКБ в ChatGPT. Это ещё не сквозная автоматическая ранжировка.
- История переписки: сохранять оригинальный пост, точный отправленный комментарий и replies с их provider IDs и parent linkage; схема описана в [corpus-schema.md](docs/research/corpus-schema.md). Автоматические ответы на replies с опорой на РКБ не внедряются.

## Исследовательский журнал

- [Аудит доступа к VK до доработки](docs/research/2026-12-22-vk-access-audit.md)
- [VK API методы для discovery личных профилей и сообществ](docs/research/2026-12-22-vk-discovery-api.md)
- [Первоначальные материалы РКБ и правила их трактовки](docs/research/initial-rkb-evidence.md)
- [Схема корпуса публикаций, включая комментарии и replies](docs/research/corpus-schema.md)
- [Инструкция scheduled ChatGPT task](docs/operations/CHATGPT_SCHEDULED_TASK.md)
- [Кандидаты из индекса TeleMax — не подтверждённые оригиналы VK](docs/research/2026-12-22-telemax-post-index.md)

Каждый существенный шаг фиксировать в рабочем журнале и обновлять [RESTORE_CONTEXT.md](RESTORE_CONTEXT.md), не изменяя требования владельца.
