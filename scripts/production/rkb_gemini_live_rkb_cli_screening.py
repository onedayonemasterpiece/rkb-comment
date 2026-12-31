"""Mockable Gemini Live post-screening over the shared RKB CLI child."""
from __future__ import annotations

import asyncio
import json
from collections.abc import AsyncIterator, Mapping
from typing import Any, Protocol

from scripts.production import rkb_googleai_rkb_cli_tool_turn as cli


class LiveSession(Protocol):
    async def send(self, message: str | Mapping[str, Any]) -> None: ...
    def receive(self) -> AsyncIterator[Any]: ...
    async def complete(self) -> None: ...
    async def detach(self) -> None: ...


def _validated_decision(text: str, result: Mapping[str, Any] | None) -> dict[str, Any]:
    value = json.loads(text)
    keys = {"substantive_subject", "rkb_evidence_supports_useful_comment", "reason", "evidence_refs"}
    if not isinstance(value, dict) or set(value) != keys:
        raise ValueError("invalid_screening_decision_shape")
    substantive, supported = value["substantive_subject"], value["rkb_evidence_supports_useful_comment"]
    if type(substantive) is not bool or type(supported) is not bool:
        raise ValueError("invalid_screening_decision_flags")
    if not isinstance(value["reason"], str) or not value["reason"].strip():
        raise ValueError("screening_reason_required")
    refs = value["evidence_refs"]
    if not isinstance(refs, list):
        raise ValueError("invalid_evidence_refs")
    fields = ("source_id", "passage_id", "locator")
    evidence = set()
    for item in (result or {}).get("evidence", []):
        if isinstance(item, Mapping):
            triple = tuple(item.get(key) for key in fields)
            if all(isinstance(part, str) and part for part in triple):
                evidence.add(triple)
    seen = set()
    for ref in refs:
        if not isinstance(ref, dict) or set(ref) != set(fields):
            raise ValueError("invalid_evidence_ref_shape")
        triple = tuple(ref[key] for key in fields)
        if not all(isinstance(part, str) and part for part in triple) or triple not in evidence or triple in seen:
            raise ValueError("evidence_ref_not_returned_by_cli")
        seen.add(triple)
    if (supported and (not substantive or not refs)) or (not supported and refs) or (not evidence and supported):
        raise ValueError("unsupported_rkb_evidence_claim")
    return value


async def rkb_gemini_live_rkb_cli_screening(session: LiveSession, post_text: str) -> dict[str, Any]:
    """Screen one post through an already-open Live session; never creates a provider session."""
    if not isinstance(post_text, str) or not post_text.strip():
        raise ValueError("post_text_required")
    child = None
    cli_result = None
    tool_called = False
    final_text = []
    complete_sent = completed = False
    try:
        await session.send(post_text)
        async for event in session.receive():
            kind = cli._field(event, "event_type")
            if kind == "function_call":
                if tool_called or cli._field(event, "name") != "rkb_search":
                    raise ValueError("unsupported_or_additional_function_call")
                call_id = cli._field(event, "call_id")
                if not isinstance(call_id, str) or not call_id:
                    raise ValueError("live_function_call_id_required")
                query, source_ids = cli._validated_args(cli._field(event, "arguments", {}))
                tool_called = True
                child = await asyncio.to_thread(cli._start_cli)
                cli_result = await asyncio.to_thread(cli._cli_search, child, query, source_ids)
                await session.send({
                    "event_type": "function_result", "call_id": call_id, "name": "rkb_search",
                    "is_error": False, "result": cli_result,
                })
            elif kind == "output.transcript.delta":
                if (cli._field(event, "source") == "model"
                        and cli._field(event, "transcription_type") == "final"):
                    final_text.append(cli._field(event, "text", "") or "")
            elif kind == "interaction.status_update":
                status = cli._field(event, "status")
                if status in {"failed", "cancelled"}:
                    raise RuntimeError("live_interaction_" + status)
                if status == "idle" and not complete_sent:
                    complete_sent = True
                    await session.complete()
            elif kind == "interaction.completed":
                if not complete_sent:
                    raise RuntimeError("interaction_completed_before_idle")
                completed = True
                break
            elif kind == "error":
                raise RuntimeError("live_interaction_error")
        if not completed:
            raise RuntimeError("live_interaction_stream_ended_before_completion")
        return _validated_decision("".join(final_text), cli_result)
    finally:
        try:
            if child is not None:
                await asyncio.to_thread(cli._close_cli, child)
        finally:
            await session.detach()