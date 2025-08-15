from typing import Any, Dict

from langgraph.checkpoint.memory import MemorySaver
from src.graph.builder import make_graph
from src.graph.spec import generate_mermaid_diagram
from src.utils.schema import ScoreState


_local_checkpointer = MemorySaver()
# Local graph for CLI usage with in-memory threads
_local_graph = make_graph(checkpointer=_local_checkpointer)

# Export graph for LangGraph API/Studio without a custom checkpointer
app = make_graph()  # Exposed for Studio
graph = _local_graph  # Back-compat alias for local usage


def run(content: str) -> Dict[str, Any]:
    initial: ScoreState = {"content": content, "scores": {}}
    final_state = _local_graph.invoke(initial, config={"configurable": {"thread_id": "local"}})
    scores = [v.get("score", 0) for v in final_state.get("scores", {}).values()]
    average = round(sum(scores) / len(scores), 2) if scores else 0.0
    return {
        "scores": final_state["scores"], 
        "average": average, 
        "top3actions": final_state.get("top3actions", ""),
        "summary": final_state.get("summary", "")
    }


def visualize() -> str:
    return generate_mermaid_diagram()
