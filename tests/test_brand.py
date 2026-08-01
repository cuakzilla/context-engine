"""Brand loading tests."""

from __future__ import annotations

import pytest

from app.brand import BrandNotFound, load_brand


def test_loads_example_brand():
    brand = load_brand("example_isp", "brands")
    assert brand.id == "example_isp"
    assert brand.name
    assert brand.role
    assert brand.quality_criteria  # non-empty


def test_missing_brand_raises():
    with pytest.raises(BrandNotFound):
        load_brand("does_not_exist", "brands")


def test_all_example_brands_parse():
    for bid in ("example_isp", "example_law_school", "example_realestate"):
        brand = load_brand(bid, "brands")
        assert brand.constraints.prohibited  # each declares constraints
