"""The skill path must not construct a remote model client."""
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CLIENT = (ROOT / "llm" / "unified_client.py").read_text(encoding="utf-8")
HOST = (ROOT / "llm" / "host_provider.py").read_text(encoding="utf-8")


def test_unified_client_does_not_import_remote_providers():
    for banned in (
        "openai_provider",
        "anthropic_provider",
        "gemini_provider",
        "deepseek_provider",
        "litellm_provider",
        "xai_provider",
    ):
        assert banned not in CLIENT


def test_host_provider_makes_no_network_call():
    for banned in ("requests", "httpx", "openai", "anthropic", "urllib", "socket"):
        assert banned not in HOST


def test_skill_forbids_api_keys():
    skill = (ROOT / "skills" / "hound" / "SKILL.md").read_text(encoding="utf-8")
    assert "Never call OpenAI" in skill
    assert "API key" in skill
