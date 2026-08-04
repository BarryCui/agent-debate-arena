"""辩论图状态定义。"""
from __future__ import annotations

from operator import add
from typing import Annotated, TypedDict


class SpeechMessage(TypedDict):
    speaker: str        # proponent | opponent | fact_checker | judge
    content: str
    round: int
    citations: list[str]


class DebateState(TypedDict):
    topic: str
    stance_pro: str
    stance_con: str
    rounds: int                 # 已完成的正方发言次数(=已交锋轮数)
    max_rounds: int
    transcript: Annotated[list[SpeechMessage], add]   # 累加 reducer
    fact_check: dict | None
    verdict: dict | None
