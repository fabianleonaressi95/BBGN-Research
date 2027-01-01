"""Small OpenAI-compatible Groq client using only the Python standard library.

The API key is read at runtime from GROQ_API_KEY and is never persisted.
"""
from __future__ import annotations

import json
import os
import urllib.error
import urllib.request
from typing import Any


class GroqConfigurationError(RuntimeError):
    """Raised when the Groq client is not configured."""


class GroqAPIError(RuntimeError):
    """Raised when Groq returns an unsuccessful or malformed response."""


class GroqClient:
    def __init__(
        self,
        api_key: str | None = None,
        model: str | None = None,
        base_url: str = "https://api.groq.com/openai/v1",
        timeout: float = 30.0,
    ) -> None:
        self.api_key = api_key or os.getenv("GROQ_API_KEY")
        self.model = model or os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        if not self.api_key:
            raise GroqConfigurationError(
                "GROQ_API_KEY is not set; configure it as an environment variable or GitHub Actions secret."
            )

    def chat_completion(
        self,
        messages: list[dict[str, str]],
        *,
        temperature: float = 0.0,
        max_tokens: int = 512,
    ) -> dict[str, Any]:
        if not messages:
            raise ValueError("messages must contain at least one message")
        payload = {
            "model": self.model,
            "messages": messages,
            "temperature": temperature,
            "max_tokens": max_tokens,
        }
        request = urllib.request.Request(
            f"{self.base_url}/chat/completions",
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(request, timeout=self.timeout) as response:
                result = json.loads(response.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            # Do not include response bodies or request headers: either could contain secrets.
            raise GroqAPIError(f"Groq API returned HTTP {exc.code}") from None
        except urllib.error.URLError as exc:
            raise GroqAPIError(f"Could not reach Groq API: {exc.reason}") from None
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise GroqAPIError("Groq API returned invalid JSON") from None

        try:
            content = result["choices"][0]["message"]["content"]
        except (KeyError, IndexError, TypeError):
            raise GroqAPIError("Groq API response did not contain a chat completion") from None
        if not isinstance(content, str):
            raise GroqAPIError("Groq API completion content was not text")
        return result

    def ask(self, prompt: str, *, system: str | None = None) -> str:
        messages: list[dict[str, str]] = []
        if system:
            messages.append({"role": "system", "content": system})
        messages.append({"role": "user", "content": prompt})
        result = self.chat_completion(messages)
        return result["choices"][0]["message"]["content"]
