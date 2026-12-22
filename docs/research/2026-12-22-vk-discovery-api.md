# VK public discovery API — method map and privacy boundary

**Checked:** 22 December 2026  
**Use:** design reference for the read-only prototype. This is not a live permission test for the configured VK token.

## Methods in the prototype allowlist

| Task | VK method | Prototype use |
|---|---|---|
| Resolve a seeded community | `groups.getById` | Verify community ID and available audience count |
| Read a public community member list | `groups.getMembers` | Cursor-based discovery from a community |
| Resolve a personal profile | `users.get` | Read profile display name and public counters |
| Read a profile's available followers | `users.getFollowers` | Cursor-based discovery from an open profile |
| Read a profile's available friends | `friends.get` | Cursor-based discovery from an open profile |
| Read a public wall | `wall.get` | Incremental posts from either a community or personal profile |

The implementation is deliberately read-only. Its method allowlist contains exactly the six methods above; it exposes no `wall.createComment`, `wall.post`, edit, delete, or repost operation. All comments — including controlled debugging comments — must go through VibePublish, never from Kaggle.

## Service-token support and live boundary

The current VKCOM API schema set pinned by the method reference is API v5.199. Its method definitions list service-token authorization for the selected read methods used by this prototype: groups.getById, groups.getMembers, users.get, users.getFollowers, friends.get and wall.get. This establishes that a service-token read path is supported by the API schema; it does **not** prove the configured project's token is valid, has access to a particular resource, avoids rate limits, or returns private lists. The configured token must be verified only in a bounded one-off read-only run, without exposing its value.

## Service-token support and live boundary

The checked VKCOM schema is API version 5.199. Its current method definitions list `service` in `access_token_type` for all six read methods used by this prototype: `groups.getById`, `groups.getMembers`, `users.get`, `users.getFollowers`, `friends.get` and `wall.get`. In particular, `groups.getMembers`, `users.getFollowers`, `friends.get` and `wall.get` all support the service-token read path in the schema. `groups.getMembers` allows up to 1,000 records per request; `wall.get` allows up to 100. The prototype deliberately starts with 100-item pages for all discovery methods to keep the first pilot conservative.

This schema evidence proves that the service-token method family is supported; it does **not** prove the configured project's token is valid, has access to a given profile/list/wall, bypasses no privacy restriction, or avoids provider throttling. Verify the actual configured token only in a bounded one-off read-only run. Never print or store its value.

## Privacy and access constraints

- Only provider-visible lists and walls are eligible for discovery.
- Access-denied/private errors transition that root/relation or source to a blocked state; the crawler does not retry around the refusal, switch accounts, or use browser login to bypass it.
- A discovery cursor is scoped to `(root_owner_id, relation)`. Seen profile IDs are globally deduplicated, while `discovery_hits` preserves every root/relation path that found the same user.
- VK pagination is offset-based. A list can change while pages are being read; the prototype saves cursor and seen IDs but does not claim a mathematically complete snapshot of a mutable list. A live pilot must measure duplicates, missed IDs and provider throttling before increasing page budgets.
- A user/profile is not automatically included just because it was discovered. Only a small sample of public wall posts is acquired; an include/exclude decision is recorded separately.

## Official references

- [VKCOM VK API schema](https://github.com/VKCOM/vk-api-schema) — schema repository identifies the supported schema set and API version 5.199.
- [VK Developer: groups.getMembers](https://dev.vk.com/method/groups.getMembers)
- [VK Developer: users.getFollowers](https://dev.vk.com/method/users.getFollowers)
- [VK Developer: friends.get](https://dev.vk.com/method/friends.get)
- [VK Developer: wall.get](https://dev.vk.com/method/wall.get)
- [VKCOM TypeScript API method definitions](https://github.com/VKCOM/api-schema-typescript/tree/master/src/methods) — secondary code-level reference for typed request parameters.

These references establish that the methods exist in the VK API surface; they do not prove that the current service token has every required scope, or that a particular profile exposes its lists. Exact token behavior and live pagination remain part of the one-off read-only acceptance.
