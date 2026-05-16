"""Thin OpenAI-compatible client for the MiMo platform."""
from __future__ import annotations

import os
from dataclasses import dataclass, field
from typing import Any

import httpx
from dotenv import load_dotenv

load_dotenv()


@dataclass
class MiMoClient:
    api_key: str = field(default_factory=lambda: os.getenv("MIMO_API_KEY", ""))
    base_url: str = field(default_factory=lambda: os.getenv("MIMO_BASE_URL", "https://platform.xiaomimimo.com/v1"))
    model: str = field(default_factory=lambda: os.getenv("MIMO_MODEL_PRIMARY", "mimo-v2.5-pro"))
    timeout: float = 120.0

    def __post_init__(self) -> None:
        if not self.api_key:
            raise RuntimeError("MIMO_API_KEY is not set. Copy .env.example to .env and fill it in.")
        self._http = httpx.Client(
            base_url=self.base_url,
            headers={"Authorization": f"Bearer {self.api_key}"},
            timeout=self.timeout,
        )

    def chat(
        self,
        messages: list[dict[str, Any]],
        *,
        model: str | None = None,
        temperature: float = 0.2,
        max_tokens: int = 4096,
        tools: list[dict[str, Any]] | None = None,
    ) -> dict[str, Any]:
        payload: dict[str, Any] = {
            "model": model or self.model,
            "messages": messages,
            "temperature": temperature,
            "max_tokens": max_tokens,
        }
        if tools:
            payload["tools"] = tools
        r = self._http.post("/chat/completions", json=payload)
        r.raise_for_status()
        return r.json()

    def text(self, system: str, user: str, **kw: Any) -> str:
        resp = self.chat(
            [
                {"role": "system", "content": system},
                {"role": "user", "content": user},
            ],
            **kw,
        )
        return resp["choices"][0]["message"]["content"]

    def close(self) -> None:
        self._http.close()
