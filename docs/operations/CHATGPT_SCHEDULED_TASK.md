# Scheduled ChatGPT task: read Kaggle outbox and prepare RKB-grounded previews

This is the task's operating prompt. Replace the Kaggle username and kernel slug only after the private Notebook exists and its output is readable from the Kaggle app.

## Connection requirements

The same ChatGPT task/chat must have these connected apps available:

- **Kaggle** — read the private Notebook metadata and download its output file.
- **VibePublish** — read the exact VK post by permalink. Do not publish during Preview.
- **RKB knowledge search** — search the actual regional knowledge base and read source passages/pages, not just titles or search snippets.

A scheduled task can use connected tools/apps available to its chat. Use an existing-chat task so its conversation context preserves the last processed run ID.

## Exact data path

1. Call Kaggle \`get_notebook_info\` for the configured \`userName\` and \`kernelSlug\`.
2. Verify that a completed Notebook version exists. Get that version number from the result.
3. Call Kaggle \`download_notebook_output\` with \`ownerSlug\` (the same value as Kaggle \`userName\`), \`kernelSlug\`, the exact completed \`versionNumber\`, and \`filePath="preview-outbox.json"\`.
4. Parse the returned JSON. Require \`schema_version=1\`, non-empty \`run_id\`, \`request_key\`, and a \`candidates\` array. If the file is absent, malformed, or the Notebook did not complete, report that no new batch is available; do not guess a URL or query another Dataset.
5. Compare \`run_id\` with \`last_processed_run_id\` in this task's existing chat context. If equal, do nothing. If different, process this batch and record the run ID in the task response/context.

The task downloads **only** \`preview-outbox.json\`, never \`vk-monitor.sqlite3\`. There is no custom claim API or separate queue server: the Notebook has already claimed and reserved the batch in the canonical Kaggle SQLite checkpoint before it wrote the output.

## Candidate analysis

For each candidate:

1. Validate the pair \`owner_id + post_id\` against its permalink. Read that exact original publication using VibePublish; never write a comment based on a title, aggregator, snippet or outbox metrics.
2. Extract atomic factual claims from the VK post. Search RKB using the claims, then read the actual passages. Record the exact work/title, author, year, printed page and what the passage does and does not support. Look for independent or conflicting evidence where relevant.
3. Decide whether a comment adds something genuinely useful: a supported fact, chronology clarification, context, alternative source/version, careful correction, or a specific evidence-based question. If not, abstain and say why.
4. Assign a quality score only after reading the original and the RKB passages. Then rank only draft-eligible candidates using quality first, reach second and rotation third. Do not let reach or rotation rescue a weak or unsupported comment.
5. Return the run ID, processed candidate IDs, exact permalinks, concise evidence, proposed comment text and abstentions. In Preview, never call a VibePublish write action.

## Production boundary

The same data-fetch mechanism can later be used by production, but this Preview prompt must not be silently switched into publishing. Production is a separate accepted configuration: fully automatic VibePublish writing, one project-wide effect key per \`owner_id + post_id\`, reconciliation of uncertain outcomes, provider readback, and a single 40/day project-wide maximum. These controls have not passed live acceptance.

## Exact task placeholders

- Kaggle owner username: \`<KAGGLE_USERNAME>\`
- Kaggle Notebook slug: \`rkb-vk-monitor-prototype\`
- Output file: \`preview-outbox.json\`
- Expected file schema: \`schema_version=1\`

The task is not ready to activate until Kaggle authentication and a real private Notebook output download have both been tested from the same connected-app context that the scheduled task will use.
