"""Remote provider clients are not part of this tree."""
from pathlib import Path


def test_remote_provider_modules_removed():
    llm = Path(__file__).resolve().parents[1] / "llm"
    for name in (
        "openai_provider.py",
        "anthropic_provider.py",
        "gemini_provider.py",
        "deepseek_provider.py",
        "xai_provider.py",
        "litellm_provider.py",
    ):
        assert not (llm / name).exists()
