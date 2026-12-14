from app.providers.mock_provider import MockProvider
from app.providers import create_provider


def test_mock_repeatability():
    provider = MockProvider()
    first = provider.repeatable_key("test", {"marker": "SC001"})
    second = provider.repeatable_key("test", {"marker": "SC001"})
    assert first == second


def test_mock_failure_probe():
    provider = MockProvider()
    try:
        provider.generate("test", {"marker": "fail"})
    except RuntimeError as exc:
        assert "mock provider failure" in str(exc)
    else:
        raise AssertionError("Mock failure probe did not raise")


def test_provider_factory():
    assert create_provider("mock").__class__.__name__ == "MockProvider"
