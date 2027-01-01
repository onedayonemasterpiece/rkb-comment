## CURRENT OWNER CLARIFICATION — 2027-01-01 — commission the single-runner production path

Production uses exactly one selected inference backend per original post; that provider owns screening, RKB research and the optional draft. Do not send one operational post to all four models and do not call Gemini Live as a second model just to draft after another provider screens. Each provider option must be independently qualified, while EXP-002 alone compares all four on the same lab originals. Every reviewed pair must identify the actual provider/model/tier and any safe pre-send fallback. For Live-selected posts, preserve one persistent interaction with repeated model-directed RKB CLI tool calls in the same session.

---
# RKB-DRAFT-003 — Commission and owner-validate the autonomous post-to-comment pipeline

**Task ID:** RKB-DRAFT-003  
**Problem Key:** comment.pipeline.owner-supervised-commissioning  
**Task type:** RUNTIME_DELIVERY / P1  
**Priority:** P1  
**Status:** DRAFT — requires natural live POST→COMMENT-DRAFT pairs produced by RKB-INFER-001's one-provider-per-post route, with independent Main acceptance of all four provider options.  
**Role sponsor:** Global Driver / Product Value Owner; FQO provides independent quality review  
**Dependencies:** RKB-SCREEN-001; RKB-INFER-001; RKB-LIVE-001 when Live is selected; RKB-FIOO-018 multi-tool Live handler; RKB-DRAFT-002; MAIN-010/FIOO-010/FIOO-011/FIOO-015 independent provider acceptance; Main crawler/source-acquisition path; EXP-002 lab-only four-caller calibration as quality gate before unattended publication.  
**Output consumer:** RKB-VK-003 production-mode activation.  
**Target:** integrated Main kernel `154177798`; canonical live pair list persisted by DRAFT-002.  
**Canonical repository:** `onedayonemasterpiece/rkb-comment`, default branch `main`.

## Purpose — one-time commissioning, not permanent manual approval

The goal is to verify that the whole machine reliably reads fresh real posts and writes useful historical-context comments. Owner review is a finite commissioning/debugging phase. It is not a permanent per-post approval queue and must not become an operating dependency after go-live.

The owner sees actual pairs generated from fresh originals gathered by the ordinary Main monitor/crawler across its expanding configured public-source set:

**original VK post → proposed supplemental historical comment**

The live accumulating pair list is the real operational corpus for this validation. It is not a fixed 30–50-post export or synthetic benchmark. The 30–50-post EXP-004/003 sample is a separate four-caller screening-calibration benchmark only.

## Commissioning procedure

1. Run the normal monitor/crawler against its actual configured and expanding set of public communities/profiles. Preserve source, wall/page, post identity, timestamps and original text.
2. Apply the one selected production provider to each post. That provider performs screening and RKB research and returns the optional draft only when useful evidence genuinely supplements the post. A valid review/abstention is terminal; fall back only on proven pre-send or terminal accounted provider unavailability. EXP-002 separately runs the same benchmark originals through all four options.
3. The selected provider produces the proposed comment from the same post/evidence context. When Live is selected, one persistent interaction may make repeated CLI tool calls before its final decision/draft. DRAFT-002 persists the exact post→draft pair and provider/session/tool/CLI provenance.
4. Present real pairs in source order. The owner evaluates representative pairs and the overall quality of the pipeline, not as an endless per-pair approval operator.
5. For demonstrated defects, record the exact post/pair/revision and classify the issue: wrong eligibility, irrelevant RKB evidence, factual error, weak/unclear prose, repetition, citation/provenance mismatch, poor language/tone, abstention error, duplicate/correlation/persistence failure or latency/cost problem.
6. Fix the smallest demonstrated prompt, model, code, provenance, correlation or persistence defect. Re-run the distinguishing case on fresh natural posts and preserve before/after evidence.
7. Repeat commissioning iterations until the quality rubric and operational acceptance are met. The number of iterations is evidence-driven; the owner is not asked to approve every future post or comment.
8. Record one explicit owner acceptance of the **pipeline as a whole** and an enablement decision for autonomous production mode. That is the only owner gate for the transition. Once enabled, VK-003 publishes each eligible validated comment under the normal automated policy without waiting for per-pair owner approval.

## Comment quality rubric

A good comment must be:
- **clear and well written:** readable, coherent, natural in the post's language, with a precise point and no filler;
- **specific and substantive:** adds a concrete historical fact, context, explanation or connection, not a vague generic statement;
- **accurate and justified:** each factual claim is supported by actual RKB passages, with exact source/passage/page provenance;
- **useful:** helps the audience understand something not already stated in the original post;
- **complementary:** does not copy, paraphrase or merely summarize the post;
- **appropriately scoped:** dates, identities, chronology and causal language are conservative; uncertainty or conflicting evidence leads to qualification or abstention;
- **publishable:** concise, respectful and context-aware, without invented quotations, sources or claims.

The evaluator must explicitly test examples where RKB has no material additional information, the retrieval is incomplete, evidence conflicts, the post is off-topic, the source text is ambiguous, or the model could easily produce a plausible but unsupported detail. These must abstain or qualify rather than fabricate.

## Finite exit criteria

Commissioning is accepted only when:
- real pairs come from multiple normal cycles and the currently configured/expanding source set, not hand-picked/synthetic posts;
- screening selects only genuinely commentable posts with directly relevant, useful RKB evidence;
- observed pairs satisfy the quality rubric across varied historical subjects and source languages represented in the feed;
- factual claims, source IDs, passages and printed pages reconcile exactly to the actual same-turn CLI evidence;
- weak/no-value/contradictory/incomplete cases abstain correctly;
- no repeated/duplicated comments, wrong post associations, malformed output or dropped pair records are observed in the tested cycles;
- all four provider options have independent runtime/controller acceptance, while each production pair shows exactly one selected provider and only evidence-backed pre-send fallback; Live repeated tool calls remain in one session with complete usage accounting; operational metrics show acceptable latency/cost;
- demonstrated defects are fixed and the distinguishing tests/cycles pass after the fixes;
- the owner explicitly accepts the pipeline once and authorizes transition to autonomous production mode.

A synthetic fixture, aggregate quality score or single hand-picked example cannot substitute for live real pairs. The fixed EXP-004/003 sample and EXP-002 calibration remain separate screening-quality evidence.

## Post-acceptance operating model

After the one-time commissioning acceptance, do not request owner approval for each pair, each comment, each monitoring cycle or each publication. VK-003 owns autonomous publication under the accepted eligibility, grounding, safety and rate-limit policy. DRAFT-002 continues to expose the live report list:
- original post URL and full source identity;
- final comment text;
- actual published comment URL/ID and timestamp;
- RKB evidence/provenance;
- model/session/invocation/controller receipt and operational status.

Exceptions are reported as skipped/abstained/failed with a reason; the system does not publish unsupported content or pause the whole crawler. Repeated scheduled monitoring runs continue independently.

## Safety and execution boundary

During commissioning, VK comment writes remain zero. After the one-time owner go-live decision, VK writes are permitted only through VK-003's existing authorized write path, with stable idempotency, exact post association, rate-limit enforcement and reconciliation of uncertain outcomes. DB/Dataset writes remain zero. No raw secrets, alternate API routes, direct-key calls, new controller, second runtime, queue, daemon or service.

## Closure

DONE only when the owner has explicitly accepted the pipeline as a whole for autonomous production mode after successful real-pair iterations. This closes the commissioning gate; it is not a recurring per-pair approval duty. VK-003 then operates on its scheduled cycles without manual approval of individual pairs.
