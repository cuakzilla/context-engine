"""Brand context — the memory the engine assembles around each brief.

The fields mirror the Context Engineering elements the methodology defines: a
role, an objective, an audience, constraints, brand memory (identity and the
dormant narrative to activate), and the quality criteria that define
"publishable". Format is handled per-channel (see channels.py); feedback is the
validation step (see validation.py). A brand is a file, so adding one requires
no code change.
"""

from __future__ import annotations

from pathlib import Path

import yaml
from pydantic import BaseModel, Field


class Constraints(BaseModel):
    prohibited: list[str] = Field(default_factory=list)
    must: list[str] = Field(default_factory=list)


class BrandContext(BaseModel):
    id: str
    name: str
    sector: str
    role: str
    audience: str
    objective: str
    tone: list[str] = Field(default_factory=list)
    value_props: list[str] = Field(default_factory=list)
    dormant_narrative: str = ""
    constraints: Constraints = Field(default_factory=Constraints)
    quality_criteria: list[str] = Field(default_factory=list)
    languages: list[str] = Field(default_factory=lambda: ["es"])


class BrandNotFound(Exception):
    def __init__(self, brand_id: str, path: Path) -> None:
        super().__init__(f"brand '{brand_id}' not found at {path}")


def load_brand(brand_id: str, brands_dir: str | Path) -> BrandContext:
    path = Path(brands_dir) / f"{brand_id}.yaml"
    if not path.exists():
        raise BrandNotFound(brand_id, path)
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    return BrandContext(**data)
