from pathlib import Path
import os
import yaml


ROOT = Path(__file__).resolve().parent.parent


def load_settings() -> dict:
    path = ROOT / "config" / "settings.yaml"
    if not path.exists():
        return {}
    with path.open("r", encoding="utf-8") as handle:
        return yaml.safe_load(handle) or {}


def get_provider_name(cli_provider: str | None = None) -> str:
    if cli_provider:
        return cli_provider.lower()
    env_name = os.getenv("LLM_PROVIDER", "").lower()
    if env_name:
        return env_name
    return str(load_settings().get("provider", {}).get("default", "mock")).lower()
