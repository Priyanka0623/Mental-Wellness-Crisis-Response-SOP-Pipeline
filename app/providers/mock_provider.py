from typing import Any
import json

from app.providers.base import LLMProvider


class MockProvider(LLMProvider):
    """Offline deterministic provider for repeatable assessments."""

    def generate(self, prompt: str, context: dict[str, Any] | None = None) -> dict[str, Any]:
        context = context or {}
        marker = context.get("marker", "generic")
        payload = {
            "provider": "mock",
            "marker": marker,
            "prompt": prompt,
            "structured": True,
            "deterministic": True,
        }
        if marker == "fail":
            raise RuntimeError("Deterministic mock provider failure")
        return payload

    def repeatable_key(self, prompt: str, context: dict[str, Any] | None = None) -> str:
        return json.dumps(self.generate(prompt, context), sort_keys=True)
