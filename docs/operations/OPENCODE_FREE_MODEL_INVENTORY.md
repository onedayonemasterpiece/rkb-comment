# OpenCode: бесплатные модели, доступность и резервирование

**Снимок:** 24 декабря 2026  
**Назначение:** зафиксировать проверяемый список кандидатов и способ определить, какие бесплатные модели действительно доступны конкретному OpenCode workspace в Kaggle.  
**Важно:** clean signed-out CLI inference в Kaggle уже доказан для 8 model ID. Это подтверждает доступность конкретных вызовов в конкретных runs, но не постоянную доступность и не качество исторического triage.

## 1. Что установил Kaggle run #10

Notebook `zigomaro/rkb-vk-comments-monitor`, version #10, run `rkb-vk-monitor-20261223T002630Z`:

- Kaggle execution завершился `COMPLETE`; сам монитор сформировал результат `partial`.
- OpenCode CLI: `v2.6.7`; выбранная текстовая модель: `opencode/big-pickle`.
- VK прочитал 100 wall items (1 страница); к triage дошёл один новый пост.
- Для поста `https://vk.com/wall-68052913_4528` triage не состоялся: `provider_free_limit`. В audit это `triage_error`, а не `exclude`.
- `candidate_count=0`, `opencode_assessed=0`, `visual_model_requests=0`; VK rate limit отсутствовал. Комментарии и публикации не отправлялись.

Это подтверждает, что выбранная модель/учётная запись достигла ответа provider quota, но **не** подтверждает успешный inference этой модели в run #10. Текстовое качество #10 не оценено.

Код `collect_wall()` при `TriageUnavailable` записывает `triage_error` в per-run audit, не вызывает `mark_scanned()` для прерванного поста и оставляет текущую страницу стены на повторное чтение. Поэтому пост #4528 остаётся незавершённым и может быть обработан следующим запуском; вручную удалять scan mark не требуется.

## 2. Три разных статуса модели

Нельзя смешивать следующие утверждения:

1. **Есть в публичном каталоге / каталоге DevCoveer.** Это кандидат для проверки, а не доказательство доступа из Kaggle.
2. **Доступна данному Kaggle workspace и прошла inference smoke test.** Это подтверждается только списком моделей, полученным с тем же OpenCode credential в Kaggle, и успешным реальным вызовом.
3. **Пригодна для исторического triage.** Это отдельный результат сравнительного теста на одинаковом размеченном корпусе. Успешный API-вызов ещё не означает хорошее рассуждение.

Для каждой модели и каждого variant вести эти статусы отдельно. Не переносить состояние старой DevCoveer-инсталляции в новый Kaggle runtime: OpenCode показывает модели доступного проекта/workspace; подключение и credentials другого проекта автоматически не переносятся.

## 3. Как проверять фактическую доступность внутри Kaggle

OpenCode устанавливается официальным v2 installer в новый пустой `HOME` непосредственно внутри Kaggle. Для CLI используются собственные чистые `HOME` / XDG dirs. Не копировать в них host `auth.json`, не передавать `OPENCODE_API_KEY` и не требовать входа в аккаунт.

`GET https://opencode.ai/inference/v1/models` можно запрашивать отдельно как информационный источник, но он не является обязательной частью inference path. HTTP 403 означает только, что endpoint не вернул каталог в данной конфигурации. Это не означает, что OpenCode CLI не может вызвать бесплатную модель: в v16/v17 CLI успешно выполнил 8 вызовов при том, что каталог вернул HTTP 403.

Критерий реальной runtime availability — конкретный успешный `opencode run --standalone --format json --model <id>` в том же Kaggle runtime и в signed-out HOME. В `opencode-model-inventory.json` отдельно фиксировать:
- статус информационного API каталога и безопасные сведения, если список прочитан;
- проверенные fallback candidates и ссылку на smoke-run, в котором они ответили;
- в основном run receipt — каждый физический inference attempt, точный model ID, context, status, время/ошибку и последний использованный model ID.

Не считать произвольную запись каталога автоматически разрешённым fallback. Текущий allowlist формируется только из моделей, которые прошли реальный clean signed-out smoke test: см. §15. Нулевой input price из каталога, если каталог доступен, не является гарантией квоты или качества.

Документация OpenCode:
- [Models: проектная доступность и free models](https://opencode.ai/docs/models/)
- [Model list API](https://opencode.ai/docs/console/api/models/)
- [Console models и текущие тарифные статусы](https://opencode.ai/docs/console/models/).

## 4. Публичный каталог OpenCode: бесплатные кандидаты

На дату этого снимка официальная страница Console Models показывает следующие модели с бесплатной ценой входа. Для вызова через OpenCode используется provider-qualified ID `opencode/<model-id>`.

| Model ID | Название из каталога | Kaggle inference |
|---|---|---|
| `opencode/big-pickle` | Big Pickle | **Успешный clean signed-out CLI smoke в v16** |
| `opencode/muse-ember-1.1-free` | Muse Ember 1.1 Free | **Успешный clean signed-out CLI smoke в v17** |
| `opencode/tidepool-alpha-free` | Tidepool Alpha Free | Проверка v17: model unavailable / no route |
| `opencode/iceman-free` | Iceman Free | Проверка v17: rate-limit/429, затем timeout; не включён в allowlist |
| `opencode/deepseek-v4.1-flash-free` | DeepSeek V4.1 Flash 1214 Free | **Успешный clean signed-out CLI smoke в v17** |
| `opencode/flint-v1.1-free` | Flint 1.1 Free | **Успешный clean signed-out CLI smoke в v17** |
| `opencode/hy4-flash-free` | Hy4 flash Free | **Успешный clean signed-out CLI smoke в v17** |
| `opencode/mimo-v2.6-flash-free` | MiMo-V2.6-Flash Free | **Успешный clean signed-out CLI smoke в v17** |
| `opencode/nemotron-3.5-lightning-free` | Nemotron 3.5 Lightning Free | **Успешный clean signed-out CLI smoke в v17** |
| `opencode/nemotron-3.5-super-vl-free` | Nemotron 3.5 Super VL Free | **Успешный clean signed-out CLI smoke в v17** |
| `opencode/subq-savant-1.4-free` | SubQ Savant 1.4 Free | Проверка v17: model unavailable / no route |
| `opencode/jev-1.13-free` | Jev 1.13 Free | Проверка v17: model unavailable / no route |

Это каталог публично заявленных бесплатных вариантов, а не результат проверки доступности конкретного Kaggle API key. Официальная страница отдельно предупреждает, что некоторые варианты бесплатны ограниченное время или имеют собственный daily request limit. Нельзя считать квоты разных моделей независимыми, пока это не показано реальными вызовами.

## 5. Отдельный снимок каталога DevCoveer

На 23.12.2026 `list_models(provider="opencode", verified_only=false)` вернул 95 активных записей каталога, среди которых 10 помечены как `free=true`:

| Model ID | Отображаемое имя |
|---|---|
| `opencode/big-pickle` | Big Pickle |
| `opencode/deepseek-v4.1-flash-free` | DeepSeek V4.1 Flash 1214 Free |
| `opencode/flint-v1.1-free` | Flint 1.1 Free |
| `opencode/hy4-flash-free` | Hy4 flash Free |
| `opencode/iceman-free` | Iceman Free |
| `opencode/mimo-v2.6-flash-free` | MiMo-V2.6-Flash Free |
| `opencode/muse-ember-1.1-free` | Muse Ember 1.1 Free |
| `opencode/nemotron-3.5-lightning-free` | Nemotron 3.5 Lightning Free |
| `opencode/nemotron-3.5-super-vl-free` | Nemotron 3.5 Super VL Free |
| `opencode/subq-savant-1.4-free` | SubQ Savant 1.4 Free |

DevCoveer catalog reported these entries active/connected and task-routing-ready, but runtime health was `unknown`, no live probes were performed, and `verifiedAt` was empty. This is a separate, older installation and not a Kaggle availability test. It also did not list the public-catalog candidates Tidepool Alpha Free and Jev 1.13 Free at that snapshot.

## 6. Резервный выбор после provider quota

Notebook использует primary `opencode/big-pickle`, затем проверенный allowlist из §15. Все вызовы идут через один OpenCode CLI в том же clean signed-out HOME.

1. В начале обычного triage сначала пробовать настроенную primary model `opencode/big-pickle`.
2. При явном `provider_free_limit` не повторять исчерпанную модель в этом run; последовательно попробовать оставшиеся model ID из clean signed-out allowlist.
3. Для каждого физического вызова записывать model ID, variant (если задан), context/task, результат и retry metadata. Не делать слепых повторов при timeout, unknown error или no-route.
4. Успешный ответ альтернативной модели проходит ту же JSON/schema validation и тот же неизменённый high-confidence gate. Не менять prompt, критерии keep, crawler budget или очередь ради выбора модели.
5. Если все проверенные варианты исчерпаны или inference недоступен, завершить run как `partial`. Не ставить scan mark на незавершённый пост и не записывать его как `exclude`; он должен оставаться доступен следующему циклу.

API catalogue 403 не блокирует этот путь и не является основанием менять credentials/permissions. Новые модели не добавлять в automatic fallback до отдельного реального signed-out smoke test.

Smoke test подтверждает доступность CLI-модели, но не её пригодность для исторического отбора. Все альтернативы имеют `quality unknown`, пока не завершён сравнительный benchmark по §7 и ручной аудит по UR-027.

## 7. Отдельная оценка качества моделей

Доступность, скорость и качество рассуждения — независимые метрики. Перед тем как считать модель штатным triage fallback:

- На одном и том же фиксированном наборе исходных постов прогнать одинаковый prompt, source context, schema и лимиты; менять только model ID/variant.
- Использовать уже вручную проверенный v7 набор из 47 постов как начальную калибровочную базу после фиксации gold labels. Отдельно добавить regression cases: анонс выставки «Багаж истории» (`wall-229570191_352`) и repost о кирхе Побетена (`wall-43714477_1175`).
- Пост #10 `wall-68052913_4528` пока имеет только `triage_error` и **не является gold negative/positive**. Сначала его нужно вручную оценить; ошибка доступности модели не создаёт метку качества.
- Считать confusion matrix, keep precision/recall, false negatives по важным историческим темам, корректность JSON/schema, объяснимость решения, обоснованность historical anchor/commentability и стоимость/задержку. Размеченные ответы оценивать вслепую относительно model ID, затем сравнивать результаты по моделям.
- Не ранжировать модели по одному smoke test и не присваивать «хорошее мышление» только по fluent rationale. Сохранить raw metrics и конкретные false positive/false negative примеры в отдельном calibration report.

До получения этого benchmark все альтернативы имеют статус **quality unknown**. Успешный fallback допускается для диагностического продолжения калибровочного run, но его keep/maybe/exclude всё равно подлежит полному ручному audit по UR-027. Production и расписание остаются выключенными.

## 8. Текущий вывод

На 24.12.2026 подтверждены OpenCode CLI v2.6.7 и clean signed-out inference внутри Kaggle без `OPENCODE_API_KEY` и без host `auth.json`. Полный мониторинговый цикл v18 использовал этот же режим и реально выполнил fallback.

- v16: `opencode/big-pickle` — реальный ответ успешен, exit 0.
- v17: 7/11 дополнительных бесплатных text candidates дали успешный ответ.
- v18: 35 физических inference requests; 34 успешных, 1 quota rejection. Primary Big Pickle получил `provider_free_limit`, после чего DeepSeek V4.1 Flash Free продолжил цикл до `COMPLETE`.
- Итого 8 моделей прошли clean signed-out inference smoke; в v18 реально использованы Big Pickle и DeepSeek.
- 3 кандидата v17 вернули no-route/model unavailable; `opencode/iceman-free` завершился timeout после rate-limit/429.
- GET `/inference/v1/models` вернул HTTP 403. Это ограничение именно endpoint каталога; оно не ограничивает CLI inference и не требует менять credentials или permissions.
- Монитор v18 завершился `complete`: 26 wall-post decisions, 8 source samples, 6 high-confidence Preview candidates. VK writes = 0.
- Альтернативные модели пока не прошли benchmark качества исторического triage. Не считать свободный доступ smoke test достаточным основанием для повышения качества/автоматической публикации.

Точный per-model ledger и receipts: §§15–16 и RESTORE_CONTEXT.md §9.18.

## 9. Live v11: подтверждённая inference-доступность и текущая квотная оценка — 23.12.2026

Kaggle Notebook version #11 реально завершился через DevCoveer existing RKB launcher. В exact run receipt присутствуют 35 отдельных model-usage rows:
- 28 контекстов post;
- 7 контекстов new source;
- 0 vision;
- 35 статусов inference_ok;
- 0 provider_free_limit;
- 0 ошибок triage.

Во всех 35 строках model_id = opencode/big-pickle. Это подтверждает, что эта модель и текущий key/runtime смогли обработать 35 последовательных вызовов в одном run. Это **не подтверждает**, что её quota равна 35 или что следующий вызов обязательно пройдёт. История v7 содержит 39 успешных решений перед следующим 429/provider.free-limit; в v10 первый inference остановился по уже исчерпанной квоте, не показав пропускную способность. Эти точки не задают фиксированный потолок. Наблюдавшийся retryAfterMs для v7 составлял 3,771,000 ms; в v11 retry/quota отказов не было.

Key-bound GET https://opencode.ai/inference/v1/models в v11 завершился HTTPError (снимок 2026-12-23T10:15:26Z). Файл opencode-model-inventory.json сохранён, но содержит status=unavailable, error_type=HTTPError, models_count=0. Поэтому:
- Никакая альтернативная бесплатная text-модель не была подтверждена через этот endpoint.
- Fallback не запускался: primary model не вернула provider_free_limit.
- Нельзя утверждать, что квоты других моделей независимы или что другие модели доступны в Kaggle.
- Публичные/DevCoveer каталоги из §§4–5 остаются только списком кандидатов, не заменяют key-bound runtime inventory.

Экспериментальное решение: оставить 28 monitored wall decisions +10 crawler sample decisions +4 discovery pages до следующего сравнимого запуска, не повышая cap после единственного удачного run. В v11 реально выполнено 28+7=35 логических решений, 35 физических вызовов. Это означает, что crawler не был вытеснен monitor-first порядком в данном run. Если повторные runs регулярно показывают доступную квоту и обе очереди растут, cap можно постепенно пересматривать; если появляются quota stops — фиксировать exact model/context/retryAfterMs и завершать run partial, не переводить незавершённое inference в exclude.

Текущая классификация:
| Модель / состояние | Evidence |
|---|---|
| opencode/big-pickle — runtime доступность | Подтверждена: 35/35 inference_ok в v11 |
| opencode/big-pickle — квотный предел | Не установлен; нет доказанного фиксированного потолка |
| Любые альтернативные free text models | Не подтверждены key-bound inventory или inference smoke test |
| MiMo / Nemotron vision candidates | Не вызывались; доступность и качество не подтверждены |
| Fallback branch | Не был задействован в v11; live acceptance отсутствует |

Полные receipts, SHA артефактов, точный Kaggle version и SQLite readback сохранены в RESTORE_CONTEXT.md §9.9. Следующий run должен использовать v11 checkpoint и после каждого запуска обновлять эту таблицу по реальному model-usage ledger.


## 10. Live v12: 37 text inference successes + one vision call — 23.12.2026

Kaggle Notebook version #12 completed with monitor receipt `complete`. Exact model-usage ledger in `run-receipt.json` contains 38 physical attempts and 38 successful responses:
- **28 post text requests** to `opencode/big-pickle`, all `inference_ok`;
- **9 new-source text requests** to `opencode/big-pickle`, all `inference_ok`;
- **1 vision request** to `opencode/mimo-v2.6-flash-free`, `inference_ok`;
- quota rejections 0; triage errors 0.

Thus v12 has 37 successful Big Pickle text requests and a separate Mimo vision request. The Mimo call is not a text-fallback success and must not be added to the observed Big Pickle text throughput. The reviewed post was 2398; its visual inspection returned an architectural-detail observation but did not change the post's `maybe` outcome. Only one vision request was made, so this is a runtime smoke observation, not a quality benchmark. The configured `opencode/nemotron-3.5-super-vl-free` was not called.

The key-bound `GET https://opencode.ai/inference/v1/models` still returned `HTTPError` at 2026-12-23T11:47:55Z. The saved inventory has `status=unavailable`, `models=[]`, `error_type=HTTPError`. It therefore did not enumerate the active models. A direct, explicitly configured Mimo vision call succeeded independently of this inventory lookup; this does not establish Mimo as a free text fallback.

Post-audit results are 3 model `keep`, 8 `maybe`, 17 literal model `exclude`. One of the three `keep` results (post 9843, the “Дом пожарных” demolition announcement) failed the high-confidence gate because its media remained unverified. Two passed and appear in Preview. In the v12 implementation, `opencode_excluded=18` counts all posts not shortlisted, including that one keep rejected by the gate; it is **not** identical to the model's literal `exclude` decision. The follow-up code adds `opencode_decision_excluded` and `high_confidence_gate_rejected/passed` for explicit accounting.

Quota calibration across completed runs:
| Run | Text requests successfully completed | Vision | Quota rejection |
|---|---:|---:|---:|
| v11 | 35 (28 post +7 source) | 0 | 0 |
| v12 | 37 (28 post +9 source) | 0 text-fallback; one separate vision | 0 |
| v7 historical failure boundary | 39 successful posts before a subsequent 429/free-limit | 0 recorded | 1 after the 39 successes |

These observations still do **not** define a guaranteed fixed free quota. Continue with 28 monitor /10 crawler /4 discovery caps for another comparable run; do not increase the cap based on v12 alone. Keep text and vision request accounting separate. Do not claim a model list or fallback availability from an unavailable inventory endpoint.

Full v12 receipts, hashes, SQLite reconciliation, post-level audit and checkpoint lineage: RESTORE_CONTEXT.md §9.11. The updated decision/gate and VK request counters for the next run are listed in §9.12.


## 11. Live v13: provider free-limit and crawler starvation under monitor-first ordering — 23.12.2026

Kaggle v13 completed at kernel level, but the inner monitor receipt was `partial`. The exact physical model ledger contained 26 Big Pickle post attempts: **25 `inference_ok`, one `provider_free_limit`**, zero other inference errors, with no `retry_after_ms` supplied. No source or vision requests were made. The stop occurred during `monitor_wall_triage`.

The monitor handled 26 new posts: 25 assessments and one triage error. Audit outcomes were 4 keep, 6 maybe and 15 literal exclude; one post had `triage_error`. Four keep candidates passed the high-confidence gate and were saved to Preview. The run-level decision/gate counters were locally computed but not all initialized in the outer aggregator, so v13's receipt does not carry all three new fields; raw audit and Preview independently support the four saved keep items. The current PR initializes and propagates the fields.

Crawler discovery continued after the monitor quota stop: four pages, 64 new unique IDs (17 communities,47 profiles). It reached **zero source sample attempts and zero source triage decisions**, not because the queue was empty, but because monitor-first ordering consumed the provider's remaining text capacity before the crawler sample stage. This is a concrete starvation observation.

The next implementation changes only the order of the existing cycle: crawler discovery → up to ten crawler source samples → up to 28 monitored wall decisions. It does not claim a reserved provider quota; it gives crawler priority within the same shared quota pool. If source triage hits the quota first, discovery remains stored and monitor is skipped; if monitor hits it, crawler has already had its opportunity. Caps remain 28/10/4, with vision and fallback counted separately.

The exact numeric VK count worked in v13: `vk_requests_count=30`, `vk_requests_made=true`; 26 wall pages and four discovery pages, no VK rate limit. `/models` remained unavailable (HTTPError; no model catalogue inferred). Full run and SQLite evidence are in RESTORE_CONTEXT.md §9.13.


## 12. Live v14: shared free pool still exhausted at the first crawler source request — 23.12.2026

Kaggle v14 used the crawler-first Notebook and the exact v13 SQLite checkpoint. Kernel COMPLETE, monitor receipt PARTIAL. The physical model ledger contains exactly one call: `opencode/big-pickle`, context `new source -211726961`, status `provider_free_limit`. Successful responses=0, quota rejections=1, retry_after_ms=null, fallback calls=0, vision calls=0. The key-bound /models inventory remains unavailable (HTTPError; models=[]).

This followed v13 by about 28 minutes: v13 had 25 successful Big Pickle post inferences and then provider_free_limit; v14's first source inference attempt was again rejected. This is evidence that the usable free pool was still exhausted across runs or consumed by other usage during the interval. It does **not** establish the exact reset window, total quota or a 25-call per-run limit. No retry interval was supplied, so do not invent one.

Fair-share order outcome:
- Crawler discovery completed 4 pages and added 70 IDs (22 communities/48 profiles).
- One community source sample was successfully read (5 posts), then its first model assessment failed with provider_free_limit. The source remains in state=new, without an include/review/exclude decision, so it remains retryable.
- Monitor wall triage was not started. Post requests=0. This was the deliberate crawler-first priority, not an empty monitor roster.
- VK requests=6, rate_limit=false, no comments/posts sent.
- Decision/gate receipt fields all exist and are zero; numeric vk_requests_count=6 and boolean vk_requests_made=true. The complete receipt agrees exactly with SQLite runs.metrics_json.

Quota calibration:
| Run | Big Pickle successes | Big Pickle quota rejects | First task stopped |
|---|---:|---:|---|
| v11 | 35 (28 post +7 source) | 0 | completed |
| v12 | 37 (28 post +9 source) | 0 | completed |
| v13 | 25 | 1 | monitor wall triage |
| v14 | 0 | 1 | first crawler source triage |
| v7 historical | 39, then a later 429 | 1 | post triage |

These counts are per-run observations, not a provider quota definition. The consecutive v13/v14 rejections mean the provider pool remained exhausted at least through the next run. Do not start v15 immediately against the same exhausted key state; wait for evidence of capacity (for example a later provider response or an explicit retry signal), and do not probe repeatedly with extra requests. Keep configured caps 28/10/4; phase priority has already been tested and no further quota tuning is justified by zero-capacity v14.

Full receipt, per-run counters, queue/lease explanation, SQLite and hashes: RESTORE_CONTEXT.md §9.15.

## 13. Историческая диагностика HTTP 403 — вывод пересмотрен 24.12.2026

В v14/v15 `GET /inference/v1/models` вернул HTTP 403. Первоначальный вывод, что для inference обязательно нужно изменить права `Models: Read` / `Models: Request`, оказался неверным. Он смешал API чтения каталога с OpenCode CLI inference.

v16/v17 доказали, что OpenCode CLI v2.6.7 может вызывать бесплатные модели в Kaggle с пустым HOME и без API key/auth.json, даже когда этот endpoint возвращает 403. Следовательно:
- не просить владельца менять API permissions ради мониторинга;
- не требовать ключ или host auth для OpenCode;
- оставлять HTTP 403 только как `inventory.status=unavailable`;
- запускать CLI по clean signed-out пути и использовать только реально проверенные модели из §15.

Исторический факт 403 сохраняется, но он не является блокером CLI inference и не должен влиять на fallback.

## 14. Live Kaggle v15: the HTTP 403 is an inventory-only failure — 23.12.2026

Kaggle version **15** ran through the existing DevCoveer RKB launcher and official Kaggle SDK/CLI on the existing private kernel `zigomaro/rkb-vk-comments-monitor` (ID 154177798). Kernel status `COMPLETE`; monitor receipt `partial`. It continued from exact v14 SQLite and did not change phase order or caps.

The key-bound `GET https://opencode.ai/inference/v1/models` returned HTTP 403 and saved `error_type=HTTPError` / `http_status=403` in the Kaggle artifact. A second read-only GET using the other configured credential also returned HTTP 403. This proved only that the model-list endpoint did not return a catalogue for those requests.

The v15 physical inference ledger contains exactly one request: `opencode/big-pickle`, context `new source -211726961`, status `provider_free_limit`; successful responses=0, quota rejections=1, retry_after_ms=null. v15 ran about 65 minutes after v14 and still received the quota stop. This does not establish a provider reset window or fixed quota.

At the time, the catalogue HTTP 403 was incorrectly described as a blocker for fallback and a need for `Models: Read` / `Models: Request`. That conclusion is withdrawn. v16/v17 subsequently proved clean signed-out CLI inference for eight free models despite the same inventory endpoint returning 403; v18 then completed a full monitor cycle by falling back from Big Pickle to DeepSeek without an OpenCode credential. See §§13, 15, 16 and RESTORE_CONTEXT §9.18.

v15 read four discovery pages and added 61 IDs (9 communities /52 profiles), read one community sample (five posts), then skipped monitor-wall triage. VK requests=6, rate limit false, writes=0, Preview=0. The sample is from «Сама Меньшова»; all five posts were manually checked and are unrelated to regional history, but because inference failed the source remained `new` and retryable rather than being marked `exclude`.

Independent SQLite readback confirmed one partial `runs` row whose `metrics_json` exactly equalled the run receipt. v15 SQLite was 819,200 bytes, SHA256 `413e3dbfb6ae7af57a1495bff3f005909b56bb1d6d45766857335612b26cd1f4`; it was the checkpoint restored by v18. Full details and artifact hashes: RESTORE_CONTEXT.md §§9.16 and 9.18.

## 15. Live clean signed-out OpenCode smoke v16/v17 — 24.12.2026

Оба запуска прошли через существующий DevCoveer → RKB workspace → официальный Kaggle SDK/CLI маршрут и использовали прежний private kernel `zigomaro/rkb-vk-comments-monitor`, kernel ID `154177798`. Это отдельные диагностические Notebook versions; они не подключали VK session, не имели Dataset inputs и не изменяли v15 SQLite checkpoint.

### Условия чистоты

- OpenCode v2 installer запущен непосредственно внутри Kaggle.
- Новый пустой `HOME`: `/kaggle/working/opencode-clean-home`, отдельные XDG dirs.
- `OPENCODE_API_KEY` не передавался; host `~/.local/share/opencode/auth.json` не читался/не копировался.
- `opencode auth list` сообщил `No authenticated integrations`.
- Установка и CLI вызовы работали в том же clean environment.
- В обоих запусках `VK session=false`, `input_datasets=[]`, `comments_or_posts_sent=false`.

### v16 — primary Big Pickle

- Run: `opencode-clean-smoke-20261223T230745Z-e2fa56b3`, kernel version #16.
- Kaggle: `COMPLETE`; launcher terminal receipt: `2026-12-23T23:12:16.760298Z`.
- CLI: `opencode v2.6.7`.
- Model: `opencode/big-pickle`.
- Command: `opencode run --standalone --format json --model opencode/big-pickle ...`.
- Result: success; exact response `OPENCODE_CLEAN_INFERENCE_OK`; exit code 0; 4.21 s; reported cost 0.
- Receipt: `artifacts/codex/kaggle/rkb-comment/opencode-clean-smoke-20261223T230745Z-e2fa56b3/output/opencode-clean-smoke-receipt.json`.
- SHA256: `1679dd14bd2e88cc7c9b358c0358d5722a7ea433bd5f11d7106236ab4b3aa2f5`.

### v17 — fallback candidates

- Run: `opencode-clean-smoke-20261223T231303Z-5cad4015`, kernel version #17.
- Kaggle: `COMPLETE` at `2026-12-23T23:18:34.867655Z`.
- Same clean signed-out conditions and CLI v2.6.7.
- 11 distinct candidates physically attempted; 7 successful:
  - `opencode/deepseek-v4.1-flash-free`
  - `opencode/mimo-v2.6-flash-free`
  - `opencode/nemotron-3.5-lightning-free`
  - `opencode/nemotron-3.5-super-vl-free`
  - `opencode/muse-ember-1.1-free`
  - `opencode/flint-v1.1-free`
  - `opencode/hy4-flash-free`
- 3 unavailable/no-route: `tidepool-alpha-free`, `subq-savant-1.4-free`, `jev-1.13-free`.
- `iceman-free`: rate-limit/429 followed by 75-second timeout; excluded from automatic fallback for now.
- Receipt: `artifacts/codex/kaggle/rkb-comment/opencode-clean-smoke-20261223T231303Z-5cad4015/output/opencode-clean-smoke-receipt.json`.
- SHA256: `97dc89db37324db04d71a4bf6ada42c816571922319736fe60603c0c8c3e1b09`.

### Решение для Notebook

- Primary remains `opencode/big-pickle`.
- Automatic text fallback allowlist consists only of the seven successful v17 models above; Big Pickle is primary and passed v16.
- Fallback occurs only on the already handled explicit `provider_free_limit`; no automatic retries for generic failures, model unavailable, rate-limit timeout or unknown outcomes.
- The HTTP 403 API catalog remains informational and cannot empty the verified allowlist or block CLI inference.
- These are availability smoke tests, not historical-triage quality tests. Quality stays unknown until the fixed gold-set benchmark and UR-027 manual audit.
- This evidence supersedes the earlier key/permission assumptions in §§3, 6, 8, 13 and 14. No owner credential or permission action is required.

## 16. Live monitor v18: fallback executed in the full clean signed-out Kaggle cycle — 24.12.2026

This is end-to-end availability evidence, beyond the isolated v16/v17 smoke tests. The monitor installed OpenCode in a fresh signed-out Kaggle HOME, ran the configured source/post triage, encountered a real primary-model quota rejection, selected a verified fallback and completed the cycle.

### Run identity and runtime

- Existing kernel: `zigomaro/rkb-vk-comments-monitor`, ID `154177798`, version #18. No new slug.
- Run: `rkb-vk-comments-monitor-2612232330a63dfc`; inner monitor: `rkb-vk-monitor-20261223T233538Z`.
- Kaggle: `COMPLETE` at `2026-12-23T23:45:50.274059Z`; inner run `complete`, `stop_reason=completed`, `stop_stage=cycle_complete`.
- OpenCode CLI: v2.6.7; fresh `/kaggle/working/opencode-clean-home`; no `OPENCODE_API_KEY`, no host `auth.json`, no OpenCode login/auth. The separate encrypted input contained only the existing VK session.
- Inventory API `GET /inference/v1/models` returned HTTP 403. The CLI calls still worked.

### Actual physical inference ledger

- Primary `opencode/big-pickle`: one `inference_ok`, then one `provider_free_limit`.
- Fallback `opencode/deepseek-v4.1-flash-free`: 33 successful calls, including the retry of the decision that first hit the primary quota rejection.
- Total physical requests: 35; successful: 34; quota rejections: 1; OpenCode triage errors: 0.
- Task split: 26 post requests, 9 source requests, 0 vision requests.
- Last used model: `opencode/deepseek-v4.1-flash-free`.
- This proves the existing `provider_free_limit` fallback path is operational in the full monitor cycle without credentials. It does not establish a permanent quota or comparative quality superiority.

### Seven-model clean signed-out fallback allowlist

The automatic fallback list is still limited to the seven IDs that passed actual signed-out CLI inference in v17:

- `opencode/deepseek-v4.1-flash-free`
- `opencode/mimo-v2.6-flash-free`
- `opencode/nemotron-3.5-lightning-free`
- `opencode/nemotron-3.5-super-vl-free`
- `opencode/muse-ember-1.1-free`
- `opencode/flint-v1.1-free`
- `opencode/hy4-flash-free`

v18 physically used only DeepSeek as fallback. The other six alternatives were not needed in this run.

### Full monitor outcome

- 2,550 wall/sample posts fetched; 28 monitored wall sources scanned; 27 new wall posts.
- 26 post assessments: 7 keep, 5 maybe, 14 exclude; plus one deterministic prefilter rejection.
- 8 source samples completed; 39 crawler sample posts; source triage errors=0.
- High-confidence gate passed 6 and rejected 1; six Preview candidates saved.
- 52 VK API requests; VK rate limit false; no VK writes.

### Interpretation

The v18 result closes the runtime/authentication problem: a clean signed-out OpenCode CLI can install, make real model requests, survive a Big Pickle free quota rejection by switching to a verified free fallback, and finish the full read-only triage cycle. No owner-side API permission or OpenCode credential change is required.

The six Preview candidates are not published comments. Their factual relevance and rationale remain subject to normal human review; the smoke and inference success metrics establish availability, not model quality. For the full output, SQLite proof, queue leases and v15 continuity see RESTORE_CONTEXT.md §9.18.


## 17. Live monitor v22 — raw model ledger and enforced source isolation — 24.12.2026

The v22 full monitor run confirms the signed-out OpenCode route and the runtime-level no-external-search boundary on the same live cycle.

- Kernel: `zigomaro/rkb-vk-comments-monitor`, ID `154177798`, version #22; run `rkb-vk-comments-monitor-261224151700afc0`; inner monitor `rkb-vk-monitor-20261224T152009Z`; provider and inner status `COMPLETE/complete`.
- OpenCode model ledger: 39 physical requests, 37 successes and 2 explicit `provider_free_limit` responses. `opencode/deepseek-v4.1-flash-free` succeeded 37 times (27 post decisions and 10 source decisions); `opencode/big-pickle` received one quota rejection on a source decision; `opencode/mimo-v2.6-flash-free` received one quota rejection on optional visual review. Both quota rows had `retry_after_ms=null`. The same model/context pair was not re-requested after quota rejection.
- The model inventory endpoint remained unavailable (HTTP 403); this does not negate the actual successful CLI inference rows and is not Kaggle authentication evidence. The raw per-request ledger and derived group totals reconcile exactly.
- Actual runtime config had `websearch=false`; global Web Fetch permission was deny; OpenCode policies denied `websearch.use:*`, `tool.use:websearch:*`, and `tool.use:webfetch:*`. The 843,866-byte OpenCode log and 40,099-byte monitor log contained zero Web Search/Web Fetch references. The live source-isolation reconciliation check passed.
- Local RKB reader remained unavailable; RKB requests=0. No external Web Search/Web Fetch fallback was used.
- This is live availability/isolation evidence, not a model-quality benchmark. The 99/99 repository suite is tied to source commit `4318ca767e2069f82ffb47535545ced684373601`; later crawler-cap commits must be tested separately before the next Kaggle run.

Full manifest, exact request contexts/statuses and receipt hashes: `artifacts/codex/kaggle/rkb-comment/rkb-vk-comments-monitor-261224151700afc0/` and [RESTORE_CONTEXT.md §9.38](../../RESTORE_CONTEXT.md#938-v22-terminal-reconciliation--20261224).

## 18. Multi-model text inference scheduling — 24.12.2026

The existing clean signed-out Kaggle smoke evidence proves that the configured primary and seven alternate free text models can be called. The full v23 monitor nevertheless sent all 34 successful text requests to DeepSeek because the dispatcher began every decision on the same configured primary and only rotated after a quota error. That is a fallback path, not balanced use of per-model free capacity.

The runtime now round-robins across the configured primary plus the seven verified alternatives (deduplicated, maximum eight distinct IDs): after every successful ordinary text/source inference, the next logical decision starts with the next model; after explicit provider_free_limit, only that model is marked exhausted for the remainder of the run and the same decision proceeds to the next verified model. Do not retry the same model/context after a quota rejection. Explicit vision calls stay pinned and are accounted separately. The public model catalogue remains informational; HTTP 403 does not erase the experimentally verified allowlist.

New receipt fields: opencode_text_model_pool_size, opencode_text_model_pool_ids and opencode_text_model_rotation_next_index. Raw physical request ledger remains the evidence and grouped totals must reconcile.


## 19. Current PR implementation boundary after v24 — 24.12.2026

The round-robin dispatcher described in §18 is implemented in the code-bearing PR snapshot `e12397a70cecffdfbe42b8d84f4944a6a157e78d` (Notebook blob `aa9db9d2db0f0e2c95f1ed5ea0640665560e0ac3`; wiring tests blob `21e5bc0872f6c08fabbbf89150ad57c5ebfd9c01`). Later PR commits in this documentation repair may change README/Handoff/Worklog but not these code blobs; every window must fetch the live PR HEAD and confirm the blobs before branch-dependent work.

The v24 Kaggle attempt failed before the monitor and before any inference because the main Notebook code cell was serialized into one line and commented out. Therefore v24 provides **no live evidence** for round-robin or the 80-request cap. The repair preserves newline-per-source serialization and tests assignment-before-use for `run_result`, plus model rotation/exhaustion. Exact-current-PR-HEAD unit tests remain pending: no GitHub Actions run or commit status was returned for the verified latest PR HEAD at the time of this note. Do not claim prior 99/99 tests on an older commit as proof for the current branch. The next live monitor proof, if exact-head tests pass and v23 checkpoint is re-attested, is v25 / attempt 7/8 only. HTTP 403 from the informational model-catalog endpoint remains unrelated to signed-out CLI inference availability.



## 20. Temporary result-owner role — maximize useful free inference (25.12.2026)

The project now has a temporary **OpenCode Free Inference Utilization Owner** inside the existing rkb-comments lane. The canonical role, deliverables, anti-orphan rotation, metrics and graduation criteria are defined in [OPENCODE_FREE_INFERENCE_ROLE.md](OPENCODE_FREE_INFERENCE_ROLE.md). This is a result-owner role, not just model inventory maintenance. It covers monitor post triage, crawler/source triage, eligible vision and—once local PG is ready—OpenCode query planning, direct PG tool calls and passage interpretation.

### Exact current implementation gap

On the reviewed Notebook blob bfc620cd946bee8a0556ba7d194ecc0f5bf6869e:
- VERIFIED_FREE_TEXT_MODELS is a fixed list of **seven** fallback IDs; opencode/big-pickle is the configured primary. OPENCODE_TEXT_MODEL_POOL is therefore fixed at **eight** deduplicated IDs.
- The round-robin dispatcher advances after successful ordinary text/source responses and marks a model exhausted for the run after explicit provider_free_limit. That is a useful existing mechanism; it is not the final result.
- _refresh_opencode_free_model_inventory() reads /inference/v1/models if possible but filters discovered records through verified_ids from the fixed list. OPENCODE_FREE_TEXT_MODELS is then reset to VERIFIED_FREE_TEXT_MODELS. Thus even a successful catalogue response cannot add a newly listed free model to runtime dispatch.
- The current Notebook config has no OpenCode MCP/custom-tool registry for the RKB PG path. PG inference tasks cannot be counted as available tool work until the PG steward's supported restore + real OpenCode tool path is operational.
- Vision models and PG tool-capable models must be classified by their actual modality/tool support; a successful text-only smoke test does not qualify them for those tasks.

### v29 quantitative baseline

The verified v29 receipt reports **53 physical attempts: 44 inference_ok, 8 provider_free_limit, 1 invalid_json (vision)**. All eight configured text IDs were used; all eight had been marked exhausted by run end. Logical monitor triage was 27 attempted / 26 assessed / 1 error; crawler/source triage was 18/18/0. The run stopped partial at post34667. The local PG funnel reported 14 planned query strings but **0 actual local search/tool calls**. The baseline is evidence for one run only, not a fixed quota or guaranteed future throughput.

Historical clean signed-out tests in §§15–17 proved eight model IDs at a previous point. The documented unavailable/rate-limited public candidates are historical evidence, not permanent exclusions; retest in the current Kaggle runtime only when a safe, useful smoke test is justified. Never retry a known quota/no-route model repeatedly in the same run.

### Free-model discovery sources and cost safety

- [OpenCode model list API](https://opencode.ai/docs/console/api/models/) describes the Console workspace list and public OpenCode inference list. The /inference/v1/models endpoint may be unavailable (historical HTTP 403) and remains informational, not a launch blocker.
- [OpenCode free models](https://opencode.ai/docs/models/) documents the no-input-price free-model definition. When price metadata is available, check input/output/variant/multipliers rather than assuming a model is zero-cost from its name.
- The Console model list endpoint requires a key with Models: Read. Do not copy host auth, add OPENCODE_API_KEY to Kaggle, request ACL changes or create a credential workaround just to enumerate models. Use the existing clean signed-out Kaggle boundary and only the permitted runtime-discovery methods.
- Maintain separate evidence flags for catalogued, zero-cost confirmed, clean signed-out runtime verified, capability verified (text/JSON/vision/tool call), and quality qualified. Do not collapse these into one “available” boolean.

### Role exit criteria (summary)

The role stays active until every discoverable candidate is classified, every runtime-verified zero-cost model is in the appropriate task-capability pool without a fixed count ceiling, compatible models receive fair traffic when relevant work is pending, local PG tool/result reasoning uses free compatible models, five comparable real run ledgers reconcile and show no unexplained idle compatible models, and two audited post-tuning runs preserve existing quality gates. The remaining queue must be resumable after quota exhaustion. The role then closes through a Slack RESULT; accepted routing remains ordinary project behavior.


## 21. Current DevCoveer catalogue snapshot and visual-review tail — 25.12.2026

A read-only `list_models(provider="opencode", verified_only=false)` snapshot during the 25 December FIOO window returned **96** model records, of which **9** carried `free=true`: Big Pickle, DeepSeek V4.1 Flash Free, Flint 1.1 Free, Hy4 Flash Free, Iceman Free, MiMo V2.6 Flash Free, Muse Ember 1.1 Free, Nemotron 3.5 Lightning Free and Nemotron 3.5 Super VL Free. Eight correspond to the existing primary-plus-seven fallback IDs; Iceman is the only additional catalogue entry. The v17 signed-out Kaggle smoke had already recorded Iceman as HTTP 429 followed by a 75-second timeout; it is not safe to re-probe it repeatedly or to insert it into the runtime pool without a new-run reason.

**Do not interpret this host registry as Kaggle verification.** The current DevCoveer host registry showed Big Pickle as `available_recent_success`; the other eight free entries were `unknown`. Calling `verified_only=true` still returned all 96 rows and a warning that the inference-verification receipt was unavailable. The records expose only the `free` boolean, available variant names and generic `reasoning/toolcall` flags; they do not carry explicit input/output/variant price fields or vision-specific modality evidence. Consequently this snapshot is a discovery/cost-candidate inventory, not proof of clean signed-out Kaggle access, zero cost across variants, JSON schema support, image review or MCP tool calling.

Exact Notebook source at PR HEAD `936b0a3ad0115c7103b0b699484b85f88cb5caa5` confirms the fixed eight-ID dispatch and a second pricing defect: `_refresh_opencode_free_model_inventory()` admits only IDs already in the static `verified_ids` set and resets the discovered pool to that same static list; it tests only `cost.text.input.price == 0`, not output or variant/multiplier cost. The public `/inference/v1/models` route has historical HTTP 403 evidence and remains informational. Preserve the clean signed-out boundary; do not add credentials or use host auth as a workaround.

### Visual review has a permanent false-negative path

The same exact Notebook/module review confirms that Notebook cell 4 clamps visual review to 2 posts/run. A third post satisfying `should_request_visual_review()` is annotated `visual_status="run_budget_exhausted"` without a visual request. The triage still has `media_unverified=true`. `collect_wall()` then marks a keep that fails UR-025 as `excluded`, or a maybe as `maybe`; `was_scanned()` treats any scan mark as already processed on future wall reads. An actual unavailable/quota visual call similarly returns the original unverified triage with an unavailable status and still reaches that marking path. This is a code-path defect with potential permanent false negatives.

Acceptance test after the active v30 run: feed three visual-eligible posts under the present two-review cap; the third must remain resumable and unmarked as terminal excluded/maybe, then be re-evaluated when capacity returns. Include a vision-unavailable/quota case. Keep UR-025 and social-fit rules unchanged. No inference probe or Kaggle run was performed for this snapshot.

## 22. FIOO catalogue discovery is now unbounded by the old allowlist — 25.12.2026

### Exact implementation

- PR #1 exact HEAD `81027d35f3693e6f62adadfed86e25c0ab3e752b` (OPEN/unmerged); commits `03a8c9e6932e3faf8c52feaf9ef43f2539d7e079` and `81027d35f3693e6f62adadfed86e25c0ab3e752b`. Notebook blob `8c9be40b9b2eddbacd61f7526da76fa1412b7cbc`, wiring-test blob `5431d1060e925165a7ad1968f1583d612c8288d3`.
- The previous `verified_ids` allowlist filter and unconditional fallback reset have been removed. On a successful complete `/inference/v1/models` response, the code inventories all OpenCode-owned chat models, retains cost/modalities/capabilities/variants and builds a dynamic zero-text-cost/text-compatible candidate pool. It requires explicit zero `cost.text.input.price`, `cost.text.output.price`, all explicit text/cache read/cache write/variant prices zero, with no non-empty `cost.multipliers` metadata (multipliers remain excluded until their effective rate can be proven zero), and text in both input/output modality sets. Missing, unknown or non-zero text-related price is excluded. Image-specific cost stays distinct from text pricing. No fixed model-count ceiling is applied to successfully discovered candidates.
- If catalogue retrieval/parse is unavailable, the historically runtime-tested primary-plus-seven fallback remains available. A catalogue candidate is not yet a runtime-verified, tool-capable, vision-capable or quality-qualified model. Only ordinary actual task receipts may establish runtime success; `provider_free_limit`, no-route, timeout and invalid JSON remain distinct outcomes. No quota probes or extra inference were made in this window.
- New tests replace the former exact-eight assertion and provide 12+ free model fixtures, plus paid/unknown output, non-text, paid variant, cache-read/cache-write exclusions and fallback-on-catalogue-error coverage. Manual isolated helper fixture: 19 catalogue chat records, 13 text candidates and six exclusions. This is not the full repository test suite.

### Verification and unresolved provenance

- Exact PR HEAD blob readback matched the Notebook and test SHAs above. GitHub Actions workflow `Unit tests` (ID `464226357`) is ACTIVE; exact HEAD returned no workflow runs and no commit statuses via available read surfaces. CI/unittest is unverified, not green.
- v30 inventory GET returned HTTP403 while the receipt recorded `opencode_api_key_supplied=false`; no model request was made by this window. The public no-key model listing documentation and the generic signed-out provider documentation are inconsistent with that receipt and with earlier successful clean signed-out inference. Reconcile this non-secret transport/auth provenance through permitted existing runtime surfaces; do not add credentials, request ACLs or treat API listing failure as proof of provider inference failure.
- Current actual runtime evidence remains v30 only: 49 physical requests, 37 success, 8 quota, 2 timeout, 2 invalid JSON; old eight-model pool all exhausted. No new model has been runtime-verified by this implementation yet. FIOO remains active until task-compatible zero-cost pool receives fair successful traffic, receipts reconcile, five comparable runs and two clean audits are accepted.

## 23. Exact-head classifier/wiring unittest CI — 25.12.2026

- Exact PR #1 HEAD: 37561cf2d8a990fcdd264071814c420fb0d18b4e (OPEN/unmerged). FIOO Notebook blob 8c9be40b9b2eddbacd61f7526da76fa1412b7cbc; wiring test blob 5431d1060e925165a7ad1968f1583d612c8288d3.
- Existing Unit tests workflow ID 464226357 ran on the feature-branch push after one-line expansion of push.branches. Run #267 / ID 51829961400; job 160236249885; both compileall and full unittest steps passed. Log: Ran 133 tests in 0.580s, OK; the dynamic catalogue no-hard-ceiling test and unavailable-catalogue fallback test both passed.
- This closes the exact repository unittest/CI gap, not live inference acceptance. No model catalogue fetch, inference, quota probe or runtime qualification occurred in this window. v30's prior model-inventory GET still has unresolved HTTP403 provenance and only the old eight-model runtime pool has actual request receipts.
- Next FIOO evidence must come from genuine ordinary workload in the existing Kaggle runtime, separately classifying catalogue, zero-cost price metadata, signed-out access, task/tool/vision capability, data handling and reasoning quality. Do not probe models solely to consume quota and do not infer runtime availability from catalog membership.


## 24. Fresh DevCoveer host catalogue cross-check — 26.12.2026

Read-only host evidence obtained in Launcher window `3fc28806-7f73-4582-b3c1-08143ed84a8a`:

- The provider-filtered model-list call `provider="opencode"` returned `degraded/catalog_unavailable`, but unfiltered `list_models(verified_only=false)` and `list_models(verified_only=true)` both returned status `ok`, 96 OpenCode model entries and nine `free=true` entries. The verified-only request returned the same records, not a verified subset.
- The nine free-marked IDs are Big Pickle, DeepSeek V4.1 Flash Free, Flint 1.1 Free, Hy4 Flash Free, Iceman Free, MiMo V2.6 Flash Free, Muse Ember 1.1 Free, Nemotron 3.5 Lightning Free and Nemotron 3.5 Super VL Free. Every record advertises reasoning and toolcall, but runtime status is unknown, `verifiedAt=null`, and the records contain neither a `cost` nor `modalities` field. All nine are discovery candidates only; none obtains current clean signed-out Kaggle runtime, zero-effective-price, vision or quality qualification from this catalogue.
- `opencode-devcoveer.service` is loaded/active/running. The discrepancy between provider-filtered and unfiltered list surfaces is retained as a surface-specific observation, not a provider outage or permission request.
- The v30 in-Notebook inventory remains separately unavailable (HTTP403, empty dynamic catalogue); exact run receipt used the eight-ID clean-signed-out historical fallback. Current Notebook code has an uncapped strict-cost text pool when its own Kaggle catalogue succeeds; it does not consume DevCoveer host model records. Iceman remains excluded from the fallback because historical v17 produced 429 then timeout, no successful inference.
- Vision remains separate and statically restricted to two configured/default candidates in the current Notebook. The host catalogue has no image modality or image/variant billing evidence. Do not remove the cap or expand vision routing before exact cost, capability, runtime and quality receipts exist. No model or quota probes were performed.

FIOO remains active and NOT GRADUATED. This is a read-only discovery cross-check, not an inference/runtime acceptance event. Full exact IDs, model outcomes, source pins, and safety state are recorded in Worklog §9.98 and current Handoff.

## 25. Main v36 runtime ledger и исправление FIOO no-run интерпретации — 27.12.2026

### Точная текущая точка

- Main kernel: `zigomaro/rkb-vk-comments-monitor`, ID `154177798`, version36; outer run `rkb-vk-comments-monitor-261227v36aaaf76d`; inner run `rkb-vk-monitor-20261227T113818Z`. Provider COMPLETE, inner PARTIAL / `completed_with_errors`. Executable Notebook blob `90c8456fc776ce43b9c60b6b4ccbc6eb11ce93ad`, source commit `79f4010ca709f190078fbb9fc2dd221c2682c672`.
- v36 raw model-use ledger: **48 physical attempts =39 `inference_ok` +9 `provider_free_limit`**. Exact saved inventory SHA256 `c0ea60dc1a6eb92437bfdaa319581e21c9fe0176851bdb5179d01ec92fbe2b48`, 163,928 B, captured 11:38:17Z: 93 catalogue models, exactly nine `zero_text_cost=true` and nine `free_text_candidate=true`; the same nine IDs were represented in the run's exhausted ledger. This is a run-scoped result, not provider-wide exhaustion.
- Exact nine IDs: `opencode/big-pickle`, `opencode/mimo-v2.6-flash-free`, `opencode/deepseek-v4.1-flash-free`, `opencode/iceman-free`, `opencode/nemotron-3.5-super-vl-free`, `opencode/nemotron-3.5-lightning-free`, `opencode/hy4-flash-free`, `opencode/muse-ember-1.1-free`, `opencode/flint-v1.1-free`.
- Logical/Main results: 27 planned local RKB query strings, but `rkb_search` requests=0, SQL=0, passages/source IDs=0. The exact v36 audit records `unavailable/local_rkb_reader_not_bound`; this remains the independent PG Stage-C integration seam, not a reason to block ordinary text/source triage.
- Four quota-affected post IDs remained resumable in the v36 checkpoint: `2062`, `670`, `6239`, `453`. Do not mark unfinished posts scanned/excluded because model capacity ended.

### Why there was no later FIOO Kaggle evidence

FIOO windows `63a22563-52a4-4a94-922b-1c7a3f1189a6` and `f1dc89fd-082b-4acd-a1df-af41141557ff` ended with catalogue/host evidence only: **zero new Kaggle inference attempts and zero new per-model×task runtime receipts**. Their handoffs correctly said not to spend quota on standalone probes, but the next-step wording was operationally misread as waiting for a newly discovered model / a later Main run without actively unblocking that run. This was not evidence that the provider had become globally unavailable.

The correction is proven by:
- FIOO correction `1798384849.285769`: the exact v36 source uses a run-local exhausted set; fresh execution reuses the known zero-cost pool and should not wait for a tenth model.
- Independent source review `1798384890.988589`: `OPENCODE_EXHAUSTED_MODELS=set()`, `OPENCODE_MODEL_LIMITS={}` and rotation index 0 are initialized in a new Notebook process and are not restored from SQLite/Dataset.
- FIOO owner escalation `1798386582.787949`: the missing next normal Main run and the absence of fresh runtime receipts were raised as an operational delivery failure.

### Current host catalogue is not Kaggle acceptance

The separate DevCoveer host catalogue observation at 15:49:15Z returned 96 OpenCode records / nine `free=true`; `verifiedAt=null`. Big Pickle's last host success was `2026-12-27T10:59:22.763Z`, with no host attempts in the 1h/3h windows at that observation. These rows do not prove a clean signed-out Kaggle run, effective cost for every task/variant, JSON/tool/vision capability, or reasoning quality. They also do not invalidate the accepted v36 Kaggle runtime attempts.

### Binding operational correction

- Do not use absence of a new model ID, host-catalogue `verifiedAt=null`, or v36's exhausted set as a gate against the next genuine, guard-valid Main workload run.
- Do not run standalone quota probes. Let the next changed, source-pinned Main Notebook execution use its normal monitor/crawler workload to recheck the existing strict zero-cost candidate pool; each explicit quota response exhausts only that model for that one run, then routing continues to another eligible free candidate.
- Global Driver alone owns Main Notebook assembly/dispatch. Once its source/checkpoint/workspace/quality/provider guards are satisfied, it must launch the improved version and deliver the exact version-qualified raw ledger/readback. If a separate guard prevents dispatch, record its exact failure stage, evidence/operation ID and one concrete repair; do not label it a FIOO model-catalogue blocker.
- FIOO remains PARTIAL / NOT GRADUATED until task-specific runtime receipts, fair traffic, logical task reconciliation, backlog resumption, five comparable run ledgers and the existing audited quality criteria pass. No paid inference, standalone probes, credentials/ACL change or quality-gate weakening.

Latest official CLI recheck in this window still reports Main lastRunTime `2026-12-27T11:38:00.230Z` / provider COMPLETE and PG Lab lastRunTime `2026-12-27T10:02:52.760Z` / provider COMPLETE. As of `2026-12-27T15:55:50.657Z`, those clocks are 4h17m50s and 5h52m58s old respectively. The two targets remain independent; this FIOO correction does not change the PG Lab priority or authorize Main no-op/duplicate dispatch.


## 26. Exact v36 model × task runtime ledger — 27.12.2026

Source: `provider-v36-versioned-readback/run-receipt.json`, SHA256 `e0d69e487dd13455fdd26f6152607169ed697530be0f76fe0ac1225073b31ba3`. The raw `opencode_model_usage` array contains 48 rows; each was regrouped by model ID × task × status × variant. Grouped result contains 26 rows/groups and reconciles exactly to 48 physical attempts (`raw_grouped_exact=true`). All variants are `null`.

| Model | Post success/quota | Source success/quota | Physical attempts |
|---|---:|---:|---:|
| `opencode/big-pickle` | 3/1 | 2/0 | 6 |
| `opencode/mimo-v2.6-flash-free` | 3/1 | 2/0 | 6 |
| `opencode/deepseek-v4.1-flash-free` | 3/1 | 2/0 | 6 |
| `opencode/iceman-free` | 3/1 | 2/0 | 6 |
| `opencode/nemotron-3.5-super-vl-free` | 3/1 | 2/0 | 6 |
| `opencode/nemotron-3.5-lightning-free` | 3/1 | 2/0 | 6 |
| `opencode/hy4-flash-free` | 0/0 | 1/1 | 2 |
| `opencode/muse-ember-1.1-free` | 2/1 | 2/0 | 5 |
| `opencode/flint-v1.1-free` | 2/1 | 2/0 | 5 |
| **Total** | **22/8** | **17/1** | **48** |

Interpretation:
- All nine exact Kaggle inventory candidates with `zero_text_cost=true` and `free_text_candidate=true` produced at least one successful clean signed-out Kaggle text/source call in v36. Eight of nine also produced successful post calls; Hy4 was only exercised for source (one success, one quota) and had no post attempt. Thus the current source/post pool is runtime-observed, not merely catalogue-discovered. This proves these observed task types at the recorded v36 execution, not future availability.
- Totals: source 18 attempts =17 success +1 provider_free_limit; post 30 attempts =22 success +8 provider_free_limit. Overall 48 =39 success +9 quota. There were no other statuses in this raw ledger. Every quota response exhausts only that model for that one run.
- Do not interpret one quota response per model as proof that no future run can use the model. The exact Main Notebook resets its process-local exhausted set on a fresh execution. Re-evaluate the same pool in the next guard-valid normal workload; do not make a standalone quota probe or wait for a tenth model.
- Task/capability boundary: this establishes observed text/source/post inference only for `variant=null`. It does not establish vision acceptance, structured JSON/schema acceptance, or model-initiated PG tool/MCP acceptance. PG Stage-C remains separate: v36 planned 27 local RKB queries but actual local `rkb_search`=0, SQL=0, passages/source IDs=0 because `RKB_LOCAL_SEARCH` was not bound. Four quota-affected post IDs `2062`, `670`, `6239`, `453` remain resumable.
