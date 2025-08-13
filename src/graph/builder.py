from typing import List, Optional, Any

from langgraph.graph import StateGraph, END

from src.graph.nodes import make_metric_eval_node, make_metric_critic_node, make_summary_eval_node, make_summary_critic_node
from src.graph.spec import GRAPH_SPEC, GraphSpec
from src.utils.schema import ScoreState


def make_graph(spec: GraphSpec = GRAPH_SPEC, checkpointer: Optional[Any] = None):
    builder = StateGraph(ScoreState)

    # Add all nodes
    for n in spec.get("nodes", []):
        key = n["key"]
        if key.endswith("_eval"):
            if key == "summary_eval":
                builder.add_node(key, make_summary_eval_node())
            else:
                metric_key = key.replace("_eval", "")
                builder.add_node(key, make_metric_eval_node(metric_key, n["title"], n["instruction"]))
        elif key.endswith("_critic"):
            if key == "summary_critic":
                builder.add_node(key, make_summary_critic_node())
            else:
                metric_key = key.replace("_critic", "")
                builder.add_node(key, make_metric_critic_node(metric_key, n["title"], n["instruction"]))

    # Set entry point
    entry = spec.get("entry") or "clarity_eval"
    builder.set_entry_point(entry)

    # Add conditional edges for the critic loops
    # Each metric evaluation -> critic -> either back to evaluation or to next metric
    metric_pairs = [
        ("clarity", "audience"),
        ("audience", "structure"), 
        ("structure", "credibility"),
        ("credibility", "tone"),
        ("tone", "summary")
    ]
    
    for current_metric, next_metric in metric_pairs:
        eval_key = f"{current_metric}_eval"
        critic_key = f"{current_metric}_critic"
        next_eval_key = f"{next_metric}_eval"
        
        # Evaluation to critic
        builder.add_edge(eval_key, critic_key)
        
        # Critic to either next evaluation (if continuing) or next metric
        def route_critic(state: ScoreState, current=current_metric, next_eval=next_eval_key):
            # If approved or max iterations reached, move to next metric
            if (state.get("current_evaluations", {}).get(current, {}).get("verdict") == "approve" or 
                state.get("iterations", {}).get(current, 0) >= 2):
                return next_eval
            else:
                # Continue iterating
                return f"{current}_eval"
        
        builder.add_conditional_edges(critic_key, route_critic)
    
    # Summary evaluation -> critic -> either back to evaluation or END
    builder.add_edge("summary_eval", "summary_critic")
    
    def route_summary_critic(state: ScoreState):
        # If approved or max iterations reached, end
        if (state.get("current_evaluations", {}).get("summary", {}).get("verdict") == "approve" or 
            state.get("iterations", {}).get("summary", 0) >= 2):
            return END
        else:
            # Continue iterating
            return "summary_eval"
    
    builder.add_conditional_edges("summary_critic", route_summary_critic)

    if checkpointer is not None:
        return builder.compile(checkpointer=checkpointer)
    return builder.compile()
