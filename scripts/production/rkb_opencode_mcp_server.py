from __future__ import annotations

import asyncio
import json
import sys
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Any, AsyncIterator
from uuid import uuid4

from mcp.server.mcpserver import MCPServer
from mcp.server.mcpserver.context import Context


PROJECT_ROOT = Path(__file__).resolve().parents[2]
CLI_PATH = PROJECT_ROOT / "scripts" / "production" / "rkb_pg_search_cli.py"
READY_TIMEOUT_SECONDS = 30


class LocalSearchCLI:
    """One persistent JSONL child process, correlated by invocation_id."""

    def __init__(self) -> None:
        self._process: asyncio.subprocess.Process | None = None
        self._reader_task: asyncio.Task[None] | None = None
        self._start_lock = asyncio.Lock()
        self._write_lock = asyncio.Lock()
        self._pending: dict[str, asyncio.Future[dict[str, Any]]] = {}
        self._closed = False

    async def start(self) -> None:
        async with self._start_lock:
            if self._closed:
                raise RuntimeError("local RKB CLI client is closed")
            if (
                self._process is not None
                and self._process.returncode is None
                and self._reader_task is not None
                and not self._reader_task.done()
            ):
                return
            if not CLI_PATH.is_file():
                raise FileNotFoundError(f"shared RKB CLI not found: {CLI_PATH}")

            process = await asyncio.create_subprocess_exec(
                sys.executable,
                str(CLI_PATH),
                cwd=str(PROJECT_ROOT),
                stdin=asyncio.subprocess.PIPE,
                stdout=asyncio.subprocess.PIPE,
                stderr=None,
            )
            if process.stdout is None or process.stdin is None:
                process.kill()
                await process.wait()
                raise RuntimeError("RKB CLI stdio pipes were not created")

            try:
                ready_line = await asyncio.wait_for(
                    process.stdout.readline(),
                    timeout=READY_TIMEOUT_SECONDS,
                )
                if not ready_line:
                    raise RuntimeError(
                        f"RKB CLI exited before ready (returncode={process.returncode})"
                    )
                ready = json.loads(ready_line)
                if not isinstance(ready, dict) or ready.get("type") != "ready":
                    raise RuntimeError("RKB CLI did not emit the expected ready frame")
            except BaseException:
                if process.returncode is None:
                    process.kill()
                await process.wait()
                raise

            self._process = process
            self._reader_task = asyncio.create_task(self._read_responses(process))

    async def _read_responses(self, process: asyncio.subprocess.Process) -> None:
        failure: BaseException | None = None
        try:
            assert process.stdout is not None
            while line := await process.stdout.readline():
                try:
                    response = json.loads(line)
                except (UnicodeDecodeError, json.JSONDecodeError) as error:
                    raise RuntimeError("RKB CLI emitted invalid JSONL") from error
                if not isinstance(response, dict):
                    raise RuntimeError("RKB CLI response must be a JSON object")

                invocation_id = response.get("invocation_id")
                if not isinstance(invocation_id, str):
                    continue
                future = self._pending.pop(invocation_id, None)
                if future is not None and not future.done():
                    future.set_result(response)

            return_code = await process.wait()
            if not self._closed:
                failure = RuntimeError(
                    f"RKB CLI exited unexpectedly (returncode={return_code})"
                )
        except asyncio.CancelledError:
            raise
        except BaseException as error:
            failure = error
        finally:
            if failure is not None:
                self._fail_pending(failure)

    def _fail_pending(self, error: BaseException) -> None:
        pending, self._pending = self._pending, {}
        for future in pending.values():
            if not future.done():
                future.set_exception(error)

    async def search(self, query: str, source_ids: list[str] | None) -> dict[str, Any]:
        await self.start()
        process = self._process
        if process is None or process.returncode is not None or process.stdin is None:
            raise RuntimeError("RKB CLI process is not running")

        invocation_id = str(uuid4())
        request = {
            "query": query,
            "source_ids": source_ids,
            "invocation_id": invocation_id,
        }
        future: asyncio.Future[dict[str, Any]] = asyncio.get_running_loop().create_future()
        self._pending[invocation_id] = future
        try:
            payload = (
                json.dumps(request, ensure_ascii=False, allow_nan=False).encode("utf-8")
                + b"\n"
            )
            async with self._write_lock:
                process.stdin.write(payload)
                await process.stdin.drain()
            return await future
        except BaseException:
            self._pending.pop(invocation_id, None)
            if not future.done():
                future.cancel()
            raise

    async def close(self) -> None:
        if self._closed:
            return
        self._closed = True
        process = self._process
        if process is not None and process.returncode is None:
            if process.stdin is not None:
                process.stdin.close()
            try:
                await asyncio.wait_for(process.wait(), timeout=2)
            except TimeoutError:
                process.kill()
                await process.wait()

        reader_task = self._reader_task
        if reader_task is not None and reader_task is not asyncio.current_task():
            try:
                await reader_task
            except asyncio.CancelledError:
                pass
        self._fail_pending(RuntimeError("RKB CLI server is shutting down"))


@asynccontextmanager
async def server_lifespan(_: MCPServer) -> AsyncIterator[dict[str, LocalSearchCLI]]:
    cli = LocalSearchCLI()
    try:
        yield {"cli": cli}
    finally:
        await cli.close()


server = MCPServer(
    "rkb-opencode",
    version="1.0.0",
    instructions=(
        "Local read-only RKB search. Results are returned from the shared CLI "
        "with their original status, source identifiers, locators and provenance."
    ),
    lifespan=server_lifespan,
)


@server.tool(
    name="search",
    description=(
        "Search the local read-only RKB corpus. Optionally restrict results to "
        "the supplied source UUIDs. Returns source-backed passages and provenance."
    ),
)
async def search(
    query: str,
    ctx: Context,
    source_ids: list[str] | None = None,
) -> str:
    lifespan_state = ctx.request_context.lifespan_context
    cli: LocalSearchCLI = lifespan_state["cli"]
    response = await cli.search(query=query, source_ids=source_ids)
    return json.dumps(response, ensure_ascii=False, separators=(",", ":"))


def main() -> None:
    server.run(transport="stdio")


if __name__ == "__main__":
    main()
