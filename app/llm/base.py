"""LLM client abstraction.

The engine depends on this interface, never on a provider. A deterministic fake
satisfies it for tests (no key, no network); real backends satisfy it for
running. Swapping providers is one class.
"""

from __future__ import annotations

from abc import ABC, abstractmethod


class LLMClient(ABC):
    @abstractmethod
    def complete(self, system: str, user: str) -> str:
        """Return the model's text response to a system + user prompt."""
        raise NotImplementedError
