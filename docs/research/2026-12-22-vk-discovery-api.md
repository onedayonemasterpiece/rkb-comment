# VK public discovery API — method map and privacy boundary

**Checked:** 23 December 2026  
**Use:** design reference for the read-only prototype. This is not a live permission test for every group/profile in the configured roster.

## Methods used by the current prototype

| Task | VK method | Prototype use |
|---|---|---|
| Resolve a seeded community | `groups.getById` | Verify community ID and available audience count |
| Resolve a personal profile | `users.get` | Read profile display name and public counters |
| Read a bounded public community member page | `groups.getMembers` | Discover up to 25 IDs per page; at most 4 discovery pages in one run |
| Read followers of an open profile | `users.getFollowers` | Cursor-based discovery from a public profile |
| Read friends of an open profile | `friends.get` | Cursor-based discovery from a public profile |
| Read public subscriptions | `users.getSubscriptions` | Discover public profiles and communities followed by a profile |
| Read a public wall | `wall.get` | Incremental posts from either a community or personal profile |
| Read an existing comment thread | `wall.getComments` | Read-only reply-thread adapter; live completeness still unaccepted |
| Resolve source screen name | `utils.resolveScreenName` | Distinguish public group/profile and return signed owner ID |

The implementation is read-only. The allowlist exposes no `wall.createComment`, `wall.post`, edit, delete, repost or other write method. All comment publication — including controlled debugging — belongs to VibePublish, never Kaggle.

## Bounded discovery policy

Discovery is incremental and intentionally does not traverse a full member/follower list in one run:

- up to **4 discovery pages** per Kaggle run;
- `groups.getMembers` is requested with `count=25`, so at most 100 community-member IDs are read per run across those pages;
- personal roots rotate through `users.getFollowers`, `friends.get` and `users.getSubscriptions`;
- relation queues are interleaved, so a large community-members queue cannot starve the personal-profile relations;
- up to **4 newly discovered sources** are sampled per run, with up to 5 recent public wall posts per sample; only the source-level decision (`include`, `review`, `exclude`) is made;
- the separate wall-monitoring pass handles at most 20 already-included sources and one new wall post per source;
- the combined OpenCode triage limit is 24 calls per run: up to 20 post decisions plus up to 4 source decisions.

A discovered profile/group ID is deduplicated globally, but `discovery_hits` retains all root/relation paths. Cursors are scoped to `(root_owner_id, relation)`. A source enters the permanent monitored roster only after the separate source sample decision is `include`; `review` is not auto-included.

The group path uses the bounded ordinary member list rather than `filter=managers`. The latter can depend on administrator-level access to the particular community and is not a safe general assumption for a multi-community user session. Access-denied/private errors are recorded as blocked; there is no widening to another list, token fallback or retry to bypass the denial.

## VK pacing and stop behavior

- Maximum 60 VK read requests per run.
- Random delay 2.0–4.5 seconds between requests.
- Stop the run on VK flood/rate-limit responses (including 6, 9 or HTTP 429); do not switch token or retry around the limit.
- At OpenCode provider quota/timeouts, retain completed decisions and return a partial run. The post whose inference did not complete must not receive a scan mark.
- The roster and cursors persist in the existing SQLite. No second database, queue or service is added for discovery.

## Credential and privacy boundary

Every monitor run uses only `VK_USER_TOKEN_RKB_COMMENTS` from the protected RKB environment, passed to Kaggle through the encrypted private input. This is a fixed product boundary; no generic `VK_USER_TOKEN`, `VK_SERVICE_TOKEN`, other project token or session fallback is allowed. Token values must not appear in source, notebook outputs, receipts, logs or Git.

Only provider-visible public lists and walls are eligible. Access-denied/private responses transition the relevant root/relation or source to blocked; the crawler does not retry around refusal, switch accounts or use a browser login to bypass it.

The crawler does not assert a mathematically complete snapshot of mutable offset-paginated lists. It persists cursors and seen IDs to avoid repeated traversal, but live completeness/coverage is measured over successive bounded runs.

## Official method references

- [VK Developer — groups.getMembers](https://dev.vk.com/method/groups.getMembers)
- [VK Developer — users.getFollowers](https://dev.vk.com/method/users.getFollowers)
- [VK Developer — friends.get](https://dev.vk.com/method/friends.get)
- [VK Developer — users.getSubscriptions](https://dev.vk.com/method/users.getSubscriptions)
- [VK Developer — wall.get](https://dev.vk.com/method/wall.get)
- [VKCOM API schema TypeScript definitions](https://github.com/VKCOM/api-schema-typescript/tree/master/src/methods)

These references describe method parameters/response shapes; they do not prove that the configured user session can read each particular profile's list or every community's member page. Actual access must be verified through bounded read-only runs.
