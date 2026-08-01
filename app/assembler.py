"""Context assembler — the heart of the engine.

This is where "Context Engineering" is more than a word: it takes the brand
memory, the brief, and the channel spec and assembles a two-part prompt — a
system message that fixes role, tone, constraints, brand narrative and quality
criteria, and a user message that states the brief and the channel's format
rules. The prompt *templates* live as editable files in prompts/, so the wording
of the context can be tuned without touching code.

There is no prompt framework here; assembly is explicit string composition, so
exactly what the model receives is visible and testable.
"""

from __future__ import annotations

from pathlib import Path

from app.brand import BrandContext
from app.channels import ChannelSpec
from app.schemas import Brief


def _load_template(prompts_dir: str | Path, name: str) -> str:
    return (Path(prompts_dir) / name).read_text(encoding="utf-8")


def _bullet(items: list[str]) -> str:
    return "\n".join(f"- {i}" for i in items) if items else "- (none specified)"


def assemble_system_prompt(brand: BrandContext, prompts_dir: str | Path) -> str:
    template = _load_template(prompts_dir, "system_base.md")
    return template.format(
        name=brand.name,
        sector=brand.sector,
        role=brand.role,
        audience=brand.audience,
        objective=brand.objective,
        tone=", ".join(brand.tone) or "clear and professional",
        value_props=_bullet(brand.value_props),
        dormant_narrative=brand.dormant_narrative or "(not specified)",
        prohibited=_bullet(brand.constraints.prohibited),
        must=_bullet(brand.constraints.must),
        quality_criteria=_bullet(brand.quality_criteria),
        languages=", ".join(brand.languages),
    )


def assemble_user_prompt(
    brief: Brief, channel: ChannelSpec, prompts_dir: str | Path
) -> str:
    template = _load_template(prompts_dir, f"{channel.id}.md")
    return template.format(
        topic=brief.topic,
        emphasis=_bullet(brief.emphasis),
        max_words=channel.max_words,
        format_hint=channel.format_hint,
        display=channel.display,
    )


def assemble(
    brand: BrandContext, brief: Brief, channel: ChannelSpec, prompts_dir: str | Path
) -> tuple[str, str]:
    """Return (system_prompt, user_prompt) for one channel."""
    return (
        assemble_system_prompt(brand, prompts_dir),
        assemble_user_prompt(brief, channel, prompts_dir),
    )
