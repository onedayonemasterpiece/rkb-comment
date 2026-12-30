# RKB-EXP-003 — Validate an owner-provided original-post corpus artifact

**Task ID:** RKB-EXP-003
**Problem Key:** screening.gold-corpus.owner-provided-source-artifact
**Task type:** INVESTIGATION
**Priority:** P1
**Status:** BLOCKED — awaiting one pre-existing, already-authorized source export/receipt from the project owner.
**Role sponsor:** FQO (measurement/corpus accountability; no FQO role claim is implied)
**Related tasks:** RKB-EXP-001, RKB-EXP-002, RKB-VK-001
**Canonical repository:** onedayonemasterpiece/rkb-comment, default branch main

## Owner-relevant result

Deliver a frozen, reproducible corpus of 30–50 consecutive original posts from «Это Кёниг, детка!» that satisfies docs/research/corpus-schema.md. This task validates and packages an owner-supplied artifact from a source that was already authorized before delivery. It does not discover or invoke a new VK/provider access route.

## Exact blocker

RKB-EXP-001 inspected canonical main, the TeleMax index, the VK access audit, the Main v37 Notebook and available Main JSON outputs. The admissible count is 0/30–50. TeleMax has snippets only. Main triage-audit has no original_text field; its four preview-outbox full-text candidates belong to other communities. The Main SQLite file is present but its contents were denied by the local safety guard; that guard must not be bypassed. The VK-001 packet independently reports no approved identity-preserving read receipt/locator and prohibits using provider discovery as a permission workaround.

## Required owner input

Supply one file or durable artifact reference from a pre-existing, already-authorized source. It must include 30–50 consecutive posts from the exact community and a manifest proving the contiguous source window (for example stable export ordering/sequence positions, start/end timestamps and capture time). The export/receipt must contain no tokens, cookies or raw secret values.

## Per-post admission contract

Every record must satisfy docs/research/corpus-schema.md:

- exact, reproducible individual VK wall permalink;
- native vk_owner_id and vk_post_id from a trusted source;
- original published_at timestamp and timezone where available;
- captured_at;
- exact source_method and source_receipt with secrets removed;
- verified community title and handle;
- unmodified text_original with punctuation and line breaks preserved;
- attachments and attachment references where available.

Do not infer missing IDs from a URL, snippets, summaries or derived model output. Do not mix other communities, select only promising posts, or claim a contiguous sample without sequence evidence. Only records that pass all required fields may be labelled verified_post.

## Scope and prohibited actions

- Read and validate only the owner-provided artifact and its provenance manifest.
- No live VK read, provider discovery call, social_capabilities call, alternate provider route, browser login, token use or access-scope change.
- No VK write, SQL/database write, credential/secret read, controller bypass, model-generation call, filter/threshold change, UR-025 change, PR merge or deployment.
- Preserve the original owner-supplied artifact bytes and record its SHA-256; create a normalized corpus artifact only after admission succeeds.

## Outputs and acceptance

1. A SHA-pinned source receipt and contiguous-window manifest.
2. A normalized JSONL corpus of 30–50 records with all required admission fields and chronological sequence order.
3. Exact denominator accounting: total rows received, unique native post IDs, duplicate/incomplete rows, count admitted as verified_post, and shortfall if fewer than 30.
4. A validation report proving source/community identity, permalink structure, timestamps, text fidelity, field completeness and sequence continuity.
5. An explicit UNKNOWN for any property the supplied artifact cannot establish; never upgrade candidate_only or rkb_evidence_only to verified_post.

The task is DONE only when at least 30 and at most 50 consecutive records are independently validated as verified_post and the normalized artifact plus its source/continuity receipts are committed to this canonical repository. Otherwise remain BLOCKED with exact row counts and the smallest missing owner input.

## Dependency and downstream gate

RKB-EXP-002 (paired three-required-path live calibration) must remain DRAFT until this task is DONE and the separate Gemini/Gemma live same-turn controller prerequisites are accepted. OpenCode's existing PG Lab retrieval proof is not a substitute for a calibrated post-screening decision.

## Current evidence pointers

- RKB-EXP-001 result packet: docs/operations/tasks/RKB-EXP-001-four-mode-post-screening-calibration.md.
- Corpus schema: docs/research/corpus-schema.md.
- TeleMax/index receipt: docs/research/2026-12-22-telemax-post-index.md.
- VK access audit: docs/research/2026-12-22-vk-access-audit.md.
- Current VK read-boundary audit: docs/operations/tasks/RKB-VK-001-post-qualified-comment-thread-scan.md.
- Main output evidence: receipt SHA-256 ddd2e93ce5964ec302ec6cdd2694961e20577205378242cf87df1a68ad18f4f3; triage SHA-256 59384b8253313609aa3dc57d4bff107442d19c0416e3140febd39a7591af6dcd; preview-outbox SHA-256 3a99fc7efaa581c816fced3a78341050ca2db75579f0a5a639dda33d16f9a7ce.

## Existing Library source-discovery check — 2026-12-30

A bounded read-only search was performed against the existing user Library because this task's only permitted source is a pre-existing, already-authorized owner export/receipt. No VK/provider/API access or alternate source discovery was performed.

- Search scope: Files Library only (`scope.surfaces=["library"]`); no conversation-only files were searched.
- Search batch 1 (3 semantic queries; `top_k=10`): (1) “30–50 consecutive original VK posts from «Это Кёниг, детка!» with exact wall permalinks native owner_id post_id original text and sequence manifest”; (2) “owner-supplied authorized VK export or read receipt for the community Это Кёниг детка, contiguous post sequence”; (3) “verified_post gold corpus JSONL manifest permalink text_original vk_owner_id vk_post_id”. Ten ranked results returned; `next_cursor=null`, no warnings.
- Search batch 2 (3 exact-name/schema queries; `top_k=15`): (1) “Это Кёниг, детка! VK оригинальные посты полный текст permalink экспорт последовательность”; (2) “verified_post vk_owner_id vk_post_id VK corpus”; (3) “Это Кёниг wall permalink text_original original posts”. Ten ranked results returned; `next_cursor=null`, no warnings.
- Result assessment: neither batch surfaced a corpus/export/receipt containing the required consecutive target-community originals and sequence manifest. Returned results were unrelated historical/code/media artifacts. No result was opened or materialized as a candidate corpus, because none matched the required artifact identity.
- Evidence limit: these were semantically ranked Library search results, not a byte-level or exhaustive inventory of all Library content. The absence of a match in these result sets does not prove that no artifact exists elsewhere or outside the indexed/searchable Library.
- Admission count and lifecycle: no source rows were received or validated in this check; admitted `verified_post` count remains **UNKNOWN for this search**, and the previously established canonical evidence baseline remains 0 qualifying records. No record was promoted. Task remains `BLOCKED`; registry status is unchanged.
- Exact unblock condition remains: the owner supplies one pre-existing, already-authorized export/receipt with 30–50 consecutive target-community originals plus sequence manifest and all per-post schema fields. No new VK read, provider discovery, login, token or alternate route is authorized by this result.

No file was materialized, no JSONL corpus was created, and no tests or code/runtime operations were run. VK/provider/DB/SQL/Kaggle actions and writes: 0. Secret reads: 0. PR merge/deployment: 0.


## Additional Library metadata inventory — 2026-12-30

A further read-only discovery pass was performed after the two semantic searches above. It inspected metadata only and did not open candidate contents or materialize files.

- Claim / scope: the existing RKB-EXP-003 task claim is Slack `1798633229.523299` in thread `C0C8RT9JB2P` / `1798468236.395289`. The search was limited to the already-existing Files Library; no VK/provider/API access, login, token use, or external source discovery was performed.
- Targeted recursive folder listing at `2026-12-30T12:21:18.368668Z`: `/Projects/rkb-comment` returned 0 items, no cursor and no warnings.
- Targeted recursive folder listing at `2026-12-30T12:21:20.614184Z`: `/RKB` contained its `Handoffs` directory and one file, `rkb-rif-177-review-fixes.patch`; no post export/corpus/sequence artifact was present in that folder listing.
- Targeted recursive folder listing at `2026-12-30T12:21:23.862349Z`: `/Публикации в соцсети` contained nine image assets (PNG/JPEG); no text/JSON/CSV export or manifest was listed.
- Targeted recursive folder listing at `2026-12-30T12:21:27.867334Z`: `/Handoffs` contained one `lovekgd-design-system` handoff markdown file and its folder; the title/path is unrelated to the requested target-community corpus, so its contents were not opened.
- Root recursive metadata page at `2026-12-30T12:21:34.191766Z`, requested with `limit=1000`, returned 200 items, no warnings, no `total_count`, and a non-null `next_cursor`. The 13 entries matching VK/post-related filename terms in that returned page were image assets (numbered VK-format JPG/PNG files), not text exports. This is a partial page, not an exhaustive root listing.
- A broader four-query Library search with `top_k=50` returned 50 ranked results and a non-null continuation cursor. Filtering those returned records for the exact target community and corpus field vocabulary surfaced five strong-term matches, but these were old event/publication integration snippets (including general VK repost/comment code), not a 30–50-post target-community source artifact. No result established the target community, native post IDs, captured original text, or a contiguous sequence manifest.
- No candidate file content was opened; no file was materialized; no corpus rows were received, validated, or promoted. The canonical admitted-corpus baseline therefore remains 0 known qualifying `verified_post` records. The presence/absence of an export in the unenumerated remainder of the Library remains UNKNOWN because the root listing is paginated and the broad semantic search also has a continuation cursor.
- Decision: the metadata-only route found no qualifying artifact in the directly relevant project, RKB handoff, social-publication and general handoff folders, and no strong candidate in the first 50 broader ranked results. Do not treat this as proof that no owner artifact exists anywhere. The exact unblock condition remains one pre-existing, already-authorized owner export/receipt with 30–50 consecutive target-community originals, a continuity manifest, and every per-post schema field. No denied capability or external access route was repeated.

No source bytes were copied or altered; no JSONL was created; no tests, code/runtime operations, Kaggle runs, provider generations, VK reads/writes, SQL/DB/Dataset writes, secret reads, PR merge or deployment occurred.


### Top-level Library folder cross-check

- A non-recursive root listing at `2026-12-30T12:22:55.942774Z` showed the first 31 direct Library folders, including `/Projects`, `/RKB`, `/Handoffs`, and `/Публикации в соцсети`. None of the returned folder names was a VK, Telegram, corpus, or target-community export folder. The response was paginated (`next_cursor` present; `total_count` not supplied), so this is not an exhaustive folder census.
- This cross-check supports the decision to inspect the directly relevant project, RKB and handoff folders, but it does not eliminate the UNKNOWN in the unenumerated Library remainder.


## Additional Library retrieval and candidate discrimination — 2026-12-30

Task-only window claim: Slack `1798634493.554589` in thread `C0C8RT9JB2P` / `1798468236.395289`. Launcher window/job: `5807f960-a950-4f92-8619-514586b5b1e7`. This was a task-only investigation; no FQO role takeover.

### New semantic retrieval

- Searched only the existing Files Library with three queries covering: the exact target community plus 30–50 consecutive original posts/permalinks/native IDs/sequence manifest; a pre-existing authorized owner VK export/receipt for that community; and the `verified_post` corpus/schema vocabulary.
- Requested `top_k=100`; the service returned 99 ranked results, `next_cursor=null`, no warnings. The Files response did not supply `response_timestamp`; exact retrieval time is UNKNOWN.
- Reviewed the exact community/schema term matches and the highest-ranked results. They were unrelated event-bot code/history, generic VK repost/comment artifacts, media, and non-target regional material. No returned result established the exact community together with 30–50 original texts, trusted native IDs, and a contiguous sequence manifest.
- This is a bounded indexed semantic search, not proof that no file exists anywhere in the Library.

### Candidate discrimination from Library metadata/snippets

- Recursive metadata-only listing of Library root `/` returned the first 1,000 entries (five pages of 200); `total_count` was not supplied and the listing still had a continuation cursor. No matching target-community export/corpus appeared in those 1,000 entries.
- `vk_monitoring_added_sources_20261115.json` (10,153 bytes) was checked through search snippets only. Its metadata identifies a separate EventsBot production source registry (`RunCoveer:/data/db.sqlite:vk_source`) and examples for other groups/users; it is not the RKB Comments corpus and does not contain the requested target-community sequence.
- `vk_discovery_kaliningrad_20261115_updated.md` (14,235 bytes) was checked through search snippets only. It is a regional organizer-discovery list with example wall links for other organizers, not 30–50 consecutive originals from `Это Кёниг, детка!`; it has no such corpus or sequence manifest.
- Other VK-named items in the first 1,000 metadata entries were media assets, unrelated history materials, or unrelated archives. No candidate content was opened or materialized; the two candidate file identities above were ruled out from the returned snippets.

### Decision, evidence limits and next action

No source rows were received. Admitted `verified_post` count remains **0 known qualifying records**; no rows were validated or promoted and no normalized JSONL was created. Task remains `BLOCKED`, not DONE/NO_CHANGE.

The remaining unknown is the unenumerated remainder of the Library: the root metadata listing is paginated, has no `total_count`, and its continuation was not exhausted in this window. Continue metadata-only root pagination in a later window, opening a file only after metadata/snippets identify a plausible pre-existing owner export for the exact target community. Never substitute the EventsBot registry, a discovery list, unrelated community samples, public URL discovery, or live VK/provider access.

Exact reactivation condition remains: one pre-existing, already-authorized owner export/receipt for `Это Кёниг, детка!` with 30–50 consecutive original posts, a continuity manifest, and every required per-post schema field. No VK/provider/API call, token or secret read, DB/SQL/Dataset write, runtime/Kaggle operation, file materialization, code change, PR, merge or deployment occurred in this window.


## 2026-12-30 — exhaustive Library root metadata pagination

**Window / ownership**
- Recurring goal window/job: `6467ba9d-bc38-409f-a652-ec5a6455268d`; lane `tasks`.
- Selected task: `RKB-EXP-003` — `INVESTIGATION / P1 / BLOCKED`. Task-specific takeover claim in canonical Slack thread `C0C8RT9JB2P`, root `1798468236.395289`: `1798634962.383619`. Previous EXP-003 claim was `1798634493.554589` (14:41:33 EET); at selection, the current thread read showed no later EXP-003 claim/heartbeat and the evidence was older than five minutes. No FQO role takeover and no child Launcher.
- Canonical routing was fetched without a ref from repository `onedayonemasterpiece/rkb-comment`, default branch `main`: registry blob `f733c42e26ce2fef0943387a025361b2f2369dbc`; Product Completion Plan blob `474445622f4751c6b0c90b1b9d79bbf6ff79ee24`; this packet base blob `14c486c326db30975653eea181370b76ed584418`; lifecycle blob `5b71de30ce568eb86cdac24c49dd00c4f5df4276`; first Handoff override blob `73de4466c28641b564e9163279f2b4ef6c966c93`.

**Execution, in chronological order**
1. Re-read the canonical Slack task thread and the selected task packet. The packet's next safe action was metadata-only pagination of the Library root; its previous 1,000-item listing had stopped with a continuation cursor.
2. Restarted `files.list` at Library root `/` using `surface=library`, `recursive=true`, fixed `limit=200`. The first page returned 200 items at `2026-12-30T12:49:29.466465Z`, `total_count` absent, and a continuation cursor. A manual cursor replay attempt returned `Invalid cursor`; no project data was changed. The listing was restarted and all cursor continuations were then consumed in-memory from the corresponding source responses, without copying or reconstructing cursor values.
3. Final response timestamp `2026-12-30T12:53:38.908818Z`: **20 pages / 3,890 metadata entries**, `next_cursor=null`, `total_count` not supplied, no warnings, no repeated cursor. The complete currently enumerable Library root listing was traversed.
4. Filename/path metadata matches included generic VK archives and media, unrelated regional/EventBot discovery/source material, and several `/Сайт анонсов/` corpus/research files. No returned name/path identifies an already-authorized export for `Это Кёниг, детка!` with 30–50 consecutive original posts and a continuity manifest. Prior indexed Library search in this packet had returned 99 ranked results with no continuation and no qualifying exact-target artifact; the two previously examined candidate snippets were ruled out as unrelated EventsBot/regional-organizer material.
5. The generic archive candidates were not opened: their metadata does not establish that they contain the exact target-community corpus or its sequence manifest. No file content was read, downloaded, materialized or copied.

**Decision / evidence limits**
- This completes the supported Library-root metadata-pagination route: 3,890 returned entries, all continuation cursors exhausted. No qualifying corpus was found by metadata identification. This does **not** prove that an arbitrary archive has no relevant content, nor that an owner-controlled source outside the indexed Library does not exist; root `total_count` was not supplied.
- Admitted `verified_post` count remains **0 known qualifying records**. No rows were received, validated or promoted; the `EXP-001` gold denominator remains 0/30–50.
- Keep `RKB-EXP-003` `BLOCKED`. Reactivation condition is unchanged: one pre-existing, already-authorized owner export/receipt for `Это Кёниг, детка!`, containing 30–50 consecutive original posts, the continuity/sequence manifest, and every required native identity, permalink, timestamp, full-text and provenance field. Do not substitute generic VK files, public URL discovery, unrelated archives, or live VK/provider access.
- No VK/API/provider calls, secret reads, file materialization, DB/SQL/Dataset writes, Kaggle/runtime operation, code edit, test, PR/branch mutation, merge, deployment or cleanup occurred. Product goal and task-goal lane remain open; `goal_done=false`.


## Date-filtered Library metadata continuation after exhaustive root scan — 2026-12-30

**Purpose and scope.** Complete the previously unexhausted metadata-only query for files modified after the exhaustive Library root inventory completed at `2026-12-30T12:53:38.908818Z`. This is a delta check, not a repeat of the 3,890-entry root scan and not a content search.

**Exact request.** Files Library surface; root path `/`; recursive; files only (folders excluded); page limit 200; sorted by `modified_at` descending; filter `modified_after=2026-12-30T12:53:38.908818Z`. The same request shape was retained when following the provider cursor.

**Read-only result.**
- Page 1 response: `2026-12-30T13:58:46.129693Z`; 0 metadata items; a continuation cursor was returned.
- Page 2 response: `2026-12-30T13:58:48.348370Z`; 0 metadata items; `next_cursor=null`.
- Combined: 2 pages, 0 items, no warnings. No `total_count` was supplied.
- No candidate filename/path matching the target community or the corpus/export vocabulary was returned. No file content was opened, downloaded, materialized or copied.

**Decision / remaining boundary.** The date-filtered Library delta route is now exhausted for files modified after the prior exhaustive scan. This reduces the previous continuation-cursor uncertainty; it does not prove that an owner-controlled source outside the Library exists or does not exist. No post rows were received or validated; admitted `verified_post` remains 0 known qualifying records. Keep this task `BLOCKED`: reactivate only on the exact pre-existing, already-authorized owner export/receipt with 30–50 consecutive originals from `Это Кёниг, детка!`, a continuity manifest, trusted native IDs, permalinks, timestamps, unmodified full text and provenance. Do not reopen generic archives or use VK/provider discovery as a substitute.

No content read/materialization, VK/provider call, Kaggle/runtime operation, SQL/DB/Dataset write, secret read, code change, test, PR/merge/deployment or cleanup occurred.