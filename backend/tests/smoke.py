"""冒烟测试：LLM 连通。

用法(在 backend 目录下)：
    .venv/Scripts/python tests/smoke.py
"""
from __future__ import annotations

import sys
from pathlib import Path

# Windows 控制台默认 GBK，多语言字符会崩，统一 utf-8
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
sys.stderr.reconfigure(encoding="utf-8", errors="replace")

# 让 tests/ 能 import 到 backend/app
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.config import settings  # noqa: E402
from app.llm.client import get_llm  # noqa: E402


def test_llm() -> bool:
    print(f"[llm] model={settings.llm_model} base_url={settings.llm_base_url} "
          f"key={'yes' if settings.llm_api_key else 'NO'}")
    llm = get_llm(temperature=0.5, streaming=False)
    try:
        resp = llm.invoke("用一句话介绍你自己")
        print(f"[llm] OK: {resp.content[:120]}")
        return True
    except Exception as e:  # noqa: BLE001
        print(f"[llm] FAIL: {type(e).__name__}: {e}")
        return False


if __name__ == "__main__":
    ok = test_llm()
    print(f"\n=== result: llm={'OK' if ok else 'FAIL'} ===")
    sys.exit(0 if ok else 1)
