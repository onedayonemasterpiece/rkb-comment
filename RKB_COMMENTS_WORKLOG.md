# RKB Comments — append-only worklog

## 2026-12-24T10:01:32Z — window c6ca578c-0638-4f5e-9faa-f9cde5945c10

Goal: `rkb-comments`; lane: `comments`; chat: https://chatgpt.com/c/6b2ceac0-32ac-83eb-9520-0c3b2ecd8605

### Observations and evidence

- The current main checkpoint before this entry was `RESTORE_CONTEXT.md` at blob `5da06156673904948f9d334d084573e19e06ff7b`, main HEAD `7ae013c296083122099ce50df0767082ab5c06c8`. It identified v18 as the latest real monitor run and explicitly called for the derived OpenCode summary plus a corrected Notebook source marker.
- On PR #1 branch `chatgpt/restore-kaggle-control-plane-20261222`, this window added:
  - `prototype/vk_monitor.py`: `summarize_opencode_model_usage`, commit `7fd7cb4ca5c166109a17856ad027dc5e6ce32dcc`;
  - `notebooks/vk-monitor-prototype.ipynb`: exact embedded module, `SOURCE_COMMIT` synchronized to the module commit, required runtime API updated, and `opencode_model_usage_summary` added next to the retained raw ledger, commit `440fb66b69f5b9d64ca69c1847803d425b9b2344`;
  - `tests/test_notebook_wiring.py`: regression test for model × task × status grouping, raw-ledger reconciliation and Notebook wiring, commit `e8f45fa99bf85ad73cf0f6ef962018b7bd17f64a`.
- Remote readback from the PR branch verified: the Notebook's embedded module exactly equals the saved module; the source marker equals `7fd7cb4...`; raw `opencode_model_usage` remains present; the derived summary is in the metrics builder; and the regression test is present. The branch subsequently advanced through documentation-only commits; latest observed HEAD is `783bb2e05e2051013655341f3757c94eb65c5e7b`. The three source blobs remained unchanged at readback.
- The exact v18 receipt `artifacts/codex/kaggle/rkb-comment/rkb-vk-comments-monitor-2612232330a63dfc/output/run-receipt.json` was read in full from the retained RKB workspace artifact tree. Its 35 raw physical calls regroup to:
  - `opencode/deepseek-v4.1-flash-free × post × inference_ok = 26`;
  - `opencode/deepseek-v4.1-flash-free × source × inference_ok = 7`;
  - `opencode/big-pickle × source × inference_ok = 1`;
  - `opencode/big-pickle × source × provider_free_limit = 1`.
  Total derived attempts = 35, matching raw rows; 34 successes and one quota rejection. This is a retrospective computation from the saved v18 receipt, not a rewrite of the old receipt or live verification of the new code.
- The retained v18 artifact tree currently lists the receipt, Preview, full triage audit, logs and model inventory but does not contain `output/vk-monitor.sqlite3`. Main's previous checkpoint records a successful independent SQLite readback (872,448 bytes, SHA-256 `47fefc0b55bc22afc6b2a7ca9643e7ba783c96d0ffbabca771a74babe6e42364`). The earlier readback is not invalidated, but the exact DB bytes are not currently present in this retained run directory; do not assume they are available for a new launch.
- GitHub Actions has no run or combined status for the new code/test HEAD. The latest previously observed run #266 targets the older `e4b75f76...` code, so it is not evidence that these changes passed. This regression test has been saved but not executed.
- DevCoveer has no local `rkb-comment` checkout. The available `regional-knowledge-base` checkout is on main HEAD `2fe836d741b45c821fbc4ebca245c6e269e0855f` and is dirty with unrelated tracked edits and RKB artifacts; it was not modified. Its recent work list also contains an unrelated active source-URL book-intake task, which this window did not touch.
- The current Task Launcher goal is active and correctly configured as `rkb-comments/comments`; current job `c6ca578c-0638-4f5e-9faa-f9cde5945c10` is `sent/started`. A read-only attempt to inspect the chat history returned `history_error` (inaccessible frame, zero visible messages, `last_user_text=null`, `reply_generating=true`). This does not prove prompt non-delivery; preserve the original job identity and do not resend it.
- The current handoff now requires one shared Notebook/code/config write or Kaggle run at a time; when a predecessor/run is active or uncertain, windows remain read-only and preserve findings here. No new Kaggle run, VK write, comment, merge or deployment was performed in this window.

### Interpretation and decision

- The code path for the requested derived summary is now present and its remote file wiring is verified, but neither the regression test nor a live receipt using this code is verified.
- The eight finite acceptance criteria remain incomplete: only v18 is a known completed monitor run; the five-run balanced-throughput window, sustainable crawler backlog, consecutive clean audits and exact handoff are not proven.
- The missing SQLite bytes in the retained output tree and inability to verify current prompt/runtime state are material continuity uncertainties. Do not start v19 from a filename or historical hash alone.
- Rejected: rerunning old workflow #266 as if it tested the new SHA; sending the original prompt again; launching a diagnostic/smoke Kaggle run; using the dirty RKB checkout as a substitute `rkb-comment` test checkout.

### What changed / what did not

- Changed only the three PR source/test files above. No main-branch code, RKB database, Kaggle kernel, VK state, credentials or runtime configuration was modified.
- Derived the retrospective v18 grouping from its exact raw ledger; did not alter the historic receipt.
- Created this worklog because the required root `RKB_COMMENTS_WORKLOG.md` did not exist in the current PR branch (fetch returned 404 and repository search found no file).

### Verification and next action

- PR remote readback of the three changed files: PASS for content identity and wiring.
- Regression test execution: NOT RUN.
- GitHub Actions for the new HEAD: NO RUN / NO COMBINED STATUS.
- Current live Kaggle kernel/run identity: NOT REVERIFIED.
- v18 SQLite bytes in retained output directory: NOT PRESENT at the expected path.
- Next: reconcile the original Task Launcher job and live Kaggle state through the existing DevCoveer RKB launcher; recover and verify the exact v18 SQLite checkpoint bytes; then obtain a real test result for the exact current PR code before any v19 launch. Do not alter the shortlist gate, start a parallel run, merge or deploy.


## 2026-12-24T10:04:41Z — PR description synchronization — window c6ca578c-0638-4f5e-9faa-f9cde5945c10

- **Observation:** PR #1 description still said `6610577...` was the latest tested code and that later commits were documentation-only, although this window had added the unexecuted module/Notebook/test commits `7fd7cb4...`, `440fb66...`, and `e8f45fa...`.
- **Evidence:** Fresh read of PR #1 at head `39f695831f87d3798239aa5475c20d1c70e9d4d7`; fresh `main/RESTORE_CONTEXT.md` blob `9c32fe06328539ecd6e654949b4cffa6259f972f`.
- **Decision:** Updated only the stale "Code, CI and durable handoff" section of the PR description. Preserved all other PR body content. It now distinguishes baseline CI success from the new unexecuted test and links the current worklog, handoff and §13 checkpoint.
- **Changed:** PR metadata body only. No source, Notebook, runtime, VK, SQLite or branch ref changes.
- **Verification:** GitHub update accepted; post-update PR body readback is the next explicit verification.
- **Next:** read back the PR body and this append-only entry; retain lane incomplete pending an actual current-code test, verified v18 checkpoint bytes and the real multi-run acceptance window.


## 2026-12-24T10:05:10Z — PR description remote readback — window c6ca578c-0638-4f5e-9faa-f9cde5945c10

- **Observation:** The PR body update was read back from GitHub after saving.
- **Evidence:** PR #1 remains open/unmerged at code branch head `cfee739c185447f6d3669b4ae45b97d4e9db6b4b`; the body now contains the new untested metric-summary commits, explicitly says the regression test has not been executed, and says prior Actions runs are not evidence for the new change.
- **Decision:** Treat metadata synchronization as complete. Do not equate stored test code or historical CI with a passing current-code test.
- **Changed:** No further PR or source mutation in this verification step.
- **Verification:** PR body readback PASS for all three assertions above; main chronological checkpoint remains present at blob `9c32fe06328539ecd6e654949b4cffa6259f972f`.
- **Next:** preserve the explicit incomplete status until a real current-code test, exact v18 checkpoint recovery, a fresh live kernel reconciliation and the five-run acceptance criteria are proven.


## 2026-12-24T10:05:56.483Z — handoff stale-baseline correction — window c6ca578c-0638-4f5e-9faa-f9cde5945c10

- **Observation:** The live handoff still contained an earlier setup-time statement that later PR changes were documentation-only and listed an obsolete branch HEAD. The PR had since acquired the metric helper, embedded Notebook summary, regression test and append-only documentation updates.
- **Evidence:** Main checkpoint blob `9c32fe06328539ecd6e654949b4cffa6259f972f`; handoff correction commit `07e9cea0f5239007e4abe16f8950699d6c2cdc4d`; PR #1 was read back after description synchronization.
- **Decision:** Preserve setup-time baseline as historical context, but explicitly identify the later code-bearing commits and direct future windows to resolve the live PR/branch HEAD before shared writes.
- **Changed:** Updated only the corresponding live-handoff statements; no source, Notebook, runtime or VK state changed.
- **Verification:** Handoff remote readback is performed after this append.
- **Next:** keep the lane incomplete until the new test actually runs, the exact v18 SQLite bytes are recovered, live kernel state is reconciled, and the five-run acceptance criteria are met.


## 2026-12-24T10:28:19.862Z — v18 run/SQLite readback reconciliation — window 8b671b39-50ec-4ea0-8f22-b21222f6c470

Goal: rkb-comments; lane: comments; chat: https://chatgpt.com/c/6b2cf1bb-f660-83eb-a0b1-76f718a5ffcb

### Observations and evidence

- Re-read the canonical comments handoff, SHORTLIST_GOAL, runbook, project AGENTS, current RKB workspace AGENTS and installed Kaggle warm-debugging skill/references. No code, prompt, routing, budget or test modification was made in this window; the devserver-simplicity prerequisite therefore was not triggered.
- The goal is still active as rkb-comments/comments (20-minute interval). Current job 8b671b39-50ec-4ea0-8f22-b21222f6c470 is sent/started. Previous job c6ca578c-0638-4f5e-9faa-f9cde5945c10 is no longer in the Launcher job registry; chatgpt_reconcile refused because no start/continue job exists. A read-only read-reply ended with no message text and one inaccessible frame. This does not establish whether the original prompt was delivered; it was not resent.
- Current GitHub refs at inspection: main 476dda53388ef9e20abcbb9b392f7f573f9095b1; PR #1 branch chatgpt/restore-kaggle-control-plane-20261222 at 150240624d4404a3296f8be7e43adc0abd6ac5c5. PR #1 remains open/unmerged. Main is two commits ahead of the PR branch and the only changed file is RESTORE_CONTEXT.md (+69 lines, new §13); no source files differ in those two commits. These main additions are being carried into the PR branch before updating its chronological checkpoint.
- The existing DevCoveer RKB launcher receipt (operation sequence 77385, operation op_b535dc8dacc6cdfdeabc5652) reports the existing private kernel zigomaro/rkb-vk-comments-monitor, ID 154177798, current version 18, is_private=true, v18_status=COMPLETE, and no failure message. This is a read of the already-saved operation, not a new Kaggle launch.
- The complete v18 run receipt was read from the exact retained run directory in two bounded ranges. It records inner run rkb-vk-monitor-20261223T233538Z, status=complete, stop_reason=completed, stop_stage=cycle_complete, retry_after_ms=null, and comments_or_posts_sent=false. Metrics include 28 monitored wall sources scanned, 27 new posts, 26 post assessments (7 keep / 5 maybe / 14 exclude, plus 1 deterministic prefilter exclusion), 8 successful crawler source samples out of 10 attempts, 39 crawler sample posts, 32 new profiles, no new communities, 35 physical model requests (34 successes / 1 provider_free_limit), 6 high-confidence candidates (1 rejected), 52 VK requests and no rate limit. crawler_communities_pending_before/after=106/102; crawler_profiles_pending_before/after=253/279. Vision requests/reviews were zero.
- Readback of existing operation op_b880db7c69871b0a86507dba records an independent SQLite inspection of the v18 checkpoint: 872,448 bytes, SHA-256 47fefc0b55bc22afc6b2a7ca9643e7ba783c96d0ffbabca771a74babe6e42364; the latest run row was complete and stored runs.metrics_json exactly equalled the run receipt. Tables read back: posts=42, sources=211, candidate_queue=42, candidate_claims=9, effects=42, runs=10, discovery_hits=448, scan_marks=175, comment_threads=0, comment_replies=0. v15→v18 continuity retained all 36 prior post keys and queue keys (0 missing), added six new keys in each; all 42 effects remained preview/preview_reserved and provider_comment_id count was 0. A current file-metadata probe for the SQLite path is denied by the workspace path guard, so this entry relies on that completed exact readback receipt, not on the metadata probe.
- The apparent 7-versus-6 discrepancy is resolved by existing operation op_50fde8c1a5d64fee934467d2: seven model keep rows were inspected; six have gate_pass_by_source=true and in_preview=true; the seventh, vk:159429355:1558, has media_unverified=true, fails the high-confidence gate and is not in Preview. This matches high_confidence_gate_passed=6 / high_confidence_gate_rejected=1; it is not a lost Preview row.
- v18 predates the newer social-fit implementation: its candidate rows contain no usable social-fit result, and no visual review ran. The later RKB gold-set note (§9.20) already labels post 1497's checked RKB results incidental/unrelated, post 3183 and parts of 503 contextual-only, and 398/124/837 directly supported. These do not change the shortlist contract; they remain downstream review evidence. No unseen attachment was treated as viewed.
- The v18 output manifest contains placeholder empty filename/size/content-type rows and is not used as completeness proof. The actual run receipt, downloaded-file list, status history and independent SQLite readback are the evidence used here. The ordinary directory listing hides the SQLite file and direct file_stat/file_sha256 calls are denied for that path.
- Current-head CI remains unproven: combined status for 150240624d4404a3296f8be7e43adc0abd6ac5c5 is empty. The latest successful Unit tests run in the current branch listing is #51557924566 on older SHA e4b75f76fa33dc866fa0d8ac854310783718f69c; it is not the current branch HEAD and the handoff still marks the new model-usage summary regression test unexecuted.
- The separate regional-knowledge-base workspace remains on main with unrelated dirty tracked changes. It was inspected read-only; no cleanup, code edits, launcher start, kernel stop, new Kaggle run, VK comment/post or merge was performed.

### Interpretation and decision

- v18 kernel completion, receipt metrics, SQLite integrity/continuity and shortlist gate accounting now have recoverable evidence from the prior operation receipts. The 7→6 gate count is expected because one row failed the media-verification condition.
- This does not close UR-027's full manual keep/maybe/exclude/prefilter audit, does not provide pixel-level review of media, and does not satisfy the five-comparable-run, final-five-run backlog or two-consecutive-audited-run criteria. v18 has no social-fit/vision result; the current code path still needs its exact-head test receipt.
- No v19 run or source change is justified before exact current-code CI and the next required candidate/audit review. Do not resend the unavailable c6 prompt or bypass the path guard for SQLite access.

### Next action

- Carry main's §13 into the PR branch RESTORE_CONTEXT without dropping the branch-only §§9.18–9.31; then record this v18 reconciliation in RESTORE_CONTEXT and refresh the live handoff. Trigger/inspect the normal PR unit-test workflow on the resulting exact branch HEAD. Keep goal_done=false.


## 2026-12-24T10:31:29.397Z — owner-directed progress-first launch cycle

- **Window / identity:** interactive owner-directed prompt revision for goal rkb-comments, lane comments; not a scheduled Kaggle execution window.
- **Observation (fact):** the owner reports that scheduled windows are spending too much time on small status/checklist tasks and can complete many windows without a productive Kaggle run. The current goal contract already calls this an execution goal, but its wording still permits separate analysis, test, audit and readiness windows and says to launch only "when ... allow it" without making the next real run the default outcome.
- **Evidence:** owner-provided latest window report; current SHORTLIST_GOAL.md §7 and its phrase "when the provider and kernel state allow it"; current handoff's 20-minute policy; latest v18 / pre-v19 state recorded in the handoff and recent Worklog entries.
- **Interpretation:** the execution prompt is too permissive about preparatory work becoming the deliverable. That can fragment one calibration iteration across many scheduled windows and lose the primary objective: tune or improve the monitor/crawler, run the real workload, debug its metrics and output, then tune again.
- **Decision:** change the operating contract to a progress-first tune → test → real Kaggle run → inspect/debug → tune loop. A window should normally produce one launched and inspected real run; when no code/config change is justified, run the next comparable measurement using the current configuration. Batch tests and launch in the same window where safe. Do not duplicate an active/uncertain run. Permit a no-run window only to remove a specific real blocker or inspect an already active run; do not repeat the same blocker/status investigation in later ticks. If a blocker survives one focused recovery iteration, record the exact failed route/evidence and report blocked/pause rather than continuing status-only windows.
- **Alternatives rejected:** making a code diff every window; launching a smoke/empty run just to create activity; forcing a new Kaggle launch while another run is active/uncertain; adding new scheduler/queue/lock/recovery services; treating CI, documentation or a status read as the product result.
- **Changed:** this decision is being recorded first; the corresponding launch contract is now being updated in SHORTLIST_GOAL.md and the canonical RKB_COMMENTS_HANDOFF.md. No Notebook/source code, Kaggle state, launcher interval, PR merge/deploy or VK state is changed.
- **Verification:** pending remote readback of all three updated documents and confirmation that the goal_ref still points at the same live handoff.
- **Next action:** next rkb-comments/comments window must execute the integrated current-code test + exact v18 checkpoint/kernel reconciliation + v19 run when safe, then inspect the terminal receipt and metrics. It must not split those steps into repeated status-only windows.
