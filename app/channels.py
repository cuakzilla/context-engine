"""Channel specifications.

Each channel's rules — length ceiling, whether it needs hashtags, whether it
needs a call to action — live here as structured data. Keeping them out of the
prompt text means they can be enforced *after* generation (see validation.py),
not just requested and hoped for.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ChannelSpec:
    id: str
    display: str
    max_words: int
    requires_hashtags: bool
    requires_cta: bool
    format_hint: str


CHANNELS: dict[str, ChannelSpec] = {
    "instagram": ChannelSpec(
        id="instagram",
        display="Instagram",
        max_words=150,
        requires_hashtags=True,
        requires_cta=True,
        format_hint="Short, vivid caption ending with 3–6 relevant hashtags.",
    ),
    "linkedin": ChannelSpec(
        id="linkedin",
        display="LinkedIn",
        max_words=200,
        requires_hashtags=False,
        requires_cta=True,
        format_hint="Professional tone, a clear insight, one call to action.",
    ),
    "whatsapp": ChannelSpec(
        id="whatsapp",
        display="WhatsApp Broadcast",
        max_words=80,
        requires_hashtags=False,
        requires_cta=True,
        format_hint="Very short, direct, one clear call to action.",
    ),
    "email": ChannelSpec(
        id="email",
        display="Email",
        max_words=120,
        requires_hashtags=False,
        requires_cta=True,
        format_hint="A subject line, then a concise body ending in a call to action.",
    ),
}

DEFAULT_CHANNELS = ["instagram", "linkedin", "whatsapp", "email"]


def get_channels(ids: list[str] | None) -> list[ChannelSpec]:
    selected = ids or DEFAULT_CHANNELS
    unknown = [c for c in selected if c not in CHANNELS]
    if unknown:
        raise ValueError(f"unknown channels {unknown}; known: {list(CHANNELS)}")
    return [CHANNELS[c] for c in selected]
