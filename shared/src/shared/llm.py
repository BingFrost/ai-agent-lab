import os
from typing import Any

from langchain_openai import ChatOpenAI

from shared.config import require_env


def get_chat_model(
    model: str | None = None,
    temperature: float = 0.0,
    **kwargs: Any,
) -> ChatOpenAI:
    return ChatOpenAI(
        model=model or os.getenv("OPENAI_MODEL", "deepseek-flash"),
        api_key=require_env("OPENAI_API_KEY"),
        base_url=os.getenv("OPENAI_BASE_URL") or None,
        temperature=temperature,
        **kwargs,
    )
