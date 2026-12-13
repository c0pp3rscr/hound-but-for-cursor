"""Local token estimates. No provider tokenizer and no network."""
from __future__ import annotations


class TokenCounter:
    """Approximate token counts from text length. Never calls a model API."""

    def count(self, text: str, provider: str = "", model: str = "") -> int:
        if not text:
            return 0
        return max(1, len(text) // 4)

    def get_diagnostics(self) -> dict[str, object]:
        return {
            "mode": "local",
            "tiktoken_available": False,
            "anthropic_available": False,
        }


_counter = TokenCounter()


def get_token_counter() -> TokenCounter:
    return _counter


def count_tokens(text: str, provider: str, model: str) -> int:
    return _counter.count(text or "", provider, model)


def get_diagnostics() -> dict[str, object]:
    return _counter.get_diagnostics()
