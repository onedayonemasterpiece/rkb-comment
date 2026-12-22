# Восстановление архитектуры Kaggle-мониторинга — контроль, секреты и handoff

**Дата проверки:** 22 декабря 2026  
**Статус:** актуальное дополнение к архитектуре. Оно имеет приоритет над противоречащими формулировками в раннем документе `2026-12-22-kaggle-monitoring.md` и в разделе 10 старой версии `RESTORE_CONTEXT.md`. Требования владельца не меняются.

## 1. Фактическая точка остановки

- `rkb-comment` — репозиторий документации, а не работающий мониторинг: в нём нет Kaggle notebook, collector или очереди кандидатов.
- На `main` подтверждён HEAD `0328adca94e0947a089d6993a1c79e01f69dc223`. Архитектурный документ последний раз менялся коммитом `0df87ff2f34cd7d65bfe89e91f7a7e60bc2fd781`; последующие обновления `RESTORE_CONTEXT.md` касались VibePublish, а не пересмотра Kaggle control plane.
- В DevCoveer не найдено активной задачи Codex/OpenCode по `rkb-comment`, Kaggle или VK monitoring. Отдельный агент RKB-comment и расписание не настроены. Ждать продолжения прежней задачи не нужно.
- Архитектурная корректировка из предыдущего разговора (запуск контролируется DevCoveer; секреты передаются по EventsBot-паттерну) не была внесена в прежнюю архитектурную страницу. Это исправление документации, а не свидетельство уже реализованного контура.

## 2. Управление запусками: DevCoveer, не Kaggle schedule

**Решение владельца:** запуск и расписание контролирует DevCoveer; notebook не должен самостоятельно планировать следующий запуск через Kaggle schedule.

Подтверждённая возможность на текущем хосте:
- В существующем `agent-crew` используется `agent-crew.timer` с минутным tick. Tick проверяет, кому пора выполнять проход; сама модель между проходами не работает.
- Интервал конкретного агента задаётся `interval_min`. Для ориентировочных двух проходов в сутки подходит интервал около 720 минут. Это интервал от предыдущего запуска, а не обещание запуска ровно в заданные часы.
- В документации Agent-Crew описан executor `opencode`, который использует тот же timer; отдельный планировщик для OpenCode не нужен.

Это существующая инфраструктурная возможность DevCoveer, не готовое расписание RKB-comment. Сейчас RKB-comment-агента нет. До реализации нужно проверить, что один проход умеет безопасно вызвать конкретную зарегистрированную операцию запуска Kaggle, сохранить run receipt и дождаться/сверить результат. Не добавлять новый systemd service, timer, cron, очередь или supervisor.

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
- отдельный watermark на каждый выбранный паблик;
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
- одна ChatGPT-задача получает непересекающуюся партию из 3–5 кандидатов;
- по permalink читает оригинальный пост через VibePublish;
- проверяет утверждения и источники через РКБ;
- готовит индивидуальный draft или abstain с обоснованием;
- ничего не публикует автоматически.

**Handoff пока не решён live-проверкой.** Попытка чтения private Kaggle datasets через доступный в этой сессии Kaggle connector не вернула подтверждённого доступа к private outbox (ответ на запрос `MyPrivate` был пустым). Наличие инструмента в списке не доказывает, что scheduled ChatGPT task сможет читать Dataset.

Порядок выбора транспорта:
1. Проверить, может ли scheduled ChatGPT task читать компактный outbox через уже подключённый private GitHub/Kaggle connector без ручной пересылки текста.
2. Если connector не подходит, только тогда добавить самый узкий read-only handoff с двумя операциями: `list_pending_candidates` и `get_candidate`. Не добавлять методы публикации в этот интерфейс и не помещать очередь в ядро РКБ.
3. До появления этой проверки не утверждать, что ChatGPT task уже может получить список кандидатов.

VibePublish exact-permalink reader — отдельная зависимость. В текущем состоянии [PR #248](https://github.com/onedayonemasterpiece/vibepublish/pull/248) открыт, не смержен и не установлен в production. Его HEAD: `d00574bc62e9e7f4f68fd7a66f803b5e1a9bb3ef`. Последний проверенный GitHub Actions run завершился failure: `test_vk_permalink_does_not_grant_another_group` (KeyError `error`) и `test_vk_exact_key_and_no_fallback` (DomainError: approved VK service token missing). Пока CI не исправлен, PR не принят и live read exact permalink не проверен, нельзя считать этот маршрут доступным для ChatGPT task.

## 6. Общий лимит и защита от дублей

Лимит UR-015 остаётся одним общим лимитом проекта: максимум 40 **опубликованных** исторических комментариев в сутки на все задачи и аккаунты. 20–40 — ориентир, не обязательная квота.

Для реального enforcement нужен общий источник состояния:
- стабильный candidate_id;
- партия/lease, чтобы две задачи не взяли один кандидат одновременно;
- состояния как минимум pending → assigned → drafted/abstained → approved → published;
- `published` ставится только после подтверждения provider-side факта публикации;
- суточный счётчик считается из подтверждённых публикаций по проекту, а не суммируется по аккаунтам ChatGPT.

До реализации общего ledger лимит можно контролировать только организационно; нельзя заявлять, что несколько независимых scheduled tasks технически его гарантированно соблюдают. Публикация остаётся отдельной командой владельца через VibePublish.

## 7. Текущий OpenCode catalog — не inference benchmark

На текущем live DevCoveer/OpenCode catalog:
- 95 записей всего, 10 помечены `free=true`: Big Pickle, DeepSeek V4.1 Flash 1214 Free, Flint 1.1 Free, Hy4 flash Free, Iceman Free, MiMo-V2.6-Flash Free, Muse Ember 1.1 Free, Nemotron 3.5 Lightning Free, Nemotron 3.5 Super VL Free, SubQ Savant 1.4 Free (beta).
- OpenCode provider подключён, но общий runtime status был `probe_due` после `quota_exhausted`; у Big Pickle, DeepSeek, MiMo и Nemotron Lightning последние статусы тоже показывали исчерпание квоты. У остальных нет свежего runtime receipt.
- Для Big Pickle в истории был успешный inference, но последняя проверка уже завершилась quota exhausted. Каталог не доказывает текущую доступность модели.
- Само чтение каталога не запускало inference: `probesPerformed=false`, подтверждённого текущего benchmark receipt нет.

Поэтому не объявлять победителя и не запускать массовую проверку моделей на синтетических данных. Сначала получить 30–50 последовательных оригинальных постов и ручную разметку; затем сравнить модели на одном и том же наборе по точности тематической классификации, abstention, структурированности, фактической осторожности, latency и устойчивости к ошибкам.

## 8. Следующий порядок работ

1. Разобрать и исправить два CI failure PR #248; затем review/merge по обычному процессу и отдельная live-приёмка чтения точного поста. Никаких комментариев в рамках этой приёмки.
2. Описать один RKB-comment DevCoveer agent pass, использующий существующий Agent-Crew timer, без нового сервиса. Сначала ручной запуск один раз; расписание 2 раза в сутки включать после доказательства корректного run receipt.
3. Подготовить минимальный приватный Kaggle Notebook: один паблик, VK reader, OpenCode triage optional, checkpoint и output.
4. Проверить encrypted split datasets и все private settings на самом kernel.
5. Доказать round-trip checkpoint на двух запусках и сценарий прерывания/повтора.
6. Получить 30–50 последовательных оригинальных постов и сделать ручную разметку; затем benchmark бесплатных моделей и калибровка рейтинга охвата.
7. Проверить handoff в ChatGPT scheduled task и единый ledger. Только если прямое чтение не работает — добавить узкий read-only MCP.
8. Не публиковать комментарии, пока владелец отдельно не подтвердит сам процесс и конкретные цели.

**Итог:** сохраняется один Kaggle Notebook и один private checkpoint Dataset. Запуски контролирует DevCoveer через уже имеющийся Agent-Crew scheduler; runtime secrets передаются EventsBot-паттерном через private encrypted split datasets; Kaggle API credentials остаются на host. Компактный outbox выдаёт candidate_id + permalink, но handoff в scheduled ChatGPT и общий ledger ещё должны быть проверены. Отдельные сервисы, очередь и MCP не создаются заранее.
