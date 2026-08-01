"""Output validation tests."""

from __future__ import annotations

from app.channels import CHANNELS
from app.validation import count_words, has_cta, validate_output


def test_within_limits_no_warnings():
    out = validate_output("Conoce nuestra nueva cobertura y contáctanos. #fibra", CHANNELS["whatsapp"])
    assert out.within_limits
    assert out.warnings == []


def test_over_length_flags_warning():
    long_text = "palabra " * 300
    out = validate_output(long_text, CHANNELS["instagram"])
    assert out.within_limits is False
    assert any("word limit" in w for w in out.warnings)


def test_missing_hashtags_flagged_for_instagram():
    out = validate_output("Gran evento, conoce más y contáctanos hoy.", CHANNELS["instagram"])
    assert out.within_limits is False
    assert any("hashtag" in w for w in out.warnings)


def test_missing_cta_flagged():
    out = validate_output("La sierra ahora tiene fibra.", CHANNELS["whatsapp"])
    assert any("call to action" in w for w in out.warnings)


def test_word_count_and_cta_helpers():
    assert count_words("uno dos tres") == 3
    assert has_cta("¿te lo muestro?") is True
    assert has_cta("contáctanos hoy") is True
    assert has_cta("hoy hace calor") is False
