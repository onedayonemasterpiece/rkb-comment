"""Provider-neutral, persistent read-only RKB search CLI.

One process owns one rkb_reader connection and one pinned BGE encoder. It accepts
newline-delimited JSON on stdin and returns one JSON result per request on stdout.
No recovery journal, controller authority, or per-run operation receipts are used.
"""
from __future__ import annotations

import asyncio
import hashlib
import json
import os
import sys
import time
from uuid import UUID

# The upstream RKB package and BGE loader are supplied by the existing
# Kaggle runtime environment. This product adapter does not mutate sys.path
# or vendor the upstream source tree.

from psycopg import AsyncConnection
from psycopg.rows import tuple_row

from regional_knowledge.kaggle_protocol import QueryFilters
from regional_knowledge.kaggle_search import fused_search

MAX_REQUEST_BYTES = 16 * 1024
MAX_RESULT_BYTES = 240 * 1024
MAX_BODY_CHARS = 6000


def _unique_pairs(pairs):
    value = {}
    for key, item in pairs:
        if key in value:
            raise ValueError("duplicate_json_key")
        value[key] = item
    return value


def parse_request(raw: bytes) -> dict:
    if len(raw) > MAX_REQUEST_BYTES:
        raise ValueError("request_too_large")
    value = json.loads(
        raw.decode("utf-8"),
        object_pairs_hook=_unique_pairs,
        parse_constant=lambda _: (_ for _ in ()).throw(ValueError("nonfinite_json")),
    )
    required = {"query", "source_ids", "invocation_id"}
    if not isinstance(value, dict) or set(value) != required:
        raise ValueError("invalid_request_shape")
    query = value["query"]
    if (not isinstance(query, str) or not query.strip() or len(query) > 1000
            or len(query.encode("utf-8")) > 4096):
        raise ValueError("query_out_of_bounds")
    ids = value["source_ids"]
    if ids is not None:
        if not isinstance(ids, list) or not 1 <= len(ids) <= 32:
            raise ValueError("source_ids_out_of_bounds")
        for item in ids:
            if not isinstance(item, str):
                raise ValueError("source_id_must_be_text")
            UUID(item)
        if len(set(ids)) != len(ids):
            raise ValueError("duplicate_source_id")
    if not isinstance(value["invocation_id"], str):
        raise ValueError("invalid_invocation_id")
    UUID(value["invocation_id"])
    return value


def correlation_id_from_raw(raw: bytes) -> str | None:
    """Recover only an unambiguous valid invocation ID for an error response."""
    if not isinstance(raw, bytes) or len(raw) > MAX_REQUEST_BYTES:
        return None
    try:
        value = json.loads(
            raw.decode("utf-8"),
            object_pairs_hook=_unique_pairs,
            parse_constant=lambda _: (_ for _ in ()).throw(ValueError("nonfinite_json")),
        )
    except (UnicodeDecodeError, ValueError, TypeError):
        return None
    if not isinstance(value, dict) or not isinstance(value.get("invocation_id"), str):
        return None
    invocation_id = value["invocation_id"]
    try:
        UUID(invocation_id)
    except ValueError:
        return None
    return invocation_id


async def open_reader(*, socket_dir: str, port: int):
    connection = await AsyncConnection.connect(
        host=socket_dir,
        port=port,
        dbname="rkb",
        user="rkb_reader",
        row_factory=tuple_row,
        autocommit=False,
        connect_timeout=5,
    )
    try:
        async with connection.transaction():
            async with connection.cursor() as cursor:
                await cursor.execute("SET default_transaction_read_only = on")
                await cursor.execute("SET TRANSACTION ISOLATION LEVEL REPEATABLE READ READ ONLY")
                await cursor.execute(
                    """SELECT current_database(), current_user,
                              current_setting('transaction_read_only'),
                              current_setting('default_transaction_read_only'),
                              current_setting('server_version_num'),
                              EXISTS (SELECT 1 FROM pg_extension WHERE extname='vector')"""
                )
                row = await cursor.fetchone()
        database, role, read_only, default_read_only, pg_version, vector_available = row
        if (database != "rkb" or role != "rkb_reader" or read_only != "on"
                or default_read_only != "on" or vector_available is not True):
            raise RuntimeError("postgres_reader_unavailable")
        runtime_info = {
            "dataset_slug": "zigomaro/rkb-pg-checkpoints",
            "postgres_version": str(pg_version),
            "pgvector_available": True,
        }
        return connection, runtime_info
    except Exception:
        await connection.close()
        raise


def serialize_result(result, request: dict, snapshot: dict, elapsed_ms: float, stage_timings) -> dict:
    evidence = []
    for item in result.evidence[:3]:
        provenance = item.source_provenance if isinstance(item.source_provenance, dict) else {}
        catalog = provenance.get("catalog")
        catalog = catalog if isinstance(catalog, dict) else {}
        evidence.append({
            "passage_id": item.passage_id,
            "source_id": item.source_id,
            "revision": item.revision,
            "locator": item.locator,
            "title": str(catalog.get("title") or "")[:200],
            "source_provenance": provenance,
            "body": item.body[:MAX_BODY_CHARS],
            "bibliography": item.bibliography[:1500],
        })
    return {
        "codec": "rkb.local-search-result.v1",
        "status": "evidence_returned" if evidence else "no_passages_in_snapshot",
        "invocation_id": request["invocation_id"],
        "snapshot": snapshot,
        "query_sha256": hashlib.sha256(request["query"].encode()).hexdigest(),
        "result_incomplete": result.incomplete,
        "limitation": result.limitation,
        "elapsed_ms": round(elapsed_ms, 3),
        "stage_timings_ms": stage_timings,
        "evidence": evidence,
    }


async def search_request(connection, encode, request: dict, snapshot: dict, *, search_impl=None, stage_timings=None) -> dict:
    search_impl = search_impl or fused_search
    started = time.monotonic()
    stage_timings = {} if stage_timings is None else stage_timings
    filters = QueryFilters(
        kinds=("source",),
        source_ids=tuple(request["source_ids"]) if request["source_ids"] is not None else None,
    )

    result = await search_impl(
        connection,
        request["query"],
        encode=encode,
        filters=filters,
        top_k=3,
        candidate_budget=100,
        timeout_seconds=2.0,
        stage_timings=stage_timings,
    )
    return serialize_result(result, request, snapshot, (time.monotonic() - started) * 1000, stage_timings)


async def serve() -> int:
    # The Dataset is attached by the existing Kaggle kernel input metadata.
    # No manifest/version/hash file is required to open the mounted database.
    snapshot = {"dataset_slug": "zigomaro/rkb-pg-checkpoints"}
    socket_dir = os.environ["RKB_PG_SOCKET_DIR"]
    port = int(os.environ.get("RKB_PG_PORT", "5432"))
    if not 1 <= port <= 65535:
        raise RuntimeError("postgres_port_invalid")
    # Reuse the BGE loader supplied by the existing RKB Kaggle runtime.
    from bge_kaggle_worker import load_encoder
    encoder = load_encoder()

    async def encode(text: str):
        return await asyncio.to_thread(encoder, text)

    connection, snapshot = await open_reader(
        socket_dir=socket_dir,
        port=port,
    )
    ready = {"type": "ready", "snapshot": snapshot}
    sys.stdout.write(json.dumps(ready, ensure_ascii=False, separators=(",", ":")) + "\n")
    sys.stdout.flush()
    try:
        for raw in sys.stdin.buffer:
            stage_timings = {}
            request = None
            try:
                request = parse_request(raw)
                result = await search_request(connection, encode, request, snapshot, stage_timings=stage_timings)
            except Exception as error:
                result = {
                    "codec": "rkb.local-search-result.v1",
                    "status": "unavailable",
                    "invocation_id": (
                        request.get("invocation_id") if request
                        else correlation_id_from_raw(raw)
                    ),
                    "error_type": type(error).__name__,
                    "reason": str(error)[:200],
                    "stage_timings_ms": stage_timings,
                    "snapshot": snapshot,
                    "evidence": [],
                }
            output = json.dumps(result, ensure_ascii=False, separators=(",", ":")).encode()
            if len(output) > MAX_RESULT_BYTES:
                output = json.dumps({
                    "codec": "rkb.local-search-result.v1",
                    "status": "unavailable",
                    "invocation_id": result.get("invocation_id"),
                    "reason": "result_too_large",
                    "stage_timings_ms": stage_timings,
                    "snapshot": snapshot,
                    "evidence": [],
                }, separators=(",", ":")).encode()
            sys.stdout.buffer.write(output + b"\n")
            sys.stdout.buffer.flush()
    finally:
        await connection.close()
    return 0


def main() -> int:
    try:
        return asyncio.run(serve())
    except Exception as error:
        sys.stderr.write(type(error).__name__ + ": " + str(error)[:240] + "\n")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())