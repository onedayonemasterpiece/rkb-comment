# RKB Comments — Task Launcher entry point

**Persistent goal ID:** rkb-comments  
**Repository:** [onedayonemasterpiece/rkb-comment](https://github.com/onedayonemasterpiece/rkb-comment)  
**Goal contract:** [SHORTLIST_GOAL.md](SHORTLIST_GOAL.md)  
**Shared current context:** [RKB_COMMENTS_CONTEXT.md](RKB_COMMENTS_CONTEXT.md)  
**Chronological evidence log:** [RESTORE_CONTEXT.md](../../RESTORE_CONTEXT.md)

This file is the launcher entry point for every autonomous window. The task is exclusively the rkb-comments project. Read the goal contract and the shared current context before acting. The context note records prior work, measurements, accepted decisions, failed approaches and the next action. Continue from that state; do not reconstruct the project from scratch or treat this as a first-time task.

## What the recurring windows must do

Each window must inspect the latest real Notebook source and live outputs, visually review the actual available candidate/audit material, analyze every required monitor/crawler metric, and make evidence-backed engineering decisions. When a change is justified, modify the smallest relevant part of the existing Notebook or its existing launcher/configuration path, test it, launch the next real run through the existing DevCoveer RKB route when safe, inspect the result and update the shared context and evidence log before ending.

This is an iterative engineering/control task, not a request for a status report or documentation-only exercise. Do not repeat work already recorded in the shared context.

## Scope

Build and tune a durable, balanced pipeline that:
- monitors active guide communities and personal profiles;
- discovers and evaluates new public communities/profiles through the crawler;
- reads new posts, runs deterministic prefilter and OpenCode triage;
- stores only posts that satisfy all UR-025 conditions in the high-confidence shortlist;
- preserves state and produces fully comparable per-run receipts.

The goal ends at the exact shortlist handoff. **Do not write final comments, perform downstream comment research/drafting or publish anything in VK.** Do not enable the VibePublish writer.

## Source of truth and continuity

- [SHORTLIST_GOAL.md](SHORTLIST_GOAL.md) is the authoritative acceptance contract.
- [RKB_COMMENTS_CONTEXT.md](RKB_COMMENTS_CONTEXT.md) is the shared working memory: every window must read it first and update it at the end.
- [RESTORE_CONTEXT.md](../../RESTORE_CONTEXT.md) is the append-only detailed evidence history.
- [USER_REQUIREMENTS.md](../requirements/USER_REQUIREMENTS.md) contains owner requirements. Do not invent or silently relax them.
- [Devserver simplicity skill](https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md) is mandatory before engineering changes.

Never use conversation history, a different goal, or an unrelated project as a substitute for these files. If the context note conflicts with the original requirements or goal contract, the original requirements/goal contract take precedence and the conflict must be recorded and resolved.