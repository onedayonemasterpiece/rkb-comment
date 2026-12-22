# VK access audit — 22 December 2026

## Executive finding

There are two distinct gaps:

1. **Reading the third-party community feed:** current VibePublish feed reads require a pre-existing destination alias. Its standard VK destination resolver is designed for a publishable/administered destination, not a read-only public source. The target eto_koenig is absent from the allowed destination list; resolving it is blocked by provider_access_denied.
2. **Writing VK comments:** the current VibePublish implementation does not support VK comments. The VK transport has no wall.createComment allowlisted method, the VK adapter has no comment action, and the service's engage.reply/react branch is enabled only for MAX.

This is not just one missing permission toggle. The comment path needs implementation. The read path needs an explicitly scoped public-wall reader that does not require the target's administrator/publisher rights.

## Scope of audit

- Date: 2026-12-22.
- Project inspected through Codex DevCoveer: vibepublish.
- Physical checkout: /home/dev/projects/vibepublish.
- Branch: chatgpt/vk-community-proposals-20261110.
- HEAD: 334cab13d1d97a72a3c7cd1c3ac19724df70d167.
- Read-only inspection only. No repository files changed, no VK publication/comment performed, no token values or cookies read/exported.

## What was observed in VibePublish

### Destination/read surface

The current VibePublish bootstrap returned:
- read_policy: provider_visible_owner;
- vibepublish_read has query.kind=feed with a destination alias;
- query.kind=item accepts an exact VK wall-post permalink, or a returned internal item reference;
- destination inventory has 17 current aliases; none identifies «Это Кёниг, детка!».

The exact VK bindings present include:
- lovekenig_vk — «Полюбить Калининград»;
- vk_027d33367c33ba2599ee — «Полюбить Калининград Анонсы»;
- vk_08231151e8c26f14cbb8 — «История за поворотом | Калининград»;
- vk_0e9b5188ec0495b61a17 — «Следующая станция Калининград»;
- vk_972b45c6f71c0f2a1fb9 — «Полюбить Калининград Афиша»;
- vk_c46a7e8c0bfa1a6b698c — «Калининградская областная научная библиотека»;
- vk_c47d50fda192f5c7e10e — «Ух ты, Калининград!».

The exact source URL https://vk.com/eto_koenig is a community URL, not an individual wall-post permalink. Passing it to vibepublish_read(query.kind=item) returned:
- code: unsupported_source_url;
- message: “Use an exact Telegram message or VK wall post permalink”.

That error establishes URL-shape mismatch only. It does **not** establish inability to read a public wall post by exact permalink.

### Live destination-resolution attempt

A single read/authorization discovery operation was issued for the exact public community URL:
- operation id: op_156efaeb55544aceadef4e3b4f631238;
- final state: blocked;
- error: provider_access_denied;
- progress: “Checking exact vk destination access and publish permission”.

No target destination was created or bound.

Source inspection explains this result:
- adapters/vk_discovery.py calls VK groups.getById;
- for a VK user account it requires is_admin == 1 and admin_level >= 2;
- it builds rights for publish/edit/reschedule/cancel/delete/forward;
- it refuses the destination unless publish is among those rights.
- social_operations/destination_resolution.py is owner-only and persists the new binding only after these checks.

Thus this resolver cannot register an unrelated public community as a read-only feed source. It is intentionally a publisher/admin destination resolver.

### Browser path

An existing saved browser profile vk-owner-communities was found and opened in a persistent session. Navigating to https://vk.com/eto_koenig redirected to a VK login screen:
- title: “ВКонтакте | Добро пожаловать”;
- UI showed QR sign-in and “Войти другим способом”.

The profile was not authenticated. No credentials were requested, exposed, or entered. This route did not read any community posts.

## VK comment support audit

### Schema vs runtime

The general VibePublish tool schema includes an engage.reply command, but that does not imply VK support.

In social_operations/service.py (current inspected worktree, around lines 812–820), the reply/react branch explicitly checks:
- provider must be max;
- account type must be max_web or fake;
otherwise it raises DomainError engagement_provider_not_enabled.

The worker's completion checks likewise require plan.provider == max for reply/react semantics.

### VK adapter/transport

The current adapters/vk_transport.py allowlist includes methods such as:
- groups.getById;
- wall.getById;
- wall.get;
- wall.search;
- wall.post;
- wall.edit;
- wall.delete;
- wall.repost;
- media/story methods.

It does **not** include wall.createComment.

A focused search for createComment in the relevant VK adapter/transport and operation implementation returned no matches. The VK adapter's supported post actions are publish/forward/edit/reschedule/cancel/delete; no comment action exists.

External VK API schema material identifies wall.createComment as the method for adding a comment to a user or community wall. Its existence in the provider API does not mean this VibePublish implementation currently supports it. See https://github.com/VKCOM/vk-api-schema/blob/master/methods/wall/wall.createComment.json and https://github.com/VKCOM/vk-php-sdk.

## Permission distinction

Do not conflate these separate things:

- ability to read a public community wall;
- ability to read a specific public post;
- administrator status on that community;
- VK OAuth token's wall access/scope;
- ability to publish a post to a community;
- ability to create a comment on a post;
- VibePublish's own principal/binding rights for a specific operation.

This audit did not inspect the secret contents or verified scope metadata of the current VK token. Therefore it does **not** establish that the current token lacks wall; nor does it establish that it has it. The live provider_access_denied arose from a resolver whose code explicitly requires target-admin and publish rights.

The VK transport's finite policy map requires a method to be allowlisted and bound to an appropriate token role. A mere UI grant cannot implement an absent API action.

## Minimum technical changes needed

### Read-only feed acquisition

Introduce or use a distinct owner-authorized **read-only public VK source** path:
- resolve and verify the exact public community ID/handle from VK, never guess it;
- use a VK user token with the actual required wall-reading access, verified by a safe provider read;
- support bounded, paginated wall.get/public-wall reads without requiring target admin status or wall.post;
- keep this source outside the existing publish destination binding if that binding semantically grants write capabilities;
- return exact post permalink, native identity, date, and full text with an auditable read receipt;
- preserve rate limits, privacy checks, and untrusted-source treatment.

An exact wall-post permalink can be tested independently with the existing read(kind:item) route once a real permalink is available.

### VK comment action

A safe comment feature requires a real VK-specific implementation:
- add wall.createComment to the finite transport allowlist with a narrowly scoped role and required-parameter contract;
- add a VK adapter action that targets an exact, freshly resolved wall post;
- validate the VK token type and actual wall/comment permission on that exact target;
- expose a user-facing, explicit, idempotent comment command;
- persist the original operation/request key and use provider-supported idempotency where available;
- read the created comment back (or verify its exact returned native identity) before reporting success;
- fail closed on revoked access, closed comments, unavailable permissions, or uncertain provider outcomes.

Do not reuse the existing VK publication path as a substitute for commenting. Do not retry an uncertain create-comment operation under a new key.

## Exact conclusions

| Question | Finding |
|---|---|
| Did we read the sequential VK feed? | No. |
| Did we verify 30–50 post permalinks/texts? | No. |
| Is the community present as a VibePublish destination? | No. |
| Why did destinations.resolve fail? | It requires target-admin and publish; exact error provider_access_denied. |
| Did read(kind:item) accept the community root URL? | No; it requires an exact post permalink. |
| Did we test an exact post permalink read? | No exact permalink was available. |
| Was the saved VK browser profile authenticated? | No; it displayed the login screen. |
| Does current VibePublish implement VK comments? | No: no wall.createComment in whitelist/adapter; service reply only MAX. |
| Did we publish or comment? | No. |
| Do we know the current VK token lacks wall scope? | No; scope metadata was not inspected. |

## Next step

Work on the rkb-comment project should begin with a small read-only access capability and an exact feed receipt, not with speculative filters. Once actual posts have been acquired and the corpus is in this repo, assess the smallest viable VK comment implementation separately. No permission should be broadened to publish/edit merely to make read-only research work.


## Follow-up requirement: read and retain replies to project comments — 22.12.2026

UR-021 in the RKB-comment project additionally requires retaining the original post, the exact comment sent by the project, and any replies to that comment as a linked conversation. The current audit establishes the comment-create and exact single-comment readback work prepared in VibePublish PR #248; it does **not** establish that the full reply thread can be enumerated or incrementally read.

Do not infer reply-thread support from `wall.createComment` or `wall.getComment`. A separate exact-post/comment-thread read test is still required: confirm the provider method and VibePublish read surface can return replies to a specific comment, preserve native reply IDs and parent links, and retrieve later additions. No automatic RKB-based reply generation or publishing is part of the current stage.


## Correction after owner clarification: Kaggle reads VK directly

Владелец уточнил, что VK должен читать сам Kaggle Notebook изнутри своего runtime. Поэтому схема «ChatGPT/VibePublish читает wall, Kaggle только собирает индекс» не является текущей целевой схемой первого пилота.

Текущая реализация `notebooks/vk-monitor-prototype.ipynb`:
- получает VK service session из encrypted split-dataset payload;
- может получить и личную VK session как ограниченный fallback, если первый токен явно отсутствует/недействителен;
- разрешает `eto_koenig` через VK API и вызывает `wall.get` внутри Kaggle;
- помещает полный доступный текст и permalink оригинального поста в preview-outbox;
- не вызывает VibePublish для чтения исходной стены и не пишет в VK.

Ни один token value/cookie не должен попадать в Git, вывод ноутбука, JSON receipt или ChatGPT. Ошибки приватности/прав сообщества не обходятся перебором сессий.

Это исправление описывает реализацию и не меняет исторические наблюдения audit: на момент раннего read-only аудита VibePublish destination resolver не мог читать не принадлежащий ему паблик. Текущий Kaggle path ещё требует реального authenticated run.

VK API schema documents `wall.getComments` with `comment_id` and `thread_items_count` (maximum 10), but the authenticated Kaggle thread-read response and pagination have not yet been verified. See provider schema: https://github.com/VKCOM/vk-api-schema/blob/master/methods/wall/wall.getComments.json.
