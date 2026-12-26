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
import random
import re
import sqlite3
import time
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
    "users.getFollowers", "friends.get", "users.getSubscriptions", "utils.resolveScreenName",
    "wall.get", "wall.getById", "wall.getComments",
}
PRIVACY_ERRORS = {7, 15, 18, 30, 203}
RATE_LIMIT_ERRORS = {6, 9, 429}


_HISTORY_CONTEXT_RE = re.compile(
    r"\b(?:истор\w*|век\w*|год\w*|архив\w*|музе\w*|памятник\w*|мемориал\w*|"
    r"крепост\w*|замок\w*|кирх\w*|собор\w*|старин\w*|старый|старое|бывш\w*|"
    r"дореволюц\w*|довоенн\w*|послевоенн\w*|прусс\w*|кёнигсберг\w*|конигсберг\w*|"
    r"восточн\w+\s+прусс\w*|калининград\w*|самби\w*|замланд\w*|краевед\w*|"
    r"раскопк\w*|археолог\w*|биограф\w*|летопис\w*|воспоминан\w*|фотограф\w*|"
    r"переселен\w*|первопоселен\w*|освоен\w*|репатриац\w*|"
    r"стар\w*\s+(?:план\w*|карт\w*))\b",
    re.IGNORECASE,
)
_REGION_CONTEXT_RE = re.compile(
    r"\b(?:калининград\w*|кёнигсберг\w*|конигсберг\w*|восточн\w+\s+прусс\w*|"
    r"прусс\w*|самби\w*|замланд\w*|куршск\w*|балтийск\w*|пиллау|фишхаузен|"
    r"тильзит|советск\w*|инстербург|черняховск\w*|гумбиннен|гвардейск\w*|"
    r"тапиау|гросс-егерсдорф|мемель|клайпед\w*)\b",
    re.IGNORECASE,
)
_COMMERCIAL_RE = re.compile(
    r"\b(?:купить|продам|прода[её]м|заказать|доставка|скидк\w*|прайс|"
    r"стоимость|цена|руб(?:лей|ля)?|аренд\w*|запись на услуг\w*)\b|[₽€$]",
    re.IGNORECASE,
)
_COMMERCIAL_CTA_RE = re.compile(
    r"\b(?:пишите|звоните|заказывайте|переходите|оплачивайте|"
    r"успейте|оформляйте|в наличии|записывайтесь)\b",
    re.IGNORECASE,
)


def _attachment_text(post: Mapping[str, Any]) -> str:
    """Return only text supplied by VK attachment metadata; never infer pixels/audio."""
    parts = []
    attachments = post.get("attachments")
    if not isinstance(attachments, list):
        return ""
    for attachment in attachments:
        if not isinstance(attachment, Mapping):
            continue
        kind = attachment.get("type")
        item = attachment.get(kind) if isinstance(kind, str) else None
        if not isinstance(item, Mapping):
            continue
        for key in ("description", "text", "title", "artist"):
            value = item.get(key)
            if isinstance(value, str) and value.strip():
                parts.append(value.strip()[:1600])
    return "\n".join(parts)[:5000]


def _copy_history_context(post: Mapping[str, Any], *, max_items: int = 3, max_chars: int = 12000) -> list[dict[str, Any]]:
    """Expose bounded textual context from VK reposts without fetching media bytes."""
    raw_history = post.get("copy_history")
    if not isinstance(raw_history, list):
        return []
    remaining = max_chars
    result = []
    for copied in raw_history[:max_items]:
        if not isinstance(copied, Mapping) or remaining <= 0:
            continue
        copied_text = str(copied.get("text") or "").strip()[:min(6000, remaining)]
        remaining -= len(copied_text)
        attachment_text = _attachment_text(copied)[:min(1600, remaining)]
        remaining -= len(attachment_text)
        if not copied_text and not attachment_text:
            continue
        owner_id = copied.get("owner_id") if type(copied.get("owner_id")) is int else None
        copied_id = copied.get("id") if type(copied.get("id")) is int else None
        result.append({
            "owner_id": owner_id,
            "post_id": copied_id,
            "permalink": (
                f"https://vk.com/wall{owner_id}_{copied_id}"
                if owner_id is not None and copied_id is not None else None
            ),
            "published_at": copied.get("date") if type(copied.get("date")) is int else None,
            "text": copied_text,
            "attachment_text": attachment_text,
            "attachments": _attachment_references(copied.get("attachments")),
        })
    return result


def _candidate_text_with_reposts(post: Mapping[str, Any]) -> str:
    """Preserve both the wrapper caption and the referenced original repost text."""
    main_text = str(post.get("text") or "").strip()
    parts = [main_text] if main_text else []
    for copied in _copy_history_context(post):
        copied_text = str(copied.get("text") or "").strip()
        if not copied_text:
            continue
        reference = copied.get("permalink") or "исходный пост"
        parts.append(f"[Текст репоста из {reference}]\n{copied_text}")
    return "\n\n".join(parts)[:20000]


def deterministic_post_prefilter(
    post: Mapping[str, Any], *, source_context: str = ""
) -> dict[str, Any]:
    """Conservative recall-first triage; only records with no visible content are dropped.

    Source metadata is a weak locality prior, not evidence that the post itself is
    historical. Attachment descriptions are text signals; image/video contents are
    never inferred from IDs, titles, or attachment counts.
    """
    text = str(post.get("text") or "").strip()
    attachment_text = _attachment_text(post)
    copy_history = _copy_history_context(post)
    copy_history_text = "\n".join(
        "\n".join(part for part in (
            str(copied.get("text") or ""),
            str(copied.get("attachment_text") or ""),
        ) if part)
        for copied in copy_history
    )
    attachments = post.get("attachments")
    has_attachments = (
        (isinstance(attachments, list) and bool(attachments))
        or any(copied.get("attachments") for copied in copy_history)
    )
    visible_text = "\n".join(part for part in (text, attachment_text, copy_history_text) if part)
    if not visible_text:
        return {
            "send_to_opencode": False,
            "bucket": "media_only_without_textual_anchor" if has_attachments else "no_visible_content",
            "signals": ["media_only_without_textual_anchor"] if has_attachments else ["no_text_or_attachments"],
            "priority": 0,
            "media_unverified": bool(has_attachments),
        }

    content = visible_text.casefold().replace("ё", "е")
    context = str(source_context or "").casefold().replace("ё", "е")
    history_signal = bool(_HISTORY_CONTEXT_RE.search(content))
    region_signal = bool(_REGION_CONTEXT_RE.search(content))
    source_region_hint = bool(_REGION_CONTEXT_RE.search(context))
    contextual_source_hint = bool(re.search(
        r"\b(?:местн\w*|local|гид\w*|экскурсовод\w*|краевед\w*)\b", context,
        re.IGNORECASE,
    ))
    signals = []
    if history_signal:
        signals.append("history_or_memory_marker")
    if region_signal:
        signals.append("regional_marker")
    elif source_region_hint or contextual_source_hint:
        signals.append("source_context_locality_hint")
    if re.search(r"\b(?:18|19|20)\d{2}\b|\b(?:XVIII|XIX|XX|XXI)\s+век", content, re.IGNORECASE):
        signals.append("date_or_century")
    if attachment_text:
        signals.append("textual_attachment_description")
    if copy_history:
        signals.append("repost_context")
    if copy_history_text:
        signals.append("reposted_textual_context")
    has_attachment_text = bool(
        attachment_text or any(c.get("attachment_text") for c in copy_history)
    )
    if has_attachments and not has_attachment_text:
        signals.append("media_content_unverified")

    commercial_signal = bool(_COMMERCIAL_RE.search(text) and _COMMERCIAL_CTA_RE.search(text))
    if commercial_signal:
        signals.append("commercial_promotion_marker")

    greeting_only = bool(
        re.fullmatch(
            r"[\W_]*(?:доброе утро|добрый день|добрый вечер|привет|всем привет)"
            r"(?:\s*,?\s*#?[\wёа-я-]+)?[\W_]*",
            text.casefold().replace("ё", "е"),
            re.IGNORECASE,
        )
    )
    if greeting_only:
        signals.append("generic_greeting_low_information")

    # This score only prioritizes review; it is not a probability and never hard-rejects
    # a post for lacking literal city/history keywords.
    priority = 0
    priority += 3 if history_signal else 0
    priority += 2 if region_signal else 0
    priority += 1 if source_region_hint or contextual_source_hint else 0
    priority += 1 if "date_or_century" in signals else 0
    priority += 1 if attachment_text else 0
    priority -= 2 if greeting_only else 0
    priority -= 1 if commercial_signal and not history_signal else 0
    return {
        "send_to_opencode": True,
        "bucket": (
            "history_or_region_signal" if history_signal or region_signal
            else "commercial_review" if commercial_signal
            else "contextual_review" if source_region_hint or contextual_source_hint or attachment_text
            else "low_information_review"
        ),
        "signals": signals,
        "priority": priority,
        "media_unverified": bool(has_attachments and not has_attachment_text),
    }


def parse_opencode_json_events(stdout: str) -> dict[str, Any]:
    """Extract the final JSON object from OpenCode's newline-delimited JSON output."""
    if not isinstance(stdout, str) or not stdout.strip():
        raise ValueError("OpenCode returned empty output")

    def parse_object(raw: str) -> dict[str, Any] | None:
        candidate = raw.strip()
        fence = chr(96) * 3
        candidate = candidate.removeprefix(fence + "json").removeprefix(fence).removesuffix(fence).strip()
        try:
            value = json.loads(candidate)
        except (TypeError, ValueError):
            start, end = candidate.find("{"), candidate.rfind("}")
            if start < 0 or end <= start:
                return None
            try:
                value = json.loads(candidate[start:end + 1])
            except (TypeError, ValueError):
                return None
        return dict(value) if isinstance(value, Mapping) else None

    direct = parse_object(stdout)
    if direct is not None:
        if "post_id" in direct:
            return direct
        direct_part = direct.get("part")
        if isinstance(direct_part, Mapping) and isinstance(direct_part.get("text"), str):
            parsed_part = parse_object(direct_part["text"])
            if parsed_part is not None:
                return parsed_part

    text_parts = []
    for line in stdout.splitlines():
        try:
            event = json.loads(line)
        except (TypeError, ValueError):
            continue
        if not isinstance(event, Mapping):
            continue
        part = event.get("part")
        if isinstance(part, Mapping) and isinstance(part.get("text"), str):
            text_parts.append(part["text"])
        elif event.get("type") == "text" and isinstance(event.get("text"), str):
            text_parts.append(event["text"])
    for part in reversed(text_parts):
        parsed = parse_object(part)
        if parsed is not None:
            return parsed
    raise ValueError("OpenCode output did not contain a JSON object")


def validate_opencode_triage(
    result: Mapping[str, Any], *, expected_post_id: int
) -> dict[str, Any]:
    """Validate a model classification; malformed output must not advance the wall cursor."""
    try:
        post_id = int(result.get("post_id"))
    except (TypeError, ValueError):
        raise ValueError("OpenCode triage post_id is missing or invalid") from None
    if post_id != expected_post_id:
        raise ValueError("OpenCode triage returned a different post_id")
    decision = result.get("decision")
    history = result.get("history_relevance")
    region = result.get("regional_relevance")
    if decision not in {"keep", "maybe", "exclude"}:
        raise ValueError("OpenCode triage decision is invalid")
    if history not in {"strong", "plausible", "none", "uncertain"}:
        raise ValueError("OpenCode history_relevance is invalid")
    if region not in {"explicit", "implicit", "comparison", "outside", "uncertain"}:
        raise ValueError("OpenCode regional_relevance is invalid")
    historical_anchor = result.get("historical_anchor")
    commentability = result.get("commentability")
    if historical_anchor not in {"strong", "plausible", "none", "uncertain"}:
        raise ValueError("OpenCode historical_anchor is invalid")
    if commentability not in {"high", "medium", "low"}:
        raise ValueError("OpenCode commentability is invalid")
    social_fit = result.get("social_fit")
    if social_fit not in {"appropriate", "sensitive", "intrusive", "uncertain"}:
        raise ValueError("OpenCode social_fit is invalid")
    social_fit_reason = result.get("social_fit_reason")
    if not isinstance(social_fit_reason, str) or not social_fit_reason.strip():
        raise ValueError("OpenCode social_fit_reason is required")
    media_unverified = result.get("media_unverified")
    if type(media_unverified) is not bool:
        raise ValueError("OpenCode media_unverified must be boolean")
    score = result.get("score")
    if type(score) is not int or not 0 <= score <= 100:
        raise ValueError("OpenCode triage score must be an integer from 0 to 100")
    reason = result.get("reason")
    if not isinstance(reason, str) or not reason.strip():
        raise ValueError("OpenCode triage reason is required")
    signals = result.get("signals", [])
    if not isinstance(signals, list) or any(not isinstance(x, str) for x in signals):
        raise ValueError("OpenCode triage signals must be a string array")
    visual_review = result.get("visual_review", "none")
    if visual_review not in {"none", "identify_site", "read_inscription", "inspect_document", "architectural_detail"}:
        raise ValueError("OpenCode visual_review is invalid")
    visual_reason = result.get("visual_reason", "")
    if not isinstance(visual_reason, str):
        raise ValueError("OpenCode visual_reason must be a string")
    visual_observation = result.get("visual_observation", "")
    if not isinstance(visual_observation, str):
        raise ValueError("OpenCode visual_observation must be a string")
    visual_anchor = result.get("visual_anchor", "")
    if not isinstance(visual_anchor, str):
        raise ValueError("OpenCode visual_anchor must be a string")
    visual_anchor_confidence = result.get("visual_anchor_confidence", "none")
    if visual_anchor_confidence not in {"none", "low", "medium", "high"}:
        raise ValueError("OpenCode visual_anchor_confidence is invalid")
    return {
        "post_id": post_id,
        "decision": decision,
        "history_relevance": history,
        "regional_relevance": region,
        "historical_anchor": historical_anchor,
        "commentability": commentability,
        "social_fit": social_fit,
        "social_fit_reason": social_fit_reason.strip()[:300],
        "media_unverified": media_unverified,
        "score": score,
        "reason": reason.strip()[:500],
        "signals": [x[:100] for x in signals[:8]],
        "visual_review": visual_review,
        "visual_reason": visual_reason.strip()[:300],
        "visual_observation": visual_observation.strip()[:1000],
        "visual_anchor": visual_anchor.strip()[:300],
        "visual_anchor_confidence": visual_anchor_confidence,
    }


def should_request_visual_review(post: Mapping[str, Any], triage: Mapping[str, Any]) -> bool:
    """Vision is optional and only useful after text already establishes local history context."""
    if triage.get("social_fit") == "intrusive":
        return False
    if triage.get("visual_review") == "none":
        return False
    if triage.get("visual_review") not in {
        "identify_site", "read_inscription", "inspect_document", "architectural_detail",
    }:
        return False
    if triage.get("decision") not in {"keep", "maybe"}:
        return False
    if triage.get("media_unverified") is not True:
        return False
    if triage.get("history_relevance") not in {"strong", "plausible"}:
        return False
    if triage.get("historical_anchor") not in {"strong", "plausible"}:
        return False
    if triage.get("commentability") not in {"high", "medium"}:
        return False
    if triage.get("regional_relevance") not in {"explicit", "implicit", "comparison"}:
        return False
    text = _candidate_text_with_reposts(post)
    if len(re.sub(r"\s+", " ", text).strip()) < 80:
        return False
    attachments = post.get("attachments")
    photos = []
    if isinstance(attachments, list):
        photos.extend(attachments)
    for copied in post.get("copy_history") if isinstance(post.get("copy_history"), list) else []:
        if isinstance(copied, Mapping) and isinstance(copied.get("attachments"), list):
            photos.extend(copied["attachments"])
    for attachment in photos:
        if not isinstance(attachment, Mapping) or attachment.get("type") != "photo":
            continue
        photo = attachment.get("photo")
        if not isinstance(photo, Mapping):
            continue
        if any(
            isinstance(size, Mapping) and isinstance(size.get("url"), str) and size["url"].startswith("https://")
            for size in photo.get("sizes", [])
        ):
            return True
    return False


def accept_visual_triage_refinement(
    initial: Mapping[str, Any], refined: Mapping[str, Any]
) -> dict[str, Any]:
    """Accept image-based changes only when a specific, high-confidence visual anchor exists."""
    anchor = refined.get("visual_anchor")
    observation = refined.get("visual_observation")
    if (
        refined.get("visual_anchor_confidence") != "high"
        or not isinstance(anchor, str) or not anchor.strip()
        or not isinstance(observation, str) or len(observation.strip()) < 20
        or refined.get("media_unverified") is not False
        or refined.get("decision") not in {"keep", "maybe"}
    ):
        return dict(initial)
    if refined.get("decision") == "keep" and not high_confidence_comment_candidate(refined):
        return dict(initial)
    return dict(refined)


def high_confidence_comment_candidate(triage: Mapping[str, Any]) -> bool:
    """Enforce the complete UR-025 intersection; RKB evidence never relaxes it."""
    if triage.get("social_fit") == "intrusive":
        return False
    screening = triage.get("rkb_screening")
    if isinstance(screening, Mapping):
        status = screening.get("status")
        if status in {"not_searchable", "partial", "not_found_in_checked_queries"}:
            return False
        if status == "supported" and not (
            screening.get("basis") == "supported"
            and screening.get("anchor_strength") == "strong"
            and screening.get("commentability") == "high"
            and isinstance(screening.get("supporting_passage_ids"), list)
            and bool(screening.get("supporting_passage_ids"))
        ):
            return False
        # A reader outage is not proof that RKB lacks a source. Keep the
        # original strict text gate and let scheduled ChatGPT search RKB itself.
        if status not in {"supported", "unavailable", "not_checked", "not_applicable"}:
            return False
    return (
        triage.get("decision") == "keep"
        and triage.get("history_relevance") == "strong"
        and triage.get("historical_anchor") == "strong"
        and triage.get("regional_relevance") in {"explicit", "implicit", "comparison"}
        and triage.get("commentability") == "high"
        and triage.get("media_unverified") is False
    )


def now_utc() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def owner_kind(owner_id: int) -> str:
    if type(owner_id) is not int or owner_id == 0:
        raise ValueError("VK owner_id must be a non-zero integer")
    return "community" if owner_id < 0 else "profile"


def summarize_opencode_model_usage(rows: Sequence[Mapping[str, Any]]) -> dict[str, Any]:
    """Group physical OpenCode attempts by model, requested variant, dispatch task and status."""
    grouped: dict[tuple[str, str | None, str, str], int] = {}
    for row in rows:
        model_id = str(row.get("model_id") or "unknown")
        raw_variant = row.get("variant")
        variant = str(raw_variant) if isinstance(raw_variant, str) and raw_variant else None
        raw_task_type = row.get("task_type")
        task_type = (
            raw_task_type
            if isinstance(raw_task_type, str) and raw_task_type
            else "unknown"
        )
        status = str(row.get("status") or "unknown")
        key = (model_id, variant, task_type, status)
        grouped[key] = grouped.get(key, 0) + 1

    groups = [
        {
            "model_id": model_id,
            "variant": variant,
            "task_type": task_type,
            "status": status,
            "attempts": attempts,
        }
        for (model_id, variant, task_type, status), attempts in sorted(
            grouped.items(),
            key=lambda item: (item[0][0], item[0][1] or "", item[0][2], item[0][3])
        )
    ]
    return {"total_attempts": sum(grouped.values()), "groups": groups}


def candidate_id(owner_id: int, post_id: int) -> str:
    owner_kind(owner_id)
    if type(post_id) is not int or post_id <= 0:
        raise ValueError("post_id must be a positive integer")
    return f"vk:{owner_id}:{post_id}"


def _count(item: Any, key: str = "count") -> int:
    value = item.get(key) if isinstance(item, Mapping) else None
    return value if type(value) is int and value >= 0 else 0


class VKAPIError(RuntimeError):
    def __init__(self, method: str, code: int | None = None, message: str = ""):
        self.method, self.code, self.message = method, code, (message or "")[:240]
        detail = f", detail={self.message}" if self.message else ""
        super().__init__(f"VK {method} failed (code={code}{detail})")


class VKRequestBudgetExceeded(RuntimeError):
    """The configured per-run read budget was reached; do not start more VK requests."""


class TriageUnavailable(RuntimeError):
    """OpenCode cannot safely assess this item; callers decide whether the run can continue."""

    def __init__(self, reason: str, *, context: str = "", retry_after_ms: int | None = None):
        self.reason = str(reason)[:120]
        self.context = str(context)[:160]
        self.retry_after_ms = retry_after_ms if type(retry_after_ms) is int and retry_after_ms > 0 else None
        super().__init__(f"OpenCode unavailable ({self.reason}) for {self.context or 'current item'}")


class VKReader:
    """Finite read-only VK API client with a narrowly scoped session fallback."""

    def __init__(
        self,
        token: str,
        *,
        fallback_tokens: Sequence[str] = (),
        transport: Callable | None = None,
        timeout: int = 15,
        request_delay_range: tuple[float, float] = (0.0, 0.0),
        sleep_fn: Callable[[float], None] | None = None,
        uniform_fn: Callable[[float, float], float] | None = None,
        max_requests: int = 100,
    ):
        tokens = []
        for value in (token, *fallback_tokens):
            if isinstance(value, str) and value.strip() and value.strip() not in tokens:
                tokens.append(value.strip())
        if not tokens:
            raise ValueError("At least one VK read session is required")
        if not 1 <= timeout <= 60:
            raise ValueError("timeout must be 1..60 seconds")
        if (
            not isinstance(request_delay_range, tuple)
            or len(request_delay_range) != 2
            or not all(isinstance(value, (int, float)) for value in request_delay_range)
            or request_delay_range[0] < 0
            or request_delay_range[1] < request_delay_range[0]
            or request_delay_range[1] > 30
        ):
            raise ValueError("request_delay_range must be a non-negative (min,max) pair up to 30 seconds")
        if type(max_requests) is not int or not 1 <= max_requests <= 500:
            raise ValueError("max_requests must be 1..500")
        self.max_requests = max_requests
        self._tokens = tuple(tokens)
        self._transport, self.timeout = transport, timeout
        self.request_delay_range = (float(request_delay_range[0]), float(request_delay_range[1]))
        self._sleep = sleep_fn or time.sleep
        self._uniform = uniform_fn or random.uniform
        self.active_token_index = 0
        self.request_count = 0
        self.rate_limited = False

    @staticmethod
    def _may_use_next_session(error: VKAPIError) -> bool:
        message = error.message.casefold()
        token_is_explicitly_missing_or_invalid = (
            "token" in message
            and any(word in message for word in ("required", "missing", "invalid", "expired", "not provided"))
        )
        return error.code in {5, 15} and token_is_explicitly_missing_or_invalid

    def call(self, method: str, params: Mapping[str, Any]) -> Any:
        if method not in READ_METHODS:
            raise ValueError("method is not in the VK read-only allowlist")
        if self.rate_limited:
            raise VKAPIError(method, 9, "reader stopped after VK flood/rate-limit response; no retry attempted")
        if self.request_count >= self.max_requests:
            raise VKRequestBudgetExceeded(
                f"VK read budget exhausted ({self.max_requests} requests); stop this run without retry"
            )
        delay_min, delay_max = self.request_delay_range
        if delay_max > 0:
            self._sleep(self._uniform(delay_min, delay_max))
        for token_index, token in enumerate(self._tokens):
            self.active_token_index = token_index
            self.request_count += 1
            if self._transport:
                body = self._transport(method, dict(params))
            else:
                form = dict(params, access_token=token, v=API_VERSION)
                request = Request(API_URL + method, data=urlencode(form, doseq=True).encode(),
                                  headers={"Content-Type": "application/x-www-form-urlencoded"})
                try:
                    with urlopen(request, timeout=self.timeout) as response:
                        body = json.loads(response.read().decode("utf-8"))
                except Exception as exc:
                    status = getattr(exc, "code", None)
                    reason = getattr(exc, "reason", None)
                    if status == 429:
                        self.rate_limited = True
                    detail = f"transport={type(exc).__name__}"
                    if reason is not None:
                        detail += f"; reason={str(reason)[:160]}"
                    raise VKAPIError(
                        method, status if type(status) is int else None, detail
                    ) from None
            if not isinstance(body, Mapping):
                raise VKAPIError(method, message=f"unexpected JSON body type={type(body).__name__}")
            error = body.get("error")
            if isinstance(error, Mapping):
                code = error.get("error_code")
                failure = VKAPIError(
                    method,
                    code if type(code) is int else None,
                    str(error.get("error_msg") or "VK error object did not include error_msg"),
                )
                if failure.code in RATE_LIMIT_ERRORS:
                    self.rate_limited = True
                    raise failure
                if token_index + 1 < len(self._tokens) and self._may_use_next_session(failure):
                    continue
                raise failure
            if "response" not in body:
                keys = ",".join(sorted(str(key) for key in body.keys())[:12])
                raise VKAPIError(method, message=f"response field missing; top-level keys={keys or 'none'}")
            return body["response"]
        raise VKAPIError(method)


    def resolve_source(self, screen_name: str) -> dict[str, Any]:
        """Resolve either a VK community or a public profile screen name."""
        if not isinstance(screen_name, str) or not screen_name.strip():
            raise ValueError("screen_name must be a non-empty VK handle")
        data = self.call("utils.resolveScreenName", {"screen_name": screen_name.strip().lstrip("@")})
        if not isinstance(data, Mapping):
            raise VKAPIError("utils.resolveScreenName", message=f"unexpected response type={type(data).__name__}")
        source_type = data.get("type")
        object_id = data.get("object_id")
        if source_type not in {"group", "user"} or type(object_id) is not int or object_id <= 0:
            raise VKAPIError(
                "utils.resolveScreenName",
                message=f"unsupported source resolution type={source_type!r}",
            )
        owner_id = -object_id if source_type == "group" else object_id
        return {"screen_name": screen_name.strip().lstrip("@"), "type": source_type,
                "object_id": object_id, "owner_id": owner_id}

    def community(self, screen_name: str | int) -> dict[str, Any]:
        """Return one group from both legacy list and current groups/profiles response shapes."""
        data = self.call("groups.getById", {"group_ids": str(screen_name), "fields": "members_count,screen_name"})
        if isinstance(data, list):
            groups = data
        elif isinstance(data, Mapping):
            groups = data.get("groups")
            if not isinstance(groups, list) or not groups:
                profiles = data.get("profiles")
                if isinstance(profiles, list) and profiles:
                    raise VKAPIError("groups.getById", message="VK resolved a profile where a community was required")
                raise VKAPIError(
                    "groups.getById",
                    message=f"unexpected response shape; keys={','.join(sorted(str(k) for k in data.keys())[:12])}",
                )
        else:
            raise VKAPIError("groups.getById", message=f"unexpected response type={type(data).__name__}")
        if not groups or not isinstance(groups[0], Mapping):
            raise VKAPIError("groups.getById", message="groups array is empty or malformed")
        return dict(groups[0])

    def profile(self, user_id: int) -> dict[str, Any]:
        if type(user_id) is not int or user_id <= 0:
            raise ValueError("user_id must be a positive integer")
        data = self.call("users.get", {"user_ids": user_id, "fields": "screen_name,counters"})
        if isinstance(data, list):
            profiles = data
        elif isinstance(data, Mapping):
            profiles = data.get("profiles")
        else:
            profiles = None
        if not isinstance(profiles, list) or not profiles or not isinstance(profiles[0], Mapping):
            raise VKAPIError("users.get", message=f"unexpected response shape={type(data).__name__}")
        return dict(profiles[0])

    def wall(
        self, owner_id: int, *, offset: int = 0, count: int = PAGE_SIZE, filter: str = "owner"
    ) -> dict[str, Any]:
        owner_kind(owner_id)
        if type(offset) is not int or offset < 0 or type(count) is not int or not 1 <= count <= PAGE_SIZE:
            raise ValueError("invalid wall page")
        if filter not in {"owner", "others", "all"}:
            raise ValueError("invalid wall filter")
        data = self.call("wall.get", {
            "owner_id": owner_id, "offset": offset, "count": count, "filter": filter
        })
        if not isinstance(data, Mapping) or not isinstance(data.get("items"), list):
            raise VKAPIError("wall.get")
        return {"count": _count(data), "items": data["items"]}

    def wall_posts_by_ids(self, owner_id: int, post_ids: Sequence[int]) -> list[dict[str, Any]]:
        """Fetch pending posts by stable IDs without relying on a shifting wall offset."""
        owner_kind(owner_id)
        ids = list(dict.fromkeys(post_ids))
        if not ids:
            return []
        if len(ids) > PAGE_SIZE or any(type(post_id) is not int or post_id <= 0 for post_id in ids):
            raise ValueError("post_ids must contain 1..100 positive integers")
        data = self.call("wall.getById", {"posts": ",".join(f"{owner_id}_{post_id}" for post_id in ids)})
        if not isinstance(data, list) or any(not isinstance(item, Mapping) for item in data):
            raise VKAPIError("wall.getById", message="unexpected posts response shape")
        posts, seen = [], set()
        for item in data:
            post_id = item.get("id")
            if (type(item.get("owner_id")) is not int or item.get("owner_id") != owner_id
                or type(post_id) is not int or post_id not in ids or post_id in seen):
                raise VKAPIError("wall.getById", message="response contains an unexpected post identity")
            posts.append(dict(item)); seen.add(post_id)
        return posts

    def comment_replies(
        self, owner_id: int, post_id: int, comment_id: int, *, offset: int = 0, count: int = 100
    ) -> dict[str, Any]:
        owner_kind(owner_id)
        if any(type(value) is not int or value <= 0 for value in (post_id, comment_id)):
            raise ValueError("post_id and comment_id must be positive integers")
        if type(offset) is not int or offset < 0 or type(count) is not int or not 1 <= count <= 100:
            raise ValueError("invalid comment thread page")
        data = self.call("wall.getComments", {
            "owner_id": owner_id, "post_id": post_id, "comment_id": comment_id,
            "offset": offset, "count": count, "sort": "asc", "preview_length": 0,
            "thread_items_count": 10,
        })
        if not isinstance(data, Mapping) or not isinstance(data.get("items"), list):
            raise VKAPIError("wall.getComments")
        return {
            "count": _count(data),
            "current_level_count": _count(data, "current_level_count"),
            "items": data["items"],
        }

    def discovery_page(self, root_owner_id: int, relation: str, *, offset: int, count: int) -> dict[str, Any]:
        if type(offset) is not int or offset < 0 or type(count) is not int or not 1 <= count <= PAGE_SIZE:
            raise ValueError("invalid discovery page")
        if relation == "members" and root_owner_id < 0:
            data = self.call("groups.getMembers", {
                "group_id": abs(root_owner_id), "offset": offset, "count": count,
            })
            method = "groups.getMembers"
        elif relation == "followers" and root_owner_id > 0:
            data = self.call("users.getFollowers", {
                "user_id": root_owner_id, "offset": offset, "count": count,
            })
            method = "users.getFollowers"
        elif relation == "friends" and root_owner_id > 0:
            data = self.call("friends.get", {"user_id": root_owner_id, "offset": offset, "count": count})
            method = "friends.get"
        elif relation == "subscriptions" and root_owner_id > 0:
            data = self.call("users.getSubscriptions", {
                "user_id": root_owner_id, "extended": 1, "offset": offset, "count": count,
            })
            method = "users.getSubscriptions"
        else:
            raise ValueError("relationship does not match root source type")
        if isinstance(data, list):
            items, total = data, len(data)
        elif isinstance(data, Mapping) and isinstance(data.get("items"), list):
            items, total = data["items"], _count(data)
        else:
            raise VKAPIError(method)
        if relation == "subscriptions":
            normalized = []
            for item in items:
                if not isinstance(item, Mapping) or type(item.get("id")) is not int or item["id"] <= 0:
                    continue
                item_type = str(item.get("type") or "").casefold()
                if item_type in {"profile", "user"}:
                    owner_id = item["id"]
                elif item_type in {"page", "group", "community"}:
                    owner_id = -item["id"]
                else:
                    continue
                normalized.append({"owner_id": owner_id, "title": str(item.get("name") or item.get("screen_name") or "")})
            items = normalized
        return {"items": items, "count": total}


def _attachment_references(items: Any) -> list[dict[str, Any]]:
    """Keep public attachment identifiers/URLs, never media bytes or access keys."""
    if not isinstance(items, list):
        return []
    references = []
    for attachment in items:
        if not isinstance(attachment, Mapping):
            continue
        kind = attachment.get("type")
        if not isinstance(kind, str) or not isinstance(attachment.get(kind), Mapping):
            continue
        item = attachment[kind]
        reference: dict[str, Any] = {"type": kind}
        for key in ("owner_id", "id", "url", "title", "description", "artist", "duration", "date", "ext"):
            value = item.get(key)
            if isinstance(value, (str, int, float)) and not isinstance(value, bool):
                reference[key] = value
        if kind == "link" and isinstance(item.get("url"), str):
            reference["url"] = item["url"]
        if len(reference) > 1:
            references.append(reference)
    return references


class Portfolio:
    """SQLite portfolio used inside Kaggle; the private Dataset is its durable store."""

    def __init__(self, path: str = ":memory:"):
        self.db = sqlite3.connect(path, timeout=10)
        self.db.row_factory = sqlite3.Row
        self.db.execute("PRAGMA busy_timeout=10000")
        self.db.executescript("""
        CREATE TABLE IF NOT EXISTS sources(
          owner_id INTEGER PRIMARY KEY, kind TEXT NOT NULL, title TEXT NOT NULL DEFAULT '',
          audience INTEGER NOT NULL DEFAULT 0, state TEXT NOT NULL DEFAULT 'included',
          watermark INTEGER NOT NULL DEFAULT 0, last_checked TEXT, last_contact TEXT,
          source_kind TEXT NOT NULL DEFAULT '', base_region TEXT NOT NULL DEFAULT '',
          source_origin TEXT NOT NULL DEFAULT 'manual'
        );
        CREATE TABLE IF NOT EXISTS wall_cursors(
          owner_id INTEGER PRIMARY KEY, anchor INTEGER NOT NULL, offset INTEGER NOT NULL,
          max_seen INTEGER NOT NULL, active INTEGER NOT NULL, updated_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS discovery(
          root_id INTEGER NOT NULL, relation TEXT NOT NULL, offset INTEGER NOT NULL DEFAULT 0,
          total INTEGER, complete INTEGER NOT NULL DEFAULT 0, blocked INTEGER NOT NULL DEFAULT 0,
          error_code INTEGER, updated_at TEXT, PRIMARY KEY(root_id,relation)
        );
        CREATE TABLE IF NOT EXISTS seen_profiles(
          user_id INTEGER PRIMARY KEY, root_id INTEGER NOT NULL, relation TEXT NOT NULL,
          state TEXT NOT NULL DEFAULT 'new', sample_json TEXT, seen_at TEXT NOT NULL,
          reviewed_at TEXT, reason TEXT NOT NULL DEFAULT ''
        );
        CREATE TABLE IF NOT EXISTS discovery_hits(
          user_id INTEGER NOT NULL, root_id INTEGER NOT NULL, relation TEXT NOT NULL,
          first_seen TEXT NOT NULL, PRIMARY KEY(user_id,root_id,relation)
        );
        CREATE TABLE IF NOT EXISTS scan_marks(
          owner_id INTEGER NOT NULL, post_id INTEGER NOT NULL, published_at INTEGER NOT NULL,
          decision TEXT NOT NULL, checked_at TEXT NOT NULL,
          PRIMARY KEY(owner_id,post_id)
        );
        CREATE TABLE IF NOT EXISTS posts(
          owner_id INTEGER NOT NULL, post_id INTEGER NOT NULL, kind TEXT NOT NULL,
          published_at INTEGER NOT NULL, text TEXT NOT NULL, views INTEGER NOT NULL DEFAULT 0,
          likes INTEGER NOT NULL DEFAULT 0, comments INTEGER NOT NULL DEFAULT 0,
          reposts INTEGER NOT NULL DEFAULT 0, permalink TEXT NOT NULL, observed_at TEXT NOT NULL,
          from_id INTEGER, attachments_json TEXT NOT NULL DEFAULT '[]',
          triage_json TEXT NOT NULL DEFAULT '{}',
          PRIMARY KEY(owner_id,post_id)
        );
        CREATE TABLE IF NOT EXISTS effects(
          owner_id INTEGER NOT NULL, post_id INTEGER NOT NULL, candidate_id TEXT NOT NULL,
          request_key TEXT NOT NULL UNIQUE, stage TEXT NOT NULL,
          mode TEXT NOT NULL CHECK(mode IN ('preview','debug','production')),
          draft_sha TEXT NOT NULL, provider_comment_id INTEGER, published_at TEXT,
          created_at TEXT NOT NULL, updated_at TEXT NOT NULL,
          PRIMARY KEY(owner_id,post_id)
        );
        CREATE TABLE IF NOT EXISTS runs(
          run_id TEXT PRIMARY KEY, mode TEXT NOT NULL, started_at TEXT NOT NULL,
          finished_at TEXT, status TEXT NOT NULL, metrics_json TEXT NOT NULL DEFAULT '{}'
        );
        CREATE TABLE IF NOT EXISTS state_meta(
          key TEXT PRIMARY KEY, value TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS candidate_queue(
          candidate_id TEXT PRIMARY KEY, owner_id INTEGER NOT NULL, post_id INTEGER NOT NULL,
          status TEXT NOT NULL CHECK(status IN ('pending','claimed','reviewed','abstained')),
          claim_request_key TEXT, lease_until TEXT, created_at TEXT NOT NULL, updated_at TEXT NOT NULL,
          UNIQUE(owner_id,post_id)
        );
        CREATE TABLE IF NOT EXISTS candidate_claims(
          request_key TEXT PRIMARY KEY, candidates_json TEXT NOT NULL,
          created_at TEXT NOT NULL, lease_until TEXT NOT NULL,
          status TEXT NOT NULL CHECK(status IN ('active','completed','expired'))
        );
        CREATE TABLE IF NOT EXISTS candidate_reviews(
          candidate_id TEXT PRIMARY KEY, request_key TEXT NOT NULL,
          decision TEXT NOT NULL CHECK(decision IN ('draft','abstain')),
          result_json TEXT NOT NULL, reviewed_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS comment_threads(
          owner_id INTEGER NOT NULL, post_id INTEGER NOT NULL,
          provider_comment_id INTEGER NOT NULL, comment_text TEXT NOT NULL,
          published_at TEXT NOT NULL, source_post_json TEXT NOT NULL,
          rkb_evidence_json TEXT NOT NULL DEFAULT '[]', checked_at TEXT,
          PRIMARY KEY(owner_id,post_id), UNIQUE(owner_id,provider_comment_id)
        );
        CREATE TABLE IF NOT EXISTS comment_replies(
          owner_id INTEGER NOT NULL, post_id INTEGER NOT NULL, reply_id INTEGER NOT NULL,
          provider_comment_id INTEGER NOT NULL, parent_comment_id INTEGER NOT NULL,
          author_id INTEGER, published_at INTEGER NOT NULL, text TEXT NOT NULL,
          attachments_json TEXT NOT NULL DEFAULT '[]', observed_at TEXT NOT NULL,
          PRIMARY KEY(owner_id,post_id,reply_id)
        );
        CREATE INDEX IF NOT EXISTS idx_posts_recent ON posts(published_at DESC);
        CREATE INDEX IF NOT EXISTS idx_seen_state ON seen_profiles(state,seen_at);
        CREATE INDEX IF NOT EXISTS idx_effect_stage ON effects(stage,updated_at);
        CREATE INDEX IF NOT EXISTS idx_candidates_status ON candidate_queue(status,created_at);
        CREATE INDEX IF NOT EXISTS idx_comment_replies_time ON comment_replies(owner_id,post_id,published_at);
        """)
        source_columns = {row["name"] for row in self.db.execute("PRAGMA table_info(sources)").fetchall()}
        for name, declaration in (
            ("source_kind", "TEXT NOT NULL DEFAULT ''"),
            ("base_region", "TEXT NOT NULL DEFAULT ''"),
            ("source_origin", "TEXT NOT NULL DEFAULT 'manual'"),
        ):
            if name not in source_columns:
                self.db.execute(f"ALTER TABLE sources ADD COLUMN {name} {declaration}")
        post_columns = {row["name"] for row in self.db.execute("PRAGMA table_info(posts)").fetchall()}
        if "from_id" not in post_columns:
            self.db.execute("ALTER TABLE posts ADD COLUMN from_id INTEGER")
        if "attachments_json" not in post_columns:
            self.db.execute("ALTER TABLE posts ADD COLUMN attachments_json TEXT NOT NULL DEFAULT '[]'")
        if "triage_json" not in post_columns:
            self.db.execute("ALTER TABLE posts ADD COLUMN triage_json TEXT NOT NULL DEFAULT '{}'")
        self.db.execute("PRAGMA user_version=4")

    def close(self):
        self.db.close()

    def get_meta(self, key: str) -> str | None:
        row = self.db.execute("SELECT value FROM state_meta WHERE key=?", (key,)).fetchone()
        return row[0] if row else None

    def set_meta(self, key: str, value: str):
        if not isinstance(key, str) or not key or not isinstance(value, str):
            raise ValueError("metadata key/value must be non-empty strings")
        with self.db:
            self.db.execute(
                "INSERT INTO state_meta(key,value) VALUES(?,?) ON CONFLICT(key) DO UPDATE SET value=excluded.value",
                (key, value),
            )

    def add_community_seed(self, info: Mapping[str, Any]):
        ident = info.get("id")
        if type(ident) is not int or ident <= 0:
            raise ValueError("resolved group ID required")
        self.add_source(-ident, str(info.get("name") or ""), _count(info, "members_count"))

    def add_source(
        self, owner_id: int, title: str = "", audience: int = 0, *,
        source_kind: str = "", base_region: str = "", source_origin: str = "manual",
    ):
        kind = owner_kind(owner_id)
        if type(audience) is not int or audience < 0:
            audience = 0
        with self.db:
            self.db.execute("""
              INSERT INTO sources(owner_id,kind,title,audience,state,source_kind,base_region,source_origin)
              VALUES(?,?,?,?,'included',?,?,?)
              ON CONFLICT(owner_id) DO UPDATE SET title=excluded.title,
                audience=MAX(sources.audience,excluded.audience),
                state=CASE WHEN sources.state='blocked' AND excluded.source_origin='guide_registry'
                           THEN 'blocked' ELSE 'included' END,
                source_kind=CASE WHEN excluded.source_kind<>'' THEN excluded.source_kind ELSE sources.source_kind END,
                base_region=CASE WHEN excluded.base_region<>'' THEN excluded.base_region ELSE sources.base_region END,
                source_origin=CASE WHEN excluded.source_origin<>'' THEN excluded.source_origin ELSE sources.source_origin END
            """, (owner_id, kind, title, audience, source_kind, base_region, source_origin))

    def sources(self, limit: int = 20) -> list[dict[str, Any]]:
        rows = self.db.execute("""
          SELECT * FROM sources WHERE state='included'
          ORDER BY COALESCE(last_checked,''),ABS(owner_id)
        """).fetchall()
        # Alternate communities and personal profiles so signed owner IDs do not
        # starve the positive-ID profile half of the same guide registry.
        buckets = {"community": [], "profile": []}
        for row in rows:
            buckets[row["kind"]].append(dict(row))
        selected = []
        index = 0
        while len(selected) < limit and (index < len(buckets["community"]) or index < len(buckets["profile"])):
            for kind in ("community", "profile"):
                if index < len(buckets[kind]) and len(selected) < limit:
                    selected.append(buckets[kind][index])
            index += 1
        return selected

    def was_scanned(self, owner_id: int, post_id: int) -> bool:
        return self.db.execute(
            "SELECT 1 FROM scan_marks WHERE owner_id=? AND post_id=? AND decision NOT IN ('visual_pending','maybe')",
            (owner_id, post_id),
        ).fetchone() is not None

    def mark_scanned(self, owner_id: int, post_id: int, published_at: int, decision: str):
        if decision not in {"kept", "maybe", "maybe_reviewed", "excluded", "prefilter_excluded", "source_only", "visual_pending", "new_pending"}:
            raise ValueError("invalid scan decision")
        with self.db:
            self.db.execute("""
              INSERT INTO scan_marks(owner_id,post_id,published_at,decision,checked_at)
              VALUES(?,?,?,?,?) ON CONFLICT(owner_id,post_id) DO UPDATE SET
                decision=excluded.decision,checked_at=excluded.checked_at
            """, (owner_id, post_id, published_at, decision, now_utc()))

    def pending_wall_work(self, owner_id: int, *, limit: int = PAGE_SIZE) -> list[dict[str, Any]]:
        if type(limit) is not int or not 1 <= limit <= PAGE_SIZE:
            raise ValueError("pending wall work limit must be 1..100")
        rows = self.db.execute(
            "SELECT owner_id,post_id,published_at,decision,checked_at FROM scan_marks "
            "WHERE owner_id=? AND decision IN ('maybe','visual_pending','new_pending') "
            "ORDER BY checked_at,post_id LIMIT ?",
            (owner_id, limit),
        ).fetchall()
        return [dict(row) for row in rows]

    def wall_pending_marks(self, owner_id: int, post_ids: Sequence[int]) -> list[dict[str, Any]]:
        ids = list(dict.fromkeys(post_ids))
        if not ids: return []
        if any(type(post_id) is not int or post_id <= 0 for post_id in ids):
            raise ValueError("post_ids must contain positive integers")
        placeholders = ",".join("?" for _ in ids)
        rows = self.db.execute(
            "SELECT owner_id,post_id,published_at,decision,checked_at FROM scan_marks "
            f"WHERE owner_id=? AND post_id IN ({placeholders}) "
            "AND decision IN ('maybe','visual_pending','new_pending') ORDER BY checked_at,post_id",
            (owner_id, *ids),
        ).fetchall()
        return [dict(row) for row in rows]

    def touch_wall_work(self, owner_id: int, post_ids: Sequence[int]) -> int:
        ids = list(dict.fromkeys(post_ids))
        if not ids: return 0
        if any(type(post_id) is not int or post_id <= 0 for post_id in ids):
            raise ValueError("post_ids must contain positive integers")
        placeholders = ",".join("?" for _ in ids)
        with self.db:
            cursor = self.db.execute(
                f"UPDATE scan_marks SET checked_at=? WHERE owner_id=? AND post_id IN ({placeholders}) "
                "AND decision IN ('maybe','visual_pending','new_pending')",
                (now_utc(), owner_id, *ids),
            )
        return int(cursor.rowcount)

    def discovery_state(self, root_id: int, relation: str) -> dict[str, Any]:
        row = self.db.execute("SELECT * FROM discovery WHERE root_id=? AND relation=?", (root_id, relation)).fetchone()
        return dict(row) if row else {"offset": 0, "complete": 0, "blocked": 0, "updated_at": None}

    def save_discovery_page(self, root_id: int, relation: str, *, offset: int,
                            total: int, user_ids: Sequence[int], scanned: int):
        state = self.discovery_state(root_id, relation)
        if offset != state["offset"]:
            raise ValueError("discovery cursor conflict")
        ids = list(dict.fromkeys(i for i in user_ids if type(i) is int and i != 0))
        if type(scanned) is not int or scanned < len(ids) or not 0 <= scanned <= PAGE_SIZE:
            raise ValueError("invalid scanned page length")
        now = now_utc()
        fresh = []
        with self.db:
            for user_id in ids:
                self.db.execute(
                    "INSERT OR IGNORE INTO discovery_hits(user_id,root_id,relation,first_seen) VALUES(?,?,?,?)",
                    (user_id, root_id, relation, now),
                )
                if self.db.execute(
                    "SELECT 1 FROM sources WHERE owner_id=? AND state='included'", (user_id,)
                ).fetchone():
                    continue
                cur = self.db.execute("INSERT OR IGNORE INTO seen_profiles(user_id,root_id,relation,seen_at) VALUES(?,?,?,?)",
                                      (user_id, root_id, relation, now))
                if cur.rowcount:
                    fresh.append(user_id)
            next_offset = offset + scanned
            complete = int(scanned == 0 or next_offset >= total)
            self.db.execute("""
              INSERT INTO discovery(root_id,relation,offset,total,complete,blocked,updated_at)
              VALUES(?,?,?,?,?,0,?) ON CONFLICT(root_id,relation) DO UPDATE SET
                offset=excluded.offset,total=excluded.total,complete=excluded.complete,
                blocked=0,error_code=NULL,updated_at=excluded.updated_at
            """, (root_id, relation, next_offset, total, complete, now))
        return fresh

    def block_discovery(self, root_id: int, relation: str, code: int | None):
        with self.db:
            self.db.execute("""
              INSERT INTO discovery(root_id,relation,blocked,error_code,updated_at)
              VALUES(?,?,1,?,?) ON CONFLICT(root_id,relation) DO UPDATE SET
                blocked=1,error_code=excluded.error_code,updated_at=excluded.updated_at
            """, (root_id, relation, code, now_utc()))

    def pending_profiles(self, limit: int = 20) -> list[dict[str, Any]]:
        if type(limit) is not int or not 0 <= limit <= 100:
            raise ValueError("profile sample limit must be 0..100")
        if limit == 0:
            return []
        relations = ["members", "followers", "friends", "subscriptions"]
        last_relation = self.get_meta("profile_sample_last_relation") or "subscriptions"
        start = relations.index(last_relation) + 1 if last_relation in relations else 0
        order = relations[start:] + relations[:start]
        queues = {}
        for relation in order:
            rows = self.db.execute("""
              SELECT * FROM seen_profiles WHERE state IN ('new','review') AND relation=?
              ORDER BY COALESCE(reviewed_at,seen_at),seen_at,user_id LIMIT ?
            """, (relation, limit)).fetchall()
            queues[relation] = [dict(row) for row in rows]
        unknown = self.db.execute("""
          SELECT * FROM seen_profiles
          WHERE state IN ('new','review') AND relation NOT IN ('members','followers','friends','subscriptions')
          ORDER BY COALESCE(reviewed_at,seen_at),seen_at,user_id LIMIT ?
        """, (limit,)).fetchall()
        if unknown:
            queues["__other__"] = [dict(row) for row in unknown]
            order.append("__other__")
        selected = []
        position = 0
        while len(selected) < limit and any(position < len(queues[r]) for r in order):
            for relation in order:
                if position < len(queues[relation]) and len(selected) < limit:
                    selected.append(queues[relation][position])
            position += 1
        return selected

    def save_profile_sample(self, user_id: int, sample: Mapping[str, Any]):
        raw = json.dumps(dict(sample), ensure_ascii=False, sort_keys=True)
        if len(raw.encode()) > 32768:
            raise ValueError("profile sample too large")
        with self.db:
            cur = self.db.execute("UPDATE seen_profiles SET sample_json=? WHERE user_id=? AND state IN ('new','review')", (raw, user_id))
            if cur.rowcount != 1:
                raise ValueError("profile is not awaiting a sample")

    def profile_review_queue(self, limit: int = 20) -> list[dict[str, Any]]:
        rows = self.db.execute("SELECT * FROM seen_profiles WHERE state IN ('new','review') AND sample_json IS NOT NULL ORDER BY COALESCE(reviewed_at,seen_at),seen_at,user_id LIMIT ?", (limit,)).fetchall()
        result = []
        for row in rows:
            item = dict(row); item["sample"] = json.loads(item.pop("sample_json")); result.append(item)
        return result

    def assess_profile(self, user_id: int, decision: str, reason: str):
        if decision not in {"included", "review", "excluded", "blocked"}:
            raise ValueError("invalid source decision")
        now = now_utc()
        with self.db:
            row = self.db.execute("SELECT sample_json,relation FROM seen_profiles WHERE user_id=? AND state IN ('new','review')", (user_id,)).fetchone()
            if not row:
                raise ValueError("profile is not awaiting review")
            sample = json.loads(row["sample_json"] or "{}")
            self.db.execute("UPDATE seen_profiles SET state=?,reviewed_at=?,reason=? WHERE user_id=?",
                            (decision, now, reason[:500], user_id))
            self.db.execute("""
              INSERT INTO state_meta(key,value) VALUES('profile_sample_last_relation',?)
              ON CONFLICT(key) DO UPDATE SET value=excluded.value
            """, (str(row["relation"]),))
            if decision == "included":
                self.db.execute("""
                  INSERT INTO sources(owner_id,kind,title,audience,state,source_kind,base_region,source_origin)
                  VALUES(?,?,?,?, 'included',?,?, 'graph_discovery')
                  ON CONFLICT(owner_id) DO UPDATE SET title=excluded.title,
                    audience=MAX(sources.audience,excluded.audience),state='included',
                    source_kind=excluded.source_kind,base_region=excluded.base_region,
                    source_origin='graph_discovery'
                """, (
                    user_id, owner_kind(user_id), sample.get("title", ""), sample.get("audience", 0),
                    sample.get("source_kind", "discovered"), sample.get("base_region", ""),
                ))

    def save_wall_page(self, owner_id: int, items: Sequence[Mapping[str, Any]]) -> int:
        kind = owner_kind(owner_id); inserted = 0; now = now_utc()
        with self.db:
            for p in items:
                post_id = p.get("id")
                if type(post_id) is not int or post_id <= 0: continue
                exists = self.db.execute("SELECT 1 FROM posts WHERE owner_id=? AND post_id=?", (owner_id, post_id)).fetchone()
                attachments = _attachment_references(p.get("attachments"))
                from_id = p.get("from_id") if type(p.get("from_id")) is int else None
                triage = p.get("_rkb_triage")
                triage_json = json.dumps(dict(triage), ensure_ascii=False, sort_keys=True) if isinstance(triage, Mapping) else "{}"
                candidate_text = p.get("_rkb_candidate_text")
                if not isinstance(candidate_text, str):
                    candidate_text = _candidate_text_with_reposts(p)
                values = (owner_id, post_id, kind, _count(p, "date"), candidate_text,
                          _count(p.get("views")), _count(p.get("likes")), _count(p.get("comments")),
                          _count(p.get("reposts")), f"https://vk.com/wall{owner_id}_{post_id}", now,
                          from_id, json.dumps(attachments, ensure_ascii=False, sort_keys=True), triage_json)
                self.db.execute("""
                  INSERT INTO posts(owner_id,post_id,kind,published_at,text,views,likes,comments,reposts,
                    permalink,observed_at,from_id,attachments_json,triage_json)
                  VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?) ON CONFLICT(owner_id,post_id) DO UPDATE SET
                    text=excluded.text,views=excluded.views,likes=excluded.likes,
                    comments=excluded.comments,reposts=excluded.reposts,observed_at=excluded.observed_at,
                    from_id=excluded.from_id,attachments_json=excluded.attachments_json,
                    triage_json=excluded.triage_json
                """, values)
                inserted += int(exists is None)
        return inserted

    def record_published_comment(
        self, owner_id: int, post_id: int, provider_comment_id: int, comment_text: str,
        *, published_at: str | None = None, rkb_evidence: Sequence[Mapping[str, Any]] = (),
    ) -> dict[str, Any]:
        if type(provider_comment_id) is not int or provider_comment_id <= 0:
            raise ValueError("provider_comment_id must be a positive integer")
        if not isinstance(comment_text, str) or not comment_text.strip():
            raise ValueError("exact published comment text is required")
        post = self.db.execute(
            "SELECT * FROM posts WHERE owner_id=? AND post_id=?", (owner_id, post_id)
        ).fetchone()
        if not post:
            raise ValueError("original VK post is not stored")
        stamp = published_at or now_utc()
        source_post = {
            "owner_id": owner_id, "post_id": post_id, "permalink": post["permalink"],
            "published_at": post["published_at"], "text": post["text"],
            "author_id": post["from_id"],
            "attachments": json.loads(post["attachments_json"] or "[]"),
        }
        evidence_json = json.dumps(list(rkb_evidence), ensure_ascii=False, sort_keys=True)
        existing = self.db.execute(
            "SELECT * FROM comment_threads WHERE owner_id=? AND post_id=?", (owner_id, post_id)
        ).fetchone()
        if existing and (
            existing["provider_comment_id"] != provider_comment_id
            or existing["comment_text"] != comment_text
        ):
            raise RuntimeError("published comment identity or exact text conflicts with saved thread")
        with self.db:
            self.db.execute("""
              INSERT INTO comment_threads(owner_id,post_id,provider_comment_id,comment_text,
                published_at,source_post_json,rkb_evidence_json,checked_at)
              VALUES(?,?,?,?,?,?,?,NULL)
              ON CONFLICT(owner_id,post_id) DO UPDATE SET
                source_post_json=excluded.source_post_json,
                rkb_evidence_json=excluded.rkb_evidence_json
            """, (owner_id, post_id, provider_comment_id, comment_text, stamp,
                  json.dumps(source_post, ensure_ascii=False, sort_keys=True), evidence_json))
        return self.get_comment_conversation(owner_id, post_id)

    def save_comment_replies(
        self, owner_id: int, post_id: int, provider_comment_id: int,
        replies: Sequence[Mapping[str, Any]],
    ) -> dict[str, int]:
        thread = self.db.execute(
            "SELECT provider_comment_id FROM comment_threads WHERE owner_id=? AND post_id=?",
            (owner_id, post_id),
        ).fetchone()
        if not thread or thread["provider_comment_id"] != provider_comment_id:
            raise ValueError("published project comment thread is not registered")
        now = now_utc()
        saved = 0
        with self.db:
            for reply in replies:
                reply_id = reply.get("id")
                if type(reply_id) is not int or reply_id <= 0:
                    continue
                parent_id = reply.get("reply_to_comment")
                if type(parent_id) is not int or parent_id <= 0:
                    parent_id = provider_comment_id
                author_id = reply.get("from_id") if type(reply.get("from_id")) is int else None
                attachments = _attachment_references(reply.get("attachments"))
                self.db.execute("""
                  INSERT INTO comment_replies(owner_id,post_id,reply_id,provider_comment_id,
                    parent_comment_id,author_id,published_at,text,attachments_json,observed_at)
                  VALUES(?,?,?,?,?,?,?,?,?,?)
                  ON CONFLICT(owner_id,post_id,reply_id) DO UPDATE SET
                    parent_comment_id=excluded.parent_comment_id,author_id=excluded.author_id,
                    published_at=excluded.published_at,text=excluded.text,
                    attachments_json=excluded.attachments_json,observed_at=excluded.observed_at
                """, (owner_id, post_id, reply_id, provider_comment_id, parent_id, author_id,
                      _count(reply, "date"), str(reply.get("text") or ""),
                      json.dumps(attachments, ensure_ascii=False, sort_keys=True), now))
                saved += 1
            self.db.execute(
                "UPDATE comment_threads SET checked_at=? WHERE owner_id=? AND post_id=?",
                (now, owner_id, post_id),
            )
        return {"received": len(replies), "saved": saved}

    def get_comment_conversation(self, owner_id: int, post_id: int) -> dict[str, Any] | None:
        row = self.db.execute(
            "SELECT * FROM comment_threads WHERE owner_id=? AND post_id=?", (owner_id, post_id)
        ).fetchone()
        if not row:
            return None
        result = dict(row)
        result["source_post"] = json.loads(result.pop("source_post_json"))
        result["rkb_evidence"] = json.loads(result.pop("rkb_evidence_json"))
        result["replies"] = []
        rows = self.db.execute(
            "SELECT * FROM comment_replies WHERE owner_id=? AND post_id=? ORDER BY published_at,reply_id",
            (owner_id, post_id),
        ).fetchall()
        for item in rows:
            reply = dict(item)
            reply["attachments"] = json.loads(reply.pop("attachments_json"))
            result["replies"].append(reply)
        return result

    def comment_threads_to_refresh(self, limit: int = 30) -> list[dict[str, Any]]:
        rows = self.db.execute(
            "SELECT owner_id,post_id,provider_comment_id FROM comment_threads "
            "ORDER BY COALESCE(checked_at,'') LIMIT ?", (limit,)
        ).fetchall()
        return [dict(row) for row in rows]

    def wall_cursor(self, owner_id: int) -> dict[str, Any] | None:
        row = self.db.execute("SELECT * FROM wall_cursors WHERE owner_id=?", (owner_id,)).fetchone()
        return dict(row) if row else None

    def save_wall_cursor(self, owner_id: int, anchor: int, offset: int, max_seen: int, active: bool):
        with self.db:
            self.db.execute("""
              INSERT INTO wall_cursors(owner_id,anchor,offset,max_seen,active,updated_at)
              VALUES(?,?,?,?,?,?) ON CONFLICT(owner_id) DO UPDATE SET
                anchor=excluded.anchor,offset=excluded.offset,max_seen=excluded.max_seen,
                active=excluded.active,updated_at=excluded.updated_at
            """, (owner_id, anchor, offset, max_seen, int(active), now_utc()))

    def pending_posts(self, limit: int = 100) -> list[dict[str, Any]]:
        rows = self.db.execute("""
          SELECT p.*,s.title AS source_title,s.audience,s.last_contact,
            CASE WHEN s.last_contact IS NULL THEN 365 ELSE MAX(0,CAST(julianday('now')-julianday(s.last_contact) AS INTEGER)) END AS days_since_contact,
            (SELECT COUNT(*) FROM effects e WHERE e.owner_id=p.owner_id AND e.stage='published'
             AND e.published_at>=strftime('%Y-%m-%dT%H:%M:%SZ','now','-30 days')) AS contacts_30d
          FROM posts p JOIN sources s ON s.owner_id=p.owner_id
          LEFT JOIN effects e ON e.owner_id=p.owner_id AND e.post_id=p.post_id
          WHERE s.state='included' AND e.owner_id IS NULL
            AND NOT EXISTS(SELECT 1 FROM candidate_queue q WHERE q.owner_id=p.owner_id AND q.post_id=p.post_id)
          ORDER BY p.published_at DESC LIMIT ?
        """, (limit,)).fetchall()
        return [dict(row) for row in rows]

    @staticmethod
    def _candidate_payload(item: Mapping[str, Any]) -> dict[str, Any]:
        return {
            "candidate_id": candidate_id(int(item["owner_id"]), int(item["post_id"])),
            "owner_id": int(item["owner_id"]),
            "post_id": int(item["post_id"]),
            "permalink": str(item["permalink"]),
            "source_type": str(item["kind"]),
            "source_title": str(item["source_title"]),
            "published_at": int(item["published_at"]),
            "author_id": item.get("from_id"),
            "original_text": str(item.get("text") or ""),
            "attachments": json.loads(item.get("attachments_json") or "[]"),
            "opencode_triage": json.loads(item.get("triage_json") or "{}"),
            "audience": int(item["audience"]),
            "views": int(item["views"]),
            "likes": int(item["likes"]),
            "comments": int(item["comments"]),
            "reposts": int(item["reposts"]),
            "days_since_contact": int(item["days_since_contact"]),
            "contacts_30d": int(item["contacts_30d"]),
        }

    def enqueue_candidates(self, limit: int = 30) -> int:
        """Persist fresh candidates without consuming their one-time preview effect."""
        if type(limit) is not int or not 1 <= limit <= 100:
            raise ValueError("candidate limit must be 1..100")
        items = self.pending_posts(limit)
        now = now_utc()
        inserted = 0
        with self.db:
            for item in items:
                cid = candidate_id(item["owner_id"], item["post_id"])
                cur = self.db.execute("""
                  INSERT OR IGNORE INTO candidate_queue(
                    candidate_id,owner_id,post_id,status,created_at,updated_at
                  ) VALUES(?,?,?,'pending',?,?)
                """, (cid, item["owner_id"], item["post_id"], now, now))
                inserted += cur.rowcount
        return inserted

    def _reconcile_noncompliant_candidate_rows_in_transaction(
        self, rows: Sequence[Mapping[str, Any]], now: str
    ) -> dict[str, Any]:
        """Quarantine the supplied non-UR-025 rows inside the caller's transaction."""
        request_key = "system:ur025-legacy-reconcile:v1"
        reconciled = []
        for row in rows:
            original_triage_json = row["triage_json"] or "{}"
            try:
                wrapper = json.loads(original_triage_json)
            except (TypeError, ValueError):
                wrapper = {}
            triage = (
                wrapper.get("opencode")
                if isinstance(wrapper, Mapping) and isinstance(wrapper.get("opencode"), Mapping)
                else wrapper
            )
            if high_confidence_comment_candidate(triage if isinstance(triage, Mapping) else {}):
                continue

            existing = self.db.execute(
                "SELECT decision FROM candidate_reviews WHERE candidate_id=?",
                (row["candidate_id"],),
            ).fetchone()
            if existing:
                queue_status = "reviewed" if existing["decision"] == "draft" else "abstained"
            else:
                review = {
                    "decision": "abstain",
                    "abstain_reason": "legacy_pending_candidate_does_not_pass_UR-025",
                    "gate": "UR-025",
                    "original_triage_json": original_triage_json,
                    "effect_stage": row["effect_stage"],
                }
                self.db.execute("""
                  INSERT INTO candidate_reviews(candidate_id,request_key,decision,result_json,reviewed_at)
                  VALUES(?,?,?,?,?)
                """, (
                    row["candidate_id"], request_key, "abstain",
                    json.dumps(review, ensure_ascii=False, sort_keys=True), now,
                ))
                queue_status = "abstained"

            updated = self.db.execute("""
              UPDATE candidate_queue
              SET status=?,claim_request_key=NULL,lease_until=NULL,updated_at=?
              WHERE candidate_id=? AND status='pending'
            """, (queue_status, now, row["candidate_id"]))
            if updated.rowcount:
                reconciled.append(str(row["candidate_id"]))
        return {"count": len(reconciled), "candidate_ids": reconciled}

    def reconcile_noncompliant_pending_candidates(self) -> dict[str, Any]:
        """Quarantine legacy pending rows that cannot pass UR-025 without losing provenance."""
        now = now_utc()
        with self.db:
            rows = self.db.execute("""
              SELECT q.candidate_id,q.owner_id,q.post_id,p.triage_json,e.stage AS effect_stage
              FROM candidate_queue q
              LEFT JOIN posts p ON p.owner_id=q.owner_id AND p.post_id=q.post_id
              LEFT JOIN effects e ON e.owner_id=q.owner_id AND e.post_id=q.post_id
              WHERE q.status='pending'
              ORDER BY q.created_at,q.candidate_id
            """).fetchall()
            return self._reconcile_noncompliant_candidate_rows_in_transaction(rows, now)

    def list_pending_candidates(self, limit: int = 30) -> list[dict[str, Any]]:
        if type(limit) is not int or not 1 <= limit <= 100:
            raise ValueError("candidate limit must be 1..100")
        rows = self.db.execute("""
          SELECT q.candidate_id,p.*,s.title AS source_title,s.audience,s.last_contact,
            CASE WHEN s.last_contact IS NULL THEN 365 ELSE MAX(0,CAST(julianday('now')-julianday(s.last_contact) AS INTEGER)) END AS days_since_contact,
            (SELECT COUNT(*) FROM effects e WHERE e.owner_id=p.owner_id AND e.stage='published'
             AND e.published_at>=strftime('%Y-%m-%dT%H:%M:%SZ','now','-30 days')) AS contacts_30d
          FROM candidate_queue q
          JOIN posts p ON p.owner_id=q.owner_id AND p.post_id=q.post_id
          JOIN sources s ON s.owner_id=q.owner_id
          WHERE q.status='pending' AND s.state='included'
            AND NOT EXISTS(SELECT 1 FROM effects e WHERE e.owner_id=q.owner_id AND e.post_id=q.post_id)
          ORDER BY p.published_at DESC LIMIT ?
        """, (limit,)).fetchall()
        return [self._candidate_payload(dict(row)) for row in rows]

    def claim_pending_candidates(
        self, request_key: str, limit: int = 10, *, lease_seconds: int = 1800,
        now: datetime | None = None,
    ) -> dict[str, Any]:
        """Atomically lease one batch to a task request; repeated keys are idempotent."""
        if not isinstance(request_key, str) or not request_key.strip() or len(request_key) > 128:
            raise ValueError("request_key must be 1..128 characters")
        if type(limit) is not int or not 1 <= limit <= 30:
            raise ValueError("claim limit must be 1..30")
        if type(lease_seconds) is not int or not 60 <= lease_seconds <= 86400:
            raise ValueError("lease_seconds must be 60..86400")
        current = (now or datetime.now(timezone.utc)).astimezone(timezone.utc)
        stamp = current.isoformat(timespec="seconds").replace("+00:00", "Z")
        expiry = (current + timedelta(seconds=lease_seconds)).isoformat(timespec="seconds").replace("+00:00", "Z")
        self.db.execute("BEGIN IMMEDIATE")
        try:
            existing = self.db.execute("SELECT * FROM candidate_claims WHERE request_key=?", (request_key,)).fetchone()
            if existing:
                if existing["status"] == "active" and existing["lease_until"] <= stamp:
                    expired_rows = self.db.execute("""
                      SELECT q.candidate_id,q.owner_id,q.post_id,p.triage_json,e.stage AS effect_stage
                      FROM candidate_queue q
                      LEFT JOIN posts p ON p.owner_id=q.owner_id AND p.post_id=q.post_id
                      LEFT JOIN effects e ON e.owner_id=q.owner_id AND e.post_id=q.post_id
                      WHERE q.status='claimed' AND q.claim_request_key=?
                      ORDER BY q.created_at,q.candidate_id
                    """, (request_key,)).fetchall()
                    self.db.execute("""
                      UPDATE candidate_queue SET status='pending',claim_request_key=NULL,lease_until=NULL,updated_at=?
                      WHERE status='claimed' AND claim_request_key=?
                    """, (stamp, request_key))
                    self.db.execute("UPDATE candidate_claims SET status='expired' WHERE request_key=?", (request_key,))
                    self._reconcile_noncompliant_candidate_rows_in_transaction(expired_rows, stamp)
                    self.db.commit()
                    return {"request_key": request_key, "status": "expired", "lease_until": existing["lease_until"], "candidates": []}
                self.db.commit()
                return {
                    "request_key": request_key,
                    "status": existing["status"],
                    "lease_until": existing["lease_until"],
                    "candidates": json.loads(existing["candidates_json"]) if existing["status"] != "expired" else [],
                }

            expired_rows = self.db.execute("""
              SELECT q.candidate_id,q.owner_id,q.post_id,q.claim_request_key,p.triage_json,e.stage AS effect_stage
              FROM candidate_queue q
              LEFT JOIN posts p ON p.owner_id=q.owner_id AND p.post_id=q.post_id
              LEFT JOIN effects e ON e.owner_id=q.owner_id AND e.post_id=q.post_id
              WHERE q.status='claimed' AND q.lease_until IS NOT NULL AND q.lease_until<=?
              ORDER BY q.created_at,q.candidate_id
            """, (stamp,)).fetchall()
            expired_keys = sorted({row["claim_request_key"] for row in expired_rows if row["claim_request_key"]})
            self.db.execute("""
              UPDATE candidate_queue SET status='pending',claim_request_key=NULL,lease_until=NULL,updated_at=?
              WHERE status='claimed' AND lease_until IS NOT NULL AND lease_until<=?
            """, (stamp, stamp))
            for expired_key in expired_keys:
                self.db.execute("UPDATE candidate_claims SET status='expired' WHERE request_key=? AND status='active'", (expired_key,))
            # Revalidate only the rows whose expired claim was just returned to pending.
            self._reconcile_noncompliant_candidate_rows_in_transaction(expired_rows, stamp)

            rows = self.db.execute("""
              SELECT q.candidate_id,p.*,s.title AS source_title,s.audience,s.last_contact,
                CASE WHEN s.last_contact IS NULL THEN 365 ELSE MAX(0,CAST(julianday('now')-julianday(s.last_contact) AS INTEGER)) END AS days_since_contact,
                (SELECT COUNT(*) FROM effects e WHERE e.owner_id=p.owner_id AND e.stage='published'
                 AND e.published_at>=strftime('%Y-%m-%dT%H:%M:%SZ','now','-30 days')) AS contacts_30d
              FROM candidate_queue q
              JOIN posts p ON p.owner_id=q.owner_id AND p.post_id=q.post_id
              JOIN sources s ON s.owner_id=q.owner_id
              WHERE q.status='pending' AND s.state='included'
                AND NOT EXISTS(SELECT 1 FROM effects e WHERE e.owner_id=q.owner_id AND e.post_id=q.post_id)
              ORDER BY p.published_at DESC LIMIT ?
            """, (limit,)).fetchall()
            candidates = [self._candidate_payload(dict(row)) for row in rows]
            for candidate in candidates:
                self.db.execute("""
                  UPDATE candidate_queue SET status='claimed',claim_request_key=?,lease_until=?,updated_at=?
                  WHERE candidate_id=? AND status='pending'
                """, (request_key, expiry, stamp, candidate["candidate_id"]))
            self.db.execute("""
              INSERT INTO candidate_claims(request_key,candidates_json,created_at,lease_until,status)
              VALUES(?,?,?,?,?)
            """, (request_key, json.dumps(candidates, ensure_ascii=False, sort_keys=True), stamp, expiry,
                  'active' if candidates else 'completed'))
            self.db.commit()
            return {"request_key": request_key, "status": "active" if candidates else "completed",
                    "lease_until": expiry, "candidates": candidates}
        except Exception:
            if self.db.in_transaction:
                self.db.rollback()
            raise

    def reserve_claim_for_preview(self, request_key: str) -> list[dict[str, Any]]:
        """Reserve only live, still-owned claims; keep matching preview effects idempotent."""
        if not isinstance(request_key, str) or not request_key.strip():
            raise ValueError("request_key is required")
        now = now_utc()
        self.db.execute("BEGIN IMMEDIATE")
        try:
            claim = self.db.execute("SELECT * FROM candidate_claims WHERE request_key=?", (request_key,)).fetchone()
            if not claim:
                raise ValueError("candidate claim not found")
            candidates = json.loads(claim["candidates_json"])
            existing_effects = {}
            for candidate in candidates:
                owner_id, post_id = int(candidate["owner_id"]), int(candidate["post_id"])
                existing = self.db.execute(
                    "SELECT * FROM effects WHERE owner_id=? AND post_id=?", (owner_id, post_id)
                ).fetchone()
                if existing:
                    if existing["candidate_id"] != candidate["candidate_id"] or existing["mode"] != "preview":
                        raise RuntimeError("candidate target already has a different project effect")
                    queue = self.db.execute("""
                      SELECT status,claim_request_key FROM candidate_queue WHERE candidate_id=?
                    """, (candidate["candidate_id"],)).fetchone()
                    review = self.db.execute("""
                      SELECT request_key FROM candidate_reviews WHERE candidate_id=?
                    """, (candidate["candidate_id"],)).fetchone()
                    if (
                        (queue and queue["status"] == "claimed" and queue["claim_request_key"] != request_key)
                        or (review and review["request_key"] != request_key)
                    ):
                        self.db.commit()
                        return []
                    existing_effects[candidate["candidate_id"]] = existing
                    continue

                if claim["status"] != "active" or not claim["lease_until"] or claim["lease_until"] <= now:
                    self.db.commit()
                    return []
                queue = self.db.execute("""
                  SELECT status,claim_request_key,lease_until
                  FROM candidate_queue WHERE candidate_id=?
                """, (candidate["candidate_id"],)).fetchone()
                if (
                    not queue
                    or queue["status"] != "claimed"
                    or queue["claim_request_key"] != request_key
                    or not queue["lease_until"]
                    or queue["lease_until"] <= now
                ):
                    self.db.commit()
                    return []

            empty_sha = hashlib.sha256(b"").hexdigest()
            for candidate in candidates:
                if candidate["candidate_id"] in existing_effects:
                    continue
                owner_id, post_id = int(candidate["owner_id"]), int(candidate["post_id"])
                key = self._key(owner_id, post_id)
                self.db.execute(
                    "INSERT INTO effects VALUES(?,?,?,?,'preview_reserved','preview',?,NULL,NULL,?,?)",
                    (owner_id, post_id, candidate["candidate_id"], key, empty_sha, now, now),
                )
            self.db.commit()
            return candidates
        except Exception:
            if self.db.in_transaction:
                self.db.rollback()
            raise

    def recent_comment_texts(self, limit: int = 20, exclude_candidate_id: str | None = None) -> list[str]:
        comments = []
        published = self.db.execute(
            "SELECT comment_text FROM comment_threads ORDER BY published_at DESC LIMIT ?", (limit,)
        ).fetchall()
        comments.extend(row["comment_text"] for row in published if row["comment_text"])
        reviews = self.db.execute(
            "SELECT candidate_id,result_json FROM candidate_reviews ORDER BY reviewed_at DESC LIMIT ?",
            (limit,),
        ).fetchall()
        for row in reviews:
            if row["candidate_id"] == exclude_candidate_id:
                continue
            try:
                draft = json.loads(row["result_json"]).get("draft_comment")
            except (TypeError, ValueError):
                draft = None
            if isinstance(draft, str) and draft.strip():
                comments.append(draft)
        return comments[:limit]

    def record_candidate_review(self, candidate_id_value: str, request_key: str, result: Mapping[str, Any]) -> dict[str, Any]:
        """Persist one RKB review and its preview effect atomically."""
        if not isinstance(candidate_id_value, str) or not isinstance(request_key, str):
            raise ValueError("candidate_id and request_key are required")
        decision = result.get("decision")
        if decision not in {"draft", "abstain"}:
            raise ValueError("decision must be draft or abstain")
        draft = result.get("draft_comment") or ""
        if decision == "draft" and (not isinstance(draft, str) or not draft.strip()):
            raise ValueError("draft decision requires draft_comment")
        if decision == "abstain" and draft:
            raise ValueError("abstain must not contain a draft_comment")
        if decision == "draft":
            saved = self.db.execute(
                "SELECT request_key,result_json FROM candidate_reviews WHERE candidate_id=?",
                (candidate_id_value,),
            ).fetchone()
            if not saved:
                style = assess_comment_style(
                    draft, self.recent_comment_texts(exclude_candidate_id=candidate_id_value)
                )
                if not style["accepted"]:
                    raise ValueError("comment style guard rejected draft: " + ", ".join(style["reasons"]))
        quality = result.get("quality_score")
        if quality is not None and (type(quality) not in (int, float) or not 0 <= quality <= 1):
            raise ValueError("quality_score must be in [0,1]")
        serialized = json.dumps(dict(result), ensure_ascii=False, sort_keys=True)
        if len(serialized.encode("utf-8")) > 131072:
            raise ValueError("review result exceeds 128 KiB")
        now = now_utc()
        self.db.execute("BEGIN IMMEDIATE")
        try:
            existing = self.db.execute("SELECT * FROM candidate_reviews WHERE candidate_id=?", (candidate_id_value,)).fetchone()
            if existing:
                if existing["request_key"] != request_key:
                    raise RuntimeError("candidate was already reviewed by another request")
                self.db.commit()
                return {"created": False, "decision": existing["decision"], "result": json.loads(existing["result_json"])}
            queue = self.db.execute("SELECT * FROM candidate_queue WHERE candidate_id=?", (candidate_id_value,)).fetchone()
            if not queue or queue["status"] != "claimed" or queue["claim_request_key"] != request_key:
                raise RuntimeError("candidate is not claimed by this request")
            effect = None
            if decision == "draft":
                owner_id, post_id = queue["owner_id"], queue["post_id"]
                key = self._key(owner_id, post_id)
                draft_sha = hashlib.sha256(draft.encode("utf-8")).hexdigest()
                stamp = now
                existing_effect = self.db.execute(
                    "SELECT * FROM effects WHERE owner_id=? AND post_id=?", (owner_id, post_id)
                ).fetchone()
                if existing_effect:
                    if existing_effect["candidate_id"] != candidate_id_value or existing_effect["mode"] != "preview" or existing_effect["stage"] != "preview_reserved":
                        raise RuntimeError("preview effect is already finalized or belongs to another operation")
                    self.db.execute(
                        "UPDATE effects SET stage='previewed',draft_sha=?,updated_at=? WHERE owner_id=? AND post_id=?",
                        (draft_sha, stamp, owner_id, post_id),
                    )
                else:
                    self.db.execute("""
                      INSERT INTO effects(owner_id,post_id,candidate_id,request_key,stage,mode,draft_sha,
                        provider_comment_id,published_at,created_at,updated_at)
                      VALUES(?,?,?,?, 'previewed','preview',?,NULL,NULL,?,?)
                    """, (owner_id, post_id, candidate_id_value, key, draft_sha, stamp, stamp))
                effect = dict(self.db.execute("SELECT * FROM effects WHERE owner_id=? AND post_id=?", (owner_id, post_id)).fetchone())
            self.db.execute("""
              INSERT INTO candidate_reviews(candidate_id,request_key,decision,result_json,reviewed_at)
              VALUES(?,?,?,?,?)
            """, (candidate_id_value, request_key, decision, serialized, now))
            self.db.execute("""
              UPDATE candidate_queue SET status=?,updated_at=? WHERE candidate_id=?
            """, ("reviewed" if decision == "draft" else "abstained", now, candidate_id_value))
            remaining = self.db.execute("SELECT COUNT(*) FROM candidate_queue WHERE claim_request_key=? AND status='claimed'", (request_key,)).fetchone()[0]
            if not remaining:
                self.db.execute("UPDATE candidate_claims SET status='completed' WHERE request_key=?", (request_key,))
            self.db.commit()
            return {"created": True, "decision": decision, "effect": effect}
        except Exception:
            if self.db.in_transaction:
                self.db.rollback()
            raise

    def _key(self, owner_id: int, post_id: int) -> str:
        raw = f"rkb-comment|{owner_id}|{post_id}".encode()
        return "rkb-comment-" + hashlib.sha256(raw).hexdigest()[:32]

    def reserve_preview_candidate(self, owner_id: int, post_id: int) -> dict[str, Any]:
        """Reserve a candidate before handing it to ChatGPT, so later runs skip it.

        Preview is a one-time development contact. A post reserved for preview is
        not eligible for a later debug publish; debugging moves to a different post.
        """
        key = self._key(owner_id, post_id); cid = candidate_id(owner_id, post_id)
        empty_sha = hashlib.sha256(b"").hexdigest(); now = now_utc()
        try:
            with self.db:
                self.db.execute(
                    "INSERT INTO effects VALUES(?,?,?,?,'preview_reserved','preview',?,NULL,NULL,?,?)",
                    (owner_id, post_id, cid, key, empty_sha, now, now),
                )
        except sqlite3.IntegrityError:
            row = self.db.execute(
                "SELECT * FROM effects WHERE owner_id=? AND post_id=?", (owner_id, post_id)
            ).fetchone()
            return {"created": False, "effect": dict(row) if row else None}
        row = self.db.execute(
            "SELECT * FROM effects WHERE owner_id=? AND post_id=?", (owner_id, post_id)
        ).fetchone()
        return {"created": True, "effect": dict(row)}

    def preview_once(self, owner_id: int, post_id: int, draft: str) -> dict[str, Any]:
        """Attach the displayed draft to its already reserved preview candidate."""
        key = self._key(owner_id, post_id); sha = hashlib.sha256(draft.encode()).hexdigest()
        row = self.db.execute(
            "SELECT * FROM effects WHERE owner_id=? AND post_id=?", (owner_id, post_id)
        ).fetchone()
        if row and row["stage"] == "preview_reserved" and row["request_key"] == key:
            now = now_utc()
            with self.db:
                self.db.execute(
                    "UPDATE effects SET stage='previewed',draft_sha=?,updated_at=? WHERE owner_id=? AND post_id=? AND stage='preview_reserved'",
                    (sha, now, owner_id, post_id),
                )
            row = self.db.execute(
                "SELECT * FROM effects WHERE owner_id=? AND post_id=?", (owner_id, post_id)
            ).fetchone()
            return {"created": True, "effect": dict(row)}
        if row:
            return {"created": False, "effect": dict(row)}
        # Compatibility for callers that preview a candidate directly without
        # the notebook's reservation step.
        key = self._key(owner_id, post_id); cid = candidate_id(owner_id, post_id); now = now_utc()
        try:
            with self.db:
                self.db.execute("INSERT INTO effects VALUES(?,?,?,?,'previewed','preview',?,NULL,NULL,?,?)",
                                (owner_id, post_id, cid, key, sha, now, now))
        except sqlite3.IntegrityError:
            row = self.db.execute("SELECT * FROM effects WHERE owner_id=? AND post_id=?", (owner_id, post_id)).fetchone()
            return {"created": False, "effect": dict(row)} if row else {"created": False, "effect": None}
        row = self.db.execute("SELECT * FROM effects WHERE owner_id=? AND post_id=?", (owner_id, post_id)).fetchone()
        return {"created": True, "effect": dict(row)}

    def _day_bounds(self, now: datetime | None, tz_name: str):
        local = (now or datetime.now(timezone.utc)).astimezone(ZoneInfo(tz_name))
        start = local.replace(hour=0, minute=0, second=0, microsecond=0)
        end = start + timedelta(days=1)
        fmt = lambda x: x.astimezone(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
        return fmt(start), fmt(end)

    def production_slots_today(self, *, now: datetime | None = None, tz_name: str = "Europe/Berlin") -> int:
        start, end = self._day_bounds(now, tz_name)
        row = self.db.execute("""
          SELECT COUNT(*) FROM effects WHERE mode='production' AND (
            (stage IN ('publish_intent','unknown') AND created_at>=? AND created_at<?)
            OR (stage='published' AND published_at>=? AND published_at<?)
          )
        """, (start,end,start,end)).fetchone()
        return int(row[0])

    def published_today(self, *, now: datetime | None = None, tz_name: str = "Europe/Berlin") -> int:
        local=(now or datetime.now(timezone.utc)).astimezone(ZoneInfo(tz_name))
        start=local.replace(hour=0,minute=0,second=0,microsecond=0)
        end=start+timedelta(days=1)
        fmt=lambda d:d.astimezone(timezone.utc).isoformat(timespec="seconds").replace("+00:00","Z")
        row=self.db.execute("SELECT COUNT(*) FROM effects WHERE mode='production' AND stage='published' AND published_at>=? AND published_at<?",(fmt(start),fmt(end))).fetchone()
        return int(row[0])

    def reserve_publish(self, owner_id: int, post_id: int, draft: str, *, mode: str = "production", cap: int = DAILY_PRODUCTION_CAP, now: datetime | None = None):
        if mode not in {"debug","production"}: raise ValueError("invalid publishing mode")
        if type(cap) is not int or cap<1: raise ValueError("invalid daily cap")
        key=self._key(owner_id,post_id); cid=candidate_id(owner_id,post_id)
        sha=hashlib.sha256(draft.encode()).hexdigest()
        stamp=(now or datetime.now(timezone.utc)).astimezone(timezone.utc).isoformat(timespec="seconds").replace("+00:00","Z")
        try:
            self.db.execute("BEGIN IMMEDIATE")
            if mode=="production" and self.production_slots_today(now=now)>=cap:
                self.db.rollback(); raise RuntimeError("production daily cap reached")
            self.db.execute("INSERT INTO effects VALUES(?,?,?,?,'publish_intent',?,?,NULL,NULL,?,?)",
                            (owner_id,post_id,cid,key,mode,sha,stamp,stamp))
            row=dict(self.db.execute("SELECT * FROM effects WHERE owner_id=? AND post_id=?",(owner_id,post_id)).fetchone())
            self.db.commit(); return row
        except sqlite3.IntegrityError:
            self.db.rollback(); raise RuntimeError("comment already reserved for this VK post") from None
        except Exception:
            if self.db.in_transaction:self.db.rollback()
            raise

    def confirm_published(self, owner_id: int, post_id: int, comment_id: int):
        row = self.db.execute("SELECT * FROM effects WHERE owner_id=? AND post_id=?", (owner_id,post_id)).fetchone()
        if not row or row["stage"] not in {"publish_intent","unknown","published"}: raise ValueError("no pending effect")
        if row["stage"] == "published":
            if row["provider_comment_id"] != comment_id: raise RuntimeError("provider comment ID conflict")
            return
        now = now_utc()
        with self.db:
            self.db.execute("UPDATE effects SET stage='published',provider_comment_id=?,published_at=?,updated_at=? WHERE owner_id=? AND post_id=?",
                            (comment_id,now,now,owner_id,post_id))
            self.db.execute("UPDATE sources SET last_contact=? WHERE owner_id=?", (now,owner_id))

    def start_run(self, run_id: str):
        with self.db:
            self.db.execute("INSERT INTO runs(run_id,mode,started_at,status) VALUES(?,'preview',?,'running')", (run_id,now_utc()))

    def finish_run(self, run_id: str, status: str, metrics: Mapping[str, Any]):
        with self.db:
            self.db.execute("UPDATE runs SET finished_at=?,status=?,metrics_json=? WHERE run_id=? AND status='running'",
                            (now_utc(),status,json.dumps(dict(metrics),sort_keys=True),run_id))


def _audience(profile: Mapping[str, Any]) -> int:
    direct = profile.get("followers_count")
    if type(direct) is int and direct >= 0: return direct
    counters = profile.get("counters")
    return _count(counters,"followers")


def register_community(reader: VKReader, store: Portfolio, screen_name: str) -> int:
    group = reader.community(screen_name)
    group_id = group.get("id")
    if type(group_id) is not int or group_id <= 0: raise VKAPIError("groups.getById")
    owner_id = -group_id
    store.add_community_seed(group)
    return owner_id


def discover_one_page(reader: VKReader, store: Portfolio, root_id: int, relation: str, *, count: int = PAGE_SIZE):
    state = store.discovery_state(root_id, relation)
    if state["complete"]:
        return {"status": "complete", "new_profiles": []}
    if state["blocked"]:
        return {"status": "blocked", "new_profiles": []}
    try:
        page = reader.discovery_page(root_id, relation, offset=state["offset"], count=count)
    except VKAPIError as exc:
        if exc.code in RATE_LIMIT_ERRORS:
            raise
        if exc.code in PRIVACY_ERRORS:
            store.block_discovery(root_id, relation, exc.code)
            return {"status": "blocked", "error_code": exc.code, "new_profiles": []}
        raise
    ids = []
    for item in page["items"]:
        if type(item) is int:
            owner_id = item
        elif isinstance(item, Mapping):
            owner_id = item.get("owner_id")
            if type(owner_id) is not int:
                owner_id = item.get("id")
        else:
            owner_id = None
        if type(owner_id) is int and owner_id != 0:
            ids.append(owner_id)
    fresh = store.save_discovery_page(
        root_id, relation, offset=state["offset"], total=page["count"],
        user_ids=ids, scanned=len(page["items"]),
    )
    return {
        "status": "complete" if store.discovery_state(root_id, relation)["complete"] else "advanced",
        "new_profiles": fresh,
        "next_offset": store.discovery_state(root_id, relation)["offset"],
    }


def sample_profile(reader: VKReader, store: Portfolio, user_id: int, posts: int = 5):
    """Sample a discovered public account in memory; persist only non-content metadata."""
    owner_id = user_id
    try:
        if owner_id < 0:
            profile = reader.community(abs(owner_id))
            name = str(profile.get("name") or profile.get("screen_name") or owner_id)
            audience = _count(profile, "members_count")
            source_kind = "discovered_community"
        else:
            profile = reader.profile(owner_id)
            name = " ".join(str(profile.get(k) or "").strip() for k in ("first_name", "last_name")).strip()
            name = name or str(profile.get("screen_name") or owner_id)
            audience = _audience(profile)
            source_kind = "discovered_profile"
        wall = reader.wall(owner_id, count=posts, filter="owner")
    except VKAPIError as exc:
        if exc.code in RATE_LIMIT_ERRORS:
            raise
        if exc.code in PRIVACY_ERRORS:
            with store.db:
                relation = store.db.execute(
                    "SELECT relation FROM seen_profiles WHERE user_id=? AND state IN ('new','review')", (owner_id,)
                ).fetchone()
                store.db.execute(
                    "UPDATE seen_profiles SET state='blocked',reviewed_at=?,reason=? WHERE user_id=?",
                    (now_utc(), f"privacy/API boundary {exc.code}", owner_id),
                )
                if relation:
                    store.db.execute("""
                      INSERT INTO state_meta(key,value) VALUES('profile_sample_last_relation',?)
                      ON CONFLICT(key) DO UPDATE SET value=excluded.value
                    """, (str(relation["relation"]),))
            return {"status": "blocked", "user_id": owner_id}
        raise

    transient_posts = []
    persisted_posts = []
    for item in wall["items"]:
        if not isinstance(item, Mapping) or type(item.get("id")) is not int:
            continue
        original_text = str(item.get("text") or "")
        attachments = _attachment_references(item.get("attachments"))
        transient_posts.append({
            "post_id": item["id"],
            "permalink": f"https://vk.com/wall{owner_id}_{item['id']}",
            "date": _count(item, "date"),
            "text_sample": original_text[:1600],
            "attachments": attachments,
        })
        persisted_posts.append({
            "post_id": item["id"],
            "date": _count(item, "date"),
            "text_length": len(original_text),
            "attachments_count": len(attachments),
        })

    # The model sees raw samples only in this function's returned value. SQLite gets IDs,
    # timestamps and lengths, never post text, attachment descriptions or media URLs.
    relation = store.db.execute(
        "SELECT root_id FROM seen_profiles WHERE user_id=?", (owner_id,)
    ).fetchone()
    root = store.db.execute(
        "SELECT base_region FROM sources WHERE owner_id=?",
        (int(relation["root_id"]),),
    ).fetchone() if relation else None
    sample = {
        "user_id": owner_id,
        "owner_id": owner_id,
        "source_type": owner_kind(owner_id),
        "source_kind": source_kind,
        "title": name,
        "audience": audience,
        "base_region": root["base_region"] if root else "",
        "wall_count": wall["count"],
        "posts": transient_posts,
    }
    persisted = {**sample, "posts": persisted_posts}
    store.save_profile_sample(owner_id, persisted)
    return {"status": "sampled", "sample": sample}


def collect_wall(
    reader: VKReader, store: Portfolio, source: Mapping[str, Any], *,
    pages: int = 1, max_new_posts: int = 2,
    triage_post: Callable[[Mapping[str, Any], Mapping[str, Any], Mapping[str, Any]], Mapping[str, Any]] | None = None,
    audit_post: Callable[[Mapping[str, Any], Mapping[str, Any], Mapping[str, Any], Mapping[str, Any]], None] | None = None,
    page_size: int = PAGE_SIZE,
):
    """Read a small slice of a public wall; persist only high-confidence historical candidates.

    Every considered post gets an ID-only scan mark. Legacy maybe and visual_pending
    marks are resumable; a completed recheck of maybe becomes maybe_reviewed and
    terminal, while unresolved visual review remains pending. Terminal marks prevent
    repeated model calls without archiving text or media from VK. VK limits stop this source cleanly; provider quota errors remain item-local and pending.
    """
    owner = int(source["owner_id"])
    if triage_post is None:
        raise ValueError("triage_post callback is required; raw wall copies are not permitted")
    if type(pages) is not int or not 1 <= pages <= 3:
        raise ValueError("pages must be 1..3")
    if type(max_new_posts) is not int or not 1 <= max_new_posts <= 20:
        raise ValueError("max_new_posts must be 1..20")
    if type(page_size) is not int or not 5 <= page_size <= PAGE_SIZE:
        raise ValueError("page_size must be 5..100")

    cursor = store.wall_cursor(owner)
    older_offset = int(cursor["offset"]) if cursor and cursor["active"] else 0
    metrics = {
        "pages": 0, "wall_items_fetched": 0, "wall_items_skipped": 0,
        "new_posts_seen": 0, "posts_rechecked": 0,
        "retry_posts_fetched": 0, "retry_posts_missing": 0,
        "pending_new_posts_fetched": 0, "pending_new_posts_missing": 0,
        "pending_new_posts_deferred": 0, "pending_new_posts_resumed": 0,
        "prefilter_passed": 0, "prefilter_excluded": 0,
        "opencode_attempted": 0, "opencode_assessed": 0, "opencode_keep": 0,
        "opencode_excluded": 0, "opencode_maybe": 0,
        "opencode_decision_excluded": 0,
        "high_confidence_gate_passed": 0, "high_confidence_gate_rejected": 0,
        "opencode_triage_errors": 0, "errors": 0, "visual_review_pending": 0,
        "shortlisted_posts_saved": 0, "caught_up": False,
    }
    pending_rows = store.pending_wall_work(owner, limit=page_size)
    pending_row_by_id = {int(row["post_id"]): row for row in pending_rows}
    retry_posts_by_id: dict[int, dict[str, Any]] = {}
    pending_new_posts_by_id: dict[int, dict[str, Any]] = {}
    pending_fetch_done = False
    missing_retry_ids: set[int] = set()
    missing_new_pending_ids: set[int] = set()
    processed_pending_ids: set[int] = set()
    last_work_key = f"wall_last_work_kind:{owner}"
    last_work_kind = store.get_meta(last_work_key) or "retry"
    remaining_budget = max_new_posts

    for page_index in range(pages):
        offset = 0 if page_index == 0 else older_offset
        try:
            page = reader.wall(owner, offset=offset, count=page_size, filter="owner")
        except VKAPIError as exc:
            if exc.code not in RATE_LIMIT_ERRORS: raise
            metrics["stop_reason"] = f"vk_rate_limit_{exc.code}"
            break
        except VKRequestBudgetExceeded:
            metrics["stop_reason"] = "vk_request_budget_exhausted"
            break

        items = page["items"]
        metrics["pages"] += 1
        metrics["wall_items_fetched"] += len(items)
        page_ids = [int(item["id"]) for item in items if isinstance(item, Mapping)
            and type(item.get("id")) is int and item["id"] > 0]
        page_pending_rows = store.wall_pending_marks(owner, page_ids)
        page_pending_ids = {int(row["post_id"]) for row in page_pending_rows}
        for row in page_pending_rows:
            post_id = int(row["post_id"])
            pending_row_by_id[post_id] = row
            page_item = next((item for item in items if isinstance(item, Mapping) and item.get("id") == post_id), None)
            if page_item is None: continue
            if page_item.get("is_pinned") in (True, 1, "1"):
                store.touch_wall_work(owner, [post_id])
                processed_pending_ids.add(post_id)
            elif row["decision"] == "new_pending":
                pending_new_posts_by_id.setdefault(post_id, dict(page_item))
            else:
                retry_posts_by_id.setdefault(post_id, dict(page_item))

        if not pending_fetch_done:
            pending_fetch_done = True
            by_id_rows = [row for row in pending_rows if int(row["post_id"]) not in page_pending_ids]
            if by_id_rows:
                by_id_ids = [int(row["post_id"]) for row in by_id_rows]
                try:
                    fetched_pending = reader.wall_posts_by_ids(owner, by_id_ids)
                except VKAPIError as exc:
                    if exc.code not in RATE_LIMIT_ERRORS and exc.code not in PRIVACY_ERRORS: raise
                    fetched_pending = []
                    missing_retry_ids.update(int(row["post_id"]) for row in by_id_rows if row["decision"] != "new_pending")
                    missing_new_pending_ids.update(int(row["post_id"]) for row in by_id_rows if row["decision"] == "new_pending")
                    if exc.code in RATE_LIMIT_ERRORS: metrics["stop_reason"] = f"vk_rate_limit_{exc.code}"
                except VKRequestBudgetExceeded:
                    fetched_pending = []
                    missing_retry_ids.update(int(row["post_id"]) for row in by_id_rows if row["decision"] != "new_pending")
                    missing_new_pending_ids.update(int(row["post_id"]) for row in by_id_rows if row["decision"] == "new_pending")
                    metrics["stop_reason"] = "vk_request_budget_exhausted"
                else:
                    fetched_by_id = {int(item["id"]): item for item in fetched_pending}
                    metrics["retry_posts_fetched"] += sum(1 for row in by_id_rows
                        if row["decision"] != "new_pending" and int(row["post_id"]) in fetched_by_id)
                    metrics["pending_new_posts_fetched"] += sum(1 for row in by_id_rows
                        if row["decision"] == "new_pending" and int(row["post_id"]) in fetched_by_id)
                    for item in fetched_pending:
                        post_id = int(item["id"])
                        row = pending_row_by_id[post_id]
                        if item.get("is_pinned") in (True, 1, "1"):
                            store.touch_wall_work(owner, [post_id])
                            processed_pending_ids.add(post_id)
                        elif row["decision"] == "new_pending":
                            pending_new_posts_by_id.setdefault(post_id, item)
                        else:
                            retry_posts_by_id.setdefault(post_id, item)
                    fetched_ids = set(fetched_by_id)
                    missing_retry_ids.update(int(row["post_id"]) for row in by_id_rows
                        if row["decision"] != "new_pending" and int(row["post_id"]) not in fetched_ids)
                    missing_new_pending_ids.update(int(row["post_id"]) for row in by_id_rows
                        if row["decision"] == "new_pending" and int(row["post_id"]) not in fetched_ids)

        unseen = [(index, item) for index, item in enumerate(items)
            if isinstance(item, Mapping) and type(item.get("id")) is int
            and item.get("is_pinned") not in (True, 1, "1")
            and int(item["id"]) not in page_pending_ids and not store.was_scanned(owner, int(item["id"]))]
        pinned_pending_count = sum(1 for item in items if isinstance(item, Mapping)
            and type(item.get("id")) is int and item.get("is_pinned") in (True, 1, "1")
            and int(item["id"]) in page_pending_ids)
        metrics["wall_items_skipped"] += len(items) - len(unseen) - len(page_pending_ids) + pinned_pending_count

        retry_items = [item for post_id, item in retry_posts_by_id.items() if post_id not in processed_pending_ids]
        retry_items.sort(key=lambda item: (str(pending_row_by_id.get(int(item["id"]), {}).get("checked_at") or ""), int(item["id"])))
        pending_new_items = [item for post_id, item in pending_new_posts_by_id.items() if post_id not in processed_pending_ids]
        pending_new_items.sort(key=lambda item: (str(pending_row_by_id.get(int(item["id"]), {}).get("checked_at") or ""), int(item["id"])))
        if not unseen and not retry_items and not pending_new_items:
            if len(items) == page_size:
                older_offset = page_size if offset == 0 else offset + page_size
                store.save_wall_cursor(owner, 0, older_offset, 0, True)
                continue
            store.save_wall_cursor(owner, 0, 0, 0, False)
            metrics["caught_up"] = True
            break

        new_queue = [(None, item) for item in pending_new_items] + list(unseen)
        retry_queue = list(retry_items)
        while remaining_budget > 0 and (new_queue or retry_queue):
            preferred_kind = "retry" if last_work_kind == "new" else "new"
            if preferred_kind == "retry" and retry_queue:
                work_kind, index, item = "retry", None, retry_queue.pop(0)
            elif preferred_kind == "new" and new_queue:
                work_kind, (index, item) = "new", new_queue.pop(0)
            elif retry_queue:
                work_kind, index, item = "retry", None, retry_queue.pop(0)
            else:
                work_kind, (index, item) = "new", new_queue.pop(0)

            post_id = int(item["id"])
            last_work_kind = work_kind
            store.set_meta(last_work_key, work_kind)
            pending_row = pending_row_by_id.get(post_id)
            published_at = _count(item, "date") or (int(pending_row["published_at"]) if pending_row else 0)
            if work_kind == "retry":
                processed_pending_ids.add(post_id)
                store.touch_wall_work(owner, [post_id])
                metrics["posts_rechecked"] += 1
            else:
                if index is None:
                    processed_pending_ids.add(post_id)
                    store.touch_wall_work(owner, [post_id])
                    metrics["pending_new_posts_resumed"] += 1
                    metrics["new_posts_seen"] += 1
                else:
                    metrics["new_posts_seen"] += 1
                store.mark_scanned(owner, post_id, published_at, "new_pending")

            prefilter = deterministic_post_prefilter(item, source_context=" ".join(
                str(source.get(key) or "") for key in ("title", "source_kind", "base_region", "source_origin")))
            if not prefilter["send_to_opencode"]:
                if audit_post is not None: audit_post(item, source, prefilter, {"decision": "prefilter_excluded"})
                store.mark_scanned(owner, post_id, published_at, "prefilter_excluded")
                metrics["prefilter_excluded"] += 1
                remaining_budget -= 1
                continue
            metrics["prefilter_passed"] += 1
            metrics["opencode_attempted"] += 1
            try:
                triage = dict(triage_post(item, source, prefilter))
            except TriageUnavailable as exc:
                if audit_post is not None:
                    audit_post(item, source, prefilter, {"decision":"triage_error","reason":exc.reason,
                        "diagnostic":exc.context,"retry_after_ms":exc.retry_after_ms})
                metrics["opencode_triage_errors"] += 1
                if exc.reason == "provider_free_limit" or (
                    exc.reason in {"opencode_invalid_output", "invalid_json"} and exc.retry_after_ms is None
                ):
                    metrics["errors"] += 1
                    remaining_budget -= 1
                    continue
                metrics["stop_reason"] = exc.reason
                if exc.retry_after_ms is not None: metrics["retry_after_ms"] = exc.retry_after_ms
                if exc.context: metrics["stop_context"] = exc.context
                break
            if audit_post is not None: audit_post(item, source, prefilter, triage)
            triage_bundle = {"deterministic_prefilter":prefilter,"opencode":triage,
                "copy_history":_copy_history_context(item)}
            decision = str(triage.get("decision") or "")
            if decision == "keep": metrics["opencode_keep"] += 1
            visual_status = str(triage.get("visual_status") or "")
            if decision in {"keep","maybe"} and triage.get("media_unverified") is True and (
                visual_status == "unavailable" or visual_status.startswith("unavailable_") or visual_status == "run_budget_exhausted"):
                store.mark_scanned(owner, post_id, published_at, "visual_pending")
                metrics["visual_review_pending"] += 1
                if decision == "maybe": metrics["opencode_maybe"] += 1
                metrics["opencode_assessed"] += 1
                remaining_budget -= 1
                continue
            if high_confidence_comment_candidate(triage):
                metrics["high_confidence_gate_passed"] += 1
                selected = dict(item)
                selected["_rkb_triage"] = triage_bundle
                selected["_rkb_candidate_text"] = _candidate_text_with_reposts(item)
                metrics["shortlisted_posts_saved"] += store.save_wall_page(owner, [selected])
                store.mark_scanned(owner, post_id, published_at, "kept")
            elif decision == "maybe":
                metrics["opencode_maybe"] += 1
                store.mark_scanned(owner, post_id, published_at, "maybe_reviewed")
            else:
                metrics["opencode_excluded"] += 1
                if decision == "exclude": metrics["opencode_decision_excluded"] += 1
                elif decision == "keep": metrics["high_confidence_gate_rejected"] += 1
                store.mark_scanned(owner, post_id, published_at, "excluded")
            metrics["opencode_assessed"] += 1
            remaining_budget -= 1

        # Preserve every first-seen wall row not selected in this slice.
        for index, item in new_queue:
            post_id = int(item["id"])
            if index is None:
                store.touch_wall_work(owner, [post_id])
            else:
                store.mark_scanned(owner, post_id, _count(item, "date"), "new_pending")
                metrics["pending_new_posts_deferred"] += 1

        # Unprocessed first-seen rows were persisted as new_pending above. They can be
        # resumed by ID, so backfill may advance independently of triage capacity.
        if len(items) == page_size and offset == 0:
            older_offset = page_size
            store.save_wall_cursor(owner, 0, older_offset, 0, True)
        elif len(items) == page_size:
            older_offset = offset + page_size
            store.save_wall_cursor(owner, 0, older_offset, 0, True)
        else:
            store.save_wall_cursor(owner, 0, 0, 0, False)
            metrics["caught_up"] = True
            break
        if metrics.get("stop_reason"):
            break

    if missing_retry_ids or missing_new_pending_ids:
        metrics["retry_posts_missing"] += len(missing_retry_ids)
        metrics["pending_new_posts_missing"] += len(missing_new_pending_ids)
        store.touch_wall_work(owner, sorted(missing_retry_ids | missing_new_pending_ids))

    with store.db:
        store.db.execute(
            "UPDATE sources SET last_checked=?,watermark=MAX(watermark,?) WHERE owner_id=?",
            (now_utc(), max((int(row["published_at"]) for row in store.db.execute(
                "SELECT published_at FROM scan_marks WHERE owner_id=? ORDER BY published_at DESC LIMIT 100",
                (owner,),
            ).fetchall()), default=0), owner),
        )
    return metrics


def run_preview_cycle(
    reader: VKReader, store: Portfolio, run_id: str, *,
    wall_sources: int = 20, wall_pages: int = 2, discovery_pages: int = 4,
    profile_samples: int = 4, posts_per_source: int = 1,
    triage_post: Callable[[Mapping[str, Any], Mapping[str, Any], Mapping[str, Any]], Mapping[str, Any]] | None = None,
    triage_source: Callable[[Mapping[str, Any]], Mapping[str, Any]] | None = None,
    audit_post: Callable[[Mapping[str, Any], Mapping[str, Any], Mapping[str, Any], Mapping[str, Any]], None] | None = None,
    audit_source_sample: Callable[[Mapping[str, Any], Mapping[str, Any]], None] | None = None,
):
    """Run a bounded read-only source/wall/discovery cycle inside Kaggle."""
    if triage_post is None or triage_source is None:
        raise ValueError("both post and source triage callbacks are required")

    def grouped_counts(sql: str, params: tuple = ()) -> dict[str, int]:
        result = {"community": 0, "profile": 0}
        for row in store.db.execute(sql, params).fetchall():
            kind = str(row["kind"])
            if kind in result:
                result[kind] = int(row["count"])
        return result

    def monitored_counts() -> dict[str, int]:
        return grouped_counts("""
            SELECT kind,COUNT(*) AS count FROM sources
            WHERE state='included' GROUP BY kind
        """)

    def crawler_counts(state: str | None = None) -> dict[str, int]:
        sql = """
            SELECT CASE WHEN user_id < 0 THEN 'community' ELSE 'profile' END AS kind,
                   COUNT(*) AS count
            FROM seen_profiles
        """
        params: tuple = ()
        if state is not None:
            sql += " WHERE state=?"
            params = (state,)
        sql += " GROUP BY kind"
        return grouped_counts(sql, params)

    store.start_run(run_id)
    queue_reconciliation = store.reconcile_noncompliant_pending_candidates()
    monitored_before = monitored_counts()
    crawler_before = crawler_counts()
    crawler_pending_before = crawler_counts("new")
    crawler_review_before = crawler_counts("review")
    candidate_queue_pending_before = int(store.db.execute(
        "SELECT COUNT(*) FROM candidate_queue WHERE status='pending'"
    ).fetchone()[0])
    sources = store.sources(wall_sources)
    selected_by_kind = {
        "community": sum(1 for source in sources if source.get("kind") == "community"),
        "profile": sum(1 for source in sources if source.get("kind") == "profile"),
    }
    metrics = {
        "sources_scanned": 0, "wall_pages": 0, "wall_items_fetched": 0,
        "wall_items_skipped": 0, "new_posts_seen": 0, "posts_rechecked": 0,
        "retry_posts_fetched": 0, "retry_posts_missing": 0,
        "pending_new_posts_fetched": 0, "pending_new_posts_missing": 0,
        "pending_new_posts_deferred": 0, "pending_new_posts_resumed": 0,
        "prefilter_passed": 0, "prefilter_excluded": 0,
        "opencode_attempted": 0, "opencode_assessed": 0, "opencode_keep": 0,
        "opencode_excluded": 0, "opencode_maybe": 0,
        "opencode_decision_excluded": 0,
        "high_confidence_gate_passed": 0, "high_confidence_gate_rejected": 0,
        "opencode_triage_errors": 0, "visual_review_pending": 0,
        "candidate_queue_ur025_legacy_abstained": queue_reconciliation["count"],
        "shortlisted_posts_saved": 0,
        "discovery_pages": 0, "new_sources_discovered": 0, "source_samples": 0,
        "source_sample_attempts": 0, "crawler_sample_posts_fetched": 0,
        "source_triage_attempted": 0, "source_triage_assessed": 0,
        "source_triage_errors": 0,
        "crawler_community_sample_posts_fetched": 0,
        "crawler_profile_sample_posts_fetched": 0,
        "crawler_community_samples_blocked": 0,
        "crawler_profile_samples_blocked": 0,
        "crawler_community_sample_errors": 0,
        "crawler_profile_sample_errors": 0,
        "crawler_community_sources_included": 0,
        "crawler_community_sources_reviewed": 0,
        "crawler_community_sources_excluded": 0,
        "crawler_community_sources_blocked": 0,
        "crawler_profile_sources_included": 0,
        "crawler_profile_sources_reviewed": 0,
        "crawler_profile_sources_excluded": 0,
        "crawler_profile_sources_blocked": 0,
        "sources_included": 0, "sources_reviewed": 0, "sources_excluded": 0,
        "blocked": 0, "errors": 0, "vk_requests_made": 0,
        "monitored_communities_total": monitored_before["community"],
        "monitored_profiles_total": monitored_before["profile"],
        "monitor_communities_selected": selected_by_kind["community"],
        "monitor_profiles_selected": selected_by_kind["profile"],
        "monitor_communities_scanned": 0, "monitor_profiles_scanned": 0,
        "monitor_communities_blocked": 0, "monitor_profiles_blocked": 0,
        "crawler_communities_total": crawler_before["community"],
        "crawler_profiles_total": crawler_before["profile"],
        "crawler_communities_pending_before": crawler_pending_before["community"],
        "crawler_profiles_pending_before": crawler_pending_before["profile"],
        "crawler_communities_review_pending_before": crawler_review_before["community"],
        "crawler_profiles_review_pending_before": crawler_review_before["profile"],
        "crawler_community_root_pages_attempted": 0,
        "crawler_profile_root_pages_attempted": 0,
        "crawler_community_root_pages_scanned": 0,
        "crawler_profile_root_pages_scanned": 0,
        "crawler_community_root_pages_blocked": 0,
        "crawler_profile_root_pages_blocked": 0,
        "crawler_communities_added": 0, "crawler_profiles_added": 0,
        "crawler_community_sample_attempts": 0, "crawler_profile_sample_attempts": 0,
        "crawler_community_new_sample_attempts": 0, "crawler_community_review_sample_attempts": 0,
        "crawler_profile_new_sample_attempts": 0, "crawler_profile_review_sample_attempts": 0,
        "crawler_community_samples_completed": 0, "crawler_profile_samples_completed": 0,
        "crawler_community_triage_attempted": 0, "crawler_profile_triage_attempted": 0,
        "crawler_community_triage_assessed": 0, "crawler_profile_triage_assessed": 0,
        "crawler_community_triage_errors": 0, "crawler_profile_triage_errors": 0,
        "candidate_queue_pending_before": candidate_queue_pending_before,
        "retry_after_ms": None,
        "crawler_communities_selected_for_monitoring": 0,
        "crawler_profiles_selected_for_monitoring": 0,
    }
    stop_reason = None
    stop_stage = None
    try:
        current_stage = "crawler_discovery"
        # Crawler discovery and bounded source triage run before monitored walls.
        # This gives the crawler its configured share of the shared OpenCode quota.
        if stop_reason is None:
            relation_queues = {"members": [], "followers": [], "friends": [], "subscriptions": []}
            for source in store.sources(300):
                # Each discovery page is deliberately small (25 IDs); profile sample decisions
                # are capped separately. Never walk a full community/profile list in one run.
                relations = ["members"] if source["kind"] == "community" else ["followers", "friends", "subscriptions"]
                for relation in relations:
                    state = store.discovery_state(source["owner_id"], relation)
                    if not state["complete"] and not state["blocked"]:
                        relation_queues[relation].append(
                            (state.get("updated_at") or "", source["owner_id"], relation)
                        )
            relation_order = ("members", "followers", "friends", "subscriptions")
            last_relation = store.get_meta("discovery_last_relation") or relation_order[-1]
            relation_start = (
                relation_order.index(last_relation) + 1
                if last_relation in relation_order else 0
            )
            rotated_relation_order = relation_order[relation_start:] + relation_order[:relation_start]
            jobs = []
            position = 0
            while len(jobs) < discovery_pages and any(
                position < len(relation_queues[relation]) for relation in rotated_relation_order
            ):
                for relation in rotated_relation_order:
                    if position < len(relation_queues[relation]) and len(jobs) < discovery_pages:
                        jobs.append(relation_queues[relation][position])
                position += 1
            for _, root_id, relation in jobs:
                root_kind = "community" if root_id < 0 else "profile"
                metrics[f"crawler_{root_kind}_root_pages_attempted"] += 1
                try:
                    result = discover_one_page(reader, store, root_id, relation, count=25)
                    # Advance only after a page result is accepted. A persisted privacy-blocked
                    # result is terminal for this root/relation; rate limits and request-budget
                    # interruptions raise before this point and leave the cursor unchanged.
                    store.set_meta("discovery_last_relation", relation)
                    metrics["discovery_pages"] += 1
                    if result["status"] == "blocked":
                        metrics["blocked"] += 1
                        metrics[f"crawler_{root_kind}_root_pages_blocked"] += 1
                    else:
                        metrics[f"crawler_{root_kind}_root_pages_scanned"] += 1
                    new_ids = result.get("new_profiles", [])
                    metrics["new_sources_discovered"] += len(new_ids)
                    metrics["crawler_communities_added"] += sum(1 for user_id in new_ids if user_id < 0)
                    metrics["crawler_profiles_added"] += sum(1 for user_id in new_ids if user_id > 0)
                except VKAPIError as exc:
                    if exc.code in RATE_LIMIT_ERRORS:
                        stop_reason = f"vk_rate_limit_{exc.code}"
                        stop_stage = current_stage
                        break
                    if exc.code in PRIVACY_ERRORS:
                        metrics["blocked"] += 1
                        metrics[f"crawler_{root_kind}_root_pages_blocked"] += 1
                    else:
                        metrics["errors"] += 1
                except VKRequestBudgetExceeded:
                    stop_reason = "vk_request_budget_exhausted"
                    stop_stage = current_stage
                    break

        current_stage = "crawler_source_sampling"
        if stop_reason is None:
            for discovered in store.pending_profiles(profile_samples):
                sampled = None
                user_id = int(discovered["user_id"])
                kind = "community" if user_id < 0 else "profile"
                key = "community" if kind == "community" else "profile"
                # SQLite intentionally retains only metadata; a persisted sample is not
                # sufficient input for source inference. Re-read a bounded current sample
                # so the model always receives the actual public post text in memory.
                sampled_now = True
                try:
                    metrics[f"crawler_{key}_sample_attempts"] += 1
                    metrics[f"crawler_{key}_{discovered['state']}_sample_attempts"] += 1
                    metrics["source_sample_attempts"] += 1
                    sampled = sample_profile(reader, store, user_id, posts=5)
                    if sampled["status"] != "sampled":
                        if sampled["status"] == "blocked":
                            metrics["blocked"] += 1
                            metrics[f"crawler_{key}_samples_blocked"] += 1
                            metrics[f"crawler_{key}_sources_blocked"] += 1
                        else:
                            metrics[f"crawler_{key}_sample_errors"] += 1
                            metrics["errors"] += 1
                        continue
                    if sampled_now:
                        metrics["source_samples"] += 1
                        metrics[f"crawler_{key}_samples_completed"] += 1
                        sample_post_count = len(sampled["sample"].get("posts") or [])
                        metrics["crawler_sample_posts_fetched"] += sample_post_count
                        metrics[f"crawler_{key}_sample_posts_fetched"] += sample_post_count
                    metrics["source_triage_attempted"] += 1
                    metrics[f"crawler_{key}_triage_attempted"] += 1
                    outcome = dict(triage_source(sampled["sample"]))
                    metrics["source_triage_assessed"] += 1
                    metrics[f"crawler_{key}_triage_assessed"] += 1
                    if audit_source_sample is not None:
                        audit_source_sample(sampled["sample"], outcome)
                except TriageUnavailable as exc:
                    if sampled is not None and sampled.get("status") == "sampled" and audit_source_sample is not None:
                        audit_source_sample(sampled["sample"], {
                            "decision": "triage_error",
                            "reason": exc.reason,
                            "diagnostic": exc.context,
                            "retry_after_ms": exc.retry_after_ms,
                        })
                    metrics["source_triage_errors"] += 1
                    metrics[f"crawler_{key}_triage_errors"] += 1
                    if exc.reason == "provider_free_limit":
                        metrics["errors"] += 1
                        continue
                    stop_reason = exc.reason
                    stop_stage = current_stage
                    if exc.context:
                        metrics["stop_context"] = exc.context
                    if exc.retry_after_ms is not None:
                        metrics["retry_after_ms"] = exc.retry_after_ms
                    break
                except VKAPIError as exc:
                    if exc.code in RATE_LIMIT_ERRORS:
                        stop_reason = f"vk_rate_limit_{exc.code}"
                        stop_stage = current_stage
                        break
                    if exc.code in PRIVACY_ERRORS:
                        metrics["blocked"] += 1
                        metrics[f"crawler_{key}_samples_blocked"] += 1
                        metrics[f"crawler_{key}_sources_blocked"] += 1
                        continue
                    metrics["errors"] += 1
                    metrics[f"crawler_{key}_sample_errors"] += 1
                    continue
                except VKRequestBudgetExceeded:
                    stop_reason = "vk_request_budget_exhausted"
                    stop_stage = current_stage
                    break

                decision = outcome.get("decision")
                reason = str(outcome.get("reason") or "No source triage reason supplied")
                if decision == "include":
                    store.assess_profile(discovered["user_id"], "included", reason)
                    metrics["sources_included"] += 1
                    metrics[f"crawler_{key}_sources_included"] += 1
                    selected_metric = (
                        "crawler_communities_selected_for_monitoring"
                        if key == "community" else "crawler_profiles_selected_for_monitoring"
                    )
                    metrics[selected_metric] += 1
                elif decision == "review":
                    store.assess_profile(discovered["user_id"], "review", reason)
                    metrics["sources_reviewed"] += 1
                    metrics[f"crawler_{key}_sources_reviewed"] += 1
                else:
                    store.assess_profile(discovered["user_id"], "excluded", reason)
                    metrics["sources_excluded"] += 1
                    metrics[f"crawler_{key}_sources_excluded"] += 1

        if stop_reason and (
            stop_reason.startswith("provider_") or stop_reason.startswith("opencode_")
        ):
            metrics["model_stop_reason"] = stop_reason

        current_stage = "monitor_wall_triage"
        metrics["wall_source_batch_limit"] = len(sources)
        for source in (sources if stop_reason is None else []):
            try:
                result = collect_wall(
                    reader, store, source, pages=wall_pages,
                    max_new_posts=posts_per_source, triage_post=triage_post,
                    audit_post=audit_post,
                )
                metrics["sources_scanned"] += 1
                kind = str(source.get("kind") or "")
                if kind in {"community", "profile"} and result.get("pages", 0) > 0:
                    metrics[f"monitor_{'communities' if kind == 'community' else 'profiles'}_scanned"] += 1
                for key in (
                    "pages", "wall_items_fetched", "wall_items_skipped", "new_posts_seen", "posts_rechecked",
                    "retry_posts_fetched", "retry_posts_missing",
                    "pending_new_posts_fetched", "pending_new_posts_missing",
                    "pending_new_posts_deferred", "pending_new_posts_resumed",
                    "prefilter_passed", "prefilter_excluded", "opencode_attempted",
                    "opencode_assessed", "opencode_keep", "opencode_excluded", "opencode_maybe",
                    "opencode_decision_excluded", "high_confidence_gate_passed",
                    "high_confidence_gate_rejected",
                    "opencode_triage_errors", "errors", "visual_review_pending", "shortlisted_posts_saved",
                ):
                    target = "wall_pages" if key == "pages" else key
                    metrics[target] += result.get(key, 0)
                if result.get("stop_reason"):
                    stop_reason = result["stop_reason"]
                    stop_stage = current_stage
                    metrics["stop_context"] = result.get("stop_context", "")
                    if "retry_after_ms" in result:
                        metrics["retry_after_ms"] = result["retry_after_ms"]
                    break
            except TriageUnavailable as exc:
                stop_reason = exc.reason
                stop_stage = current_stage
                if exc.context:
                    metrics["stop_context"] = exc.context
                if exc.retry_after_ms is not None:
                    metrics["retry_after_ms"] = exc.retry_after_ms
                break
            except VKAPIError as exc:
                if exc.code in RATE_LIMIT_ERRORS:
                    stop_reason = f"vk_rate_limit_{exc.code}"
                    stop_stage = current_stage
                    break
                if exc.code in PRIVACY_ERRORS:
                    with store.db:
                        store.db.execute(
                            "UPDATE sources SET state='blocked',last_checked=? WHERE owner_id=?",
                            (now_utc(), source["owner_id"]),
                        )
                    kind = str(source.get("kind") or "")
                    if kind in {"community", "profile"}:
                        metrics[f"monitor_{'communities' if kind == 'community' else 'profiles'}_blocked"] += 1
                    metrics["blocked"] += 1
                else:
                    metrics["errors"] += 1
            except VKRequestBudgetExceeded:
                stop_reason = "vk_request_budget_exhausted"
                stop_stage = current_stage
                break

        metrics["candidate_rows_enqueued"] = store.enqueue_candidates(100)
        queue = store.list_pending_candidates(30)
        monitored_after = monitored_counts()
        crawler_after = crawler_counts()
        crawler_pending_after = crawler_counts("new")
        crawler_review_after = crawler_counts("review")
        metrics.update({
            "monitored_communities_total_after": monitored_after["community"],
            "monitored_profiles_total_after": monitored_after["profile"],
            "crawler_communities_total_after": crawler_after["community"],
            "crawler_profiles_total_after": crawler_after["profile"],
            "crawler_communities_pending_after": crawler_pending_after["community"],
            "crawler_profiles_pending_after": crawler_pending_after["profile"],
            "crawler_communities_review_pending_after": crawler_review_after["community"],
            "crawler_profiles_review_pending_after": crawler_review_after["profile"],
            "candidate_queue_pending_after": int(store.db.execute(
                "SELECT COUNT(*) FROM candidate_queue WHERE status='pending'"
            ).fetchone()[0]),
        })
        status = "partial" if stop_reason or metrics["errors"] else "complete"
        if stop_reason:
            metrics["stop_reason"] = stop_reason
            metrics["stop_stage"] = stop_stage or current_stage
        elif metrics["errors"]:
            metrics["stop_reason"] = "completed_with_errors"
            metrics["stop_stage"] = "cycle_finished_with_errors"
        else:
            metrics["stop_reason"] = "completed"
            metrics["stop_stage"] = "cycle_complete"
        metrics["vk_requests_count"] = reader.request_count
        metrics["vk_requests_made"] = reader.request_count > 0
        metrics["vk_rate_limited"] = reader.rate_limited
        store.finish_run(run_id, status, metrics)
        return {
            "run_id": run_id, "status": status, "metrics": metrics,
            "candidate_queue": queue,
            "profile_review_queue": store.profile_review_queue(profile_samples),
        }
    except Exception:
        metrics["vk_requests_count"] = reader.request_count
        metrics["vk_requests_made"] = reader.request_count > 0
        metrics["vk_rate_limited"] = reader.rate_limited
        store.finish_run(run_id, "failed", metrics)
        raise

def sync_comment_replies(
    reader: VKReader, store: Portfolio, owner_id: int, post_id: int, comment_id: int, *, pages: int = 20
) -> dict[str, int]:
    """Read the specific parent comment's direct replies, paging by the returned total."""
    if type(pages) is not int or not 1 <= pages <= 20:
        raise ValueError("reply page count must be 1..20")
    received = saved = offset = 0
    total: int | None = None
    for _ in range(pages):
        page = reader.comment_replies(owner_id, post_id, comment_id, offset=offset, count=100)
        raw_items = page["items"]
        total = page["count"]
        replies = []
        for item in raw_items:
            if not isinstance(item, Mapping):
                continue
            thread = item.get("thread")
            if item.get("id") == comment_id:
                if isinstance(thread, Mapping):
                    thread_items = thread.get("items") or []
                    if _count(thread) > len(thread_items):
                        raise RuntimeError(
                            "VK returned a truncated nested reply thread; refusing to mark it fully checked"
                        )
                    replies.extend(reply for reply in thread_items if isinstance(reply, Mapping))
                continue
            if isinstance(thread, Mapping) and _count(thread) > len(thread.get("items") or []):
                raise RuntimeError(
                    "VK returned a truncated nested reply thread; refusing to mark it fully checked"
                )
            replies.append(item)
        result = store.save_comment_replies(owner_id, post_id, comment_id, replies)
        received += result["received"]
        saved += result["saved"]
        offset += len(raw_items)
        if not raw_items or offset >= total:
            return {"received": received, "saved": saved}
    if total is not None and offset < total:
        raise RuntimeError("VK reply thread exceeds the configured page bound; not fully checked")
    return {"received": received, "saved": saved}


def select_sequential_wall_sample(items: Sequence[Mapping[str, Any]], limit: int) -> list[Mapping[str, Any]]:
    """Exclude the pinned item, then preserve VK's newest-first owner-wall order."""
    if type(limit) is not int or not 1 <= limit <= 50:
        raise ValueError("wall sample limit must be 1..50")
    posts = [
        item for item in items
        if isinstance(item, Mapping) and item.get("is_pinned") not in (True, 1, "1")
    ]
    return posts[:limit]


def rank_candidates(items: Sequence[Mapping[str,Any]], *, limit: int=5):
    if not 1<=limit<=50: raise ValueError("limit must be 1..50")
    if not items: return []
    rows=[dict(x) for x in items]
    for row in rows:
        q=row.get("quality_score")
        if type(q) not in (int,float) or not 0<=q<=1: raise ValueError("quality_score in [0,1] required")
    def norm(key):
        values=[math.log1p(max(0,int(x.get(key) or 0))) for x in rows]
        lo,hi=min(values),max(values)
        return [0 if hi==lo==0 else .5 if hi==lo else (v-lo)/(hi-lo) for v in values]
    aud,views=norm("audience"),norm("views")
    for row,a,v in zip(rows,aud,views):
        engagement=min(1,(int(row.get("likes",0))+2*int(row.get("comments",0))+3*int(row.get("reposts",0)))/max(1,int(row.get("views") or row.get("audience") or 1)))
        reach=.50*a+.35*v+.15*min(1,engagement*10)
        days=min(30,max(0,int(row.get("days_since_contact",365))))
        rotation=.75*days/30+.25/(1+int(row.get("contacts_30d",0)))
        row["reach_score"]=round(reach,4); row["rotation_score"]=round(rotation,4)
        row["base_score"]=round(.55*float(row["quality_score"])+.30*reach+.15*rotation,4)
        row["source_key"]=f"{row['source_type']}:{abs(row['owner_id'])}"
    selected=[]; source_counts={}; type_counts={}; remaining=rows[:]
    while remaining and len(selected)<limit:
        for row in remaining:
            row["diversity_penalty"]=.12*source_counts.get(row["source_key"],0)+.03*type_counts.get(row["source_type"],0)
            row["priority_score"]=round(row["base_score"]-row["diversity_penalty"],4)
        chosen=max(remaining,key=lambda x:x["priority_score"])
        selected.append(chosen); source_counts[chosen["source_key"]]=source_counts.get(chosen["source_key"],0)+1
        type_counts[chosen["source_type"]]=type_counts.get(chosen["source_type"],0)+1; remaining.remove(chosen)
    return selected


def mark_unknown(store: Portfolio, owner_id: int, post_id: int):
    with store.db:
        cur=store.db.execute("UPDATE effects SET stage='unknown',updated_at=? WHERE owner_id=? AND post_id=? AND stage IN ('publish_intent','unknown')",(now_utc(),owner_id,post_id))
        if cur.rowcount!=1: raise ValueError("publish intent not found")
