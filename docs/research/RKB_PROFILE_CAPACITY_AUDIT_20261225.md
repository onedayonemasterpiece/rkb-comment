# Crawler profile intake vs assessment capacity — 2026-12-25

## Scope and evidence boundary

This is a read-only comparison of five retained, valid monitor receipts (v18, v21, v22, v23 and v25). It is not the final five-run acceptance series: the runs span pre-final and intermediate code, v23/v25 are inner PARTIAL, and v26 is invalid. No crawler caps or code were changed from this audit.

The newest accepted data checkpoint remains v25, run `rkb-vk-monitor-20261224T181807Z`: provider COMPLETE / inner monitor PARTIAL; SQLite 1,220,608 bytes, SHA-256 `6666976f1edab41b29f94b9036c39516ecc3abdfa39fd1b54bfb95f2164f289d`. The existing independent attestation operation `op_ac7fdd5f4f92d13cfccd6d7c` returned all **11/11 checks true**, including exact SQLite readback bytes/hash, receipt-to-`runs.metrics_json` equality, required outputs and no VK writes. v26 remains attempt 8/8 / provider ERROR, with no official outputs; its recovered SQLite is diagnostic only. No new Kaggle push or run is allowed under the exhausted 8/8 attempt budget.

## Five-run profile queue comparison

| Run | Profile pending before → after | Net | New profiles | Sample attempts | Completed | Blocked | Posts fetched | Source triage assessed / errors | Included / reviewed / excluded | Profile root pages attempted |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| v18 | 253 → 279 | +26 | 32 | 6 | 4 | 2 | 19 | 4 / 0 | 0 / 1 / 3 | 3 |
| v21 | 279 → 292 | +13 | 20 | 7 | 5 | 2 | 25 | 5 / 0 | 0 / 4 / 1 | 0 |
| v22 | 292 → 309 | +17 | 24 | 7 | 7 | 0 | 35 | 7 / 0 | 0 / 2 / 5 | 0 |
| v23 | 309 → 321 | +12 | 25 | 13 | 8 | 5 | 32 | 8 / 0 | 0 / 2 / 6 | 0 |
| v25 | 321 → 339 | +18 | 21 | 3 | 3 | 0 | 14 | 3 / 0 | 0 / 2 / 1 | 0 |
| **Total** | **253 → 339** | **+86** | **122** | **36** | **27** | **9** | **125** | **27 / 0** | **0 / 11 / 16** | **3** |

Communities are separate and moved from pending 106 → 102 → 99 → 96 → 89 → 88, a net reduction of 18 across the same comparisons. Do not combine the two queue types.

The arithmetic reconciles exactly: **122 new profile IDs − 36 profile sample attempts = +86 pending**. Only 27/36 attempts completed; 9 were blocked. Thus profile intake averaged 24.4 additions per run while the monitor attempted 7.2 samples per run (5.4 completed), and pending grew in every observed run. The total is a historical capacity signal, not proof that final tuned code cannot catch up: v18–v23 use earlier revisions and v23/v25 stopped PARTIAL.

## v25 source-level diagnosis

The v25 inner monitor receipt and five-row source-sample audit show:

- Registry: 209 guide sources (110 communities / 99 profiles); crawler before/after 112 communities and 372 → 393 profiles; permanent monitor roster 113 communities / 98 profiles.
- One community discovery/root page was attempted and scanned; profile root pages were 0/0/0. In that run, 21 new profile IDs were recorded. The receipt does not establish that all 21 came from that single page, so no causal attribution is made.
- Profile sampling attempted/completed 3/3, blocked 0, with 14 posts fetched; all 3 triage attempts were assessed, with 0 profile triage errors. Decisions were 0 included, 2 review and 1 excluded. Two reviewed profiles had weak evidence (one was photo-only with no text; the other had no usable regional/historical signal in the sample); the excluded profile's sample was federal/political content without local historical/heritage relevance. No profile was added to the permanent monitor roster.
- The fifth source-sample item was a **community**, not a profile: OpenCode timed out on community `-216591354`. Its sample decision was `triage_error`; this caused v25 to stop at `crawler_source_sampling`. Of six physical OpenCode requests, four succeeded, one returned `provider_free_limit`, and one timed out. The quota rejection affected only the Lightning model; the timeout was the terminal stop in the old v25 run. Profile samples themselves had no triage errors.

The v25 effective budgets recorded in its receipt were: crawler logical decision budget 20, discovered-source sample limit 20, discovery-page limit 1, and one post per source. Only five source triage attempts were reached (two community + three profile) before the timeout. Hence the observed 3 profile samples do **not** show that the full 20-source budget was exhausted.

## Current code/test interpretation (offline evidence only)

The current live PR Notebook source is blob `017242bf2eb9b3e6da96149b34ede5f3d3496f32`; its wiring regression test is blob `8b57bcaffd983347a5aaade8c9eb9f7ac17aca6e`. In this source snapshot:

- The ordinary text-model pool is constructed as the configured primary model plus the seven explicitly verified free text alternatives, deduplicated. The wiring test asserts exactly eight distinct IDs and checks the primary model is included.
- For ordinary text/source calls, a subprocess timeout records the failed physical request, advances rotation and continues with the next non-exhausted model. The focused wiring test exercises timeout → next model without repeating the same context. Explicit vision calls remain pinned.
- The per-run crawler decision/sample cap remains 20 and the discovery page cap remains bounded at 4 in code; v25's actual configured discovery-page limit was 1.

These are offline source/test properties, not live Kaggle proof. v25 was an earlier run and its receipt recorded a seven-ID pool (DeepSeek, MiMo, Lightning, Super-VL, Muse, Flint and Hy4); the intent had expected a pool size of eight and named `opencode/big-pickle` as primary. Its physical usage ledger did not include `big-pickle`. Therefore v25 does **not** prove the repaired eight-model path. The current source's 8-ID and timeout-fallback behavior remains a live acceptance gap because v26 did not supply a usable official receipt/model ledger and the 8/8 push budget is exhausted.

## Decision

No parameter change is justified from these receipts alone. The comparison identifies a persistent intake/assessment imbalance, but actual assessment stopped well before its 20-decision cap in v25, and the current timeout-fallback repair has not had a valid live run. Raising caps now would mix two causes (early model timeout versus configured throughput) and risk optimizing counters rather than queue quality. Preserve crawler-first ordering and the existing 20-source cap until live evidence from an authorized future run can measure sustained use of the repaired fallback path; that run cannot be started in this window or within the exhausted current attempt budget.

No changes to code, Notebook, tests, configuration, SQLite, Datasets, kernel, RKB database or VK were made. No comments/posts/replies were written; VK write actions = **0**. Goal remains active/incomplete (`goal_done=false`).
