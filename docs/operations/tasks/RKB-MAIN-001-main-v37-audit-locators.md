# RKB-MAIN-001 — Deliver Main v37 with attachment audit locators

**Task type:** NOTEBOOK_CODE  
**Role sponsor:** Global Driver (accountable for Main integration, launch and acceptance)  
**Executor:** current Main task claimant; this is not a role transfer  
**Status:** IN_PROGRESS  
**Priority:** P0  
**Target:** `zigomaro/rkb-vk-comments-monitor`, Kaggle kernel ID `154177798`  
**Account/profile:** `zigomaro` through the existing official RKB DevCoveer/Kaggle CLI route  
**Owner at registry snapshot:** Global Driver, Launcher job `544bbeac-0a49-4d16-80fe-43ca46d610e9`  
**Last evidence:** Slack ts `1798389254.497559` (2026-12-27T16:34:14.497559Z). Verify targeted newer replies before takeover.  
**Primary worktree:** project `regional-knowledge-base`, `/home/dev/projects/regional-knowledge-base`, branch `main`.

## Required product outcome

Publish a genuinely changed Main Notebook v37 based on the accepted v36 checkpoint, observe the exact new version QUEUED/RUNNING, then verify its terminal output and that the existing attachment audit contains the numeric VK locator fields. This is not complete at source commit, unit tests or local Notebook build.

## Observed defect and minimal fix

The v36 per-run attachment audit omits numeric `owner_id`, `id` and `date` from media attachment records. In the existing `record_post_audit()` path, retain only values that are actual integers. Existing sanitizer must continue stripping `title`, `description`, `caption`, URL/access_key and media bytes. No prefilter, UR-025, routing, SQLite schema or persistence-policy change.

The exact tested source already includes this minimal +3 / -0 line change:
- PR #1 branch: `chatgpt/restore-kaggle-control-plane-20261222`
- PR HEAD observed: `374342637f7191638a4f1bf0e94cc8a72db37ed4`
- Notebook Git blob: `5e1860e9b4489da57a596927db1706b0f4c08d5f`
- Wiring-test Git blob: `86e297e9c79f06bf281cdcdf0def103f722803c2`
- Standalone module blob: `a6c27566acfb8b974271ba696f8472c351c584cc`
- CI run `52135531086`, job `161212100363`: compileall PASS; 151/151 unit tests PASS.

## Accepted baseline and exact candidate

- Accepted Main v36 inner result: PARTIAL / `completed_with_errors`.
- Last known run: `rkb-vk-monitor-20261227T113818Z`; outer `rkb-vk-comments-monitor-261227v36aaaf76d`.
- Accepted v36 Notebook: 294,121 bytes, SHA-256 `8fa1245409fd9397dc30552f48ad26f205e12170ef27b62e3daaa5b60eb9a09b`.
- Preserved state Dataset: `zigomaro/rkb-vk-comments-state-26122416448f1c3e@12`, READY/readback-exact.
- SQLite checkpoint: 2,936,832 bytes, SHA-256 `2025075c7920a3027338a08b0d78cbf3becd3219bd32bd64cf3dd134360957bd`.
- Built v37 candidate run: `rkb-vk-comments-monitor-261227v37auditloc`.
- Candidate Notebook: 300,491 bytes, SHA-256 `581928654ae136bc70b6f4117cac8d276040e10ee49fd7167287c05a04109bae`, Git blob `5e1860e9b4489da57a596927db1706b0f4c08d5f`.
- Metadata: 559 bytes, SHA-256 `d06c9b5706a49d7cc6f31120ca39e0b7ea1712c27c0d3eadebab1343c3fdcce3`.
- Launch intent: SHA-256 `cac40384399a6f63844397c472d3364f4a04713f5c68ea9760b9711437808781`.
- Exact source delta against accepted v36: one code cell changed, +3/-0; embedded module matches v36; Dataset v12 readback pin matches.

## Last action and immediate next step

The final pre-dispatch guard returned **NOT_ATTEMPTED** because the verifier's expected Notebook SHA literal was mistyped. The actual candidate SHA above is unchanged; the Kaggle API was not reached. This is a local verifier-input error, not a Kaggle dispatch failure.

1. Read only the latest Main task-specific Slack replies from ts `1798389254.497559` and verify whether the current Global Driver is still active. If its evidence is >5 minutes old or it handed off without successor, take over; otherwise do not edit the same Main files.
2. Re-probe the exact candidate, Main provider/version/operation and existing primary worktree. The last known worktree checkpoint was HEAD `2fe836d741b45c821fbc4ebca245c6e269e0855f`, tracked digest `446cd704e138a692d284d63d9fc57d990e6246806c4642986858fe4141a27e4a`. Existing unrelated dirty paths were `AGENTS.md`, `src/regional_knowledge/server.py`, `tests/test_rkb_contour_import_mcp_contract_20261023.py` plus many untracked runtime artifacts. Latest scan was incomplete; preserve all state and inspect exact relevant paths.
3. Correct only the verifier's expected Notebook SHA to the exact candidate SHA above. Re-run the candidate/launch-intent/checkpoint guards; do not rebuild or change source unless a fresh check proves a mismatch.
4. If exact current provider/operation and recovery/workspace guards are green, make one official Kaggle push for this genuinely changed candidate and record the actual provider response. If auth or another provider error occurs, preserve its exact stderr/stage; do not claim a launch or repeat unchanged bytes.
5. Observe the exact pushed version until terminal and retrieve its version-qualified outputs. Verify numeric `owner_id`, `id`, `date` in real audit output and confirm forbidden text/url/media fields are not retained.

## Acceptance criteria

- Candidate/source pins and exact Dataset v12 checkpoint validated.
- Regression proving integer locators are copied and non-integer/text/media fields remain excluded; relevant suite PASS.
- Actual changed v37 push accepted and exact v37 observed QUEUED/RUNNING.
- Exact run reaches terminal; required outputs are read back and byte/hash verified.
- Runtime audit rows prove numeric locators are present and sanitizer boundary remains intact.
- VK writes/comments/posts/replies = 0; paid inference = 0; production PG/Dataset writes = 0; ACL/credential changes = 0; PR merge/deploy = 0.

A provider auth failure is an external blocker only for dispatch; it does not undo the already prepared code/tests/candidate. Complete every other safe step and record the exact blocker.
