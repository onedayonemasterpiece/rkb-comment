# RKB Comments — legacy context pointer

The shared, continuously updated working memory is [RKB_COMMENTS_HANDOFF.md](RKB_COMMENTS_HANDOFF.md). The append-only record of discoveries, decisions and learnings is [RKB_COMMENTS_WORKLOG.md](RKB_COMMENTS_WORKLOG.md).

Every Task Launcher window must read the handoff and latest worklog entries at startup, then append new findings during the work. Do not maintain a separate copy of the current context in this legacy file.