"""Native Gemini/Gemma same-turn tool loop over the shared RKB JSONL CLI."""
from __future__ import annotations

import asyncio
import json
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Mapping, Protocol, Sequence
from uuid import UUID, uuid4

_MISSING = object()
_SYSTEM_INSTRUCTION = (
    "Use one rkb_search query if sufficient; otherwise issue all independent RKB searches in your first response, "
    "with multiple calls only for distinct evidence needs. After their combined results arrive, synthesize the "
    "answer without further searches."
)
_TOOL = {"function_declarations": [{
    "name": "rkb_search",
    "description": ("Search historical RKB sources and return passages with source IDs and locators. "
        "Issue all independent searches as separate calls in your first response; do not make a "
        "search that depends on another search result."),
    "parameters": {"type": "OBJECT", "properties": {
        "query": {"type": "STRING"},
        "source_ids": {"type": "ARRAY", "items": {"type": "STRING"}},
    }, "required": ["query"], "additionalProperties": False},
}]}


class StructuredGenerateContentResult(Protocol):
    text: str
    usage: object
    function_calls: Sequence[Mapping[str, Any]]
    candidate_content: object | None


class GoogleAIClient(Protocol):
    async def generate_content_structured_async(
        self, *, model: str, prompt: Any, generation_config: dict[str, Any]
    ) -> StructuredGenerateContentResult: ...


class CLIProcess(Protocol):
    stdin: Any
    stdout: Any
    def wait(self) -> int: ...


@dataclass(frozen=True)
class RKBGoogleAITurnResult:
    text: str
    cli_results: tuple[dict[str, Any], ...]
    usage: tuple[object, ...]


class MissingCandidateContent(RuntimeError):
    """The provider-native function-call Content was not preserved by the client."""


class UnexpectedFinalFunctionCall(RuntimeError):
    """The provider requested another tool after the one permitted search batch."""


def _field(value: Any, key: str, default: Any = None) -> Any:
    return value.get(key, default) if isinstance(value, Mapping) else getattr(value, key, default)


def _validated_args(args: Mapping[str, Any]) -> tuple[str, list[str] | None]:
    if set(args) - {"query", "source_ids"} or "query" not in args:
        raise ValueError("invalid_rkb_search_arguments")
    query = args["query"]
    if not isinstance(query, str) or not query.strip() or len(query) > 1000 or len(query.encode("utf-8")) > 4096:
        raise ValueError("query_out_of_bounds")
    source_ids = args.get("source_ids")
    if source_ids is not None:
        if not isinstance(source_ids, list) or not 1 <= len(source_ids) <= 32:
            raise ValueError("source_ids_out_of_bounds")
        for source_id in source_ids:
            if not isinstance(source_id, str):
                raise ValueError("source_id_must_be_text")
            UUID(source_id)
        if len(set(source_ids)) != len(source_ids):
            raise ValueError("duplicate_source_id")
    return query, source_ids


def _start_cli() -> CLIProcess:
    child = subprocess.Popen(
        [sys.executable, str(Path(__file__).with_name("rkb_pg_search_cli.py"))],
        stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
        text=True, encoding="utf-8", bufsize=1,
    )
    if child.stdin is None or child.stdout is None:
        raise RuntimeError("rkb_cli_stdio_unavailable")
    if json.loads(child.stdout.readline()).get("type") != "ready":
        raise RuntimeError("rkb_cli_not_ready")
    return child


def _cli_search(child: CLIProcess, query: str, source_ids: list[str] | None) -> dict[str, Any]:
    invocation_id = str(uuid4())
    request = {"query": query, "source_ids": source_ids, "invocation_id": invocation_id}
    child.stdin.write(json.dumps(request, ensure_ascii=False, separators=(",", ":")) + "\n")
    child.stdin.flush()
    result = json.loads(child.stdout.readline())
    if not isinstance(result, dict) or result.get("invocation_id") != invocation_id:
        raise RuntimeError("rkb_cli_invocation_mismatch")
    return result


def _close_cli(child: CLIProcess) -> None:
    child.stdin.close()
    child.wait()


async def rkb_googleai_rkb_cli_tool_turn(
    client: GoogleAIClient, prompt: Any, *, model: str,
    cli_factory: Callable[[], CLIProcess] = _start_cli,
) -> RKBGoogleAITurnResult:
    """Run one batched native RKB tool response and one tool-disabled final generation."""
    contents = list(prompt) if isinstance(prompt, (list, tuple)) else [prompt]
    child: CLIProcess | None = None
    cli_results: list[dict[str, Any]] = []
    usage: list[object] = []
    try:
        # Disable SDK-managed continuation so one generation call is not silently
        # expanded into extra provider requests. Shared-controller policy is unchanged.
        first = await client.generate_content_structured_async(
            model=model,
            prompt=contents,
            generation_config={
                "tools": [_TOOL],
                "system_instruction": _SYSTEM_INSTRUCTION,
                "automatic_continuation": False,
            },
        )
        usage.append(_field(first, "usage"))
        calls = _field(first, "function_calls", ()) or ()
        if not calls:
            return RKBGoogleAITurnResult(
                _field(first, "text", "") or "", tuple(cli_results), tuple(usage)
            )

        candidate_content = _field(first, "candidate_content", _MISSING)
        if candidate_content is _MISSING or candidate_content is None:
            raise MissingCandidateContent("candidate_content_required_for_function_response")

        prepared = []
        for call in calls:
            if _field(call, "name") != "rkb_search":
                raise ValueError("unsupported_function_call")
            prepared.append((call, *_validated_args(_field(call, "args", {}))))

        child = await asyncio.to_thread(cli_factory)
        parts = []
        for call, query, source_ids in prepared:
            result = await asyncio.to_thread(_cli_search, child, query, source_ids)
            cli_results.append(result)
            function_response = {"name": "rkb_search", "response": result}
            if (call_id := _field(call, "id")) is not None:
                function_response["id"] = call_id
            parts.append({"function_response": function_response})

        # Preserve provider-native candidate Content verbatim, including thought signatures.
        contents.extend((candidate_content, {"role": "user", "parts": parts}))
        final = await client.generate_content_structured_async(
            model=model,
            prompt=contents,
            generation_config={
                "tools": [_TOOL],
                "system_instruction": _SYSTEM_INSTRUCTION,
                "tool_config": {"function_calling_config": {"mode": "NONE"}},
                "automatic_continuation": False,
            },
        )
        usage.append(_field(final, "usage"))
        if _field(final, "function_calls", ()) or ():
            raise UnexpectedFinalFunctionCall(
                "rkb_tool_call_requested_after_search_budget_exhausted"
            )
        return RKBGoogleAITurnResult(
            _field(final, "text", "") or "", tuple(cli_results), tuple(usage)
        )
    finally:
        if child is not None:
            await asyncio.to_thread(_close_cli, child)


async def rkb_googleai_rkb_cli_screening_turn(
    prompt: Any,
    *,
    model: str,
    consumer: str,
    account_name: str | None = None,
    client_factory: Callable[..., GoogleAIClient] | None = None,
    cli_factory: Callable[[], CLIProcess] = _start_cli,
) -> RKBGoogleAITurnResult:
    """Build the shared Google client and run one native RKB same-turn screen."""
    if client_factory is None:
        from google_ai import build_rkb_google_ai_client

        client_factory = build_rkb_google_ai_client

    client = client_factory(consumer=consumer, account_name=account_name)
    return await rkb_googleai_rkb_cli_tool_turn(
        client, prompt, model=model, cli_factory=cli_factory
    )
