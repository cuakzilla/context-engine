"""Engine orchestration.

For each requested channel: assemble the context, call the model, validate the
result. The data flow is a straight line by design — assemble, generate,
validate — so the interesting logic (context assembly, validation) stays in its
own module and this file just wires them.
"""

from __future__ import annotations

from pathlib import Path

from app.assembler import assemble
from app.brand import load_brand
from app.channels import get_channels
from app.llm.base import LLMClient
from app.schemas import Brief, GenerationResult
from app.validation import validate_output


class ContextEngine:
    def __init__(
        self, llm: LLMClient, brands_dir: str | Path, prompts_dir: str | Path
    ) -> None:
        self.llm = llm
        self.brands_dir = brands_dir
        self.prompts_dir = prompts_dir

    def generate(
        self, brief: Brief, channels: list[str] | None = None
    ) -> GenerationResult:
        brand = load_brand(brief.brand_id, self.brands_dir)
        specs = get_channels(channels)

        outputs = []
        for spec in specs:
            system, user = assemble(brand, brief, spec, self.prompts_dir)
            content = self.llm.complete(system, user)
            outputs.append(validate_output(content, spec))

        return GenerationResult(
            brand_id=brand.id, brand_name=brand.name, channels=outputs
        )
