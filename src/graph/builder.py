from typing import List, Optional, Any

from langgraph.graph import StateGraph, END

from src.graph.nodes import (
	make_metric_node,
	make_summary_node,
	make_top3actions_node,
	make_parallel_metrics_node,
	make_join_node,
)
from src.graph.spec import GRAPH_SPEC, GraphSpec
from src.utils.schema import ScoreState


def make_graph(spec: GraphSpec = GRAPH_SPEC, checkpointer: Optional[Any] = None):
	builder = StateGraph(ScoreState)

	node_keys: List[str] = []
	for n in spec.get("nodes", []):
		key = n["key"]
		node_keys.append(key)
		if key == "summary":
			builder.add_node(key, make_summary_node())
		elif key == "top3actions":
			builder.add_node(key, make_top3actions_node())
		elif key == "parallel_metrics":
			builder.add_node(key, make_parallel_metrics_node())
		elif key == "join":
			builder.add_node(key, make_join_node())
		else:
			builder.add_node(key, make_metric_node(key, n["title"], n["instruction"]))

	if not node_keys:
		raise ValueError("GraphSpec has no nodes.")

	entry = spec.get("entry") or node_keys[0]
	builder.set_entry_point(entry)

	# Wire edges exactly as specified in spec (supports fan-out and fan-in)
	edges = spec.get("edges", [])
	if not edges:
		# Default to linear order of node_keys ending at END
		for i in range(len(node_keys) - 1):
			builder.add_edge(node_keys[i], node_keys[i + 1])
		builder.add_edge(node_keys[-1], END)
	else:
		for e in edges:
			source = e["source"]
			target = e["target"]
			if target == "END":
				builder.add_edge(source, END)
			else:
				builder.add_edge(source, target)

	if checkpointer is not None:
		return builder.compile(checkpointer=checkpointer)
	return builder.compile()
