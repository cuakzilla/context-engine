"""Assembler tests — the context-engineering layer.

Verify that the assembled prompts actually carry the brand memory, constraints
and quality criteria (system) and the brief plus channel rules (user). If these
don't land in the prompt, the engine isn't doing context engineering — it's just
calling a model.
"""

from __future__ import annotations

from app.assembler import assemble, assemble_system_prompt, assemble_user_prompt
from app.brand import load_brand
from app.channels import CHANNELS
from app.schemas import Brief


def _brand():
    return load_brand("example_isp", "brands")


def test_system_prompt_carries_brand_context():
    brand = _brand()
    system = assemble_system_prompt(brand, "prompts")
    assert brand.name in system
    assert brand.role in system
    assert brand.dormant_narrative in system  # brand memory
    # A prohibited term and a quality criterion both appear.
    assert brand.constraints.prohibited[0] in system
    assert brand.quality_criteria[0] in system


def test_user_prompt_carries_brief_and_channel_rules():
    brief = Brief(brand_id="example_isp", topic="Lanzamiento de fibra", emphasis=["cobertura"])
    user = assemble_user_prompt(brief, CHANNELS["instagram"], "prompts")
    assert "Lanzamiento de fibra" in user
    assert "cobertura" in user
    assert str(CHANNELS["instagram"].max_words) in user


def test_assemble_returns_system_and_user():
    brand = _brand()
    brief = Brief(brand_id="example_isp", topic="Evento")
    system, user = assemble(brand, brief, CHANNELS["linkedin"], "prompts")
    assert system and user
    assert "Evento" in user


def test_empty_emphasis_renders_placeholder_not_crash():
    brief = Brief(brand_id="example_isp", topic="Evento", emphasis=[])
    user = assemble_user_prompt(brief, CHANNELS["email"], "prompts")
    assert "none specified" in user
