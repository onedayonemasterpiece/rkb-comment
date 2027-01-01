"""Mockable Gemini Live post-screening over the shared RKB CLI child."""
from __future__ import annotations

import asyncio
import json
from collections.abc import AsyncIterator, Mapping
from typing import Any, Protocol

from scripts.production import rkb_googleai_rkb_cli_tool_turn as cli


_USAGE_INTEGER_FIELDS = (
    "initial_input_tokens", "total_input_tokens", "total_output_tokens", "total_tokens",
    "total_cached_tokens", "total_thought_tokens", "total_tool_use_tokens",
    "total_audio_seconds", "total_audio_video_seconds", "total_standby_seconds",
)
_USAGE_ARRAY_FIELDS = ("input_tokens_by_modality", "output_tokens_by_modality",
                       "cached_tokens_by_modality", "tool_use_tokens_by_modality")


def _final_usage_receipt(usage: Any) -> dict[str, Any]:
    if usage is None: raise ValueError("live_usage_receipt_missing")
    receipt = {}
    for name in _USAGE_INTEGER_FIELDS:
        value = cli._field(usage, name)
        if value is None: continue
        if isinstance(value, bool) or not isinstance(value, int) or value < 0:
            raise ValueError("invalid_live_usage_receipt_" + name)
        receipt[name] = int(value)
    for name in _USAGE_ARRAY_FIELDS:
        values = cli._field(usage, name)
        if values is None: continue
        if not isinstance(values, (list, tuple)):
            raise ValueError("invalid_live_usage_receipt_" + name)
        receipt[name] = []
        for item in values:
            raw_modality = cli._field(item, "modality")
            modality = getattr(raw_modality, "value", raw_modality)
            tokens = cli._field(item, "tokens")
            if (not isinstance(modality, str) or not modality.strip()
                    or isinstance(tokens, bool) or not isinstance(tokens, int) or tokens < 0):
                raise ValueError("invalid_live_usage_receipt_" + name)
            receipt[name].append({"modality": str(modality), "tokens": int(tokens)})
    if not receipt: raise ValueError("live_usage_receipt_empty")
    return receipt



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
    function_results: dict[str, dict[str, Any]] = {}
    invocation_results: dict[str, dict[str, Any]] = {}
    pending_calls: set[str] = set()
    final_text = []
    final_decision = None
    complete_sent = completed = False
    try:
        await session.send(post_text)
        async for event in session.receive():
            kind = cli._field(event, "event_type")
            if kind == "function_call":
                if complete_sent or final_text:
                    raise ValueError("function_call_after_final_answer")
                if cli._field(event, "name") != "rkb_search":
                    raise ValueError("unsupported_function_call")
                call_id = cli._field(event, "call_id")
                if not isinstance(call_id, str) or not call_id:
                    raise ValueError("live_function_call_id_required")
                if call_id in function_results or call_id in pending_calls:
                    raise ValueError("duplicate_live_function_call_id")
                query, source_ids = cli._validated_args(cli._field(event, "arguments", {}))
                pending_calls.add(call_id)
                if child is None:
                    child = await asyncio.to_thread(cli._start_cli)
                cli_result = await asyncio.to_thread(cli._cli_search, child, query, source_ids)
                invocation_id = cli._field(cli_result, "invocation_id")
                if not isinstance(invocation_id, str) or not invocation_id or invocation_id in invocation_results:
                    raise ValueError("invalid_live_cli_invocation_result")
                function_result = {
                    "event_type": "function_result", "call_id": call_id, "name": "rkb_search",
                    "is_error": False, "result": cli_result,
                }
                function_results[call_id] = function_result
                invocation_results[invocation_id] = cli_result
                await session.send(function_result)
                pending_calls.remove(call_id)
            elif kind == "output.transcript.delta":
                if (cli._field(event, "source") == "model"
                        and cli._field(event, "transcription_type") == "final"):
                    final_text.append(cli._field(event, "text", "") or "")
            elif kind == "interaction.status_update":
                status = cli._field(event, "status")
                if status in {"failed", "cancelled"}:
                    raise RuntimeError("live_interaction_" + status)
                if (status == "idle" and final_text and not pending_calls
                        and not complete_sent):
                    if len(function_results) != len(invocation_results):
                        raise ValueError("live_tool_result_correlation_incomplete")
                    evidence = [
                        item
                        for response in function_results.values()
                        for item in (response["result"].get("evidence") or [])
                    ]
                    final_decision = _validated_decision("".join(final_text), {"evidence": evidence})
                    complete_sent = True
                    await session.complete()
            elif kind == "interaction.completed":
                if not complete_sent or pending_calls:
                    raise RuntimeError("interaction_completed_before_final_answer")
                usage = _final_usage_receipt(cli._field(event, "usage"))
                completed = True
                break
            elif kind == "error":
                raise RuntimeError("live_interaction_error")
        if not completed:
            raise RuntimeError("live_interaction_stream_ended_before_completion")
        result = final_decision
        result["usage"] = usage
        return result
    finally:
        try:
            if child is not None:
                await asyncio.to_thread(cli._close_cli, child)
        finally:
            await session.detach()