# RKB MCP evidence — v18 six-candidate gold set (2026-12-25)

Scope: read-only historical evidence enrichment for the six Preview candidates from Kaggle v18. The original v18 Notebook predates persisted `rkb_queries`; therefore this is a fresh, explicitly recorded bounded query plan reconstructed from the six saved posts, **not** a claim that the original plan was recovered or replayed.

## Retrieval receipt

- Authorized surface: `Kalinigrad_base.search` only; no generic Web Search.
- Search calls: **12 planned / 12 returned status=ok / 0 search failures**; exactly two distinct queries per candidate.
- Retrieval returned bounded passages; all cited hits below had `incomplete=false` and no `next_id` continuation.
- All successful searches observed data/projection sequence **66231 / 66231**, retrieval mode `bge_lexical`, main state `ready`.
- Four subsequent `fetch` reads were attempted with the search-result URN rather than the required native search `id`; the MCP tool rejected that identifier shape with `invalid_query / invalid_input`. These yielded **0 successful fetch payloads** and are not counted as evidence calls or passages. Search excerpts and their returned bibliographic locators remain the basis below.
- This is ChatGPT-side RKB evidence, not Kaggle data. No RKB database writes and no changes to any Kaggle `runs.metrics_json`.

## Candidate results

### 1. `vk:-212130668:1497` — [VK post](https://vk.com/wall-212130668_1497)

**Searches (2):**
1. `«Воскресный день в аду» Витаутас Жалакявичюс Владимир Богин съёмки Калининградская область места съёмок`
2. `Витаутас Жалакявичюс «Пикник в аду» «Воскресный день в аду» Калининград натурные съёмки`

**Relevant returned passage:** passage `8e5dec6d-ff99-5d55-923c-5cb7d8295349`, Владимир Кулаков, *Дорогами Ульмеригии* (2000), p. 161. Excerpt: “литовские кинематографисты проводили в этой местности натурные съёмки фильма «Пикник в аду»”. Another hit was the front matter of *Малые города Калининградской области* (2011), pp. 2–3, not evidence for the film.

**Classification: contextual-only support.** RKB has evidence of Lithuanian filmmakers shooting a film called «Пикник в аду» in the locality discussed by Kulakov. The candidate instead names «Воскресный день в аду» and Vladimir Bogin. The returned passage does **not** establish that these are the same film, nor does it mention Bogin or Zhalkyavichius. Do not equate the titles or claim direct confirmation. Possible discussion angle: the local film-making history and the distinct film title require verification before making a specific claim.

### 2. `vk:-212917964:124` — [VK post](https://vk.com/wall-212917964_124)

**Searches (2):**
1. `Эрнст Теодор Амадей Гофман Кёнигсберг биография Щелкунчик Юлиус Хитциг`
2. `Гофман Königsberg Кёнигсберг ЭТА Hoffmann жизнь город биография 1776`

**Nearest returned hit:** passage `b2947e87-55a6-5369-8c8a-f445be45b9d7`, *Восточная Пруссия. С древнейших времен до конца Второй мировой войны* (1996), p. 285. The excerpt is only an image caption: “Эрнст Теодор Амадей Гофман. Гравюра XIX в.” Other results were bibliography/reference material and unrelated Königsberg entries.

**Classification: not-found-in-checked-queries (with incidental image-caption overlap).** No returned passage substantiates Hoffmann's Königsberg birth, biography, the authorship/circumstances of «Щелкунчик», or the 250th-anniversary connection described in the post. The caption proves only that an image of Hoffmann appears in the cited book; it is not historical support for the post's narrative.

### 3. `vk:143652664:3183` — [VK post](https://vk.com/wall143652664_3183)

**Searches (2):**
1. `Калининград «Дом пожарных» Литовский вал история здания ансамбль 1920 1930`
2. `Литовский вал Кёнигсберг пожарное депо «Дом пожарных» история пожарная часть`

**Returned passages:**
- `a77e20fd-487c-580f-9acd-ebde07ae1f27` — Авенир Овсянов, *В казематах Королевского форта* (1999), p. 102: the Royal Gates are described as part of the coherent defensive ensemble of the Litovsky Val.
- `63734b82-6766-538a-938a-e78afd69ca35` — Андрей Кропоткин, *Прогулки по Калининграду* (2022), p. 271: former Königsberg fire department No. 2 (“Nord”), at Chernyakhovskogo St. 52, built in 1907 and used by firefighters until the 1970s. This is a **different address/building**, not the “Дом пожарных” at Litovsky Val 57–59б.

**Classification: contextual-only support.** RKB supports the historical/defensive context of the Litovsky Val, but not the identity, former function, construction date or 1920–1930s brickwork of the specific “Дом пожарных”. The 1907 fire-department building must not be conflated with the candidate's address.

### 4. `vk:148334123:503` — [VK post](https://vk.com/wall148334123_503)

**Searches (2):**
1. `Кёнигсберг вилла Арон Ханс Арон Амалиенау первые киносеансы Юльхенталь 1901 первый кинотеатр 1903`
2. `вилла Арон Амалиенау Ханс Арон придворный ювелир история виллы`

**Returned passages:**
- `f2906b4e-b5f8-540d-b0c5-eb7d0fc4266e` — Robert Albinus, *Lexikon der Stadt Königsberg Pr. und Umgebung* (1988), pp. 200–201: short films were shown in Königsberg in 1901/02 in a circus programme and at Julchenthal; the first “Kintöppe” (cinemas) appeared in 1903; the “Panorama international” preceded them.
- `1b63b64d-bbb1-50d8-853a-438432604483` — Андрей Кропоткин, *Прогулки по Калининграду* (2022), p. 177: a 1920s building at Kievskaya St. 71 housed the “Gloria” and “Lichtbildbühne” cinemas, later combined into “Rodina”. This is broader cinema-topography context, not the Villa Aron.
- The Villa Aron-focused query returned general material on Amalienau villa development (including other villas), but no passage identifying Villa Aron or Hans Aron as its owner.

**Classification: contextual-only support, with direct support for one subclaim.** The early-cinema chronology (1901/02; first cinemas 1903) is directly supported by Albinus. The candidate's specific Villa Aron/Hans Aron account is not substantiated by the checked passages. Keep those claims separate and do not cite the cinema passage as evidence for Villa Aron.

### 5. `vk:-213111974:837` — [VK post](https://vk.com/wall-213111974_837)

**Searches (2):**
1. `Правдинск Фридланд кирха Святого Георгия история постройки более 500 лет храм`
2. `Фридланд кирха Святого Георгия 1313 Правдинск история башня битва 1807`

**Returned passages:**
- `182c000d-688e-5c4c-b796-8574dae54e53` — Валентин Миловский, *60 краеведческих маршрутов по Калининградской области* (2010), p. 58: Friedland was founded in 1312; the Church of St George is dated 1313 and is now an Orthodox cathedral.
- `9a7324a2-d6f4-5d70-b88c-1ee151972e7e` — Владимир Кулаков, *Дорогами Ульмеригии* (2000), p. 224: the St George church was built before 1400 on the site of a wooden church burned in 1347; the passage also links its tower with observation of the 14 June 1807 battle near Friedland.
- `7f8eaf93-bfae-5ba3-bc91-a7408603eb43` — А. А. Бахтин et al., *Малые города Калининградской области. Энциклопедический справочник* (2011), pp. 216–217: the church was laid in 1313.
- `5163b4a0-31d1-5dc4-a8bb-db4ad4815a4c` — Андрей Кропоткин, *Прогулки по Калининграду* (2022), p. 166: city foundation in 1312, laying of the church in 1313, and battle context.

**Classification: direct support.** Multiple independent RKB titles corroborate the church's 1313 date (thus its age exceeds 500 years), and Kulakov adds the 1347 predecessor church and the 1807 battle association. This is usable historical enrichment; cite the exact source/page rather than repeating an unsupported “over 500 years” formulation without the 1313 anchor.

### 6. `vk:-212819188:398` — [VK post](https://vk.com/wall-212819188_398)

**Searches (2):**
1. `Роминтенская пуща охотничьи угодья прусские короли германские кайзеры Красный лес история`
2. `Rominten Rominten Heide Kaiser Wilhelm II Jagdhaus Jagdgebiet Geschichte`

**Returned passages:**
- `32bd85c7-7c25-51f6-ac4b-33d732e90f5b` — Ирина Белинцева, *Архитектура морских курортов Калининградской области* (2018), p. 81: Kaiser Wilhelm II did not want to hand over his Rominten hunting house to Hermann Göring; the passage cites Gautschi and Winsmann-Stein.
- `80567c49-ce39-54a7-afad-b88e10f716f5` — the same work (2018), p. 207: image caption for the Rominten/Krasnolesye hunting house, architect H. H. Munte, 1890–1891.
- `da65d8e2-95f2-5938-98a8-bc730fd6239b` — *Illustrierter Führer durch Königsberg i. Pr. und Umgebung* (1926), p. 91: lists the Rominter Heide and “Jagdhaus Rominten”.
- `64dedbed-0fa3-51b8-8ca9-33a0d2279622` — *Ostpreußen* (1935), p. 106: describes the Rominter Heide as a 250 km² forest; mentions hunts by Teutonic knights, a hunting castle built by Brandenburg electors, and the former Kaiser selecting it as a permanent hunting ground after his first visit in 1890.
- Albert Zweck, *Ostpreußen. Land und Volk. Erster Band. Litauen* (1898), p. 33, also surfaced: it describes annual autumn hunting visits to Theerbude/Rominten and Kaiser Wilhelm II's 1890 visit and hunting-castle plans. The search result's complete citation/locator was returned; no separate fetch was completed.

**Classification: direct support.** RKB directly supports the forest's historic hunting role, the 1890 imperial visit/selection and the Rominten hunting house. This grounds the post's reference to the Prussian/German imperial hunting history.

## Consolidated outcome

| Candidate | Actual search calls | Classification | Evidence use |
|---|---:|---|---|
| `vk:-212130668:1497` | 2 | contextual-only | Related local film production, but different film title; not direct confirmation |
| `vk:-212917964:124` | 2 | not-found-in-checked-queries | Only an Hoffmann image caption; no biographical/Nutcracker support |
| `vk:143652664:3183` | 2 | contextual-only | Litovsky Val defensive context; different fire station at another address |
| `vk:148334123:503` | 2 | contextual-only | Direct early-cinema chronology; no Villa Aron/Hans Aron evidence |
| `vk:-213111974:837` | 2 | direct support | St George church's 1313 date; predecessor and 1807 context |
| `vk:-212819188:398` | 2 | direct support | Imperial hunting use and Rominten hunting house |

All six candidates remain governed by the unchanged UR-025 gate. This evidence receipt does not create a comment, publish anything, change any candidate status, or make any candidate comment-ready by itself. Any candidate whose support is contextual-only or absent still needs ordinary human/owner suitability and claim selection; insufficiently supported specific claims must be omitted. No VK write actions were performed.
