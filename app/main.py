"""FastAPI surface.

POST /generate — turn a brief into a multichannel package.
GET  /health   — liveness.

The engine is built once from settings and shared. Domain errors (unknown brand,
unknown channel) map to 404/422 rather than a blanket 500.
"""

from __future__ import annotations

import logging

from fastapi import Depends, FastAPI, Request
from fastapi.responses import JSONResponse

from app.brand import BrandNotFound
from app.config import Settings, get_settings
from app.engine import ContextEngine
from app.llm import build_llm
from app.schemas import Brief, GenerateRequest, GenerationResult

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s")

app = FastAPI(title="context-engine", version="1.0.0")


def get_engine(settings: Settings = Depends(get_settings)) -> ContextEngine:
    llm = build_llm(
        settings.llm_backend,
        api_key=(
            settings.anthropic_api_key
            if settings.llm_backend == "anthropic"
            else settings.openai_api_key
        ),
        model=settings.llm_model,
        temperature=settings.temperature,
    )
    return ContextEngine(llm, settings.brands_dir, settings.prompts_dir)


@app.exception_handler(BrandNotFound)
async def _brand_not_found(_r: Request, exc: BrandNotFound):
    return JSONResponse(status_code=404, content={"error": "brand_not_found", "detail": str(exc)})


@app.exception_handler(ValueError)
async def _value_error(_r: Request, exc: ValueError):
    return JSONResponse(status_code=422, content={"error": "invalid_request", "detail": str(exc)})


@app.get("/health")
async def health() -> dict:
    return {"status": "ok"}


@app.post("/generate", response_model=GenerationResult)
async def generate(
    body: GenerateRequest, engine: ContextEngine = Depends(get_engine)
):
    brief = Brief(brand_id=body.brand_id, topic=body.topic, emphasis=body.emphasis)
    return engine.generate(brief, body.channels)
