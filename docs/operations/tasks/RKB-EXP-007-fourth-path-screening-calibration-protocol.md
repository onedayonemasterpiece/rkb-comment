# RKB-EXP-007 — Extend the frozen screening benchmark to Gemini Live caller four

**Task ID:** RKB-EXP-007  
**Problem Key:** screening.fourth-path-live-calibration-protocol  
**Task type:** INVESTIGATION  
**Priority:** P1  
**Status:** DRAFT — protocol addendum only; no provider call or Main writer.  
**Role sponsor:** FQO  
**Dependencies:** RKB-EXP-001 frozen three-text-caller method; RKB-FIOO-006 selected Gemini Live 1 / Live Interactions v1beta contract; RKB-FIOO-015 production caller evidence schema when accepted.  
**Canonical repository:** `onedayonemasterpiece/rkb-comment`, default branch `main`.

## Outcome

Extend the existing paired post-screening calibration method to four independent callers:
1. OpenCode native tool;
2. standard Gemini GenerateContent;
3. hosted Gemma GenerateContent;
4. Gemini Live 1 via Live Interactions v1beta.

This task is only about screening decision quality. It is not the operational POST→COMMENT-DRAFT corpus, not comment-writing quality evaluation and not an owner-review gate for each production item.

## Protocol addendum

- Run identical source-derived benchmark posts with equivalent decision instructions and the same RKB evidence availability across all four modes.
- Preserve the existing label taxonomy, adjudication, denominators, stop rules, UR-025 and treatment of uncertain, incomplete and abstained results.
- Add Gemini Live model/interaction/session/tool-call/call IDs and shared-controller reservation/call/finalize/usage/cost accounting to the per-mode receipt schema.
- Count logical post×caller separately from physical model generations, function calls, CLI invocations, retries, tool turns, tokens/audio billing and cost.
- Compare yield, precision/recall, false negatives, abstention, evidence support/fidelity, validity, latency and controller-accounted cost for each caller.
- Report unavailable Live route or missing controller evidence as UNKNOWN, never as zero quality or a silently optional caller.
- Keep the 30–50-post EXP-004/003 source-complete benchmark sample separate from the operational stream of live POST→COMMENT-DRAFT pairs produced from the expanding monitor/crawler feed.

## Boundary

No provider send, controller reservation, Notebook write/run, VK read/write, DB/Dataset write, credential/secret read, threshold change, new queue/service or new data plane. EXP-002 owns paired execution after all four callers and benchmark labels are separately accepted. LIVE-001/DRAFT-002/DRAFT-003 separately validate the downstream comment writer during commissioning.

## Acceptance

- A frozen protocol addendum covers Gemini Live as required fourth screening caller.
- Common input/output schema, labels, denominators, abstention, evidence fidelity, latency and controller cost treatment are explicit.
- The addendum preserves the existing EXP-001 method and does not change UR-025 or acceptance thresholds.
- Fetched-back document SHA is recorded in the single task registry.

## Closure

DONE only when the sponsor accepts the source-backed four-caller protocol addendum. No model run is part of this investigation.
