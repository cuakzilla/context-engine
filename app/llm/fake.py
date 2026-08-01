"""Deterministic LLM for tests and offline runs.

By default it returns a fixed, constraint-respecting string. Tests that need
specific behaviour (an over-length response, a missing hashtag) pass a
`responder` callable that receives the system and user prompts and returns
whatever the test needs. This keeps the engine and validation testable without
any provider.
"""

from __future__ import annotations

from typing import Callable

from app.llm.base import LLMClient


class FakeLLM(LLMClient):
    def __init__(
        self,
        default_text: str = "Buenas noticias — conoce más y contáctanos hoy. #novedad #local",
        responder: Callable[[str, str], str] | None = None,
    ) -> None:
        self.default_text = default_text
        self.responder = responder
        self.calls: list[tuple[str, str]] = []

    def complete(self, system: str, user: str) -> str:
        self.calls.append((system, user))
        if self.responder is not None:
            return self.responder(system, user)
        return self.default_text
