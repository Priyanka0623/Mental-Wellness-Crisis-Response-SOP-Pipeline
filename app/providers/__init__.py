from app.providers.base import LLMProvider
from app.providers.mock_provider import MockProvider
from app.providers.llm_provider import RealLLMProvider


def create_provider(name: str) -> LLMProvider:
    if name.lower() == "mock":
        return MockProvider()
    if name.lower() == "real":
        return RealLLMProvider()
    raise ValueError(f"Unsupported provider: {name}")
