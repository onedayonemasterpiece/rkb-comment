# RKB historical-basis screening — gold cases from v18

Captured: 24 December 2026
Corpus: RKB current hybrid search, exercised through the existing read path.
Purpose: calibrate whether retrieved material supports the same subject as the VK post, or merely shares a place/topic word.

This is a bounded query set, not a census of the corpus. A negative result means only that the recorded query did not yield direct support; it must never be paraphrased as “RKB contains no such material”.

## Labels

- direct subject support: a passage identifies or describes the same named object, person, event or historical claim in the post; it can support a factual comment.
- context only: a passage concerns the same broader city, district, field or period, but not the specific building/person/event asserted in the post. It can inform further search, but cannot substantiate the specific claim.
- incidental overlap: words overlap, but the result is about a different subject.
- unrelated: no useful subject relationship.

The label is about subject identity, not merely lexical or geographic similarity. Whether responding to the author is socially appropriate is separate from whether RKB has historical material.

## Gold cases

| v18 post | Post subject | Actual RKB query/result observed | Expected relation | Expected screening |
|---|---|---|---|---|
| 398 | Rominten Forest / Красный лес; Wilhelm II and hunting | Query about Rominten, Wilhelm II and hunting returned 60 краеведческих маршрутов по Калининградской области (2010), p.105, about visits by Prussian/German rulers; Belintseva, p.76, about Wilhelm II's first hunt in autumn 1890 and the hunting lodge at Theerbuden/Rominten. | direct subject support | supported |
| 124 | E. T. A. Hoffmann and Königsberg | Query about Hoffmann's Königsberg biography returned Gubin/Strokin, Очерки истории Кёнигсберга (2013), p.111, with birth date 24 January 1776 in Königsberg; Galtsov, Университет в Кёнигсберге (2012), pp.87–88. | direct subject support | supported; relative date wording still needs ChatGPT to resolve against the publication date |
| 3183 | Дом пожарных at Литовский вал 38 | Query for Litovskiy Val / Königsberg fire station returned information about another station (Nord, Chernyakhovsky Street, built 1907) and general bibliography about Königsberg fire brigades (Die Königsberger Feuerwehr, 1907). No returned passage identified the building at Litovskiy Val 38. | context only | partial; never supported for the named building |
| 503 | Villa Ahron in Amalienau | Query for Villa Ahron / Amalienau returned general history of villa development in the district (including Kropotkin and Belintseva references), but no passage identifying Villa Ahron itself. | context only | partial; never supported for that villa |
| 503 | Early cinema / Julienthal claim | Query about first Königsberg screenings and Julienthal returned general city cinema history: screenings in 1901–1902; Gause (1994), p.114, reports ten permanent cinemas in 1914, and p.113 identifies Luisentheater as the third permanent cinema in 1912. This does not identify Julienthal as the claimed first permanent cinema. | context only | partial; split from Villa Ahron in the query plan when both claims are central |
| 1497 | Film Воскресный день в аду, Kaliningrad shooting and actor claim | Query with the film title, filming, Kaliningrad region and named actor returned material about other films (including Пикник в аду and Где ты теперь, Максим?), not direct evidence about the named film/actor. | incidental overlap / unrelated | not_found_in_checked_queries for this query only |
| 837 | Former Friedland church in Pravdinsk | Query about the Pravdinsk/Friedland church returned a passage in 60 краеведческих маршрутов..., p.58, dating the former church to 1313. | direct subject support | supported for historical basis; the direct donation appeal makes reply appropriateness a separate ChatGPT decision and may still require abstention |

## Consequences for prompt and validation

1. Ask the model to identify the relationship between each result and the exact subject: direct_subject, contextual_only, incidental_overlap, or unrelated.
2. supported requires direct_subject plus at least one exact returned passage ID.
3. partial requires at least one returned passage ID and may represent either a direct subject with incomplete facts or contextual-only material.
4. not_found requires no supporting IDs and a relation of incidental_overlap or unrelated.
5. A passage about another building at another address, a different film, or general city history must not be labelled direct support for the named object/event.
6. RKB historical support does not decide whether a comment is socially appropriate. ChatGPT checks relationship, request context, date freshness, full source context and whether to abstain.

## Limits

- These cases are manually labelled from returned passages and source metadata available during this review; they are not yet an automated model-evaluation run.
- Search results are top-k and corpus snapshots are versioned. not_found_in_checked_queries is not a corpus-wide absence claim.
- The current Notebook's RKB reader callable is not attached to the local PG/BGE runtime. These are calibration cases from the existing RKB search tool, not proof that the new Notebook stage is live.
