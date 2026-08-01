"""Engine tests — end to end with a deterministic fake LLM."""

from __future__ import annotations

from app.engine import ContextEngine
from app.llm.fake import FakeLLM
from app.schemas import Brief

BRANDS_DIR = "brands"
PROMPTS_DIR = "prompts"


def test_generates_all_default_channels(engine, brief):
    result = engine.generate(brief)
    assert result.brand_id == "example_isp"
    assert [c.channel for c in result.channels] == [
        "instagram", "linkedin", "whatsapp", "email"
    ]
    assert all(c.content for c in result.channels)


def test_calls_llm_once_per_channel(brief):
    fake = FakeLLM()
    engine = ContextEngine(fake, BRANDS_DIR, PROMPTS_DIR)
    engine.generate(brief, channels=["instagram", "email"])
    assert len(fake.calls) == 2


def test_subset_of_channels(engine, brief):
    result = engine.generate(brief, channels=["linkedin"])
    assert [c.channel for c in result.channels] == ["linkedin"]


def test_over_length_output_is_flagged(brief):
    fake = FakeLLM(responder=lambda s, u: "palabra " * 300)
    engine = ContextEngine(fake, BRANDS_DIR, PROMPTS_DIR)
    result = engine.generate(brief, channels=["instagram"])
    assert result.channels[0].within_limits is False
    assert result.channels[0].warnings


def test_brand_memory_reaches_the_model(brief):
    # Capture what the model receives; the dormant narrative must be in context.
    captured = {}

    def responder(system, user):
        captured["system"] = system
        return "ok, conoce más y contáctanos. #x"

    engine = ContextEngine(FakeLLM(responder=responder), BRANDS_DIR, PROMPTS_DIR)
    engine.generate(brief, channels=["instagram"])
    assert "invisible" in captured["system"]  # from example_isp dormant_narrative
