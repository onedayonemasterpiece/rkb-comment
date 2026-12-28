# RKB-MAIN-002 — Prove the Main OpenCode local RKB custom-tool integration path

**Task type:** INVESTIGATION  
**Problem Key:** main.opencode.local-rkb-tool-binding  
**Normalized problem:** Main monitor triage never invokes a model-originated local RKB search tool, so the end-to-end comments product receives no actual PostgreSQL/pgvector passage or source evidence.  
**Recognition clues:** RKB_LOCAL_SEARCH = None; bind_rkb_local_search has no invocation; local_rkb_reader_not_bound; rkb_search_requests=0; opencode_rkb_model_request_attempts=0; no .opencode/plugins/rkb-search in the Main OpenCode project.

**Priority:** P0 (directly on the end-to-end Main → OpenCode → RKB product path)  
**Status:** IN_PROGRESS  
**Role sponsor:** Global Driver (accountable for Main monitor integration, Notebook delivery and acceptance)  
**Investigator / task executor:** persistent-goal-window e293eca4-16ed-412c-8bb9-b834f8044762; current task claim Slack 1798409217.283639. This is the current investigation/task scope and remains separate from the Global Driver role claim.  
**Execution mode:** analysis-only investigation in the recurring goal window; no implementation dispatch is required for this INVESTIGATION.  
**Canonical task source:** onedayonemasterpiece/rkb-comment, default branch main.  
**Main target:** zigomaro/rkb-vk-comments-monitor, kernel 154177798.  
**Related PG target:** zigomaro/rkb-pg-opencode-lab, kernel 155273942; PG Steward owns its Notebook, builder, verifier and kernel side effects under RKB-PG-001.  
**Main primary worktree:** project regional-knowledge-base, /home/dev/projects/regional-knowledge-base, branch main, HEAD 2fe836d741b45c821fbc4ebca245c6e269e0855f, tracked digest 446cd704e138a692d284d63d9fc57d990e6246806c4642986858fe4141a27e4a. Existing modified and untracked paths are unrelated and must remain untouched.  
**PG primary worktree:** project mira-rkb-local-binding-20261206, /home/dev/projects/mira-rkb-local-binding-20261206, branch chatgpt/rkb-pg-opencode-stage-c-20261227, HEAD 8b8da6965f7f957b0dec6369b99e2e325287499b, tracked digest 0a4c9f6780db9e38cd6ec9fcf5b22bb020429ff70d14feceffa21d2d242f61ad. This checkout is read-only for this investigation; do not touch sponsor-owned dirty or untracked content.

## One primary question

What is the smallest supported way for the Main Kaggle Notebook's OpenCode model process to invoke the already-existing PG Lab rkb_search custom tool, run the existing local RKB CLI and kaggle_search.fused_search against a same-run read-only PostgreSQL/pgvector snapshot, and return actual passage/source IDs and provenance — while keeping the Main Notebook under its existing 1,000,000-byte envelope and preserving the two independent Notebook execution targets?

This is an integration investigation, not a second RKB backend and not permission to change either active Notebook.

## Confirmed Main defect — exact accepted v37 source

Accepted Main v37 Notebook:
- Path: artifacts/codex/kaggle/rkb-comment/main-v37-source-test-99d295/notebooks/vk-monitor-prototype.ipynb
- Size: 300,491 bytes.
- SHA-256: 581928654ae136bc70b6f4117cac8d276040e10ee49fd7167287c05a04109bae.
- Exact search over the complete Notebook found the only bind_rkb_local_search( occurrence is its function definition (embedded source line 663); there is no call site anywhere in the Notebook.
- The module initializes RKB_SEARCH_BRIDGE = None and RKB_LOCAL_SEARCH = None. run_opencode_rkb_screening() checks globals().get("RKB_LOCAL_SEARCH") and returns status="unavailable", reason="local_rkb_reader_not_bound" when it is not callable (embedded source around line 809).
- Even if that binder were invoked, its searcher(query) is a Python-side prefetch call. The existing function then sends the already-fetched evidence to a separate OpenCode assessment. It does not make the OpenCode model invoke a registered custom tool.
- Main v37's OPENCODE_TOOL_CONFIG contains only web-search/fetch deny policy; no rkb_search plugin registration is defined. OPENCODE_WORKDIR is /tmp/rkb-opencode-triage. Exact full-Notebook searches returned no .opencode/plugins, rkb-search or plugin configuration entry.
- Same-run v37 metrics explicitly recorded rkb_search_requests=0 and opencode_rkb_model_request_attempts=0. The v37 output/receipt agrees. No actual RKB passage/source IDs were produced.
- The current Global Driver's independent by-ID retry/fairness review is separate; do not reopen that completed analysis or add a no-op v38. The eight quota-limited new_pending rows remain a separate later Main runtime acceptance.

This is a demonstrated end-to-end integration gap, not an inference from the v37 cycle's zero retry count.

## Existing reusable PG custom tool — exact source evidence

The separate PG worktree already contains the intended native OpenCode custom-tool path:

- Plugin: .opencode/plugins/rkb-search/index.ts, SHA-256 017c9538f9c20b19fd2002e5b2612cad86f14e765852be5da67b565ada3f8fe4, 7,445 bytes.
- The plugin uses OpenCode's native Plugin.define API and registers rkb_search with ctx.tool.transform(...editor.add(...)).
- It spawns python3 scripts/production/rkb_pg_search_cli.py as a persistent local child process; the plugin explicitly has no network listener. Each invocation carries OpenCode session/message/tool-call IDs and an invocation UUID through the local newline-delimited CLI protocol.
- CLI: scripts/production/rkb_pg_search_cli.py, SHA-256 d3e4aacaa5d6193084ce6c072619ff0581332a77ffbaf79a1056ea032f482f07, 12,078 bytes. It reuses existing regional_knowledge.kaggle_search.fused_search, connects using the supplied local PostgreSQL socket/port as rkb_reader, starts REPEATABLE READ READ ONLY, passes the exact same-transaction snapshot_guard, and returns actual passage IDs, source IDs, locators and provenance.
- PG-003 is DONE and sponsor-verified. Its acceptance did not execute a provider run or prove actual passage retrieval; it established only the local consumer contract. Do not treat 25/25 or 105/105 local tests as runtime product acceptance.
- The PG-001 retry7 Notebook is locally verified but not pushed. Exact Notebook SHA-256 d22d84ccaf0246aaac4a58fc9a6304b2d2e71a3ad9b76454ddf1e2168e69bc68, 950,825 bytes; compact source payload SHA-256 a89dd309c1a61459b893e22bc2b0ec298614b805f7735cea041d0641d17d56a9, 753,724 bytes; 252 source files / 4,106,301 bytes, all hashes verified. Its dynamic two-snapshot/mismatch verifier and Stage-C 105-test suite passed. PG kernel 155273942 is still QUEUED on v14; retry7 must not be pushed until that exact operation is terminal. PG Steward retains all PG source/Notebook/provider writes.
- Retry7 currently extracts the exact source tree under /tmp/rkb-pg-opencode-v15, not /kaggle/working. Its kernel metadata currently has kernel_sources: []. The PG kernel does not currently export the compact archive as a Notebook output artifact.

## Platform facts and current limits

- Main v37 Notebook is 300,491 bytes. The retry7 Base85 projection of the PG source bundle is 942,155 bytes; embedding it verbatim in Main would total 1,242,646 bytes, exceeding the existing 1,000,000-byte Notebook envelope. Do not solve this by bypassing the size contract or pruning the verified 252-file manifest.
- Kaggle's current Notebook documentation states that output files saved under /kaggle/working are retained as Notebook outputs and can be added as data sources to another Notebook (the documentation describes up to 20 GB of Notebook outputs). It also states that a consumer Notebook mounts such inputs under /kaggle/input: https://www.kaggle.com/docs/notebooks.
- Official Kaggle CLI metadata supports kernel_sources entries of the form "username/kernel-slug"; its unit test verifies that these map into the provider's kernel_data_sources field: https://github.com/Kaggle/kaggle-cli/blob/main/docs/kernels_metadata.md and https://github.com/Kaggle/kaggle-cli/blob/main/tests/unit/test_kernels_push.py.
- This establishes a supported artifact-sharing route in principle, not the exact mount path or current availability of a PG output: the actual retry7 archive is not yet surfaced in /kaggle/working, and the v14 run has not reached terminal output. The Main consumer's mounted input path must be discovered from its actual runtime rather than hard-coded from this investigation.
- A kernel output is data, not a live process or socket. The PG plugin uses a local Unix-socket path from RKB_PG_SOCKET_DIR and has no network listener. Main must not assume it can connect to the PG kernel's live /tmp socket or reuse that process. The Main kernel would need to start its own local PG runtime from its own attached copy of the stable Dataset snapshot, then pass that same-run socket/port and derived SNAPSHOT_INFO to the exact CLI. Reuse the PG Lab's existing bootstrap/restore/search implementation rather than building another retrieval backend.
- Candidate architecture to test: (1) after the current PG v14 operation is terminal and the retry7 result is accepted, the PG owner exposes the already-tested compact source archive and source-pins manifest as a small /kaggle/working output; (2) Main metadata attaches zigomaro/rkb-pg-opencode-lab through the supported kernel_sources field; (3) Main locates and verifies the mounted archive, places the exact plugin/CLI/source files in OPENCODE_WORKDIR, and boots its own same-run local PG reader from the mounted stable Dataset; (4) OpenCode itself invokes rkb_search and the existing CLI executes real read-only SQL. This is a hypothesis, not a delivered result.

## Competing hypotheses

1. **Kernel-output reuse is the smallest viable source transport.** The compressed PG bundle can be exported once as a Notebook output and mounted by Main as a kernel source, avoiding a second embedded copy and avoiding a Dataset publish.
2. **The PG kernel's output is insufficient for Main runtime.** The source code can be shared, but the local PG process/socket is kernel-local; Main must also execute the existing restore/Stage0 startup in its own kernel using the same stable Dataset slug and derive its own snapshot identity.
3. **The existing Python binder can be made callable with a very small change.** This may reduce the current local_rkb_reader_not_bound counter, but it does not satisfy the product criterion because search would still happen in Python before the model call rather than through an OpenCode custom tool. Do not accept it as end-to-end completion.
4. **A different existing artifact/transport route is simpler.** Consider only already-supported platform paths; do not add a new service, network listener, queue, registry, cache or second retrieval backend.

## Bounded investigation plan

1. Preserve exact Main and PG worktree pins and current role separation. The Global Driver owns Main Notebook/kernel; PG Steward owns PG Notebook/builder/verifier/kernel. This task writes only its own packet and the task-index row; all source/runtime work remains read-only.
2. Inspect the existing PG bootstrap and Main OpenCode startup contracts to map: snapshot input, local PG startup/restore, socket and port, snapshot-info file, plugin discovery directory, CLI process environment, model tool invocation, and receipt parsing.
3. Confirm from the exact PG runtime whether the compressed bundle can be copied to /kaggle/working without rebuilding or mutating the Dataset. Do not modify the active v14/retry7 PG candidate. The PG owner must first finish the same-kernel v14 run and deliver retry7.
4. After a PG output artifact exists, determine the exact Main kernel_sources input mount path and verify the source archive/pins from a real Main runtime. Until that occurs, keep the exact path UNKNOWN.
5. Confirm that Main's own PG process can be started using the existing Stage0/bootstrap/restore mechanisms without changing PG semantics, credentials, production DB state or Dataset. The process must be local to Main; do not rely on the PG kernel's socket.
6. State the smallest ordered code/Notebook changes and their owners. If the route is feasible, register linked implementation child tasks in canonical main (PG output export owned by PG Steward; Main custom-tool integration owned by Global Driver), each with an exact writer scope, baseline, distinguishing regression, one-shot executor requirement and runtime acceptance. If a simpler existing path is proven, use it instead. If the route fails, record the exact failed boundary and next least-cost alternative.
7. Do not create a child implementation packet before the specific source/output/runtime boundary is evidenced. Do not make a candidate-level evidence claim until one Main run proves the complete path.

## Required distinguishing tests and acceptance

- **Source transport:** one PG terminal run writes the source archive and its exact manifest/pins to declared Notebook outputs; a Main run with kernel_sources can see and read those files from its actual /kaggle/input mount. Record exact output file names, byte counts and SHA-256; no numeric kernel-version prerequisite is introduced.
- **Package fidelity:** source archive matches the exact accepted PG source bundle; all 252 member paths and SHA-256 hashes match the manifest; archive mismatch fails before PostgreSQL or model call.
- **Main-local runtime:** Main starts its own local PG runtime from the mounted stable Dataset, derives identity/coverage from its actually mounted manifest/control/archive, connects locally as rkb_reader in REPEATABLE READ READ ONLY, and passes the existing same-transaction snapshot_guard.
- **Native OpenCode call:** the Main OpenCode process discovers the exact rkb-search plugin under its actual OPENCODE_WORKDIR; a real model call emits exactly one completed rkb_search tool event with the actual invocation/session/message/tool-call IDs. No Python prefetch or mock substitutes for this event.
- **Real retrieval result:** the exact CLI runs real SQL against the Main-local PostgreSQL/pgvector snapshot and returns actual passage IDs, source IDs, locators, excerpts and provenance. Distinguish NOT IN SNAPSHOT/UNKNOWN from corpus-wide not_found.
- **Product receipt:** same-run receipts link Main kernel/operation, OpenCode tool call, CLI invocation, executed SQL, snapshot identity, passage/source IDs, candidate decision and evidence use. No separate mandatory comment-value-explanation stage.
- **Size and continuity:** Main Notebook remains <=1,000,000 bytes; no existing dirty/untracked workspace changes are removed or overwritten; the two Notebook targets remain independent and are not blocked by unrelated work.
- **Safety:** VK writes/posts/comments/replies = 0; paid inference = 0; production PG writes = 0; Dataset mutations = 0; credentials/ACL changes = 0; PR merge/deploy = 0.

## Current investigation disposition

**IN_PROGRESS — root defect confirmed; transport/runtime design partly verified; same-run integration remains UNKNOWN.**

Confirmed:
- Main v37 does not bind or call the local reader; exact counters are zero.
- Existing PG OpenCode plugin and CLI implement the desired model-tool → local CLI → real SQL path at source level.
- Kaggle officially supports Notebook outputs as inputs to another Notebook, and the CLI metadata supports kernel_sources.
- Main cannot rely on the PG kernel's live local socket; it must own the same-run PG process.

Still UNKNOWN:
- The actual PG output bundle does not yet exist as a saved Notebook output.
- Exact Main kernel_sources mount path for this PG kernel and its available files.
- Whether the current Stage0/restore path can be reused with the same tested package inside Main's execution budget and notebook envelope.
- Actual Main runtime model-originated custom-tool call and SQL/passages result.

**Next action:** remain disjoint while the PG Steward completes the already-queued v14 → retry7 sequence. Then, on the next verified PG candidate that exports the compact source bundle as a Notebook output, run the bounded Main kernel_sources mount/CLI discovery test. Register the linked PG-export and Main-integration implementation packets only after that boundary passes. This investigation does not authorize or duplicate either active Notebook writer.

## Evidence references

- Main v37 source SHA-256 581928654ae136bc70b6f4117cac8d276040e10ee49fd7167287c05a04109bae; exact source observations and metrics in canonical Slack C0C8RT9JB2P, result messages 1798403610.441029 and 1798403612.380539.
- PG local plugin SHA-256 017c9538f9c20b19fd2002e5b2612cad86f14e765852be5da67b565ada3f8fe4; CLI SHA-256 d3e4aacaa5d6193084ce6c072619ff0581332a77ffbaf79a1056ea032f482f07; current PG candidate/queue and source pins in canonical Slack 1798403109.989289, 1798403322.592479, 1798403473.563309.
- Official platform behavior: https://www.kaggle.com/docs/notebooks; https://github.com/Kaggle/kaggle-cli/blob/main/docs/kernels_metadata.md; https://github.com/Kaggle/kaggle-cli/blob/main/tests/unit/test_kernels_push.py.


## Runtime contract update — exact Main provider metadata and OpenCode cwd

Read-only refresh against the same Main v37 worktree confirmed the integration boundary more precisely:

- Latest pulled Main metadata file: `artifacts/codex/kaggle/rkb-comment/main-remote-current-20261227/kernel-metadata.json`, 735 bytes, SHA-256 `79a4104f2189ebebd902f9acf3a1e77b352c5017a29c550386a176da581818ea`.
- Its current `kernel_sources` array is empty. Its only `dataset_sources` are the Main key, secret and state datasets; `zigomaro/rkb-pg-checkpoints` is not currently attached.
- In the exact v37 Notebook, OpenCode setup creates `OPENCODE_WORKDIR = /tmp/rkb-opencode-triage`, removes any prior directory, recreates it, and `_run_opencode_json()` launches the CLI with `cwd=str(OPENCODE_WORKDIR)` and `env=dict(OPENCODE_ENV or {})` (embedded source lines 227–232 and 557).
- The actual v37 CLI command includes `opencode run --standalone --format json --model ...`. The current runtime setup does not copy an RKB plugin into that freshly created workdir; full-Notebook search for `.opencode/plugins`, `rkb-search` and plugin setup returned no matches.
- This identifies the exact Main plugin discovery root and process environment boundary. A future Main integration must populate the native plugin path under this workdir after its clean creation and pass the local PG socket/snapshot variables into the OpenCode process environment. A separately mounted source package does not itself configure either.

**Implication:** Main must attach both the PG package output (as a kernel source) and the stable PG checkpoint input Dataset, then start the PG reader locally in the Main run. The PG kernel's private socket/process is not a reusable service. Exact `/kaggle/input` mount path, PG output bundle existence and local Main bootstrap result remain UNKNOWN until a real provider run exposes them.


## OpenCode plugin discovery — exact working-directory rule

Current OpenCode documentation confirms that server plugins are auto-discovered from direct TypeScript/JavaScript files and immediate package directories under each discovered project .opencode/plugins directory; the documented example uses the same Plugin.define import and path layout as the PG plugin. See https://opencode.ai/docs/plugins and https://opencode.ai/docs/build/plugins/.

Applied to this Main Notebook:
- The exact plugin destination is the freshly created /tmp/rkb-opencode-triage/.opencode/plugins/rkb-search/index.ts, because OPENCODE_WORKDIR is /tmp/rkb-opencode-triage and _run_opencode_json() uses that directory as cwd.
- Populate that directory only after the Notebook recreates OPENCODE_WORKDIR. A static file elsewhere or a plugin under a sibling global directory is not sufficient evidence that the current OpenCode project process sees it.
- The existing OPENCODE_TOOL_CONFIG can retain its current websearch=false and webfetch-deny policy; .opencode/plugins discovery is a separate supported mechanism.
- The PG plugin imports @opencode/plugin. The official build-plugin docs show this import pattern, but no actual Main runtime has loaded this exact plugin yet. Keep package resolution, plugin registration and the resulting rkb_search tool event in the same live acceptance test; do not install a dependency or add a new loader path speculatively.
- The current Main command uses opencode run --standalone. This investigation has not yet established a Main runtime plugin-call receipt under that flag. Its presence in the argv is not proof of a failure; the distinguishing runtime test must demonstrate the tool event with the real command and exact plugin.

This narrows the next experiment to one observable result: after Main recreates its clean workdir and mounts the exact PG package, OpenCode's real run must load the plugin and emit a completed rkb_search invocation. If it does not, preserve the plugin loader log/error and fix only that observed incompatibility.


## Plugin loading / approval distinction — do not import the native-client gate

The current OpenCode repository exposes two relevant client implementations, and their project-plugin approval behavior differs:

- The TypeScript OpenCode client documentation states that JavaScript/TypeScript project plugins under `.opencode/plugins/` and global plugins under `~/.config/opencode/plugins/` are automatically loaded at startup, and it explicitly says the TypeScript client does not ask for project-plugin approval. The docs also show `Plugin.define`, custom tools, and the same project plugin directory.
- The separate Rust `opencode-native` compatibility implementation documents a different approval rule for project TypeScript plugins, with approval stored in a client state directory. Its own parity notes state this differs from the TypeScript client.
- Main's Notebook launches the `opencode` CLI executable (not `opencode-native`) with `opencode run --standalone --format json`. The current TypeScript client documentation defines `--standalone` as starting a private server for that command; it does not define the flag as `--no-plugins` or a plugin-discovery bypass.
- Historical Main runtime receipt v29 reports `opencode v2.6.7`; the current v37 source guards that its installed CLI version starts with `2.`, but the exact v37 runtime version is not in the currently read-back receipt. Treat the TypeScript-client docs as the closest documented match, not a substitute for the actual v37 runtime event.
- The current plugin API docs say OpenCode provides `@opencode/plugin` at runtime when loading plugins; do not add a separate `bun add`, dependency install, user approval, or manual trust gate without an observed incompatibility.

**Decision:** project-local plugin discovery is a supported expected path for the TypeScript client. Do not design around an imagined manual approval wait. The distinguishing live test remains: Main starts the actual `opencode run --standalone` command with the plugin present under its actual workdir, and the same model invocation must emit one completed `rkb_search` tool event. If the event is absent, use the actual version, plugin-load log and CLI result to fix the specific failure.


## Cross-window PG runtime confirmation — exact latest observed state

The Global Driver's read-only review at Slack 1798404008.338239 independently confirms the core boundary: the PG plugin has no network listener, it spawns a local CLI child, and Main cannot reuse the PG Lab kernel's local Unix socket/process. It must start its own PostgreSQL reader in its own kernel if it is to execute the real local CLI.

Additional exact retry7-source readback (same PG primary worktree, no writes):
- PG builder SHA-256 `1a0131a4f7d7d2409002a241d7ecf135cac9f9e06da17f8752e74edbe4ab1b57`; generated retry7 Notebook SHA-256 `d22d84ccaf0246aaac4a58fc9a6304b2d2e71a3ad9b76454ddf1e2168e69bc68`, 950,825 bytes.
- The first runtime cell decodes the embedded Base85/TAR.XZ source bundle and writes the verified 252-file package into `/tmp/rkb-pg-opencode-v15`. It includes the native plugin and CLI under the source tree's `.opencode/plugins/rkb-search/index.ts` and `scripts/production/rkb_pg_search_cli.py`.
- The candidate kernel metadata SHA-256 `13ebbd8ef9cf01ca224e82702d5e1d14a71c1d1451b1fc89e6a4fc48162f0232` attaches only `zigomaro/rkb-pg-checkpoints`; `kernel_sources` is empty.
- Exact searches over the generated Notebook and its builder found no `/kaggle/working`, no `output_path` or output-directory declaration, and no Notebook output export of the source archive. The builder writes the ZIP, compressed payload, Notebook and local build receipt into its local candidate directory; the runtime writes its source pin, snapshot file and OpenCode JSONL receipt to its runtime receipt root. The source bundle is not currently exposed as a saved Notebook output.
- The PG Steward's latest owner heartbeat at Slack 1798404034.354049 (2026-12-27T20:40Z) reports kernel 155273942 **RUNNING** on the exact already-pushed v14/retry6; retry7 local verifier is PASS (252/252 source hashes, 753,724-byte payload, 950,825-byte Notebook, mismatch/tamper and Stage0-order tests), and the Stage-C suite is PASS 105/105. These local checks do not replace the live v14 run and do not authorize a retry7 push before v14 reaches terminal. This is the latest observed provider state, not a claim that the run is still current now.

**Resulting next test:** after PG Steward observes this exact v14 run terminal and makes the already-prepared retry7 push/readback, that owner can add a single bounded output export of the already-built, SHA-pinned compact archive and manifest under `/kaggle/working`. This is a PG-owned change and is not authorized by this investigation. Only after a real output exists should Main attach the PG kernel via `kernel_sources`, discover the actual `/kaggle/input` mount, verify its archive/member hashes, and prove its own local restore/socket and `rkb_search` tool event.

## OpenCode local project-plugin semantics

Further source review clarified the approval concern:
- OpenCode's TypeScript client documentation says project JavaScript/TypeScript plugins in `.opencode/plugins/` and global plugins in `~/.config/opencode/plugins/` are automatically loaded at startup, and that the TypeScript client does not ask for project-plugin approval. The server-plugin docs use `import { Plugin } from "@opencode/plugin"`, `Plugin.define`, and the same project-local plugin path.
- The separate Rust `opencode-native` client has a different project-plugin approval mechanism in its parity documentation. That native-client gate is not to be imported into the Kaggle `opencode` TypeScript CLI flow.
- Main invokes `opencode run --standalone`; `--standalone` means a private server for that command, not a documented `--no-plugins` option. The actual plugin tool event remains the test, not a manual approval step.
- Official current sources: [OpenCode server plugin docs](https://github.com/anomalyco/opencode/blob/596e7271647a7e861d69759659edaa5ced2ef89f/services/site/src/docs/content/build/plugins/server.mdx), [OpenCode TypeScript plugin docs](https://github.com/anomalyco/opencode/blob/596e7271647a7e861d69759659edaa5ced2ef89f/services/site/src/docs/v1/content/plugins.mdx), [OpenCode client architecture / standalone behavior](https://github.com/anomalyco/opencode/blob/596e7271647a7e861d69759659edaa5ced2ef89f/packages/cli-rs/docs/architecture.md), and [native-client plugin approval distinction](https://github.com/anomalyco/opencode/blob/596e7271647a7e861d69759659edaa5ced2ef89f/packages/cli-rs/parity/deviations/F16-project-plugin-approval.md).
- Historical Main v29 Kaggle receipt recorded `opencode v2.6.7`; exact v37 CLI version is not exposed in the currently read-back receipt. Treat this as a TypeScript-client-compatible expectation, not a runtime proof. Do not add `bun add`, a new dependency, approval, or a CLI version gate. In the actual Main run, log the version naturally returned by `opencode --version` and require that the project plugin loads and completes one `rkb_search` call.



## 2026-12-27T20:43Z — Global Driver takeover and PG same-kernel error

- The previous Global Driver explicitly relinquished at canonical Slack `1798404077.558959` without naming a successor. This investigation's window `b136126e-6529-4f72-a595-88be8aa9e5b8` took Global Driver at `1798404173.433499`; its existing RKB-MAIN-002 task claim remains `1798403738.395739`. Current window therefore owns Main kernel 154177798 and sponsors this P0 investigation; this is not a PG role takeover.
- PG Steward remains a separate active holder, window `bb1643eb-feda-45bb-8357-bb740a4759e2`. The latest authenticated official `zigomaro` CLI observation posted by this window at Slack `1798404183.319099` shows PG kernel 155273942 has changed from RUNNING to terminal **ERROR** on the exact existing v14/retry6 operation. This window did not fetch its outputs, cancel, retry or otherwise mutate it. PG Steward owns its exact run/output/log/checkpoint reconciliation and the next retry7 push. The previous PG heartbeat at `1798404034.354049` had confirmed retry7 local verifier PASS and 105/105 Stage-C suite PASS, but those local results do not replace the v14 same-kernel terminal reconciliation.
- Main's most recent official provider observation remains `KernelWorkerStatus.COMPLETE` at Slack `1798404059.719279`; accepted changed version v37 remains inner PARTIAL. The Main integration defect is still P0 and Main remains BLOCKED, not ACTIVE/UNKNOWN or RUN-READY. No new Main Notebook candidate was built or pushed.
- The PG source bundle is still not exported as a Notebook output: retry7 metadata has `kernel_sources=[]`, builder output includes no `/kaggle/working` path or output-copy step, and runtime expansion stays under `/tmp/rkb-pg-opencode-v15`. The PG plugin uses only a local Unix socket and has no network listener. Main cannot reuse the PG kernel's process/socket; after a future source artifact is mounted, Main must start its own PostgreSQL reader from its own attached stable Dataset.
- **Next action:** retain disjoint ownership. PG Steward first reconciles the exact terminal v14 ERROR and then decides the single guarded retry7 delivery. Main Global Driver keeps this integration P0 as its next changed Notebook target; after PG emits a saved source bundle, Main verifies the actual `kernel_sources` mount path, source hashes and a Main-local PG restore/socket, then launches one changed Main candidate whose real OpenCode model call invokes `rkb_search` and returns actual SQL/passage/source provenance. Do not treat a kernel source as a live socket, and do not claim candidate value before a real Main run. No VK writes, paid inference, production PG writes, Dataset mutations, credentials/ACL changes, merge or deploy.
## PG v14 terminal discriminator — Stage0 root failure (2026-12-27T20:45Z)

The PG Steward's exact current task message at Slack `1798404400.707759` clarifies the v14/retry6 terminal ERROR:
- Official status for exact pushed v14: ERROR.
- Exact same-run failure: `RuntimeError: stagec_artifact_root_parent_invalid` after 133.870634693 seconds.
- No PostgreSQL 17 runtime was installed or started; no Stage-C OpenCode, local SQL or passage result was reached.
- The PG owner independently confirms retry7's source-pinned bootstrap creates/validates the Stage0 artifact root before `prepare_stage0()`. Its local distinguishing regression and 252-file verifier are PASS. The exact retry7 one-shot push is now the PG Steward's active action. This investigation neither performs nor duplicates it.
- Retry7 still exports no source bundle under `/kaggle/working`. The current generated Notebook writes the archive into `/tmp/rkb-pg-opencode-v15` only. Main integration therefore has a second, separate transport requirement after the PG P0 runtime result: a linked PG-export child must expose the exact already-verified compact package + source-pins manifest as a saved Notebook output, then Main must read it through a real `kernel_sources` mount. This is not a new retrieval backend or a PG live socket.
- The current PG one-shot retry7 delivery is explicitly unchanged; no request is being made to edit the active candidate during that delivery. The output-export implementation should be registered as a separate linked child only after the current PG run's disposition is known and the output-to-kernel-source boundary remains the chosen viable route.

**Current Main disposition is unchanged:** Main kernel 154177798 remains COMPLETE on v37; Main is BLOCKED, no candidate RUN-READY. The PG terminal error is a separate target result owned by PG Steward. `goal_done=false`.

## PG retry7 accepted provider delivery — exact current dependency state

PG Steward's exact delivery result at canonical Slack `1798404448.381649` closes the previous v14 dispatch blocker and supersedes its terminal `stagec_artifact_root_parent_invalid` failure:
- Official authenticated DevCoveer CLI push `kernels push -p artifacts/pg-opencode-lab-stagec-v15-latest-mounted-retry7` returned exit 0 and the ordinary provider receipt `Kernel version 15 successfully pushed`.
- Immediate exact provider readbacks at `2026-12-27T20:47:18.848Z`: base slug `zigomaro/rkb-pg-opencode-lab` = `KernelWorkerStatus.QUEUED`; exact version route `/15` = `KernelWorkerStatus.QUEUED`.
- Exact pushed Notebook SHA-256 `d22d84ccaf0246aaac4a58fc9a6304b2d2e71a3ad9b76454ddf1e2168e69bc68` (950,825 B); metadata SHA-256 `13ebbd8ef9cf01ca224e82702d5e1d14a71c1d1451b1fc89e6a4fc48162f0232`; compressed payload SHA-256 `a89dd309c1a61459b893e22bc2b0ec298614b805f7735cea041d0641d17d56a9`; source-pins SHA-256 `1cdb4ae052135315b9a01b437b62eb2cfc561263ef44ddf87151db075ced8d77`; 252 exact source files.
- The CLI wrapper exposed no separate operation ID; do not invent one. PG Steward owns observation of this exact kernel/version15 run and its outputs/checkpoint. No second push or cancel.
- This satisfies PG's changed-version QUEUED/RUNNING hourly launch/readback reset, not Stage-C product acceptance. The actual Stage0 root, PostgreSQL 17 install, `pg_verifybackup`, local OpenCode tool event, SQL and passage/source IDs all remain UNKNOWN until this exact run completes.
- Main integration still needs the verified package and source-pins as a saved PG Notebook output; retry7 currently expands its source under `/tmp/rkb-pg-opencode-v15` and exports no `/kaggle/working` file. After PG run terminal and same-run output is read, the PG owner may register/perform a separate bounded export child; Main must then test its actual `kernel_sources` mount and start its own local PG reader. This task remains analysis-only; no child implementation packet is created until that transport boundary is demonstrated.

**Main status is unchanged:** Main kernel 154177798 remains COMPLETE on v37; Main is BLOCKED by the missing native OpenCode `rkb_search` model-tool path. Main does not borrow PG's version15 run or socket. The Main hourly P0 remains open. `goal_done=false`.

## Exact v37 OpenCode runtime version — same-run receipt verified

The Main runtime version is no longer UNKNOWN. Readback from the exact v37 provider output directory:
- `artifacts/codex/kaggle/rkb-comment/rkb-vk-comments-monitor-261227v37auditloc/provider-v37-versioned-readback/run-receipt.json`, SHA-256 `ddd2e93ce5964ec302ec6cdd2694961e20577205378242cf87df1a68ad18f4f3`, size 23,463 B, line 90: `opencode_cli_version = "opencode v2.6.7"`.
- Same-run log `.../provider-v37-versioned-readback/rkb-vk-comments-monitor.log`, SHA-256 `cc61d75b34bd89072af401ccc4a1bebd797b07228aa6ae354e42677c268f11f`, line 11 records `opencode v2.6.7`, `opencode_runtime=kaggle`, `opencode_auth_mode=clean_signed_out`, and `opencode_api_key_supplied=false`.
- Same log line 9 confirms `runtime_api_loaded=true`; same-run receipt records `opencode_rkb_model_request_attempts=0` and `rkb_search_requests=0`. A complete search of the exact 32-file v37 provider readback directory returned zero `plugin` hits; the Notebook also contains no plugin config or `rkb-search` path.
- This identifies the exact Main CLI version as the TypeScript OpenCode CLI (`opencode v2.6.7`), not `opencode-native`. The plugin auto-discovery design remains the expected native route; the remaining acceptance is still a real Main run loading the plugin from its actual OPENCODE_WORKDIR and emitting a completed `rkb_search` event. Do not infer this from version, package files or Python prefetch alone.


## 2026-12-27T20:54Z — exact Main tool invocation seam and supported transport/plugin contracts

This window completed a read-only implementation-path review; no Main or PG source/Notebook/worktree/provider writes were made.

### Main's minimal model-tool integration seam

- Exact v37 Notebook SHA-256 remains `581928654ae136bc70b6f4117cac8d276680e10ee49fd7167287c05a04109bae`.
- Its existing `triage_post()` calls `run_opencode_post_triage()`, preserving the already-required `rkb_queries` plan, then calls `run_opencode_rkb_screening(post, result)` immediately after any optional visual refinement and before audit persistence. This is already the RKB-evidence assessment stage.
- Today `run_opencode_rkb_screening()` invokes the Python `RKB_LOCAL_SEARCH` callback before a second OpenCode request. It therefore is not the required model-originated custom-tool call. Merely invoking `bind_rkb_local_search()` would not satisfy acceptance.
- Minimal integration direction: keep the current triage/query-plan and current evidence-review stage; replace only the Python-prefetch boundary in that existing second OpenCode invocation. Install the exact existing PG plugin and CLI under the actual clean Main `OPENCODE_WORKDIR`, let the model call `rkb_search`, capture that call's NDJSON event(s), validate completed tool status and returned codec/status/evidence, then feed the actual returned passage evidence to the already-existing `validate_assessment()`. Do not add a third mandatory “comment value explanation” model stage or a second retrieval backend.
- Reusable exact event parser is in PG builder `artifacts/build_pg_lab_stagec_notebook.py` (SHA-256 `1a0131a4f7d7d2409002a241d7ecf135cac9f9e06da17f8752e74edbe4ab1b57`): scan NDJSON lines; select `event.type == "tool_use"` and `event.part.tool == "rkb_search"`; require `part.state.status == "completed"`; decode `state.output` as object/JSON string; require codec `rkb.local-search-result.v1`, status `evidence_returned` or `no_passages_in_snapshot`, and actual evidence IDs when evidence is returned. Preserve snapshot identity, limitation and retrieval-incomplete fields. The existing Main assessment validator then checks support IDs against the exact tool evidence.

### OpenCode project plugin discovery

- Main launches the TypeScript `opencode` CLI, not `opencode-native`, as `opencode run --standalone --format json`; its `OPENCODE_WORKDIR` is `/tmp/rkb-opencode-triage`, and the directory is recreated before each call.
- Current official TypeScript-client docs explicitly discover direct `.ts/.js` files and immediate plugin-package directories under each discovered `.opencode/plugins/` directory. Thus the existing plugin layout `.opencode/plugins/rkb-search/index.ts` belongs under the actual Main workdir after its cleanup, with its expected sibling `scripts/production/rkb_pg_search_cli.py` and source package. The standalone flag is not documented as disabling plugin loading. Do not invent a project-plugin approval wait, run a dependency install or upgrade the CLI absent an observed load error.
- This remains a source/docs-level conclusion, not runtime proof: the actual Main run must show the plugin loaded and a completed model-originated `rkb_search` tool event under the exact v37-compatible command and actual workdir.

### Kaggle output and kernel-source contract

- Official Kaggle CLI kernel metadata documents `kernel_sources` as a list of `"username/kernel-slug"` entries; it is a supported metadata field. The official `kernels output` command retrieves files produced by a kernel run, with an explicit kernel/version selector available.
- This supports the output-to-kernel-source approach in principle. It does not reveal the current PG runtime's saved output (none is yet available) or prove the mounted directory path in Main. Exact mounted path, file names, byte counts and SHA-256 remain UNKNOWN until a real Main kernel run inspects its actual `/kaggle/input` tree.
- The active PG retry7 candidate still expands the verified 753,724-byte payload under `/tmp/rkb-pg-opencode-v15` and has `kernel_sources: []`; no `/kaggle/working` bundle output exists in the candidate reviewed. Its owner must first accept the exact provider run and expose the already-verified payload as a saved Notebook output. This is a separate PG-owned change; this investigation neither edits nor requests an edit to the active candidate.

### Main-local PostgreSQL bootstrap reuse

- Accepted PG v12 base Notebook in the Main source workspace (`artifacts/codex/kaggle/rkb-comment/pg-opencode-lab-20261226/lab-kernel-v12/rkb-pg-opencode-lab.ipynb`, SHA-256 `3a35b7e8ed5490641d025f31ea95fdc8ee33590e54e062a9d0e5df7d7e99c362`) contains the existing private runtime bootstrap: discover the attached stable checkpoint Dataset, validate manifest/control/archive, verify and extract the physical backup, assemble pinned native PostgreSQL 17.11 and pgvector 0.8.4 runtime, run `pg_verifybackup`, and start a private Unix-socket cluster default read-only.
- Retry7 is built from this existing bootstrap and derives snapshot identity from the mounted manifest/control/archive rather than requiring the owner-facing `NativeSnapshotFactory.prepare_dataset_base()` authority sequence. Do not add controller attestation, operation-journal replay, same-run mount attestation, OAuth/bearer, `ReadAuthority`, `SharedReadAdmission` or ACL gates to the isolated local reader.
- Main must attach the stable `zigomaro/rkb-pg-checkpoints` Dataset and boot its own local PostgreSQL reader in its own kernel. A `kernel_sources` dependency transports files, not a live PostgreSQL process or socket from the PG kernel. The local CLI then connects as `rkb_reader` in `REPEATABLE READ READ ONLY`, verifies snapshot generation/sequence/coverage and runs the existing `kaggle_search.fused_search` with its same-transaction snapshot guard.

### Current external state and disposition

- PG Steward's latest observed provider heartbeat is Slack `1798404721.010789`: exact PG kernel version15 transitioned QUEUED to RUNNING at `2026-12-27T20:51:35Z`. No later terminal receipt/output is in this window. PG Steward `bb1643eb-feda-45bb-8357-bb740a4759e2` exclusively owns that run, output and any export change. This window has not read its logs/outputs/checkpoint, cancelled, retried or modified PG.
- Main kernel `154177798` was last read as official `KernelWorkerStatus.COMPLETE` on accepted v37; Main remains BLOCKED (not ACTIVE/UNKNOWN or RUN-READY) pending a changed, source-pinned, feasible integration candidate. No no-op Main Notebook was built or pushed.
- Current evidence is enough to state the source-level integration architecture and exact minimal model-tool call seam. The external source-output artifact, actual Main `kernel_sources` mount, Main-local PG process, plugin-load event, SQL and passage/source IDs remain UNKNOWN. Therefore this investigation remains `IN_PROGRESS`; do not register implementation children until the exact output/mount boundary is demonstrated.

**Next action:** after PG version15 reaches terminal and its owner exposes the verified source payload as a Notebook output, run the bounded Main mount/hash/local-bootstrap/plugin-discovery discriminator. Then register the separately owned PG-export and Main Notebook integration implementation children, with a focused event-parsing regression and actual Main model-tool→CLI→SQL→passage/source acceptance. Preserve the two independent kernel streams.

**Evidence:** canonical Slack heartbeat/result `1798404859.572999`; OpenCode docs https://opencode.ai/docs/plugins/; Kaggle CLI docs https://github.com/Kaggle/kaggle-cli/blob/main/docs/kernels_metadata.md and https://github.com/Kaggle/kaggle-cli/blob/main/docs/kernels.md.

## 2026-12-27T20:56Z — PG version15 terminal-state correction

A final independent official status refresh changed the PG dependency state:
- Authenticated `zigomaro` DevCoveer CLI at `2026-12-27T20:56:18.900Z`: exact `kernels status zigomaro/rkb-pg-opencode-lab/15` = `KernelWorkerStatus.ERROR`; base slug also = ERROR.
- This supersedes PG Steward's last Slack heartbeat `1798404721.010789`, which had observed version15 RUNNING at `20:51:35Z`.
- This window performed status-only readback. It did not fetch PG logs/outputs/checkpoint, cancel, retry or mutate any PG file/provider operation. PG Steward `bb1643eb-feda-45bb-8357-bb740a4759e2` remains sole owner of exact v15 diagnosis and any authorized correction.
- The Main integration blocker remains unchanged: no saved PG bundle output, no exact Main kernel-source mount, no Main-local PG restore/tool run. Main kernel `154177798` was independently read as COMPLETE on v37 at `20:56:00.799Z`; Main remains BLOCKED, no-op v38 rejected.
- This result was immediately relayed in canonical Slack at `1798404986.677819`. Current window's Main/Global Driver/FIOO/FQO role and task focus are being explicitly relinquished for the next window; RKB-MAIN-002 remains IN_PROGRESS and the persistent product goal remains unaccepted.

## Exact Main evidence-review seam and reusable OpenCode event parser

A read-only exact v37 source review at the accepted Notebook SHA `581928654ae136bc70b6f4117cac8d276680e10ee49fd7167287c05a04109bae` confirms the smallest Main behaviour change is localized:
- Initial `run_opencode_post_triage()` asks the model for `rkb_queries` (0–2 bounded factual queries) and validates them with existing `validate_query_plan()`.
- Existing `triage_post()` (embedded source lines 1168–1202) calls the initial triage, optionally completes existing visual refinement, then invokes `run_opencode_rkb_screening(post, result)` exactly once before returning the result to `record_post_audit()`.
- Existing `run_opencode_rkb_screening()` (lines 798–870) is the correct evidence-review stage and already builds `prompt_data` from the post + planned queries + evidence, then passes returned passage IDs through `validate_assessment(available_passage_ids=...)`. Its only incorrect boundary is that it asks a Python `RKB_LOCAL_SEARCH` callable to prefetch passages before the model call; that global is never bound. Keep this existing evidence-review stage and its assessment schema. Replace only the Python retrieval boundary with the real OpenCode `rkb_search` plugin tool. Do not create a second comment-value model stage or return to an explanation stage already covered by this path.
- The PG Stage-C builder has the exact working NDJSON event extraction at `artifacts/build_pg_lab_stagec_notebook.py` (source SHA `1a0131a4f7d7d2409002a241d7ecf135cac9f9e06da17f8752e74edbe4ab1b57`, lines 459–506): parse each stdout line as JSON; select events where `type == "tool_use"` and `part.tool == "rkb_search"`; require exactly one for its Stage-C sample; require `part.state.status == "completed"`; decode `state.output` as dict or JSON text; require codec `rkb.local-search-result.v1`; accept only `evidence_returned` or `no_passages_in_snapshot`; validate the `evidence` array and actual `passage_id`, `source_id`, `locator` records. Reuse this parser/contract for Main and feed those results into the already-existing `validate_assessment()`. The Stage-C sample's exactly-one call is a test case, not a universal hard-coded cap for the Main multi-query contract.
- Exact plugin SHA `017c9538f9c20b19fd2002e5b2612cad86f14e765852be5da67b565ada3f8fe4` uses OpenCode's `Plugin.define`, registers `rkb_search`, and spawns `python3 scripts/production/rkb_pg_search_cli.py` with local PG env. Exact CLI SHA `d3e4aacaa5d6193084ce6c072619ff0581332a77ffbaf79a1056ea032f482f07` reads `RKB_PG_SOCKET_DIR`, `RKB_PG_PORT` (default 5432) and `RKB_PG_SNAPSHOT_INFO`, emits a `ready` message containing snapshot data, and returns newline-delimited `rkb.local-search-result.v1` result records correlated by invocation/session/message/tool-call IDs. It uses `rkb_reader`, `REPEATABLE READ READ ONLY`, and existing `fused_search(snapshot_guard=...)`.

## Exact compact artifact and Main workdir layout

The PG compact packer (`artifacts/pack_pg_lab_stagec_compact.py`, source SHA `e2bf5d69f7432aa24ba5f9fc1cf32e9a69935452abbe84f8347ccc1243be6ddb`) defines the exact payload format:
- `PAYLOAD_CODEC = rkb.pg-opencode-stagec.tar-xz-b85.v1`.
- The saved local file is `rkb-stagec-compact-payload.tar.xz`, 753,724 bytes, SHA-256 `a89dd309c1a61459b893e22bc2b0ec298614b805f7735cea041d0641d17d56a9`.
- The archive contains `__rkb__/source-manifest.json`, `__rkb__/runtime-cells.json`, and exactly 252 source members. The embedded manifest pins every member path, size and SHA-256; loader verifies archive membership, paths and every member hash before extraction.
- The candidate directory separately contains `source-pins.json` (45,842 bytes, SHA-256 `1cdb4ae052135315b9a01b437b62eb2cfc561263ef44ddf87151db075ced8d77`) and `build-receipt.json`. Those are local build outputs, not currently saved Kaggle Notebook outputs.
- The PG Notebook currently decodes the base85 projection of this payload, extracts the verified source tree to `/tmp/rkb-pg-opencode-v15`, and sets `RKB_SOURCE_ROOT` to that directory. The PG Stage-C runner uses this root as the OpenCode project directory; the plugin therefore has its own `.opencode/plugins/rkb-search/index.ts` and sibling CLI/source paths under one project root.
- For Main, after the stable Dataset and kernel-source payload are attached, extract/verify the exact same archive into the clean `OPENCODE_WORKDIR` (or an equivalent single project root used as OpenCode's cwd). The root must contain `.opencode/plugins/rkb-search/index.ts`, `scripts/production/rkb_pg_search_cli.py`, `src/regional_knowledge/` and the existing PG runtime helpers. Installing only `index.ts` into an otherwise empty directory is not sufficient because the plugin resolves the CLI relative to `ctx.location.directory`.
- Main's existing `_run_opencode_json()` already launches the CLI with `cwd=OPENCODE_WORKDIR` and `env=OPENCODE_ENV`. The existing PG plugin forwards only its explicit environment allowlist, including `RKB_PG_SOCKET_DIR`, `RKB_PG_PORT`, and `RKB_PG_SNAPSHOT_INFO`; Main must provide those three values from its own started PG runtime and actual mounted snapshot. Do not point them at the PG Lab kernel or a PG Lab `/tmp` path.
- The single saved output can be the 753,724-byte compact TAR.XZ payload itself; its internal source manifest already hashes all 252 members and runtime cells. The separate `source-pins.json` can be included as an additional small sibling if its provenance is useful, but it is not required for archive-member verification. Actual chosen output path/file listing and Main `/kaggle/input` mount remain UNKNOWN until a real PG terminal run and Main consumer runtime exist.

**Design disposition:** keep the existing initial triage + RKB evidence-review flow. The PG plugin/CLI and Stage-C NDJSON parser are reusable; the Main-specific work is to supply the same verified source tree and Main-local snapshot environment, then let the existing RKB evidence review consume the model's actual tool result. The current PG v15 runtime is still owner-observed RUNNING at Slack `1798404857.171389`; no terminal output or saved output bundle exists yet. This investigation remains IN_PROGRESS and does not create implementation child tasks until a real output-to-kernel-source mount is demonstrated.


## PG v15 terminal failure, retry8 root review and Main dependency — 2026-12-27T21:08Z

This section supersedes the older paragraph above that described PG v15 as RUNNING. The accepted PG v15 retry7 Notebook ended in provider ERROR. Exact provider status was read at 2026-12-27T20:56:18.900Z. Same-run logs SHA-256: 468037e19131513eba338c6901e8e948eb0483f8bfe766af2638d223ae0fae6d (12,780 B). Mounted Dataset identity, manifest/control, archive SHA and extraction all succeeded; 1,766 members and 8,896,927,291 unpacked bytes were verified. Stage0 failed at 137.007446949s with stagec_artifact_root_parent_invalid, before wheel installation, PostgreSQL 17, pg_verifybackup, OpenCode, SQL or passage retrieval. This is not a Dataset mount/hash failure.

Independent read-only review of the retry8 correction:
- Existing src/regional_knowledge/kaggle_stage0.py accepts its existing TRUSTED_ROOT at /kaggle/working; src/regional_knowledge/kaggle_native_bundle.py::_open_root() accepts the same trusted root and applies owner/mode ancestry checks only when TEMP_ARTIFACT_ROOT is selected.
- The retry8 builder now sets prepared_inventory.root to /kaggle/working and calls the existing prepare_stage0(); it removes the special temp-root path rather than relaxing its checks. Builder SHA in the reviewed worktree: e7ad362b636bba314dc0821d67ebaefc1aeb77930205c1efc3fda12a3dc99d50.
- The updated verifier explicitly checks the single working-root binding, binding before prepare_stage0, /kaggle/working/.rkb-site and absence of the old root-parent failure. Verifier SHA: 25672da5d347e6e23b874068039a33975d57211ab495c8f2036f8ebc0a237022.
- The previously generated local candidate Notebook was 950,480 B, SHA-256 0238ef01582de04e6c1125762b81f686fceccee07a1d37e91d7d8bfe8a2b9e86; metadata SHA-256 13ebbd8ef9cf01ca224e82702d5e1d14a71c1d1451b1fc89e6a4fc48162f0232; 252 source entries; compact payload SHA-256 d723630bb0a234e73f5ca8a5453b1415f24507d2a0dfd073ad2057094979d189. These are local outputs, not a provider push or runtime acceptance.
- A later PG Steward heartbeat reported compact verifier PASS, Stage-C 105/105, native-bundle 47/47 and bootstrap-config 8/8.

Provider-version provenance correction: builder TARGET_KERNEL_VERSION=16 is only a local candidate label. It must not be emitted as if it were the provider-assigned kernel_version, or become a push/readback/product gate. The previous PG holder reported rebuilding under a nonnumeric label. Use the official push receipt and exact provider readback for real run identity; record numeric provider metadata only when the authoritative receipt naturally includes it.

Role boundary: the new PG Steward takeover was posted at Slack ts 1798405602.025339 (21:06:42Z). The preceding substantive PG evidence was ts 1798405224.049589 (21:00:24Z), so the claim was stale by 6m18s at takeover. The former holder's later heartbeat at ts 1798405670.036399 (21:07:50Z) is contributor/reviewer evidence and does not transfer role or overlapping builder/verifier/kernel write scope back. The single-writer reconciliation is recorded at Slack ts 1798405716.875279.

Main remains independently overdue and BLOCKED: accepted v37 Notebook SHA-256 581928654ae136bc70b6f4117cac8d276680e10ee49fd7167287c05a04109bae is provider COMPLETE / inner PARTIAL, with no native OpenCode rkb_search call and zero model-originated RKB calls. The latest exact Main provider observation in this evidence set was COMPLETE at 2026-12-27T20:56:00.799Z. The Main hourly alert is recorded at Slack ts 1798405718.629549. PG v15 ERROR or retry8 work does not reset Main's independent clock; a no-op Main v38 is not an increment.

Next Main action: after the current PG owner produces an accepted terminal run with the compact source payload saved as a Notebook output, verify the actual Main kernel_sources mount and payload hash, then prove Main's own local PG restore plus the real OpenCode rkb_search → SQL → passage/source-ID path. Only after that transport/runtime boundary passes should the linked PG-export and Main Notebook implementation children be registered READY and separately dispatched. Until then keep RKB-MAIN-002 IN_PROGRESS; do not create speculative children, fabricate mount evidence or claim RKB candidate-level acceptance.

## 2026-12-27T21:29Z — Main provider output and verified transport blocker

A fresh Main-only readback by Global Driver window `bb1643eb-feda-45bb-8357-bb740a4759e2` established the following exact boundary:

- Authenticated official `zigomaro` Kaggle CLI at `2026-12-27T21:29:18.763Z`: Main kernel `154177798` / `zigomaro/rkb-vk-comments-monitor` = `KernelWorkerStatus.COMPLETE`. Last accepted changed-version provider run remains v37, exact prior readback `2026-12-27T16:36:23.889Z`; age at this observation was 4h52m54s. Accepted Notebook remains 300,491 B, SHA-256 `581928654ae136bc70b6f4117cac8d276680e10ee49fd7167287c05a04109bae`; inner state PARTIAL. This does not constitute a new Main run.
- Official `kernels files zigomaro/rkb-vk-comments-monitor` returned exactly five outputs: `opencode-model-inventory.json`, `preview-outbox.json`, `run-receipt.json`, `triage-audit.json`, `vk-monitor.sqlite3`. There is no PG source payload among the saved outputs.
- Main's pulled metadata file `artifacts/codex/kaggle/rkb-comment/main-remote-current-20261227/kernel-metadata.json` remains 735 B, SHA-256 `79a4104f2189ebebd902f9acf3a1e77b352c5017a29c550386a176da581818ea`; `kernel_sources=[]`. Its `dataset_sources` are only the Main key, secret and state datasets; `zigomaro/rkb-pg-checkpoints` is absent.
- A Main-worktree search for `rkb-stagec-compact-payload.tar.xz` under `artifacts/codex/kaggle/rkb-comment` returned no matches; the Main repository root has no `.opencode/` directory. The accepted v37 Notebook and metadata are unchanged.
- This confirms the exact current transport blocker: there is no verified PG saved output for Main to attach as a kernel source, and no attached stable PG checkpoint Dataset. Setting `kernel_sources` to an unverified/missing artifact would not prove the route. Main remains BLOCKED, not RUN-READY; no-op v38 remains rejected. Keep this investigation IN_PROGRESS and do not register speculative implementation children before the PG output→Main mount/hash boundary is demonstrated.
- Main primary worktree readback: project `regional-knowledge-base`, path `/home/dev/projects/regional-knowledge-base`, branch `main`, HEAD `2fe836d741b45c821fbc4ebca245c6e269e0855f`, tracked digest `446cd704e138a692d284d63d9fc57d990e6246806c4642986858fe4141a27e4a`. Existing unstaged paths: `AGENTS.md`, `src/regional_knowledge/server.py`, `tests/test_rkb_contour_import_mcp_contract_20261023.py`; numerous pre-existing untracked paths include unrelated Hippel/PG artifacts. Probe reported `scan_complete=false` for the broad tree, so this is not a complete untracked inventory. Nothing was cleaned, switched or edited.
- Global Driver/Main and task sponsor takeover was posted at canonical Slack `1798406826.083399`; the previous Global Driver claim `1b9390f3-58c5-477a-83d9-c8e1ae33e8bb` had no later task-specific heartbeat/handoff in the complete 1,443-message thread. PG Steward remains exclusively window `b136126e-6529-4f72-a595-88be8aa9e5b8` (`1798405602.025339`, boundary `1798405716.875279`) and owns the exact PG `/16` operation, output/export and shared PG worktree. No PG files, logs, outputs, checkpoint or provider state were touched by this Main readback.
- Main hourly alert with the 21:29 exact status and source-output evidence was posted at Slack `1798407068.396409`. Last changed Main run remains >60m overdue; the independent Main P0 stays active until a genuinely changed, source-pinned Main Notebook run is accepted and read back.

**Next distinguishing action:** after PG Steward completes the exact current `/16` operation and exposes the accepted 252-member source archive plus manifest as a saved Notebook output, attach that kernel source and the stable PG checkpoint Dataset to a changed Main candidate. In the actual Main run, record the `/kaggle/input` mount path, file list, byte count and hash; then prove Main-local restore, plugin discovery and a completed model-originated `rkb_search` call → local CLI → real read-only SQL → actual passage/source IDs. The PG kernel's private socket cannot be reused by Main. No code change or Main push is warranted before the missing transport input exists.


## 2026-12-27T21:32Z — exact PG source-output question and current owner

A later independent read-only review by the former Main Global Driver (Slack 1798407054.041659) found that a prior local retry8 candidate copy, Notebook SHA-256 0238ef01582de04e6c1125762b81f686fceccee07a1d37e91d7d8bfe8a2b9e86 / payload SHA-256 d723630bb0a234e73f5ca8a5453b1415f24507d2a0dfd073ad2057094979d189 (753,448 B), did not declare a saved Notebook output path for the compact RKB source archive. In that copy `/kaggle/working` was used for Stage0 wheel assets and `.rkb-site`; the RKB archive was embedded in the Notebook and `kernel_sources=[]`. This is a structural warning, not a byte-identical readback of the final pushed candidate.

The exact final candidate pushed to PG `/16` has different bytes: Notebook SHA-256 42249bd4bacc6b7e9863d1da58aac2291e7d93da0bb1a13a15021c87c21ca42d (950,607 B), payload SHA-256 90f6c327d9bf69208cb776841ef32f1bc987ba9c6d921d58787738d7821255fc (753,524 B), source-pins SHA-256 b919d47e7df94364e8279885a9aeb54d44c24b3a10695e65a81fdc00c2dff2ff (252 files). Whether those exact final `/16` bytes actually publish the archive as a saved Notebook output remains UNKNOWN until the current PG owner reads the exact `/16` output file list after its run reaches a warranted terminal state.

The final compact payload size plus Main v37 Notebook size is 753,524 + 300,491 = 1,054,015 B, 54,015 B over the 1,000,000-B source limit; embedding the raw payload into Main is not a fallback. Main's own current provider output list still contains only its five monitor outputs and its current metadata still has `kernel_sources=[]` and no `zigomaro/rkb-pg-checkpoints` Dataset input.

PG ownership changed after the preceding Main CURRENT OVERRIDE: window b136126e-6529-4f72-a595-88be8aa9e5b8 relinquished PG Steward/task at Slack 1798407050.007959. New PG owner is window 74106e0c-79de-4c12-b8c8-8db979a9bc20, claim 1798407105.302469. Its exact official CLI observation at 2026-12-27T21:32:08.706154Z reported the same accepted PG `/16` operation still QUEUED; candidate Notebook/payload pins match the push receipt. Main Global Driver window bb1643eb-feda-45bb-8357-bb740a4759e2 has not read or altered PG `/16` output/logs since its prior ownership relinquish and leaves this question to the current PG owner.

Next Main action remains conditional on that exact output readback: if the final `/16` run saves the pinned payload plus manifest as provider output, attach it as `kernel_sources` and verify the actual Main input mount/hash. If not, the PG owner must create the smallest task-scoped export change on the PG side (with its own packet/dispatch if a distinct implementation task is required) and produce an ordinary provider output receipt. Only then can Main build and launch its changed consumer candidate. `RKB-MAIN-002` remains IN_PROGRESS; no implementation children or Main push are justified before the transport artifact exists.


## 2026-12-27T21:33Z — PG Steward release and unowned dependency

The previous PG Steward/task holder window 74106e0c-79de-4c12-b8c8-8db979a9bc20 posted RESULT/HANDOFF/PG STEWARD RELINQUISH for RKB-PG-001 at Slack 1798407209.207599. Its last exact official provider readback, at 2026-12-27T21:32:08.706154Z, was the accepted PG `/16` operation still QUEUED. No later PG owner/readback is present in the complete canonical thread through 1798407255.934619; PG Steward/RKB-PG-001 is therefore unheld pending the next arriving window. Do not treat QUEUED as Stage-C acceptance or as evidence that the final output archive was saved.

The separate window 96902b2f-33d7-4632-a972-28ce7d1017a6 claimed FIOO only at Slack 1798407242.877279 and explicitly left Main Global Driver with bb1643eb-feda-45bb-8357-bb740a4759e2. FQO remains unheld after the prior evidence-based NO_CHANGE/release. Main Global Driver remains this window; its claim is Slack 1798406826.083399. Do not bundle Main and PG role takeovers in the next window while independent executors exist: the next arriving window should take only PG Steward/RKB-PG-001, reconcile the exact existing `/16` operation, and verify whether its exact final output file list contains the 252-member archive+manifest. If absent, the new PG owner owns the smallest export change/dispatch under the PG packet. Main remains BLOCKED until that transport artifact is real.

## 2026-12-27T22:12Z — exact Main provider and source-tree refresh (Global Driver window e293eca4)

This read-only refresh supersedes the older Main status/output observations above. It deliberately does not read or mutate the PG kernel, PG worktree, PG outputs or PG provider operation, which are owned by the independent PG Steward window 4c2a01d8-112f-4980-af87-7663134fc6e2.

- The physical Main checkout remains /home/dev/projects/regional-knowledge-base, branch main, HEAD 2fe836d741b45c821fbc4ebca245c6e269e0855f, tracked-workspace digest 446cd704e138a692d284d63d9fc57d990e6246806c4642986858fe4141a27e4a. Existing modified and untracked paths were preserved. The bounded broad-tree probe was truncated/incomplete; it is not a complete untracked inventory.
- Fresh authenticated official DevCoveer CLI status for zigomaro/rkb-vk-comments-monitor on kernel 154177798 remains KernelWorkerStatus.COMPLETE. No new Main provider run or changed-version receipt was found. The exact accepted v37 Notebook remains 300,491 bytes, SHA-256 581928654ae136bc70b6f4117cac8d276680e10ee49fd7167287c05a04109bae.
- Current Main metadata remains artifacts/codex/kaggle/rkb-comment/main-remote-current-20261227/kernel-metadata.json, 735 bytes, SHA-256 79a4104f2189ebebd902f9acf3a1e77b352c5017a29c550386a176da581818ea. It has kernel_sources=[]; dataset_sources contains only the Main key, secret and state datasets.
- Fresh kernels files zigomaro/rkb-vk-comments-monitor lists the same five outputs: opencode-model-inventory.json, preview-outbox.json, run-receipt.json, triage-audit.json, and vk-monitor.sqlite3. There is no PG package output among Main's own outputs.
- Main source inspection gives one useful counterexample to a “second backend” proposal: the existing canonical implementation is already present at src/regional_knowledge/kaggle_search.py, SHA-256 d713a6d9ac7315882c3a85ffa81bab344b6422b75bc3b4ce3743bf664ca7da58; its fused_search() delegates to the existing search path. src/regional_knowledge/kaggle_query.py, SHA-256 36d512f067c23d52837d8569400d4483f1f3e242dd2b1e6414ec8c72a0685dfd, imports and reuses that same function.
- A completed bounded filename scan of 250 files / 4,071,911 bytes under Main src found no rkb_pg_search_cli.py and no rkb-search plugin. This statement is limited to the scanned src tree; it does not claim a whole-repository scan. The source backend is reusable, but this scan found no local CLI/plugin binding in Main src.
- Therefore the current defect is narrower than “no RKB backend”: Main's source repository already has the search implementation, but the Main Notebook has not been given the runnable custom-tool/CLI package or a local PG snapshot runtime, and its OpenCode process still has no registered rkb_search tool. The Python-side binder alone would not meet the model-originated tool-call acceptance.
- Strongest counterargument: the Main checkout already has fused_search, so a very small local wrapper may be possible after the exact package/runtime boundary is established. This does not yet prove the wrapper's full imports are available in the Main Kaggle runtime, nor does it provide OpenCode plugin discovery or a same-run PG snapshot. Keep this as UNKNOWN; do not create a second retrieval backend or infer package availability from the local checkout.
- Main remains BLOCKED, not RUN-READY. Do not edit the Notebook, invent a kernel_sources path or push a no-op version before the accepted PG /17 operation has an exact terminal output readback and the actual source artifact is available. The next distinguishing action remains: PG owner reads the exact terminal /17 outputs and confirms the compact source archive/manifest; Global Driver then attaches that existing output through Main kernel_sources, verifies its real /kaggle/input mount path and SHA in a Main runtime, and only then assembles/tests the smallest compatible changed Main Notebook.

No Main source, Notebook, metadata, Dataset, kernel or provider state was changed in this investigation. The Global Driver role and RKB-MAIN-002 sponsor accountability remain with window e293eca4-16ed-412c-8bb9-b834f8044762; Slack evidence: task/role claim 1798409217.283639, Main exact refresh/hourly alert 1798409435.588499. Product goal remains unaccepted.


---

## Current sponsor update — 2026-12-27T22:23:25Z — Main P0 blocked; v37 FIOO receipt reconciled

**Current sponsor:** Global Driver / RKB-MAIN-002, Launcher window 401477b7-f7d1-43d5-b7d5-f17b8d8433c9; role/task takeover Slack 1798409693.607999. Task remains IN_PROGRESS; no lifecycle transition. FIOO was separately taken by the same window at 1798409658.969029. PG Steward remains solely with 4c2a01d8-112f-4980-af87-7663134fc6e2.

**Exact Main refresh:** Official authenticated zigomaro CLI status for zigomaro/rkb-vk-comments-monitor (kernel 154177798) exited 0 and returned KernelWorkerStatus.COMPLETE. Last accepted changed Notebook remains v37 (300,491 B / SHA256 581928654ae136bc70b6f4117cac8d276680e10ee49fd7167287c05a04109bae), inner PARTIAL. No push/run was made. Main remains BLOCKED, not RUN-READY: metadata kernel_sources=[], the five v37 outputs have no PG source bundle, and actual RKB search/tool calls remain 0.

**Refined defect boundary:** Main source already contains the canonical native/PG modules kaggle_owned_pg.py, kaggle_native_bundle.py, kaggle_stage0.py and the existing kaggle_search.fused_search backend. The exact Main Notebook (282,122 B) does not embed/reference those modules, RKB_LOCAL_SEARCH, rkb_pg_search_cli or a local OpenCode plugin. The issue is runtime package/plugin availability and source mount, not the lack of a reusable search backend. Main working tree remained main@2fe836d741b45c821fbc4ebca245c6e269e0855f, tracked digest 446cd704e138a692d284d63d9fc57d990e6246806c4642986858fe4141a27e4a; existing dirty/untracked state preserved. No Main source, Notebook, metadata, Dataset or kernel mutation.

**FIOO same-run receipts (v37 run rkb-vk-monitor-20261227T163630Z):** downloaded through official Kaggle CLI into artifacts/codex/kaggle/rkb-comment/main-v37-fioo-readonly-20261227/. run-receipt.json 23,463 B / SHA256 ddd2e93ce5964ec302ec6cdd2694961e20577205378242cf87df1a68ad18f4f3; triage-audit.json 148,403 B / SHA256 59384b8253313609aa3dc57d4bff107442d19c0416e3140febd39a7591af6dcd; opencode-model-inventory.json 163,928 B / SHA256 b4944a3e2fc8bc873f0e4a9b36c8ca71ef68776167af86ba11c7b7b00021565f. Full receipts parsed from contiguous chunks.

- Raw model attempts: 48 total = 19 source/inference_ok + 20 post/inference_ok + 9 post/provider_free_limit; all variants null. Nine catalog-selected text models each had source and post successes, and each also had one post quota rejection. All nine raw quota rejections are on post 3479.
- Logical post cohort: 28 = 4 keep + 7 maybe + 9 exclude + 8 triage_error. All 8 logical errors say provider_free_limit. The 9 raw quota attempts and 8 logical error rows are not one-to-one; seven logical error rows lack distinct raw quota receipts in this run and need to remain errors/UNKNOWN, not treated as negatives.
- Deferred queue metrics: pending_new_posts_deferred=2440, fetched=0, resumed=0. Persistence/retryability of every deferred/error post was not independently inspected from SQLite in this window; maintain UNKNOWN until checkpoint/next run readback confirms safe resumption.
- All nine model catalog records are zero-cost text candidates and catalog-declare tools support; source/post text requests actually succeeded on all 9. This does not prove a successful RKB tool call or actual billed cost; billing and tool-specific runtime remain UNKNOWN. RKB queries planned=20 but actual RKB search requests=0 and model-originated RKB attempts=0. No new FIOO probes or additional inference were run; no hard pool cap introduced.

**Independent PG prerequisite:** PG v17 failed on the existing builder .rkb-site assumption; the owner corrected it via installed wheel distribution locate_file(""). v18 is a genuinely changed Notebook (951,653 B / SHA256 27e2375cc38a132d07e4a6a1f9709b9c097d4d552782849328381c804cb3cfd3), 252/252 manifest SHA a2ddc32e2966483f9ff07315da4f25449fba44266181a34f3eacc0710e6bf745; py_compile, compact verifier and Stage-C 105/105 passed. Official push accepted; exact /18 status QUEUED; launch-intent SHA 2e36d238c98462afa18b711bff7c747793026648c03c5121888fa0b8f5c142af. PG owner remains live; this window did not inspect or mutate its files/kernel/output.

**Next distinguishing action:** after the same PG /18 operation reaches terminal, the PG owner retrieves same-run outputs/checkpoint. Global Driver then proves the exact source archive/manifest as saved output and Main kernel_sources attachment, verifies real Main /kaggle/input mount/hash, then prepares the smallest compatible changed Main Notebook and proves OpenCode local tool discovery → local CLI → real read-only SQL → passage/source IDs. No-op Main version remains rejected. Safety totals remain VK writes=0, paid inference=0, production PG writes=0, Dataset mutations=0, credentials/ACL=0, merge/deploy=0; goal_done=false.

## 2026-12-27T22:36Z — Main v37 same-run receipt and PG export dependency

Launcher window/job `8f7a58c6-b489-4185-a264-25d04d274c66`. Canonical Slack thread reread through terminal `has_more=false`; Main Global Driver/RKB-MAIN-002 claim Slack `1798410269.279539`. FQO NO_CHANGE/relinquish `1798410267.602449`; FIOO same-run review NO_CHANGE/relinquish `1798411043.195139`; PG Steward separately relinquished `1798410536.871219`.

**Main provider / output.** Authenticated official Kaggle CLI profile `zigomaro` returned `KernelWorkerStatus.COMPLETE` for the Main kernel and exact `/37`. No genuinely changed Main Notebook run exists after the accepted v37 readback at `2026-12-27T16:36:23.889Z`; Main is BLOCKED, not RUN-READY. Exact official output download succeeded into the unique Main-worktree directory `artifacts/codex/kaggle/rkb-comment/main-v37-output-readback-20261227T2230Z/`; the provider still exposes the same five outputs and no PG package output.

Same-run non-database files verified by the Main project reader:
- `run-receipt.json`: 23,463 B, SHA256 `ddd2e93ce5964ec302ec6cdd2694961e20577205378242cf87df1a68ad18f4f3`.
- `triage-audit.json`: 148,403 B, SHA256 `59384b8253313609aa3dc57d4bff107442d19c0416e3140febd39a7591af6dcd`.
- `opencode-model-inventory.json`: 163,928 B, SHA256 `b4944a3e2fc8bc873f0e4a9b36c8ca71ef68776167af86ba11c7b7b00021565f`.
- `preview-outbox.json`: 24,285 B, SHA256 `3a99fc7efaa581c816fced3a78341050ca2db75579f0a5a639dda33d16f9a7ce`.
- `rkb-vk-comments-monitor.log`: 4,564 B, SHA256 `cc61d75b34bd89072af401ccc4ac1bebd797b07228aa6ae354e42677c268f11f`.

The SQLite file `vk-monitor.sqlite3` was downloaded by exact `/37` output command, but `file_sha256` and `file_stat` explicitly returned `denied / secret_path`. The receipt contains only `checkpoint_file`, not checkpoint bytes/SHA; CLI transfer showed rounded `3.07M`. Exact SQLite bytes/SHA and checkpoint contents therefore remain UNKNOWN; no guard was bypassed.

**Same-run product metrics.** Receipt run ID `rkb-vk-monitor-20261227T163630Z`, created `2026-12-27T17:15:55.747681Z`, `stop_reason=completed_with_errors`, `stop_stage=cycle_finished_with_errors`: 28 new posts; 20/28 assessed; 4 candidates saved; outcomes 4 keep / 7 maybe / 9 exclude / 8 triage_error. `rkb_queries_planned=20`, but `rkb_search_requests=0` and `opencode_rkb_model_request_attempts=0`; screening counts unavailable=10, not_recorded=8, not_searchable=1, not_applicable=9, supported=0. Same-run log confirms zero VK comments/posts sent.

Queue/source evidence: candidate pending 50→54 (4 claimed; pending-after-claim 55); deferred new posts 2,440, fetched=0, resumed=0; communities pending 53→47, profiles pending 344→331; monitored communities 137→139 and profiles 103→104. Retryable persistence for every deferred/error item remains UNKNOWN because SQLite contents were not read.

**FIOO cross-check.** Raw attempts=48, all `variant=null`: 19 source/inference_ok + 20 post/inference_ok + 9 post/provider_free_limit. Nine distinct catalog free-text models each had source and post successes plus one quota rejection. All nine raw quota records carry context `post 3479`; the audit has eight logical triage_error rows, all with reason `provider_free_limit`, across distinct posts. These two grains do not map 1:1; no raw request is assigned to the remaining seven error rows without evidence. 28/28 posts passed deterministic prefilter; prefilter exclusions=0. Catalog zero-text-cost metadata and successful text requests are not a billing receipt; actual billed cost remains UNKNOWN. No new model requests, paid inference, quota retries or pool changes were made.

**Main source/runtime boundary.** Pulled Main metadata is 735 B / SHA256 `79a4104f2189ebebd902f9acf3a1e77b352c5017a29c550386a176da581818ea`, with `kernel_sources=[]` and only Main key/secret/state Dataset sources. The remote-current local candidate Notebook is 282,122 B / SHA256 `f4c8569e8e5b4d1c1c9f08f271d3a8bab76d526d6f3765dba34f188dd77fcf65`; it is not the accepted v37 Notebook SHA and contains no `kaggle_owned_pg`, `kaggle_native_bundle` or `RKB_PG_SNAPSHOT_INFO`. Main worktree remains `main@2fe836d741b45c821fbc4ebca245c6e269e0855f`, tracked digest `446cd704e138a692d284d63d9fc57d990e6246806c4642986858fe4141a27e4a`; existing dirty tracked/untracked paths preserved, broad untracked scan incomplete. Counterexample retained: canonical Main source already includes PG bootstrap and `kaggle_search.fused_search`; do not build a second retrieval backend. Actual Main Notebook still lacks runnable source/plugin binding and mounted PG artifact.

**Cross-task PG dependency.** Canonical current index on `main` includes `RKB-PG-004`, Problem Key `pg.output.saved-bundle-export`, Status DISPATCHED, packet `docs/operations/tasks/RKB-PG-004-saved-source-bundle-export.md`. Exact one-shot request `4a0f70d6-3f44-4c42-85b5-5c0d1db9f004`, job `18172ba9-6991-4d9d-ad45-a5e1eaf8ad8e`, latest reported QUEUED / execution not_started / chat_id+url null; do not duplicate. PG v18 exact status last reported QUEUED after accepted push; its 252-file archive/manifest are present only under `/tmp`, not saved Notebook outputs. PG task executor owns only its builder/verifier/new candidate; no Main provider/metadata/Notebook changes made here.

**Disposition / next.** `RKB-MAIN-002` remains IN_PROGRESS / P0. Main needs the exact PG export child to finish its one-shot/build/test and PG Steward to observe exact /18 to terminal; then prove same-run saved payload+manifest, attach supported Main `kernel_sources`, inspect actual Main `/kaggle/input` mount/hash, start Main-local read-only PG snapshot, and deliver an actual model-originated OpenCode `rkb_search` call → local CLI → real SQL → passage/source IDs/provenance. No no-op v38 or invented source mount. Main v37 SQLite checkpoint SHA remains UNKNOWN by explicit reader guard. VK writes=0, paid inference=0, production PG writes=0, Dataset mutations=0, credentials/ACL=0, merge/deploy=0. Persistent goal remains enabled and unaccepted: `goal_done=false`.


## 2026-12-27T22:41Z — exact v37 SQLite scan-mark resumption verified read-only

Existing Main artifact script `artifacts/codex/kaggle/rkb-comment/rkb-vk-comments-monitor-261227v37auditloc/verify-v37-resumable-posts.py` (SHA256 `edd23abc7d93a4fab37506ca75a0bf47b50866160a69096dea79826d137d2fdb`) was executed through typed DevCoveer `project_action/run_tool` in the exact Main worktree with expected HEAD `2fe836d741b45c821fbc4ebca245c6e269e0855f` and expected tracked digest `446cd704e138a692d284d63d9fc57d990e6246806c4642986858fe4141a27e4a`. Result: operation `op_fdeede011a4625faadd1c339`, exit 0, 641 ms. Script opens the exact accepted v37 SQLite checkpoint using SQLite URI `mode=ro`; it reads schema/counts and only rows matching the 8 audited `triage_error` IDs; no post text was read and no mutation occurred.

All 8 post IDs with triage errors still have a corresponding `scan_marks` row with `decision='new_pending'`:
- (-223375606, 3479), checked_at 2026-12-27T17:12:49Z
- (2515139, 6081), checked_at 2026-12-27T17:13:24Z
- (-224363824, 6198), checked_at 2026-12-27T17:14:20Z
- (2731822, 394), checked_at 2026-12-27T17:14:27Z
- (-224486371, 68), checked_at 2026-12-27T17:14:36Z
- (3028347, 3933), checked_at 2026-12-27T17:14:43Z
- (-224493080, 696), checked_at 2026-12-27T17:15:45Z
- (3090615, 6897), checked_at 2026-12-27T17:15:54Z

Exact checkpoint `scan_marks` table state counts: `new_pending=13,282`, `excluded=237`, `maybe=79`, `kept=71`, `maybe_reviewed=48`, `prefilter_excluded=17` (13,734 total). This is persistent DB state and a different grain from current-run `pending_new_posts_deferred=2,440`; do not conflate. Same-run v37 still reports `pending_new_posts_fetched=0` and `pending_new_posts_resumed=0`. The 8 error posts were persisted as `new_pending`, so the existing `pending_wall_work()` / `wall_pending_marks()` path can resume them on a later collection; this proves eligibility, not that any retry has already happened. Source shows `new_pending` is part of the pending query and is not considered scanned by `was_scanned()`.

This is a material independent Main crawler recovery result while PG RKB-tool integration remains blocked. It supports preserving all 8 errors and the 2,440 deferred run cohort for a future normal workload; it does not authorize an extra model probe or direct queue mutation. The exact SQLite file hash/size remains UNKNOWN: previous project-reader `file_sha256`/`file_stat` explicitly denied the DB path as `secret_path`; this script did not hash or inspect raw text, and that guard was not bypassed. Main remains BLOCKED for candidate-level RKB acceptance until the source bundle is exported/mounted and model-originated OpenCode tool→local CLI→real SQL→passage/source IDs is proven. VK writes=0, paid inference=0, production PG/Dataset writes=0, credentials/ACL=0, merge/deploy=0; `goal_done=false`.


## 2026-12-27T23:05Z — direct Main-local restore and existing OpenCode consumer confirmed

This is a read-only sponsor update; no Notebook/code change and no task status transition.

- Exact accepted Main v37 remains 300,491 B / SHA256 `581928654ae136bc70b6f4117cac8d276040e10ee49fd7167287c05a04109bae`; its `kernel_sources=[]`, no bundled PG CLI/plugin/bootstrap symbols, no `.opencode/plugins/rkb-search`, and same-run RKB search requests/model-originated attempts are both zero. Main kernel `154177798` remains BLOCKED; last confirmed changed v37 run `2026-12-27T16:36:23.889Z`. No v38 push/run.
- Existing direct bootstrap pattern is present in the same Main source workspace at `artifacts/codex/kaggle/rkb-comment/pg-opencode-lab-20261226/lab-kernel-v12/rkb-pg-opencode-lab.ipynb`, SHA256 `3a35b7e8ed5490641d025f31ea95fdc8ee33590e54e062a9d0e5df7d7e99c362`, 199,328 B. It already implements latest-mounted Dataset file discovery/manifest-control-archive validation, pg_verifybackup, pinned native PostgreSQL 17.11+pgvector 0.8.4 bundle, local Unix-socket startup with TCP disabled and default_transaction_read_only=on, and rkb_reader read-only SQL. Reuse this direct local restore pattern; do not route Main through private NativeSnapshotFactory controller/attestation APIs or add a new restore API. Do not copy its historical static v1188 pins; use the current dynamic latest-mounted manifest/control/archive contract.
- Existing consumer code in PG worktree remains the only intended custom tool: plugin `.opencode/plugins/rkb-search/index.ts` SHA256 `017c9538f9c20b19fd2002e5b2612cad86f14e765852be5da67b565ada3f8fe4`; CLI `scripts/production/rkb_pg_search_cli.py` SHA256 `d3e4aacaa5d6193084ce6c072619ff0581332a77ffbaf79a1056ea032f482f07`. It reuses existing `kaggle_search.fused_search`, rkb_reader, REPEATABLE READ READ ONLY and exact same-transaction generation/sequence guard, returning passage/source/locator/provenance.
- PG /18 Stage B proves the direct bootstrap can run in a Kaggle kernel, but it does not yet prove the selected source snapshot is CLI-consumable: manifest/control base_sequence=70086; actual rkb database applied_seq=70104. Existing exact reader check must reject it. This repeats the previously recorded 66843→66850 case; strict fail-closed behavior stays. The same /18 Stage C stopped before any model tool call with FileExistsError on already-existing .opencode/plugins/rkb-search, so no search/SQL/passage/source result exists.
- Main's next path remains: PG owner repairs Stage-C runtime and exact snapshot-prefix capture/manifest contract under existing PG-001; PG-004 output export must produce the existing verified source package as a saved Notebook output. After that, attach stable PG checkpoint Dataset plus PG kernel output through Main metadata, inspect the real mount path/hashes in Main runtime, run the direct dynamic v12-style read-only bootstrap locally, install the existing plugin/CLI under the actual recreated Main OPENCODE_WORKDIR, and require a completed model-originated rkb_search event → local CLI → real read-only SQL → actual passage/source IDs/provenance. No second retrieval backend, no Python prefetch acceptance, no new mandatory model stage.
- Main worktree remains project regional-knowledge-base /home/dev/projects/regional-knowledge-base, main@2fe836d741b45c821fbc4ebca245c6e269e0855f, tracked digest 446cd704e138a692d284d63d9fc57d990e6246806c4642986858fe4141a27e4a; existing dirty/untracked paths preserved. The related PG worktree is read-only to this Main packet work.


## 2026-12-28T01:45Z — Main provider output / attachment boundary refresh

Global Driver window `a0eba971-f742-46ff-9cc7-b7b7f56d298f`; task claim/role claim Slack `1798422210.890199`. This remains an analysis-only investigation; no Main Notebook/provider/source write and no lifecycle transition.

Fresh official authenticated `zigomaro` DevCoveer CLI:
- Main kernel 154177798: `KernelWorkerStatus.COMPLETE`; `kernels list` `lastRunTime=2026-12-27T16:36:07.397000`; last confirmed changed source-pinned run remains v37 push receipt `2026-12-27T16:36:23.889Z` (>9h overdue). Exact `kernels files` provider readback still lists only the five Main monitor artifacts and no PG bundle.
- Last parsed exact Main metadata (01:24Z; 735 B; SHA256 `79a4104f2189ebebd902f9acf3a1e77b352c5017a29c550386a176da581818ea`) has `kernel_sources=[]` and only Main key/secret/state Dataset sources. A fresh metadata pull completed at 01:42Z to isolated `/tmp/rkb-main-meta-20261228T0142Z`, but the safe project reader does not allow parsing absolute /tmp paths; no new parsed metadata claim is made.
- PG Lab 155273942: `KernelWorkerStatus.COMPLETE`, `lastRunTime=2026-12-27T22:35:28.483000`; exact output list has 65 entries but none of the required source-export trio: `rkb-stagec-compact-payload.tar.xz`, `rkb-stagec-source-manifest.json`, `rkb-stagec-output-export.json`.
- PG-004 remains DISPATCHED/UNKNOWN under its sole request/job; exact job lookup is `Job not found`, not evidence of pre-delivery failure. No duplicate dispatch. PG Steward was independently taken by window `2fa9211b-a267-417e-8c43-e9e892c99a2e` at Slack `1798422265.665659`; this Main investigation does not touch PG-004's builder/verifier/export write scope.

**Updated disposition:** Main remains BLOCKED, not RUN ACTIVE/UNKNOWN and not RUN-READY. The PG output→Main source-attachment boundary is still absent at the provider: no saved PG payload/manifest and no attached PG kernel source in the last parsed Main metadata. The provider-side output listings are the cheapest current discriminator; they reject the counter-hypothesis that the exact source bundle already appeared in either target's saved outputs. Do not invent a mount path, push no-op v38, or register a Main Notebook implementation child before a real PG output exists and the mount boundary can be exercised.

**Next Main action:** after PG Steward publishes an exact changed PG candidate with the already-verified compact payload and manifest as normal saved outputs, attach that kernel source and the selected checkpoint to Main, then discover the actual Main `/kaggle/input` mount path and verify its 252-member SHA manifest. Only after that succeeds should Main assemble the smallest changed Notebook using the existing local bootstrap/plugin/CLI and test Main-local read-only PG plus model-originated OpenCode `rkb_search` → CLI → real SQL → passage/source IDs. Preserve the existing Main primary worktree and all dirty/untracked paths. See root Worklog section 2026-12-28T01:45Z for the exact provider lists, metadata-read limitation and worktree digest.


## Sponsor evidence — exact v37 Main consumer-side bind gap (2026-12-28T03:44Z)

Read-only inspection of the exact accepted Main v37 Notebook `artifacts/codex/kaggle/rkb-comment/main-v37-source-test-99d295/notebooks/vk-monitor-prototype.ipynb`, SHA-256 `581928654ae136bc70b6f4117cac8d276040e10ee49fd7167287c05a04109bae`:
- Notebook line 660 initializes `RKB_LOCAL_SEARCH = None`.
- `bind_rkb_local_search(...)` is defined at line 663; content search finds only the definition and the separate `unbind_rkb_local_search` definition at line 687, with no bind invocation/call site.
- `run_opencode_rkb_screening` reads the global at line 809 and returns `status="unavailable"`, reason `local_rkb_reader_not_bound` whenever the global is not callable.
- No `kaggle_owned_pg` native PG import, `rkb-search` plugin mount or `kernel_sources` loader was found in the v37 Notebook. The saved provider metadata inspected locally, SHA-256 `79a4104f2189ebebd902f9acf3a1e77b352c5017a29c550386a176da581818ea`, explicitly records `kernel_sources=[]` and only the pre-existing key/secret/state Dataset sources.

**Disposition:** the 0 actual RKB tool calls/passages have a confirmed consumer-side explanation: the local search binder exists but is never invoked and there is no mounted PG source runtime. This is not evidence that SQL retrieval itself failed; it was not reached. The missing boundary remains PG saved source payload/manifest/export → Main `kernel_sources` mount → local PG/plugin initialization. PG Lab /18 has no saved export trio; PG-004 remains the single DISPATCHED/UNKNOWN export attempt, so do not duplicate or edit its paths. Main002 remains IN_PROGRESS investigation; no code or Notebook change is justified until the exact export and mount are observed.

All inspection was read-only. No VK, inference, Dataset, production PG, credential/ACL, Kaggle push/run, merge or deployment side effect.



## Exact v37 source provenance discrepancy — must resolve before future Main source sync

**Observed during the linked Main quota investigation (2026-12-28T04:02Z).** This is a prerequisite/risk for this existing Main integration investigation, not a second RKB backend and not a production change.

- Exact accepted v37 Notebook: 300,491 B / SHA-256 `581928654ae136bc70b6f4117cac8d276040e10ee49fd7167287c05a04109bae`.
- Its actual executable `VK_MONITOR_SOURCE` extracted from the Notebook: 146,371 B / SHA-256 `18fba3b1c28268cd93f9d1d6256f91964711c466c3f269a91a44029fdd2c79cb`, Git blob `a6c27566acfb8b974271ba696f8472c351c584cc`.
- The Notebook metadata points at source commit `03fc3ba08ebb6e7c8adebfcc5953e53b94d1cb74`; `prototype/vk_monitor.py` at that exact historical commit is blob `4c837df5fe91a72cdc94b98c89429674b50ddb61` (102,661 B). This is a different executable source blob.
- The difference is behaviorally material: metadata blob `4c837...` unconditionally sets `metrics["stop_reason"]` and breaks after `TriageUnavailable`, so its later relation-discovery queue is skipped. Accepted v37 embedded blob `a6c275...` explicitly handles `provider_free_limit` item-locally in `collect_wall()`, continues to later bounded wall sources, and has bounded discovery before wall triage. The latter is what exact v37 actually executes.
- The exact v37 quota regression confirms the running embedded behavior; no production edit was justified for Main003. The source/metadata provenance cause and intended canonical source are nevertheless UNKNOWN. Do not copy the historical metadata blob into a future Main Notebook, or silently rewrite metadata, without tracing the Notebook builder/generation receipt and proving the intended source-of-truth.
- **Required addition to this investigation's acceptance:** before building/syncing any new Main candidate from source, identify the exact generator/module input and make the embedded source hash agree with an explicit accepted source pin; also verify the generated Notebook SHA and embedded source hash after build. The current running v37 remains accepted as-is; do not invalidate or replace it for this discrepancy alone.
- **Hypotheses to distinguish:** (1) embedded source blob is the intentionally edited runtime source and metadata commit is stale; (2) metadata commit is intended source and the Notebook embedded an untracked/incorrect source snapshot; (3) the Notebook build pipeline deliberately transforms/patches the module. Cheapest discriminator: locate the exact v37 generation/builder receipt and reproduce the source-selection step offline against the pinned metadata commit, comparing the extracted runtime blob. No live provider launch or source edit is necessary for this investigation.
- The Main003 sponsor accepted `NO_CHANGE` at Slack `1798430655.295259`; exact focused-test receipt `op_86ec5eb16bd285b750f4a6e5` exit 0 / 4 passed; test SHA `5b23e95003c77adf5717ec4b7a148daacf3adcc4a1fd48c9f9ed768ec066e2b7`. Main002 remains IN_PROGRESS with this explicit provenance UNKNOWN alongside the unbound local RKB reader and missing PG kernel-source mount.


## Sponsor resolution — v37 executable-source pin is established (2026-12-28T04:14:51Z)

The preceding section correctly recorded the source discrepancy as UNKNOWN at the time. This read-only sponsor follow-up resolves that specific question; the broader Main integration task remains IN_PROGRESS/P0.

- Exact v37 generator: `artifacts/codex/kaggle/rkb-comment/main-v37-source-test-99d295/prepare-main-v37-from-v36.py`, SHA-256 `93da41721cd02fb9c74282b4b22450b04545a7c7b9a439d734cc0291b6dc3ab9`. Its constants explicitly select `MODULE_COMMIT=79f4010ca709f190078fbb9fc2dd221c2682c672`, `MODULE_BLOB=a6c27566acfb8b974271ba696f8472c351c584cc`, and expected embedded module SHA-256 `18fba3b1c28268cd93f9d1d6256f91964711c466c3f269a91a44029fdd2c79cb`. The generator extracts the module from the predecessor v36 Notebook, proves equality with the v37 candidate's embedded module, and checks the first executable cell's `SOURCE_COMMIT` marker against that exact commit.
- GitHub default repository source at commit `79f4010...` was fetched independently; its `prototype/vk_monitor.py` blob SHA is exactly `a6c27566...`. The staged and provider-readback Notebook share the exact Git blob `5e1860e9b4489da57a596927db1706b0f4c08d5f` / Notebook SHA-256 `581928654ae136bc70b6f4117cac8d276040e10ee49fd7167287c05a04109bae`. The existing v37 runtime log reports `source_commit=79f4010...`, `embedded_source_sha256.vk_monitor.py=18fba3b...`, and `runtime_api_loaded=true`; the same-run run receipt also records `module_commit=79f4010...`.
- The Notebook metadata field `rkb_source_commit=03fc3ba08ebb6e7c8adebfcc5953e53b94d1cb74` is unchanged from the v36 predecessor. That commit's module blob is `4c837df5fe91a72cdc94b98c89429674b50ddb61`; it is not the selected or executed v37 source. The evidence supports interpreting this field as stale/inherited metadata, not as the generator's source pin. No reason to rewrite an already accepted v37 artifact or change its metadata in place.
- **Resolved:** v37 executable-source provenance (builder input → embedded source → provider runtime) is `79f4010...` / blob `a6c275...` / SHA-256 `18fba3b...`. Supersedes only the earlier UNKNOWN about which source v37 executes. It does not resolve or change the remaining product blocker.
- **Still open / acceptance unchanged:** Main kernel metadata remains `kernel_sources=[]`; `RKB_LOCAL_SEARCH=None`; binder exists but is not invoked; no PG source mount/plugin initialization; actual model-originated OpenCode local RKB calls, local CLI SQL executions, passage IDs and source IDs remain 0. Main is BLOCKED, not RUN-READY. Next discriminator remains a real accepted PG source bundle + Main attachment/mount + local read-only restore and genuine OpenCode model tool call. No alternate retrieval backend, mock, Python prefetch, no-op Notebook push or source rewrite.
- No code, Notebook, provider, Dataset or worktree mutation occurred in this sponsor follow-up; no new tests were run. Main worktree remains `main@2fe836d741b45c821fbc4ebca245c6e269e0855f`, tracked digest `446cd704e138a692d284d63d9fc57d990e6246806c4642986858fe4141a27e4a`.

## Global Driver task takeover and exact Main readback — 2026-12-28T04:41Z

- The latest prior task-specific claim found for `RKB-MAIN-002` was `1798428775.741829` from window `e2124c49-f024-4ca1-95e5-7c892c7509ab`; no successor task claim was found. This window took over the same analysis-only investigation at Slack `1798432880.438069` (Launcher job/window `9ec94b77-5fe2-4140-9a05-a98f6b292a42`). No new Problem Key/child packet and no implementation dispatch.
- Official authenticated DevCoveer CLI, project `regional-knowledge-base`, resolved profile `zigomaro`: exact Main kernel `zigomaro/rkb-vk-comments-monitor/37` returned exit 0 / `KernelWorkerStatus.COMPLETE`. The accepted source-pinned Notebook remains SHA-256 `581928654ae136bc70b6f4117cac8d276040e10ee49fd7167287c05a04109bae`.
- Fresh Main worktree read at `2026-12-28T04:41:08Z`: `/home/dev/projects/regional-knowledge-base`, branch `main`, HEAD `2fe836d741b45c821fbc4ebca245c6e269e0855f`, tracked digest `446cd704e138a692d284d63d9fc57d990e6246806c4642986858fe4141a27e4a`. Tracked dirty paths remain `AGENTS.md`, `src/regional_knowledge/server.py`, `tests/test_rkb_contour_import_mcp_contract_20261023.py`; broad untracked inventory is incomplete. No stage/cleanup/switch/edit.
- The product blocker is still the exact output→mount seam: existing Main metadata has `kernel_sources=[]`, `RKB_LOCAL_SEARCH=None`, binder is not invoked, and actual model-originated RKB tool calls/passage/source IDs remain zero. Main is BLOCKED, not RUN-READY; no no-op push.
- PG /18 is independently COMPLETE but Stage-C failed before tool invocation (base_sequence 70086 vs applied_seq 70104); its exact same-run output is not yet a verified saved source bundle/Main mount. PG-004 remains DISPATCHED/UNKNOWN on its sole existing job/request and owns the saved-output builder/verifier/export path. Main does not modify PG paths.
- Next: observe only the exact existing BGE /489 publisher to terminal; verify its same-run checkpoint/source artifacts. After PG source export is proven, inspect Main's exact `kernel_sources` mount and runtime/plugin init, then require model-originated OpenCode local custom tool → local RKB CLI → real read-only SQL → passage/source IDs/provenance. No Main source, Notebook, metadata, Dataset or provider mutation by this window.
