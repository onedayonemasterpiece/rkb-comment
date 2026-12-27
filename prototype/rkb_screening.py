"""Bounded model-assisted historical-basis screening over local RKB tool results.

No database connection or SQL lives here. OpenCode invokes the local read-only
RKB tool in the same screening run; this module binds returned passage IDs to
that tool call before validating the model assessment.
"""
from __future__ import annotations

import hashlib
import json
from uuid import UUID

from collections.abc import Mapping
from typing import Any

MAX_QUERIES = 2
MAX_QUERY_CHARS = 240
MAX_EVIDENCE_PER_QUERY = 4
MAX_EVIDENCE_TOTAL = 6
MAX_EXCERPT_CHARS = 1200

RELATIONS = {"direct_subject", "contextual_only", "incidental_overlap", "unrelated"}


def _get(value: Any, name: str, default: Any = None) -> Any:
    return value.get(name, default) if isinstance(value, Mapping) else getattr(value, name, default)


def validate_query_plan(value: Any, *, decision: str) -> list[str]:
    """Accept only a small, model-authored plan grounded in the current post."""
    if not isinstance(value, list) or len(value) > MAX_QUERIES:
        raise ValueError("RKB query plan must contain at most two queries")
    if decision not in {"keep", "maybe", "exclude"}:
        raise ValueError("invalid initial triage decision")
    queries, seen = [], set()
    for raw in value:
        if not isinstance(raw, str):
            raise ValueError("RKB search query must be text")
        query = " ".join(raw.split()).strip()
        if not 8 <= len(query) <= MAX_QUERY_CHARS:
            raise ValueError("RKB search query must contain 8..240 characters")
        key = query.casefold().replace("ё", "е")
        if key not in seen:
            queries.append(query)
            seen.add(key)
    if decision == "exclude" and queries:
        raise ValueError("excluded posts must not schedule an RKB search")
    return queries


def _normalize_fused_search_result(result: Any, *, query: str) -> dict[str, Any]:
    """Adapt RKB kaggle_search.SearchResult without reimplementing retrieval."""
    incomplete = _get(result, "incomplete")
    limitation = _get(result, "limitation")
    raw_evidence = _get(result, "evidence")
    if type(incomplete) is not bool or not isinstance(limitation, str) or not isinstance(raw_evidence, (list, tuple)):
        return {"status": "unavailable", "query": query, "reason": "invalid_fused_search_result", "evidence": []}

    evidence = []
    seen = set()
    for item in raw_evidence:
        passage_id = _get(item, "passage_id")
        source_id = _get(item, "source_id")
        body = _get(item, "body")
        bibliography = _get(item, "bibliography")
        locator = _get(item, "locator")
        provenance = _get(item, "source_provenance", {})
        title = next(
            (_get(provenance, key) for key in ("title", "source_title", "work_title", "name")
             if isinstance(_get(provenance, key), str) and _get(provenance, key).strip()),
            "",
        )
        if (
            not isinstance(passage_id, str) or not passage_id.strip() or passage_id in seen
            or not isinstance(source_id, str) or not source_id.strip()
            or not isinstance(body, str) or not body.strip()
        ):
            continue
        evidence.append({
            "passage_id": passage_id,
            "source_id": source_id,
            "title": title[:200],
            "locator": (locator if isinstance(locator, str) else "")[:240],
            "citation": (bibliography if isinstance(bibliography, str) else "")[:600],
            "text": body[:MAX_EXCERPT_CHARS],
        })
        seen.add(passage_id)
        if len(evidence) >= MAX_EVIDENCE_PER_QUERY:
            break

    return {
        "status": "ok",
        "mode": "hybrid",
        "query": query,
        "reason": "",
        "incomplete": incomplete,
        "limitation": limitation[:120],
        "evidence": evidence,
    }


def normalize_search_result(result: Any, *, query: str) -> dict[str, Any]:
    """Normalize either RKB QueryResult or the underlying local SearchResult."""
    status, mode = _get(result, "status"), _get(result, "mode")
    if status is None and mode is None and _get(result, "incomplete") is not None:
        return _normalize_fused_search_result(result, query=query)

    reason = _get(result, "reason")
    if status != "ok" or mode != "hybrid":
        safe_reason = reason if isinstance(reason, str) and reason else (
            str(status) if status is not None else "search_unavailable"
        )
        return {"status": "unavailable", "query": query, "reason": safe_reason[:80], "evidence": []}

    raw_evidence = _get(result, "evidence", ())
    if not isinstance(raw_evidence, (list, tuple)):
        return {"status": "unavailable", "query": query, "reason": "invalid_evidence", "evidence": []}
    evidence, seen = [], set()
    for item in raw_evidence:
        if _get(item, "kind") != "source":
            continue
        passage_id, body = _get(item, "id"), _get(item, "text")
        metadata, dependencies = _get(item, "metadata", {}), _get(item, "dependencies", {})
        source_ids = _get(dependencies, "source_ids", ())
        if (
            not isinstance(passage_id, str) or not passage_id.strip() or passage_id in seen
            or not isinstance(body, str) or not body.strip()
            or not isinstance(source_ids, (list, tuple)) or len(source_ids) != 1
            or not isinstance(source_ids[0], str) or not source_ids[0].strip()
        ):
            continue
        title = _get(metadata, "title")
        provenance = _get(metadata, "source_provenance", {})
        if not isinstance(title, str) or not title.strip():
            title = next(
                (_get(provenance, key) for key in ("title", "source_title", "work_title", "name")
                 if isinstance(_get(provenance, key), str) and _get(provenance, key).strip()),
                "",
            )
        citation, locator = _get(metadata, "citation"), _get(metadata, "locator")
        evidence.append({
            "passage_id": passage_id,
            "source_id": source_ids[0],
            "title": (title if isinstance(title, str) else "")[:200],
            "locator": (locator if isinstance(locator, str) else "")[:240],
            "citation": (citation if isinstance(citation, str) else "")[:600],
            "text": body[:MAX_EXCERPT_CHARS],
        })
        seen.add(passage_id)
        if len(evidence) >= MAX_EVIDENCE_PER_QUERY:
            break
    return {
        "status": "ok", "mode": "hybrid", "query": query, "reason": "",
        "incomplete": True, "limitation": "bounded_hybrid_top_k", "evidence": evidence,
    }


def collect_rkb_tool_evidence(stdout: Any, expected_queries: Any) -> dict[str, Any]:
    """Accept only same-run results returned by OpenCode's actual rkb_search calls."""
    def unavailable(reason: str, *, searches=None, evidence=None, snapshot=None,
                    retrieval_incomplete: bool = True, limitations=None) -> dict[str, Any]:
        return {
            "status": "unavailable",
            "reason": reason,
            "queries": list(expected_queries) if isinstance(expected_queries, (list, tuple)) else [],
            "searches": searches or [],
            "evidence": evidence or [],
            "available_passage_ids": [item["passage_id"] for item in (evidence or [])],
            "snapshot": snapshot,
            "retrieval_incomplete": retrieval_incomplete,
            "limitations": limitations or [],
            "tool_invocations": [],
        }

    if not isinstance(stdout, str) or not stdout.strip():
        return unavailable("missing_opencode_transcript")
    if not isinstance(expected_queries, (list, tuple)) or not 1 <= len(expected_queries) <= MAX_QUERIES:
        return unavailable("invalid_expected_queries")
    queries = []
    for raw_query in expected_queries:
        if not isinstance(raw_query, str):
            return unavailable("invalid_expected_queries")
        query = " ".join(raw_query.split())
        if not 8 <= len(query) <= MAX_QUERY_CHARS or query != raw_query:
            return unavailable("invalid_expected_queries")
        if query in queries:
            return unavailable("duplicate_expected_query")
        queries.append(query)

    tool_parts = []
    for line in stdout.splitlines():
        try:
            event = json.loads(line)
        except (TypeError, ValueError):
            continue
        if not isinstance(event, Mapping) or event.get("type") != "tool_use":
            continue
        part = event.get("part")
        if isinstance(part, Mapping) and part.get("tool") == "rkb_search":
            tool_parts.append(part)
    if not tool_parts:
        return unavailable("rkb_tool_not_called")

    def unique_object(pairs):
        value = {}
        for key, item in pairs:
            if key in value:
                raise ValueError("duplicate_json_key")
            value[key] = item
        return value

    def snapshot_identity(value):
        if not isinstance(value, Mapping):
            raise ValueError("snapshot_missing")
        coverage = value.get("coverage")
        required = (
            isinstance(value.get("dataset_slug"), str)
            and value.get("dataset_slug") == "zigomaro/rkb-pg-checkpoints"
            and type(value.get("dataset_version")) is int
            and value["dataset_version"] > 0
            and isinstance(value.get("manifest_sha256"), str)
            and len(value["manifest_sha256"]) == 64
            and all(c in "0123456789abcdef" for c in value["manifest_sha256"])
            and isinstance(value.get("database_generation"), str)
            and bool(value["database_generation"])
            and type(value.get("base_sequence")) is int
            and value["base_sequence"] >= 0
            and isinstance(value.get("snapshot_time"), str)
            and bool(value["snapshot_time"])
            and isinstance(coverage, Mapping)
            and type(coverage.get("source_heads")) is int
            and coverage["source_heads"] > 0
            and type(coverage.get("min_sequence")) is int
            and coverage["min_sequence"] >= 0
            and type(coverage.get("max_sequence")) is int
            and coverage["min_sequence"] <= coverage["max_sequence"] <= value["base_sequence"]
            and type(value.get("applied_sequence")) is int
            and value["applied_sequence"] >= value["base_sequence"]
            and isinstance(value.get("postgres_version"), str)
            and value["postgres_version"].startswith("17")
            and value.get("pgvector_version") == "0.8.4"
        )
        if not required:
            raise ValueError("snapshot_metadata_invalid")
        return (
            value["dataset_slug"], value["dataset_version"], value["manifest_sha256"],
            value["database_generation"], value["base_sequence"], value["snapshot_time"],
            json.dumps(dict(coverage), sort_keys=True, separators=(",", ":")),
            value["applied_sequence"], value["postgres_version"], value["pgvector_version"],
        )

    searches, evidence, passage_ids, invocation_ids = [], [], set(), set()
    seen_queries, seen_tool_ids = set(), set()
    snapshot = None
    snapshot_key = None
    limitations = []
    any_incomplete = False
    any_snapshot_empty = False
    any_failed = False
    for part in tool_parts:
        if part.get("type") != "tool":
            return unavailable("rkb_tool_event_invalid", searches=searches, evidence=evidence, snapshot=snapshot)
        tool_id, message_id, session_id = part.get("id"), part.get("messageID"), part.get("sessionID")
        if any(not isinstance(item, str) or not item or len(item) > 256
               for item in (tool_id, message_id, session_id)):
            return unavailable("rkb_tool_event_identity_missing", searches=searches, evidence=evidence, snapshot=snapshot)
        if tool_id in seen_tool_ids:
            return unavailable("duplicate_rkb_tool_call", searches=searches, evidence=evidence, snapshot=snapshot)
        seen_tool_ids.add(tool_id)

        state = part.get("state")
        request = state.get("input") if isinstance(state, Mapping) else None
        query = request.get("query") if isinstance(request, Mapping) else None
        if not isinstance(query, str) or query not in queries:
            return unavailable("rkb_tool_query_mismatch", searches=searches, evidence=evidence, snapshot=snapshot)
        if query in seen_queries:
            return unavailable("duplicate_rkb_tool_query", searches=searches, evidence=evidence, snapshot=snapshot)
        seen_queries.add(query)
        if not isinstance(state, Mapping):
            return unavailable("rkb_tool_state_missing", searches=searches, evidence=evidence, snapshot=snapshot)

        state_status = state.get("status")
        if state_status == "error":
            any_failed = True
            searches.append({"query": query, "status": "unavailable", "reason": "tool_error",
                             "result_count": 0, "incomplete": True, "limitation": "tool_error"})
            if "tool_error" not in limitations:
                limitations.append("tool_error")
            continue
        if state_status != "completed":
            return unavailable("rkb_tool_state_invalid", searches=searches, evidence=evidence, snapshot=snapshot)

        output = state.get("output")
        if not isinstance(output, str) or len(output.encode("utf-8")) > 240 * 1024:
            return unavailable("rkb_tool_output_invalid", searches=searches, evidence=evidence, snapshot=snapshot)
        try:
            result = json.loads(
                output,
                object_pairs_hook=unique_object,
                parse_constant=lambda _: (_ for _ in ()).throw(ValueError("nonfinite_json")),
            )
        except (TypeError, ValueError):
            return unavailable("rkb_tool_output_invalid", searches=searches, evidence=evidence, snapshot=snapshot)
        if not isinstance(result, Mapping) or result.get("codec") != "rkb.local-search-result.v1":
            return unavailable("rkb_tool_result_codec_invalid", searches=searches, evidence=evidence, snapshot=snapshot)
        if (result.get("opencode_tool_call_id") != tool_id
                or result.get("opencode_message_id") != message_id
                or result.get("opencode_session_id") != session_id):
            return unavailable("rkb_tool_result_identity_mismatch", searches=searches, evidence=evidence, snapshot=snapshot)

        invocation_id = result.get("invocation_id")
        if not isinstance(invocation_id, str):
            return unavailable("rkb_tool_invocation_invalid", searches=searches, evidence=evidence, snapshot=snapshot)
        try:
            if str(UUID(invocation_id)) != invocation_id:
                raise ValueError("noncanonical_uuid")
        except (TypeError, ValueError):
            return unavailable("rkb_tool_invocation_invalid", searches=searches, evidence=evidence, snapshot=snapshot)
        if invocation_id in invocation_ids:
            return unavailable("duplicate_rkb_invocation", searches=searches, evidence=evidence, snapshot=snapshot)
        invocation_ids.add(invocation_id)

        expected_hash = hashlib.sha256(query.encode("utf-8")).hexdigest()
        if result.get("query_sha256") != expected_hash:
            return unavailable("rkb_tool_query_hash_mismatch", searches=searches, evidence=evidence, snapshot=snapshot)
        result_snapshot = result.get("snapshot")
        try:
            current_snapshot_key = snapshot_identity(result_snapshot)
        except (TypeError, ValueError):
            return unavailable("rkb_tool_snapshot_invalid", searches=searches, evidence=evidence, snapshot=snapshot)
        if snapshot_key is not None and current_snapshot_key != snapshot_key:
            return unavailable("rkb_tool_snapshot_changed_within_run", searches=searches, evidence=evidence, snapshot=snapshot)
        snapshot_key = current_snapshot_key
        snapshot = dict(result_snapshot)

        result_status = result.get("status")
        result_incomplete = result.get("result_incomplete")
        limitation = result.get("limitation")
        raw_evidence = result.get("evidence")
        if (not isinstance(result_status, str)
                or result_status not in {"evidence_returned", "no_passages_in_snapshot", "unavailable"}
                or type(result_incomplete) is not bool
                or not isinstance(limitation, str)
                or not isinstance(raw_evidence, list)
                or len(raw_evidence) > 3):
            return unavailable("rkb_tool_result_invalid", searches=searches, evidence=evidence, snapshot=snapshot)
        if limitation and limitation not in limitations:
            limitations.append(limitation)

        if result_status == "evidence_returned" and not raw_evidence:
            return unavailable("rkb_tool_evidence_missing", searches=searches, evidence=evidence, snapshot=snapshot)
        if result_status != "evidence_returned" and raw_evidence:
            return unavailable("rkb_tool_unexpected_evidence", searches=searches, evidence=evidence, snapshot=snapshot)

        for item in raw_evidence:
            if not isinstance(item, Mapping):
                return unavailable("rkb_tool_evidence_invalid", searches=searches, evidence=evidence, snapshot=snapshot)
            passage_id, source_id, body = item.get("passage_id"), item.get("source_id"), item.get("body")
            if (not isinstance(passage_id, str) or not passage_id.strip()
                    or not isinstance(source_id, str) or not source_id.strip()
                    or not isinstance(body, str) or not body.strip()):
                return unavailable("rkb_tool_evidence_invalid", searches=searches, evidence=evidence, snapshot=snapshot)
            if passage_id not in passage_ids:
                evidence.append({
                    "passage_id": passage_id,
                    "source_id": source_id,
                    "revision": item.get("revision"),
                    "locator": item.get("locator") if isinstance(item.get("locator"), str) else "",
                    "title": item.get("title") if isinstance(item.get("title"), str) else "",
                    "text": body[:MAX_EXCERPT_CHARS],
                    "citation": item.get("bibliography") if isinstance(item.get("bibliography"), str) else "",
                })
                passage_ids.add(passage_id)

        call_incomplete = result_incomplete or result_status == "no_passages_in_snapshot"
        any_incomplete = any_incomplete or call_incomplete
        any_snapshot_empty = any_snapshot_empty or result_status == "no_passages_in_snapshot"
        any_failed = any_failed or result_status == "unavailable"
        searches.append({
            "query": query,
            "status": "ok" if result_status == "evidence_returned" else result_status,
            "reason": "no_passages_in_snapshot" if result_status == "no_passages_in_snapshot"
                      else "search_unavailable" if result_status == "unavailable" else "",
            "result_count": len(raw_evidence),
            "incomplete": call_incomplete,
            "limitation": limitation,
        })

    for missing_query in queries:
        if missing_query not in seen_queries:
            any_failed = True
            any_incomplete = True
            searches.append({"query": missing_query, "status": "unavailable", "reason": "tool_call_missing",
                             "result_count": 0, "incomplete": True, "limitation": "tool_call_missing"})
            if "tool_call_missing" not in limitations:
                limitations.append("tool_call_missing")

    if evidence:
        status = "ready"
        reason = "partial_query_coverage" if (any_incomplete or any_failed) else ""
    else:
        status = "unavailable"
        reason = "no_passages_in_snapshot" if any_snapshot_empty else "search_incomplete"
    return {
        "status": status,
        "reason": reason,
        "queries": queries,
        "searches": searches,
        "evidence": evidence,
        "available_passage_ids": sorted(passage_ids),
        "snapshot": snapshot,
        "retrieval_incomplete": any_incomplete or any_failed,
        "limitations": limitations,
        "tool_invocations": sorted(invocation_ids),
    }


def summarize_search_results(results: Any) -> dict[str, Any]:
    """Never turn a failed or bounded search into a corpus-wide absence claim."""
    if not isinstance(results, list) or not results:
        return {"status": "unavailable", "reason": "no_search_attempts", "evidence": [], "searches": []}

    searches, evidence, seen, failed, limitations = [], [], set(), 0, []
    retrieval_incomplete = False
    for result in results[:MAX_QUERIES]:
        if not isinstance(result, Mapping):
            failed += 1
            continue
        status = result.get("status")
        failed += int(status != "ok")
        query, reason, hits = result.get("query", ""), result.get("reason", ""), result.get("evidence", [])
        incomplete, limitation = result.get("incomplete"), result.get("limitation")
        retrieval_incomplete = retrieval_incomplete or incomplete is True
        if isinstance(limitation, str) and limitation and limitation not in limitations:
            limitations.append(limitation)
        searches.append({
            "query": query if isinstance(query, str) else "",
            "status": status if isinstance(status, str) else "unavailable",
            "reason": reason if isinstance(reason, str) else "",
            "result_count": len(hits) if isinstance(hits, list) else 0,
            "incomplete": incomplete if type(incomplete) is bool else None,
            "limitation": limitation if isinstance(limitation, str) else "",
        })
        for item in hits if isinstance(hits, list) else []:
            if not isinstance(item, Mapping):
                continue
            passage_id = item.get("passage_id")
            if not isinstance(passage_id, str) or passage_id in seen:
                continue
            evidence.append(dict(item))
            seen.add(passage_id)
            if len(evidence) >= MAX_EVIDENCE_TOTAL:
                break
        if len(evidence) >= MAX_EVIDENCE_TOTAL:
            break

    if evidence:
        status, reason = "ready", "partial_query_coverage" if failed or retrieval_incomplete else ""
    elif failed or retrieval_incomplete:
        status, reason = "unavailable", "search_incomplete" if failed else "bounded_search_no_evidence"
    else:
        status, reason = "not_found_in_checked_queries", "no_relevant_source_passages_in_checked_queries"
    return {
        "status": status,
        "reason": reason,
        "evidence": evidence,
        "searches": searches,
        "retrieval_incomplete": retrieval_incomplete,
        "limitations": limitations,
    }


def validate_assessment(value: Any, *, available_passage_ids: set[str]) -> dict[str, Any]:
    """Enforce identity alignment and exact evidence references from the model."""
    if not isinstance(value, Mapping):
        raise ValueError("RKB assessment must be a JSON object")
    basis, relation = value.get("basis"), value.get("relation")
    if basis not in {"supported", "partial", "not_found"}:
        raise ValueError("invalid RKB basis assessment")
    if relation not in RELATIONS:
        raise ValueError("invalid RKB subject relation")
    passage_ids = value.get("supporting_passage_ids")
    if (
        not isinstance(passage_ids, list)
        or any(not isinstance(item, str) or not item for item in passage_ids)
        or len(passage_ids) > MAX_EVIDENCE_TOTAL
        or len(set(passage_ids)) != len(passage_ids)
        or not set(passage_ids) <= available_passage_ids
    ):
        raise ValueError("RKB assessment cites an unknown or duplicate passage")

    if basis == "supported" and (relation != "direct_subject" or not passage_ids):
        raise ValueError("supported requires direct subject identity and a real passage ID")
    if basis == "partial" and (relation not in {"direct_subject", "contextual_only"} or not passage_ids):
        raise ValueError("partial requires at least one related returned passage")
    if basis == "not_found" and (relation not in {"incidental_overlap", "unrelated"} or passage_ids):
        raise ValueError("not_found requires no supporting IDs and no subject-level relation")

    anchor, commentability, reason = value.get("anchor_strength"), value.get("commentability"), value.get("reason")
    if anchor not in {"strong", "plausible", "none"}:
        raise ValueError("invalid RKB anchor strength")
    if commentability not in {"high", "medium", "low"}:
        raise ValueError("invalid RKB commentability")
    if not isinstance(reason, str) or not reason.strip():
        raise ValueError("RKB assessment reason is required")

    def short_list(field: str, limit: int) -> list[str]:
        raw = value.get(field, [])
        if not isinstance(raw, list) or len(raw) > limit or any(
            not isinstance(item, str) or not item.strip() or len(item) > 180 for item in raw
        ):
            raise ValueError(f"invalid RKB {field}")
        return [item.strip() for item in raw]

    return {
        "basis": basis,
        "relation": relation,
        "supporting_passage_ids": list(passage_ids),
        "anchor_strength": anchor,
        "commentability": commentability,
        "reason": reason.strip()[:500],
        "comment_angles": short_list("comment_angles", 3),
        "unsupported_claims": short_list("unsupported_claims", 4),
    }
