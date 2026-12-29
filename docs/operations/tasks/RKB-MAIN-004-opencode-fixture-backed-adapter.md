## CURRENT OVERRIDE — 2026-12-29T21:56Z — M004 sponsor ACCEPTED as supporting code only

- **Lifecycle: DONE (supporting-code child only).** Sponsor acceptance posted on PR #12 as GitHub comment `8201133218`. This does not close parent RKB-MAIN-002 or the overall comments goal.
- **Exact delivery:** Launcher request `rkb-main004-opencode-native-v2-mayak-20261229-2132-01`; job `24aa43ba-416d-4edb-bc42-6c3b8586e946`; chat `6b342720-40fc-83eb-95bc-2fb5bfaa96a1`; executor claim/change-start Slack `1798580226.069379`; change result `1798580378.982999`; result correction `1798580413.002349`.
- **Accepted commit/PR:** commit/head `b30f61de30f94c252bd37225432c92ee47c5179f`; branch `chatgpt/rkb-main004-opencode-native-v2-20261229`; exclusive selector `handoff:src_d43fefbfb56628404b92abce`; final tracked digest `318aa2452a5a516f3442e75ed9271338c58f8c1b0f8c1f961ed418f4def50223`. PR #12 remains OPEN, non-draft, unmerged: https://github.com/onedayonemasterpiece/rkb-comment/pull/12. No merge/deploy performed.
- **Independent source review:** exactly three authorized paths, no fourth path and no shared CLI edit. Their Git blobs match the exact tested PG Lab v25 source commit `de0bdcca1d06058201bc421ae87733d38f776341`: plugin `b14b43d37b3e885f5b20e80c70c7809213786348`; test `5998bfa8f220d2a847abb308cde03be670aad2c9`; fixture `5ac914f61375b57f5e99d53fb587db961ed3ed9e`.
- **CLI protocol compatibility:** read the exact shared CLI source at PR #6 head `09da12ccf41f67fffe9550505c9f4fe32f023d33`; its blob is `6b3d8db338f70c4cfd0751d0ca2b935998d036ed`. It validates the same `{query, source_ids, invocation_id}` request, emits the initial `type=ready` frame and `rkb.local-search-result.v1` response codec consumed by the plugin.
- **Tests:** assigned-handoff AST syntax check exit 0 (operation `op_618978a1ff0b7fda89927ddc`) and fixture JSON parse exit 0 (`op_dc1d138efe78fed93cab18b6`). The native OpenCode suite was not rerun in DevCoveer; however, the *same three blobs* passed the PG Lab v25 Kaggle OpenCode v2.7.0 focused suite: `python -m unittest discover -s tests/opencode -p test_rkb_search_plugin_v2.py -v`, exit 0, 2 passed / 0 skipped / 43.294s. Mock receipt `ba25bfcd35235d9a69cb6ccbd4db8794f5b20ae2132bf5775d4bc5564600dae9`; live Dataset→PostgreSQL→shared CLI same-turn receipt `d760c931c246312264b11ab1129bdd7532e93d0a98839ad71b82f17daf99876b`. This is supporting adapter evidence, not Main kernel acceptance.
- **PR/base review:** raw GitHub PR metadata at review time: OPEN, non-draft, unmerged, `mergeable=true`, `mergeable_state=clean`; 1 commit ahead / 25 behind current main; merge-base `e75bf8796b817f437ee1410c4a46dfd6c89adfbc`. The three proposed paths are absent from current main; no path overlap. No PR reviews, comments before this sponsor comment, combined commit status checks or Actions runs were returned. Do not merge this PR in this task.
- **Net change / simplicity:** +645 lines across 3 new paths, of which the plugin is +259; 0 deletions. Direct native OpenCode tool → existing shared CLI; no MCP layer, duplicate search engine, CLI copy, new dependency or runtime install, server, controller, auth path or production mock flag.
- **Parent remains BLOCKED / not RUN-READY:** Main kernel `154177798` still has no PG Dataset input and no accepted same-turn result. Latest accepted Main inner run remains `rkb-vk-monitor-20261227T163630Z`, PARTIAL: 20 planned RKB calls / 0 actual / 10 `local_rkb_reader_not_bound`. Keep parent acceptance separate.
- No Main Notebook, Main Kaggle push/run/cancel, PG kernel, Dataset/DB/SQL, provider/controller/credential, ACL, VK, merge or deployment mutation was made in this child. Overall `goal_done=false`.

---

## CURRENT OVERRIDE — 2026-12-29T21:46Z — pin tested source files to commit de0bd, not moving branch tip

- Verified independently by fetching both refs from GitHub:
  - Exact PG Lab v25 source/tested commit: `de0bdcca1d06058201bc421ae87733d38f776341`.
  - The three blobs at that commit exactly match the previously accepted evidence: plugin `b14b43d37b3e885f5b20e80c70c7809213786348`; test `5998bfa8f220d2a847abb308cde03be670aad2c9`; fixture `5ac914f61375b57f5e99d53fb587db961ed3ed9e`.
  - The branch name `chatgpt/rkb-opencode-native-v2-kaggle-20261229` is moving and now contains one additional commit on top of `de0bd...` changing ONLY the fixture to blob `11193881693ad60777df1e085a9045d23f4347eb`. That post-v25 fixture change is not part of the evidence-backed source set.
- Required source selection: read the three exact files from ref `de0bdcca1d06058201bc421ae87733d38f776341` (or verify their resulting Git blobs equal the three exact hashes above). Never copy the current branch tip's changed fixture and label it as v25-tested.
- This correction was sent to the sole active executor in canonical Slack at `1798580425.249049`. The executor remains job `24aa43ba-416d-4edb-bc42-6c3b8586e946` / chat `6b342720-40fc-83eb-95bc-2fb5bfaa96a1`; no duplicate/continuation was sent. Workspace `handoff:src_d43fefbfb56628404b92abce` remains exclusively owned by it.
- Lifecycle remains IN_PROGRESS; no code result, test result, commit or PR from this M004 child has been accepted yet.

---

## CURRENT OVERRIDE — 2026-12-29T21:42Z — M004 executor claimed; IN_PROGRESS on isolated keyed handoff

- **Lifecycle: IN_PROGRESS.** Exact Launcher request `rkb-main004-opencode-native-v2-mayak-20261229-2132-01`; job `24aa43ba-416d-4edb-bc42-6c3b8586e946`; chat `6b342720-40fc-83eb-95bc-2fb5bfaa96a1`; model started `2026-12-29T21:33:32.186Z`. Executor's own `[TASK CLAIM RKB-MAIN-004]` + `[CHANGE START]` are Slack `1798580226.069379`; canonical registry transition to IN_PROGRESS commit `51e5dcb8b5a704333ab9e494f4b014f466d73496`.
- **Exact isolated workspace:** selector `handoff:src_d43fefbfb56628404b92abce`; freshly fetched `origin/main` base and detached HEAD `e75bf8796b817f437ee1410c4a46dfd6c89adfbc`; clean pre-edit state; tracked digest `758c0a4ed88c62a6c6ad60c3062e4b62e15538e371de89e49335accfbf173fa3`; target branch `chatgpt/rkb-main004-opencode-native-v2-20261229`. Use this selector exclusively for every DevCoveer operation. Do not touch the protected root or another handoff.
- **Scope remains exactly three paths and three expected source blobs:** plugin `.opencode/plugins/rkb-search/index.ts` `b14b43d37b3e885f5b20e80c70c7809213786348`; test `tests/opencode/test_rkb_search_plugin_v2.py` `5998bfa8f220d2a847abb308cde03be670aad2c9`; fixture `tests/fixtures/rkb_search_konigsberg.json` `5ac914f61375b57f5e99d53fb587db961ed3ed9e`. Do not copy/edit shared CLI, use MCP, alter the branch wholesale, or edit additional files.
- **Test evidence is pre-existing PG Lab v25 only:** Slack `1798570661.990039`; exact command `python -m unittest discover -s tests/opencode -p test_rkb_search_plugin_v2.py -v`, exit 0, 2 passed / 0 skipped. The authoritative v25 mock receipt SHA-256 in that terminal result is `ba25bfcd35235d9a69cb6ccbd4db8794f5b20ae2132bf5775d4bc5564600dae9`; live receipt SHA-256 `d760c931c246312264b11ab1129bdd7532e93d0a98839ad71b82f17daf99876b`. The executor's CHANGE START transcribed the mock SHA differently (`...bd1dbb...`); retain the authoritative result above and resolve by reading the original receipt/result, not by guessing. Do not repeat PG Lab v25 or claim a new native run.
- **Current action:** executor has started but no source commit / PR / CHANGE RESULT is yet recorded at this override. Reconcile only the exact job; await exact three blob readbacks, lightweight checks, clean Git result and one PR. Sponsor owns independent acceptance; no merge.
- **Parent product boundary:** Main kernel `154177798` remains BLOCKED / not RUN-READY: 20 planned / 0 actual RKB search requests / 10 `local_rkb_reader_not_bound`. PG Lab v25 OpenCode v2.7.0 proof is not Main v2.6.7 same-turn acceptance. No Main Notebook, Main Kaggle, PG Lab, CLI, Dataset, provider, credential, controller, SQL/DB/VK mutation is in this child.
- Overall `goal_done=false`.

---

## CURRENT OVERRIDE — 2026-12-29T21:34Z — exact one-shot DISPATCHED; v25 proof and three-file port

- **Lifecycle: DISPATCHED (not IN_PROGRESS until executor's own claim + CHANGE START).** The previous native-plugin runtime/test-route blocker is resolved for this supporting-code child by an already executed, no-new-install Kaggle OpenCode v2.7.0 route. Prior M004 job `583f8acb-d22e-4adb-85fa-19bc7157ca92` remains terminal pre-edit BLOCKED and must not be retried. Exactly one corrected one-shot has been dispatched below; reconcile only that job.
- **Exact positive runtime/test proof:** PG Steward's terminal, same-version PG Lab v25 result is Slack `1798570661.990039`. Kernel `155273942`, Notebook SHA-256 `f590a0732f3a2149e99a724b57b4c6355990a034388b8f933091b847a3af3bf3`; OpenCode `v2.7.0`, model `opencode/big-pickle`, provider_cost=0. The native OpenCode mock same-turn test and live Dataset→PostgreSQL→shared CLI same-turn test both report `passed`. Exact command: `python -m unittest discover -s tests/opencode -p test_rkb_search_plugin_v2.py -v` — exit 0, 2 passed, 0 skipped, 43.294s. Mock receipt SHA-256 `ba25bfcd35235d9a69cb6ccbd4db8794f5b20ae2132bf5775d4bc5564600dae9`; live receipt SHA-256 `d760c931c246312264b11ab1129bdd7532e93d0a98839ad71b82f17daf99876b`. This is the already-existing supported native-tool test route; do not repeat or mutate PG Lab v25.
- **Exact tested source candidate:** branch `chatgpt/rkb-opencode-native-v2-kaggle-20261229` @ `de0bdcca1d06058201bc421ae87733d38f776341`. Candidate blobs: plugin `.opencode/plugins/rkb-search/index.ts` `b14b43d37b3e885f5b20e80c70c7809213786348`; focused test `tests/opencode/test_rkb_search_plugin_v2.py` `5998bfa8f220d2a847abb308cde03be670aad2c9`; fixture `tests/fixtures/rkb_search_konigsberg.json` `5ac914f61375b57f5e99d53fb587db961ed3ed9e`. The plugin SHA-256 in the v25 receipt is `4569a4422151df1b8caa471bcedd84c400d303badc734424363a9c4e11682046`.
- **Current-main compatibility / no wholesale merge:** fresh `origin/main=0ed591b752797375e2712f51d44f09bbbe1b0e5b` observed at 2026-12-29T21:30:11.449852Z. GitHub compare current main→candidate is DIVERGED (8 ahead / 130 behind; merge base `6977fd5197b55ef29338aae5d9547c3c04d9594b`) and shows exactly the three added paths listed above. Do not merge/cherry-pick the 130-behind branch wholesale. Create an isolated current-main handoff and transplant only these three exact files, byte-identical. The candidate branch does **not** contain `scripts/production/rkb_pg_search_cli.py`; that CLI remains PG-owned and must not be copied, forked or edited by this child.
- **OpenCode version caveat:** earlier compatibility review at Slack `1798570551.878109` checked the V2 `Plugin.define` / `ctx.tool.transform` API against OpenCode 2.6.7 package types. The v25 actual runtime test used OpenCode 2.7.0. That supports the adapter child, but does not prove a live Main v2.6.7 same-turn result.
- **Executor outcome:** port only the three byte-identical tested files into a fresh branch based on a freshly fetched exact `origin/main`; open a reviewable PR, do not merge. Use the existing keyed Source Handoff route: unique `chatgpt_start.request_id` as `workspace_key` to `stage_source_handoff`, then use only the returned `handoff:<id>` selector for all DevCoveer operations. Live schema digest `46bca1e5b9259fc33ae87529ae43673dd5a73393a53b441920f845f9db996546` confirms `workspace_key`; no native `task_ref` is needed. Never edit the protected root.
- **Tests / scope:** the exact candidate already passed the focused native discovery/mock/live test above. Verify the three Git blob SHAs after port and run only lightweight Python syntax/static checks available in DevCoveer; its project binding still has no registered OpenCode/Node/Bun runtime, so do not claim a new DevCoveer native runtime test, install anything, or mark skipped tests as passed. Do not rerun the PG Lab kernel or fetch Dataset bytes. The executor must post its own `[TASK CLAIM RKB-MAIN-004]` and `[CHANGE START]` before edits, then `[CHANGE RESULT]` with commit/head, exact three paths, diff, test operation and PR readback.
- **Simplicity:** people consuming Main triage need historical/regional evidence on relevant turns; previous Main same-run had 20 planned RKB requests / 0 actual / 10 `local_rkb_reader_not_bound`. Root defect is missing native tool registration. Reuse the already-tested plugin/fixture/test; add no CLI copy, MCP, alternate transport, runtime/dependency, service, network listener, queue, retry, cache, persistent state, controller or production mock flag.
- **Main product state remains BLOCKED / not RUN-READY.** Main kernel `154177798` still has no changed candidate/launch-intent or accepted same-turn result. The child does not change the Main Notebook, push/run a kernel, start PostgreSQL, alter Dataset/database, call providers, change credentials/controller/ACL, write to VK, merge a PR or deploy. Global Driver retains sponsor integration and Main runtime acceptance. Overall `goal_done=false`.


## Exact one-shot dispatch receipt — 2026-12-29T21:33Z

- Registry lifecycle: DISPATCHED; do not mark IN_PROGRESS until the receiving executor posts its own [TASK CLAIM RKB-MAIN-004] and [CHANGE START] in the canonical Slack thread.
- request_id: rkb-main004-opencode-native-v2-mayak-20261229-2132-01
- job_id: 24aa43ba-416d-4edb-bc42-6c3b8586e946
- device: Маяк / desktop
- delivery: SENT; model_status=started; execution=started
- model_started_at: 2026-12-29T21:33:32.186Z
- chat: 6b342720-40fc-83eb-95bc-2fb5bfaa96a1
- Exact prompt scope: fetch the then-current rkb-comment/origin/main, allocate one keyed Source Handoff using this exact request_id, transplant only the three tested plugin/test/fixture blobs, open a Draft PR; no merge/Notebook/Kaggle/provider actions.
- Last owner remote-head read before this dispatch: rkb-comment/origin/main=c5b35e7c6c56e6055d4bdaf156ad5f9a9a337d31; local tracking is stale. Treat this as a reference only and fetch the fresh authoritative remote SHA again before staging. Do not use the older 0ed591b... or 76ed288... snapshots as a fixed base.
- No task-specific claim or source change is yet observed. Do not dispatch, replay with a new request_id, or write a competing workspace. Reconcile this exact chat/job first.

---

## CURRENT OVERRIDE — 2026-12-29T21:31Z — exact runtime access boundary updated after keyed-workspace deployment

- The Launcher workspace issue is DONE and live: DevCoveer PR #195 merged at `aa3d450a7199a524a3cad7c39f772f0ce7dc3ab8`; canonical runtime deployed; live Direct Ops schema `46bca1e5b9259fc33ae87529ae43673dd5a73393a53b441920f845f9db996546` accepts `workspace_key`. Use a unique request_id + returned `handoff:<id>`; no native task_ref is required for Launcher jobs.
- Latest RKB current-main read: `76ed2888aa9c886b1b439798d998204ef196e124`. Any Main source task must use its own fresh exact-base keyed handoff; old `src_bec...` is stale and protected root remains untouched.
- **Additional read-only access evidence:** Kaggle connector `get_notebook_info(userName=zigomaro,kernelSlug=rkb-vk-comments-monitor)` returned exact denial `Permission 'kernels.get' was denied`. No write, run, cancel or download was attempted. This denial is an external connector permission boundary, not evidence that the OpenCode runtime is absent; do not bypass it or use an unauthorized alternate account.
- Existing same-run Main evidence remains: 20 planned RKB queries, 0 actual RKB search requests, 10 `local_rkb_reader_not_bound` audit rows. Main kernel 154177798 is BLOCKED/not RUN-READY.
- The remaining discriminator must use a supported, authorized, no-install route to inspect the actual Kaggle Notebook's existing OpenCode v2.6.7 plugin discovery/test capability, or have the owner grant the appropriate read-only Kaggle metadata access. DevCoveer project-scoped Node/Bun/OpenCode probes previously returned target_denied; do not install dependencies, add a second runtime, or substitute MCP. Product architecture remains direct native OpenCode custom tool/plugin → shared RKB CLI → real correlated same-turn passage/source IDs.
- The workspace/tooling problem is not an outstanding blocker; keep it closed. No task retry or no-op Notebook push/run based solely on metadata denial.

## CURRENT OVERRIDE — 2026-12-29T21:29Z — Launcher workspace is live; preserve separate native plugin capability boundary

- **No native task_ref is needed.** ChatGPT Launcher executor uses the deployed keyed Source Handoff: unique `workspace_key=chatgpt_start.request_id`, then exact returned `handoff:<id>` for all DevCoveer operations. PR #195 merged to `codex-devcoveer-mcp/main` at `aa3d450a7199a524a3cad7c39f772f0ce7dc3ab8`; production runtime rebuilt and tunnel restarted. Live schema digest `46bca1e5b9259fc33ae87529ae43673dd5a73393a53b441920f845f9db996546`.
- **Fresh exact RKB main:** `76ed2888aa9c886b1b439798d998204ef196e124` at latest owner read. Any future M004 attempt must allocate a fresh exclusive keyed handoff from that current SHA. Do not use prior Main `src_bec...`, PG-008's workspace or protected canonical checkout.
- **Previous M004 job** `583f8acb-d22e-4adb-85fa-19bc7157ca92` remains terminal pre-edit BLOCKED and is preserved; do not retry that job.
- **Current M004 disposition remains BLOCKED only on the separate native OpenCode plugin/test capability.** DevCoveer project inventory for `rkb-comment` did not expose a supported no-install OpenCode/Bun/Node plugin test runtime; this is a tooling-binding limitation, not proof the Kaggle Main OpenCode v2.6.7 runtime is absent. Do not install packages/runtimes and do not substitute MCP. Follow the direct native caller architecture and prove the exact existing OpenCode plugin discovery + CLI child contract using an already-supported route.
- Main kernel 154177798 remains not RUN-READY: 20 planned RKB requests / 0 actual requests / 10 local_rkb_reader_not_bound; real same-turn passage/source evidence is still required.

---

## CURRENT EXECUTION OVERRIDE — RKB-MAIN-004 — 2026-12-29T21:08Z — BLOCKED on native plugin test runtime; checkout blocker superseded

- **Lifecycle / prior attempt:** `BLOCKED`. Last corrected M004 one-shot request `rkb-main004-direct-native-tool-mayak-20261229T1744Z-657dbcc7`, job `583f8acb-d22e-4adb-85fa-19bc7157ca92`, chat `6b33f1b3-7598-83eb-aff4-bfea52392257`; model terminal `blocked` at 17:48:23.699Z. No [TASK CLAIM RKB-MAIN-004] / [CHANGE START], no edits, branches or tests. Preserve this attempt; do not retry it.
- **Fresh exact source base:** DevCoveer `project="rkb-comment"` probe at 2026-12-29T21:05:12Z read `origin/main=0ed1d2f0cd0af94ae72ed0977079bfe80effc38d`. Local tracking ref was stale at `0019df902d0754ca7d1b93a9b7097cc3bd1d227a`. The protected root remains historical M004 branch `chatgpt/rkb-main004-opencode-fixture-backed-adapter-20261229` @ `fade449786267f5f3a89d6b2dc627755f3076991`, tracked digest `968b30822826767a1e2667e714045270efa16a4147f60468d6586e872e0f0930`, with many pre-existing untracked runtime/readback artifacts. Do not edit/switch/clean/stash this root.
- **Workspace blocker superseded:** live Direct Ops `describe` at 21:05 confirms legacy `stage_source_handoff` is available under schema digest `ab20b3a8fe0f7527dc5ebda9a45ec57e9e25f5055e05da5b450e45934ed65d18`; `workspace_key` is not present. Missing native `task_ref` is not a Launcher blocker. Once all implementation preflight requirements are satisfied, fetch the exact fresh current `origin/main`, stage a SHA-pinned empty-patch handoff, and use only its returned `handoff:<id>` selector for every probe/read/write/test/Git operation. Assign that base-only handoff exclusively to this task. Do not pass `workspace_key` until the live schema proves it deployed. Do not use Main's old `src_bec89298abbabd4f6a2058b4` or PG-008's exclusive `src_d411afe52b1c1caa2334b269`.
- **Current exact local capability blocker:** fresh host inventory/probes at `2026-12-29T21:07:15.811697Z` for `rkb-comment` report `host_binding=false`, with services/logs/roots/health/runtimes/runtime_files/host_files/config_presence all empty. Exact runtime probes for `node`, `bun`, and `opencode` each return `status=denied`, `error.type=target_denied`, `runtime is not registered`. The actual OpenCode plugin API/version and a no-install focused test invocation cannot be read from this DevCoveer project scope today. Default-main Contents reads returned 404 for `.opencode/plugins/rkb-search/index.ts`, `tests/opencode/test_rkb_search_plugin_v2.py`, `tests/fixtures/rkb_search_konigsberg.json` and `scripts/production/rkb_pg_search_cli.py`; none is present in current main.
- **Architecture / intended change remains direct-native only:** the model invokes a native OpenCode custom tool discovered from `.opencode/plugins/rkb-search/index.ts`; the handler invokes the existing shared provider-neutral RKB CLI directly and returns the correlated result to that same model turn. Do not insert MCP/MCPServer, HTTP, sidecar or alternate transport. Keep the CLI protocol exactly `{query, source_ids, invocation_id}`; preserve source/fixture provenance and return real passage/source IDs. The historical PR #7 MCP prototype remains the wrong boundary; do not extend or merge it.
- **Distinguishing test:** exercise native tool registration/discovery and execution while faking only the CLI child-process boundary; assert the exact three-field JSONL request, invocation correlation and fixture-backed passage/source result returned to the same call. The test must use an existing installed/supported OpenCode plugin runtime/API and existing no-install invocation. No test can be claimed before it is actually run.
- **Simplicity / user evidence:** Main triage/review consumers need historical/regional source evidence on relevant turns; accepted same-run evidence has 20 planned RKB queries, 0 actual searches and 10 `local_rkb_reader_not_bound` audit rows. Root is missing native tool registration. Do not add a package manager/dependency/runtime install, MCP protocol, second retrieval engine, production mock flag, service, network listener, queue, retry, cache, persistent state, controller or auth path.
- **Dispatch condition:** task remains `BLOCKED`; do not update it to READY or launch a one-shot until the runtime/API + exact no-install focused-test path is positively available. At that point refresh main and the handoff, perform the existing registry CAS by updating the current Launcher field to `DISPATCH_INTENT request_id=<unique> creator=<window/job>`, then only the CAS winner calls one desktop/Маяк `chatgpt_start` with that request_id. Require exact SENT/model-start plus executor's own [TASK CLAIM RKB-MAIN-004] and [CHANGE START] before IN_PROGRESS.
- **Forbidden for this task:** no Node/Bun/OpenCode install or upgrade, new packages, MCP fallback, PG/FIOO/PG-008 workspaces, Main notebook/Kaggle push/run, provider calls, raw secrets, controller/ACL changes, SQL/DB/Dataset/VK mutation, PR merge or deployment. Devserver simplicity skill read from `codex-devcoveer-mcp` main, SHA `dbc6271eecf2ba12a261bdcf6f009424cc432412`; no code edit/test/dispatch was made in this window. Overall `goal_done=false`.
- **Required external unblock:** DevCoveer host/runtime or execution-image owner exposes the already-installed supported OpenCode plugin runtime/API, exact version and existing no-install test command to `rkb-comment`, or demonstrates an existing compatible no-install test route. After that, continue with one isolated exact-current-main task; do not repeat old attempts or treat Kaggle provider COMPLETE as source-backed acceptance.

---

## CURRENT EXECUTION OVERRIDE — RKB-MAIN-004 — 2026-12-29T17:48Z — terminal pre-edit BLOCKED on native runtime and task-addressable checkout

- **Lifecycle:** BLOCKED. Corrected desktop-only one-shot request rkb-main004-direct-native-tool-mayak-20261229T1744Z-657dbcc7; Launcher job 583f8acb-d22e-4adb-85fa-19bc7157ca92; chat 6b33f1b3-7598-83eb-aff4-bfea52392257; delivered SENT to Маяк/desktop; model started 2026-12-29T17:45:34.774Z; terminal model_status=blocked at 2026-12-29T17:48:23.699Z. Executor CHANGE RESULT BLOCKED pre-edit is Slack 1798566472.703639; its SHA-attribution correction is Slack 1798566500.997139. No [TASK CLAIM RKB-MAIN-004] or [CHANGE START] was posted because preflight failed before any edit.
- **Fresh current-main correction:** At 2026-12-29T17:46:21.973452Z, the actual DevCoveer origin/main and GitHub readback were both 1cb931268541dbd4ed8b940cbe10e4c28de1f993; an initial executor message incorrectly attributed the later SHA to that earlier read. A new complete project probe at 2026-12-29T17:48:07.557720Z independently read DevCoveer origin/main and GitHub refs/heads/main as ff7c53fec985e42c9b61d91f3e1ec732da381988. The complete worktree inventory had no checkout at that current main SHA. This timestamp/SHA correction is explicit; do not repeat the earlier attribution.
- **Native runtime boundary:** Exact project resolution: rkb-comment → /home/dev/projects/rkb-comment; observed host_binding=false, binding_inherited=false. Host inventory returned empty services/logs/roots/health/runtimes/runtime_files/host_files/config_presence. Exact runtime(node) and runtime(opencode) probes at 2026-12-29T17:46:23.940208Z and .940241Z each returned status=denied, error.type=target_denied, message runtime is not registered. Thus installed OpenCode build, native package exports/API version and supported focused-test invocation could not be inspected through this binding; those specifics remain UNKNOWN, not globally absent.
- **Safe worktree boundary:** The only resolved project root remains /home/dev/projects/rkb-comment, branch chatgpt/rkb-main004-opencode-fixture-backed-adapter-20261229 @ fade449786267f5f3a89d6b2dc627755f3076991, tracked workspace digest 968b30822846767a1e2667e714045270efa16a4147f60468d6586e872e0f0930, staged/unstaged tracked paths empty but 57 pre-existing untracked evidence artifacts. This checkout is explicitly forbidden for M004 edits. The complete worktree inventory contains no clean task-addressable checkout at ff7c53...; other listed worktrees are unrelated historical heads or detached handoffs at older bases. The managed-worktree API requires a native Codex task binding; this ChatGPT Launcher chat has no such native task UUID/work_id and is not a valid selector. No adopt/create/switch/cleanup or substitute workspace attempt was made.
- **Disposition:** BLOCKED before edits. Zero source/config/test edits; zero branches/commits/PR changes from this executor; focused test not run (0); candidate plugin/fixture/test paths untouched; shared CLI and PG worktree untouched. No provider, Kaggle/Notebook, DB/Dataset/VK, credential/controller or ACL action.
- **Required owner capabilities / next action:** (1) DevCoveer host/runtime administrator or execution-image owner exposes the already-installed supported project-scoped Node/OpenCode runtime and exact native plugin package/API/version plus a usable existing focused-test invocation. (2) DevCoveer worktree/project-tools owner exposes a supported ChatGPT-executor task-addressable clean isolated write checkout at the then-current main SHA (freshly resolve the then-current default main immediately before any future preflight; do not reuse ff7 or any historical record commit). After both are positively available, a future authorized window re-runs preflight against the then-current main; preserve every prior attempt/job/worktree. Do not retry this completed job, use MCP, install packages, write to the historical dirty root, or claim implementation acceptance.
- **Devserver-simplicity:** Main triage/review consumers need historical/regional source evidence on every relevant triage turn; accepted Main v37 had zero model-originated RKB tool calls/passages; root is unavailable project-scoped native runtime and therefore no native tool discovery. The cheapest distinguishing test remains native tool discovery → exact three-field CLI request → correlated fixture-backed passage/source result returned to the same call. It was not run because native runtime and safe write target were both denied.
- **Next sponsor:** Global Driver retains integration accountability. Task remains BLOCKED; only the two exact owner-controlled capabilities above unblock another preflight. Overall goal_done=false.

---

## PREVIOUS EXECUTION OVERRIDE — RKB-MAIN-004 — 2026-12-29T12:27Z — managed-worktree service fix deployed; native runtime remains blocked

- Current task disposition remains **BLOCKED before edits**. Main kernel `154177798` last authoritative official Kaggle CLI state is terminal COMPLETE; latest identified inner run `rkb-vk-monitor-20261227T163630Z`. The run's OpenCode `v2.6.7` was `clean_signed_out`; no API key was supplied and no pre-existing auth file was found in that exact run's evidence. No accepted changed Notebook candidate/launch-intent or real same-turn Dataset-backed RKB CLI passage/source evidence exists.
- **Fresh native-runtime blocker:** DevCoveer project-scoped inventory for `rkb-comment` at 12:26:36Z is complete and reports `host_binding=false`, `runtimes=[]` and no registered services/logs/roots/health/runtime files/host files/config-presence bindings. Fresh `runtime(node)` and `runtime(opencode)` reads at 12:27:29–12:27:31Z are each denied as `target_denied: runtime is not registered`. Exact OpenCode build, plugin API/version and focused native-tool test invocation are still unavailable in this project context. Do not install or add packages.
- **Owner correction — managed worktrees:** the DevCoveer blocker that previously caused `managed_worktree(create)` to derive a task from the wrong shared-checkout HEAD has been corrected and deployed (Slack `1798546825.953889`): PR #194 merged to DevCoveer `main` at `74b61b11f1c94673c465352c064d3deed8d95056`; CI run `52515739889` passed; production runtime rebuilt and `/readyz` returned HTTP 200; installed `runtime/native_managed_worktrees.py` SHA-256 `27fd5ed429afa85730c521d40cb9fb9f5b202409011432139218eb05d83a4ac8`. Current operation schema requires the actual current native-thread `task_ref`, bound `work_id`, and optionally exact `expected_branch`/`expected_head`. It now resolves/fetches the advertised remote default branch rather than deriving the task base from a stale feature checkout.
- **Positive-path limitation:** production evidence so far is the fail-closed negative-path smoke for a nonexistent native UUID (`task_unverified` before receipt/tree creation). A positive create on an actual RKB task is not yet proven. This recurring ChatGPT window has DevCoveer work context `work_498195ec8ab511e866fc379e`, but no native Codex task UUID usable as `task_ref`; it did not attempt a fake ID or touch historical/retired worktrees. Reuse a future real task-bound create receipt if an independent PG-006 executor exercises it, but do not assume success before readback.
- The old blocker B is therefore improved at the service level but its RKB positive proof remains UNKNOWN. The live actionable blocker is still the unavailable native Node/OpenCode runtime (and the separate existing authorized Main Kaggle auth/profile route). Host/runtime admin or execution-image owner must expose the already-installed supported Node/OpenCode plugin runtime with exact build/API/version/test invocation; Main Kaggle profile owner must expose the existing authorized route inside kernel `154177798` without disclosing credentials.
- Keep this task BLOCKED; once those owner-controlled bindings exist, refresh current main and use a new desktop-only one-shot for direct native OpenCode custom-tool → existing shared RKB CLI → same-turn source-backed result. No MCP, installation, new key, CLI fork, old PR #7 MCP prototype, PG write-scope overlap, DB/Dataset/VK mutation, PR merge or deployment.
- Preserved old attempt `43b6a48d-4158-49ab-8354-fc7100c8f089` remains terminal pre-edit BLOCKED; no retry or claim that its result became successful. Existing Main root/untracked readbacks are preserved.

---

## CURRENT EXECUTION OVERRIDE — RKB-MAIN-004 — 2026-12-29T09:29Z — one-shot terminal PRE-FLIGHT BLOCKED before edits

- Current disposition: **BLOCKED**. Exact corrected dispatch request `rkb-main004-direct-native-tool-mayak-20261229T0923Z`, job `43b6a48d-4158-49ab-8354-fc7100c8f089`, device Маяк/desktop, chat `6b337c94-fab0-83eb-be0e-5863074a9cbd`. Model terminal `model_status=blocked` at `2026-12-29T09:29:45.990Z`. Full child preflight report in canonical Slack thread at `1798536578.077919`; sponsor owner action request at `1798536606.747199`.
- Canonical readback: requested base `a211cc5382d9f0ef7b285f079a982e7914811a0f` is an ancestor of current `main` `262eb7b587c2bdb9bddac1b42ef74567230c3777` (2 ahead / 0 behind, changed paths are only task index and this packet). PR #6 CLI branch/head `chatgpt/rkb-pg-cli-source-main-20261229` / `9c8c9a4f1dcce21875135d67cdfe8fe6883e375b`; CLI source blob `6b3d8db338f70c4cfd0751d0ca2b935998d036ed`. Provider-neutral request is exactly `{query, source_ids, invocation_id}`, UUID correlation, response codec `rkb.local-search-result.v1`, with snapshot/query SHA and passage/source IDs, locator, source provenance, body and bibliography. No PG worktree was accessed or changed.
- **Blocker A — native runtime not exposed:** `rkb-comment` host reports `host_binding=false`. Separate host runtime catalog exposes only `bridge_python` and `mcp_package`; `opencode` and `node` probes both return `target_denied: runtime is not registered`. A global OpenCode systemd service (active) does not establish a project-scoped native plugin runtime. Exact `@opencode-ai/plugin` exports/version and a supported native focused-test invocation remain UNKNOWN. The Python `mcp_package` runtime is not a native OpenCode custom-tool runtime and was not substituted.
- **Blocker B — no safe addressable clean worktree at the exact base:** `find_projects` resolves `/home/dev/projects/rkb-comment`, whose current checkout is the historical branch `chatgpt/rkb-main004-opencode-fixture-backed-adapter-20261229` at `fade449786267f5f3a89d6b2dc627755f3076991`, not an allowed write target. It contains six untracked `.rkb-main-readback-52928616/*` evidence artifacts; all were preserved. Tracked digest `968b30822846767a1e2667e714045270efa16a4147f60468d6586e872e0f0930`. No listed managed worktree is pinned at requested base `a211cc5382d9f0ef7b285f079a982e7914811a0f`. Current `managed_worktree` schema has no `base_ref`/`base_sha`; a previous PG-006 create with requested branch/head produced the wrong branch/head. Therefore this attempt did not call create/adopt/switch/clean or mutate any checkout.
- **Required owner-managed unblock:** (1) DevCoveer host/runtime administrator or execution-image owner exposes/registers an already-installed native OpenCode custom-plugin runtime and Node/plugin module resolution for `rkb-comment`, with exact OpenCode build, `@opencode-ai/plugin` exports/version, and existing focused-test invocation. (2) DevCoveer managed-worktree/project-resolver owner provides a supported task-addressable clean isolated checkout route that accepts/enforces exact base SHA `a211cc5382d9f0ef7b285f079a982e7914811a0f`, preserving dirty/untracked worktrees. Owner requests posted in canonical Slack at `1798536606.747199`.
- **Executor disposition:** stopped before edits. No `[TASK CLAIM RKB-MAIN-004]` or `[CHANGE START]` because preflight failed; no source files changed, branch/worktree created, tests run, commit, PR, Notebook/Kaggle action or provider call. No MCP, installation, CLI copy/fork, credentials, controller/ACL, SQL/DB/Dataset/VK mutation, PR merge or deployment. Keep task BLOCKED until those exact capabilities are exposed; then perform read-only verification and create a fresh distinct one-shot, preserving this attempt and all prior attempt IDs. Overall goal remains incomplete.

---

## CURRENT ONE-SHOT DISPATCH — 2026-12-29T09:24:51Z — DISPATCHED

- request_id: `rkb-main004-direct-native-tool-mayak-20261229T0923Z`
- job_id: `43b6a48d-4158-49ab-8354-fc7100c8f089`
- device: Маяк (`desktop`)
- initial delivery: `queued`; `execution=not_started`; `chat_id=null`; `chat_url=null`.
- This exact distinct attempt was created by recurring-goal window `9d144aa5-cfa8-4c43-8e7a-f5b933ada2b6` after the READY packet/index transition. Reconcile this job only. Do not retry, continue, or create another M004 executor while this delivery is queued/claimed/sent/uncertain/needs_review.
- Task remains `DISPATCHED`. Move to `IN_PROGRESS` only after exact delivery/model start and executor's own `[TASK CLAIM RKB-MAIN-004]` in the canonical Slack thread. Sponsor remains accountable for integration and acceptance.

---

## CURRENT OWNER OVERRIDE — 2026-12-29T09:23Z — READY for a fresh desktop-only direct-native attempt

This is the current task lifecycle disposition from the latest top-level owner override in `IMPLEMENTATION_TASKS.md`. It supersedes the older BLOCKED lifecycle summary below for dispatch eligibility only; it does not claim that runtime preflight, implementation or acceptance has passed.

- **Current status: READY.** The current recurring-goal window must create exactly one fresh task-specific one-shot on `device_id="desktop"` (Маяк), with request ID `rkb-main004-direct-native-tool-mayak-20261229T0923Z`. The current window is the creator/sponsor and must not self-execute.
- Preserve prior attempts. Mayak job `4c8cd194-a64b-4248-9945-1f732c61d512` / request `rkb-main004-direct-native-tool-mayak-20261229-001` is terminal pre-edit BLOCKED; no source write or test occurred. The later misrouted request `rkb-main004-owner-unblock-parallel-20261229-8f32d2c1` / job `1afed30c-a410-4d7e-83f1-cc89c8ed4e6f` targeted Фрегат and is invalid for RKB execution; do not claim, continue or execute it. A Launcher lookup for that job now returns `Job not found`, which is attempt-level UNKNOWN only and does not reserve M004.
- **Architecture is direct native OpenCode tool → shared RKB CLI.** The model must discover and invoke a native OpenCode custom tool/plugin whose handler calls the existing provider-neutral CLI directly and returns the correlated fixture-backed result to that same model turn. Do not insert MCP, MCPServer, MCP stdio, another protocol wrapper, HTTP, or a sidecar server. This current owner architecture supersedes all lower historical MCP-prototype instructions in this packet.
- The adapter belongs in `onedayonemasterpiece/rkb-comment`; the shared CLI remains a read-only dependency at `scripts/production/rkb_pg_search_cli.py` from PR #6. Do not copy, fork, rewrite or edit that CLI, merge PR #6, or touch PG Steward's worktree.
- Candidate adapter path: `.opencode/plugins/rkb-search/index.ts`. Preserve the source-backed golden fixture in `tests/fixtures/rkb_search_konigsberg.json` and add the smallest existing-tooling test for native registration/execution while faking only the CLI child-process boundary. The distinguishing assertion is native tool discovery → exact provider-neutral `query/source_ids/invocation_id` CLI request → correlated fixture passage/source result returned to the same tool call. Use only a runtime and test invocation already installed and supported in the exact task environment.
- **Read-only preflight comes first.** Verify the current `rkb-comment` main baseline, clean isolated write target, registered native OpenCode runtime and exact installed plugin API/version/test invocation. Do not use the historical PR #7 MCP branch, the old Main-004 checkout, a wrong-head managed worktree, or any unrelated dirty worktree. If the required native runtime is not actually available, stop before edits and report the exact capability probe and the owner-controlled exposure needed; do not install Node/Bun/OpenCode, add packages, use MCP as fallback, or claim implementation acceptance.
- Simplicity answers: the Main triage model needs regional/historical evidence on each relevant turn; observed Main /37 recorded zero model-originated RKB calls and zero passage/source results; root component is missing native tool registration. One distinguishing test is the native tool → direct CLI → same-turn correlated fixture result. Deliberately add no second protocol, package manager, dependency, service, network listener, queue, retry, cache, persistent state, controller or production mock flag.
- No local PostgreSQL/BGE or Dataset blob download; no Kaggle/Notebook/kernel action; no provider inference or credential access; no SQL/DB/Dataset/VK write; no PR merge/deploy. Before any source edit, executor posts its own `[TASK CLAIM RKB-MAIN-004]` and `[CHANGE START]` to the canonical Slack thread. Sponsor acceptance requires exact diff/SHAs, focused test operation and `[CHANGE RESULT]`; mock fixture success is not live Dataset-backed product acceptance.

---

## CURRENT EXECUTION OVERRIDE — RKB-MAIN-004 — one-shot pre-edit BLOCKED — 2026-12-29

- Exact corrected one-shot request: rkb-main004-direct-native-tool-mayak-20261229-001; job 4c8cd194-a64b-4248-9ea3-1f732c61d512; device Маяк/desktop.
- Delivery SENT 2026-12-29T00:14:55.438Z; model started 2026-12-29T00:15:11.393Z; task claim [TASK CLAIM RKB-MAIN-004] Slack 1798503372.920039; terminal model_status=blocked at 2026-12-29T00:20:44.440Z.
- CHANGE START Slack 1798503621.266639; CHANGE RESULT Slack 1798503641.846759.
- Disposition: BLOCKED before edits. No source edits, branch/worktree creation, commit, test or provider call. Changed paths 0; net diff +0/-0; focused test 0 executed.
- Exact preflight: DevCoveer host inventory returned runtimes=[]; node, bun, opencode probes each returned target_denied / runtime is not registered. The installed OpenCode build and bundled @opencode/plugin version cannot be inspected; native-plugin test invocation cannot be determined. Official documentation supports the native plugin API pattern but does not prove an installed runtime exists.
- The only inspected /home/dev/projects/rkb-comment checkout is clean but remains the preserved old PR #7 MCP branch, HEAD fade449786267f5f3a89d6b2dc627755f3076991; it is not an edit target. Fresh origin/main at preflight was 43493a361ed5760e11c1b1b616ea22bee30549bc. No separate clean M004 task worktree from that main existed; no new worktree/branch was created.
- Shared CLI scripts/production/rkb_pg_search_cli.py remains absent from current main and exists only on open draft PR #6; do not copy/fork it, merge PR #6, or extend MCP. Owner architecture remains one shared CLI and three direct native callers, no MCP.
- Exact unblock owner/action: DevCoveer host/runtime administrator or owner controlling the execution image must expose/register an already-installed supported Node + OpenCode plugin runtime to this project and provide the exact OpenCode build, @opencode/plugin version and existing test command. No runtime installation or package-manager change is authorized by this task.
- After that capability exists, refresh current main and the isolated workspace, then create a fresh clean branch/worktree and continue this same problem through a new task-specific one-shot. Do not retry job 4c8cd194-a64b-4248-9ea3-1f732c61d512, edit/reuse the PR #7 branch, substitute MCP, or claim acceptance before native discovery → direct CLI request → same-call correlated fixture passage/source result is tested.
- Overall product goal remains enabled and goal_done=false.

---

## CURRENT OWNER ARCHITECTURE OVERRIDE — 2026-12-29 — direct native OpenCode tool; no MCP

This section supersedes every lower section that describes an MCP server, MCP stdio transport, MCP SDK, MCP session, or MCP adapter as the implementation target.

**Required architecture:** the OpenCode model invokes a native OpenCode custom tool/plugin. That tool's execute handler invokes the existing provider-neutral RKB CLI directly as a local child process (or other already-supported direct CLI invocation) and returns the CLI response to the same OpenCode model turn. Do not insert a Python MCP server or any MCP protocol/lifecycle between OpenCode and the CLI.

**Product reason / observed defect:** Main v37 recorded zero model-originated RKB tool calls and zero returned passages/source IDs. The missing component is discoverable native OpenCode tool registration connected to the shared CLI. MCP is not required by the owner and adds a second server/transport lifecycle without product value.

**Target implementation and test scope:**
1. Add the smallest native OpenCode custom tool/plugin in the product repository, preferably under `.opencode/plugins/rkb-search/index.ts` following the supported OpenCode plugin API, after verifying the exact API/version and runtime available in the target OpenCode environment.
2. It must invoke the existing `scripts/production/rkb_pg_search_cli.py` from PR #6 directly; do not copy, fork, modify or wrap it in another protocol server.
3. Reuse `tests/fixtures/rkb_search_konigsberg.json` if its provenance limitations remain explicit. Add a focused test that exercises native tool registration/execution with only the CLI process boundary faked, asserts the exact three-field JSONL contract (`query`, `source_ids`, `invocation_id`), and proves the matching fixture-backed passage/source result returns to that tool call.
4. Do not add a package manager, dependency, runtime install, second transport, HTTP listener, queue, retry, cache, persistent state store, provider controller or production mock flag. Use the already-supported OpenCode runtime. If the required native runtime is genuinely unavailable, report the exact observed preflight result and the smallest supported path; do not substitute MCP.

**Disposition of prior result:** PR #7 (`rkb_opencode_mcp_server.py`) is an unaccepted MCP prototype of the wrong integration boundary. Do not merge or extend that MCP implementation. Preserve its branch/PR and useful fixture/test evidence; the corrected direct-tool implementation must be a separate clean proposal against current `main`. The previous M004 executor job `ee5f263a-27f2-40b0-a7e5-c1f4bdb7662e` is terminal `model_status=done`, but its MCP implementation does not satisfy this corrected acceptance. A new task-specific one-shot on Маяк is required for the corrected implementation.

**Simplicity review:** user/triager needs source-backed RKB passages on each relevant Main triage turn; observed runtime had zero model-originated RKB calls. Root cause is absent native tool registration. Existing OpenCode native custom-tool API is the mechanism to reuse; MCP is an unnecessary additional layer. Distinguishing test: native tool discovery → direct shared CLI request → same-turn correlated fixture result.

---

# RKB-MAIN-004 — Main OpenCode native tool adapter to shared RKB CLI with fixture-backed test

## Corrected one-shot dispatch — 2026-12-29 — Маяк only

The owner directed all RKB Comments Launcher work to Маяк (device_id="desktop"). Corrected implementation dispatch:
- request_id: rkb-main004-mayak-only-20261229-1
- job_id: ee5f263a-27f2-40b0-a7e5-c1f4bdb7662e
- device: Маяк (desktop)
- initial delivery: queued, no chat ID at creation
- execution: not_started at creation

This is the valid RKB-MAIN-004 dispatch. The earlier Фрегат job 1afed30c-a410-4d7e-83f1-cc89c8ed4e6f is misrouted/invalid; do not claim or execute it. The original job 523293fd-5e43-4722-ade3-557a01945eea remains only historical UNKNOWN, with no reservation effect. All further RKB Comments Launcher starts/continuations MUST explicitly use device_id="desktop". Launcher is unlimited; allow queue delay and continue other useful product work instead of treating queued status as a reason to stop.
## Dispatch routing correction — 2026-12-29 — Маяк only

All RKB Comments Launcher jobs must use `device_id="desktop"` (Маяк); never Фрегат. The prior new attempt `1afed30c-a410-4d7e-83f1-cc89c8ed4e6f` was misrouted to Фрегат and is not a valid RKB execution. It was QUEUED/no chat at last read; no cancellation API was exposed. Do not claim or execute it if it appears. Start the corrected independent task only on Маяк/desktop. Launcher remains unlimited; the prior unknown job creates no reservation.

## CURRENT OWNER CORRECTION — 2026-12-29 — prior Launcher UNKNOWN does not reserve M004

The owner has explicitly authorized parallel/repeated Task Launcher jobs; Launcher is unlimited. The earlier request `rkb-main-004-python-mcp-stdio-20261228T1702Z` / job `523293fd-5e43-4722-ade3-557a01945eea` returns `Job not found`. Preserve its ID as historical UNKNOWN evidence, but it does not reserve these files or block another dispatch. A fresh DevCoveer probe at 2026-12-28T23:43:34Z found all three intended paths absent in `/home/dev/projects/rkb-comment`; tracked main was clean at `fd61a71ece9c1a22b26e9053172541055df6613a` (tracked digest `3dfb04055208f6e830da5e055926ce84586961c8c3d3e8cb27ed318479256577`). One pre-existing untracked file `.tmp_pr6_validation/tests/fixtures/rkb_search_model_cases.json` must be preserved. No live writer on the three target paths was evidenced.

**MISROUTED / INVALID attempt (do not execute):** request_id `rkb-main004-owner-unblock-parallel-20261229-8f32d2c1`, Launcher job `1afed30c-a410-4d7e-83f1-cc89c8ed4e6f`, was sent to Фрегат in error and remained QUEUED / no chat at last read. It is not a valid RKB dispatch; the available Launcher controls expose no queued-job cancellation action. If it appears, do not claim or execute it. The original `523293fd-5e43-4722-ade3-557a01945eea` remains only historical UNKNOWN and creates no reservation. The task is READY for an independent implementation start on Маяк/desktop only. Launcher is unlimited.


## OWNER SCOPE OVERRIDE — 2026-12-28 — RKB Comments code belongs in rkb-comment

This supporting implementation is part of the RKB Comments product. The adapter source, fixture and tests must live in `onedayonemasterpiece/rkb-comment`, not in the upstream `regional-knowledge-base` repository. The upstream RKB implementation is an API/data/search dependency only; read its current CLI contract without editing its source or checkout.

The previous write target `/home/dev/projects/regional-knowledge-base` and the three-path Main-worktree write scope are superseded. Do not write to, stage, commit, test by mutating, or create adapter files in the upstream RKB checkout. The intended product paths remain `scripts/production/rkb_opencode_mcp_server.py`, `tests/fixtures/rkb_search_konigsberg.json`, and `tests/test_rkb_opencode_mcp_server.py`, now relative to the `rkb-comment` repository root.

Original implementation dispatch is preserved: request `rkb-main-004-python-mcp-stdio-20261228T1702Z`, job `523293fd-5e43-4722-ade3-557a01945eea`. Its initial Launcher state was QUEUED/no chat ID; a later exact status lookup returned `Job not found`. Delivery and executor terminality are UNKNOWN; do not infer cancellation, no-change or write-scope release, and do not send a duplicate. Before any new implementation dispatch, reconcile this exact attempt and inspect the three intended paths in the correct `rkb-comment` checkout.

Current local target is unavailable: DevCoveer `find_projects` does not resolve `rkb-comment`, and the only attempted deterministic OpenCode task start failed with `OpenCode localhost service is unavailable` before a task was created. No clone, source edit, test, commit or branch update resulted from that attempt. Next executable step is to establish a clean authenticated local checkout at `/home/dev/projects/rkb-comment`, then rebase/reconcile the existing PR stack without deleting its three branches. Only then can this task become READY for a new, non-duplicate implementation attempt after the old reservation is resolved.

**Task type:** SUPPORTING_CODE  
**Problem Key:** main.opencode.local-rkb-tool-binding  
**Parent task:** RKB-MAIN-002 (same underlying problem; linked implementation child, not a new problem).  
**Normalized problem:** Main's OpenCode triage cannot make a model-originated local RKB search tool call, so the model cannot receive real RKB passage/source evidence in the same turn.  
**Recognition clues:** no `.opencode/plugins/rkb-search` in Main; v37 had RKB_LOCAL_SEARCH=None, no binder call or native rkb_search plugin; rkb_search_requests=0; opencode_rkb_model_request_attempts=0; local_rkb_reader_not_bound.  
**Priority:** P0 (direct supporting implementation on the overdue Main adapter path).  
**Status:** DISPATCHED (correct one-shot started on Маяк/desktop; delivery queued at last read).  
**Role sponsor:** Global Driver; sponsor remains responsible for task integration and acceptance.  
**Executor:** one distinct ChatGPT one-shot task executor; creator must not self-execute.  
**Execution mode:** one-shot delegated supporting-code implementation.  
**Canonical task source:** onedayonemasterpiece/rkb-comment, default branch main.  
**Target repository:** `onedayonemasterpiece/rkb-comment`, default branch `main`.  
**Required local checkout:** `/home/dev/projects/rkb-comment` (not present at the 2026-12-28 sponsor inventory).  
**Upstream dependency:** `regional-knowledge-base` only for existing read-only RKB search/CLI/database contracts; this task must not write product code there.  
**Existing dirty state:** modified tracked paths AGENTS.md, src/regional_knowledge/server.py, tests/test_rkb_contour_import_mcp_contract_20261023.py; untracked runtime artifacts exist and their inventory is truncated. Preserve all. Do not reset, stash, clean, switch branches, overwrite, or claim the checkout is clean.

## Current execution disposition — 2026-12-28T15:32Z — BLOCKED / PRE-EDIT STOP

The owner-approved design artifact for this child exists in this packet on canonical default branch main. The design-only Launcher request dce8f99a-5e1f-45bf-91b5-5f87e7a14d62 / job a212f581-967d-477d-8867-7e54f8959cf7 now returns Job not found; exact Launcher delivery history remains UNKNOWN. The implementation one-shot was nevertheless delivered and reached the executor:

- request_id: rkb-main-004-opencode-fixture-backed-adapter-20261228T1518Z
- job_id: 00d2270c-0ec6-4dbe-a6c9-626a89180455
- device: Фрегат
- task claim: Slack 1798471949.355929
- terminal change result: Slack 1798471962.421739
- exact Main baseline was revalidated: main@2fe836d741b45c821fbc4ebca245c6e269e0855, tracked digest 446cd704e138a692d284d63d9fc57d990e6246806c4642986858fe4141a27e4a.
- executor result: BLOCKED before edits. No source path changed, no commit, no task-created files, focused tests NOT RUN (0/0).
- blocker: Main executor preflight is BLOCKED before edits. Host inventory returned runtimes=[]; node, npm, bun, opencode, tsx, and @opencode/plugin probes were target_denied/not registered; Main .opencode/, tests/opencode/, package.json, package/package-manager lockfiles, tsconfig.json, node_modules/, and node_modules/@opencode/plugin were not found. The task forbids installing/upgrading runtime or adding a new dependency/framework, so executor correctly stopped with zero changed paths, no commit, and no focused tests. Cheapest next action: make an already-installed Node + OpenCode plugin runtime available as a registered DevCoveer runtime in this Main execution environment, or designate an existing supported runtime; then rerun the exact preflight against a refreshed Main baseline. Do not retry/duplicate this job while the capability is unchanged.

The task lifecycle is therefore BLOCKED, not IN_PROGRESS or DONE. Preserve the request/job IDs and the exact executor result. Do not retry, duplicate, install runtimes, add a package manager/dependency/test framework, or modify any other Main paths. Re-dispatch is permitted only after the runtime capability above is made available and the refreshed preflight passes.
## Owner-supported local mock-first override — 2026-12-28

The owner explicitly approved local adapter development/testing against one shared RKB CLI contract with recorded mock search responses; a local PostgreSQL startup is not required for these adapter tests. Evidence: active Slack thread C0C8RT9JB2P message 1798470324.203899 and first CURRENT OVERRIDE in RKB_COMMENTS_HANDOFF.md.

This child delivers only the OpenCode adapter facet. Gemini/Gemma model/tool adapters and use of their shared rate-limit/controller are owned by FIOO/RKB-FIOO-001 and are outside this task's write scope. The PG Steward owns the shared CLI, Dataset download/opening and all PG worktree/kernel changes. Do not overlap those tasks.

Local mock-first work is not final product acceptance. The completed adapter must later be installed into the actual Main OpenCode workdir and exercised with the real shared CLI against the latest Dataset; no such Notebook/runtime changes are in this packet.

## Confirmed source evidence and existing contract

Main v37 executable Notebook candidate:
- Local candidate path: artifacts/codex/kaggle/rkb-comment/main-v37-source-test-99d295/notebooks/vk-monitor-prototype.ipynb
- Size 300,491 bytes; SHA256 581928654ae136bc70b6f4117cac8d276040e10ee49fd7167287c05a04109bae.
- Its local reader binder is defined but not invoked; RKB_LOCAL_SEARCH is None; the OpenCode setup has no native custom tool plugin. Same-run output confirms zero RKB search tool calls and no returned passage/source IDs.
- The separate cached provider Notebook pull (282,422 bytes, SHA256 cc9b8d00e174528c46b0a880bee7ed18dcad01dff04ecd42dae30f12ec2d4e95) is not proven to be the exact /37 source; do not treat it as the /37 pin.

Reusable PG adapter baseline, read-only reference only:
- .opencode/plugins/rkb-search/index.ts, SHA256 017c9538f9c20b19fd2002e5b2612cad86f14e765852be5da67b565ada3f8fe4, 7,445 bytes.
- scripts/production/rkb_pg_search_cli.py, SHA256 d3e4aacaa5d6193084ce6c072619ff0581332a77ffbaf79a1056ea032f482f07, 12,078 bytes.
- tests/test_rkb_pg_search_cli.py, SHA256 8bd54ddeca6d3296fdefe23174a8dca6b40dceb2ae7986124a1bd02db7a1ad31.
- The current plugin uses OpenCode's native Plugin.define API, registers rkb_search, starts one local persistent Python CLI child (no network listener), waits for a JSONL ready event, sends a JSON request per tool invocation and resolves the matching response by invocation_id. Existing source uses `@opencode/plugin`, node:child_process, node:crypto and node:path.
- The request currently carries query, source_ids, opencode_session_id, opencode_message_id, opencode_tool_call_id and invocation_id. The CLI's output has a ready record and invocation-correlated result records. At execution start, re-read this PG source read-only and use the exact current protocol if it has changed; never edit its worktree.
- Existing CLI search implementation is owned by RKB-PG-001. This task must not copy, fork, duplicate, or modify the CLI/search backend.

## Intended implementation scope

Write only in the Main worktree:
1. .opencode/plugins/rkb-search/index.ts — install the existing native OpenCode custom-tool adapter contract in the Main repo, using the PG implementation as a read-only reference. Make the smallest Main-specific changes necessary.
2. tests/fixtures/rkb_search_konigsberg.json — compact source-backed golden fixture described below.
3. tests/opencode/ — focused adapter/transport tests using a fake local CLI child process or the existing local OpenCode plugin test seam. Use the already-installed local runtime/tooling only.

The Main repo currently has no .opencode directory, and no existing OpenCode/Node test manifest was found in the initial read-only scan. First verify which Node/Bun/OpenCode plugin test runtime is already installed and usable. Do not install/upgrade runtimes, add a package manager, add a dependency, or introduce a new test framework merely for this task. If the available runtime cannot load/test the plugin without new dependencies, stop before edits and record the precise capability blocker and cheapest next action.

## Golden fixture source

The fixture must preserve the exact existing live RKB search + fetch result without paraphrasing or fabricating it:
- Book: Karl Faber, Die Haupt- und Residenz-Stadt Königsberg in Preußen (1840).
- Query: торговля шерстью и сахарные рафинадные заводы Кёнигсберга
- document/source ID: 3b415103-a921-4008-b5d6-b0d418b06588
- passage ID: c44b4edc-c544-5fe9-9d42-ad578af43485
- printed pages: 309 and 317; physical page indexes: 324 and 332.
- search evidence: status=ok, main_state=ready, mode=hybrid, retrieval_mode=bge_lexical, observed_data_seq=74618, observed_projection_seq=74618.
- Verbatim fetched excerpt:
  “Siebenter Abſchnitt. Handel und Gewerbe in Königsberg. Der Wollhandel in Königsberg hat in ſeinem Junitermin in den vier Jahren 1837 bis 1840 durchſchnittlich ſchon über 9000 Zentner jährlich zu Markte geſtellt und mindeſtens im jährlichen Durchſchnitt 540,000 Thaler in Umlauf geſetzt. Die Induſtrie der Zuckerraffinerien hat in gleicher Zeit einen grö-ßeren Abſatz an dieſer Colonialwaare für Königsbergs Land-handel erworben und demnach die Einfuhr von Rohzucker beträchtlich verſtärkt. –”
- Preserve query, book/document/source/passage IDs, exact excerpt, page locators, retrieval metadata, sequence, and that this came from a live search followed by a fetch. Do not add a generated answer or an inferred factual claim.

A weak relevance counterexample exists in Slack 1798470324.203899: query “Stadtmauern und Befestigungen Königsbergs” returned commerce/trade snippets around page 311, not a directly relevant fortification passage. Retain only if useful to demonstrate that an adapter returns raw evidence rather than inventing relevance.

## Required distinguishing test and acceptance

The key test must exercise the registered native rkb_search tool against a fake local CLI process:
- Fake CLI emits the same ready frame expected by the existing plugin, reads one JSONL request, checks query/source_ids and the OpenCode session/message/tool-call IDs plus a valid invocation_id, then emits one matching result frame containing the exact golden fixture.
- The adapter returns that same fixture (including passage ID, source ID, verbatim excerpt, locator and provenance) to the tool caller in the same invocation; no Python-side prefetch may substitute for the model-originated call.
- Verify plugin discovery/registration and one completed tool execution. Add only additional failure/cancel tests needed to expose an observed problem in the existing implementation.
- No actual model-provider inference, PostgreSQL startup, Dataset download, credentials, network or Kaggle run is needed for this mock test.

No production mock flag, alternate CLI, HTTP/network listener, second search backend, queue, retry layer, cache, provider controller, runtime state store or new gate. Stub only the child-process boundary. Do not add Google/Gemini/Gemma provider code here.

## Required evidence / completion

Before edits, post [CHANGE START] in the canonical Slack thread C0C8RT9JB2P / root 1798468236.395289 with task ID, role sponsor, exact checkout/head, symptom, falsifiable hypothesis, intended paths and focused test. The sponsor has already opened the linked change scope at message 1798470942.778359; the executor must still post its own task-specific claim and exact change start before writing.

At completion, post [CHANGE RESULT] with branch/commit/HEAD, all changed paths, net diff lines, committed vs untracked state, focused regression command and pass/fail count, and any local runtime limitation. Record the implementation result in the task thread and return the task for sponsor verification. Do not mark the parent or full product DONE based on a mock test.

The sponsor will verify the exact diff and focused test, then decide the later Notebook installation/runtime task. No Kaggle push/run, no PG kernel operation and no integration acceptance are part of this task.

Safety: VK writes/comments/posts/replies=0; paid inference=0; production PG writes=0; Dataset mutations=0; credentials or ACL changes=0; PR merge/deploy=0.

## Current shared CLI envelope correction — 2026-12-28T15:19Z

PG Steward's exact current worktree readback supersedes the older OpenCode-specific request structure described in the source-reference section above:
- Current CLI `scripts/production/rkb_pg_search_cli.py` SHA256 `b60ef5d2f6a7fcc0e764442cf700f625d9e4528fad3fce3aa16caa5212336a54`, 9,455 bytes.
- `parse_request()` now accepts exactly the JSON object keys `query`, `source_ids`, `invocation_id`; any extra key makes `invalid_request_shape`.
- Its `invocation_id` must be a UUID and is used to correlate the returned result/error frame.
- The current plugin reference SHA `017c9538f9c20b19fd2002e5b2612cad86f14e765852be5da67b565ada3f8fe4` still sends the obsolete extra `opencode_session_id`, `opencode_message_id`, and `opencode_tool_call_id` fields. The Main adapter MUST NOT copy that obsolete serialized request. Update only its request serialization to send the exact provider-neutral three-field envelope. The native OpenCode session/message/tool-call IDs remain available in OpenCode context inside the adapter; do not send them to the shared CLI and do not require Google providers to supply them.
- Therefore the fake child-process acceptance must assert exact key set `{query, source_ids, invocation_id}`, and must return the matching `invocation_id` response containing the golden source-backed fixture. The adapter returns that frame to the same OpenCode tool invocation. No CLI copy/change is allowed in this child.
- PG Steward reports focused CLI tests `pytest tests/test_rkb_pg_search_cli.py` → `19 passed in 1.42s`, operation `op_7aa14473dcb03411dd385f2a`; this is CLI local test evidence, not Dataset-backed DB acceptance.

This correction is mandatory for implementation. Re-read the current PG CLI protocol at execution start because the PG Steward owns it and may make further owner-directed changes; if its exact required fields change again, follow the current source, not historical packet text.


## Runtime discovery correction — 2026-12-28T16:00Z — BLOCKED, refined reason
The prior pre-edit report that Main had no registered Node/OpenCode runtime remains true only for the Main project host binding: runtimes=[]; no project-local .opencode/, tests/opencode/, package.json, package lock, tsconfig or node_modules. It must not be generalized to the whole host. A separate codex-devcoveer-mcp host binding exposes an active OpenCode 1.18.31 service at /home/dev/.opencode/bin/opencode (systemd unit opencode-devcoveer.service, PID 1380); its CLI supports external plugin loading (serve --help option --pure disables external plugins). Existing global modules @opencode-ai/plugin and @opencode-ai/sdk are present under both /home/dev/.config/opencode/node_modules and /home/dev/.opencode/node_modules. The package includes dist/index.d.ts (9,285 B) and v2 declarations.

The reference plugin still imports @opencode/plugin and calls Plugin.define. The installed package scope is @opencode-ai; its exact package manifest/exports and project-local resolution have not been verified. A bounded read-only investigation task dvt_92acf400a0694c12b6c9b1f55d9f17b3 was interrupted before those exports could be confirmed (partial evidence SHA256 191a14c7e6a69a1256c0643f260c5fdf6a1b0dd64cc906222aa7380b5219ef9). No source/plugin/config file was changed, no OpenCode session or model request was made, and no packages were installed.

Corrected blocker: NOT "no OpenCode server or SDK exists". The unresolved compatibility is whether the already-installed @opencode-ai/plugin exposes Plugin.define and whether OpenCode 1.18.31 resolves it for a Main project-local plugin without materializing another package. The smallest next step is a read-only inspection of the installed package.json and dist/index.d.ts / v2 type declarations. If compatible, adapt only the import/surface required, then repeat exact preflight and only after passing return this existing task to READY and dispatch a new distinct one-shot. If incompatible, retain BLOCKED with the exact export/resolution error and identify an already-supported host path; do not install Node/Bun, package managers, SDKs or test frameworks. No duplicate of the historical one-shot job 00d2270c-0ec6-4dbe-a6c9-626a89180455.


## Current implementation scope — 2026-12-28T17:00Z — READY (supersedes Node/plugin blocker)

The previous TypeScript plugin plan and its Node-runtime preflight are superseded for this child. The prior blocked one-shot remains historical and is **not** retried. A supported local MCP stdio route is now verified in the exact Main DevCoveer worktree and uses dependencies already present.

### Why this is an executable change

- **Who notices / how often:** every Main comment-triage model turn that needs historical or regional context can receive no source-backed RKB evidence while the local reader tool is absent.
- **Observed defect:** Main /37 same-run evidence recorded `rkb_search_requests=0` and `opencode_rkb_model_request_attempts=0`; no actual passage/source result reached the OpenCode turn.
- **Root component:** the OpenCode workdir has no native `rkb_search` tool registration. The previous native plugin route required Node, which the Main DevCoveer project does not register. Do not repair this by installing Node or adding a package manager.
- **Cheapest distinguishing test:** start the existing Python MCP SDK over stdio, discover its registered `search` tool via MCP, issue one call against a fake CLI child, and assert the exact three-field JSONL request plus source-backed result returned in that MCP call.

### Verified existing capability (no install or source mutation)

Main target is still `/home/dev/projects/regional-knowledge-base`, `main@2fe836d741b45c821fbc4ebca245c6e269e0855f`, tracked workspace digest `446cd704e138a692d284d63d9fc57d990e6246806c4642986858fe4141a27e4a`. Existing unrelated tracked dirty paths and untracked runtime artifacts must be preserved.

- Main `pyproject.toml` already declares `mcp>=2.2,<3`; `pytest>=8.4,<9` is already declared in the existing dev extra.
- The exact Main `.venv/bin/python` successfully inspected `mcp.server.stdio` (operation `op_e5afe06391895a7adb16b54b`, exit 0); the module exposes `stdio_server`.
- The same environment reports `MCPServer.run(transport: Literal['stdio', 'sse', 'streamable-http']='stdio')` (operation `op_2f2a3aff1cb8078a3d9224d4`, exit 0) and `MCPServer.tool(...)` as the existing decorator registration API (operation `op_ae341795f6ab4318c6307034`, exit 0).
- Existing project source already imports `MCPServer` from `mcp.server.mcpserver`; this adapter uses that same SDK family, not FastMCP or a new framework.
- Existing Main `.venv` has `pytest 8.4.2` (operation `op_6bf67af179e3417a3c91d101`, exit 0).
- The three intended new files were individually confirmed absent on the Main worktree at 17:00Z: `scripts/production/rkb_opencode_mcp_server.py`, `tests/fixtures/rkb_search_konigsberg.json`, `tests/test_rkb_opencode_mcp_server.py`.
- OpenCode's current official MCP documentation supports local MCP servers over stdio configured under `mcp.servers`, with `type: "local"`, an argv `command`, and `codemode: false` for direct native tool exposure: https://opencode.ai/docs/mcp-servers (read 2026-12-28). A server named `rkb` with its tool named `search` is exposed as `rkb_search`.

### Exact implementation scope

Write only these three new Main worktree files:

1. `scripts/production/rkb_opencode_mcp_server.py` — minimal local MCP stdio adapter. Register a `search` tool with the already installed `MCPServer` SDK and run using `MCPServer.run(transport="stdio")`. For each tool call, invoke the existing provider-neutral `scripts/production/rkb_pg_search_cli.py` as one persistent local child process; send exactly `{"query": ..., "source_ids": ..., "invocation_id": ...}`, where invocation_id is a UUID. Read the matching JSONL result by invocation_id and return the full result (including status, snapshot/provenance, passage_id, source_id, locator and body) to the same MCP call. The current CLI file SHA at sponsor preflight was `b60ef5d2f6a7fcc0e764442cf700f625d9e4528fad3fce3aa16caa5212336a54`; PG Steward owns it, so reread its live request/response contract at executor start and never edit it.
2. `tests/fixtures/rkb_search_konigsberg.json` — preserve the exact golden live-search/fetch result and metadata below, without paraphrase or invented answer.
3. `tests/test_rkb_opencode_mcp_server.py` — use the existing `.venv` pytest and MCP SDK. Exercise MCP tool discovery and one MCP request/response while stubbing **only** the CLI child-process boundary. Assert exact outbound request key set `{query, source_ids, invocation_id}`, query/source_ids, valid UUID correlation, and verbatim fixture response with the matching passage/source IDs and printed-page locators.

### Golden fixture (same source evidence; unchanged)

- Book: Karl Faber, *Die Haupt- und Residenz-Stadt Königsberg in Preußen* (1840).
- Query: `торговля шерстью и сахарные рафинадные заводы Кёнигсберга`
- Document/source ID: `3b415103-a921-4008-b5d6-b0d418b06588`
- Passage ID: `c44b4edc-c544-5fe9-9d42-ad578af43485`
- Printed pages 309 and 317; physical page indexes 324 and 332.
- Search evidence: `status=ok`, `main_state=ready`, `mode=hybrid`, `retrieval_mode=bge_lexical`, `observed_data_seq=74618`, `observed_projection_seq=74618`.
- Verbatim fetched excerpt (must remain exact): “Siebenter Abſchnitt. Handel und Gewerbe in Königsberg. Der Wollhandel in Königsberg hat in ſeinem Junitermin in den vier Jahren 1837 bis 1840 durchſchnittlich ſchon über 9000 Zentner jährlich zu Markte geſtellt und mindeſtens im jährlichen Durchſchnitt 540,000 Thaler in Umlauf geſetzt. Die Induſtrie der Zuckerraffinerien hat in gleicher Zeit einen grö-ßeren Abſatz an dieſer Colonialwaare für Königsbergs Land-handel erworben und demnach die Einfuhr von Rohzucker beträchtlich verſtärkt. –”
- Preserve the source-backed search/fetch provenance; do not generate or infer a model answer.

### OpenCode configuration contract for later integration

Do not change the Notebook or OpenCode workdir in this supporting-code task. When the parent Global Driver later wires the accepted adapter into the actual `OPENCODE_WORKDIR`, follow the current OpenCode docs and configure one local server named `rkb` with command argv `[sys.executable, absolute_path_to_rkb_opencode_mcp_server.py]`, correct working directory, and `codemode: false`. OpenCode then exposes `rkb_search` directly to the model. The MCP subprocess inherits the existing process environment; do not serialize credentials into config. The Notebook wiring and real model-originated turn are separate later acceptance work.

### Acceptance and exclusions

- Focused distinguishing regression: `pytest tests/test_rkb_opencode_mcp_server.py` passes; report exact command, counts, operation ID and final source/test SHA.
- Run any directly relevant existing adapter/CLI contract test only if needed; the shared PG CLI is a read-only dependency, not owned by this child.
- No Node/Bun/npm/TypeScript plugin, new package/dependency/test framework, production mock flag, parallel search implementation, copied/modified CLI, new network listener/service, retry/cache/queue/limiter, provider call, credential access, PG/Dataset/Kaggle operation, Notebook edit/push/run, DB write or VK write.
- No edits to existing dirty tracked paths, any untracked runtime artifacts, PG worktree/kernel, FIOO adapter/controller or FQO filters.
- Required task start: executor posts its own `[TASK CLAIM RKB-MAIN-004]` and `[CHANGE START]` in the canonical Slack thread before edits, naming sponsor Global Driver, exact Main HEAD/digest, observed defect, hypothesis, these three paths and focused test. Preserve the prior blocked attempt's request/job/chat evidence; this is a new task-specific one-shot on a proven existing Python runtime, not a retry of the old delivery.
- Completion: exact branch/commit/HEAD, all changed paths, net diff lines, committed vs untracked state, focused pytest result/operation, and `[CHANGE RESULT]` in Slack. Sponsor performs readback/acceptance; this mock-backed adapter result is not live RKB retrieval acceptance or parent completion.

**Devserver simplicity check:** one observed user-facing failure (Main triage has no model-originated RKB evidence); root component is missing OpenCode tool registration. Reuse the already installed MCP SDK and existing CLI, with one fake-child boundary test. Deliberately add no Node runtime, package, alternate search engine, production mock mode, persistent state, retry or new service.


## New task-specific one-shot dispatch — 2026-12-28T17:01:36Z

The Python MCP stdio implementation task was launched only after this revised packet and its READY row were committed to canonical main.

- request_id: `rkb-main-004-python-mcp-stdio-20261228T1702Z`
- job_id: `523293fd-5e43-4722-ade3-557a01945eea`
- initial device: `Маяк`
- initial delivery: `queued`
- current chat_id/chat_url: not returned yet
- exact status read: `queued`, execution `not_started`; do not duplicate this job.
- Transition: `READY → DISPATCHED`. Do not mark `IN_PROGRESS` until the same job is delivered, model execution starts, and the executor posts `[TASK CLAIM RKB-MAIN-004]` in the canonical Slack thread.

Historical Node/plugin attempt request/job remains preserved above and is not retried.
