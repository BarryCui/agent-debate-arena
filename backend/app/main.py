"""FastAPI 入口。"""
from __future__ import annotations

from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .api import debates
from .config import assert_configured, settings


@asynccontextmanager
async def lifespan(_app: FastAPI):
    try:
        assert_configured()
        print(f"[boot] LLM={settings.llm_model} base_url={settings.llm_base_url} "
              f"region={settings.mmx_region}")
    except RuntimeError as e:
        print(f"[warn] 配置未就绪: {e}")
    yield


app = FastAPI(title="Agent Debate Arena", version="0.1.0", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(debates.router)


@app.get("/health")
def health():
    return {
        "status": "ok",
        "model": settings.llm_model,
        "base_url": settings.llm_base_url,
        "key_configured": bool(settings.llm_api_key),
        "region": settings.mmx_region,
    }
