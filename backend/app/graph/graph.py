"""辩论主图编排。

流转: entry -> proponent -> opponent
    -> (rounds < max_rounds ? proponent : fact_checker)
    -> fact_checker -> judge -> END

checkpointer 可选(LangGraph 原生持久化/回放); MVP 默认 None，靠 store 存最终结果。
"""
from __future__ import annotations

from langgraph.graph import END, StateGraph

from .nodes import fact_checker_node, judge_node, opponent_node, proponent_node
from .state import DebateState


def _route_after_opponent(state: DebateState) -> str:
    return "proponent" if state["rounds"] < state["max_rounds"] else "fact_checker"


def build_graph(checkpointer=None):
    g = StateGraph(DebateState)
    g.add_node("proponent", proponent_node)
    g.add_node("opponent", opponent_node)
    g.add_node("fact_checker", fact_checker_node)
    g.add_node("judge", judge_node)
    g.set_entry_point("proponent")
    g.add_edge("proponent", "opponent")
    g.add_conditional_edges(
        "opponent",
        _route_after_opponent,
        {"proponent": "proponent", "fact_checker": "fact_checker"},
    )
    g.add_edge("fact_checker", "judge")
    g.add_edge("judge", END)
    return g.compile(checkpointer=checkpointer)
