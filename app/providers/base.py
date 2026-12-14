from abc import ABC, abstractmethod
from typing import Any


class LLMProvider(ABC):
    @abstractmethod
    def generate(self, prompt: str, context: dict[str, Any] | None = None) -> dict[str, Any]:
        """Generate a validated provider response."""
