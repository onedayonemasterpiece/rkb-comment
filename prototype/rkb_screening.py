"""Bounded model-assisted historical-basis screening over existing RKB search results.

No database connection or SQL lives here. The Notebook injects the established
read-only RKB hybrid-search callable; this module validates the data crossing
that boundary and OpenCode's assessment before it can affect the shortlist.
"""
from __future__ import annotations
from collections.abc import Mapping
from typing import Any

MAX_QUERIES = 2
MAX_QUERY_CHARS = 240
MAX_EVIDENCE_PER_QUERY = 4
MAX_EVIDENCE_TOTAL = 6
MAX_EXCERPT_CHARS = 1200


def _get(value: Any, name: str, default: Any = None) -> Any:
    return value.get(name, default) if isinstance(value, Mapping) else getattr(value, name, default)


def validate_query_plan(value: Any, *, decision: str) -> list[str]:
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


def normalize_search_result(result: Any, *, query: str) -> dict[str, Any]:
    status, mode = _get(result, "status"), _get(result, "mode")
    reason = _get(result, "reason")
    if status != "ok" or mode != "hybrid":
        safe_reason = reason if isinstance(reason, str) and reason else (str(status) if status is not None else "search_unavailable")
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
        if (not isinstance(passage_id, str) or not passage_id.strip() or passage_id in seen
                or not isinstance(body, str) or not body.strip()
                or not isinstance(source_ids, (list, tuple)) or len(source_ids) != 1
                or not isinstance(source_ids[0], str) or not source_ids[0].strip()):
            continue
        title, citation, locator = (_get(metadata, k) for k in ("title", "citation", "locator"))
        evidence.append({
            "passage_id": passage_id, "source_id": source_ids[0],
            "title": (title if isinstance(title, str) else "")[:200],
            "locator": (locator if isinstance(locator, str) else "")[:240],
            "citation": (citation if isinstance(citation, str) else "")[:600],
            "text": body[:MAX_EXCERPT_CHARS],
        })
        seen.add(passage_id)
        if len(evidence) >= MAX_EVIDENCE_PER_QUERY:
            break
    return {"status": "ok", "query": query, "reason": "", "evidence": evidence}


def summarize_search_results(results: Any) -> dict[str, Any]:
    if not isinstance(results, list) or not results:
        return {"status": "unavailable", "reason": "no_search_attempts", "evidence": [], "searches": []}
    searches, evidence, seen, failed = [], [], set(), 0
    for result in results[:MAX_QUERIES]:
        if not isinstance(result, Mapping):
            failed += 1
            continue
        status = result.get("status")
        failed += int(status != "ok")
        query, reason, hits = result.get("query", ""), result.get("reason", ""), result.get("evidence", [])
        searches.append({
            "query": query if isinstance(query, str) else "",
            "status": status if isinstance(status, str) else "unavailable",
            "reason": reason if isinstance(reason, str) else "",
            "result_count": len(hits) if isinstance(hits, list) else 0,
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
        status, reason = "ready", "partial_query_coverage" if failed else ""
    elif failed:
        status, reason = "unavailable", "search_incomplete"
    else:
        status, reason = "not_found_in_checked_queries", "no_relevant_source_passages_in_checked_queries"
    return {"status": status, "reason": reason, "evidence": evidence, "searches": searches}


def validate_assessment(value: Any, *, available_passage_ids: set[str]) -> dict[str, Any]:
    if not isinstance(value, Mapping):
        raise ValueError("RKB assessment must be a JSON object")
    basis = value.get("basis")
    if basis not in {"supported", "partial", "not_found"}:
        raise ValueError("invalid RKB basis assessment")
    passage_ids = value.get("supporting_passage_ids")
    if (not isinstance(passage_ids, list) or any(not isinstance(x, str) or not x for x in passage_ids)
            or len(passage_ids) > MAX_EVIDENCE_TOTAL or len(set(passage_ids)) != len(passage_ids)
            or not set(passage_ids) <= available_passage_ids):
        raise ValueError("RKB assessment cites an unknown or duplicate passage")
    if basis == "supported" and not passage_ids:
        raise ValueError("supported RKB assessment requires a returned passage ID")
    if basis == "not_found" and passage_ids:
        raise ValueError("not_found RKB assessment cannot cite supporting passages")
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
            not isinstance(x, str) or not x.strip() or len(x) > 180 for x in raw
        ):
            raise ValueError(f"invalid RKB {field}")
        return [x.strip() for x in raw]

    return {
        "basis": basis, "supporting_passage_ids": list(passage_ids),
        "anchor_strength": anchor, "commentability": commentability,
        "reason": reason.strip()[:500], "comment_angles": short_list("comment_angles", 3),
        "unsupported_claims": short_list("unsupported_claims", 4),
    }
