"""LLM backends: fake (tests/offline), anthropic, openai."""

from __future__ import annotations

from app.llm.base import LLMClient
from app.llm.fake import FakeLLM


def build_llm(backend: str, **kwargs) -> LLMClient:
    if backend == "fake":
        return FakeLLM()
    if backend == "anthropic":
        from app.llm.anthropic import AnthropicLLM

        return AnthropicLLM(
            api_key=kwargs.get("api_key", ""),
            model=kwargs.get("model") or "claude-3-5-sonnet-latest",
            temperature=kwargs.get("temperature", 0.7),
        )
    if backend == "openai":
        from app.llm.openai import OpenAILLM

        return OpenAILLM(
            api_key=kwargs.get("api_key", ""),
            model=kwargs.get("model") or "gpt-4o-mini",
            temperature=kwargs.get("temperature", 0.7),
        )
    raise ValueError(f"unknown LLM backend '{backend}'")


__all__ = ["LLMClient", "FakeLLM", "build_llm"]
