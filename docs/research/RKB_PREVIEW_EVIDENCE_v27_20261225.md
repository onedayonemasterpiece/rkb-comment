# v27 Preview candidate RKB evidence — 2026-12-25

Run: rkb-vk-monitor-20261225T101400Z (Kaggle v27, outer provider COMPLETE / inner monitor complete). Preview outbox contained six UR-025 candidates. The launch used the existing read-only kernel; no VK writes were performed.

## Retrieval accounting

- The six candidates prepared 12 primary queries (two each). Those 12 calls were run once, then repeated once because the initial combined tool response was truncated before per-query bibliographic evidence could be captured; this preserves inspectable per-query results rather than treating truncated text as evidence. Three targeted refinements were then added for candidates 1–3.
- Actual authorized Kalinigrad_base.search calls: **27**; 15 distinct query strings; candidate call counts **5 / 5 / 5 / 4 / 4 / 4** in the order below. All returned status=ok, RKB was ready, and returned passages had incomplete=false; no failed/incomplete retrieval is being counted as a negative result.
- These 27 calls belong to the separate same-window ChatGPT RKB MCP stage. The Notebook's runs.metrics_json remains unchanged and correctly records local Kaggle-side rkb_search_requests=0; it planned 22, while local screening was 11 unavailable, 1 not-searchable, 2 not-recorded and 14 not-applicable.
- Classification is about support for this exact post subject, not a generic match to the region or a suggestive word.

## Candidate results

### 1. vk:-30777579:16861 — https://vk.com/wall-30777579_16861

Prepared queries:
1. Валерий Алиев юбилей Областной научной библиотеки
2. Янтарный соловей
3. Refinement: Валерий Алиев Калининград певец конкурс Янтарный соловей

**Outcome: insufficient_basis; incidental overlap only.** No checked passage identifies Valeriy Aliyev or confirms the event/competition in the VK post.

Returned items:
- urn:rkb:passage:b08fcdce-4444-5f8b-8069-f3a56c4f3b12 — Балтийский альманах. № 18 (2019), p. 2; title-page/copyright attribution to the Kaliningrad Regional Scientific Library, the Kaliningrad local-history club and Igor Afonin. Context about the institution/publication, not the named person or competition.
- urn:rkb:passage:e33672c2-9ba6-5bfd-a231-67ebd9876cc8 — P. P. Kucheryavy and G. M. Fedorov, География Калининградской области (1989), p. 119; says the regional library in Kaliningrad held 600,000 volumes. Institutional context only.
- urn:rkb:passage:d24c1978-7624-56e7-8109-1fc5514d5248 — A. A. Bakhtin et al., Малые города Калининградской области. Энциклопедический справочник (2011), pp. 328–329; generic entry fragment for Yantarny in the 1990s–2000s.
- urn:rkb:passage:71d215b2-217b-5aed-aeb2-6630633f0c2e — Zoya V. Kostyashova, История Калининградского янтарного комбината. 1947–2007 (2007), p. 84; identifies a 1992 amber souvenir “Янтарный соловей” by I. Gnatenko. This is a different object bearing the same phrase, not evidence for the post's performer/competition.
- urn:rkb:passage:5d62b482-2e86-5357-ac77-2238e618b5d2 — A. A. Bakhtin et al., Малые города Калининградской области. Энциклопедический справочник (2011), pp. 378–379; snippet concerns TV journalist Andrey Kovalev and a different contest “Янтарная свеча”, not Valeriy Aliyev or “Янтарный соловей”.
- Refinement also returned urn:rkb:passage:1c553845-bbd5-5889-9a1d-7952a76918c1 — A. M. Kropotkin, Калининград — 70 (2016), p. 76, unrelated; and urn:rkb:passage:28ed6da7-ebf1-5cdc-a56e-f3397648940a — Bakhtin et al. (2011), p. 437, contents-list occurrence of Yantarny.

No factual comment should be based on the phrase-level “amber nightingale” coincidence.

### 2. vk:-40677325:6178 — https://vk.com/wall-40677325_6178

Prepared queries:
1. Пожарные гидранты Кёнигсберга - Калининграда
2. история пожарной охраны Кёнигсберга Калининград
3. Refinement: пожарная охрана Кёнигсберга Калининград пожарные гидранты история

**Outcome: not-found-in-checked-queries / insufficient_basis.** None of the returned snippets establishes the history of the hydrants or the city's firefighting service.

Returned items:
- urn:rkb:passage:03e6b7a8-d518-57b1-a11b-a041829f7408 — Kazimierz K. Lavrinovich, Альбертина. Очерки истории Кёнигсбергского университета (1995), p. 18; unrelated “ruins of Königsberg / Kaliningrad regional archive” caption.
- urn:rkb:passage:1178766d-0486-5044-964e-8b402035ffa1 — P. P. Kucheryavy and G. M. Fedorov, География Калининградской области (1989), p. 17; “sea gates of Kaliningrad”, unrelated to hydrants.
- urn:rkb:passage:d25a6983-6481-54c7-8f53-4468590e6a6d — Калининградские архивы: материалы и исследования. Выпуск 10 (2013), p. 236; generic regional-history heading.
- urn:rkb:passage:6772056f-4b64-56a4-bf71-6169622d3a59 — same volume (2013), p. 250; generic regional-history heading.
- Refinement returned the same archive volume at pp. 240 (urn:rkb:passage:7d8f197f-2a7c-5571-986e-7a40af115c78), 250 (above) and 242 (urn:rkb:passage:40469872-377a-5c18-b1c0-2deea1160488); no relevant firefighting/hydrant passage.

Do not infer that the corpus contains no such history; only these checked queries failed to surface it.

### 3. vk:-229570191:348 — https://vk.com/wall-229570191_348

Prepared queries:
1. Краеведческие muzei Калининградская область обновление компетенций
2. БФУ им. И. Канта Калининград музейные семинары
3. Refinement: музеи Калининградской области повышение квалификации музейных работников семинары

**Outcome: contextual-only / insufficient_basis.** The returned material concerns regional cultural administration, archive fonds, a guidebook and journalists' seminars; it does not corroborate the museum staff training/seminar described by this post.

Returned items:
- urn:rkb:passage:32ca4159-8f05-5901-8fb9-b2d4de32499c — Калининградские архивы: материалы и исследования. Выпуск 10 (2013), p. 125; regional culture administration's proposed list of memorial sites/objects.
- urn:rkb:passage:7328f7d6-cb5d-557e-a390-3cd84071f02b — Yuri V. Kostyashov, Секретная история Калининградской области. Очерки 1945–1956 гг. (2009), p. 301; archive fonds including regional cultural/education agencies. Institutional context, not a contemporary museum-training event.
- urn:rkb:passage:64c9f8b6-6f19-507e-8336-a1ff23cc73b0 — Справочник Калининград — Кёнигсберг (1991), p. 75; general reference heading.
- urn:rkb:passage:977f537e-401e-5f07-85d6-388ca3481020 — Valentin A. Milovsky, 60 краеведческих маршрутов по Калининградской области (2010), p. 130; methodological-guide title.
- Refinement returned urn:rkb:passage:1f5fab7b-44e1-5382-91e4-5e88cc4009a9 — archive volume 10 (2013), p. 256, on the regional journalists' union; and urn:rkb:passage:a7df763c-e55e-567e-b65b-3cba37eb7350 — archive volume 10, p. 261, on journalists' professional seminars/mastery, not museum staff.

### 4. vk:-229427963:141 — https://vk.com/wall-229427963_141

Prepared queries:
1. дом-музей Германа Брахерта в Отрадном история
2. Hermann Brachert дом-музей Отрадное

**Outcome: direct historical support.** The corpus confirms the person, museum, locality, dates of residence and broader local-art context. This is enough for a grounded question or historical addition; do not extend claims beyond the passages.

- urn:rkb:passage:a28f444c-0bc7-5440-9f69-ccceddb0f9f9 — Valentin A. Milovsky, 60 краеведческих маршрутов по Калининградской области (2010), p. 16. Passage: Hermann Brachert (1890–1972), Königsberg sculptor and professor of the Königsberg Academy of Arts, lived in Otradnoye in 1933–1945; the museum is now there. It also notes his works in Kaliningrad and Svetlogorsk.
- urn:rkb:passage:12cba6a5-91c0-5f53-8f96-fa17c778a54e — Vladimir I. Kulakov, Дорогами Ульмеригии (2000), p. 151; describes the Brachert museum in Otradnoye and his Jugendstil works in modern Svetlogorsk (former Rauschen).

### 5. vk:-228420874:171 — https://vk.com/wall-228420874_171

Prepared queries:
1. Бастион Грольман Кёнигсберг история
2. Фортификация Грольмана Калининград история

**Outcome: direct historical support.** One specific retrieved passage identifies the bastion's construction period and namesake.

- urn:rkb:passage:be882700-273e-5afe-b3a4-8a8ff9847d0b — Avenir P. Ovsianov, В казематах Королевского форта (1999), p. 153. Passage states that the bastion was built in the second half of the 19th century and named after General Karl Wilhelm von Grolman (1777–1843), a Prussian reformer and participant in the Napoleonic wars.
- Secondary query returned only generic regional-history snippets: archive volume 10 (2013), pp. 262 (urn:rkb:passage:26a90778-b3f0-5d24-8f90-fd3b0d108eb2) and 230 (urn:rkb:passage:51462cc8-2532-59f0-a761-7c74d2043cab).

### 6. vk:6786438:2136 — https://vk.com/wall6786438_2136

Prepared queries:
1. Светлогорск Раушен 1945 взятие советскими войсками
2. Раушен курорт история до 1945 Светлогорск

**Outcome: direct historical support.** The checked material provides a substantive timeline for the place, its resort development and its 1945 transition.

- urn:rkb:passage:8719ff13-0bed-557d-ad13-55ba462e2170 — Valentin A. Milovsky, 60 краеведческих маршрутов по Калининградской области (2010), p. 17. Passage dates the Prussian settlement to 1258; says resort development began in 1810 and accelerated after the railway arrived in 1900; records that Soviet 2nd Guards Army units entered the town on 14 April 1945.
- urn:rkb:passage:a7fc737f-5547-513f-91ed-333ef5cf047c — A. A. Bakhtin et al., Малые города Калининградской области. Энциклопедический справочник (2011), pp. 228–229; records the 17 June 1947 renaming from Rauschen to Svetlogorsk and the town's subsequent administrative status.
- urn:rkb:passage:23782920-9a2c-569c-8407-a20bd41c5d2f — Yuri V. Kostyashov, Секретная история Калининградской области. Очерки 1945–1956 гг. (2009), p. 337; index cross-reference “Раушен, г. см. Светлогорск.”

## Handoff classification

| Candidate | RKB outcome | Basis |
|---|---|---|
| vk:-30777579:16861 | insufficient_basis | Same phrase refers to an unrelated 1992 amber souvenir; no support for named person/competition. |
| vk:-40677325:6178 | not_found_in_checked_queries / insufficient_basis | No hydrant/fire-brigade history found in these searches. |
| vk:-229570191:348 | contextual_only / insufficient_basis | General culture/archive/journalism context, not the specific museum seminar. |
| vk:-229427963:141 | direct_support | Brachert's museum, Otradnoye residence and works. |
| vk:-228420874:171 | direct_support | Grolman bastion's 19th-century construction and namesake. |
| vk:6786438:2136 | direct_support | Rauschen/Svetlogorsk historical timeline and April 1945 event. |

The three direct-support candidates have usable historical additions/questions. The other three remain non-comment-ready on current RKB evidence. This evidence does not authorize or perform comment creation, VK writes or downstream publishing.
