"""The LiteLLM client is not part of this tree."""
from pathlib import Path


def test_litellm_provider_removed():
    root = Path(__file__).resolve().parents[1]
    assert not (root / "llm" / "litellm_provider.py").exists()
