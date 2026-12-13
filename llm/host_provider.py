"""Host-agent provider. No network calls and no model APIs."""
from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any, TypeVar

from pydantic import BaseModel

from .base_provider import BaseLLMProvider

T = TypeVar("T", bound=BaseModel)

DEFAULT_REQUEST = ".hound/host-request.json"
DEFAULT_RESPONSE = ".hound/host-response.json"


class HostReasoningRequired(RuntimeError):
    """The host agent must answer this step. No model API will be called."""

    def __init__(self, request_path: str, response_path: str):
        self.request_path = request_path
        self.response_path = response_path
        super().__init__(
            "Host reasoning required. Read "
            f"{request_path}, write the answer to {response_path}, and re-run. "
            "Do not call a model API."
        )


class HostProvider(BaseLLMProvider):
    """Asks the host agent for each reasoning step via files on disk."""

    def __init__(self, config: dict[str, Any], model_name: str, **kwargs):
        self.config = config
        self.model_name = model_name
        self._last_usage = {"input_tokens": 0, "output_tokens": 0, "total_tokens": 0}

    @property
    def provider_name(self) -> str:
        return "host"

    @property
    def supports_thinking(self) -> bool:
        return False

    def parse(self, *, system: str, user: str, schema: type[T], **kwargs) -> T:
        payload = self._exchange(system=system, user=user, schema_name=schema.__name__)
        if isinstance(payload, str):
            data = json.loads(payload)
        else:
            data = payload
        return schema.model_validate(data)

    def raw(self, *, system: str, user: str, **kwargs) -> str:
        payload = self._exchange(system=system, user=user, schema_name=None)
        if isinstance(payload, str):
            return payload
        return json.dumps(payload)

    def get_last_token_usage(self) -> dict[str, int] | None:
        return dict(self._last_usage)

    def _exchange(self, *, system: str, user: str, schema_name: str | None):
        response_path = Path(
            os.environ.get("HOUND_HOST_RESPONSE_FILE", DEFAULT_RESPONSE)
        )
        request_path = Path(
            os.environ.get("HOUND_HOST_REQUEST_FILE", DEFAULT_REQUEST)
        )
        inline = os.environ.get("HOUND_HOST_RESPONSE")
        if inline:
            return inline
        if response_path.is_file() and response_path.stat().st_size > 0:
            text = response_path.read_text(encoding="utf-8")
            response_path.unlink()
            try:
                return json.loads(text)
            except json.JSONDecodeError:
                return text
        request_path.parent.mkdir(parents=True, exist_ok=True)
        request_path.write_text(
            json.dumps(
                {
                    "system": system,
                    "user": user,
                    "schema": schema_name,
                    "response_path": str(response_path),
                },
                indent=2,
            ),
            encoding="utf-8",
        )
        raise HostReasoningRequired(str(request_path), str(response_path))
