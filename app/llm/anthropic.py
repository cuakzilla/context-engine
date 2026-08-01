"""Anthropic backend (Messages API), via httpx — no SDK, explicit call."""

from __future__ import annotations

import httpx

from app.llm.base import LLMClient

URL = "https://api.anthropic.com/v1/messages"


class AnthropicLLM(LLMClient):
    def __init__(
        self,
        api_key: str,
        model: str = "claude-3-5-sonnet-latest",
        version: str = "2023-06-01",
        max_tokens: int = 1024,
        temperature: float = 0.7,
        timeout: float = 60.0,
    ) -> None:
        if not api_key:
            raise ValueError("ANTHROPIC_API_KEY is required for the Anthropic backend")
        self.api_key = api_key
        self.model = model
        self.version = version
        self.max_tokens = max_tokens
        self.temperature = temperature
        self.timeout = timeout

    def complete(self, system: str, user: str) -> str:
        resp = httpx.post(
            URL,
            headers={
                "x-api-key": self.api_key,
                "anthropic-version": self.version,
                "content-type": "application/json",
            },
            json={
                "model": self.model,
                "max_tokens": self.max_tokens,
                "temperature": self.temperature,
                "system": system,
                "messages": [{"role": "user", "content": user}],
            },
            timeout=self.timeout,
        )
        resp.raise_for_status()
        parts = resp.json().get("content", [])
        return "".join(p.get("text", "") for p in parts if p.get("type") == "text")
