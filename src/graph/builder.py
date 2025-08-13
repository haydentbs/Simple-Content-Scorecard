from typing import Any, Dict, List

from langgraph.graph import StateGraph, END

from src.metrics import METRICS
from src.graph.nodes import make_metric_node
from src.utils.schema import ScoreState


def make_graph():
    builder = StateGraph(ScoreState)

    metric_keys: List[str] = []
    for m in METRICS:
        key = m["key"]
        metric_keys.append(key)
        builder.add_node(key, make_metric_node(key, m["title"], m["instruction"]))

    if not metric_keys:
        raise ValueError("No metrics defined.")

    builder.set_entry_point(metric_keys[0])
    for i in range(len(metric_keys) - 1):
        builder.add_edge(metric_keys[i], metric_keys[i + 1])
    builder.add_edge(metric_keys[-1], END)

    return builder.compile()
