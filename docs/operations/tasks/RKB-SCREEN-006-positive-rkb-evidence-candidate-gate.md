## ACCEPTED IMPLEMENTATION — 2027-01-02 — PR #29 merged to canonical main

- Tested feature head: `a13dd6e19bd4ffd8e5269b9493e2faa1e9a3fb3f`.
- Normal PR: [#29](https://github.com/onedayonemasterpiece/rkb-comment/pull/29), closed/merged at `2027-01-02T15:54:47Z`; merge commit `0b9c3843928d4d471adfcbf39fe02253cab44f08`.
- GitHub metadata confirms `merged=true`, base `main`, exact tested head above, and exactly two changed paths: `scripts/production/rkb_screening.py`, `tests/test_rkb_screening.py`.
- Focused offline test from the child RESULT / PR body: `pytest -q tests/test_rkb_screening.py -p no:cacheprovider` → `50 passed in 0.10s`. The distinguishing regression rejects an unavailable RKB result despite otherwise valid UR-025 fields.
- Exact tested-head combined status read returned no published checks/statuses. Repository permissions read shows `admin=true` and `push=true`; the active root also records `main protected=false`, no required contexts and no rulesets. There was no required-check gate and no bypass/forged status. The independent METRIC-003 child owns the new workflow/check-run work; do not duplicate that scope.
- Source-only acceptance complete. No Notebook/Main runtime, provider, SQL/DB/Dataset/SQLite, or VK action occurred. SCREEN-001 remains open on its separate runner/Notebook dependencies.

**Status: DONE** — source implementation, exact two-file scope, focused regression, PR merge and tested-main ancestry are accepted. This does not accept SCREEN-001 or the overall product.
 
# RKB-SCREEN-006 — Positive candidate admission requires real RKB evidence

- **Task ID:** RKB-SCREEN-006
- **Problem Key:** `screening.ur025-positive-evidence-admission`
- **Type / priority:** SUPPORTING_CODE / P0
- **Status:** READY — independent source/test prerequisite
- **Sponsor:** Global Driver; FQO review
- **Consumer:** RKB-SCREEN-001 (NOTEBOOK_CODE / P0)
- **Dependency:** RKB-SCREEN-005 DONE; no Main Notebook, provider, or Kaggle operation is required for this source-only slice.

## User-visible outcome

The production screening path can admit a post to the positive candidate registry only when the immutable UR-025 intersection passes and the same result contains complete, directly subject-matched RKB passage evidence. Unavailable, unsearched, not-applicable, partial, unsupported, or incomplete RKB outcomes remain auditable but cannot become positive candidates.

## Observed failure and root cause

The source-native embedded monitor code is in Main Notebook `notebooks/main/rkb-vk-comments-monitor.ipynb`, blob `0d8213027c959ade7d418bfd50beb0c1b89df5b8`, cell 1. Its `high_confidence_comment_candidate()` rejects `not_searchable`, `partial`, and `not_found_in_checked_queries`, but explicitly allows the RKB screening statuses `unavailable`, `not_checked`, and `not_applicable`. For `status == "supported"` it checks the assessment fields and presence of supporting passage IDs, but does not verify that those IDs correspond to actual evidence records with a source and locator.

That contradicts the current RKB-SCREEN-001 contract: unavailable, uncertain, incomplete, negative, and unsupported outcomes must stay in the audit and must not enter the positive registry. The current module/test extraction is already accepted: `scripts/production/rkb_screening.py` blob `776cbe83e07dc191e2dcae5fdda57f48ebacb086`; `tests/test_rkb_screening.py` blob `fc4178e87399bfa1f5ca7fcdf96d224ec9dcb79e`.

## Exact implementation scope

Only these two paths may be changed:

1. `scripts/production/rkb_screening.py`
2. `tests/test_rkb_screening.py`

Add one pure exported predicate, named `is_positive_evidence_candidate(triage)`, and focused tests. Reuse the existing module types/helpers. Do not modify Main Notebook or any runtime, storage, or provider path.

The predicate returns true only when all of the following hold:

- UR-025 remains unchanged: `decision == "keep"`, `history_relevance == "strong"`, `historical_anchor == "strong"`, `regional_relevance` is one of `explicit`, `implicit`, or `comparison`, `commentability == "high"`, and `media_unverified is False`. Preserve the existing exclusion of `social_fit == "intrusive"`.
- `rkb_screening` is a mapping with `status == "supported"`, `basis == "supported"`, `relation == "direct_subject"`, `anchor_strength == "strong"`, and `commentability == "high"`.
- `supporting_passage_ids` is a non-empty, valid list; at least one actual `evidence` mapping has a matching `passage_id` plus non-empty `source_id`, `locator`, and passage body/text.
- Retrieval is complete: `retrieval_incomplete is False`, and the non-empty search list contains only successful, complete search records.

Malformed, missing, unavailable, `not_checked`, `not_applicable`, `not_searchable`, partial, not-found, non-direct, unsupported, or incomplete evidence returns false. The predicate must not make a provider request or mutate its input.

## Distinguishing regression

The minimum red/green discriminator is a triage object whose UR-025 fields all pass but whose nested RKB result is `status="unavailable"`: the new predicate must return false. Also prove that a fully supported result with one matching real passage/source/locator and complete searches returns true, while missing/mismatched evidence and failed/incomplete searches return false.

## Validation and acceptance

- Run `pytest -q tests/test_rkb_screening.py -p no:cacheprovider`; all existing and new tests pass.
- Import the new public predicate from `scripts.production.rkb_screening`.
- Stay within a **40-line production delta** and a **70-line test delta**; prefer less.
- The PR contains only the two exact paths, is pinned to the tested commit SHA, and its required exact-head checks pass before the task owner merges it into current `main`.
- The parent RKB-SCREEN-001 remains open. Its later Main Notebook integration will import and apply this predicate before positive candidate admission, after the separately owned Main Notebook writer releases that physical workspace. This supporting-code task does not claim Notebook/runtime acceptance.

## Explicit non-goals

No Notebook edits; no SQLite/DB/Dataset/SQL access or writes; no Kaggle push/run; no VK reads or writes; no model/provider call; no runtime/service/restart; no new schema, table, queue, state, counter, retry, polling, timer, controller, transport, or recovery mechanism; no changes to UR-025 semantics; no comment generation or publication.

## Development instructions

Read and obey [devserver-simplicity](https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/skills/devserver-simplicity/SKILL.md) before planning or editing. State who observes the failure, the exact observed failure/root component, the line budget, the one distinguishing test, and explicit non-goals. Keep the fix in the existing module and test path.

Before PR, provide this self-check table:

| added element | concrete failure it handles (observed) | existing mechanism checked (file:line) and why it is not enough | kept / deleted |
|---|---|---|---|
| positive-evidence predicate | UR-025-perfect triage with RKB unavailable/not-checked can currently pass the embedded candidate predicate | Main Notebook cell 1 `high_confidence_comment_candidate()`; it allows unavailable/not_checked/not_applicable and does not correlate passage IDs to actual evidence | Keep one pure module predicate; delete no existing mechanism |
| focused regression | The above invalid case currently lacks an isolated test | `tests/test_rkb_screening.py` covers assessment passage IDs but not the final positive-candidate admission intersection | Keep only contract tests for the new predicate |

Report the exact changed paths, source diff/commit SHA, line delta, the distinguishing test output, and whether the PR is merged and verified on current `main`. Do not claim product acceptance from offline tests alone.
