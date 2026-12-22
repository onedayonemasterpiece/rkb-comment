"""Read-only VK discovery and comment-effect ledger for rkb-comment.

This module never posts to VK. VibePublish remains the only provider writer.
The SQLite database is intended to run inside the private Kaggle Notebook and
persist as a private Kaggle Dataset checkpoint.
"""
from __future__ import annotations

from datetime import datetime, timedelta, timezone
import hashlib
import json
import math
import sqlite3
from typing import Any, Callable, Mapping, Sequence
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from zoneinfo import ZoneInfo

try:
    from .comment_quality import assess_comment_style
except ImportError:  # Kaggle exec loads this single source file outside a package.
    from comment_quality import assess_comment_style

API_URL = "https://api.vk.com/method/"
API_VERSION = "5.199"
PAGE_SIZE = 100
DAILY_PRODUCTION_CAP = 40
READ_METHODS = {
    "groups.getById", "groups.getMembers", "users.get",
    "users.getFollowers", "friends.get", "wall.get", "wall.getComments",
}
PRIVACY_ERRORS = {7, 15, 18, 30, 203}
