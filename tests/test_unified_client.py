"""UnifiedLLMClient accepts the host and rejects remote model providers."""

import unittest

from llm.unified_client import UnifiedLLMClient


class TestUnifiedClient(unittest.TestCase):
    def test_rejects_openai_provider(self):
        cfg = {"models": {"reporting": {"provider": "openai", "model": "x"}}}
        with self.assertRaises(ValueError):
            UnifiedLLMClient(cfg, profile="reporting")

    def test_rejects_other_remote_providers(self):
        for name in ("gemini", "anthropic", "xai", "deepseek", "litellm"):
            cfg = {"models": {"reporting": {"provider": name, "model": "x"}}}
            with self.assertRaises(ValueError):
                UnifiedLLMClient(cfg, profile="reporting")


if __name__ == "__main__":
    unittest.main()
