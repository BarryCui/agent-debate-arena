"""辩论 REST + WebSocket 路由。

- POST /api/debate          创建辩论，返回 debate_id
- WS   /ws/debate/{id}      流式推送辩论事件(节点级 updates)
- GET  /api/debate/{id}     取完整辩论记录(回看)
"""
from __future__ import annotations

from fastapi import APIRouter, WebSocket, WebSocketDisconnect

from ..graph.graph import build_graph
from ..schemas import DebateCreated, DebateRequest
from ..store import get_debate, new_debate, save_event, save_state

router = APIRouter()

_NAMES = {"proponent": "正方", "opponent": "反方",
          "fact_checker": "事实核查员", "judge": "裁判"}


@router.post("/api/debate", response_model=DebateCreated)
def create_debate(req: DebateRequest):
    did = new_debate(req.topic, req.max_rounds)
    return DebateCreated(debate_id=did, topic=req.topic, max_rounds=req.max_rounds)


async def _emit(ws: WebSocket, did: str, node: str, val: dict) -> None:
    """把一个节点的 update 转成 WebSocket 事件推送。"""
    for m in val.get("transcript", []) or []:
        speaker = m["speaker"]
        evt_start = {
            "type": "speaker_start",
            "data": {
                "speaker": speaker,
                "name": _NAMES.get(speaker, speaker),
                "round": m["round"],
                "citations": m.get("citations", []),
            },
        }
        evt_delta = {"type": "delta", "data": {"speaker": speaker, "content": m["content"]}}
        evt_end = {"type": "speaker_end", "data": {"speaker": speaker}}
        for e in (evt_start, evt_delta, evt_end):
            await ws.send_json(e)
            save_event(did, e)
    if val.get("fact_check"):
        e = {"type": "fact_check", "data": val["fact_check"]}
        await ws.send_json(e)
        save_event(did, e)
    if val.get("verdict"):
        e = {"type": "verdict", "data": val["verdict"]}
        await ws.send_json(e)
        save_event(did, e)
        save_state(did, {"verdict": val["verdict"]})


@router.websocket("/ws/debate/{debate_id}")
async def ws_debate(ws: WebSocket, debate_id: str):
    await ws.accept()
    debate = get_debate(debate_id)
    if not debate:
        await ws.send_json({"type": "error", "data": {"message": "debate not found"}})
        await ws.close()
        return

    init: dict = {
        "topic": debate["topic"],
        "stance_pro": f"支持：{debate['topic']}",
        "stance_con": f"反对：{debate['topic']}",
        "rounds": 0,
        "max_rounds": debate["max_rounds"],
        "transcript": [],
        "fact_check": None,
        "verdict": None,
    }
    graph = build_graph()
    try:
        async for ev in graph.astream(init, stream_mode="updates"):
            for node, val in ev.items():
                await _emit(ws, debate_id, node, val)
        await ws.send_json({"type": "done", "data": {}})
        save_event(debate_id, {"type": "done", "data": {}})
    except WebSocketDisconnect:
        return
    except Exception as e:  # noqa: BLE001
        await ws.send_json({"type": "error", "data": {"message": f"{type(e).__name__}: {e}"}})
    finally:
        await ws.close()


@router.get("/api/debate/{debate_id}")
def get_debate_route(debate_id: str):
    d = get_debate(debate_id)
    return d if d else {"error": "not found"}
