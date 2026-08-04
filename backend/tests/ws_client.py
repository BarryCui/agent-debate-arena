"""WebSocket 客户端测试：连 /ws/debate/{id} 收事件并打印。

用法(在 backend 目录下):
    .venv/Scripts/python tests/ws_client.py <debate_id>
"""
from __future__ import annotations

import asyncio
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import websockets  # noqa: E402


async def main(did: str):
    uri = f"ws://127.0.0.1:8000/ws/debate/{did}"
    print(f"[ws] connecting {uri}")
    async with websockets.connect(uri) as ws:
        async for raw in ws:
            ev = json.loads(raw)
            t = ev["type"]
            if t == "speaker_start":
                d = ev["data"]
                print(f"\n--- {d['name']} 第{d['round']}轮 (引用 {len(d['citations'])} 条) ---")
            elif t == "delta":
                print(ev["data"]["content"])
            elif t == "fact_check":
                print("\n[事实核查]", ev["data"]["content"][:400], "...")
            elif t == "verdict":
                print("\n[裁决]", json.dumps(ev["data"], ensure_ascii=False, indent=2))
            elif t == "done":
                print("\n[done] 辩论结束")
                break
            elif t == "error":
                print("[error]", ev["data"])
                break


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法: python tests/ws_client.py <debate_id>")
        sys.exit(1)
    asyncio.run(main(sys.argv[1]))
