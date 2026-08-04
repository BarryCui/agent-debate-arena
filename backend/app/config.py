"""应用配置：LLM(OpenAI 兼容) + 服务参数。

LLM 采用单一 OpenAI 兼容客户端，靠 LLM_BASE_URL 切换厂商
(MiniMax / OpenAI / DeepSeek / Ollama(/v1) 等)。
API key 优先 env，fallback 读 ~/.mmx/config.json(复用 mmx 已配)。
"""
from __future__ import annotations

import json
import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

MMX_CONFIG_PATH = Path.home() / ".mmx" / "config.json"


def _load_mmx_config() -> dict:
    """读取 ~/.mmx/config.json（复用 mmx 已配的 key/region）。"""
    try:
        if MMX_CONFIG_PATH.exists():
            return json.loads(MMX_CONFIG_PATH.read_text(encoding="utf-8"))
    except Exception:
        pass
    return {}


_MMX = _load_mmx_config()


@dataclass
class Settings:
    # ----- LLM (OpenAI 兼容) -----
    llm_base_url: str = os.getenv("LLM_BASE_URL", "https://api.minimaxi.com/v1")
    llm_api_key: str = os.getenv("LLM_API_KEY") or _MMX.get("api_key", "")
    llm_model: str = os.getenv("LLM_MODEL", "MiniMax-M3")
    # ----- 服务 -----
    host: str = os.getenv("HOST", "127.0.0.1")
    port: int = int(os.getenv("PORT", "8000"))
    # ----- mmx 信息性 -----
    mmx_region: str = _MMX.get("region", "")


settings = Settings()


def assert_configured() -> None:
    """启动时校验关键配置。缺 key 抛 RuntimeError。"""
    if not settings.llm_api_key:
        raise RuntimeError(
            "LLM_API_KEY 未配置：请在 .env 设置 LLM_API_KEY，"
            "或先 `mmx auth login` 写入 ~/.mmx/config.json"
        )
