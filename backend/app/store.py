"""辩论记录内存存储(MVP)。

存 debate_id -> {topic, max_rounds, state, events}，供 WebSocket 回看。
后续可换 SqliteSaver/checkpointer 持久化，接口不变。
"""
from __future__ import annotations

import uuid
from threading import Lock

_lock = Lock()
_store: dict[str, dict] = {}


def new_debate(topic: str, max_rounds: int) -> str:
    did = uuid.uuid4().hex[:12]
    with _lock:
        _store[did] = {
            "debate_id": did,
            "topic": topic,
            "max_rounds": max_rounds,
            "state": None,
            "events": [],
        }
    return did


def save_event(debate_id: str, event: dict) -> None:
    with _lock:
        if debate_id in _store:
            _store[debate_id]["events"].append(event)


def save_state(debate_id: str, state: dict) -> None:
    with _lock:
        if debate_id in _store:
            _store[debate_id]["state"] = state


def get_debate(debate_id: str) -> dict | None:
    with _lock:
        return _store.get(debate_id)
