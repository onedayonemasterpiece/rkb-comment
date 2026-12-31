import { Plugin } from "@opencode/plugin"
import { spawn } from "node:child_process"
import { randomUUID } from "node:crypto"
import { createInterface } from "node:readline"

type SearchInput = {
  query: string
  source_ids?: string[]
}

type JsonRecord = Record<string, unknown>

type PendingCall = {
  resolve: (value: JsonRecord) => void
  reject: (error: Error) => void
}

class RkbCliClient {
  private child: ReturnType<typeof spawn> | undefined
  private lines: ReturnType<typeof createInterface> | undefined
  private readyPromise: Promise<void> | undefined
  private failure: Error | undefined
  private readonly pending = new Map<string, PendingCall>()
  private closed = false

  private start(): Promise<void> {
    if (this.failure) return Promise.reject(this.failure)
    if (this.readyPromise) return this.readyPromise

    const cliPath = process.env.RKB_PG_SEARCH_CLI
    const python = process.env.RKB_PYTHON || "python3"
    if (!cliPath) {
      return Promise.reject(new Error("rkb_cli_path_not_configured"))
    }

    this.readyPromise = new Promise<void>((resolve, reject) => {
      let ready = false
      let startFailed = false
      let stderrTail = ""

      const child = spawn(python, [cliPath], {
        cwd: process.cwd(),
        env: process.env,
        stdio: ["pipe", "pipe", "pipe"],
      })
      this.child = child

      const fail = (reason: unknown) => {
        const error = reason instanceof Error ? reason : new Error(String(reason))
        this.failure = error

        if (!ready && !startFailed) {
          startFailed = true
          clearTimeout(startupTimer)
          reject(error)
        }

        for (const [id, pending] of this.pending) {
          this.pending.delete(id)
          pending.reject(error)
        }
      }

      const startupTimer = setTimeout(() => {
        fail(new Error("rkb_cli_ready_timeout"))
      }, 120_000)

      child.stderr?.on("data", (chunk: Buffer | string) => {
        stderrTail = (stderrTail + String(chunk)).slice(-2_000)
      })

      if (!child.stdout || !child.stdin) {
        fail(new Error("rkb_cli_stdio_unavailable"))
        return
      }

      const lines = createInterface({
        input: child.stdout,
        crlfDelay: Infinity,
      })
      this.lines = lines

      lines.on("line", (line) => {
        let frame: JsonRecord
        try {
          const parsed = JSON.parse(line) as unknown
          if (!parsed || typeof parsed !== "object" || Array.isArray(parsed)) {
            throw new Error("rkb_cli_invalid_jsonl_frame")
          }
          frame = parsed as JsonRecord
        } catch (error) {
          fail(error)
          return
        }

        if (!ready) {
          if (frame.type !== "ready") {
            fail(new Error("rkb_cli_ready_frame_missing"))
            return
          }
          ready = true
          clearTimeout(startupTimer)
          resolve()
          return
        }

        const invocationId = frame.invocation_id
        if (typeof invocationId !== "string") {
          fail(new Error("rkb_cli_response_missing_invocation_id"))
          return
        }

        const pending = this.pending.get(invocationId)
        if (!pending) return
        this.pending.delete(invocationId)

        if (frame.codec !== "rkb.local-search-result.v1") {
          pending.reject(new Error("rkb_cli_unexpected_result_codec"))
          return
        }
        pending.resolve(frame)
      })

      child.once("error", (error) => {
        fail(error)
      })

      child.once("exit", (code, signal) => {
        if (this.closed) return
        const diagnostic = stderrTail ? ": " + stderrTail.slice(-500) : ""
        fail(new Error("rkb_cli_process_exited:" + String(code ?? signal ?? "unknown") + diagnostic))
      })
    })

    return this.readyPromise
  }

  async search(input: SearchInput, signal?: AbortSignal): Promise<JsonRecord> {
    if (typeof input.query !== "string" || !input.query.trim() || input.query.length > 1_000) {
      throw new Error("rkb_query_out_of_bounds")
    }

    const sourceIds = input.source_ids ?? null
    if (sourceIds !== null && (
      !Array.isArray(sourceIds) ||
      sourceIds.length < 1 ||
      sourceIds.length > 32 ||
      sourceIds.some((id) => typeof id !== "string") ||
      new Set(sourceIds).size !== sourceIds.length
    )) {
      throw new Error("rkb_source_ids_out_of_bounds")
    }

    await this.start()
    if (signal?.aborted) throw new Error("rkb_tool_call_cancelled")
    if (this.failure) throw this.failure
    if (!this.child?.stdin || this.closed) throw new Error("rkb_cli_not_running")

    const invocationId = randomUUID()
    const request = {
      query: input.query,
      source_ids: sourceIds,
      invocation_id: invocationId,
    }

    const response = new Promise<JsonRecord>((resolve, reject) => {
      const onAbort = () => {
        this.pending.delete(invocationId)
        reject(new Error("rkb_tool_call_cancelled"))
      }

      const cleanup = () => signal?.removeEventListener("abort", onAbort)
      this.pending.set(invocationId, {
        resolve: (value) => {
          cleanup()
          resolve(value)
        },
        reject: (error) => {
          cleanup()
          reject(error)
        },
      })

      if (signal) signal.addEventListener("abort", onAbort, { once: true })
      if (signal?.aborted) {
        onAbort()
        return
      }

      this.child!.stdin!.write(JSON.stringify(request) + "\n", "utf8", (error) => {
        if (!error) return
        const pending = this.pending.get(invocationId)
        if (!pending) return
        this.pending.delete(invocationId)
        pending.reject(error)
      })
    })

    const result = await response
    if (result.invocation_id !== invocationId) {
      throw new Error("rkb_cli_invocation_correlation_mismatch")
    }
    return result
  }

  close(): void {
    if (this.closed) return
    this.closed = true
    this.lines?.close()
    this.child?.stdin?.end()
    this.child?.kill("SIGTERM")
    for (const [id, pending] of this.pending) {
      this.pending.delete(id)
      pending.reject(new Error("rkb_plugin_unloaded"))
    }
  }
}

const findToolAttribution = (
  messages: ReadonlyArray<{ id: string; type: string; model?: { providerID?: string; id?: string }; content?: ReadonlyArray<{ type: string; id?: string; name?: string }> }>,
  messageID: string,
  id: string,
) => {
  const message = messages.find((item) => item.id === messageID)
  if (message?.type !== "assistant" || !message.model?.providerID || !message.model.id ||
      !message.content?.some((part) => part.type === "tool" && part.id === id && part.name === "rkb_search")) return
  return { assistant_message_id: message.id, tool_call_id: id, provider_id: message.model.providerID, model_id: message.model.id }
}

export default Plugin.define({
  id: "rkb-search",
  async setup(ctx) {
    const cli = new RkbCliClient()

    await ctx.tool.transform((editor) => {
      editor.add({
        name: "rkb_search",
        description:
          "Search the read-only regional knowledge base. Returns source-backed passages, document/source IDs, page locators, provenance, excerpts and bibliography. Call this tool when factual historical or regional evidence is needed. Do not invent evidence.",
        input: {
          type: "object",
          properties: {
            query: {
              type: "string",
              minLength: 1,
              maxLength: 1_000,
              description: "A focused natural-language search query.",
            },
            source_ids: {
              type: "array",
              items: { type: "string", format: "uuid" },
              minItems: 1,
              maxItems: 32,
              uniqueItems: true,
              description: "Optional UUID source/document IDs to scope the search.",
            },
          },
          required: ["query"],
          additionalProperties: false,
        },
        async execute(input, context) {
          const result = await cli.search(input as SearchInput, context?.signal)
          let attribution
          try {
            attribution = findToolAttribution(await ctx.session.context({ sessionID: context.sessionID }), context.messageID, context.id)
          } catch {}
          return { content: JSON.stringify(attribution ? { ...result, tool_attribution: attribution } : result) }
        },
      })
    })

    return () => cli.close()
  },
})
