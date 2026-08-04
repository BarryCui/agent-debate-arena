"""请求/响应与 WebSocket 事件模型。"""
from __future__ import annotations

from typing import Any, Literal

from pydantic import BaseModel, Field


class DebateRequest(BaseModel):
    topic: str = Field(..., description="辩论议题，如：我该不该裸辞创业")
    max_rounds: int = Field(3, ge=1, le=10, description="正反方交替轮数")
    model: str | None = Field(None, description="覆盖默认 LLM_MODEL")


class DebateCreated(BaseModel):
    debate_id: str
    topic: str
    max_rounds: int


# WebSocket 事件类型
EventType = Literal[
    "speaker_start",   # 某方开始发言
    "delta",           # 发言 token 增量
    "tool_call",       # ReAct 调用搜索工具
    "tool_result",     # 搜索结果
    "speaker_end",     # 发言结束
    "fact_check",      # 事实核查结果
    "verdict",         # 裁判裁决
    "done",            # 整场结束
    "error",           # 错误
]


class WSEvent(BaseModel):
    type: EventType
    data: dict[str, Any] = {}
