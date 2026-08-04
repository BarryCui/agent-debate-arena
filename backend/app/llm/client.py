"""OpenAI 兼容 LLM 客户端工厂。

单一 ChatOpenAI 客户端，靠 base_url 切换厂商
(MiniMax / OpenAI / DeepSeek / Ollama(/v1) …)。
"""
from __future__ import annotations

from langchain_openai import ChatOpenAI

from ..config import settings


def get_llm(
    model: str | None = None,
    temperature: float = 0.7,
    streaming: bool = True,
    max_tokens: int | None = None,
    **kwargs,
) -> ChatOpenAI:
    """返回 OpenAI 兼容 ChatOpenAI 实例。"""
    params: dict = dict(
        model=model or settings.llm_model,
        api_key=settings.llm_api_key,
        base_url=settings.llm_base_url,
        temperature=temperature,
        streaming=streaming,
    )
    if max_tokens is not None:
        params["max_tokens"] = max_tokens
    params.update(kwargs)
    return ChatOpenAI(**params)
