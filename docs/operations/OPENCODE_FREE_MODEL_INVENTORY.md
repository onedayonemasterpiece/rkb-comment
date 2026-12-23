# OpenCode: бесплатные модели, доступность и резервирование

**Снимок:** 23 декабря 2026  
**Назначение:** зафиксировать проверяемый список кандидатов и способ определить, какие бесплатные модели действительно доступны конкретному OpenCode workspace в Kaggle.  
**Важно:** этот документ не утверждает, что все перечисленные модели уже доступны в Kaggle или прошли проверку качества.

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

## 3. Как получить фактический список внутри Kaggle

После установки OpenCode CLI и установки `OPENCODE_API_KEY` из существующего зашифрованного private input, до первого triage:

1. Выполнить аутентифицированный `GET https://opencode.ai/inference/v1/models` с тем же ключом, который использует Kaggle OpenCode. По документации OpenCode список с ключом ограничивается моделями, которые доступны workspace этого ключа. Альтернативный workspace-aware endpoint — `GET https://opencode.ai/console/api/v1/models` (требуется право Models: Read).
2. Сохранить только безопасную проекцию ответа: время снимка, OpenCode CLI version, model ID/name, provider/owned_by, type/modalities, input price, поддерживаемые variants и краткий итог доступности. Не сохранять API key, Authorization header, cookies или полный секретный payload.
3. Для triage-кандидатов оставить только chat-модели с текстовым input и нулевой input price у OpenCode provider. Не путать бесплатную цену с неограниченной квотой: некоторые бесплатные варианты имеют отдельные лимиты, а список может меняться.
4. Сохранить результат как отдельный run artifact `opencode-model-inventory.json` и краткую таблицу в receipt. Снимок привязать к конкретной Kaggle version/run и CLI version.

Документация OpenCode:
- [Models: проектная доступность и free models](https://opencode.ai/docs/models/)
- [Model list API: workspace-specific models и inference catalog](https://opencode.ai/docs/console/api/models/)
- [Console models и текущие тарифные статусы](https://opencode.ai/docs/console/models/)

Критерий «фактически доступна в Kaggle»: модель присутствует в ключ-зависимом списке этого run **и** принимает реальный тестовый запрос. Одна лишь запись в публичном или DevCoveer каталоге недостаточна.

## 4. Публичный каталог OpenCode: бесплатные кандидаты

На дату этого снимка официальная страница Console Models показывает следующие модели с бесплатной ценой входа. Для вызова через OpenCode используется provider-qualified ID `opencode/<model-id>`.

| Model ID | Название из каталога | Kaggle inference |
|---|---|---|
| `opencode/big-pickle` | Big Pickle | Выбран в #10; inference не состоялся из-за `provider_free_limit` |
| `opencode/muse-ember-1.1-free` | Muse Ember 1.1 Free | Не проверен |
| `opencode/tidepool-alpha-free` | Tidepool Alpha Free | Не проверен |
| `opencode/iceman-free` | Iceman Free | Не проверен |
| `opencode/deepseek-v4.1-flash-free` | DeepSeek V4.1 Flash 1214 Free | Не проверен |
| `opencode/flint-v1.1-free` | Flint 1.1 Free | Не проверен |
| `opencode/hy4-flash-free` | Hy4 flash Free | Не проверен |
| `opencode/mimo-v2.6-flash-free` | MiMo-V2.6-Flash Free | Не проверен для текстового triage; указан в конфигурации как vision candidate |
| `opencode/nemotron-3.5-lightning-free` | Nemotron 3.5 Lightning Free | Не проверен |
| `opencode/nemotron-3.5-super-vl-free` | Nemotron 3.5 Super VL Free | Не проверен для текстового triage; указан в конфигурации как vision candidate |
| `opencode/subq-savant-1.4-free` | SubQ Savant 1.4 Free | Не проверен |
| `opencode/jev-1.13-free` | Jev 1.13 Free | Не проверен |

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

В Notebook на текущей ветке PR #1 реализовано получение key-bound inventory и ограниченный fallback: сначала primary `big-pickle`, а при `provider_free_limit` — следующие доступные бесплатные text chat models из списка этого Kaggle workspace. Исчерпанная модель не вызывается повторно в этом run; model ID, исходы попыток и последний использованный model ID пишутся в audit/receipt. Эта логика пока не прошла live Kaggle run.

1. Взять runtime inventory из §3; не использовать статический список как доказательство availability.
2. Сначала пробовать настроенную primary model `opencode/big-pickle`. Если она возвращает именно `provider_free_limit`, не повторять тот же запрос этой моделью в текущем проходе.
3. Последовательно пробовать ещё не проверенные в текущем run модели из key-bound free chat inventory. Для каждого вызова записывать model ID, variant, тип задачи, успех/ошибку и retry metadata. Не делать слепых повторов при неизвестной ошибке.
4. Если альтернативная модель успешно ответила, её решение проходит тот же JSON/schema validation и тот же неизменённый high-confidence gate. В per-run audit обязательно записать фактический model ID/variant. Не поднимать порог keep и не принимать модельный вывод за фактчек по РКБ.
5. Если доступные модели исчерпаны или inference недоступен, завершить run как `partial`. Не ставить scan mark на незавершённый пост; не записывать его как `exclude`. Повторное чтение должно оставаться возможным.

Сбой `provider_free_limit` одной модели сам по себе не доказывает, что все остальные бесплатные модели исчерпали квоту. Но и независимость квот пока не доказана: это проверяется последовательным пробным вызовом другой модели под тем же ключом.

## 7. Отдельная оценка качества моделей

Доступность, скорость и качество рассуждения — независимые метрики. Перед тем как считать модель штатным triage fallback:

- На одном и том же фиксированном наборе исходных постов прогнать одинаковый prompt, source context, schema и лимиты; менять только model ID/variant.
- Использовать уже вручную проверенный v7 набор из 47 постов как начальную калибровочную базу после фиксации gold labels. Отдельно добавить regression cases: анонс выставки «Багаж истории» (`wall-229570191_352`) и repost о кирхе Побетена (`wall-43714477_1175`).
- Пост #10 `wall-68052913_4528` пока имеет только `triage_error` и **не является gold negative/positive**. Сначала его нужно вручную оценить; ошибка доступности модели не создаёт метку качества.
- Считать confusion matrix, keep precision/recall, false negatives по важным историческим темам, корректность JSON/schema, объяснимость решения, обоснованность historical anchor/commentability и стоимость/задержку. Размеченные ответы оценивать вслепую относительно model ID, затем сравнивать результаты по моделям.
- Не ранжировать модели по одному smoke test и не присваивать «хорошее мышление» только по fluent rationale. Сохранить raw metrics и конкретные false positive/false negative примеры в отдельном calibration report.

До получения этого benchmark все альтернативы имеют статус **quality unknown**. Успешный fallback допускается для диагностического продолжения калибровочного run, но его keep/maybe/exclude всё равно подлежит полному ручному audit по UR-027. Production и расписание остаются выключенными.

## 8. Текущий вывод

На 23.12.2026 подтверждены: Kaggle CLI v2.6.7; quota failure на `opencode/big-pickle`; две модели в конфигурации optional vision, ни одна не вызвана в run #10; 10 бесплатных записей старого DevCoveer каталога и 12 бесплатных кандидатов в публичном каталоге OpenCode. В PR #1 добавлен код получения key-bound inventory, сохранения `opencode-model-inventory.json` и перехода к следующей доступной free text model только при `provider_free_limit`. **Фактический набор моделей Kaggle workspace ещё не считан; новый fallback не прошёл live Kaggle run; успешный текстовый inference альтернатив и их качество не подтверждены.**

Следующий технический шаг — key-bound inventory + ограниченные inference smoke tests прямо в Kaggle. До этого не утверждать, что MiMo, Nemotron или любая другая модель уже подменяет `big-pickle`.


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

## 13. Inventory HTTP-status diagnosis added after v14

The v14 `opencode-model-inventory.json` captured `error_type=HTTPError` but not the numeric HTTP status. A later one-off read-only GET to the same `/inference/v1/models` endpoint on DevCoveer, using the exact same saved local OpenCode API credential source used by the v14 launcher, returned **HTTP 403** (request-id `a6eaaba85ee4ebb6-YYZ`). OpenCode documents 403 as the key being unable to list models. A usable inference-only key needs both `Models: Read` (catalogue) and `Models: Request` (inference); the `Models only` preset includes both, while `Read only` can list but cannot call models (https://opencode.ai/docs/console/api/). The 403 is a same-key host observation; it is not a status retroactively extracted from the v14 Kaggle receipt.

PR #1 now contains a narrow Notebook diagnostic:
- Catch `urllib.error.HTTPError` separately by type and store only its numeric `http_status` alongside `error_type`.
- Do not persist the response body, response headers, authorization data, or exception text.
- A focused wiring test covers HTTP 403 and generic exceptions, including the no-error-message-leak assertion.
- Code/test revision validated by CI: `eadebecdae7481a967d475038fdc64dd1ae6edbc`; Notebook blob: `ccb6ecc1026a5a4ce3f0c7ef94281eb805e8af66`. Later PR commits are documentation-only; Notebook/test code has not changed since the passing run. Resolve current PR HEAD from GitHub before any subsequent change or upload.
- GitHub Actions run [51448658725](https://github.com/onedayonemasterpiece/rkb-comment/actions/runs/51448658725) passed on that exact HEAD.

The diagnostic was uploaded and exercised in live Kaggle v15. Its `opencode-model-inventory.json` now captures `http_status=403` alongside `error_type=HTTPError`. The v15 kernel completed, but the inner receipt was `partial`: the only Big Pickle inference attempt still returned `provider_free_limit`, with zero successful requests and no retry hint. The current SQLite checkpoint is v15, not v14. Full evidence is recorded in RESTORE_CONTEXT.md §9.16.

The owner-side permission correction is to use the `Models only` preset, or ensure the selected key has both `Models: Read` and `Models: Request`. Do not choose `Read only`: it permits listing but not inference. Either configured credential source returned 403 on catalogue listing, and v15 confirms this is a catalog-read permission issue; it does not fix or explain the separate Big Pickle `provider_free_limit`. After permissions are corrected, verify the catalogue with one read-only GET, then use only an actually listed zero-input-cost text chat model for a bounded inference test. Do not spend repeated Big Pickle requests to test catalogue permissions, switch to an undocumented endpoint, infer a fallback catalogue from public lists, or alter the fallback policy. Keep v15 SQLite as the sole current checkpoint.

## 14. Live Kaggle v15: the HTTP 403 is now captured in-kernel; inference quota remains exhausted

Kaggle version **15** ran through the existing DevCoveer RKB launcher and official Kaggle SDK/CLI on the existing private kernel `zigomaro/rkb-vk-comments-monitor` (ID 154177798). Kernel status `COMPLETE`; monitor receipt `partial`. It continued from exact v14 SQLite and did not change phase order or caps.

The key-bound `GET https://opencode.ai/inference/v1/models` now saves `error_type=HTTPError` plus **`http_status=403`** directly in the Kaggle artifact for the selected `saved_local_opencode_api` credential. The model list remains empty. A separate read-only GET using the distinct `OPENCODE_KEY` from `/home/dev/.env` also returned HTTP 403 (request-id `a6eae09b5e81eff9-YYZ`). Thus both already configured credential sources lack model-catalogue access; switching between them does not resolve inventory. OpenCode documents 403 as the key being unable to list models. A usable inference-only key needs both `Models: Read` (catalogue) and `Models: Request` (inference); the `Models only` preset includes both, while `Read only` can list but cannot call models (https://opencode.ai/docs/console/api/).

The physical inference ledger contains exactly one request: `opencode/big-pickle`, context `new source -211726961`, status `provider_free_limit`; successful responses=0, quota rejections=1, retry_after_ms=null. v15 ran about 65 minutes after v14 and still received the quota stop. This does not establish a provider reset window or fixed quota. The HTTP 403 prevents model discovery/fallback selection; it does **not** explain the Big Pickle inference quota rejection.

v15 read four discovery pages and added 61 IDs (9 communities /52 profiles), read one community sample (five posts), then skipped monitor-wall triage. VK requests=6, rate limit false, writes=0, Preview=0. The sample is from «Сама Меньшова»; all five posts were manually checked and are unrelated to regional history, but because inference failed the source remains `new` and retryable rather than being marked `exclude`.

Independent SQLite readback confirms one partial `runs` row whose `metrics_json` exactly equals the run receipt. v15 SQLite is 819,200 bytes, SHA256 `413e3dbfb6ae7af57a1495bff3f005909b56bb1d6d45766857335612b26cd1f4`; this is the current checkpoint. Full details and artifact hashes: RESTORE_CONTEXT.md §9.16.
