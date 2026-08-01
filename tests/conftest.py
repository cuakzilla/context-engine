"""Fixtures.

Tests use the repo's real brand configs and prompt templates plus a FakeLLM, so
the whole engine runs deterministically with no API key. The real-provider path
is covered separately in test_llm_integration.py and skips without a key.
"""

from __future__ import annotations

import pytest

from app.engine import ContextEngine
from app.llm.fake import FakeLLM
from app.schemas import Brief

BRANDS_DIR = "brands"
PROMPTS_DIR = "prompts"


@pytest.fixture
def brief() -> Brief:
    return Brief(
        brand_id="example_isp",
        topic="Nueva cobertura de fibra en tres municipios de la sierra.",
        emphasis=["cobertura ampliada", "soporte local"],
    )


@pytest.fixture
def fake_llm() -> FakeLLM:
    return FakeLLM()


@pytest.fixture
def engine(fake_llm) -> ContextEngine:
    return ContextEngine(fake_llm, BRANDS_DIR, PROMPTS_DIR)
