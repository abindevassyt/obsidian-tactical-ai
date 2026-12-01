import json
from typing import TypeVar

import httpx
from pydantic import BaseModel

from src.config import settings

T = TypeVar("T", bound=BaseModel)


async def generate_structured_with_gemini(
    system_prompt: str,
    user_payload: str,
    schema_cls: type[T],
) -> T | None:
    """
    Optional Gemini structured JSON generation when GEMINI_API_KEY is configured.
    Returns None when offline or if the API call fails so deterministic grounded synthesis runs.
    """
    if not settings.gemini_api_key:
        return None

    url = (
        "https://generativelanguage.googleapis.com/v1beta/models/"
        f"gemini-2.5-flash:generateContent?key={settings.gemini_api_key}"
    )
    body = {
        "system_instruction": {"parts": [{"text": system_prompt}]},
        "contents": [{"role": "user", "parts": [{"text": user_payload}]}],
        "generationConfig": {
            "responseMimeType": "application/json",
            "temperature": 0.1,
        },
    }
    try:
        async with httpx.AsyncClient(timeout=20.0) as client:
            resp = await client.post(url, json=body)
            if resp.status_code != 200:
                return None
            text = resp.json()["candidates"][0]["content"]["parts"][0]["text"]
            return schema_cls.model_validate(json.loads(text))
    except Exception:
        return None
