import json
from pathlib import Path


def test_source_registry_is_verifiable():
    path = Path("references/sources.json")
    sources = json.loads(path.read_text(encoding="utf-8"))
    assert len(sources) >= 3
    for source in sources:
        assert source["title"]
        assert source["organization"]
        assert source["url"].startswith("https://")
