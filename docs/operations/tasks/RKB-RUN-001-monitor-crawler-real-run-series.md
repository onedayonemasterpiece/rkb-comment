# RKB-RUN-001 — Historical diagnostic-only execution (superseded)

**Task ID:** RKB-RUN-001  
**Problem Key:** monitor.real-run-series.and-crawler-baseline  
**Historical task type:** INVESTIGATION / P0  
**Current disposition:** SUPERSEDED by owner correction 2026-12-30.  
**Role sponsor:** Global Driver  
**Target:** Main monitor/crawler kernel `zigomaro/rkb-vk-comments-monitor`, ID `154177798`, project `rkb-comment`, profile `zigomaro`.

## Why this task was superseded

The prior decomposition mistakenly converted the requirement “accumulate statistics while integrating developed functionality and debugging the real runtime” into a standalone series of launches of an unchanged old Notebook. Repeating the old runtime without a named increment, defect, or controlled hypothesis does not deliver product value and is not an acceptable task outcome. The arbitrary requirement for 10 unchanged runs across 3 windows is withdrawn.

Future real Kaggle executions must be attached to a value-bearing product increment:
1. integrate a mature, already-developed component or feature into the target Notebook/runtime;
2. debug/fix/verify a specific runtime, metric, counter, pagination, checkpoint or instrumentation defect; or
3. perform a predeclared controlled experiment that distinguishes a quantified operational hypothesis.

Each such execution contributes its per-stage measurements to the cumulative operating baseline. An unchanged version may be used only as a necessary matched control/repeatability/variance measurement within a named experiment, with a specific comparison and stop criterion. It must not be a standalone task or a way to meet an arbitrary run count.

## Preserve the already-started operation — do not repeat it

The following operation was dispatched before the owner correction and must remain in the audit history:
- Initial recurring window/job: `cc66f8ef-e912-4006-9fbe-ce077fcbc276`; claim Slack `1798627982.048219`.
- Kaggle project route: `project=rkb-comment`, `cwd=/home/dev/projects/rkb-comment`, profile `zigomaro`.
- Kernel: `zigomaro/rkb-vk-comments-monitor`, ID `154177798`.
- Existing unchanged Notebook SHA-256: `cc9b8d00e174528c46b0a880bee7ed18dcad01dff04ecd42dae30f12ec2d4e95`; metadata SHA-256: `79a4104f2189ebebd902f9acf3a1e77b352c5017a29c550386a176da581818ea`.
- Official push accepted kernel version `38`. Repeated version-qualified status reads progressed QUEUED → RUNNING; last direct status observation in this correction window returned `KernelWorkerStatus.RUNNING`, exit 0, not timed out. No separate operation UUID was returned; exact version `/38` is the external operation reference.
- Task/observer windows and Slack evidence: `cc66f8ef-e912-4006-9fbe-ce077fcbc276` / claim `1798627982.048219`; `967df981-3747-45d4-a272-d40d0c372ec6` / claim `1798628370.736049`; `fde03c5a-96ee-486c-8fbf-46c5f21567d5` / claim `1798628931.391899`.
- Exact version `/38` pull into `/tmp/rkb-run001-v38-readback-967df981` failed with `[Errno 122] Disk quota exceeded`. Do not repeat that pull unchanged.
- At the last verified observation, no terminal inner run ID, same-run output list/hashes, checkpoint bytes/hash or independent readback had been established.

The already accepted version `/38` may be observed once to terminal and its outputs read back if an approved route/storage condition permits. Treat it as a legacy one-off observation only; it is **not** a qualifying incremental-delivery milestone, does not justify another unchanged push, and does not reserve a repeat-only execution series. Do not cancel an active external operation merely because this task was superseded; reconcile its real terminal state separately.

## Correct successor

- `RKB-METRIC-001` is the immediate actionable investigation: reconcile already-available accepted v37 raw outputs/counters and inspect the existing Notebook metric contract. It may use /38 output as supplementary evidence only after terminal/readback.
- `RKB-METRIC-002` is the conditional implementation packet for any proven missing/incorrect metrics instrumentation. Its exact field-level delta must be set by METRIC-001 before it becomes READY.
- `RKB-TUNE-001` remains conditional on a named parameter hypothesis and validated counters. Any treatment/control run must be justified by that experiment.
- Mature feature integrations continue through the existing INT-001, SCREEN-001, VK-002 and provider packets; each runtime-delivery packet must include its changed Notebook/Kaggle debug and same-run readback requirements.

## Safety / closure boundary

No further unmodified Notebook push/run is authorized by this superseded packet. No VK reads/comments/writes, provider requests/spend, SQL/DB/Dataset writes, secret/ACL changes, PR merge or deployment. Preserve exact attempt history and do not count task status, a push receipt or provider COMPLETE as a product result.


## Window observation — 2026-12-30 — exact v38 source readback succeeded; run still active

- **Observation timestamp (UTC):** 2026-12-30T11:15:31.862Z.
- **Window/job:** fde03c5a-96ee-486c-8fbf-46c5f21567d5; Slack START / claim 1798628931.391899 in active thread C0C8RT9JB2P / root 1798468236.395289.
- **Corrected task lifecycle:** owner corrections in Slack `1798629209.745649` and `1798629209.974649` supersede the repeat-only RKB-RUN-001 task; canonical `main` now marks it SUPERSEDED. The already accepted `/38` is a legacy in-flight operation only, not a qualifying increment. No child Launcher job and no further unchanged push/run are authorized. Preserve `/38` and observe it to terminal once for audit; do not make an automatic repeat.
- **Exact deployed source readback:** official kaggle kernels pull zigomaro/rkb-vk-comments-monitor/38 -p .devcoveer/runtime-tmp/rkb-run001-v38-readback-fde03c5a -m exited 0 via project rkb-comment, profile zigomaro, cwd /home/dev/projects/rkb-comment. rkb-vk-comments-monitor.ipynb: 282,422 bytes, SHA-256 cc9b8d00e174528c46b0a880bee7ed18dcad01dff04ecd42dae30f12ec2d4e95; kernel-metadata.json: 735 bytes, SHA-256 79a4104f2189ebebd902f9acf3a1e77b352c5017a29c550386a176da581818ea. Direct project readback confirmed unchanged-during-read for both files.
- **Metadata:** kernel zigomaro/rkb-vk-comments-monitor, ID 154177798; code file rkb-vk-comments-monitor.ipynb; 3 Dataset sources; kernel_sources=[]. No secret values were read. These SHA values now have a fresh exact-version /38 source readback, not merely historical handoff provenance.
- **Exact operation state:** subsequent official kernels status .../38 returned KernelWorkerStatus.RUNNING, exit 0, timed_out=false. Version 38 remains the only operation to observe; do not duplicate or relaunch it. No terminal inner run ID, same-run outputs or checkpoint hashes yet; qualifying terminal run count remains 0.
- **Readback route correction:** previous pull to /tmp failed [Errno 122] Disk quota exceeded; the version-qualified pull succeeded in the project runtime-tmp path (and also once in /dev/shm). Keep the successful project-local readback path for same-run outputs after terminal. No cleanup/reset/stash or other checkout mutation.
- **Next action:** observe the exact /38; once terminal, use official output retrieval to the same project-local runtime-tmp area and capture same-run logs, outputs/checkpoint, byte counts/SHA-256 and metrics.
- **Safety:** Notebook/code edits=0; tests not run (no code changed); VK reads/comments/writes=0; provider inference/spend=0; SQL/DB/Dataset writes=0; credential/controller/ACL mutation=0; PR merge/deploy=0. Overall goal remains open; goal_done=false.
