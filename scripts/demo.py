"""Run one brief through one example brand and print the multichannel package.

    python scripts/demo.py

Uses the fake LLM by default (no key). Set LLM_BACKEND=anthropic (or openai) and
the matching key to generate real content.
"""

from __future__ import annotations

import pathlib
import sys

# Allow running as `python scripts/demo.py` from the repo root.
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

from app.config import get_settings
from app.engine import ContextEngine
from app.llm import build_llm
from app.schemas import Brief

BRIEF = Brief(
    brand_id="example_isp",
    topic=(
        "Lanzamos cobertura de fibra óptica en tres municipios de la sierra que "
        "antes solo tenían internet satelital. Instalación gratuita el primer mes."
    ),
    emphasis=["cobertura donde otros no llegan", "soporte técnico local"],
)


def main() -> None:
    s = get_settings()
    llm = build_llm(
        s.llm_backend,
        api_key=s.anthropic_api_key if s.llm_backend == "anthropic" else s.openai_api_key,
        model=s.llm_model,
    )
    engine = ContextEngine(llm, s.brands_dir, s.prompts_dir)
    result = engine.generate(BRIEF)

    print(f"Brand: {result.brand_name}  ({s.llm_backend} backend)\n")
    for ch in result.channels:
        flag = "ok" if ch.within_limits else "CHECK"
        print(f"── {ch.channel.upper()}  [{ch.word_count} words · {flag}]")
        print(ch.content)
        if ch.warnings:
            print("   warnings:", "; ".join(ch.warnings))
        print()


if __name__ == "__main__":
    main()
