"""Request/response and internal contracts.

The public input is minimal — a brand id and a short brief — and the engine does
the rest by assembling context. That asymmetry (small input, rich assembled
context) is the whole idea of Context Engineering.
"""

from __future__ import annotations

from pydantic import BaseModel, Field


class Brief(BaseModel):
    """The raw input a client provides: what happened / what to promote."""

    brand_id: str
    topic: str = Field(..., min_length=1, description="Event or campaign, a few lines")
    emphasis: list[str] = Field(
        default_factory=list, description="Optional points to foreground"
    )


class GenerateRequest(BaseModel):
    brand_id: str
    topic: str = Field(..., min_length=1)
    emphasis: list[str] = Field(default_factory=list)
    channels: list[str] | None = Field(
        default=None, description="Subset of channels; defaults to all enabled"
    )


class ChannelOutput(BaseModel):
    channel: str
    content: str
    word_count: int
    within_limits: bool
    warnings: list[str] = Field(default_factory=list)


class GenerationResult(BaseModel):
    brand_id: str
    brand_name: str
    channels: list[ChannelOutput]
