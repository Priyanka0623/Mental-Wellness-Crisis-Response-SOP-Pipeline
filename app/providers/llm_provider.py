from typing import Any
import os

from app.providers.base import LLMProvider


class RealLLMProvider(LLMProvider):
    """OpenAI-compatible provider adapter.

    It intentionally does not depend on an SDK at import time. API credentials
    are read from the environment and network calls can be added through the
    generate method without changing the pipeline.
    """

    def generate(self, prompt: str, context: dict[str, Any] | None = None) -> dict[str, Any]:
        api_key = os.getenv("LLM_API_KEY")
        if not api_key:
            raise RuntimeError("Real provider requires LLM_API_KEY")
        raise RuntimeError(
            "The real provider SDK is not configured with a network endpoint in this offline-safe build"
        )
