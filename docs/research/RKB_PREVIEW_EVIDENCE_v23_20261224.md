# RKB evidence enrichment — v23 Preview candidates

Observed: 2026-12-24. ChatGPT-side RKB MCP read receipt for the exact three candidates in Kaggle v23 Preview. Separate from the Kaggle Notebook receipt; it does not rewrite runs.metrics_json.

- Kaggle run: rkb-vk-monitor-20261224T155747Z (provider v23 COMPLETE; inner monitor partial at 60 VK requests).
- Preview: 3 candidates; all three passed UR-025 in v23.
- RKB MCP: 6 actual hybrid-search requests (two per candidate), all status ok; 18 passages returned. No generic Web Search/Web Fetch was used.

## 1. Astronomical Bastion — vk:-231606395:373

Post topic: restoration of the bastion's historical rainwater drainage network: wells, ceramic pipes, tunnels, redoubts and a possible WWII assault-related blockage.

Queries executed:
1. Астрономический бастион ливневая система
2. Астрономический бастион ливневая система керамические трубы редуты

Useful RKB results:
- Андрей Михайлович Кропоткин, Прогулки по Калининграду (2022), p. 333: the Astronomical Bastion is a historical monument built in 1853. This confirms the site's historical anchor, not the drainage network.
- Авенир Петрович Овсянов, В казематах Королевского форта (1999), p. 260: engineering networks in fortress premises included sewerage, water supply, heating, ventilation and drainage; the passage also refers to a water-collection well. This is contextual engineering history, not proof that the described Bastion network is identical.
- The same Ovsianov book, p. 161: the Sternwarte bastion near Bessel's grave and archaeological finds of astronomical instruments. This is location context, not drainage evidence.

Assessment: contextual-only / partial, not direct support for the specific rainwater system. Good discussion angle: ask whether the newly cleared system can be dated/compared to the known fortress engineering networks, and whether the 1853 bastion chronology matches the discovered ceramic conduits. Do not state that RKB has already proved the exact pipe network or WWII damage.

## 2. Svetlogorsk / Rauschen walking route — vk:896241201:47

Post topic: route through historical villas, boarding houses, Kurhaus, trading house and water tower.

Queries executed:
1. Светлогорск Раушен вилла Миньон пансионат сестёр Кесслер история
2. Светлогорск Курхаус пансионат Танненхоф водонапорная башня история

Useful RKB results:
- Ирина Викторовна Белинцева, Архитектура морских курортов Калининградской области (2018), p. 40: Villa Künke is described as one of the early Rauschen buildings in Art Nouveau with historicist half-timbering. This adds architectural context to the route, but it is not a match for the named Villa Mignon/Kessler claim.
- Алексей Борисович Губин, Виктор Николаевич Строкин, Очерки истории Кёнигсберга (2013), p. 42: Rauschen's place-name history is traced from the 13th-century Russemoter/Rause-moter forms to Rauschen. The same page records the 1906 upper railway station and a sanatorium with a water tower built in 1907–1908.
- Малые города Калининградской области. Энциклопедический справочник (2011), pp. 14–15 and 118–119: indexed entries for the water tower, but the returned snippets are too short to assert further detail.

Assessment: contextual support, with a specific useful fact about the 1906 station and the 1907–1908 sanatorium/water tower. It does not independently confirm the Villa Mignon/Kessler sisters identification or every stop on the route. Good comment angle: add the timeline connecting the station and sanatorium/tower; invite readers to compare early resort architecture and identify which buildings still preserve their original details.

## 3. Immanuel Kant / Kant Island — vk:225151:712

Post topic: Kant's birthday, life in Königsberg, teaching at the local university and burial on the island.

Queries executed:
1. Иммануил Кант Кёнигсберг университет биография
2. остров Канта захоронение философа Калининград

Useful RKB results:
- Валерий Иванович Гальцов, Университет в Кёнигсберге (2012), pp. 92–93: Kant's dates and education are documented; he entered Königsberg University in 1740, studied there until 1746, later received a Magister degree in 1755 and became professor of logic and metaphysics in 1770. The entry also mentions his library work and university offices.
- Павел Петрович Кучерявый, Геннадий Михайлович Федоров, География Калининградской области (1989), p. 45: Kant's grave is explicitly placed on the lower island by the trestle bridge.
- Герхард фон Глински, Петер Вёрстер, Кёнигсберг: Conigsberg – Königsberg – Калининград (1996), p. 125: an image caption locates the grave amid the ruins of the cathedral on Kneiphof (Kant Island).
- Кропоткин, Прогулки по Калининграду (2022), p. 47: the island's 2016 Фотоархеология Кнайпхофа information stands show photographs of streets that once stood there.

Assessment: direct support for Kant's university timeline and burial location. Strong comment angle: add the precise 1740–1746 university period, 1770 professorship and the grave's location on the lower part of Kneiphof; optionally ask which traces of the old island city readers find most important alongside the Kant memorial.

## Outcome

- Candidates screened: 3/3.
- RKB queries planned/executed: 6/6.
- RKB MCP requests successful/failed: 6/0.
- Passages returned: 18.
- Assessment: 1 direct-support candidate, 1 contextual-support candidate, 1 contextual-only partial candidate.
- The Notebook's local reader remains unavailable because no controller-issued local reader capability is wired into that separate Kaggle consumer. This does not invalidate these six successful, authorized RKB MCP queries.
- No VK comment/post/reply was written or published.


## Exact authorized MCP passage receipt — v23 (refreshed 2026-12-25)

Six saved v23 query strings were executed through the authorized Kalinigrad_base.search MCP. This is ChatGPT-side evidence, separate from Kaggle runs.metrics_json.

- 3 candidates; 6/6 planned queries; 6 actual MCP calls; 6 status=ok; 0 failures/unavailable.
- top_k=3; 18 result slots (some passage IDs recur); all hits complete, incomplete=false and next_id=null.
- Every call reported mode=hybrid, retrieval_mode=bge_lexical, observed_data_seq=66155 and observed_projection_seq=66155.

### 1. Astronomical Bastion — vk:-231606395:373
Permalink: https://vk.com/wall-231606395_373

Query 1: Астрономический бастион ливневая система
- 941f764c-a926-5acb-8afb-76c8775ee38e — Андрей Михайлович Кропоткин, Прогулки по Калининграду (2022), p. 333: the Bastion is a historical monument built in 1853.
- eccccd63-a521-59d9-85ec-f1825d297bdf — Восточная Пруссия. С древнейших времен до конца Второй мировой войны (1996), p. 437: general defensive-system context about bastions and towers.
- d3b9ef67-a258-542c-a34a-ca024e5f2c5f — Авенир Петрович Овсянов, В казематах Королевского форта (1999), p. 161: Sternwarte near Bessel's grave and archaeological astronomical instruments; not the post's drainage system.

Query 2: Астрономический бастион ливневая система керамические трубы редуты
- d3b9ef67-a258-542c-a34a-ca024e5f2c5f — Ovsyanov (1999), p. 161; same Sternwarte passage.
- eccccd63-a521-59d9-85ec-f1825d297bdf — Восточная Пруссия (1996), p. 437; same generic fortification context.
- 0fe839a7-97c6-573b-9e76-48b8833e4ff3 — Ovsyanov (1999), p. 260: fortress engineering networks included sewerage, water supply, ventilation, drainage and a water-collection well.

Assessment: contextual-only/partial for the specific reported restoration. RKB confirms the Bastion's 1853 historical anchor and supplies general fortress drainage context, but no returned passage proves the exact pipes, wells, tunnels, redoubts or WWII blockage.

### 2. Svetlogorsk / Rauschen route — vk:896241201:47
Permalink: https://vk.com/wall896241201_47

Query 1: Светлогорск Раушен вилла Миньон пансионат сестёр Кесслер история
- 7a12225b-0177-57b5-9422-cd0c9cb6d66c — Ирина Викторовна Белинцева, Архитектура морских курортов Калининградской области (2018), p. 40: Villa Künke, an early Rauschen Art Nouveau building; this is not Villa Mignon.
- da3a1689-a011-5e23-b778-38cb6f9b66b5 — Алексей Борисович Губин, Виктор Николаевич Строкин, Очерки истории Кёнигсберга (2013), p. 42: Rauschen place-name history.
- 953228cd-e67a-578d-b515-64e9198b2640 — Gubin and Strokin (2013), p. 42: upper railway station opened in 1906; a sanatorium with a water tower was built in 1907–1908.

Query 2: Светлогорск Курхаус пансионат Танненхоф водонапорная башня история
- 953228cd-e67a-578d-b515-64e9198b2640 — Gubin and Strokin (2013), p. 42; same station/sanatorium chronology.
- 73b2c7e1-1ad6-5c8e-b1d3-21e0166fae0e — Малые города Калининградской области. Энциклопедический справочник (2011); retained as a returned result ID, but not used as a factual support point.
- d6157344-6a07-5c4c-9d57-a390bc43364e — the same 2011 encyclopedia, pp. 154–155; returned heading “Водонапорная башня”, a subject locator but not evidence for every route stop.

Assessment: contextual support for the Rauschen/Svetlogorsk setting and the 1906 / 1907–1908 chronology. The checked queries did not identify Villa Mignon or the Kessler sisters; do not transfer the Villa Künke result to that named property.

### 3. Immanuel Kant / Kant Island — vk:225151:712
Permalink: https://vk.com/wall-225151_712

Query 1: Иммануил Кант Кёнигсберг университет биография
- 614dfb91-7af9-5409-a75a-ccc7eb4752dd — Валерий Иванович Гальцов, Университет в Кёнигсберге (2012), pp. 92–93: Kant's dates; university study 1740–1746; Magister degree in 1755; professorship of logic and metaphysics in 1770.
- 60466728-bc8c-542b-a5a2-6a2c1192e952 — Gubin and Strokin, Очерки истории Кёнигсберга (2013), p. 121: university period 1740–1746 and subsequent private tutoring.
- 0561ec51-f8a0-5725-904d-155013cf8be7 — Андрей Михайлович Кропоткин, Прогулки по Калининграду (2022), p. 8: education and burial in the professor's crypt of the cathedral.

Query 2: остров Канта захоронение философа Калининград
- 05458d6c-6037-5a80-81c2-0a935dfc692d — Павел Петрович Кучерявый, Геннадий Михайлович Федоров, География Калининградской области (1989), p. 45: Kant's grave on the lower island by the trestle bridge.
- 78685bce-c931-59c2-a97f-248f07328cf7 — Герхард фон Глински, Петер Вёрстер, Кёнигсберг: Conigsberg – Königsberg – Калининград (1996), p. 125: caption locates the grave among the cathedral ruins on Kneiphof.
- 613bfaf6-f20d-5edd-97d9-2d833b64662f — Kropotkin (2022), p. 47: 2016 “Фотоархеология Кнайпхофа” information stands and historical-street photographs; island context, not a second burial-location proof.

Assessment: direct historical support for Kant's university timeline and burial location.

## Receipt disposition

- Calls: 6; successful: 6; failures/unavailable: 0; returned result slots: 18; distinct passage UUIDs: 13.
- Bastion: contextual-only/partial for the exact drainage claim.
- Rauschen route: contextual support; named Villa Mignon/Kessler detail not found in checked queries.
- Kant: direct subject support for university timeline and burial place.
- No generic Web Search/Web Fetch, no RKB DB write and no VK write/comment/reply/publication. No Kaggle metrics were modified.
