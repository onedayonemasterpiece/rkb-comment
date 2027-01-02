"""Bounded model-assisted historical-basis screening over existing RKB search results.

No database connection or SQL lives here. The Notebook injects the established
read-only RKB hybrid-search callable; this module validates the data crossing
that boundary and OpenCode's assessment before it can affect the shortlist.
"""
from __future__ import annotations

import asyncio
import inspect
import math
import threading
from concurrent.futures import TimeoutError as FutureTimeoutError
from collections.abc import Mapping
from typing import Any

class AsyncSearchBridge:
    """Run async PG/BGE searches on one persistent loop from the sync monitor."""

    def __init__(self, *, startup_timeout_seconds: float = 5.0) -> None:
        self._loop = asyncio.new_event_loop()
        self._ready = threading.Event()
        self._run_lock = threading.Lock()
        self._state_lock = threading.Lock()
        self._thread_ident: int | None = None
        self._closed = False
        self._failed = False
        self._thread = threading.Thread(
            target=self._serve, name="rkb-local-search-loop", daemon=True
        )
        self._thread.start()
        if not self._ready.wait(startup_timeout_seconds):
            self.close(timeout_seconds=startup_timeout_seconds)
            raise TimeoutError("RKB async search loop did not start")
        if not self._thread.is_alive():
            raise RuntimeError("RKB async search loop stopped during startup")

    def _serve(self) -> None:
        asyncio.set_event_loop(self._loop)
        self._thread_ident = threading.get_ident()
        self._ready.set()
        try:
            self._loop.run_forever()
        finally:
            pending = asyncio.all_tasks(self._loop)
            for task in pending:
                task.cancel()
            if pending:
                self._loop.run_until_complete(
                    asyncio.gather(*pending, return_exceptions=True)
                )
            self._loop.run_until_complete(self._loop.shutdown_asyncgens())
            self._loop.run_until_complete(self._loop.shutdown_default_executor())
            self._loop.close()

    @staticmethod
    def _discard(awaitable: Any) -> None:
        close = getattr(awaitable, "close", None)
        if callable(close):
            close()

    @property
    def failed(self) -> bool:
        return self._failed

    def run(self, awaitable: Any, *, timeout_seconds: float = 3.0) -> Any:
        if not inspect.isawaitable(awaitable):
            raise TypeError("RKB search bridge requires an awaitable")
        if threading.get_ident() == self._thread_ident:
            self._discard(awaitable)
            raise RuntimeError("RKB search bridge cannot be called from its own loop")

        timeout = float(timeout_seconds)
        if not math.isfinite(timeout) or timeout <= 0:
            self._discard(awaitable)
            raise ValueError("timeout_seconds must be finite and positive")
        if not self._run_lock.acquire(timeout=timeout):
            self._discard(awaitable)
            raise TimeoutError("another RKB search is still running")
        try:
            with self._state_lock:
                if self._closed or self._failed or not self._loop.is_running():
                    self._discard(awaitable)
                    raise RuntimeError("RKB search bridge is closed or failed")

            async def resolve() -> Any:
                return await awaitable

            future = asyncio.run_coroutine_threadsafe(resolve(), self._loop)
            try:
                return future.result(timeout=timeout)
            except FutureTimeoutError:
                if future.done():
                    raise
                future.cancel()
                with self._state_lock:
                    self._failed = True
                raise TimeoutError("RKB async search exceeded its bridge deadline") from None
        finally:
            self._run_lock.release()

    def close(self, *, timeout_seconds: float = 5.0) -> None:
        if threading.get_ident() == self._thread_ident:
            raise RuntimeError("RKB search bridge cannot close its own loop")
        with self._state_lock:
            if self._closed:
                return
            self._closed = True
            if self._loop.is_running():
                self._loop.call_soon_threadsafe(self._loop.stop)
        self._thread.join(timeout_seconds)
        if self._thread.is_alive():
            raise TimeoutError("RKB async search loop did not stop")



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
        status, reason = "ready", "partial_query_coverage" if failed else ""
    elif failed:
        status, reason = "unavailable", "search_incomplete"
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


def is_positive_evidence_candidate(triage: Any) -> bool:
    if not isinstance(triage, Mapping) or any((
        triage.get("decision") != "keep",
        triage.get("history_relevance") != "strong",
        triage.get("historical_anchor") != "strong",
        triage.get("regional_relevance") not in {"explicit", "implicit", "comparison"},
        triage.get("commentability") != "high",
        triage.get("media_unverified") is not False,
    )):
        return False
    social_fit = triage.get("social_fit")
    if not isinstance(social_fit, str) or not social_fit.strip() or social_fit == "intrusive":
        return False
    rkb = triage.get("rkb_screening")
    if not isinstance(rkb, Mapping):
        return False
    passage_ids, evidence, searches = map(rkb.get, ("supporting_passage_ids", "evidence", "searches"))
    if (
        rkb.get("status") != "supported" or rkb.get("basis") != "supported"
        or rkb.get("relation") != "direct_subject"
        or rkb.get("anchor_strength") != "strong" or rkb.get("commentability") != "high"
        or rkb.get("retrieval_incomplete") is not False
        or not isinstance(passage_ids, list) or not passage_ids
        or any(not isinstance(item, str) or not item.strip() for item in passage_ids)
        or len(set(passage_ids)) != len(passage_ids)
        or not isinstance(evidence, list) or not any(
            isinstance(item, Mapping) and item.get("passage_id") in passage_ids
            and isinstance(item.get("source_id"), str) and item["source_id"].strip()
            and isinstance(item.get("locator"), str) and item["locator"].strip()
            and any(isinstance(item.get(field), str) and item[field].strip() for field in ("body", "text"))
            for item in evidence
        )
        or not isinstance(searches, list) or not searches
        or not all(isinstance(item, Mapping) and item.get("status") == "ok"
                   and item.get("incomplete") is False for item in searches)
    ):
        return False
    return True
