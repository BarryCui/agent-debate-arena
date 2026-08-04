"""CLI 跑通完整辩论。

用法(在 backend 目录下):
    .venv/Scripts/python tests/debate_cli.py "议题" [max_rounds]
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
sys.stderr.reconfigure(encoding="utf-8", errors="replace")
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.graph.graph import build_graph  # noqa: E402


def main():
    topic = sys.argv[1] if len(sys.argv) > 1 else "我该不该裸辞创业"
    max_rounds = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    init: dict = {
        "topic": topic,
        "stance_pro": f"支持：{topic}",
        "stance_con": f"反对：{topic}",
        "rounds": 0,
        "max_rounds": max_rounds,
        "transcript": [],
        "fact_check": None,
        "verdict": None,
    }
    graph = build_graph()
    for ev in graph.stream(init, stream_mode="updates"):
        for node, val in ev.items():
            print(f"\n========== {node} ==========")
            for m in val.get("transcript", []) or []:
                who = {"proponent": "正方", "opponent": "反方"}.get(m["speaker"], m["speaker"])
                print(f"[{who} R{m['round']}] {m['content']}")
                if m.get("citations"):
                    print("  引用:", m["citations"])
            if val.get("fact_check"):
                print("[事实核查]", val["fact_check"]["content"])
            if val.get("verdict"):
                print("[裁决]", json.dumps(val["verdict"], ensure_ascii=False, indent=2))
    print("\n========== 辩论结束 ==========")


if __name__ == "__main__":
    main()
