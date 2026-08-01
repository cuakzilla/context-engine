"""Channel specification tests."""

from __future__ import annotations

import pytest

from app.channels import CHANNELS, DEFAULT_CHANNELS, get_channels


def test_all_default_channels_have_specs():
    for ch in DEFAULT_CHANNELS:
        assert ch in CHANNELS
        assert CHANNELS[ch].max_words > 0


def test_get_channels_defaults_to_all():
    specs = get_channels(None)
    assert [s.id for s in specs] == DEFAULT_CHANNELS


def test_get_channels_subset_preserves_order():
    specs = get_channels(["email", "instagram"])
    assert [s.id for s in specs] == ["email", "instagram"]


def test_get_channels_rejects_unknown():
    with pytest.raises(ValueError):
        get_channels(["instagram", "tiktok"])


def test_instagram_requires_hashtags_whatsapp_does_not():
    assert CHANNELS["instagram"].requires_hashtags is True
    assert CHANNELS["whatsapp"].requires_hashtags is False
