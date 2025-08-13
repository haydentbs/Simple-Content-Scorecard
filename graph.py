from typing import Any, Dict

from src.graph.builder import make_graph
from src.utils.schema import ScoreState


graph = make_graph()


def run(content: str) -> Dict[str, Any]:
    initial: ScoreState = {"content": content, "scores": {}}
    final_state = graph.invoke(initial)
    scores = [v.get("score", 0) for v in final_state.get("scores", {}).values()]
    average = round(sum(scores) / len(scores), 2) if scores else 0.0
    return {"scores": final_state["scores"], "average": average}
