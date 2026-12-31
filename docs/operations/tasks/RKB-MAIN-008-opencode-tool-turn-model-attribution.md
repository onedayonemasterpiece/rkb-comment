# RKB-MAIN-008 — exact OpenCode tool-turn model attribution

## Identity and lifecycle

- **Task ID:** RKB-MAIN-008
- **Problem Key:** `inference.opencode.native-tool-turn-model-correlation`
- **Status:** DISPATCHED — attempt #1. Request `rkb-main008-opencode-turn-attribution-20261231T0208CET-7f4a1b6c`; Launcher job `8b19d013-e3cd-400f-a98b-4715fe39f7cf`, chat `6b35a0d8-c2f8-83eb-9b30-2ec081278f97`, delivery SENT, model started `2026-12-31T00:25:11.530Z`, execution=started. Task-specific claim / CHANGE START not yet confirmed; do not enter the child handoff or overlap its two authorized paths.
- **Type / priority:** SUPPORTING_CODE / P0
- **Sponsor:** Global Driver (OpenCode/Main integration); FIOO is the downstream consumer through RKB-FIOO-009.
- **Dependency:** RKB-MAIN-004 (DONE; native OpenCode `rkb_search` adapter).
- **Consumer:** RKB-FIOO-009 (IN_PROGRESS; needs the provider/model of the exact native RKB tool turn).
- **Exact target:** Existing PR #12 source branch `chatgpt/rkb-main004-opencode-native-v2-20261229`, current reviewed head `b30f61de30f94c252bd37225432c92ee47c5179f`. Extend this existing native adapter PR; do not create a parallel CLI/plugin or change its base. PR #12 remains OPEN / unmerged.

## User-visible outcome

An ordinary Main OpenCode `rkb_search` call can be attributed to the actual provider and model that produced that exact tool call. FIOO-009 can distinguish the caller from unrelated source-triage requests or a configured default, and preserve the attribution alongside the correlated CLI result. A missing attribution must remain absent/UNKNOWN in evidence and must not suppress a valid CLI result.

## Observed failure and root cause

The accepted Main `/42` native-tool receipt records tool invocation `c6f81730-4ef6-4973-ae57-024892510898`, but its `providerCall.executed=false` and `providerResult.executed=false`; it cannot associate that exact `rkb_search` tool call with a provider/model. The existing plugin at `.opencode/plugins/rkb-search/index.ts` returns only `JSON.stringify(result)` from the shared CLI and discards the parent OpenCode message identity. Catalogue defaults and other requests in the same session are not a valid substitute.

This is not a provider availability, credential or Kaggle outage. The public OpenCode plugin API supplies `context.sessionID`, `context.messageID`, and `context.id` to `execute`; `ctx.session.context({ sessionID })` returns session messages; an assistant message contains its exact `id`, `model.providerID`, `model.id` and tool content parts with `id` and `name`. Sources: [plugin execution context and session API](https://opencode.ai/docs/build/plugins/server/) and [assistant message / tool-part schema](https://opencode.ai/docs/build/api/).

## Smallest implementation

Modify only these two paths on the exact PR #12 branch:

1. `.opencode/plugins/rkb-search/index.ts`
2. `tests/opencode/test_rkb_search_plugin_v2.py`

Inside the existing `rkb_search` execute callback, use the public `ctx.session.context({ sessionID: context.sessionID })` API and the invocation's exact `context.messageID` / `context.id`. Attribute provider/model only when all of the following hold in the same assistant message:
- `message.id === context.messageID` and `message.type === "assistant"`;
- its content has a tool part with `type === "tool"`, `id === context.id`, and `name === "rkb_search"`;
- `message.model.providerID` and `message.model.id` are non-empty strings.

Attach only this bounded correlation metadata to the existing returned CLI result: assistant message ID, tool-call ID, provider ID and model ID. Do not return message text, prompts, tool arguments, credential IDs, credentials, or the full session transcript. Do not read the session's default/current model, infer from another assistant message, or fall back to catalogue/default model. If the exact message/tool match is unavailable, preserve the CLI result unchanged and omit attribution.

## Distinguishing regression and acceptance

Add one focused regression to the existing native OpenCode test:
- the session context includes at least two assistant messages with different model identities;
- the tool execution context points to one exact assistant message and one exact `rkb_search` tool-part ID;
- the returned receipt contains only the provider/model from that exact message and the exact message/tool IDs, never the other model or a session default;
- when the exact message/tool match is absent, the CLI result is still returned but model attribution is omitted.

Use the existing OpenCode v2.7.0 test route and existing zero-cost model configuration only when already available and verified as zero-cost. Do not select or probe a new provider/model, make a paid request, or access/copy credentials. If the focused test would require spend, a new runtime or a new credential route, do not make that call; preserve the partial diff and report the exact boundary. Do not run the live Dataset test merely to revalidate unchanged PG/CLI behavior.

Acceptance:
1. Only the two authorized paths changed; shared CLI and Main Notebook remain untouched.
2. The focused distinguishing regression passes in the existing supported OpenCode runtime, with exact command, runtime version, result and receipt.
3. The plugin still returns the exact existing correlated CLI frame and evidence; the new metadata is sourced only from the same exact OpenCode assistant/tool call.
4. Source diff is within the line budget and the pre-PR self-check table below is included in the PR description. No merge or deployment.

## Line budget

- Production: at most **20 added/changed lines** in the plugin; no unrelated edits.
- Test: at most **40 added/changed lines** in the existing test file.
- No new files, dependencies or runtime installation.

## Explicit non-goals

No Main Notebook/kernel edit, push/run/cancel, Dataset/DB/SQL mutation, PostgreSQL/CLI change, provider selection, provider probe, model retry/fallback/rotation, credential or controller access, new session state/cache/queue/timer/gate/transport/service, MCP path, new search algorithm, test against live Dataset, PR merge, deployment, or cleanup of unrelated/dirty files.

## Required development procedure

Before code planning or writing, read and obey [devserver-simplicity](https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md) (exact required link).

- Use a unique immediate desktop Launcher child attempt and a unique request/workspace key. Build in an isolated Source Handoff from the exact PR #12 head above; never enter the canonical checkout or another handoff. Fetch and verify the exact current remote branch head before writing.
- Post the executor's own `[TASK CLAIM RKB-MAIN-008]` and `[CHANGE START]` in the active canonical Slack thread before edits. Preserve all prior request/job/chat IDs. Do not claim or write if a fresh conflicting writer is found.
- Keep the implementation and test within the exact paths, line budgets, and acceptance above. If OpenCode v2.7.0 does not expose the documented context shape, prove that with the focused test and stop; do not guess at another internal API.
- No PR merge, Notebook/Kaggle operation, provider probe or deployment.

## Devserver-simplicity §6 pre-PR self-check

Include and complete this table in the PR description, one row per added element:

| added element | concrete failure it handles (observed) | existing mechanism checked and why it is not enough | kept / deleted |
|---|---|---|---|
| Exact assistant/tool-call attribution metadata | Main /42 receipt contains a real native `rkb_search` invocation but no provider/model correlation for that exact message | The current plugin preserves only the CLI invocation ID/result; the documented OpenCode `messageID` / tool `id` plus assistant message `model` are the existing source of truth | Keep only this minimal correlation; no fallback or extra state |

Also state: net production lines (+/-) and budget; what was deliberately not added; what was deleted; and how the user sees the result live (a merged PR or green test alone is not deployment or Main acceptance).

## Immediate next action

After a fresh exact-head/ownership check, create the isolated handoff, implement the smallest two-file change, run the focused no-paid regression in the existing supported OpenCode runtime, and post a factual `[CHANGE RESULT]` in the canonical Slack thread. Keep this task IN_PROGRESS only after confirmed delivery/model start and the executor's task-specific claim. Do not report the parent RKB product accepted.
