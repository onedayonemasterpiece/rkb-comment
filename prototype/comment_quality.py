"""Editorial guard against generic AI phrasing and repeated comment templates.

The guard intentionally rejects only clear stock phrasing and near-duplicates.
It does not enforce one preferred voice, fixed length, or a rigid sentence shape.
"""
from __future__ import annotations

import re
from difflib import SequenceMatcher
from typing import Iterable

_CLICHE_PATTERNS = (
    re.compile(r"\bкак известно\b", re.IGNORECASE),
    re.compile(r"\bстоит отметить\b", re.IGNORECASE),
    re.compile(r"\bважно отметить\b", re.IGNORECASE),
    re.compile(r"\bнельзя не отметить\b", re.IGNORECASE),
    re.compile(r"\bхотелось бы отметить\b", re.IGNORECASE),
    re.compile(r"\bинтересно, что\b", re.IGNORECASE),
    re.compile(r"\bпогрузимся в историю\b", re.IGNORECASE),
    re.compile(r"\bдавайте разбер[её]мся\b", re.IGNORECASE),
    re.compile(r"\bне просто .{1,100}, а\b", re.IGNORECASE),
    re.compile(r"\bв самом сердце\b", re.IGNORECASE),
    re.compile(r"\bэто уникальная возможность\b", re.IGNORECASE),
    re.compile(r"\bспасибо за (?:интересн\w*|замечательн\w*) (?:пост|публикац\w*)\b", re.IGNORECASE),
)
_GENERIC_PRAISE = re.compile(
    r"^(?:спасибо|красиво|интересно|здорово|как здорово|очень интересно|"
    r"удивительно|замечательно)[.!…\s]*$",
    re.IGNORECASE,
)
_STOP_WORDS = {
    "а", "без", "бы", "в", "во", "вот", "все", "всё", "для", "до", "же",
    "за", "и", "из", "или", "к", "как", "ко", "ли", "между", "на", "над",
    "не", "ни", "но", "о", "об", "от", "по", "под", "при", "с", "со",
    "так", "то", "у", "это", "этот", "эта", "эти", "что",
}


def _normalise(value: str) -> str:
    return re.sub(r"\s+", " ", value.casefold().replace("ё", "е")).strip()


def _opening_signature(value: str) -> str:
    words = re.findall(r"[а-яa-z0-9]+", _normalise(value))
    meaningful = [word for word in words if word not in _STOP_WORDS and not word.isdigit()]
    return " ".join(meaningful[:4])


def assess_comment_style(
    comment: str,
    previous_comments: Iterable[str] = (),
) -> dict[str, object]:
    """Return a deterministic editorial check; reject clichés and reused wording."""
    if not isinstance(comment, str) or not comment.strip():
        return {"accepted": False, "reasons": ["empty_comment"], "opening_signature": ""}

    normalised = _normalise(comment)
    reasons: list[str] = []
    if any(pattern.search(comment) for pattern in _CLICHE_PATTERNS):
        reasons.append("neural_cliche")
    if _GENERIC_PRAISE.fullmatch(normalised):
        reasons.append("generic_praise_only")

    opening = _opening_signature(comment)
    prior = [p for p in previous_comments if isinstance(p, str) and p.strip()]
    for previous in prior:
        old = _normalise(previous)
        if normalised == old:
            reasons.append("duplicate_comment")
            break
        if len(normalised) >= 70 and len(old) >= 70:
            if SequenceMatcher(None, normalised, old).ratio() >= 0.90:
                reasons.append("near_duplicate_comment")
                break
        old_opening = _opening_signature(previous)
        if opening and len(opening.split()) >= 3 and opening == old_opening:
            reasons.append("repeated_opening")
            break

    return {
        "accepted": not reasons,
        "reasons": sorted(set(reasons)),
        "opening_signature": opening,
    }
