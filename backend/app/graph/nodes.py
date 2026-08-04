"""辩论图节点函数。

辩手 / 核查员为带角色 system prompt 的单轮 LLM 调用；裁判解析 JSON 裁决。
"""
from __future__ import annotations

import json
import re

from ..llm.client import get_llm
from .prompts import FACT_CHECKER_SYS, JUDGE_SYS, OPPONENT_SYS, PROPONENT_SYS
from .state import DebateState

_THINK_RE = re.compile(r"<think>.*?</think>", re.DOTALL)


def strip_think(text: str) -> str:
    """去除 MiniMax-M3 的 <think>...</think> 推理标签。"""
    return _THINK_RE.sub("", text or "").strip()


def _llm_reply(sys_prompt: str, user_msg: str, temperature: float = 0.7) -> str:
    """带 system prompt 的单轮 LLM 调用，返回清洗后的文本。"""
    llm = get_llm(temperature=temperature, streaming=False)
    resp = llm.invoke([
        {"role": "system", "content": sys_prompt},
        {"role": "user", "content": user_msg},
    ])
    return strip_think(resp.content)


def _last_speech(state: DebateState, me: str) -> str:
    for m in reversed(state.get("transcript", [])):
        if m["speaker"] != me:
            return m["content"]
    return ""


def _format_transcript(state: DebateState) -> str:
    names = {"proponent": "正方", "opponent": "反方"}
    lines = []
    for m in state.get("transcript", []):
        who = names.get(m["speaker"], m["speaker"])
        lines.append(f"[{who} 第{m['round']}轮] {m['content']}")
    return "\n\n".join(lines)


def proponent_node(state: DebateState):
    opp = _last_speech(state, "proponent")
    if opp:
        msg = (f"议题：{state['topic']}\n你的立场（正方）：{state['stance_pro']}\n"
               f"反方上一轮发言：\n{opp}\n\n请反驳反方，并给出你这轮的正方论点。")
    else:
        msg = (f"议题：{state['topic']}\n你的立场（正方）：{state['stance_pro']}\n"
               f"你是开场。请给出正方核心论点。")
    content = _llm_reply(PROPONENT_SYS, msg, temperature=0.7)
    return {
        "transcript": [{
            "speaker": "proponent", "content": content,
            "round": state["rounds"] + 1, "citations": [],
        }],
        "rounds": state["rounds"] + 1,
    }


def opponent_node(state: DebateState):
    pro = _last_speech(state, "opponent")
    msg = (f"议题：{state['topic']}\n你的立场（反方）：{state['stance_con']}\n"
           f"正方上一轮发言：\n{pro}\n\n请反驳正方，并给出你这轮的反方论点。")
    content = _llm_reply(OPPONENT_SYS, msg, temperature=0.7)
    return {
        "transcript": [{
            "speaker": "opponent", "content": content,
            "round": state["rounds"], "citations": [],
        }],
    }


def fact_checker_node(state: DebateState):
    msg = (f"议题：{state['topic']}\n以下是完整辩论记录，请核查其中的关键事实主张：\n\n"
           f"{_format_transcript(state)}")
    content = _llm_reply(FACT_CHECKER_SYS, msg, temperature=0.3)
    return {"fact_check": {"content": content}}


def _parse_verdict(text: str) -> dict:
    text = strip_think(text)
    m = re.search(r"\{.*\}", text, re.DOTALL)
    fallback = {"winner": "tie", "confidence": 0, "pro_points": [],
                "con_points": [], "risks": [], "advice": text[:200]}
    if not m:
        return fallback
    try:
        return json.loads(m.group(0))
    except Exception:  # noqa: BLE001
        fallback["advice"] = m.group(0)[:200]
        return fallback


def judge_node(state: DebateState):
    fc = (state.get("fact_check") or {}).get("content", "无")
    msg = (f"议题：{state['topic']}\n\n辩论记录：\n{_format_transcript(state)}\n\n"
           f"事实核查结果：\n{fc}\n\n请给出最终裁决(严格输出 JSON)。")
    content = _llm_reply(JUDGE_SYS, msg, temperature=0.2)
    return {"verdict": _parse_verdict(content)}
