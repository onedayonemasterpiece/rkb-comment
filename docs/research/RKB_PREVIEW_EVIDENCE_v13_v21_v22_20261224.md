# RKB MCP evidence — v13, v21 and v22 Preview claims

Observed: 2026-12-24. This file records real read-only calls to the authorized `Kalinigrad_base.search` MCP, not generic Web Search and not the local Kaggle reader. It is separate from Kaggle `runs.metrics_json`.

## Call ledger

- v13 inner run `rkb-vk-monitor-20261223T204905Z`: 5/5 actual MCP searches, all `status=ok`, `top_k=3`; 15 result slots.
- v21 inner run `rkb-vk-monitor-20261224T140617Z`: 18/18 searches (two per candidate), all `status=ok`, `top_k=3`; 54 result slots.
- v22 inner run `rkb-vk-monitor-20261224T152009Z`: 6/6 searches (two per candidate), all `status=ok`, `top_k=3`; 18 result slots.
- Total in this evidence batch: **29 actual MCP calls succeeded; 0 failed; 87 result slots**. Result slots are not a claim of 87 unique passages. No result was pending or unavailable.
- The local Notebook field `rkb_screening.status=unavailable` on v21/v22 was not treated as an MCP failure; the distinct authorized ChatGPT RKB MCP path worked.
- The calls do not amend Kaggle receipts or `runs.metrics_json`. No RKB write, VK write, comment or publication occurred.

## v13 — four older Preview claims

The v13 outbox predates persisted `rkb_queries`; the five queries below were composed now from the exact post text/topic. No old query plan was fabricated.

### 1. `vk:-199783703:8182` — [Музей БАЛТРАЙОНА](https://vk.com/wall-199783703_8182)

Query (1 call): `Кёнигсберг Feldartillerie-Regiment Nr. 37 1917 открытка Шёнбуш пивоварня Понарт Камская улица`.

- Passage `b80e2a4f-b8d1-505c-ae04-d418f60bb9e5`: Андрей Михайлович Кропоткин, *Прогулки по Калининграду* (2022), p. 121. Describes the Schönbusch brewery established by the owners of Ponart and its surviving part on present-day Kamская улица.
- Passage `0d405ea9-fdb7-5a87-b3ee-fd91848a1744`: same book, p. 123; a separate post-office entry in Ponart.
- Passage `f7c2eed1-cc73-54e9-ba42-4f8175f412ac`: *Калининградские архивы: материалы и исследования. Выпуск 10* (2013), p. 208; confirms the Schönbusch brewery's 1871 foundation.

Assessment: **contextual-only / partial**. RKB supports the brewery and locality, not the specific 1917 postcard, Feldartillerie-Regiment Nr. 37, stamp or sender. Do not claim those details are independently corroborated.

### 2. `vk:-211983686:299` — [ПРО Возможности](https://vk.com/wall-211983686_299)

Query (1 call): `Калининградская областная больница история до войны Кёнигсберг послевоенное восстановление здравоохранения`.

- Passage `75fc20e0-47b5-5afa-a79f-712246aa5c4d`: Андрей Михайлович Кропоткин, *Прогулки по Калининграду* (2022), p. 239. Identifies a different institution: the complex of the **regional children's hospital**, built in 1910–1914 as the Königsberg University Clinic for Mental and Nervous Diseases; it became the children's hospital after 1964 restoration.
- Passages `9f1790b7-5597-52a9-8319-60fef5f663c4` and `302780fa-d24e-55fc-9141-c0cc29662038`: Юрий Костяшов, *Секретная история Калининградской области. Очерки 1945–1956 гг.* (2009), p. 346; bibliography entries, not a supporting passage about the named regional clinical hospital.

Assessment: **not_found_in_checked_queries for the named hospital history**; one result is contextual overlap with a different hospital/clinic. The exact pre-war predecessor and post-war rebuilding asserted in the post remain unverified.

### 3. `vk:-204905642:379` — [Янтарик и Компания / Экскурсии / Калининград](https://vk.com/wall-204905642_379)

Queries (2 calls):
1. `Вилла Арон Ханс Арон Амалиенау история владельца`
2. `Юльхенталь Кёнигсберг первые киносеансы 1901 1903 первый кинотеатр`

Villa query:
- Passage `fae84efa-f2fc-5467-a11e-d8db55c904fe`: Ирина Белинцева, *Архитектура морских курортов Калининградской области* (2018), p. 84; a villa used as a pension “Вид на море” and owned by Rauschen burgomaster Karl von Streng. This is not identified as Villa Ahron/Hans Ahron.
- Passage `04603d0c-d54d-5c32-9368-e7aef3395749`: Авенир Овсянов, *В казематах Королевского форта* (1999), p. 77; unrelated gate-name context.
- Passage `4490c69f-726e-5e77-a096-b18ae0b8d97f`: Кропоткин, *Прогулки по Калининграду* (2022), p. 377; Marauenhof development, not Amalienau/Villa Ahron.

Cinema query:
- Passage `f2906b4e-b5f8-540d-b0c5-eb7d0fc4266e`: Robert Albinus, *Lexikon der Stadt Königsberg Pr. und Umgebung* (1988), pp. 200–201. Directly records short films shown in Königsberg in 1901/02, including in Julchenthal, and the first “Kintöppe” (cinemas) in the city in 1903.
- Passage `deda0bc8-8fa2-5d7f-9339-30f73edbc106`: *Восточная Пруссия. С древнейших времен до конца Второй мировой войны* (1996), p. 452; not support for the early Julchenthal claim.
- Passage `3a7bcf3e-1bfc-5a56-8f49-5a9e0636d161`: Фриц Гаузе, *Кёнигсберг в Пруссии* (1994), p. 169; unrelated city-theatre entry.

Assessment: **partial**. Early cinema dates and Julchenthal have direct support (Albinus 1988, pp. 200–201); Villa Ahron and its naming owner were **not found in the checked query**. Do not transfer the Rauschen villa result to the Amalienau property.

### 4. `vk:35816485:1577` — [Татьяна Осташова](https://vk.com/wall35816485_1577)

Query (1 call): `Герман Брахерт дом-музей Отрадное Светлогорск биография творчество скульптора`.

- Passage `2bac164a-c0b9-58bb-aeb1-1064df631de0`: А. А. Бахтин et al., *Малые города Калининградской области. Энциклопедический справочник* (2011), pp. 236–237. Names Hermann Brachert, identifies the memorial house-museum in Otradnoye (Tokareva St. 7), its 1993 establishment, and the house's 1936 reconstruction by architect G. Hopp.
- Passage `12cba6a5-91c0-5f53-8f96-fa17c778a54e`: Владимир Кулаков, *Дорогами Ульмеригии* (2000), p. 151; identifies the museum of Jugendstil sculptor Hermann Brachert in Otradnoye and his dates 1890–1972.
- Passage `a28f444c-0bc7-5440-9f69-ccceddb0f9f9`: Валентин Миловский, *60 краеведческих маршрутов по Калининградской области* (2010), p. 16; identifies Brachert as Königsberg sculptor and describes his Otradnoye residence/museum.

Assessment: **direct subject support** for the named sculptor and house-museum. This does not independently verify every detail of the user's visit or current opening schedule.

## v21 — nine Preview candidates

Every candidate had two prepared `rkb_queries`; all 18 planned queries were executed exactly once through MCP. The result IDs below are the stable passage UUIDs embedded in the returned `rkb:passage` references.

### 1. `vk:-223375606:68` — [Живой Калининград с гидом Ольгой Рубцовой](https://vk.com/wall-223375606_68)

Queries:
- `Рождественские традиции Кёнигсберга ёлка 24 декабря`
- `Рождественская елка в Кенигсберге традиция 24 декабря`

Key passage `7f141545-6392-5531-8ae4-0c788b6a4435`: В. И. Кулаков, *История Замка Кёнигсберг*, p. 48. The passage says the Königsberg “Праздник длинной колбасы” was later timed to Christmas. It does **not** document the claimed secret Christmas-tree decoration on 24 December. Other top results were unrelated (Galtsov 2012, p. 65; Glinski/Wörster 1996, p. 68).

Assessment: **contextual-only at most; not_found_in_checked_queries for the Christmas-tree/24 December claim**.

### 2. `vk:-221020341:6220` — [Замок Тапиау](https://vk.com/wall-221020341_6220)

Queries:
- `замок Тапиау Гвардейск история реставрация`
- `Тапиау орденский замок Тевтонский орден`

- Passage `45ae87ce-c670-58ed-907b-eb47f1fd7cc6`: А. П. Бахтин, *Замки и укрепления Немецкого ордена в северной части Восточной Пруссии: справочник* (2005), p. 85; Tapiau's first order fortification, founded approximately in 1265.
- Passage `abe98ca8-76eb-53c6-8909-31e62a2d7ced`: А. Б. Губин, В. Н. Строкин, *Крепости и замки Восточной Пруссии* (2008), p. 219; Tapiau's municipal rights in 1722 and later castle use as an asylum from 1786.
- Passage `d9aa3fc0-c917-5c9a-b30c-4ba094ede921`: А. А. Бахтин et al., *Малые города Калининградской области* (2011), pp. 36–37; Tapiau castle's stone reconstruction by 1350, its horse yard and role as an assembly point for Teutonic knights.
- Passage `75f52951-8898-5a67-997b-1e5312e9e2aa`: Ю. В. Костяшов, *Секретная история Калининградской области* (2009), p. 337; index cross-reference “Тапиау, г. см. Гвардейск”.

Assessment: **direct historical subject support** for the castle. The searches did not independently verify specific modern restoration progress; do not make that claim from these passages.

### 3. `vk:322043604:3854` — [Наталья Котова](https://vk.com/wall322043604_3854)

Queries:
- `рождественские традиции Кёнигсберга история города`
- `Прогулка с русским путешественником в XIX веке Зеленоградск`

- The Christmas query again returned passage `7f141545-6392-5531-8ae4-0c788b6a4435` (Kulakov, p. 48) about the Long Sausage Festival being timed to Christmas; other hits were bibliographic/general.
- For the traveler query, *Illustrierter Führer durch Königsberg i. Pr. und Umgebung* (1926), p. 57, returned only “Spaziergänge”; Кропоткин, *Прогулки по Калининграду* (2022), p. 1, was a title page; *Малые города Калининградской области* (2011), pp. 208–209, returned a city-wall fragment.

Assessment: **not_found_in_checked_queries** for a named 19th-century Russian traveler/event in Зеленоградск; the Christmas result is contextual-only and does not establish a tree/tradition.

### 4. `vk:-222836872:1022` — [СТУДТУР | БФУ им. И. Канта](https://vk.com/wall-222836872_1022)

Queries:
- `Вальдвинкель старая немецкая школа музей первые переселенцы`
- `история первых переселенцев Калининградской области Вальдвинкель архив`

- Passage `e87418be-9fe8-5459-8e4e-1385ac69053f`: Ю. В. Костяшов, *Секретная история Калининградской области. Очерки 1945–1956 гг.* (2009), p. 83; first settlers in the region were sometimes offered intact furnished homes. This is regional context, not a Waldwinkel school/museum identification.
- Other results included *Калининградские архивы: материалы и исследования. Выпуск 10* (2013), pp. 238, 262 and 264, with broad history references rather than the named school or museum.

Assessment: **contextual-only** for first-settler history; **not_found_in_checked_queries** for the specific Waldwinkel school/museum.

### 5. `vk:-220857771:2057` — [Замок Эйлау](https://vk.com/wall-220857771_2057)

Queries:
- `Замок Эйлау Багратионовск история реставрация`
- `форбург замка Эйлау Прейсиш-Эйлау`

- Passage `ee0a3e60-b2ea-5871-b76f-427b0539e57f`: В. А. Миловский, *60 краеведческих маршрутов по Калининградской области* (2010), p. 55; Bagrationovsk/Preussisch-Eylau founded in 1325 as a Teutonic Order castle.
- Passage `bb1adf08-0fd4-5b44-ab65-d03b1cf571b8`: А. А. Бахтин et al., *Малые города Калининградской области* (2011), pp. 16–17; the forburg's location on present-day Promyshlennaya Street and construction beginning in 1325–1326.
- Passage `94d45b97-5ba6-5ac4-9b48-d30b497a7925`: А. П. Бахтин, *Замки и укрепления Немецкого ордена...* (2005), p. 143; Preussisch-Eylau castle's founding.
- Passage `150bef4e-ef2e-5f0c-b511-b45a398df3d1`: same 2011 reference, pp. 16–17; later history of the castle/forburg, including the remaining structures.

Assessment: **direct subject support** for the castle and forburg history. The search did not verify current restoration claims.

### 6. `vk:338188759:3538` — [Ася Крючкова](https://vk.com/wall338188759_3538)

Queries:
- `Бастион Грольман Кёнигсберг внутреннее вальное кольцо капонир`
- `Бастион Грольман история фортификации XIX века реставрация`

- Passage `1f658596-97e1-50e7-88cd-478b2d7657e0`: Авенир Овсянов, *В казематах Королевского форта* (1999), pp. 268–269; image caption for a floor caponier of Fort No. 1 “Штайн” — **not** Grollman.
- Passage `0deb8322-591b-5476-a95e-39a2b3e5f603`: same book, pp. 262–263, caponier/central passage context.
- Passage `2034359b-3721-5358-ada0-dab7d878bc629`: same book, p. 155; general role of a caponier (flanking fire and protection of the bastion/curtain).
- Passage `08af4f02-7071-5240-b980-9e2970219406`: same book, p. 183; schematic plan of Grollman Bastion.
- Passage `a55bf459-33bc-571e-b3a5-a366d76a1e99`: same book, p. 167; a suggested museum concept at Grollman.
- Passage `30b3b14f-99e3-5d98-9d46-669df4a32e7b`: same book, p. 154; identifies Grollman as part of the second bastion belt.

Assessment: **contextual-only / partial** for the post's specific report of a restored rainwater system. RKB confirms the bastion and general fortification engineering, not the named ceramic-pipe/well network or its recent restoration.

### 7. `vk:394310405:4127` — [Андрей Бойко](https://vk.com/wall394310405_4127)

Queries:
- `Бенкендорф кампания 1807 года Восточная Пруссия Прейсиш-Эйлау Фридланд Тильзит`
- `Бенкендорф Прейсиш-Эйлау Фридланд Тильзитский мир 1807`

- Passage `ad54c39e-5bef-545b-9aa3-dd15d99b622e`: Г. В. Кретинин, *Война и мир: исследования по российской и всеобщей истории* (2018), p. 166; 1806–1807 Napoleonic campaign and the Preussisch-Eylau, Friedland and Tilsit events in East Prussia.
- Passage `a763ca23-6ea4-5277-ad7d-850581ef4405`: *Восточная Пруссия. С древнейших времен до конца Второй мировой войны* (1996), p. 308; Eylau battle context.
- Passage `44a2ca51-4e5b-5739-a3e0-ea7b509ac8a7`: В. А. Миловский, *60 краеведческих маршрутов по Калининградской области* (2010), p. 57; Tilsit Peace signed 7 July 1807.
- Passage `35e3e52c-5796-590b-b0cd-e77636e3388a`: Фриц Гаузе, *Кёнигсберг в Пруссии* (1994), p. 87; consequences of Eylau battle for Königsberg.
- Passage `0109b4de-c178-5d8d-a0e7-01525abc7db4`: В. И. Кулаков, *Дорогами Ульмеригии* (2000), p. 86; Tilsit treaty chronology.

Assessment: **contextual-only** for the Napoleonic campaign; the checked passages do not identify Benckendorff or corroborate his role in the post.

### 8. `vk:-219637013:353` — [Исторический квест. Дом фрау Штофф](https://vk.com/wall-219637013_353)

Queries:
- `Рождество в Восточной Пруссии традиции праздничного стола`
- `история кёнигсбергского марципана`

- Passage `8d81e7d3-78f4-5baf-b071-4f418c89575e`: *Малые города Калининградской области* (2011), pp. 136–137; only a broad East Prussia reference.
- Passage `aeafa7fc-29bf-5867-9ac1-44c99bb30eba`: Кулаков, *История Замка Кёнигсберг*, p. 62; broad cultural/history context, not Christmas food.
- Passage `c7d86d0a-1158-581e-96af-26186903ee18`: Кулаков, *История Замка Кёнигсберг*, p. 39; castle history, not marzipan.
- Passage `e9e3b5e2-bd22-5b0a-bdc2-cfad0e464ffb`: Глински/Вёрстер, *Кёнигсберг-Калининград. Прошлое и современность* (1996), p. 175; general chronology.
- Passage `1b60fe49-21ca-5ff1-a54c-8e2d43850062`: Губин/Строкин, *Крепости и замки Восточной Пруссии* (2008), p. 120; castle entry, unrelated to marzipan.

Assessment: **not_found_in_checked_queries** for Königsberg marzipan history and Christmas-table customs. Do not turn broad East Prussia or castle passages into evidence about those specific food traditions.

### 9. `vk:279526923:96` — [Елена Кравцова](https://vk.com/wall279526923_96)

Queries:
- `кирха Гросс-Легиттена`
- `Гросс-Легиттен кирха история`

- Passage `f9b7079d-178f-5bfb-a805-b3e08c7d2bca`: *Малые города Калининградской области* (2011), pp. 246–247; caption “Евангелическая кирха” but the returned passage snippet does not identify the locality.
- Passage `8d230f2a-3e65-5e3f-8402-4d33928ffff7`: same book, pp. 132–133; caption for the two-towered church at Schirwindt, a different locality.
- Passage `76f1dfd2-23cc-5c4c-a5a3-a9232365a805`: same book, pp. 130–131; church ruins caption, not named as Gross Legitten in the returned excerpt.
- Passage `086cbd95-5bbe-5eea-baea-16c5c06887a5`: same book, pp. 152–153; a passage says the church burned repeatedly, but the returned snippet alone does not establish that it is Gross Legitten.
- Passage `7ec20f4c-94ac-5360-9fb1-03c43593a141`: Андрей Кропоткин, *Прогулки по Калининграду* (2022), p. 146; architectural description of a fortified church, without a verified locality match in the returned snippet.

Assessment: **contextual-only / unresolved identity**. The retrieved church passages cannot safely be attributed to Gross Legitten without a passage-level locality match. No unsupported direct-support label assigned.

## v22 — three Preview candidates

### 1. `vk:-128773382:883764` — [Это Кёниг, детка!](https://vk.com/wall-128773382_883764)

Queries:
- `Памятник павшим в Первой мировой войне в посёлке Чкалово Энцунен`
- `Воинское захоронение и кирха Энцунен бой 11 сентября 1914 года`

- Passage `a90c62d4-7035-5bed-9fde-d5c4cc6c3cd2`: *Малые города Калининградской области* (2011), pp. 14–15; caption “Памятный знак павшим в Первой мировой войне”.
- Passage `c17bcaf1-a7b9-56b4-9043-d599f2fb7c92`: same book, pp. 286–287; caption for a modern photograph of a WWI memorial.
- Passage `c1169c49-d999-5f0e-92f3-990e2983be42`: same book, pp. 160–161; WWI memorial caption.
- Second query returned Gause (1994), p. 120, on Tannenberg; Kretinin (2018), p. 189, on Gumbinnen; and Kulakov (2000), p. 251, on a church in Nevskoe. Those do not verify the claimed Ensunen battle of 11 September 1914.

Assessment: **contextual-only / partial** for WWI memorials in the region. The available snippets do not establish that the captions refer to this Chkalovo/Ensunen monument or confirm the battle date/casualty details. The post has `social_fit=sensitive`; historical match does not override the separate social-appropriateness review.

### 2. `vk:-240021059:92` — [ДНК места: мурал-маршрут к 80-летию области](https://vk.com/wall-240021059_92)

Queries:
- `выставка «Багаж истории» Славск первые переселенцы`
- `рыболовецкий колхоз «Рыбак Балтики» Славск история`

- Passage `554ea98a-cac3-5ab0-af9f-094d07cfdc95`: *Малые города Калининградской области* (2011), pp. 250–251; the first train with settlers arrived in Heinrichswalde on 4 September 1946, bringing 129 families (625 people).
- Passage `f37d4c41-9390-516d-9267-3d2e820ae387`: same book, pp. 252–253; general Slavsk municipal history.
- Passage `4514a6bf-4550-5fd9-b9c1-65ef3acf2ad1`: same book, pp. 250–251; 1947 population figures.
- Passage `f42c65c1-82e1-5df5-ab34-890b321458431`: same book, pp. 250–251; official renaming of Heinrichswalde district to Slavsk on 7 September 1946.
- Passage `dee45698-f9b0-5d5b-af82-eb832d2ececf`: same book, pp. 260–261; history of Slavskoe and the “Корневский” collective, **not** the “Рыбак Балтики” fishing kolkhoz.
- Passage `44625c8a-0ed6-5879-ac50-b42f7e5e3452`: same book, pp. 252–253; other Slavsk facts, not the named fishing collective.

Assessment: **contextual-only** for the history of first settlers in Slavsk/Heinrichswalde. The exact “Багаж истории” exhibit and “Рыбак Балтики” kolkhoz were not found in the checked queries.

### 3. `vk:680620038:83` — [Ирина Кориневская](https://vk.com/wall680620038_83)

Queries:
- `Кройц-аптека Калининград улица Фрунзе история здания`
- `Кёнигсберг городские ворота снос к 1810 году`

- Passage `3ce50898-3afe-5c88-a46f-8b6820108a4e`: Андрей Кропоткин, *Прогулки по Калининграду* (2022), p. 324; Königsberg University Pharmaceutical Institute building chronology, not the named Kreuz pharmacy.
- Passage `d3ef13a2-a7eb-5cfd-b152-b6d1e30c072f`: Robert Albinus, *Lexikon der Stadt Königsberg Pr. und Umgebung* (1988), pp. 30–31; Bären-Apotheke (Brodbänkenstraße 2) since 1700, a **different pharmacy**.
- Passage `33f7dd1f-4b6e-5904-9b10-9a08d4e3d486`: Кропоткин (2022), p. 96; a separate University medical institution, not Kreuz pharmacy.
- Passage `41edd181-46e0-51a9-909b-6db7dfc893bf`: Albinus (1988), pp. 318–319; Tragheimer Tor demolished in 1910.
- Passage `5ac72ec6-2644-5819-aa9f-7433c805faf4`: Трауготт Эрхардт, *История крепости Кёнигсберг в Восточной Пруссии. 1257–1945* (1997), p. 66; transfer/demolition context for fortification works in 1910.
- Passage `3a7bcf3e-1bfc-5a56-8f49-5a9e0636d161`: Гаузе (1994), p. 169; unrelated city theatre entry.

Assessment: **not_found_in_checked_queries** for the named Kreuz pharmacy and the claimed gate-removal chronology “by 1810”. The returned date for Tragheimer Tor is 1910; it must not be silently changed to 1810.

## Cross-run disposition

- This batch gives exact candidate/permalink/query provenance and selected returned passage IDs for 16 candidates (v13: 4; v21: 9; v22: 3).
- Direct historical support in this batch: v13 Brachert museum; v13 Julchenthal/early cinema subclaim; v21 Tapiau castle; v21 Preussisch-Eylau castle/forburg.
- Several candidates are contextual-only or not found in the bounded query set; none of those results should be promoted to direct support.
- This is evidence enrichment, not permission to write a comment. UR-025 remains unchanged. Sensitive social-fit, present-tense/recency checks and the final author-facing decision remain separate.
- Outstanding RKB evidence reconciliation: the v18 six-candidate gold-set file records actual source/bibliography findings but does not contain opaque passage IDs or per-candidate MCP request counters; v23 file records 6 successful MCP calls and 18 passages but likewise needs exact passage IDs added. Those older candidates are **not claimed here as fully receipt-complete**. v25 generated zero Preview candidates and therefore required zero RKB searches.
