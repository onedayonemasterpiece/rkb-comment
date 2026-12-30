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
