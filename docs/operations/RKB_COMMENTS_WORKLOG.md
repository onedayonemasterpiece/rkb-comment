# RKB Comments — append-only decision and learning log

Append material discoveries and decisions immediately, before proceeding to dependent work. Do not rewrite prior entries. Each entry should distinguish observation from hypothesis and include evidence, decision/reason, what changed or did not change, verification and next action.

## 2026-12-24 — Task Launcher setup and corrections

### Entry 001 — scope and goal identity
- Window: setup conversation; project repository onedayonemasterpiece/rkb-comment.
- Observed: owner limited the current goal to preparing a shortlist of VK posts. Final comment writing, final RKB fact-checking, bibliography, drafting and publishing are downstream and out of scope.
- Decision: focus only on monitor + crawler + deterministic prefilter + OpenCode triage + UR-025 candidate queue and run metrics. No Notebook code change was made during goal setup.
- Persisted in SHORTLIST_GOAL.md and RESTORE_CONTEXT.md §9.29.

### Entry 002 — wrong first registration
- Observed: the first registration used rkb-shortlist / lane main. That was incorrect and could carry unrelated goal context. Its first task was sent to chat https://chatgpt.com/c/6b2ce67b-a3bc-83eb-a63d-149e6dd8ab9b and reported started. The wrong goal is paused; never resume it.
- Decision: the correct durable identity is rkb-comments / lane comments. The first correct RKB job is c6ca578c-0638-4f5e-9faa-f9cde5945c10 in chat https://chatgpt.com/c/6b2ceac0-32ac-83eb-9520-0c3b2ecd8605.
- Warning: that first correct job's progress note mentioned lane main. Treat that as stale/cross-project contamination. Re-anchor to the exact RKB handoff before any shared write or Kaggle operation.
- What not to repeat: never use generic lane main for RKB; never infer repository/project identity from a browser tab or task's vague context.

### Entry 003 — cadence
- Observed: 30 minutes was chosen as an arbitrary default, not derived from RKB evidence.
- Evidence: Hippel HANDOFF.md specifies 15 minutes as retry delay after a failed/undelivered window; after an explicitly confirmed successful done, the successor is launched immediately. Its independent windows recover from persisted GitHub progress and don't rely on a global project lock.
- Decision: use a 20-minute cadence for rkb-comments. It is an opportunity for a new independent window, not a mandatory Kaggle run. An overlapping window performs useful read-only inspection and saves the findings; it does not race a write or run.
- What not to do: do not introduce a mutex/lease/service for this; do not assume an interval tick means provider quota is ready.

### Entry 004 — continuous memory
- Observed: the previous setup instructed windows to read a shared context but only update it at the end. That loses discoveries and decisions made during the window and makes the successor reconstruct reasoning.
- Decision: RKB_COMMENTS_HANDOFF.md is the live current state; RKB_COMMENTS_WORKLOG.md is the append-only memory of what windows learn/decide/reject. Each material step follows observe → decide → append worklog → update handoff if state changed → continue.
- Required entry content: timestamp, job/chat, evidence pointer, observation vs hypothesis, interpretation, accepted/rejected decision, change/no-change, verification, next action.
- What not to repeat: no end-only summary; no leaving important learnings in chat; no context that is merely linked but not updated.

### Entry 005 — current first RKB window
- Job: c6ca578c-0638-4f5e-9faa-f9cde5945c10; chat https://chatgpt.com/c/6b2ceac0-32ac-83eb-9520-0c3b2ecd8605.
- Last status observed: sent / model_status=started. Progress note said it was checking main; this is incorrect for RKB.
- No Notebook change or new Kaggle run is proven by that status.
- Next action: check exact window and current kernel state; if still active, don't duplicate a run/edit. The next interval window may inspect read-only and preserve learnings.
### Entry 006 — corrected live scheduler configuration
- Timestamp: 2026-12-24T09:58Z (UTC).
- Observed: Task Launcher goal rkb-comments is active, lane comments; the goal_ref points directly to RKB_COMMENTS_HANDOFF.md. The scheduler now reports interval_minutes=20. Next scheduled launch reported at 2026-12-24T10:18:26Z (12:18:26 Europe/Tallinn).
- Decision: keep 20-minute cadence. A scheduled window is an opportunity for independent work, not a mandatory Kaggle run. Prompt-level overlap rule governs: if the previous chat or kernel is active/uncertain, inspect and append findings only.
- Current first job: c6ca578c-0638-4f5e-9faa-f9cde5945c10 in chat 6b2ceac0-32ac-83eb-9520-0c3b2ecd8605; last confirmed sent/model_status=started, progress note still referenced main. Do not treat it as complete.
- Important: read-reply inspection attempts remained queued, so the exact full first user prompt/reply could not be independently retrieved through the launcher during this check. The owner's observation that this chat showed Hippel content is therefore recorded as owner-reported; the progress note's wrong main reference is independently observed.
- No Kaggle run, Notebook edit or writer action is proven by this window's launcher status.