"""Output validation — the "feedback" element of Context Engineering.

Generation is requested with constraints, but a language model does not always
honour them. Rather than trust the output, we check each channel's result
against its spec (length ceiling, hashtags where required, a call to action where
required) and return warnings. This is what separates "asked the model nicely"
from "verified the output".
"""

from __future__ import annotations

import re

from app.channels import ChannelSpec
from app.schemas import ChannelOutput

# Heuristic CTA detector: an imperative-ish cue or a direct question. Documented
# as a heuristic — it flags likely-missing CTAs, it does not "prove" intent.
_CTA_HINTS = re.compile(
    r"(\?|contáct|escríb|llam|visit|reserv|agenda|descubre|conoce|solicita|"
    r"regístr|únete|compra|aprovecha|no te lo pierdas|más información)",
    re.IGNORECASE,
)


def count_words(text: str) -> int:
    return len(text.split())


def has_cta(text: str) -> bool:
    return bool(_CTA_HINTS.search(text))


def validate_output(content: str, channel: ChannelSpec) -> ChannelOutput:
    words = count_words(content)
    warnings: list[str] = []
    within = True

    if words > channel.max_words:
        warnings.append(
            f"exceeds {channel.max_words}-word limit ({words} words)"
        )
        within = False

    if channel.requires_hashtags and "#" not in content:
        warnings.append("no hashtags found but this channel requires them")
        within = False

    if channel.requires_cta and not has_cta(content):
        warnings.append("no clear call to action detected")

    return ChannelOutput(
        channel=channel.id,
        content=content.strip(),
        word_count=words,
        within_limits=within,
        warnings=warnings,
    )
