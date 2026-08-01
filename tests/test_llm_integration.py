"""Real LLM integration.

Generates a real Instagram caption for an example brand against a live provider,
proving the end-to-end path with an actual model. Skips automatically unless a
provider key is set, so the core suite stays offline and deterministic.
"""

from __future__ import annotations

import os

import pytest

from app.engine import ContextEngine
from app.llm import build_llm
from app.schemas import Brief

_anthropic = os.getenv("ANTHROPIC_API_KEY")
_openai = os.getenv("OPENAI_API_KEY")

pytestmark = pytest.mark.skipif(
    not (_anthropic or _openai),
    reason="no provider key set (ANTHROPIC_API_KEY or OPENAI_API_KEY)",
)


def _llm():
    if _anthropic:
        return build_llm("anthropic", api_key=_anthropic)
    return build_llm("openai", api_key=_openai)


def test_real_generation_produces_content():
    engine = ContextEngine(_llm(), "brands", "prompts")
    brief = Brief(
        brand_id="example_isp",
        topic="Nueva cobertura de fibra en tres municipios de la sierra.",
        emphasis=["cobertura ampliada"],
    )
    result = engine.generate(brief, channels=["instagram"])
    out = result.channels[0]
    assert out.content.strip()
    assert out.word_count > 0
