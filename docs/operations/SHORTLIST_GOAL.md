## Latest operational status — 26 December 2026 (window e4b63396-aa82-451f-8c64-97c1513c9808; v32 terminal PARTIAL; state Dataset v8 READY; PG NOT READY; FIOO NOT GRADUATED)

PR #1 remains OPEN/unmerged. Latest docs branch HEAD before this status update: 6fb7612bbd1bf3f24c55bd10081def00f2ca1ed5; executable pins for v32 launch remain Notebook blob 257bf7bc5ab9d96e3cf341a08ceff2927255a426 and embedded module commit f189cef96ac76d80c3ff96902f88a9be078c6f99. Existing kernel zigomaro/rkb-vk-comments-monitor ID154177798/version32; outer run rkb-vk-comments-monitor-261226v32p3dbbd1; job job_e5cb4e010390c6c6dc42a92c / operation op_f522b33b146dc87489078635. Job succeeded/exit0; provider COMPLETE; 11 outputs downloaded, missing_required_files=[] and download_error=null. Inner run rkb-vk-monitor-20261226T152934Z is PARTIAL at monitor_wall_triage/opencode_invalid_output: post3184 from opencode/flint-v1.1-free returned a mismatched post_id. v32 is not a full comparable cycle; no active/unknown main run.

Exact continuation input was Dataset v7: 1,839,104 bytes / SHA-256 bc8ca9a5da065ab58f00c96edfade0428f1177e6d3b9b1cf476f729b59a877a7. Output SQLite: 1,949,696 bytes / SHA-256 1d70448d75936fd3ceee1339b28f9516964412efd451fcc41b67f996c0fec96d; launcher readback_status=exact_receipt_match proves exactly one matching run row and runs.metrics_json equality with run receipt.

v32 run metrics: guide registry209 (110 communities/99 profiles); monitor communities/profiles selected14/14, scanned3/3; wall6 pages/532 items/8 skipped/6 new; prefilter5 pass/1 reject; OpenCode triage5 attempted/4 assessed/1 error; keep/maybe/exclude1/1/2; UR-025 pass1/reject0; queue claimed1/Preview1. Crawler discovered20 sources, 20 sample attempts/17 complete/85 posts; source triage17/17/0 errors. Communities sample6/6/30 posts; profiles14/11 complete/3 blocked/55 posts, profile root1 scanned, community roots0. Profiles460→480, profile pending345→351 (+6); community pending73→67 (-6). OpenCode 23 physical text calls/22 successes/1 timeout/0 quota; runtime inventory unavailable/HTTP403, fallback pool8. Local PG2 query intents planned/0 actual local calls/0 executions/0 passages. VK requests47; VK writes/comments/posts/replies0.

**Latest persistent checkpoint:** Dataset zigomaro/rkb-vk-comments-state-26122416448f1c3e@8 READY, published from v7 by official Kaggle SDK. Publisher job job_7c99771a6dfda6834c8a35e6 / operation op_4f53f9658f181078eb781b2e, request key rkb-comments-state-v8-publish-v32-e4b63396-attempt2. Durable intent is status=verified; official SDK dataset_download_file readback exact; 1,949,696 bytes / SHA-256 1d70448d75936fd3ceee1339b28f9516964412efd451fcc41b67f996c0fec96d; integrity=ok; runs_metrics_exact=true; v7 preserved; delete_old_versions=false. This is a resumable state checkpoint, not a fully accepted run.

One claimed Preview candidate vk:-182466768:1390 passes all six UR-025 predicates; local RKB evidence remains unavailable/pending. Keep pending, not not_found, until real same-run OpenCode local-PG tool calls produce passage/source IDs.

PG NOT READY: upstream regional-knowledge-base/main@3094559c08d260266079f854112a73fc498547aa has native consumer requiring paired dataset_base + dataset_observation for prepare, but inspected controller/WSS producer does not provide authenticated same-run mount observation. Existing download_ticket route is transfer-only; test test_exact_dataset_prepare_uses_versioned_download_without_mount_attestation expressly lacks those fields. No synthetic attestation or ticket substitution. Next: supported provider/controller mount-version observation producer + consumer contract test.

FIOO NOT GRADUATED: runtime model inventory unavailable/HTTP403, fallback pool8 does not prove complete unbounded zero-cost/cost/task/vision/tool-call/quality compatibility. No paid calls, ACL or quota probes. This window did not perform a new v32 post-run Web Search/Web Fetch log audit; prior v30 criterion9 PASS remains historical only.

**Acceptance status:** unchanged and incomplete — five comparable complete runs, two consecutive clean post-tuning audits, final-five per-type backlog non-growth, same-run native PG restore/readiness and local OpenCode passages for eligible candidates, FIOO graduation, and post-fix source isolation remain open. No merge/deploy. goal_done=false. See Worklog §9.126, current Handoff and Restore Context.

---

## Superseded operational status — v32 RUNNING snapshot at 15:37Z (superseded by terminal PARTIAL result below)

PR #1 remains OPEN/unmerged; current docs HEAD 7537dcb2c7610af199f5d6036cbce535a88f0bc1; v32 launch pinned to 3dbbd15f21c34a3b239e730ecfcf444b5252a81c; executable module/Notebook/tests unchanged. Existing kernel zigomaro/rkb-vk-comments-monitor ID154177798/version32; outer run rkb-vk-comments-monitor-261226v32p3dbbd1; job job_e5cb4e010390c6c6dc42a92c / operation op_f522b33b146dc87489078635. QUEUED from15:26:06Z until ~15:29:08Z; RUNNING from15:29:13.548250Z through latest poll15:37:05.000202Z, every5s, blank failure_message, runner unit active/ExecMainStatus0. No inner output bundle, metrics, Preview or SQLite v32 yet. Do not duplicate or cancel; wait for same job terminal.

Exact input state Dataset v7 was reused: 1,839,104 bytes / SHA-256 bc8ca9a5da065ab58f00c96edfade0428f1177e6d3b9b1cf476f729b59a877a7; SDK readback exact. Guide209; private inputs secret/key/state1/1/7; no new Dataset created. Telemetry-only preflight field says state version6 once; later exact events prove v7.

Peer review (messages1798297696/7729): possible UR-025 bypass for expired claimed legacy invalid rows; occurrence in v31 not proven, all four actual Preview pass. Regression should compose invalid legacy claimed → lease expiry → new request; no patch yet. Preview reservation crash path is fail-closed by outer mandatory output gate; coverage gap only, not proven data loss (message1798297608). Preserve this review and no-code-change state.

PG NOT READY (local reader unbound; 21 prior intents/0 actual calls/0 passages; four Preview pending); FIOO NOT GRADUATED (expected pool8 only); v30 source-isolation criterion9 PASS, v32 preflight config true/runtime scan awaits terminal. Historical op_7951 not replayed; recovery snapshot safe before launch. VK writes0. See Worklog §9.125/Handoff; goal_done=false.

## Latest operational status — 26 December 2026 (window 37bbd09b-de47-4383-b326-7576eca81ebd; v31 provider COMPLETE / inner PARTIAL; Dataset v7 READY; PG NOT READY; FIOO NOT GRADUATED)

PR #1 remains OPEN/unmerged. Window-entry docs HEAD `8293644ded468e4b3acff45bb594a1e211312a9e`; executable module/Notebook/test blobs are unchanged. Existing kernel154177798 Notebook v31 provider COMPLETE, but inner monitor PARTIAL at `monitor_wall_triage/provider_free_limit`; stop context `post 977`. Outer receipt proves all required artifacts and one exact SQLite run row. Inner run receipt has 163 metrics fields. Exact state SQLite is 1,839,104 bytes / SHA-256 `bc8ca9a5da065ab58f00c96edfade0428f1177e6d3b9b1cf476f729b59a877a7`; existing private state Dataset `zigomaro/rkb-vk-comments-state-26122416448f1c3e@7` is READY. Publisher job `job_3d567ace8ab305b2eadfcf2c` / operation `op_d267dbad1852e052501ae6aa` verified official SDK byte-exact download, `sqlite_integrity=ok` and receipt↔metrics exactness. Prior Dataset v6 retained. v31 remains a partial checkpoint, not a full comparable cycle.

Monitor: guide registry209 (110 communities/99 profiles); permanent monitor roster communities123/profiles99; wall23 pages/2,283 fetched/20 skipped/23 new; post triage23 attempted/22 assessed/1 error; keep/maybe/exclude4/10/8; UR-0254 pass/0 reject. Crawler: community7/7 completed/35 posts; profile13/12 completed/1 error/56 posts; 91 total; source triage19/19/0; included/reviewed/excluded0/6/13; 24 profiles discovered; community pending80→73, profiles333→345, total pending +5. Candidate queue pending37 before/43 after claim/41 after run; four Preview claims. OpenCode physical51 =41 inference_ok /8 quota /2 timeout; pool8 attempted/exhausted, inventory HTTP403; VK requests64/writes0.

All four Preview candidates pass the six UR-025 predicates and remain `unavailable/local_rkb_reader_not_bound`: four unique owner_id+post_id rows, no local passages. Local PG: 21 query intents planned, **0 actual OpenCode local tool calls, 0 PG executions, 0 passages**; unavailable11, not_searchable3, partial0, not_found0. PG NOT READY. Upstream dispatcher currently supplies download_ticket only; native consumer requires the genuine same-run `dataset_base` + `dataset_observation` pair. Do not infer mount attestation from a transfer ticket or repeat attach.

FIOO NOT GRADUATED: execution of eight selected IDs is not complete zero-cost catalogue/variant/runtime/capability/quality qualification; no paid or quota probes. Full acceptance remains open: five comparable runs, two consecutive clean post-tuning audits, final-five backlog non-growth, source-isolation post-fix live evidence, same-run PG restore/readiness and local OpenCode passages, complete fair zero-cost pool proof. UR-025 criteria are unchanged. Use state Dataset v7 for the next run after a fresh guard. See [Worklog §9.121](../../RKB_COMMENTS_WORKLOG.md), [Restore Context](../../RESTORE_CONTEXT.md), and current [Handoff](RKB_COMMENTS_HANDOFF.md). `goal_done=false`.

---

## Superseded operational status — 26 December 2026 (window `ece7dfe0-6d19-441f-93b2-db195a76cfa4`; frozen guide registry and real v31 push)

PR #1 remains OPEN/unmerged; resolve live documentation branch HEAD from GitHub. The v31 payload was built against executable source HEAD `2f7a4349d81813615398c6cffcff2c3538d4cfb9`; subsequent branch changes are docs-only, and executable Notebook/module/test pins are unchanged. The original host-side guide loader was architecturally wrong: it SSH-read RunCoveer SQLite before Kaggle auth even though the one-time DevCoveer snapshot already existed. Snapshot now repaired (SHA `ac2eec34950cc81619d6e2d49384a09b0e79634da305bbcf675cc6fdf32ca65b`), strict JSON verified, 209 enabled sources = 99 profiles + 110 communities, no duplicate owner IDs. Corrected v31 launcher reads only this local frozen snapshot and has no SSH/RunCoveer path. Compile/isolated loader test PASS. No further RunCoveer access; preserve production audit logs. The observed v31 read-only SQLite `disk I/O error` is not evidence that these reads caused RunCoveer disk exhaustion.

A real Kaggle v31 push is recorded for existing private kernel ID154177798: job `job_6bba636dd447611ef0e27cbd`, operation `op_3e040f85cc310bf14a6b906c`, RUN_ID `rkb-vk-comments-monitor-261226v31p251bfe`; `notebook_pushed` at 13:04:43 UTC, exact Notebook blob `257bf7bc5ab9d96e3cf341a08ceff2927255a426`. Provider transitioned QUEUED→RUNNING at 13:11:00 UTC; latest observation 13:15:48 UTC remains RUNNING with no failure_message. It is not terminal and not an accepted checkpoint. No duplicate push. v30 / Dataset v6 remains the latest valid checkpoint, provider COMPLETE / inner PARTIAL at `provider_free_limit`, not one of five comparable full cycles. Dataset v6 readback exact: 1,572,864 bytes / SHA-256 `2da5273146163a4e653578b7c0490b476ea8aa2ecf2904835a1d825bc23253e4`.

PG NOT READY: 16 planned local search intents / 0 actual local OpenCode PG calls / 0 PG executions / 0 passages; four Preview candidates pending/unavailable, not `not_found`. FIOO NOT GRADUATED. VK writes/comments/posts/replies0. Full acceptance remains open; `goal_done=false`. See [Worklog §9.118](../../RKB_COMMENTS_WORKLOG.md), [Restore Context current override](../../RESTORE_CONTEXT.md), and current [Handoff](RKB_COMMENTS_HANDOFF.md).

Next: observe only the existing v31 provider job until terminal; verify all mandatory outputs and exact SQLite bytes/hash/readback plus run-receipt↔metrics equality before accepting it.

---
## Superseded operational status — 26 December 2026 (window c0ea5ab7-f9f8-4fce-8532-1002085b1692; standard Kaggle GET schemas do not expose same-run mounted Dataset version)

Official `Kaggle/kaggle-sdk-python@0d773843bd91f26f34d1f61636ce4dec2f5a98c6` schemas: kernel metadata exposes Dataset source strings and Notebook version only; Dataset metadata GET returns current Dataset info even when a requested version selects the download notice. Neither proves which Dataset version is mounted by this Notebook run. The exact source blobs are `2eefbe26a8215b03fed9b9034cc27969b7c08dea` and `826cf2656cb3ace7760109eb2662ceebccbd6842`; detailed review is in [Worklog §9.115](../../RKB_COMMENTS_WORKLOG.md). KaggleHub v0.4.2 resolver remains attach-only and calling it would risk a prohibited second attach. No provider API call was made.

PG remains **NOT READY**, and native mounted-byte verification remains fail-closed. Next acceptable path is an authenticated read-only observation of the existing mount or a controller-owned receipt of the original attach, bound to run/nonce/incarnation/Notebook version and canonical path. v30/Dataset v6 remains latest; four local-PG candidates pending/unavailable; 16 planned local queries, 0 actual OpenCode calls, 0 PG executions, 0 passages. FIOO NOT GRADUATED. No Kaggle/Dataset/inference/PG/SQL/VK side effect. UR-025 and acceptance criteria unchanged; `goal_done=false`.

---

## Superseded operational status — 26 December 2026 (window c0ea5ab7-f9f8-4fce-8532-1002085b1692; KaggleHub resolver is attach-only; superseded by SDK schema review)

PR #1 remains OPEN/unmerged. Documentation-only checkpoint from entry HEAD `cbd86bc62339a0ae0c5f7fc116069cbeea075c13`; executable blobs remain module `853d20fd826cf2a970fe6ec32e77196cc279052f`, Notebook `257bf7bc5ab9d96e3cf341a08ceff2927255a426`, monitor tests `ea5f354981271bee80f0b2e3d90bebc4cdb9ef88`, wiring tests `ffd240f66464bad847d8a40bec7c4dd97e55980c`. No source/test/Notebook change and no new CI claim.

Latest data remains v30 / Dataset v6 READY, provider COMPLETE / inner monitor PARTIAL at `provider_free_limit`. Launcher receipt 68,683 bytes / SHA-256 `ecffca2b04301cc3d70e355258ac37f32f2449d7214f0d45be94a3940dec9936`; run receipt 18,604 bytes / SHA-256 `3b4135fe81ad7481859c67c414891b4dca08bd1571671d464075205aa4acc036`. SQLite1,572,864 bytes / SHA-256 `2da5273146163a4e653578b7c0490b476ea8aa2ecf2904835a1d825bc23253e4`; prior official SDK readback exact, integrity OK, metrics exact. v30 is not one of five comparable full cycles. No new run/checkpoint.

PG remains **NOT READY**. KaggleHub v0.4.2 lower-level resolver calls `AttachDatasourceUsingJwtRequest`, gets `mountSlug` + `versionNumber` and returns path/version; public `dataset_download()` discards version. Calling the resolver now would be a second attach (the comments Notebook blob `257bf7bc5ab9d96e3cf341a08ceff2927255a426` has no KaggleHub integration), not read-only observation, and is prohibited. Internal resolver return is not a signed/controller-owned run receipt; installed runtime/actual result unknown. Its `mountSlug` path may not equal native fixed `/kaggle/input/{dataset_slug}` (UNKNOWN). Do not invoke it, fake the observation, repeat attach or weaken no-follow/path/hash/native checks. Upstream RKB `3094559c08d260266079f854112a73fc498547aa` still issues ticket only; native consumer requires paired run-bound pin + actual mount observation. Next acceptable path is an authenticated read-only observation of an existing mount or a supported receipt from the original attach, independently bound to run/nonce/incarnation/Notebook version and canonical path. Details in [Worklog §9.114](../../RKB_COMMENTS_WORKLOG.md), [current Handoff](RKB_COMMENTS_HANDOFF.md), [Restore Context](../../RESTORE_CONTEXT.md).

FIOO remains NOT GRADUATED: no ordinary workload evidence; host catalogue96/9 free-marked remains unverified. Local PG funnel16 planned /0 actual OpenCode calls /0 executions /0 passages; four Preview candidates remain pending/unavailable. v30 carried metrics and backlog (+14 communities/−6 profiles, net +8) unchanged. No Kaggle/Dataset/inference/PG/SQL/VK API actions, no ACL/credentials, no merge/deploy. Current-window VK requests/writes0. All UR-025 predicates and acceptance criteria remain unchanged; `goal_done=false`.

---

## Superseded operational status — 26 December 2026 (window a8773343; independent PG producer/consumer review; superseded by window ${job})

PR #1 remains OPEN/unmerged; this window made no source/test/Notebook change. Window-entry HEAD `ff4152e6b24653a05164297f0d339d0f29ec201b`; executable blobs remain module `853d20fd826cf2a970fe6ec32e77196cc279052f`, Notebook `257bf7bc5ab9d96e3cf341a08ceff2927255a426`, monitor tests `ea5f354981271bee80f2b0e3d90bebc4cdb9ef88`, wiring tests `ffd240f66464bad847d8a40bec7c4dd97e55980c`. No new CI claim.

Latest data remains v30 / Dataset v6 READY, provider COMPLETE / inner monitor PARTIAL at `provider_free_limit`. Launcher receipt 68,683 bytes / SHA-256 `ecffca2b04301cc3d70e355258ac37f32f2449d7214f0d45be94a3940dec9936`; run receipt 18,604 bytes / SHA-256 `3b4135fe81ad7481859c67c414891b4dca08bd1571671d464075205aa4acc036`. SQLite 1,572,864 bytes / SHA-256 `2da5273146163a4e653578b7c0490b476ea8aa2ecf2904835a1d825bc23253e4`; official SDK readback exact, integrity OK, metrics exact. v30 is not one of five comparable full cycles.

**PG remains NOT READY.** Independent review at upstream RKB main `3094559c08d260266079f854112a73fc498547aa` confirms controller snapshot gives run_id + Notebook version, WSS ATTACH has no Dataset mount version, and dispatcher sends only signed `download_ticket`; consumer/native verifier require independently attested `dataset_base` + `dataset_observation` bound to Dataset ref/version, Notebook version and run_id. Existing contract test explicitly asserts current prepare dispatch omits the pair. Do not synthesize, self-report, reattach or weaken native verification. Local funnel16 planned /0 actual OpenCode calls /0 PG executions /0 passages; four candidates pending/unavailable, not `not_found`.

**FIOO remains NOT GRADUATED.** No new ordinary workload evidence this window; host catalogue96/9 free-marked remains runtime-unknown. No inference probes, paid calls, routing/budget changes. v30 carried monitor/crawler: registry209; wall19 pages/1,900 items/19 first-seen; post triage19 attempts/18 assessed/1 error, keep/maybe/exclude4/4/10; UR-0254/0; crawler20 samples/19 completed/1 blocked/90 posts; source triage19/19/0 and decisions2/10/7/1; effective backlog +8 (communities+14, profiles−6); physical OpenCode49=37 success/8 quota/2 timeout/2 invalid JSON. VK requests60 on v30, writes0.

No Kaggle/Dataset/inference/PG/SQL/restore/BGE/VK API actions, no credentials/ACL change, no PR merge/deploy. Peer v31 staging untouched. Acceptance predicates and UR-025 rules below are unchanged. `goal_done=false`.


---

## Superseded status — window c616227f


PR #1 remains OPEN/unmerged at window-entry HEAD `638991e357ab709b200842919413faa969850ae1`; executable anchor `dc0820e00b0dc2c72bccfdb8f1695782bd949f77`. Thirteen commits from that anchor modify only README, RESTORE_CONTEXT, Worklog, current Handoff and this status/criteria file. Current executable blobs remain module `853d20fd826cf2a970fe6ec32e77196cc279052f`, monitor tests `ea5f354981271bee80f0b2e3d90bebc4cdb9ef88`, Notebook `257bf7bc5ab9d96e3cf341a08ceff2927255a426`, wiring tests `ffd240f66464bad847d8a40bec7c4dd97e55980c`. Prior exact code CI #361 / job `160450982394` passed 144/144 on prior docs HEAD `789de2a1366f5f934f6813f0eae00e4855d332fa`; this docs-only update is not a new CI or live-run claim.

Fresh read-only OpenCode host inventory returns 96 records / nine free-marked for both `verified_only=false` and `true`; all nine remain runtime-unknown, `verifiedAt=null`, and records have no cost/modalities evidence. Response says `probesPerformed=false` and inference-verification receipt unavailable. Eight router suggestions omit the ninth candidate. No runtime, zero-cost, task/vision/tool or quality qualification follows from catalogue labels; no probes or routing change. FIOO remains NOT GRADUATED.

Latest real data remains v30 / state Dataset v6 READY, provider COMPLETE / inner PARTIAL at `provider_free_limit`; no new monitor run. SQLite remains 1,572,864 bytes / SHA-256 `2da5273146163a4e653578b7c0490b476ea8aa2ecf2904835a1d825bc23253e4`. Exact Preview↔SQLite claimed-row identity passes for v30, but four candidates remain pending/unavailable until local PG evidence. PG is NOT READY (16 planned / 0 actual local OpenCode calls / 0 PG executions / 0 passages). Peer v31 is staging only, no launch intent or provider receipt, untouched. VK writes0; no Kaggle/Dataset/inference/PG/VK API side effects. UR-025 and all acceptance criteria below are unchanged; `goal_done=false`. See [Worklog §9.109](../../RKB_COMMENTS_WORKLOG.md), [Restore Context §9.109](../../RESTORE_CONTEXT.md), and [current Handoff](RKB_COMMENTS_HANDOFF.md).

---

## Historical operational status (superseded by window 54ed8cde) — 26 December 2026 (window 5989510a)

PR #1 remains OPEN/unmerged. Entry docs HEAD 3e0d401b85fa39e43559fbefa1d949ccaee6aa76; code/test anchor dc0820e00b0dc2c72bccfdb8f1695782bd949f77; exact push CI #352 (51893663014) / job 160440709982: compileall PASS; 144/144 tests PASS in 0.730s. The code fix removes the two-line reinsertion of a primary excluded by a successful strict zero-cost/text-compatible catalogue; the new regression checks actual Notebook subprocess --model selection and zero calls for an empty pool. This is code/CI only, not runtime/FIOO graduation.

Latest real data remains v30 / state Dataset v6 READY, provider COMPLETE / inner monitor PARTIAL at monitor_wall_triage/provider_free_limit; v30 is not one of five comparable full cycles. Last trusted SQLite size/hash remains 1,572,864 bytes / 2da5273146163a4e653578b7c0490b476ea8aa2ecf2904835a1d825bc23253e4; no new hash or checkpoint was produced here.

v30 has guide registry209 (110 communities/99 profiles); wall19 pages/1,900 items/21 skipped/19 first-seen; triage19 attempted/18 assessed/1 error; keep/maybe/exclude4/4/10; UR-025 4 pass/0 reject. Crawler community7 attempts/7 complete/35 posts; profiles13/12/55 posts/1 blocked; source triage19/19/0 errors, include/review/exclude/blocked2/10/7/1. Effective pending backlog communities72→86 (+14), profiles374→368 (−6), combined +8. OpenCode49 physical (37 success/8 quota/2 timeout/2 invalid JSON). Local RKB 16 planned / 0 actual OpenCode calls / 0 PG executions / 0 passages. VK requests60 on v30; writes0.

Four Preview rows match audit and pass all six UR-025 predicates with unique owner_id+post_id, but all four remain pending/unavailable (local_rkb_reader_not_bound). Exact Preview↔SQLite claimed-row equality is UNKNOWN; 4:4 counts do not prove row-key equality. Candidate vk:-110229795:5489 remains a manual freshness/utility risk only; no age threshold or automatic rejection.

PG remains **NOT READY**. Independent review of current regional-knowledge-base/main@3094559c08d260266079f854112a73fc498547aa confirms no existing provider-observed mounted Dataset ref/version in the controller/WSS path: controller snapshot has source run ID + Notebook version, Stage0 is prelaunch latest-version/file readiness, WSS environment omits Dataset mount fields, dispatcher issues signed download_ticket only, while native consumer requires paired same-run dataset_base + dataset_observation. Existing contract test explicitly asserts this absence. Local funnel remains 16 planned / 0 actual / 0 executions / 0 passages; four candidates pending. Do not synthesize attestation or weaken native verification.

FIOO is **NOT GRADUATED**. The strict-pool source fix passed exact CI and was independently reviewed, but runtime/cost/task/quality receipts, fair traffic and raw-ledger reconciliation remain missing. Peer v31 staging and unrelated active RKB works remain untouched. No Kaggle, Dataset, inference, PG, SQL, VK API, merge, deploy, ACL or credential side effects this window; VK requests0/writes0. Goal active; goal_done=false. See [Worklog §9.106](RKB_COMMENTS_WORKLOG.md), [Restore Context §9.106](../../RESTORE_CONTEXT.md), and [current handoff](RKB_COMMENTS_HANDOFF.md).

---

## Historical operational status (superseded by window f8c6ddd2) — 26 December 2026 (window 7bb3e925; FIOO + PG controller-contract review)

PR #1 remains OPEN/unmerged at checkpoint entry HEAD `197d9e80ef30bdde96171c8418b834cf9ed14334`. Executable blobs are unchanged: module `325771531ec6f5e9f41788ce3adca4b0a50cc31a`, Notebook `4c69ab07bfb22883e31ec7257807f3d79a98e264`, monitor tests `a5a4d45e3e5ea7fae65f5fed9fc5d2fdad944242`, wiring tests `1020bc206975c73f2420905be0e3d6fe8f071f58`. Last accepted executable CI anchor remains `a3d8e0ddef6b981fad541b50e0be34990b088b99`, workflow `51864760873` / job `160347774925`, 142/142 tests on that exact anchor only. No tests or CI were run/claimed for this docs checkpoint.

Latest real monitor checkpoint remains v30 / Dataset v6 READY; provider COMPLETE, inner monitor PARTIAL at `monitor_wall_triage/provider_free_limit`. SQLite 1,572,864 bytes / SHA-256 `2da5273146163a4e653578b7c0490b476ea8aa2ecf2904835a1d825bc23253e4`, official SDK readback exact, Integrity OK and run-receipt↔runs.metrics_json exact. v30 remains not one of five comparable full cycles. Four Preview candidates remain pending/unavailable for the mandatory local PG stage. Local funnel 16 planned intents / 0 actual OpenCode local tool calls / 0 PG executions / 0 passages.

FIOO live host inventory: 96 models (94 active/2 beta), 9 marked free; all 96 runtime states are unknown and all nine free-marked entries have `verifiedAt=null`. The catalog explicitly warns that inference-verification receipt is unavailable. Host free labels/suggested selections are not proof of clean signed-out Kaggle runtime, zero-cost variants, tool/vision compatibility or quality. No synthetic inference/quota probe; FIOO remains NOT GRADUATED.

Independent source read at `regional-knowledge-base/main@3094559c08d260266079f854112a73fc498547aa` confirms the PG controller gap: dispatcher blob `80d929d88bab96e22359730eb8ceaf73675fe96a` supplies only a signed `download_ticket`; phase consumer blob `0dcaf302d0690f339aab585f4ffbaeba0647a81f` requires `dataset_base` + `dataset_observation` for the pinned native consumer path and rejects the ticket there. Dataset pin/native verifier remain strictly run- and mount-bound. PG stays NOT READY; no Notebook workaround or fabricated pin.

Peer-owned v31 staging remains NOT A RUN and stale; no handoff, push or edit. No code/tests/Notebook/model/prompt/routing/budget changes and no Kaggle, inference, PG/SQL, Dataset, VK or credential/ACL side effect occurred in this window. UR-025 and all acceptance criteria remain unchanged; VK requests/writes this window0; `goal_done=false`. Full durable evidence: root Worklog §9.101, RESTORE_CONTEXT §9.101 and current Handoff.

---

## Latest operational status — 26 December 2026 (window 58991a6e; monitor/crawler review and v31 source-pin reconciliation)

PR #1 remains OPEN/unmerged at exact HEAD `e0b26a5dbb5ff28e93636991686931f7374f8f6f`. Current executable blobs are module `325771531ec6f5e9f41788ce3adca4b0a50cc31a`, Notebook `4c69ab07bfb22883e31ec7257807f3d79a98e264`, monitor tests `a5a4d45e3e5ea7fae65f5fed9fc5d2fdad944242`, wiring tests `1020bc206975c73f2420905be0e3d6fe8f071f58`. Exact CI evidence remains anchor `a3d8e0ddef6b981fad541b50e0be34990b088b99`, workflow `51864760873` / job `160347774925`, 142/142 tests; no new CI or live-run claim.

Latest real checkpoint remains v30 / Dataset v6 READY; provider COMPLETE, inner monitor PARTIAL at `monitor_wall_triage/provider_free_limit`. SQLite 1,572,864 bytes / SHA-256 `2da5273146163a4e653578b7c0490b476ea8aa2ecf2904835a1d825bc23253e4`. v30 is not one of five comparable full cycles. Four Preview candidates remain pending/unavailable for the mandatory local PG stage.

Peer v31 staging is **not a run**: only staged Notebook and launcher exist, no launch intent/launcher receipt/status history. It is stale: builder pins PR HEAD `abc54b7...` and Notebook/module blobs `223149...`/`e773943...`; live PR HEAD is 69 commits ahead and exact current blobs are `4c69ab...`/`325771...`. Do not push this staging; obtain its owner's handoff and regenerate from the current code.

Independent monitor/crawler review supports the four additive new-vs-review sample-attempt counters if the pre-sample row state is captured before sampling and tests cover privacy-blocked and post-sample TriageUnavailable paths. No code change this window. Existing queue/cursor/UR-025 semantics remain unchanged.

PG remains NOT READY: 16 local intents planned / 0 actual OpenCode local tool calls / 0 PG executions / 0 passages. FIOO remains NOT GRADUATED. No Kaggle, Dataset, inference, PG, VK API/write, ACL, merge or deployment action; VK requests0/writes0. See Worklog §9.100 and current Handoff. Goal active; `goal_done=false`.

## Historical operational status (superseded by window 58991a6e) — 26 December 2026 (window `365c20d7-6d9e-4911-ad82-56b18c213554`; independent PG producer/consumer review)

PR #1 was OPEN/unmerged at entry HEAD `02a1991c2258ad9d5463c9cf01722b2a4a5c33e8`; this is documentation-only. Executable Notebook/module/test pins remain unchanged at `4c69ab07bfb22883e31ec7257807f3d79a98e264` / `325771531ec6f5e9f41788ce3adca4b0a50cc31a` / `a5a4d45e3e5ea7fae65f5fed9fc5d2fdad944242` / `1020bc206975c73f2420905be0e3d6fe8f071f58`; prior 142/142 CI applies only to accepted executable anchor `a3d8e0ddef6b981fad541b50e0be34990b088b99`.

Latest real monitor remains v30 / Dataset v6 READY, provider COMPLETE / inner PARTIAL at `monitor_wall_triage/provider_free_limit`; it is not a complete comparable run. Peer-owned v31 remains untouched staging only.

Independent upstream source/test review on `regional-knowledge-base/main@3094559c08d260266079f854112a73fc498547aa` confirms the dispatcher sends only a signed `download_ticket`; test `test_exact_dataset_prepare_uses_versioned_download_without_mount_attestation` explicitly asserts there is no `dataset_base` or `dataset_observation` in that dispatch frame. Existing native consumer verifies exact Dataset ref/version, Notebook version, run ID and mounted bytes, and its test rejects mismatch before PG. Current restore coordinator/target runtime bind to their own run identity. A Notebook-only patch cannot supply this missing owner-issued attestation. Conditional proposal to reuse the existing controller owner is pending peer review; no code or runtime change is implemented.

PG remains NOT READY: 16 intents planned / 0 actual local OpenCode tool calls / 0 PG executions / 0 passages. Four UR-025-valid Preview rows remain pending/unavailable, never `not_found`. FIOO remains NOT GRADUATED; no probes. No Kaggle, Dataset, inference, PG/SQL/restore/BGE, VK API/write, ACL/credential, merge or deployment side effect. VK requests0/writes0. UR-025 and every shortlist acceptance predicate remain unchanged; `goal_done=false`. See [Worklog §9.99](RKB_COMMENTS_WORKLOG.md), [current Handoff](RKB_COMMENTS_HANDOFF.md), and [Restore Context](../../RESTORE_CONTEXT.md).

## Historical operational status (superseded by window 58991a6e) — 26 December 2026 (window `3fc28806-7f73-4582-b3c1-08143ed84a8a`; FIOO host-catalogue reconciliation)

PR #1 was read OPEN/unmerged at entry HEAD `c6b7e3035db23925784fa84ce74b16b106e0bcc3`; this is documentation-only. Executable anchor `a3d8e0ddef6b981fad541b50e0e34990b088b99` and exact 142/142 CI evidence on that anchor are unchanged. Latest real monitor remains v30 / Dataset v6 READY, provider COMPLETE / inner PARTIAL at `monitor_wall_triage/provider_free_limit`; v31 remains peer-owned staging only.

Fresh DevCoveer general OpenCode catalogue: 96 records / nine marked `free=true`; all nine advertise reasoning/tool-call, but all have runtime unknown, `verifiedAt=null`, and no cost or modality fields. The provider-filtered list surface returned `catalog_unavailable`; the service remains active and the general list succeeded. A free label is not a zero-cost receipt. Exact Kaggle v30 inventory was HTTP403 and used its strict historical eight-model fallback; its raw ledger was 49 = 37 success / 8 quota / 2 timeout / 2 invalid JSON. Current source has an uncapped strict-priced dynamic text branch on successful Kaggle catalogue responses; do not widen fallback based on host metadata. Vision remains a static two-ID path and cannot be widened without image/variant pricing, modality and runtime/quality evidence. FIOO NOT GRADUATED.

PG NOT READY: local funnel remains 16 planned / 0 actual local OpenCode calls / 0 PG executions / 0 passages; four UR-025 candidates pending/unavailable. All UR-025 predicates and shortlist rules remain unchanged. No Kaggle, inference, PG, VK API/write, ACL, merge or deployment side effect; VK requests0/writes0; `goal_done=false`. See Worklog §9.98, Restore Context §9.98 and Free Model Inventory §24.

## Historical operational status (superseded by window 58991a6e) — 26 December 2026 (window 2e632866-3c52-4859-8851-4f67b45e583d; monitor/crawler telemetry review)

PR #1 OPEN/unmerged at entry HEAD `9c0798635c029c76aee7660fdc4069b93fdc0706`; documentation-only checkpoint. Executable Notebook/module/test pins remain unchanged at the accepted anchor; 142/142 CI evidence applies only to that exact anchor, not as a new CI or runtime claim.

Latest real monitor checkpoint remains Notebook v30 / outer `rkb-vk-comments-monitor-261225v30bfc620` / inner `rkb-vk-monitor-20261225T162847Z`; provider COMPLETE, inner PARTIAL at `monitor_wall_triage/provider_free_limit`. Existing state Dataset v6 `zigomaro/rkb-vk-comments-state-26122416448f1c3e@6`, SQLite 1,572,864 bytes / SHA-256 `2da5273146163a4e653578b7c0490b476ea8aa2ecf2904835a1d825bc23253e4`; prior verified receipt/SQLite/integrity/metrics equality remains the last accepted checkpoint. Observer operation `op_3112d6a273d5a9f0e7be40dd`, job `job_07df84b87ae16e8daea1d552`, terminal observer succeeded/provider COMPLETE. Inner partial is not a comparable full cycle.

v30 crawler evidence: 20 sample attempts / 19 completed / 1 blocked / 90 sample posts; communities 7 attempts / 7 completed / 35 posts, profiles 13 attempts / 12 completed / 1 blocked / 55 posts. Source triage 19 attempted / 19 assessed / 0 errors; include/review/exclude/blocked = 2/10/7/1. Effective pending backlog: communities 72→86 (+14), profiles 374→368 (−6), combined +8. Candidate queue pending 31 before; 4 enqueued/claimed; 37 after claim; 35 after run.

Review found existing tests for relation round-robin, cursor interruption safety, crawler-first ordering, source sample review and wall backlog resume. But current sample-attempt metrics split only by community/profile; they do not split pre-sample state `new` vs `review`. Four additive counters were proposed (community new/review, profile new/review) so future receipts can measure first-pass intake vs repeat review. This is proposal-only, not code. Keep crawler-first ordering, queues, budgets and UR-025 unchanged until actual evidence supports a change. Independent peer review is pending.

PG remains NOT READY: exact upstream `regional-knowledge-base/main@3094559c08d260266079f854112a73fc498547aa` is unchanged. Current recovery dispatch sends a signed download ticket, not a same-run mounted-Dataset observation + pin pair. KaggleHub resolver performs POST attach and is not a read-only peek; RKB restore authority is bound to its own current run. Comments Notebook still has `RKB_LOCAL_SEARCH=None`; local funnel remains 16 intents planned / 0 actual OpenCode local calls / 0 PG executions / 0 passages; four Preview candidates remain pending/unavailable, never `not_found`. FIOO remains NOT GRADUATED: host catalogue 96 / 9 free-marked is not runtime/cost/capability/quality proof; effective image/default-variant cost remains UNKNOWN; no inference probes were made.

The only later v31 artifacts are peer-owned staging `rkb-vk-comments-monitor-261225v31abc54b` plus build/preflight operations `op_af7dd6524072c7b4acace122` and `op_19682850b24f4ac2191e7e59`. Preflight `preflight_static_pass` explicitly reports `new_launch_intent_exists=false`; launch receipt/events/provider history and required run outputs are absent. Its embedded `kernels_push_calls=1` is not a provider push/run receipt. Do not touch staging or infer a v31 run. Recovery snapshot: `uncertain_operations=[]`; only unrelated active source-intake work `work_289507498520b954c57b9a67` remains untouched.

No code, Notebook, test, model, prompt, routing, budget or runtime changes were made. No Kaggle push/run, Dataset upload/publish/download/attach, OpenCode inference/quota probe, PG/SQL/restore/BGE, VK API request/write, credentials/ACL change, PR merge or deployment occurred in this window. VK requests=0; VK writes/comments/posts/replies=0. UR-025 and all acceptance criteria remain unchanged; `goal_done=false`. Full checkpoint: Worklog §9.97, Restore Context §9.97 and current Handoff.

## Prior operational status — 26 December 2026 (window dce67579-0d48-4666-a57d-31f2777a421d; superseded by 2e632866)

PR #1 remains OPEN/unmerged at entry HEAD `c578b68e54fe14ce25269e79bfb6b4f924ed75fe`; docs-only checkpoint, no executable source or test change. Latest real data remains v30 / Dataset v6 READY, provider COMPLETE / inner monitor PARTIAL at `monitor_wall_triage/provider_free_limit`. Exact SQLite remains 1,572,864 bytes / SHA-256 `2da5273146163a4e653578b7c0490b476ea8aa2ecf2904835a1d825bc23253e4`; no newer valid run/checkpoint. v31 is peer-owned staging only.

PG remains NOT READY. Existing native consumer correctly requires an independently attested DatasetBasePin + provider observation tied to exact Dataset version, saved Notebook version and run ID, then verifies mount path, file bytes, permissions and journal. Current recovery dispatcher sends only signed download_ticket; dataset_verify returns ticketed archive bytes and checkpoint-declared metadata, not a real mounted-Dataset observation. KaggleHub's lower-level resolver obtains mountSlug/version by POST attach; it is not a safe read-only peek after metadata auto-attach. RKB SourceRestoreCoordinator is bound to its own current authenticated run and writer, with no supported external comments consumer composition found. Comments Notebook binder is not called; `RKB_LOCAL_SEARCH=None`. Funnel: 16 intents planned / 0 actual local OpenCode calls / 0 PG executions / 0 passages; four UR-025 Preview candidates remain pending/unavailable, never not_found.

FIOO remains NOT GRADUATED: runtime and effective zero-cost image/default-variant evidence missing; v30 raw ledger predates task_type telemetry. No inference probes or paid calls. No Kaggle/PG/VK API/write/ACL/merge/deploy side effects; current-window VK requests0/writes0. UR-025 and acceptance criteria unchanged; `goal_done=false`. See Worklog §9.96 and current Handoff.

## Historical operational status (superseded by window 58991a6e) — 26 December 2026 (window 9366d89e; independent FIOO vision review)

PR #1 remains OPEN/unmerged at exact HEAD `a4d8df892cc5a16f7eabc5635968cc8316e32e0f`. Compare from accepted executable anchor `a3d8e0ddef6b981fad541b50e0be34990b088b99`: six documentation-only commits ahead, no executable-file changes. Notebook/module/test pins and the anchor's 142/142 CI evidence are unchanged; no new CI/live-run claim.

Latest real run remains v30 / state Dataset v6 READY; provider COMPLETE / inner monitor PARTIAL at `monitor_wall_triage/provider_free_limit`. Exact SQLite remains 1,572,864 bytes / SHA-256 `2da5273146163a4e653578b7c0490b476ea8aa2ecf2904835a1d825bc23253e4`, integrity OK and metrics exact. v31 remains peer-owned build-only staging, no launch intent/receipt/run.

Independent review confirms a hard-coded two-model vision pool and no image quota failover. A separate uncapped vision pool is a sound direction, but current proposal is not implementation-ready: official OpenCode pricing schema documents text input/output/cache prices and multipliers, and image input via MIME modalities; it does not document `cost.image.input.price`. Missing image billing evidence is UNKNOWN, not zero. Effective image meter and default-variant semantics must be established; only proven zero-cost/runtime/capability/quality models may enter the vision pool. The current two fallback IDs are not so proven; when inventory/pricing is unavailable, retain `visual_pending` without attempting unqualified models. Preserve the two-post visual batch slice and UR-025.

PG remains NOT READY: 16 planned / 0 actual local OpenCode calls / 0 PG executions / 0 passages; four Preview candidates pending/unavailable, not not_found. No Kaggle/Dataset/inference/PG/VK API/write/ACL/merge/deploy side effects; VK requests0/writes0. Goal active/incomplete; `goal_done=false`. See Worklog §9.95, current Handoff and Restore Context §9.95.

## Historical operational status (superseded by window 58991a6e) — 26 December 2026 (window 64489f44; FIOO vision-pool review)

PR #1 remains OPEN/unmerged at entry HEAD 38853712b0b7eae78058cb621cabba38c312d404. Executable anchor a3d8e0ddef6b981fad541b50e0be34990b088b99 remains unchanged; its exact Actions run 51864760873 / job 160347774925 passed compileall and 142/142 unit tests. This window changed only status/evidence documentation; no new CI or live-run claim.

Latest real run remains v30 / state Dataset v6 READY; provider COMPLETE / inner monitor PARTIAL at monitor_wall_triage/provider_free_limit. No newer monitor/crawler receipt or metrics. Peer-owned v31 is staging only and untouched.

PG remains NOT READY: 16 local query intents planned / 0 actual local OpenCode tool calls / 0 PG executions / 0 passages; four UR-025 candidates remain pending/unavailable, not not_found. The run-bound mounted-Dataset producer/consumer gap is unchanged.

FIOO remains NOT GRADUATED. Fresh host catalogue: 96 OpenCode models / 9 free-marked; all nine verifiedAt=null, runtime unknown, lastObservedAt=null, and no inference-verification receipt. The host response has no pricing or modality evidence. Text discovery is unbounded on successful in-Notebook catalogue refresh; v30's catalogue fetch returned HTTP403 and used the eight-entry fallback. Vision remains statically capped to two explicit model IDs, with no image-cost/task pool or quota failover. Current raw v30 ledger 49 attempts = 37 success / 8 quota / 2 timeout / 2 invalid JSON is pre-task_type-fix and does not prove post-fix per-task usage.

A minimal vision proposal (unbounded zero-image-cost/modality-qualified pool, fair rotation and per-run quota failover) is posted for independent review in the canonical Slack thread at 1798245844.383889. The two-post-per-run visual batch slice is retained because visual_pending is resumable across SQLite reopen and the regression test passed. No code/model/prompt/budget change or inference probe was made.

No Kaggle/Dataset/inference/PG/SQL/restore/BGE/VK API/write/ACL/credential/merge/deploy action; current-window VK requests=0/writes=0. UR-025 and all acceptance criteria unchanged; goal_done=false. See Worklog §9.94 and current Handoff.

## Historical operational status (superseded by window 58991a6e) — 26 December 2026 (window 96b2950c; KaggleHub provider observation + FIOO pool review)

PR #1 remains OPEN/unmerged; this is a guarded docs-only checkpoint from entry HEAD `7eef285fbe1cbf4f6cccff44626e3180f6cbf00e`. The accepted executable anchor remains `a3d8e0ddef6b981fad541b50e0be34990b088b99` with its earlier compileall + 142/142 tests; this window did not change code, Notebook or tests and claims no new CI.

Latest real run remains v30 / state Dataset v6 READY, provider COMPLETE / inner monitor PARTIAL at `monitor_wall_triage/provider_free_limit`; peer-owned v31 directory has source staging only and no launch intent/receipt/events/status history. No new monitor/crawler cycle or metrics change.

PG remains NOT READY. The current dispatcher sends only a signed download_ticket; the native consumer already supports controller-issued `dataset_base` + actual `dataset_observation` on prepare, but the producer does not supply them. Official KaggleHub v0.4.2 source proves that public `dataset_download()` discards the resolver's version; a lower-level resolver returns path/version and provider mountSlug/versionNumber, but installed runtime version, actual response and exact mount-path identity are unknown. Require a non-null matching provider version, exact `/kaggle/input/<dataset_slug>` path, no symlink, same run + saved Notebook binding, then reuse the existing native verification. Funnel remains 16 planned / 0 local model calls / 0 PG calls / 0 passages; four Preview candidates remain pending/unavailable, never not_found.

FIOO remains NOT GRADUATED. The current Notebook's text pool is dynamic and uncapped on successful catalogue refresh (explicit zero text input/output and listed variant costs, text modalities); the static primary+seven pool is only fallback when catalogue is unavailable. The latest v30 catalogue returned 403, so no successful refresh is runtime-proven. Vision is a separate static two-ID pool (`[:2]`) with pinned calls and no fair failover. Catalogue rows (96 / 9 free-marked) do not prove runtime/task capability or quality; v30 raw49 calls predate explicit task_type attribution. A post-fix ordinary run and real PG tool integration remain outstanding.

No Kaggle/provider attach, Dataset mutation, inference, PG/SQL/restore/BGE, VK API/write, ACL/credential, merge or deploy side effects; VK requests0/writes0. Shared dirty workspace and peer v31 staging untouched. UR-025 and all acceptance predicates unchanged; `goal_done=false`. See Worklog §9.93 and current Handoff.

## Historical operational status (superseded by window 58991a6e) — 26 December 2026 (window f96aefb1; PG producer/consumer and provider-mount review)

PR #1 remains OPEN/unmerged; exact entry head was b4059c2b305819a1548345df2936a793d4fbff5c. Accepted executable anchor is a3d8e0ddef6b981fad541b50e0be34990b088b99 (workflow 51864760873 / job 160347774925, compileall and 142/142 tests on that exact executable head); this window did not change code, Notebook or tests and claims no CI for its docs checkpoint.

Latest data remains v30 / state Dataset v6 READY, provider COMPLETE / inner monitor PARTIAL at provider_free_limit; it is not a comparable complete run. The prior monitor/crawler metrics, intake/capacity decomposition and no-tuning decision remain unchanged. No new monitor/crawler cycle occurred.

PG NOT READY: at upstream main@3094559c08d260266079f854112a73fc498547aa, prepare dispatch supplies only signed download_ticket; target DatasetCheckpoint already reaches the worker, which has an existing fail-closed dataset_base + dataset_observation → prepare_dataset_base branch, but no producer supplies actual run-bound provider Dataset ref/version/mount evidence. _dataset_verify returns checkpoint-declared identity after private ticket download, not actual mount observation. Exact regression test asserts the pair is omitted. Official KaggleHub main source may expose versionNumber/mountSlug for version-qualified attach, but installed runtime version and mountSlug→native verifier path equality are UNKNOWN. A bounded proposal is posted for independent peer review; no implementation or restore. Funnel16 planned / 0 actual local calls / 0 PG executions / 0 passages; four UR-025 candidates remain pending/unavailable.

FIOO NOT GRADUATED: host catalogue returned 96 models / nine free-marked, but verifiedAt=null and provider telemetry lastObservedAt=null / probesPerformed=false; zero-cost runtime and task capabilities are not proven. V30 raw49 attempts predate task_type telemetry; post-fix ordinary receipt still required. No model probes or paid inference.

No Kaggle, Dataset, inference, PG/SQL, VK API/write, ACL/credential, merge or deploy side effects; VK requests0/writes0. Shared dirty workspace and peer v31 staging remain untouched. UR-025 and all acceptance predicates unchanged; goal_done=false. See Worklog §9.92 and current Handoff.

# Durable goal: stable monitoring, crawler and post shortlist

Updated: 26 December 2026
Goal ID: rkb-comments
Owner scope: prepare a reliable, continuously growing shortlist of suitable VK posts and bring the local RKB PostgreSQL→OpenCode evidence path in the same Kaggle Notebook to reproducible operational readiness. ChatGPT handles comment writing and publishing later; VK publication remains outside this goal.

**Canonical live handoff (read and update continuously):** [RKB_COMMENTS_HANDOFF.md](RKB_COMMENTS_HANDOFF.md). **Append-only decision memory:** [root RKB_COMMENTS_WORKLOG.md](../../RKB_COMMENTS_WORKLOG.md). **Detailed evidence history:** [RESTORE_CONTEXT.md](../../RESTORE_CONTEXT.md). The Task Launcher goal_ref points directly to RKB_COMMENTS_HANDOFF.md.

## Previous operational status — 26 December 2026 (window adbce011; superseded by ffbd3eb2 and f96aefb1)

PR #1 remains OPEN/unmerged. The accepted code/test anchor remains `a3d8e0ddef6b981fad541b50e0be34990b088b99`; workflow `51864760873` / job `160347774925` passed compileall and 142/142 tests on that exact code HEAD. The telemetry implementation records `task_type` at all six raw-attempt terminal branches and `variant=null`; however, **the historical v30 receipt predates that change and all 49 raw rows lack task_type**. Its rollup has 49 attempts across 20 groups: 37 success / 8 quota / 2 timeout / 2 invalid JSON, task groups source25/post22/vision2. A post-fix real run is required; no runtime claim is made from the old rollup.

Latest real data remains v30 / state Dataset v6 READY, provider COMPLETE / inner monitor PARTIAL at `provider_free_limit`; SQLite is 1,572,864 bytes / SHA-256 `2da5273146163a4e653578b7c0490b476ea8aa2ecf2904835a1d825bc23253e4`. No new run occurred in this window. PG remains NOT READY: 16 intents planned / 0 actual local OpenCode calls / 0 PG executions / 0 passages; four UR-025 candidates remain pending/unavailable.

PG source review on upstream `regional-knowledge-base/main@3094559c08d260266079f854112a73fc498547aa` confirms the current prepare dispatcher supplies only a signed `download_ticket`; `_dataset_verify()` returns checkpoint-declared ref/version, not a provider-originated mounted Dataset observation. The native consumer requires independent Dataset ref/version, Notebook version and run ID, then exact mounted-byte checks before native PG restore. A no-new-infrastructure proposal to reuse the existing `dataset_verify` maintenance job/result for version-qualified KaggleHub attach is posted in the canonical Slack thread (`1798242282.596119`), but remains unreviewed/unimplemented. Major UNKNOWN: actual installed KaggleHub version and whether provider `mountSlug` equals the verifier's fixed `/kaggle/input/<dataset_slug>` path. Keep PG NOT READY; do not fabricate attestation.

FIOO remains NOT GRADUATED. v30 in-Notebook inventory returned HTTP403 and the seven fallback candidates lack runtime verification and output/variant price evidence; host-catalogue free flags are not runtime/cost proof. No inference/quota probes or paid calls were made. A real post-fix receipt and ordinary workload evidence across model candidates remain required.

No Kaggle/Dataset/inference/PG/SQL/VK/ACL/merge/deployment side effect in this window; VK writes=0. Shared dirty DevCoveer workspace and peer-owned v31 staging were left untouched. UR-025 and every acceptance criterion below remain unchanged; `goal_done=false`. See Worklog §9.90, current handoff and Restore Context §9.90.

## Historical operational status (superseded by window 58991a6e) — 26 December 2026 (window ffbd3eb2; monitor/crawler, PG and FIOO review)

PR #1 remains OPEN/unmerged; executable code/test/Notebook pins are unchanged since a3d8e0ddef6b981fad541b50e0be34990b088b99 (workflow 51864760873 / job 160347774925, compileall and 142/142 tests). Independent exact-source review found no new monitor/crawler cursor/retry/fairness defect. Latest data remains v30 / Dataset v6 READY, provider COMPLETE / inner monitor PARTIAL at provider_free_limit. Monitor: registry209; rosters communities122→123, profiles98→99; 19 wall pages/1,900 items/19 first-seen; 19 triage attempts/18 assessed/1 incomplete; gate4/0; Preview4. Crawler: communities112→130 (+18), profiles436→436; 20 attempts/19 completed/1 blocked/90 posts; source triage19/19, 0 errors; community effective pending72→86 (+14), profile374→368 (−6), net+8. The community rise reconciles to 18 discoveries and seven sample assessments, leaving 11 new + 3 review; this is visible intake/capacity pressure, not queue loss. Keep crawler-first and do not tune a single partial run.

PG NOT READY: reuse current dataset_verify path only after actual same-run provider Dataset ref/version/mount path is bound to run_id/notebook_version and proven identical to native verifier input. Funnel16 planned/0 actual local calls/0 PG calls/0 passages; four Preview candidates pending/unavailable. FIOO NOT GRADUATED: v30 raw49 rows predate task_type telemetry; post-fix code/tests pass, but post-fix live receipt plus runtime/cost/capability evidence remain required. No Kaggle/inference/PG/VK/ACL/credential/merge/deploy side effects; VK requests0/writes0. Shared dirty workspace and peer v31 staging untouched. UR-025 acceptance unchanged; goal_done=false. See Worklog §9.91, current Handoff and Restore Context §9.91.


## Historical operational status — window d5d2cce3 (superseded by current status above)

PR #1 remains OPEN/unmerged at exact HEAD `a3d8e0ddef6b981fad541b50e0be34990b088b99`. The FIOO raw-attempt telemetry patch records explicit per-call task_type and `variant=null` at all six attempt outcomes, groups by model×variant×task×status, and uses the same explicit task dimension for request counters. Exact source/Notebook/test blobs: module `325771531ec6f5e9f41788ce3adca4b0a50cc31a`, Notebook `4c69ab07bfb22883e31ec7257807f3d79a98e264`, wiring tests `1020bc206975c73f2420905be0e3d6fe8f071f58`; Notebook SOURCE_COMMIT `3aae0a0afa5bdf6b84bf93676e442d354ddd6069`. GitHub Actions run `51864760873` / job `160347774925` passed on this exact HEAD: compileall SUCCESS, 142/142 unit tests SUCCESS. Earlier failed CI attempts were corrected and are documented in Worklog §9.89 / Restore Context §9.89.

This was a code/test/docs-quality iteration only; **no monitor/crawler run**. Latest real data remains v30 / Dataset v6 READY, provider COMPLETE / inner PARTIAL at `provider_free_limit`; SQLite 1,572,864 bytes / SHA-256 `2da5273146163a4e653578b7c0490b476ea8aa2ecf2904835a1d825bc23253e4`. Its previously verified UR-029 metrics are unchanged; this window made VK requests=0 and VK writes=0.

The v30 raw ledger had 49 physical calls = 49 grouped attempts (37 success/8 quota/2 timeout/2 invalid JSON), tasks source25/post22/vision2. The raw attribution gap is now fixed: per-call task_type is explicit, variant is null because CLI has no variant argument, and missing provider token/cost/latency fields remain UNKNOWN. No cost or capability is inferred. FIOO is still NOT GRADUATED; catalogue has 96 entries / 9 free-marked, none runtime-verified and no price evidence.

PG remains NOT READY: upstream `regional-knowledge-base/main@3094559c08d260266079f854112a73fc498547aa` still lacks an authoritative run-bound mounted Dataset observation required by the native consumer. Funnel is 16 planned / 0 actual local OpenCode calls / 0 PG executions / 0 passages; four candidates pending/unavailable, not not_found. No PG/SQL/restore or inference occurred.

UR-025 and every acceptance criterion below remain unchanged; goal_done=false. See [Worklog §9.89](../../RKB_COMMENTS_WORKLOG.md), [current handoff](RKB_COMMENTS_HANDOFF.md) and [Restore Context §9.89](../../RESTORE_CONTEXT.md).

## Historical operational status (superseded by window 58991a6e) — 25 December 2026, 23:54 EET

The latest monitor checkpoint remains v30 / state Dataset v6 READY. The provider completed, but the inner monitor stopped PARTIAL at `monitor_wall_triage/provider_free_limit`; v30 is not a full comparable cycle. Exact SQLite readback is 1,572,864 bytes / SHA-256 `2da5273146163a4e653578b7c0490b476ea8aa2ecf2904835a1d825bc23253e4`; the official Kaggle SDK readback, SQLite integrity and receipt metrics match are verified. Four UR-025-valid Preview rows remain pending/unavailable for the mandatory local PG stage.

The current upstream WSS dispatcher still sends only a signed exact-version `download_ticket` and no independent run-bound mounted Dataset observation/pin required by the native consumer. Local model-originated OpenCode calls, PG executions and passages remain 0. Keep PG NOT READY; do not infer missing evidence as `not_found`.

The host OpenCode catalogue now shows 96 models / nine `free=true`, but all 96 runtime states are unknown, all nine free candidates have `verifiedAt=null`, and the provider has no `lastObservedAt` or inference-verification receipt. Its eight router suggestions include `iceman-free`, while v30's fallback pool included `nemotron-3.5-super-vl-free` and omitted Iceman; the v30 in-Notebook models request returned HTTP403. This is a catalogue/pool divergence, not Kaggle runtime, all-zero cost, task-capability or quality proof. FIOO remains NOT GRADUATED.

This is an operational status update only; acceptance criteria below remain unchanged. See [Worklog §9.83](../../RKB_COMMENTS_WORKLOG.md), [current handoff](RKB_COMMENTS_HANDOFF.md) and [Restore Context §9.83](../../RESTORE_CONTEXT.md).

## Historical operational status (superseded by window 58991a6e) — 25 December 2026, 20:31 EET

Latest exact persisted input is state Dataset v6 READY. v30 provider completed but inner monitor stopped PARTIAL at `monitor_wall_triage/provider_free_limit`; its exact SQLite is 1,572,864 bytes / SHA-256 `2da5273146163a4e653578b7c0490b476ea8aa2ecf2904835a1d825bc23253e4`. The detailed run metrics remain in `RKB_COMMENTS_WORKLOG.md` §9.64.

Mandatory local PG evidence remains incomplete: 16 query intents planned, 0 actual local OpenCode tool calls, 0 PG executions, 0 passages. Four UR-025-valid Preview candidates remain unavailable/pending. Source review confirms that Stage0 metadata preflight alone does not provide the independent consumer-run pin/observation required by the existing WSS restore owner. The `TargetRuntime` reader pool must be reused under a real controller-issued binding. No criteria below are weakened; the goal remains incomplete.

This status note updates operational state only; it does not change UR-025 or any acceptance criterion.
### Current FIOO implementation progress — 25 December 2026 20:31 EET

PR #1 remains OPEN/unmerged at exact HEAD `81027d35f3693e6f62adadfed86e25c0ab3e752b`; two commits (`03a8c9e6932e3faf8c52feaf9ef43f2539d7e079`, `81027d35f3693e6f62adadfed86e25c0ab3e752b`) remove the fixed catalogue allowlist ceiling and classify zero text/cache/variant cost plus text input/output modality. Notebook blob `8c9be40b9b2eddbacd61f7526da76fa1412b7cbc`, wiring-test blob `5431d1060e925165a7ad1968f1583d612c8288d3`. The classifier fixture admits 13 of 19 synthetic catalogue chat rows and excludes six paid/unknown/non-text/cache/variant cases. This is helper-level evidence only; full repository unittest/CI and live Kaggle runtime remain unverified. GitHub workflow `Unit tests` is active but no run or commit status was visible for this HEAD. No UR-025 or acceptance criterion changed; goal remains incomplete.

## Permanent PG→OpenCode accountability and rotating window selection — owner decision 25 December 2026

The local RKB PG→OpenCode path is explicitly **in scope** and is a permanent team accountability, not an optional side investigation and not a permanent assignment to one agent identity. The rotating steward owns the complete result: architecture and safe restore composition; implementation coordination; unit/contract/wiring/integration tests; real consumer-run attestation and native restore; PostgreSQL/schema/extensions/migrations and read-only access; actual OpenCode tool discovery/calls and executed SQL/passages; v18 gold set; performance/resource/recovery tests; repeatable operation and proven READY. After READY, this same workstream owns recurring health and regression checks. Delegating coding never delegates away end-to-end accountability.

Every scheduled window first completes the canonical Slack read, then evaluates both general-driver liveness and PG-role liveness separately. Record the PG workstream in the existing Slack thread using `[PG-ROLE CLAIM]`, evidence-bearing `[PG-ROLE HEARTBEAT]`, `[PG-ROLE HANDOFF]`, `[PG-ROLE TAKEOVER]` and `[PG-ROLE REVIEW]`; copy durable decisions/evidence to this goal's current Handoff and root Worklog. A PG heartbeat includes concrete evidence/progress (or exact blocker and next discriminating test), current action and next step. Generic project heartbeats or “working” do not renew PG ownership.

If no PG steward is recorded, the last substantive PG heartbeat is older than five minutes, or a handoff has no successor, the next arriving window **must take the PG role immediately**, even when a different window remains the general driver. This role takeover does not imply a global coordination takeover. After posting a claim, re-read the thread: the earliest still-live claim owns the next PG write; a simultaneous later claimant shifts to independent review or another focus. Keep one writer per overlapping source area.

If the PG steward is live, an incoming window avoids duplicate writes and selects the least-recently covered open focus: monitor/crawler and backlog; UR-025/candidate quality/RKB evidence; OpenCode/runtime/source isolation/model pool/performance; independent tests/acceptance; or a distinct PG review. These are flexible work lenses, not agent silos. Every [START] records [FOCUS PICK] with one primary open focus, selected from the least-recently covered focuses across the last three window starts; a focus change is also recorded. The PG workstream must receive an evidence-backed advance or independent review at least once per **45 minutes**. With 12-minute window starts, if 36 minutes have elapsed and waiting for the next start would cross that deadline, prioritize PG in the current window. A blocked steward gets an independent review/next safe action rather than passive waiting. The post-READY health/regression check follows the same 45-minute SLA.

This rotation uses only the existing 12-minute pilot Launcher, canonical Slack thread, current Handoff and append-only Worklog. Do not create a role registry, assignment database, scheduler, lease, queue, bot, timer or coordination service.

## Temporary OpenCode Free Inference Utilization Owner — owner decision 25 December 2026

This additional temporary result-owner role runs alongside (not instead of) the permanent PG→OpenCode steward and rotating global driver. The role is accountable for maximizing **useful successful zero-cost OpenCode inference** in the existing Kaggle runtime across monitor wall posts, crawler/source analysis, eligible vision, and local RKB PG query/tool/result interpretation. It must deliver implementation, tests, live run evidence, throughput metrics and reproducible operation—not just a model list or design.

The current code baseline is a static primary + seven fallback IDs (eight-model pool). The inventory reader filters catalog entries to that existing allowlist, so new models cannot enter dispatch automatically. v29 measured 53 physical requests = 44 successes, 8 provider quota rejections and 1 invalid-JSON vision failure; all eight configured models were used and exhausted. This is the baseline, not a permanent quota. The current public catalog, older smoke receipts, runtime accessibility and task quality are distinct states.

Role requirements:
- Discover all candidate free models from current available catalog/runtime surfaces and classify each as catalogued, zero-cost confirmed, clean signed-out runtime verified, task-capability verified, quality-qualified, quota-limited, no-route/unavailable or unknown. A catalog entry or old smoke test alone is not current availability proof.
- Remove any hard-coded maximum of eight models. Build task-compatible pools across every runtime-verified zero-cost model; check text/structured output, vision and tool-calling support separately. Verify zero-cost pricing for input/output/variants wherever metadata is available. No paid models, new credentials, host auth, ACL changes or OPENCODE_API_KEY.
- Route ordinary inference fairly across all compatible verified free models; exhaust only a model that explicitly returns provider_free_limit for the current run, respect retry metadata and continue with other models. No blind retries or repeated failed probes. Use multi-model adjudication selectively, where ambiguity/contradiction justifies the extra inference; do not burn calls redundantly just to increase counters.
- Use this same pool for local OpenCode→PG query planning/tool invocation and evidence interpretation once the PG steward's safe local path is READY. Separate planned queries, actual tool calls, actual PG executions and returned passages. External ChatGPT MCP is not local PG inference.
- Preserve all unfinished work through durable checkpoint/cursor/resume when capacity is exhausted. No artificial total limit on models, posts or queries; per-run batch slices are acceptable only if they do not strand/drop backlog or leave compatible free inference idle while eligible work is pending.
- Preserve UR-025, social-fit, evidence and abstention quality. Runtime smoke availability does not qualify a model's triage quality; use the same calibration/gold-set and UR-027 audit before promoting it.

**Role anti-orphaning and rotation:** every rolling three 12-minute window starts (36 minutes) must include a FREE-INFERENCE ROLE CLAIM/TAKEOVER and substantive evidence-backed progress or independent FREE-INFERENCE ROLE REVIEW. If two starts in a row omit it, the third window MUST select Free Inference as its primary FOCUS PICK. No holder may keep the role beyond three consecutive starts without handing it to another available executor. No holder or >5-minute stale role heartbeat/handoff without successor requires immediate takeover, independently of global-driver and PG-steward liveness. Use the Slack tags and the detailed [role charter](OPENCODE_FREE_INFERENCE_ROLE.md); no role registry or extra coordination infrastructure.

The role closes only after the charter's model discovery, capability-aware unbounded pool, local PG workload integration, five comparable reconciled real runs and two clean post-tuning quality audits are verified. Accepted model routing then becomes normal system behaviour; the temporary role retires.

## Current owner correction and operational status — 25 December 2026 (superseding v30 state)

The owner's explicit correction supersedes the finite launch ceiling and stale dated run pointers. Launch/version IDs are provenance only; there is no lifetime launch cap. Maintain at most one active/unknown Kaggle run and reconcile exact receipts before every side effect.

- **Latest real run:** kernel `zigomaro/rkb-vk-comments-monitor` / ID 154177798, version 30; outer `rkb-vk-comments-monitor-261225v30bfc620`, inner `rkb-vk-monitor-20261225T162847Z`. Provider COMPLETE; inner partial at `monitor_wall_triage/provider_free_limit`; observer job `job_07df84b87ae16e8daea1d552` succeeded.
- **Latest persisted checkpoint:** SQLite 1,572,864 bytes / SHA-256 `2da5273146163a4e653578b7c0490b476ea8aa2ecf2904835a1d825bc23253e4`; five outputs and exact receipt verified; published as version **6 READY** of existing state Dataset `zigomaro/rkb-vk-comments-state-26122416448f1c3e`, SDK readback exact; `delete_old_versions=false`; job `job_9303a0420faf03213032478a`. v30 is partial, not a completed comparable cycle. Use v6 next, not v5.
- **Monitor:** 209 guide sources (110 communities/99 profiles); permanent roster communities122→123 (+1), profiles98→99 (+1); selected/scanned/blocked communities14/10/0 and profiles14/9/0; wall19 pages/1,900 items/21 skipped/19 new; prefilter19/0; post triage19/18/1; keep/maybe/exclude4/4/10; high-confidence4/0; shortlist4.
- **Crawler:** registry communities112→130 (+18), profiles436→436 (0); added18 communities/0 profiles; selected for monitoring1/1. Roots communities0/0/0, profiles1/1/0. Community samples7/7/0 blocked/35 posts; triage7/7/0 (1 include/3 review/3 exclude). Profile samples13/12/1 blocked/55 posts; triage12/12/0 (1 include/7 review/4 exclude/1 blocked). Combined20 attempts/19 complete/1 blocked/90 posts; 19 source triage assessments. Backlog community new69→80/review3→6 (effective72→86,+14), profile new343→333/review31→35 (effective374→368,−6); total+8. Current per-run discovery page limit1, unique source limit20, posts/source limit1. Candidate queue31 before, 4 enqueued/claimed, 37 after claim, 35 after; Preview4.
- **OpenCode:** 49 physical requests = 37 success/8 quota/2 timeout/2 invalid JSON; task split source25/post22/RKB0/vision2; logical post triage19/18/1, source19/19/0. Pool8 all used/exhausted; inventory HTTP403. Vision2 considered/reviewed, 0 complete/2 unavailable; cap2. Monitor/crawler/total logical budgets28/20/48. Keep these observed slices separate from backlog size.
- **Mandatory PG stage:** 16 planned intents / 0 actual local OpenCode calls / 0 PG searches / 0 passages. All four active Preview candidates satisfy UR-025 but are `unavailable/local_rkb_reader_not_bound`; they are not `not_found` or evidence-complete. ChatGPT MCP is supplementary only.
- **Safety:** VK requests60; comments/posts/replies/writes0. No ACL/credential changes, paid inference, PR merge/deploy or production PG writes.
- **Five-run acceptance:** v21/v22 remain two historical comparable ledger entries (2/5). v30 is partial and not counted. Five comparable accepted runs, two consecutive post-tuning clean audits and final-five per-type backlog non-growth remain unproven.
- **Next work:** exact-head visual retry-resumability patch + three-post/two-slot quota/unavailable regression; independent outbox failure/re-export test; controller-issued local PG attestation/restore/read-only consumer and actual OpenCode/PG calls; verified zero-cost FIOO pool. Only after tests and code readiness run from Dataset v6.
- Shared DevCoveer main workspace remains dirty with unrelated work; preserve it. PR #1 remains open/unmerged; `goal_done=false`.
## Active execution — Kaggle v28 (25 December 2026)

One full monitor+crawler run is currently active. Do not start another run or treat v28 as a checkpoint until its provider is terminal and all five required outputs plus SQLite byte/SHA and runs.metrics_json receipt equality are verified.

- Existing kernel zigomaro/rkb-vk-comments-monitor / ID 154177798; v28 outer run rkb-vk-comments-monitor-261225v28a91c6d.
- Launcher observer job job_56369bbb04b7cb327e771078; operation op_4d9baca23933f3b6ee744e9f. notebook_pushed at 2026-12-25T12:11:13.385233Z; provider polls progressed QUEUED → RUNNING, latest 12:19:54.838599Z, no failure_message, local job remains running.
- v27 remains the latest accepted checkpoint: 1,339,392-byte SQLite / SHA-256 0dcffe54842f86e8259abc45c4b65f34cd4c01997735fa16ada4c9745041111a, propagated and byte-readback-verified as existing state Dataset v3.
- Before dispatch, read-only SQLite audit established 43/43 active candidate_queue rows pass exactly the six UR-025 predicates; no duplicate owner_id+post_id. Social-fit separate counts: 20 appropriate, 1 sensitive, 22 legacy missing, 0 intrusive. Do not coerce the legacy-missing values or the sensitive case to appropriate.
- v28's static validator passed 23/23 against PR HEAD 9ff88fc804e34ee38e2f4acb0a92d956a98cb74c. Notebook blob remains 00a8ed076e7de27814335a70dd9d05b2a5b057e0, module blob b6807078bf7a7164a0415b0b95db5bb59ae1a4f5; state input is exact Dataset v3. Existing private inputs only; no new Dataset.
- A previous v28 local-preflight job failed before kernels_push and left no run intent or provider run. It is not the active execution. The one live run is the job/operation above.
- VK writes/comments/posts/replies=0. PR #1 remains open/unmerged. goal_done=false.

## 1. Result this goal must deliver

One existing private Kaggle Notebook, launched and controlled through the existing DevCoveer RKB workspace, must repeatedly:

1. read the complete active VK guide-source roster (communities and personal profiles);
2. rotate through monitored walls and discover new public communities/profiles from the allowed public connections;
3. sample and assess discovered sources before they can enter permanent monitoring;
4. read new wall posts, run the deterministic prefilter and OpenCode triage, retain only posts that pass UR-025, then run a mandatory RKB evidence-enrichment search for every saved candidate before treating the handoff as comment-ready;
5. preserve its source roster, discovery cursors, queues, candidate IDs and run history across Notebook versions and ChatGPT windows;
6. emit a complete, comparable run receipt on every run, so the two work streams and the shared OpenCode budget can be tuned from evidence.

The deliverable is an accurate, durable, deduplicated queue and an exact shortlist handoff. A successful Kaggle kernel launch without progress in the inner monitor, or without a complete receipt, is not success.

## 2. Scope boundary

### Included

- The permanent monitor roster and its read-only synchronization from all active Events Bot guide_source rows where platform='vk' and enabled=1.
- Community and personal-profile monitoring as separate populations.
- Public-connection discovery, per-type discovery backlog, source sampling, source decisions and inclusion in the permanent roster.
- Post retrieval, deterministic prefilter, OpenCode post triage, the UR-025 high-confidence gate and the existing candidate queue/outbox.
- The existing Kaggle Notebook, its existing DevCoveer launcher/control path, run/checkpoint continuity, metrics, receipt and audit.
- Calibration of the relative work allotted to monitored posts and crawler source analysis, based on several real run receipts.
- Social-fit as a shortlist suitability signal. Optional vision may help when eligible, but vision availability must never block text triage.

### Explicitly excluded from this goal

- Writing, editing or evaluating the final public comment.
- Full downstream comment drafting and bibliography preparation remain outside the monitor/crawler lane; bounded RKB evidence screening for every shortlisted candidate is included and mandatory.
- Publishing comments/posts, replies, VibePublish writer integration, publish-rate limits and production writer activation.
- Comment style-guide tuning and comment-text quality criteria.
- Building an independent/parallel PostgreSQL-BGE reader or bypassing the existing controller-issued restore/identity boundary remains excluded. The owner's later decision explicitly brings the supported local PG→OpenCode path in the same Kaggle Notebook into scope; see the PG accountability and evidence sections above.
- A new service, scheduler, broker, database, durable inbox, second queue or alternate launcher.

Do not expand this goal into end-to-end comment production. The downstream ChatGPT workflow receives the shortlist and decides what to write and publish. This Notebook only discovers, filters, selects and hands off posts.

### Граница источников

- Исходные посты и сведения о сообществах/профилях поступают через read-only VK API.
- Первичная triage-модель анализирует переданные ей данные; самостоятельный интернет-поиск не входит в цикл. OpenCode Web Search/Web Fetch остаются запрещены.
- Основной evidence path для shortlist-кандидатов — OpenCode tools непосредственно к run-attested локальному PostgreSQL РКБ в том же Kaggle Notebook; фиксируются tool invocation, фактическое исполнение, passages/source IDs, source title/year/locator/citation и связь с темой. Пока local PG не READY, кандидаты остаются pending/unavailable для локального evidence. Внешний ChatGPT MCP допустим только как отдельный вспомогательный источник и не засчитывается как local PG execution.
- Локальный RKB reader внутри Kaggle используется только при фактической доступности через существующий controller-issued read-only путь. Его unavailable не отменяет обязательный отдельный RKB MCP этап и не может считаться выполненной проверкой.
- Если RKB MCP сам недоступен, кандидат остаётся pending/unavailable; не выдавать его за fact-checked и не подменять generic Web Search. OpenCode Web Search должен быть отключён, Web Fetch запрещён. Промпт сам по себе не считается техническим ограничением.


## 3. Selection rules that must not be weakened

The shortlist gate remains the owner-defined UR-025 rule. A post enters the candidate queue only when all six conditions hold:

- decision = keep;
- history_relevance = strong;
- historical_anchor = strong;
- regional_relevance is explicit, implicit or comparison;
- commentability = high;
- media_unverified = false.

An OpenCode keep is not itself a shortlist entry. The receipt must distinguish the model decision from the high-confidence gate. The literal model exclude count is opencode_decision_excluded. The downstream opencode_excluded count can also include a model keep rejected by the high-confidence gate; do not conflate them.

An intrusive social-fit result cannot enter the shortlist. Do not loosen a criterion to improve a counter. A zero shortlist count is acceptable only when the full audit confirms that no post met the gate; it must never be manufactured into a positive count.

The deterministic prefilter remains recall-first. A post that failed inference is not marked as scanned/excluded. Keep the existing ID-level deduplication by owner_id + post_id and the existing storage rule: rejected post text is a temporary calibration audit artifact, not durable SQLite content.

The temporary Filter Quality Owner (FQO) is accountable for measured reduction of actual OpenCode requests without losing valuable historical/regional posts. Its offline backtest, stratified exclusion audit, selective ready-only RKB cross-check, metrics, release gates and rotation rules are defined in [FILTER_QUALITY_ROLE.md](FILTER_QUALITY_ROLE.md). No hard-reject rule may be promoted from a regex intuition or request-count reduction alone; UR-025 remains an independent unchanged gate.


## 3.1. Mandatory RKB evidence-enrichment after UR-025

OpenCode triage and UR-025 identify a potentially commentable post; they do not prove that the Regional Knowledge Base contains useful support. Every saved Preview/claimed candidate must therefore pass a separate, real RKB evidence-enrichment search in the same recurring ChatGPT window before the handoff is described as comment-ready.

- Use the existing authorized Kalinigrad_base.search RKB MCP tool, never a generic web search, to run every model-prepared rkb_queries for the exact candidate (normally one or two bounded queries). A second focused query may be added when the first is too broad or a named detail is unsupported.
- Record each query, real search status, returned passage ID, source title, authors where present, year, page/locator, bibliography/citation and a short factual note. Keep the distinction between direct same-subject support, contextual-only support, incidental lexical overlap, unrelated material and a failed/incomplete search.
- A useful candidate may yield either a sourced factual supplement or a source-grounded discussion question/contrast. Do not require a direct match when contextual material supports a meaningful discussion hook; equally, do not claim that generic fortress/region material proves a specific building detail.
- RKB findings never relax UR-025, invent facts or guarantee that a public comment should be written. insufficient_basis is a valid outcome; do not force a comment.
- The same Kaggle Notebook must perform the mandatory local RKB evidence stage through actual OpenCode tool invocations to the pinned, restored, read-only local PostgreSQL/pgvector corpus. Planned query intents alone do not count; preserve invocation IDs, actual PG execution evidence, passage/source IDs, bibliography/locator, excerpt, relation and limitations.
- If local restore/reader binding is unavailable or retrieval incomplete, keep the candidate pending/unavailable; do not mark `not_found` or the RKB stage complete. External ChatGPT MCP may be supplementary only; it never substitutes for or counts toward the local Kaggle PG/OpenCode stage.
- Report planned intents, actual local OpenCode calls, actual PG executions, successes/failures/retries, passages, direct/contextual/incidental/not-found outcomes and incomplete retrieval separately. Never mix external MCP calls into local metrics.

## 4. Required metrics in every Notebook run

Every receipt must contain all applicable metrics below. Counts must be numeric, including zero. Do not hide zeros, replace them with null, or report only percentages. Persistent totals and queue sizes must show before, after and delta. Per-run flow metrics must show the exact count for that run.

### A. Population and backlog snapshots

| What is measured | Required counters |
|---|---|
| Active guide registry loaded for this run | guide_registry_sources_configured, guide_registry_communities_configured, guide_registry_profiles_configured |
| Permanent monitor roster | monitored_communities_total, monitored_profiles_total, monitored_communities_total_after, monitored_profiles_total_after |
| Unique crawler registry | crawler_communities_total, crawler_profiles_total, crawler_communities_total_after, crawler_profiles_total_after |
| Crawler queue by entity type | `crawler_communities_pending_before/after`, `crawler_profiles_pending_before/after` (state=new); `crawler_communities_review_pending_before/after`, `crawler_profiles_review_pending_before/after` (state=review) |
| Candidate shortlist queue lifecycle | candidate_queue_pending_before, candidate_rows_enqueued, candidate_queue_claimed_in_run, candidate_queue_pending_after, candidate_queue_pending_after_claim, candidate_queue_claim_status and outbox candidate_count |

A source included in the permanent monitor can also remain in crawler history. These are separate populations; never subtract one from the other or combine them into one total. A crawler total means unique discovered owner IDs in the crawler registry, not the number of roots/pages read.

The legacy pending counters above retain their existing state=`new` meaning. The four `review_pending` counters separately expose sources eligible for reassessment; report them as numeric values before and after the cycle, by community/profile. For the final-five sustainability criterion, effective reassessable backlog is `new + review` per type; show both components and do not hide review rows.

### B. Permanent monitoring flow

Report communities and profiles separately:

- selected for this run: monitor_communities_selected, monitor_profiles_selected;
- successfully scanned: monitor_communities_scanned, monitor_profiles_scanned;
- blocked/unavailable: monitor_communities_blocked, monitor_profiles_blocked;
- wall retrieval: wall_pages, wall_items_fetched, wall_items_skipped and new_posts_seen;
- deterministic prefilter: prefilter_passed and prefilter_excluded;
- OpenCode post triage: opencode_attempted, opencode_assessed, opencode_triage_errors;
- exact model decisions: opencode_keep, opencode_maybe and opencode_decision_excluded;
- final shortlist gate: high_confidence_gate_passed, high_confidence_gate_rejected, shortlisted_posts_saved and candidate_rows_enqueued.

opencode_assessed is the number of successful model decisions, not the number of attempts. Wall posts fetched from monitored sources must remain separate from sample posts fetched during crawler source assessment.

### C. Crawler flow

Report communities and profiles separately:

- root discovery pages attempted, successfully scanned and blocked:
  crawler_community_root_pages_attempted/scanned/blocked and
  crawler_profile_root_pages_attempted/scanned/blocked;
- unique IDs newly discovered and queued for future analysis:
  new_sources_discovered, crawler_communities_added and crawler_profiles_added;
- sample attempts, completed samples and posts fetched:
  crawler_community_sample_attempts, crawler_profile_sample_attempts,
  crawler_community_samples_completed, crawler_profile_samples_completed,
  crawler_community_sample_posts_fetched and crawler_profile_sample_posts_fetched;
- OpenCode source decisions:
  crawler_community_triage_attempted/assessed/errors and
  crawler_profile_triage_attempted/assessed/errors;
- source decisions by type:
  crawler_community_sources_included/reviewed/excluded/blocked and
  crawler_profile_sources_included/reviewed/excluded/blocked;
- actual additions to permanent monitoring:
  crawler_communities_selected_for_monitoring and
  crawler_profiles_selected_for_monitoring.

A fetched sample is not an analyzed source. A source is counted as analyzed only after its OpenCode decision succeeds. An include is not counted as a permanent-monitoring addition until it is actually saved to the included roster.

If crawler_*_added does not exactly mean a new unique row entered the future-analysis queue, add an explicit queue-insert counter; do not label discovered IDs as queued when they were only observed or were duplicates.

### D. Shared OpenCode budget

Logical decisions and physical model requests are different measures and must never be merged:

- logical monitor decisions: opencode_attempted and opencode_assessed;
- logical crawler decisions: source_triage_attempted and source_triage_assessed;
- physical attempts: opencode_model_request_attempts, opencode_model_successful_requests, opencode_model_quota_rejections;
- physical attempts by task type: opencode_post_model_request_attempts, opencode_source_model_request_attempts and opencode_vision_model_request_attempts;
- the full opencode_model_usage ledger, with model_id, task/context, status and retry_after_ms.

The receipt must provide a grouped summary by model_id × variant × task type × status, reconciling to the raw physical request ledger. Dispatch ordinary text/source work across all task-compatible runtime-verified zero-cost models with no hard-coded pool-size ceiling; a provider_free_limit exhausts only that model for the current run. Record tool-call/vision capabilities separately; vision is not text-triage capacity. Catalogue presence, runtime availability and reasoning quality remain separate.

This grouped error summary is the one additional aggregation to verify/add if the existing receipt only exposes the raw model ledger and overall success/quota totals.

### E. Run and provider outcome

Every run must include:

- exact run_id, kernel version, Notebook blob/source revision and checkpoint identity;
- terminal Kaggle status and separate inner monitor status;
- complete/partial/failed, stop_reason and stop_stage;
- retry_after_ms and available retry metadata;
- blocked and error counts;
- vk_requests_count as an integer, vk_requests_made as a separate boolean, and vk_rate_limited as a separate boolean;
- links/paths to run-receipt.json, preview-outbox.json, triage-audit.json, SQLite checkpoint and exact launcher receipt.

Use posts_fetched_total only as an explicitly labeled aggregate of monitor wall items and crawler sample posts; keep its two components visible.

### F. Derived indicators for balancing

Calculate these from the raw counts; do not store a second competing source of truth:

- monitor source coverage = scanned / selected, by community/profile;
- monitor post funnel: new posts → prefilter pass → OpenCode assessed → high-confidence gate pass → shortlist saved;
- crawler sample completion = completed / attempts, by community/profile;
- crawler triage completion = assessed / attempts, by community/profile;
- crawler discovery yield = unique new IDs / successfully scanned discovery pages, by community/profile;
- source-queue delta = pending_after - pending_before, by community/profile;
- candidate queue delta and claim/outbox reconciliation;
- successful physical OpenCode requests per model and task type, plus quota/error share;
- monitor and crawler successful logical decisions per run and over a rolling five-run window.

All denominators must be shown. When a denominator is zero, show the ratio as unavailable/not applicable, not as zero performance.

### Zero-value rule

Not every counter must be positive in every individual run. Each zero must be interpretable: no eligible work, empty queue, no new IDs, source blocked, no eligible posts, stage not reached, model quota exhausted or another exact stop reason. When work was eligible and the provider was available, a zero in one stream is a starvation signal to investigate.

## 5. Initial budget and the tuning method

The current initial caps are an experiment, not a guaranteed OpenCode quota:

- up to 4 crawler discovery pages per run;
- up to 10 crawler source samples/decisions;
- up to 28 monitored wall-source slots, at most one new post per source;
- up to 60 VK API requests per run, with the current 2.0–4.5 second pacing;
- execution order: crawler discovery → crawler source sampling/triage → monitored wall triage.

The 4/10/28 values are temporary per-run batch settings, not the desired total throughput or permanent ceilings. The Free Inference Owner must measure whether they leave verified free capacity idle while eligible backlog exists, then increase/remove only the binding per-run limits when the VK request budget, quality and recovery evidence allow. A batch slice may limit one run only when cursors/queues preserve every remaining item for automatic continuation; no backlog may be silently dropped or stranded. Monitor and crawler share one dynamic free-model pool; no isolated quota reservation is assumed.

Historical observations are useful starting evidence, not a hard provider limit:

- v11: 35 successful text inferences (28 post + 7 source decisions);
- v12: 37 successful text inferences plus one optional vision request, without quota rejection;
- v13: 25 successful post inferences followed by quota rejection; crawler sampling was starved by the then monitor-first phase order;
- v14: the first crawler source request was quota-rejected after the preceding exhausted run; it is not a capacity measurement;
- v18: 35 physical requests, 34 successful and one provider_free_limit; 26 post assessments, 8 completed source samples/decisions and 6 shortlist candidates.

These runs show observed throughput around the mid-30s in some available windows, but also demonstrate that provider availability changes between runs and may be consumed outside this Notebook. Do not declare a fixed “free limit” from these observations.

Tuning procedure:

1. Start from the latest preserved SQLite checkpoint and the current tested Notebook/code revision. Do not replay old v18 as a new run.
2. Keep the crawler-first ordering unless a receipt demonstrates a different starvation problem.
3. For each run, compare the actual source-analysis backlog and its growth with successful source triage, separately for communities and profiles. If backlog grows faster than it is analyzed, reduce discovery intake or allocate more of the existing decision budget to source samples. If the monitor is starved, rebalance the same existing caps/order. Do not add a scheduler or a second queue.
4. Change only the smallest relevant existing parameter(s) per iteration. Compare receipts with the same code revision/checkpoint semantics and record each change.
5. Distribute ordinary OpenCode text/source decisions round-robin across the configured primary and all experimentally verified free text models. On one model's explicit provider_free_limit, record it, mark only that model exhausted for this run, and continue with the next verified model; do not retry the same model/context pair. Preserve partial results and leave unfinished work eligible for a later run.
6. Review the full calibration audit for every post decision (keep/maybe/exclude/prefilter reject) and every source sample. Every confirmed false positive/false negative must lead to a concrete correction and regression test. Never relax UR-025 merely to increase shortlist volume.

The purpose of budget tuning is not to maximize raw counts. It is to give both flows a dependable opportunity, grow useful monitored sources, analyze crawler backlog at a sustainable rate, and produce a non-empty shortlist when genuinely suitable posts exist.

## 6. Finite acceptance criteria

The goal is complete only when all criteria below are proven from real receipts and durable state, not inferred from code or CI.

1. **Metric contract:** every required metric above is present on every run (including zeros); community/profile and monitor/crawler splits are correct; before/after/delta counters reconcile; the model ledger and grouped summary reconcile; SQLite runs.metrics_json exactly matches the final receipt after the candidate claim phase.
2. **Registry and continuity:** all active canonical guide_source identities are loaded read-only; community/profile types and signed IDs are preserved; no duplicates; existing crawler cursors, discovery paths, scan marks and candidate keys survive successive runs/checkpoints.
3. **Shortlist integrity:** 100% of rows inserted into candidate_queue pass all six UR-025 conditions; no maybe/exclude/prefilter reject enters the queue; preview-outbox IDs exactly equal the rows claimed for that run; no lost or duplicate owner_id + post_id keys.
4. **Calibration audit:** every decision is present in the full per-run audit. Every confirmed classification error has a correction and regression test. The final two consecutive audited runs after the last tuning change have no unresolved confirmed false positives or false negatives.
5. **Balanced throughput:** collect five comparable real runs on the current accepted code path. In at least four of the five, both monitor post triage and crawler source triage must complete at least one logical decision when each had eligible work and OpenCode capacity was available. Communities and profiles must each receive real discovery/sample coverage during the five-run window when their respective queues are non-empty. A stream may not be silently skipped while its eligible queue is non-empty.
6. **Sustainable crawler intake:** over the final five-run window, effective reassessable crawler backlog (`state=new` + `state=review`) at the end must not exceed the starting backlog separately for communities and profiles. Receipts must show both states separately before/after and permit the sums to be checked. If discovery yield exceeds analysis capacity, tune the existing discovery/sample caps until the combined backlog is stable; do not hide review rows or auto-include unreviewed sources.
7. **Real progress:** the five-run window must show successful monitor decisions, successful crawler source decisions and unique discovery activity. A shortlist candidate or crawler include is counted only when the existing gate/audit supports it. If no candidate or include is justified, preserve the zero and the audit explaining why; do not weaken the gate to satisfy a quota.
8. **Operational handoff:** the existing runner launches one run at a time, reconciles active/unknown runs before another launch, downloads the exact artifacts, and leaves one exact current checkpoint plus a clear next action for the next ChatGPT window.
9. **Source isolation:** the OpenCode triage runtime does not expose Web Search and denies Web Fetch; primary data comes from VK API and historical evidence, when available, comes only from the locally mounted RKB database. A missing local RKB reader is recorded as `unavailable`, never replaced by internet search. The runtime config is covered by a regression test and confirmed in a real post-fix run.

A **comparable run** uses the accepted current code/Notebook revision and a known checkpoint lineage, has a terminal provider result and complete metric receipt, and has enough eligible inputs to evaluate both streams. A quota-limited partial run remains a useful measurement but does not count as a balanced-throughput run unless both streams actually completed work.

### Continuous commissioning — no launch ceiling

- There is no maximum count for Kaggle runs or pushes. Keep launching full, comparable monitor+crawler runs until every §6 acceptance criterion is satisfied. Do not create a separate launch-attempt counter or stop because a kernel version/launch ordinal reaches a number.
- The five-comparable-run and two-consecutive-clean-audit criteria are quality/stability evidence, not a maximum number of launches. Continue beyond five when backlog, audit, model-pool or other acceptance conditions remain unmet.
- A terminal failed/partial run is an observed outcome, not a depleted launch budget. Diagnose its exact stop stage/cause, retain the last byte/SHA-verified checkpoint, make the smallest justified correction, and launch the next real Notebook run. A no-change run is valid when no tuning change is justified.
- Keep one active/unknown Kaggle run maximum. Never duplicate a queued/running/uncertain operation; reconcile the same identity first. Continue honoring real provider retry metadata, per-model free limits, VK rate limits, exact checkpoint integrity and source/security boundaries.
- A ChatGPT window without a launch is valid only when a specific run is already active/unknown or an evidenced external/current retry/checkpoint/authorization condition prevents launching. Work directly on that condition and then resume the cycle; tests, documentation, status checks or audits do not substitute for the next real run.
## 7. Required continuity and execution-first work cycle

### Mandatory warm start — restore journal and shared memory first

**This is the first action of every new window. Restore the saved project context before reasoning about the task. Do not begin with tool discovery, project searches, Kaggle connector checks, workspace exploration, SDK introspection or a fresh investigation of how to launch the Notebook.** The project identity and execution route are already established below and in the current handoff.

Read in this exact order, before changing files or starting runtime work:

1. **Action / operation journal:** read the newest entries of `../../RKB_COMMENTS_WORKLOG.md` first. Continue backward only far enough to recover the last completed action, active/uncertain job, exact saved operation IDs and receipts, concrete findings, rejected routes, current blocker and next action. This is the record of what actually happened; do not substitute chat memory, an old Launcher status or a stale prompt.
2. **Live handoff / shared memory:** read the current execution-state and next-action sections of `docs/operations/RKB_COMMENTS_HANDOFF.md`. Reconcile them with the newest Worklog entry. If they conflict, prefer the newest exact evidence, append a correction and refresh the handoff before dependent work. This step restores the shared memory and continuation point.
3. **Goal and acceptance:** now read `docs/operations/SHORTLIST_GOAL.md` sections 1–7. Establish scope, exclusions, acceptance criteria and the continuous tune → test → run → debug cycle. There is no maximum launch count. The goal is the VK shortlist through monitor and crawler; it is not to write comments or publish.
4. **Evidence ledger:** open only the exact `RESTORE_CONTEXT.md` sections and saved operation receipts linked from the Worklog/Handoff. Reuse exact operation IDs. Do not reconstruct history, repeat completed analysis or search broadly when a precise evidence pointer is already saved.
5. **Project/runtime instructions:** read `AGENTS.md`, the runbook or Kaggle warm-debugging skill only if the relevant source changed, has not yet been read, or the next concrete operation requires it. Reuse prior read/version evidence while unchanged.
6. **One targeted live reconciliation:** only after restoring the journal, handoff and goal, perform the narrow live read needed for the next action. Never rediscover the established launcher, generic Kaggle SDK/API methods, kernel identity or credentials. Do not perform SDK introspection or study how to launch a Notebook when the saved route and exact next operation are already documented.

**Fixed execution route:** the existing RKB launcher in DevCoveer workspace `regional-knowledge-base`, using its official Kaggle Python SDK/CLI path and the existing private kernel `zigomaro/rkb-vk-comments-monitor`. This is a settled project fact, not a research task. A new window must follow the exact next action recorded in Worklog/Handoff; it must not spend its run discovering or re-proving this route.

If a window has time for only one preparation step, read the newest Worklog and current Handoff first. Preserve their active operation IDs and checkpoint boundary. Save each new material fact in the Worklog immediately, then refresh the handoff if state or next action changes.

### Known project identity and standard execution route — do not rediscover

- **Goal / lane:** `rkb-comments` / `comments`.
- **Code repository:** `onedayonemasterpiece/rkb-comment`; current work stays on PR #1 branch `chatgpt/restore-kaggle-control-plane-20261222`. Never merge or deploy as part of this goal.
- **Execution workspace:** DevCoveer project `regional-knowledge-base`, physical workspace `/home/dev/projects/regional-knowledge-base`. It is the established RKB runtime/launcher workspace, even though it is not a local clone of the `rkb-comment` code repository.
- **Kaggle route:** the existing RKB launcher in that DevCoveer workspace, using its official Kaggle Python SDK/CLI path. **Do not use the ChatGPT Kaggle connector, invent another launcher, or spend a window searching for a generic Kaggle route.**
- **Stable private monitor kernel:** owner `zigomaro`, slug `rkb-vk-comments-monitor`, kernel ID `154177798`. Run versions belong to this same slug; do not create a new slug per iteration.
- **Runtime instructions:** workspace `AGENTS.md`; `.agents/skills/kaggle-warm-debugging/SKILL.md`; applicable references `rkb-profile.md`, `lifecycle.md`, `evidence.md`. These locations and their purpose are known. The project AGENTS directs agents to its canonical RKB handoff §0; follow that instead of searching from scratch.
- **Previously saved authoritative operations:** operation sequence `77385` / `op_b535dc8dacc6cdfdeabc5652` is the recorded read-only v18 kernel identity/status receipt; `op_b880db7c69871b0a86507dba` is the recorded successful independent SQLite readback. Their exact findings and limitations are in the latest Worklog and `RESTORE_CONTEXT.md` §§9.32–9.33.
- **Historical ChatGPT-connector limitation (not an RKB runtime blocker):** one direct ChatGPT Kaggle connector call to `list_notebook_session_output(owner=zigomaro, kernel=rkb-vk-comments-monitor, version=v18)` returned `Permission 'kernels.get' was denied`. This is a separate connector/credential boundary. Do not repeat the denied ChatGPT connector call or request owner permission restoration; use the established RKB DevCoveer official Kaggle SDK/CLI route in `regional-knowledge-base`, which has been used successfully for checkpoint readback and kernel v20 push.
- **Verified monitor checkpoint Dataset:** `zigomaro/rkb-vk-comments-state-26122411272456c2` (private Dataset) contains `vk-monitor.sqlite3`; it was actually downloaded read-only through the existing RKB official SDK, measured 872,448 bytes and SHA-256 `47fefc0b55bc22afc6b2a7ca9643e7ba783c96d0ffbabca771a74babe6e42364`. SQLite has exactly one `complete` row for inner run `rkb-vk-monitor-20261223T233538Z`, and `runs.metrics_json` exactly matches that run receipt; the required source/post/queue/run/scan-mark tables exist. The paired v18 Preview has 6 candidates. This is the monitor-state Dataset, not the separate PG corpus; reuse its exact bytes and never substitute the partial v19 SQLite or reconstruct an empty DB. v20 historical run uses this same Dataset as input.

### Shared-workspace and dirty-checkout rule

A dirty Git worktree is **not** by itself evidence that the workspace is unrelated, contaminated, unsafe, or unusable. `regional-knowledge-base` is the known RKB execution workspace; ongoing RKB windows and other streaming RKB work may leave legitimate in-progress changes there.

- Do not reject the standard workspace, search for a different launcher, or label the entire checkout "unrelated" merely because `git status` is dirty or the repository name differs from `rkb-comment`.
- First compare the exact changed paths and diffs with the newest Worklog/handoff, active task identities, launcher operation receipts and known workspace responsibilities. Classify ownership **per path**, not per checkout. A shared workspace may contain multiple concurrent RKB workstreams.
- Treat changes with uncertain provenance as inherited in-progress work: preserve them and avoid destructive or conflicting writes until ownership is clear. Never run `git clean`, `git reset --hard`, restore/discard, stash, branch switch, or delete files as a "cleanup" for this goal.
- The `rkb-comment` repository branch remains the source-code/PR home for this monitor. The `regional-knowledge-base` workspace remains the established RKB runtime/launcher and may contain runtime-side streaming work. Do not confuse these roles; do not edit unrelated files in the runtime repository, but do use its already established read-only and launcher operations.
- Earlier blanket descriptions of this workspace as "unrelated dirty changes" are superseded by the owner's correction. They are historical observations, not a current ownership verdict. Do not repeat that classification without path-level evidence.


### Owner's execution-first instruction

This is a live tuning and measurement goal, not an open-ended analysis, documentation or readiness-review project. Its purpose is to improve balanced monitor/crawler throughput and shortlist quality using real run evidence and to complete the finite acceptance criteria in §6.

The required continuous cycle is:

**TUNE OR IMPROVE → TEST → LAUNCH A REAL KAGGLE RUN → FOLLOW ITS EXECUTION → DEBUG THE ACTUAL RESULT → SAVE METRICS/DECISIONS → TUNE AGAIN.**

This is a persistent cycle across scheduled windows, **not a requirement to finish a 10–30+ minute Kaggle run, a long CI workflow, or every downstream inspection inside one ChatGPT window**. A window must advance the cycle concretely and leave a durable continuation point. It must not be forced to wait for a long operation to finish merely to satisfy the end of a prompt.

A no-change run is valid when evidence does not justify another code/config change: preserve the current revision and launch the next comparable measurement. Do not invent a diff merely to appear busy.

### Work progression across windows

Each window must identify the current stage of the cycle and complete the most useful next step that can reasonably be completed in that window. Examples of real progress include:

1. Make one evidence-backed, high-leverage adjustment to existing code, prompt, Notebook wiring or budget; run focused tests and start the relevant CI workflow if appropriate.
2. Launch one real, full monitor/crawler Kaggle run through the existing DevCoveer RKB launcher using the current accepted code/Notebook and latest valid checkpoint. Save the exact run/job identity and start evidence.
3. When a Kaggle run is still active, do not launch another. Inspect its actual progress once per meaningful state change/window, preserve available partial results, and do independent product-relevant work that does not conflict with the active run (for example: analyze previous metrics/audit, review source/candidate quality, prepare the next evidence-backed tuning decision, inspect a completed CI result, or fix an independent verified defect).
4. When a run becomes terminal, inspect its complete/partial receipt, all UR-029 metrics, model ledger by model × task × status, audit, logs, persisted SQLite readback, queue deltas, shortlist and available original post/attachment output. Debug unexpected results and select the next smallest adjustment.
5. Append findings immediately and update the live handoff with the active/terminal operation identity, exact current state, outputs saved, and next concrete action. Continue the same cycle in the next window; do not restart from generic status checks.

A window is **not** productive merely because it read files, checked static statuses, reconciled old receipts, rewrote documentation, or described a future step. These activities count only when they enable or record a concrete stage of the live cycle. A real launch, an actual code/prompt correction with a relevant test, a meaningful inspection/debug of a running/finished job, or a verified tuning decision is progress.

### Long-running Kaggle and CI operations

- Kaggle execution may take 10–30 minutes or longer. Start it through the existing launcher, save the exact run identity and whatever live/partial evidence is available, and let it continue. Do not wait synchronously for terminal completion merely to close the current ChatGPT window.
- The next scheduled window may arrive while Kaggle is still running. It must recognize the same active run, continue observing/debugging it, and must not start a duplicate. The one-active-run rule applies across windows, not just within one chat.
- If the run remains active, do not spend the window repeatedly polling unchanged status. Perform one useful read at the beginning, then use the remaining work time for independent review or tuning analysis that does not alter shared run inputs. Save that work and identify the next expected event/readback.
- CI can also be long-running. Start the normal workflow once for the exact current code-bearing revision and save its URL/run ID. Do not hold the entire product cycle idle waiting for CI when the relevant focused test passes and no known failure exists. Continue with the real Kaggle cycle while CI runs when the existing execution path is safe. If a specific test is a genuine safety/correctness prerequisite and has not produced a result, do focused independent work while it runs; do not repeat submissions or create CI-only windows.
- When CI completes, inspect the result for the exact commit. A pass is supporting code evidence, not product acceptance; a failure must be diagnosed and corrected before relying on the affected code path.

### Launch discipline and narrow exceptions

Do not start a second run while another Kaggle run is active or its state is genuinely uncertain. Do not launch from a fabricated/empty checkpoint. Do not repeatedly call a provider after a current provider_free_limit or ignore an explicit retry_after_ms.

A window may have no new Kaggle launch only because the existing run is still active/unknown, a real current provider retry interval has not elapsed, or the exact required valid checkpoint/input is currently unavailable through the supported path. Resolve that condition and then launch; there is no cumulative attempt ceiling.

When a hard blocker prevents starting or continuing the run:
- do only focused work that can remove or accurately characterize that exact blocker;
- save the evidence and one concrete unblock action;
- the next window begins with that action, not with broad repeated analysis;
- never let the same unchanged blocker generate endless status-only windows. After one bounded supported unblock attempt, either use an existing valid alternative that preserves checkpoint integrity, or record the exact missing capability/owner decision and stop as blocked.

A historical quota rejection or stale status note is not proof of present unavailability. Use current runtime evidence. A quota-limited partial run is retained as a measurement; do not retry an exhausted model/context, but continue the existing verified model pool where possible and launch a subsequent real run after a terminal state. Do not fabricate activity or force a run from an empty substitute checkpoint.

### Tuning and debugging discipline

- Start from the latest known-good checkpoint and current source/Notebook revision. Never replay v18 as a new run.
- Keep crawler-first ordering unless a current receipt demonstrates a different starvation problem.
- Compare monitor and crawler independently, with communities and profiles separate. Base tuning on actual source backlog, successful triage, discovery yield, shortlist quality, provider usage and stop reasons.
- Change the smallest relevant existing parameter(s), normally one meaningful tuning dimension per run. Do not change unrelated knobs together.
- If the previous run demonstrates that the current settings are balanced, do not invent a change to appear busy; launch another comparable run unchanged.
- Never relax the UR-025 gate, invent source activity, or optimize only for raw counts. A useful zero remains zero when the audit supports it.
- Inspect actual rendered Notebook output and available original VK post/attachment material. Confirm that shortlist candidates correspond to the real posts; review keep/maybe/exclude/prefilter examples for classification errors. Do not infer unseen media. No final comment writing or VK publishing is part of this goal.

### Required continuity and durable memory

This remains an execution goal with persistent project memory. Read the canonical RKB handoff and newest append-only worklog at the beginning of each window, together with the exact source/run evidence needed for the next action. Do not reconstruct already documented facts or repeat completed investigations.

Save learning while work is happening, not only at the end. Immediately after each material discovery, metric interpretation, visual finding, accepted/rejected hypothesis, tuning decision, test, run result, blocker or change of next action:

1. Append a timestamped entry to ../../RKB_COMMENTS_WORKLOG.md.
2. Refresh RKB_COMMENTS_HANDOFF.md when the current state, risk or next action changes.
3. Include the job/chat identity, evidence pointer, fact-versus-hypothesis distinction, interpretation, decision and rejected alternatives, what changed or deliberately did not change, verification status and next action.
4. Read back the saved worklog/handoff before dependent risky work. Never leave important reasoning only in chat.

At window completion, save exact receipt/artifact paths, checkpoint identity, source and Notebook revision, complete numeric metrics (including zeros), stop reason, visual/audit findings, test/CI status and run identity, one next tuning decision and the next expected observation. Update the five-run ledger here when a terminal comparable run exists; do not falsely count an active/incomplete run as complete. End-of-window reporting is an index to durable evidence, not the first time that evidence is saved.

The goal may be marked complete only when every acceptance criterion in §6 is satisfied. There is no Kaggle launch maximum and no attempt counter. Continue real runs until acceptance is established.

## 8. Devserver simplicity is mandatory

Before planning or modifying code, prompts, model routing, budgets, or tests, read and obey:

https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md

For every addition, state the observed failure, who notices/how often, the existing mechanism and why it is insufficient. Prefer reuse or deletion. Do not add a new service, queue, scheduler, state field, mode, retry or recovery path without measured evidence and explicit justification.

## 9. Starting state and current handoff — 24 December 2026

- Repository: onedayonemasterpiece/rkb-comment; work on existing PR #1 branch chatgpt/restore-kaggle-control-plane-20261222. Do not merge or deploy.
- Latest PR head at goal setup: fb46024325109bbbb93817103fe9b1eaf326a3b9. Latest tested code/test commit recorded in RESTORE_CONTEXT: 6610577008888c6bfc7586eb6c4b3964756f483c.
- Latest real Notebook run: v18, run rkb-vk-comments-monitor-2612232330a63dfc; inner monitor run rkb-vk-monitor-20261223T233538Z; kernel COMPLETE, inner receipt complete.
- v18 baseline: 28 monitored walls scanned, 27 new wall posts, 26 post assessments, 8 completed crawler source samples, 39 crawler sample posts fetched, 35 physical OpenCode attempts (34 successful, 1 provider_free_limit), 6 candidates passed the high-confidence gate, 52 VK requests, no rate limit, zero VK writes. The SQLite metrics_json matched the exact run receipt; checkpoint SHA-256 is recorded in RESTORE_CONTEXT.md §9.18.
- Last known canonical roster snapshot: 209 identities (110 communities, 99 profiles). This is a historical baseline, not a permanent constant; reload the current active registry every run.
- Current execution order is crawler discovery → crawler source sampling/triage → monitored walls. Initial experimental caps are 4/10/28 and VK ceiling 60.
- Historical state at the original 24 December goal setup: the Local RKB reader was unbound and was treated as outside scope. The owner's 25 December decision above explicitly supersedes that scope exclusion; the reader remains NOT READY until end-to-end acceptance. No comment writing or VK publishing is enabled.
- No new Kaggle run was launched while creating this goal contract.

### Five-run comparison ledger

| Run | Code/config | Monitor: selected/scanned/posts triaged/shortlist | Crawler: IDs added/samples triaged/includes | OpenCode physical: success/quota/error | Queue delta by type | Receipt / checkpoint | Notes |
|---|---|---|---|---|---|---|---|
| v21 — comparable 1/5 | Post-fix path; module `4318ca767e2069f82ffb47535545ced684373601` | 28 wall sources; 27 new; 26 assessed; 9 shortlist | 20 IDs; 8 source samples triaged; 0 includes | 34 / 2 / 0 | communities −3; profiles +13 | `rkb-vk-comments-monitor-2612241401c76239`; SQLite SHA `55a70728e4d9d6894742ba6e46d3a3753fd76dd3fefd6db8c731f11a2f34713` | Provider COMPLETE; all 9 Preview candidates pass UR-025. |
| v22 — comparable 2/5 | Module `4318ca767e2069f82ffb47535545ced684373601`; Notebook blob `1377018e8ff0ef413372b3c3becec2b8fc4d91c5` | 28 wall sources; 28 new; 27 assessed; 3 shortlist | 24 IDs; 10 source samples triaged; 0 includes | 37 / 2 / 0 | communities −3; profiles +17 | `rkb-vk-comments-monitor-261224151700afc0`; SQLite SHA `91f9f2b56bbe981cc7bbf34aa861f0859a50afd58484a948650526dd23708da5` | Provider COMPLETE; 34 active queue rows pass UR-025; 20 legacy rows are abstained, not active. Web isolation live PASS. |
| v30 — partial; not counted | Notebook `bfc620cd946bee8a0556ba7d194ecc0f5bf6869e`; module `6e08cec98dffe1f14515762962c2d703478f51fe` | 14+14 selected; 10+9 scanned; 19 new; 18 assessed/1 error; Preview4 | 18 IDs; 20 samples/19 completed/90 posts; 19 triaged/2 included | 37 success / 8 quota / 2 timeout / 2 invalid JSON | communities effective 72→86 (+14); profiles 374→368 (−6) | `rkb-vk-comments-monitor-261225v30bfc620`; SQLite SHA `2da5273146163a4e653578b7c0490b476ea8aa2ecf2904835a1d825bc23253e4`; state Dataset v6 exact | Provider COMPLETE, inner partial at `provider_free_limit`; four Preview rows pass UR-025 but local PG is unavailable; not a comparable full cycle. |
| Pending 3/5 | Current PR HEAD `228c8e38f618e1187bb3d0224513407e693c13d2`; cap20 change not yet unit-tested | — | — | — | — | Start only from verified v22 checkpoint | Run exact-head suite first; one full live run after tests. |
| Pending 4/5 | — | — | — | — | — | — | Compare after run 3; tune only from receipts. |
| Pending 5/5 | — | — | — | — | — | — | Final five-run backlog and audit acceptance. |

v19 (historical run) and v20 (historical run) terminated in ERROR and are not counted as comparable full runs. v21 and v22 are two fully reconciled post-fix runs (2/5); three comparable runs remain. The five-run backlog gate is not met: profile pending backlog increased +13 in v21 and +17 in v22, while community backlog decreased −3 in each.

**Current next action:** fetch current PR HEAD and exact Notebook/module/test blobs. Implement and test durable visual-unavailable resumability (three eligible posts, two visual slots, explicit unavailable/quota) and independently exercise exact-request-key outbox recovery between `preview_reserved` and export/ack. Keep UR-025 unchanged. Advance actual PG→OpenCode consumer binding and verified zero-cost model discovery. After code/test readiness, run one real monitor+crawler cycle from verified state Dataset v6; preserve crawler-first ordering and never replay a quota-rejected model/context pair.## Continuous memory rule — persist learnings during every window

The project handoff is persistent working memory, not a one-time checklist. Each window must save learning while work is happening.

After every material observation, metric comparison, visual review, engineering decision, rejected hypothesis, test, failed attempt, blocker or change of next action:
1. Append a timestamped entry to ../../RKB_COMMENTS_WORKLOG.md before continuing.
2. Refresh the corresponding current-state section in RKB_COMMENTS_HANDOFF.md if it changes accepted understanding, project state, risk or next action.
3. Include exact evidence/artifact links and clearly distinguish observed facts from hypotheses.
4. State what future windows should remember and what they must not repeat.

Do not defer all notes to the end. Do not leave an important finding only in chat. The next window must inherit accumulated work memory even if the previous chat is no longer visible.

## 12-minute collaborative-window pilot

The Task Launcher cadence is 12 minutes for the owner-approved 15-start pilot; overlap is intentional and may produce two or three active windows. Every window shares the same end-to-end objective and reads/writes the canonical RKB Comments Slack thread at https://mira-projects.slack.com/archives/C0C8RT9JB2P/p1798199123337329. Do not assign fixed silos: executors independently investigate the whole system, bring different hypotheses/evidence, challenge each other and propose useful improvements. Keep one temporary driver only for the next action/handoff, not as an authority on truth. Use substantive progress about every five minutes; after >5 minutes without it, a new window may take over. Returning executors become contributors. Before any side effect, reconcile actual external job/provider operation status; a quiet chat or missing browser tab does not prove that operation stopped. Keep one active/unknown Kaggle run and one writer per overlapping shared file/branch area; parallel read-only and disjoint work are encouraged. Consensus must emerge from primary evidence, counterarguments and discriminating tests, not voting or agreement rituals. Preserve dissent/UNKNOWN; no silence-as-consent. No new mutex, lease, scheduler, role registry or coordination service: Slack thread plus Worklog/Handoff and existing receipts are sufficient.

## Current status override — 2026-12-24T13:28:25Z

This section supersedes the stale initial v19/0-of-8 launch note in §9 and any older v20-queued statements above. The append-only Worklog and current Handoff are authoritative for exact receipts.

- Current PR #1 branch HEAD: 401a3dee5102a075b782e04a357fb9004e3cb388, open/unmerged. Latest source/test commit: 401a3dee5102a075b782e04a357fb9004e3cb388. Notebook blob d318bc891c1587e4c6106bb8ac5a2a1f1bf9bc17; test blob ab0104ad24f7dd2b5b8b61d857f88c127add06cb.
- The Notebook's OpenCode config now denies websearch.use:*, tool.use:websearch:*, and tool.use:webfetch:*, while retaining websearch:false and Web Fetch permission deny. The exact-head regression test is present but NOT RUN; GitHub returned no PR workflow run or combined status. Full 29-test suite is also NOT RUN.
- Two post-registration real pushes have been used: v19 historical run (terminal ERROR) and v20 historical run (terminal ERROR). v20 was launched with pre-fix Notebook blob d85ebd09e2a6706e863933edcab2323f930e7b40, not the current patched blob; it failed with ValueError: OpenCode regional_relevance is invalid and lacks required run receipt, Preview and triage audit. It is not a comparable run and does not prove the new search policy works. Treat its monitor/crawler counters as unavailable, not zero.
- The v18 checkpoint Dataset remains byte-verified at 872,448 bytes / SHA-256 47fefc0b55bc22afc6b2a7ca9643e7ba783c96d0ffbabca771a74babe6e42364, with metrics matched and six-candidate Preview. Reuse this exact lineage; never continue from v19/v20 partial SQLite.

**Next action:** run the exact-head regression/full unit suite through an allowed branch route, fix the model-output validation failure from available evidence without relaxing UR-025, and re-attest v18 before considering v21 (historical run). Do not push another Kaggle version now, repeat v20, or claim acceptance. Lane remains active and goal_done=false.


## Historical execution note — 2026-12-24T14:09:05Z

This update supersedes earlier §9/§9.35 next-action notes that predate the v21 launch and focused regression result.

- Post-registration pushes: v19 = historical run ERROR; v20 = historical run ERROR; v21 = attempt **3/8**, now active. Do not repeat v19/v20 or create another run.
- Current single job/operation: `job_d0a68c205fdf537a39ca3301` / `op_231ece3d36c7448857f9c261`; run `rkb-vk-comments-monitor-2612241401c76239`; kernel `zigomaro/rkb-vk-comments-monitor` ID 154177798, version 21; patched Notebook blob `f9d57ce2126e0fbf7cda44038c50eec090682a7b`. Last recorded provider state: RUNNING at 2026-12-24T14:09:00.284092Z. No terminal artifacts/metrics are available; v21 is not counted as a comparable complete run.
- v21 reuses the byte/SHA-verified v18 checkpoint Dataset `zigomaro/rkb-vk-comments-state-26122411272456c2` (872,448 bytes; SHA-256 `47fefc0b55bc22afc6b2a7ca9643e7ba783c96d0ffbabca771a74babe6e42364`), not v19/v20 partial state. Guide registry read-only preflight count: 209 = 110 communities + 99 profiles.
- Exact focused Notebook wiring suite on the patched code: 30/30 PASS, operation `op_9a087447f3219ce269380e54`. Full repo test/CI remains NOT RUN. Live external-search isolation still requires the actual v21 runtime logs/receipt.

**Next action:** continue the same v21 job and reconcile every required artifact/metric/SQLite equality at terminal state. No additional push while active/unknown; preserve UR-025. Goal remains incomplete (`goal_done=false`).


## Historical execution note — 2026-12-24T15:46:56Z

This section supersedes older v19/v20/v21-only next-action notes above.

- Post-registration Kaggle attempts: v19=1/8 ERROR; v20=2/8 ERROR; v21=3/8 COMPLETE; v22=4/8 COMPLETE. Current exact provider is private kernel `zigomaro/rkb-vk-comments-monitor` / 154177798 version22, run `rkb-vk-comments-monitor-261224151700afc0`, monitor run `rkb-vk-monitor-20261224T152009Z`. No active or uncertain Kaggle run remains; do not repeat v22.
- v22 ran module commit `4318ca767e2069f82ffb47535545ced684373601` and Notebook blob `1377018e8ff0ef413372b3c3becec2b8fc4d91c5`. It consumed v21 checkpoint Dataset `zigomaro/rkb-vk-comments-state-261224151700afc0`, 1,015,808 bytes / SHA `55a70728e4d9d6894742ba6e46d3a3753fd76dd3f3efd6db8c731f11a2f34713`. Output SQLite 1,126,400 bytes / SHA `91f9f2b56bbe981cc7bbf34aa861f0859a50afd58484a948650526dd23708da5`; 11/11 manifest files verified; 141 metrics; SQLite metrics_json exact match. Reconciled launcher receipt SHA `f1c872c8c6f89a940f9088da5d954ec2e6bacdd8a319ed28c3d9f65916178afa` and integrity audit SHA `96e71db8d7383e006b0d7d55798aa0d86789d1ebdb8b82566b1e1a563f13bb41`.
- v22 monitor: registry209 (110 communities/99 profiles); monitor roster112 communities/98 profiles; monitored communities14/14/0 and profiles14/14/0 selected/scanned/blocked; wall28 pages,2390 items,21 skipped,28 new; prefilter27/1; post OpenCode27/27/0 errors, decisions3/7/17, gate3/0, saved3.
- v22 crawler: community pending99→96 (−3), profile292→309 (+17); community root1/1/0 and samples3/3 (15 posts); profile root0/0/0 and samples7/7 (35 posts); source decisions community exclude3, profiles exclude5/review2; unique new source IDs24; includes0. Keep wall posts and crawler sample posts separate.
- v22 OpenCode physical ledger39 =37 success +2 provider_free_limit; DeepSeek37 success (27 posts,10 sources), Big-Pickle source quota1, MiMo visual quota1; retry_after_ms null, no repeated model/context inference. Config websearch=false, global webfetch deny, provider/tool search/fetch deny; actual OpenCode log843866 bytes and monitor log40099 bytes have zero websearch/webfetch references. Local RKB reader unavailable, RKB requests0, no internet fallback. VK requests49; VK writes0.
- Active candidate queue34 rows (pending12,claimed22) all pass UR-025; current Preview3 exactly match claims and pass. 20 old rows are status abstained under `system:ur025-legacy-reconcile:v1`; do not present physical count54 as 54 active passes. One Preview record is social_fit=sensitive. Goal criteria remain unfulfilled until final review.
- Two fully reconciled post-fix runs (v21/v22) are recorded, not five. Community backlog decreased by3 both; profile backlog increased by13 then17. No claim of sustainable five-run backlog or absence of unresolved FP/FN.
- Latest PR #1 HEAD `228c8e38f618e1187bb3d0224513407e693c13d2`, open/unmerged. Parent commit `9f4d632f814e15a3ec8367ad0d8ca9c878bb46d5` raises the existing sample/decision cap10→20; HEAD updates exact wiring tests. This change is **not** included in v22 and has no current exact-head test/CI result. The earlier 99/99 suite belongs to commit `4318ca7`, not this new HEAD.

**Next action:** run unit tests on exact HEAD `228c8e3`; inspect profile sample/discovery throughput with cap20, then one v23 from the verified v22 checkpoint only after relevant tests pass. Do not push another version before that, do not relax UR-025, and keep VK write actions at 0. Lane remains active; `goal_done=false`.

## Current execution state — v23 terminal reconciliation (2026-12-24T16:24:40Z)

This section supersedes earlier run-count, latest-version and next-action notes below or above that predate v23. The goal remains active and `goal_done=false`.

- Latest Kaggle push: v23, attempt **5/8**, same private kernel ID 154177798. Provider Version #23 is **Successful / COMPLETE**. Inner monitor `rkb-vk-monitor-20261224T155747Z` is **partial** because the v23 Notebook's bounded VK reader stopped at `max_requests=60` / 60 requests, at `monitor_wall_triage`; rate-limited=false. Keep provider and inner status separate.
- v23 used module commit `4318ca767e2069f82ffb47535545ced684373601`, Notebook blob `267f003f2006d4dcf5dcbee0fccf998742e8d5a3`. Output SQLite is 1,200,128 bytes / SHA-256 `5c2d78bf78bac078b4419fd664f70cced93f778499884e4fbc79e048ad296bcc`; run receipt has 142 metrics and exact SQLite `runs.metrics_json` match; 11/11 manifest files verified.
- v23 monitor: registry209 (110 communities/99 profiles); roster112 communities/98 profiles →113/98; selected/scanned/blocked communities14/10/0 and profiles14/9/0; wall19 pages/1,596 items/33 skipped/19 new posts; prefilter19/0; OpenCode posts19/19/0 errors, decisions3 keep/3 maybe/13 exclude; gate3 passed/0 rejected.
- v23 crawler: discovery1 page/25 unique IDs. Communities: root1/1/0, samples7/7/35 posts, triage7/7/0 errors, include1/review0/exclude6/block0, pending96→89 (−7). Profiles: root0/0/0, samples13 attempts/8 complete/32 posts/5 blocked, triagehistorical v26/0 errors, include0/review2/exclude6/block5, 25 added, pending309→321 (+12).
- v23 OpenCode ledger34/34 successes, zero quota rejections; model DeepSeek V4.1 Flash Free only. Preview3/3 satisfy UR-025, zero failed predicates and zero owner/post or candidate-ID duplicates. Active SQLite queue37 rows (12 pending+25 claimed), all pass UR-025; 20 legacy rows remain abstained and are not active candidates.
- Actual source isolation passes: Web Search disabled, Web Fetch denied, zero calls in logs. Local RKB reader unavailable, RKB search requests0. VK read requests60; all VK writes/comments/posts/replies0.
- Latest PR #1 HEAD is `7ca0734b9bb52129d4d7b56ae05428dc39e41674`, open/unmerged. Current Notebook blob `a74db64a37caee72f2ea8a20ca3447b897260718` uses `max_requests=80`; the wiring test `0f2e0824fed601ab01070331defd73ffe7872b21` pins 80. Full unit suite on a refreshed copy of this exact PR head passed 99/99, no failures/errors/skips (job `job_bfebcd580ff4ff2d87ba7536`, operation `op_f6bf3a09bfa4d6d9bebb5187`). This cap-80 change has not yet been live-run verified.
- v21 and v22 remain the two last fully completed `cycle_complete` runs; v23 adds a real provider-successful monitor+crawler data point but remains internally partial. Community pending decreased by7; profile pending grew by12. The profile backlog remains the main throughput gap; do not weaken source triage or UR-025.

**Next action:** start from the byte-verified v23 output SQLite, not v18/v19/v22. Reconcile the current private kernel v23 terminal receipt and output checkpoint, then build one v24 from exact current PR HEAD/Notebook blob `a74db64...` with the tested 80-request budget. Run the exact v24 preflight against the v23 checkpoint before any push. Keep one active run maximum, no quota-pair retries, no VK writes and no PR merge/deploy.

## Mandatory owner-visible metrics dashboard for every window (2026-12-24T16:31:00Z)

Every recurring window must show the latest run's complete 16-metric owner scoreboard in its first substantive user-visible response. After each real run, present latest value, immediately previous real-run value and delta. If there is no new run, repeat the latest saved run's table and state that no new run occurred. This is not optional progress narration; it is part of goal acceptance and operational observability. Never hide zeros or convert missing fields to zero.

| Показатель | v22 | v23 | Δ v23−v22 |
|---|---:|---:|---:|
| Сообщества в постоянном мониторинге, после запуска | 112 | **113** | **+1** |
| Профили в постоянном мониторинге, после запуска | 98 | **98** | **0** |
| Сообщества всего в crawler, после запуска | 112 | **112** | **0** |
| Профили всего в crawler, после запуска | 347 | **372** | **+25** |
| Сообщества постоянного мониторинга реально просмотрено | 14 | **10** | **−4** |
| Профили постоянного мониторинга реально просмотрено | 14 | **9** | **−5** |
| Публикаций на стенах мониторинга просмотрено (wall_items_fetched) | 2 390 | **1 596** | **−794** |
| Публикаций прошло детерминистический фильтр | 27 | **19** | **−8** |
| Публикаций оценено OpenCode (opencode_assessed) | 27 | **19** | **−8** |
| Публикаций отобрано OpenCode (keep) | 3 | **3** | **0** |
| Сообществ добавлено в будущий анализ crawler | 0 | **0** | **0** |
| Профилей добавлено в будущий анализ crawler | 24 | **25** | **+1** |
| Сообществ проанализировано crawler (triage_assessed) | 3 | **7** | **+4** |
| Профилей проанализировано crawler (triage_assessed) | 7 | **8** | **+1** |
| Сообществ отобрано crawler в постоянный мониторинг | 0 | **1** | **+1** |
| Профилей отобрано crawler в постоянный мониторинг | 0 | **0** | **0** |

For this table, show after-run persistent-monitor totals, after-run crawler registry totals, actually scanned monitor sources (separate communities/profiles), wall items fetched, audit-derived or receipt-native deterministic filter pass count, OpenCode logical post assessments and keep decisions, crawler future-analysis additions, crawler source triage assessed, and crawler additions to the permanent monitor. Beside it, show monitor selected/scanned/blocked; wall pages/items/skipped/new posts; crawler sample attempts/completions/blocked/sample posts and backlog before→after/delta by type; OpenCode physical model requests/success/quota/error separate from logical decisions; Preview/UR-025/queue lifecycle; provider and inner monitor terminal statuses; VK writes and source-isolation evidence.

Definitions: monitor wall items (wall_items_fetched) are not crawler sample posts; keep them separate. Use monitored_*_total_after and crawler_*_total_after for current persistent totals. Use monitor_*_scanned (not selected) for viewed sources. Use crawler_*_added for future-analysis intake, crawler_*_triage_assessed for completed source analysis, and crawler_*_selected_for_monitoring for the permanent roster transition. Deterministic filter counts must come from persisted counters or a full audit; label derived values and use UNKNOWN when evidence is incomplete.

v23 is the first owner-visible baseline recorded here: 113/98 monitor roster; 112/372 crawler registries; 10/9 monitor sources scanned; 1,596 wall items; 19 deterministic passes; 19 OpenCode assessments / 3 keeps; crawler future-analysis adds 0 communities /25 profiles; crawler analysis 7 communities /8 profiles; permanent-monitor selections 1 community /0 profiles. Full comparison and caveats are in the canonical Handoff and root Worklog. The goal is not complete.


## Historical execution note — v24 failure, RKB evidence funnel and model rotation (2026-12-24T18:35Z)

This entry supersedes the earlier v23-only execution snapshot and all earlier instructions to prepare/push v24. Historical entries remain unchanged.

### Kaggle state and attempt ledger

- Latest pushed attempt: **v24 / 6 of 8**, terminal provider **ERROR**. Latest valid monitor checkpoint remains v23 output SQLite: **1,200,128 bytes**, SHA-256 `5c2d78bf78bac078b4419fd664f70cced93f778499884e4fbc79e048ad296bcc`.
- Exact v24 failure was a Notebook JSON serialization defect: the 15 KB source array for `rkb-filter-and-opencode` collapsed into one physical line without newline separators; because the line began with a Python comment, the entire monitor body became a comment and never bound `run_result`. The later handoff/claim cell then failed with `NameError`. v24 did not start the monitor and produced no inner run receipt, Preview, triage audit or SQLite. All v24 monitor metrics are UNKNOWN / not run, not zero. Do not rerun v24.
- The known-good v23 monitor cell has been restored with `max_requests=80` and line-per-source serialization. Current PR #1 HEAD: `e12397a70cecffdfbe42b8d84f4944a6a157e78d`; Notebook blob `aa9db9d2db0f0e2c95f1ed5ea0640665560e0ac3`; wiring tests blob `21e5bc0872f6c08fabbbf89150ad57c5ebfd9c01`. The monitor cell contains 295 JSON source-line entries / 296 physical lines and assigns `run_result` before the claim cell uses it.
- Regression tests now assert line serialization, AST assignment-before-use, Preview dependency, and multi-model rotation/exhaustion. **No workflow run or commit status exists for exact HEAD e12397a**; these tests have not yet been executed on that head. The older 99/99 suite result is from prior HEAD `7ca0734...`, not current code.
- v21 and v22 remain the two fully completed `cycle_complete` monitor runs (**2/5**). v23 remains provider COMPLETE / inner partial (`vk_request_budget_exhausted`, `monitor_wall_triage`) and contains the last real monitor metrics. No v24 metrics may be added to the 16-metric scoreboard.

### Required RKB evidence stage

- ChatGPT-side RKB MCP enrichment is a required funnel step for **each claimed Preview candidate**, not an optional add-on and not the Kaggle-local reader.
- v23 Preview: **6/6** authorized RKB MCP searches succeeded (two targeted queries for each of three candidates), returning **18 passages**. Saved evidence: `docs/research/RKB_PREVIEW_EVIDENCE_v23_20261224.md`. Outcomes: Kant — direct source support; Svetlogorsk route — contextual support; Astronomical Bastion — contextual-only/partial, not proof of the specific drainage layout.
- Record candidate ID/permalink, queries, request count, passage IDs, bibliographic locator and evidence classification. Direct, contextual-only, incidental/unrelated, not-found-in-checked-queries and unavailable are separate outcomes. If MCP fails, leave that candidate pending/unavailable; do not substitute Web Search or claim RKB screening complete.
- The Notebook's local RKB reader remains intentionally unbound because a standalone consumer cannot manufacture the real controller-issued restore capability. Do not bypass that boundary. This does not cancel the separate authorized ChatGPT RKB MCP stage.

### OpenCode model-pool change

- v23 sent all 34 successful text requests to DeepSeek because the previous dispatcher only rotated after quota refusal. Code now round-robins ordinary text/source decisions across the configured primary plus seven experimentally verified alternatives (up to eight deduplicated IDs), advancing after every success. An explicit `provider_free_limit` exhausts only that model for the current run; continue to the next verified model and never repeat the same model/context. Vision calls remain pinned and separately accounted.
- Pool/rotation receipt metrics and regression coverage are present. This is **code-level only so far**: v24 failed before inference, so no live run has validated multi-model distribution yet. Model catalogue HTTP 403 is informational and does not invalidate signed-out CLI smoke evidence.

### Next executable step

1. Run the focused Notebook-wiring regression and full suite against exact current PR HEAD `e12397a70cecffdfbe42b8d84f4944a6a157e78d`; inspect the result for that exact SHA. Do not count prior 99/99 as current-head validation.
2. If exact-head tests pass, recheck the existing kernel's terminal version and the v23 checkpoint's exact bytes/SHA through the existing DevCoveer/RKB launcher.
3. Only then consider one v25 push, attempt **7/8**, from the v23 checkpoint. Do not replay v24 or start a fresh smoke run. Keep one active/unknown Kaggle run maximum.
4. Keep UR-025, read-only VK, source isolation and the separate ChatGPT RKB MCP evidence stage unchanged. No VK writes, new infrastructure, merge/deploy. The goal remains incomplete.


## PR-head pointer correction after documentation sync — 2026-12-24

The code-bearing commit referenced above is `e12397a70cecffdfbe42b8d84f4944a6a157e78d`; it contains Notebook blob `aa9db9d2db0f0e2c95f1ed5ea0640665560e0ac3` and wiring-test blob `21e5bc0872f6c08fabbbf89150ad57c5ebfd9c01`. Subsequent commits were documentation synchronizations; the latest PR HEAD therefore changes as documents are updated. **Never use a hardcoded PR SHA from this file as the current head. Fetch PR #1 HEAD live at each window, confirm the Notebook/test blobs, and run tests against that exact fetched SHA.** No full suite or Actions result is presently claimed for the latest PR HEAD. Next push remains v25 / 7 of 8 only after exact-head tests pass and the v23 checkpoint is re-attested.


## Historical execution note — v25 checkpoint and v26 final attempt (2026-12-24T18:40:19.644Z)

This override supersedes the v24/v23 starting-state notes above. Selection/UR-025 criteria remain unchanged.

- Latest pushed Kaggle attempt: **v25 / 7 of 8**, provider `COMPLETE`, inner monitor `partial` (`opencode_timeout`, `crawler_source_sampling`). Latest valid checkpoint is the v25 SQLite, not v23: **1,220,608 bytes**, SHA-256 `6666976f1edab41b29f94b9036c39516ecc3abdfa39fd1b54bfb95f2164f289d`. Read-only integrity check and receipt/SQLite metrics equality passed; required output artifacts are complete. v25 is not a successful completed monitor cycle.
- v25: guide registry 209 (110 communities/99 profiles); permanent monitor roster 113/98 unchanged; 14 communities +14 profiles selected, 0/0 scanned; wall items/new posts 0/0; post triage and UR-025 0/0. Crawler registries 112/393; community pending 89→88 (−1); profile pending 321→339 (+18). Crawler: community root 1/1/0, profile root 0/0/0; samples 2/2 with 10 community posts and 3/3 with 14 profile posts; source triage communities 2 attempted/1 assessed/1 error, profiles 3/3/0; 21 new profiles, zero permanent-monitor additions. OpenCode physical source requests 6 =4 success +1 provider_free_limit +1 timeout. Queue: 12 pending /25 claimed /20 abstained, no duplicate owner_id+post_id pairs; Preview candidates 0, RKB MCP queries/calls 0 because none were handed off; VK reads 11, writes 0.
- v25 used only seven text models in practice because the old secret Dataset's `opencode_model=deepseek` overrode the launcher primary, leaving `opencode/big-pickle` unused. A timeout on Flint stopped text/source sampling. The PR Notebook now separates `opencode_primary_text_model` (defaults to clean-smoke-tested `opencode/big-pickle`) from the legacy key, retains seven verified alternatives, and on an unpinned text/source timeout records the failed attempt and advances to the next model; pinned vision calls remain pinned.
- PR #1 remains open/unmerged. Code/test HEAD at final exact-suite run: `b8e8ba8873d7d5a08f61d1b9d9bde098a4dd5f12`; Notebook blob `6364e246db39b9574d4e9aa313262ed46ebbb8dd`, tests blob `ced2e53e7a84ef8bd0a39b3360313b20674c40d0`. Exact-head full suite **128/128 passed**, operation `op_7a45254a3b2cf376c2574de1`. The current branch HEAD may later move due documentation updates; fetch live HEAD before any branch-dependent action.
- One Kaggle push remains: **v26 / historical v26 run**. First create version 2 of the existing private state Dataset `zigomaro/rkb-vk-comments-state-26122416448f1c3e` with the v25 SQLite; verify SDK readback bytes/SHA exactly. Rebuild the v26 launcher pinned to current live PR HEAD and the v25 checkpoint. Do not create another Dataset or kernel. Never reuse v23 after the verified v25 checkpoint. Do not push unless exact current Notebook/test blobs and suite pass, and the v25 Dataset version 2 is ready and byte-verified.
- Goal remains active/incomplete; no merge/deploy. No change to UR-025, RKB MCP evidence requirements, source isolation or read-only VK boundary. VK writes/comments/posts/replies = 0.


## Historical execution note — v26 launcher TIMEOUT; provider RUNNING; final historical v26 run (2026-12-24T19:27Z)

Selection rules, UR-025, RKB evidence requirements and all full acceptance criteria above are unchanged. This is only a mutable run-state update.

- The only real v26 push is run `rkb-vk-comments-monitor-2612243623c2a6v8`, existing kernel ID `154177798`, historical v26 run, launcher job `job_019b5e04e875f130eab3729c`, operation `op_77c48928ccbd492f8482a4cb`. Launcher receipt reached `TIMEOUT` at 19:23:53.286906Z after its 1,800-second wait. This is not a Kaggle provider terminal status.
- Official Kaggle SDK recheck after launcher timeout still returned provider `RUNNING`, empty failure message, session log 0 bytes and no output files. Launcher receipt lists all five required outputs missing; Preview/SQLite do not exist; inner run ID/status/metrics are null. v26 is not a checkpoint and has no metrics to add to the five-run ledger.
- Latest valid checkpoint remains v25 SQLite, 1,220,608 bytes, SHA-256 `6666976f1edab41b29f94b9036c39516ecc3abdfa39fd1b54bfb95f2164f289d`. Attempt historical v26 is consumed; this dated no-launch instruction is superseded by the owner correction at the top of this file. Continue read-only provider reconciliation and, if provider becomes terminal, SDK output readback; retain v25 if v26 fails any required artifact/SQLite/receipt check.
- Current PR HEAD observed `fe38893f13d3707a7f024baca19e633afc94fe55`, open/unmerged. Notebook/test blobs remain `6364e246db39b9574d4e9aa313262ed46ebbb8dd` / `ced2e53e7a84ef8bd0a39b3360313b20674c40d0`; exact-code suite 128/128 PASS (operation `op_7a45254a3b2cf376c2574de1`). No merge/deploy; VK writes remain 0.


### Последний пригодный owner-visible scoreboard: v25 (provider COMPLETE, inner monitor PARTIAL); v26 не дал метрик

v26 не включается в таблицу: у него отсутствуют run receipt, audit и SQLite. Сравнение ниже — последний реальный run v25 против предыдущего реального monitor run v23. Нулевые значения v25 подтверждаются receipt там, где monitor path не выполнялся; это не доказывает полноценный cycle.

| Показатель | v23 | v25 | Δ v25−v23 |
|---|---:|---:|---:|
| Сообщества в постоянном мониторинге после запуска | 113 | **113** | **0** |
| Профили в постоянном мониторинге после запуска | 98 | **98** | **0** |
| Сообщества всего в crawler после запуска | 112 | **112** | **0** |
| Профили всего в crawler после запуска | 372 | **393** | **+21** |
| Сообщества мониторинга реально просмотрено | 10 | **0** | **−10** |
| Профили мониторинга реально просмотрено | 9 | **0** | **−9** |
| Публикаций на стенах мониторинга просмотрено | 1,596 | **0** | **−1,596** |
| Публикаций прошло deterministic prefilter | 19 | **0** | **−19** |
| Публикаций оценено OpenCode | 19 | **0** | **−19** |
| Публикаций отобрано OpenCode (keep) | 3 | **0** | **−3** |
| Сообществ добавлено в будущий анализ crawler | 0 | **0** | **0** |
| Профилей добавлено в будущий анализ crawler | 25 | **21** | **−4** |
| Сообществ проанализировано crawler (triage_assessed) | 7 | **1** | **−6** |
| Профилей проанализировано crawler (triage_assessed) | 8 | **3** | **−5** |
| Сообществ выбрано crawler в постоянный мониторинг | 1 | **0** | **−1** |
| Профилей выбрано crawler в постоянный мониторинг | 0 | **0** | **0** |

Дополнительный контекст v25: monitor selected 14 communities +14 profiles, scanned 0/0, blocked 0/0; wall pages/items/skipped/new posts 0/0/0/0. Crawler community roots 1 attempted /1 scanned /0 blocked; profile roots 0/0/0. Samples: communities 2/2 and 10 posts; profiles 3/3 and 14 posts. Crawler pending backlog: communities 89→88 (−1); profiles 321→339 (+18). OpenCode source requests 6 physical =4 success +1 provider_free_limit +1 timeout; logical source triage 5 attempted/4 assessed/1 error. Preview 0, UR-025 candidates 0, candidate queue 12 pending /0 claimed in this run /0 enqueued; actual RKB MCP queries/calls 0 because no Preview. VK reads 11, VK writes/comments/posts/replies 0. Do not interpret v25 as monitor cycle success: wall monitoring did not run. Source isolation and the corrected eight-model timeout fallback have not yet been live-validated by v26 because no Notebook outputs arrived.

Goal remains active/incomplete (`goal_done=false`).


## Historical execution note — v26 final attempt exhausted (2026-12-24T19:38:10.762Z)

This override supersedes the earlier v25/v26 preparation notes. UR-025 and all other shortlist rules remain unchanged.

- The only remaining Kaggle push was consumed: v26 / historical v26 run, existing private kernel ID 154177798. Its single push succeeded, but official SDK later confirmed provider terminal `ERROR`; outer launcher receipt is `TIMEOUT` because its 30-minute polling window ended first. No retry.
- Output recovery produced a SQLite file (1,261,568 bytes; SHA prefix `9aefa96e`, exact full hash in `v26-recovery-analysis.json`) and OpenCode/monitor logs. Its run row `rkb-vk-monitor-20261224T185710Z` is `failed`, with error `ValueError: OpenCode output did not contain a JSON object`.
- v26 required outputs `run-receipt.json`, `preview-outbox.json`, `triage-audit.json` are missing. Thus the recovered SQLite is diagnostic only; it is not an accepted checkpoint and was not promoted to Dataset.
- v26 had reached three UR-025 candidate decisions in the recovered DB; without Preview, audit and required per-candidate RKB MCP receipts, these are not comment-ready and actual RKB MCP request count remains 0. No generic Web Search. VK writes/comments/posts/replies = 0.
- Latest valid SQLite remains v25, **1,220,608 bytes**, SHA-256 `6666976f1edab41b29f94b9036c39516ecc3abdfa39fd1b54bfb95f2164f289d`, retained in existing state Dataset `zigomaro/rkb-vk-comments-state-26122416448f1c3e` version 2 (ready, exact byte/SHA readback verified).
- PR #1 remains open/unmerged. The code-bearing Notebook/test blobs remain the versions used for the 128/128 exact-head suite; no merge or deploy. The old no-launch instruction is superseded by the owner correction at the top of this file; continue from the latest valid checkpoint.
- Goal remains active/incomplete: five comparable accepted real runs, two consecutive clean audit runs, steady monitor wall coverage, non-growing separate community/profile crawler backlog, complete RKB enrichment for every Preview candidate, and accepted full metrics/evidence have not been achieved.



## Historical execution note — v26 recovery diagnosis and repaired invalid-JSON stop path (2026-12-24T20:20:00.628Z)

- v26 remains provider terminal ERROR / launcher TIMEOUT, historical v26 run. Its official output manifest is empty and required `run-receipt.json`, `preview-outbox.json`, `vk-monitor.sqlite3`, model inventory and audit are missing. v25 remains last valid checkpoint: 1,220,608 bytes, SHA-256 `6666976f1edab41b29f94b9036c39516ecc3abdfa39fd1b54bfb95f2164f289d`.
- A separate post-failure SQLite recovery artifact (1,261,568 bytes, SHA-256 `9aefa96e7e26fb175878e231963c04315cadd1a85d0257b639dd405292c3f7d`) passes integrity_check but is diagnostic only: failed run row, absent official receipt/Preview/audit, not promoted as a checkpoint.
- Diagnostic monitor data reached 1,308 wall items /14 new posts, 12 logical triages, 3 UR-025 gate passes; crawler sample work: communities 7/7 (35 posts), profiles 13/10/3 attempted/completed/blocked (50 posts), with profile pending snapshot 339. Raw physical OpenCode ledger is empty, so model usage/rotation remain UNKNOWN. No Preview was created; RKB MCP calls 0; VK writes 0.
- Root cause was a bare-raised JSON-parser ValueError escaping the existing TriageUnavailable partial-stop handling. The Notebook now maps this invalid non-vision JSON path to `TriageUnavailable("invalid_json", context=context)`. UR-025, rotation, quota semantics and vision handling unchanged. Fix commit `4600d60a18291b10a3dc8a25ef45924f3b003e4d`; test/PR HEAD `9b2b7821e992387711679a71da4963673010010b`; Notebook/test blobs `017242bf2eb9b3e6da96149b34ede5f3d3496f32` / `8b57bcaffd983347a5aaade8c9eb9f7ac17aca6e`.
- Exact-head isolated validation: **129/129 unit tests passed**, no failures/errors/skips; compileall passed. GitHub Actions has no run/status for this SHA, so this is not CI. No post-fix Kaggle live test is possible because the earlier operator-imposed launch ceiling was revoked.
- All finite acceptance criteria remain incomplete: multiple comparable clean monitor+crawler runs, steady profile backlog, consecutive audited cycles, complete Preview→authorized RKB evidence and complete run receipts are still unproven. Keep the goal active (`goal_done=false`); the earlier no-launch instruction has been revoked.


## Launcher window 47 — post-checkpoint offline audit (2026-12-25T01:47:43.548Z)

- Latest valid data state is unchanged: v25 run `rkb-vk-monitor-20261224T181807Z`, provider COMPLETE / inner PARTIAL, SQLite 1,220,608 bytes, SHA-256 `6666976f1edab41b29f94b9036c39516ecc3abdfa39fd1b54bfb95f2164f289d`, attestation `op_ac7fdd5f4f92d13cfccd6d7c` 11/11. v26 is final historical v26 run, provider terminal ERROR / outer TIMEOUT, with no official outputs. No Kaggle run/push was performed in this window.
- PR #1 live HEAD `dc457ed05da1afb0743509dc6ccb71bb357d7ea9`; all 17 commits since tested code HEAD `802d7298b82405dca8a36908d46e516c6314bb28` affect only the five documentation files. Code blobs and the exact offline suite 131/131 remain unchanged; GitHub Actions remains UNKNOWN/not run.
- The bounded source audit found the existing profile sampler uses per-relation FIFO + round-robin and the interrupted-sample path reuses stored sample_json; discovery relation cursor and strict UR-025/social-fit gates remain intact. No new observed code defect; no tuning change justified.
- Capacity evidence remains profiles 253→339 (+86) and communities 106→88 (−18) across retained v18/v21/v22/v23/v25 comparisons. New profiles 122, sample attempts 36, complete 27, blocked 9; v25 stopped before exhausting its source-decision cap20. Preserve current caps and crawler-first ordering until a valid post-fix run measures actual capacity.
- Historical RKB Preview enrichment receipts: 47/47 authorized searches succeeded. v25 Preview=0, v26 official Preview unavailable; no RKB call was due in this window. Future Preview requires same-window RKB MCP evidence.
- Remaining acceptance gaps: post-fix live run; five comparable accepted runs; two consecutive final audits; final-five backlog non-growth by community/profile; live eight-model distribution; runtime Web Search/Web Fetch isolation; candidate-level RKB receipts for every future Preview. Goal remains incomplete. VK write actions=0; no RKB/VK writes, merge or deployment.


## Launcher window 48 — offline continuation; no new Kaggle run (2026-12-25T02:08:36.535Z)

- No new Kaggle run or push occurred in this window; therefore **no new monitor/crawler metrics exist** and v25 remains the most recent valid real-run scoreboard. Keep its saved v23→v25 comparison and all zeros/unknowns as recorded; do not enter new values for this window as run metrics.
- v25 checkpoint and v26 terminal failure remain unchanged: v25 SQLite 1,220,608 bytes / SHA-256 `6666976f1edab41b29f94b9036c39516ecc3abdfa39fd1b54bfb95f2164f289d`, attestation 11/11; v26 historical v26 run, provider ERROR, required outputs absent, diagnostic DB not a checkpoint.
- PR #1 pre-sync HEAD `db345d9bb816f902a1486e78ac2f562202db14ed`; exactly five documentation-only paths beyond the tested code commit. Module/Notebook/test blobs remain unchanged and prior exact offline suite 131/131 PASS remains applicable. No CI/live acceptance claim.
- The earlier operator-imposed launch counter is revoked. The earlier no-launch instruction is superseded by the owner correction at the top of this file, no source-cap change; goal remains incomplete.


## Current live execution pointer — v27 active (2026-12-25T10:45:06Z)

An already-submitted real full Notebook run is still active; do not dispatch another run while it is active/unknown. Exact identity: kernel `zigomaro/rkb-vk-comments-monitor` / ID `154177798`, version 27; run `rkb-vk-comments-monitor-2612251200bfee60`; request key `rkb-comments-v27-bfee6051-261225`; DevCoveer operation `op_7df14bb7069e2e7af659c9df`; job `job_fee6eedde782a38cc34978f7`. Latest version-qualified poll at 2026-12-25T10:45:06Z: RUNNING, no provider failure message.

It starts from the exact accepted v25 SQLite checkpoint: 1,220,608 bytes / SHA-256 `6666976f1edab41b29f94b9036c39516ecc3abdfa39fd1b54bfb95f2164f289d`, existing private Dataset state v2. Preflight confirmed the 209-source read-only guide registry, authenticated official Kaggle SDK, eight configured/verified text models, `max_requests=80`, Web Search disabled and Web Fetch denied. Five required terminal outputs have not yet been verified, so v25 remains the last accepted data checkpoint and v27 run metrics are UNKNOWN (not zero). Continue the same job/run to terminal, validate all outputs and SQLite/receipt equality, then perform same-window RKB MCP searches for each actual Preview candidate. Keep `goal_done=false` until the full acceptance contract passes.


## Latest real-run observation — v29 partial monitor/crawler cycle; state Dataset v5 (25 December 2026)

This is a real provider-complete run with an inner partial result. Record the metrics for comparison, but do **not** count it as a full comparable cycle in the five-run acceptance ledger.

- Identity: kernel `zigomaro/rkb-vk-comments-monitor` / ID154177798 / version29; outer `rkb-vk-comments-monitor-261225v29bfc620`; inner `rkb-vk-monitor-20261225T144813Z`; observer job `job_c2f4cce98a7953f99c909658`; provider COMPLETE, inner PARTIAL at `monitor_wall_triage/provider_free_limit`, post34667.
- Checkpoint: SQLite **1,503,232 bytes**, SHA-256 `b7dacfc2f0da953e406566d3e4bdc7177f048257872180fa23182d89123f271e`; all five mandatory outputs present; exact run-row/metrics receipt equality; integrity ok. Same private state Dataset `zigomaro/rkb-vk-comments-state-26122416448f1c3e` **v5 READY**, official SDK download/readback exact, `delete_old_versions=false`; publisher job `job_70a31e587b5667eb268fe37d`. Use v5 next.
- Registry: 209 guide sources (110 communities/99 profiles); monitor roster communities119→122, profiles98→98. Monitor selected/scanned/blocked 14/14/0 communities and 14/14/0 profiles. Wall pages28, wall items2,786, skipped35, new posts28; prefilter27/1 pass/reject; post triage27/26/1 attempted/assessed/error; keep/maybe/exclude3/7/16; UR-0253/0; candidates saved/enqueued3.
- Queue: pending22 before, 31 after claim/enqueue snapshot, 25 after; claimed3; Preview3; claim status active. Three Preview IDs are unique and match SQLite `candidate_queue` rows with exact v29 claim key.
- Crawler: registries communities112→112, profiles436→436; roots communities0/0/0, profiles1/1/0. Unique new IDs0. Community samples6 attempts/6 complete/30 posts/0 blocked; triage6/6/0, included3/review0/excluded3. Profile samples14/12/36/2; triage12/12/0, included0/review9/excluded3/blocked2. Total sample attempts20, complete18, posts66. Community new/review backlog74→69 and4→3, effective78→72 (−6). Profile new/review backlog357→343 and22→31, effective379→374 (−5).
- OpenCode: physical attempts53, inference_ok44, provider_free_limit8, invalid_json1 (vision); logical monitor 27/26/1 and source18/18/0. Pool8, all IDs used; all exhausted in this run; next rotation index5. Raw ledger and grouped summary both total53. Vision1; visual_reviews_completed0, unavailable1. Stop context post34667.
- Kaggle-local RKB: queries planned14; local calls0; unavailable8, not_searchable2, not_recorded2, not_applicable16. This is not the ChatGPT MCP evidence stage.
- ChatGPT RKB MCP: 5 actual authorized searches, all status=ok, for all 3 Preview candidates. Outcomes: 2 direct support, 1 contextual-only. Candidate evidence:
  - `vk:-43714477:1174` contextual-only; Kulakov (2000) p.146, `urn:rkb:passage:2136073d-9063-57e8-9100-f43c4cda8132`.
  - `vk:15628854:3041` direct; Bakhtin et al. (2011) pp.216–217, `urn:rkb:passage:7f8eaf93-bfae-5ba3-bc91-a7408603eb43`.
  - `vk:16830151:23748` direct; Bakhtin et al. (2011) pp.182–183, `urn:rkb:passage:d06c0752-040b-5e14-abcd-8e8bd33bcc1b`.
- VK requests69, rate_limited=false, comments/posts/replies/writes0. `posts_fetched_total=2852`, with monitor wall and crawler sample counts kept separate.

**Acceptance status:** v29 is partial and is not one of the five full comparable cycles. Continue from v5; do not weaken UR-025. Five comparable runs, two consecutive post-tuning clean audits, final-five backlog non-growth by type and runtime invocation-level Search/Fetch isolation remain outstanding. VK writes0; no merge/deploy; goal_done=false.


## Engineering verification note — exact-head FIOO CI (25 December 2026)

This is a repository code-verification event, NOT a monitor/crawler run and must not be counted among the five comparable live cycles.

- PR #1 exact HEAD 37561cf2d8a990fcdd264071814c420fb0d18b4e; Unit tests workflow run 51829961400 (#267), event push; job unit-tests 160236249885 completed success.
- Existing compileall and full unittest steps both passed. Exact log: Ran 133 tests in 0.580s, OK; dynamic zero-cost catalogue and fallback tests both passed.
- The one-line workflow change adds the current feature branch to the existing push branch filter. No monitor, crawler, VK, model inference, Dataset or PG action was performed.
- Live model runtime/cost/capabilities and all monitor acceptance criteria remain unchanged and open; see Worklog §9.68 and current Handoff.


## Latest real-run observation — v30 partial monitor/crawler cycle; state Dataset v6 (25 December 2026)

This section supersedes the older v29 live-run pointer above. v30 is a verified partial run, not a fully accepted comparable cycle.

- Kernel: existing private zigomaro/rkb-vk-comments-monitor (ID 154177798), Kaggle version 30; outer run rkb-vk-comments-monitor-261225v30bfc620, inner run rkb-vk-monitor-20261225T162847Z. Provider COMPLETE; inner monitor PARTIAL at monitor_wall_triage/provider_free_limit. Observer operation op_3112d6a273d5a9f0e7be40dd, job job_07df84b87ae16e8daea1d552.
- Five required outputs exist. Launcher receipt SHA-256 ecffca2b04301cc3d70e355258ac37f32f2449d7214f0d45be94a3940dec9936. SQLite is 1,572,864 bytes, SHA-256 2da5273146163a4e653578b7c0490b476ea8aa2ecf2904835a1d825bc23253e4; receipt-to-run-row metrics match exactly and SQLite integrity is OK. The exact continuation input is state Dataset v6 zigomaro/rkb-vk-comments-state-26122416448f1c3e (READY/readback verified).
- Guide registry: 209 identities (110 communities, 99 profiles). Monitor roster communities 122→123, profiles 98→99. Wall scan: 19 pages, 1,900 items, 21 skipped, 19 new; prefilter 19/0; OpenCode triage 19 attempted/18 assessed/1 error; keep/maybe/exclude 4/4/10; UR-025 gate 4 pass/0 reject.
- Crawler: registry communities 112→130 (+18), profiles 436→436. Community roots 0; profile roots 1. Sample processing 20 attempts/19 complete/1 blocked/90 posts; source triage 19/19, included/reviewed/excluded/blocked 2/10/7/1. Effective pending backlog: communities 72→86 (+14), profiles 374→368 (−6), combined +8. Candidate queue 31 before, 4 enqueued/claimed, 37 after claim, 35 after run; Preview 4.
- OpenCode physical requests 49: 37 success, 8 provider quota, 2 timeout, 2 invalid JSON. Legacy text pool8 all exhausted; vision2 attempted/0 complete/2 unavailable. Local RKB had 16 planned intents but 0 actual OpenCode local-tool invocations, 0 PG executions and 0 passages. All four Preview candidates remain pending/unavailable, not not_found.
- VK requests 60; VK writes/comments/posts/replies 0.

Acceptance: v30 is partial and is NOT counted as one of the five comparable full cycles. Backlog increased by 8 combined and community backlog by 14; the required final-five non-growth test is not satisfied. Two clean post-tuning audits, local PG tool/passages, Web Search/Web Fetch source-isolation post-fix run, and FIOO runtime graduation remain outstanding. Use Dataset v6 for the next executable cycle; do not fall back to v5. No merge/deploy; goal_done=false.
