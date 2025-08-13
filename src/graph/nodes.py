from src.agents.factory import make_metric_agent, make_summary_agent
from src.utils.schema import ScoreState


def make_metric_node(metric_key: str, title: str, instruction: str):
    agent_fn = make_metric_agent(title, instruction)

    def node(state: ScoreState, _k=metric_key) -> ScoreState:
        result = agent_fn(state["content"])
        state.setdefault("scores", {})[_k] = result
        return state

    return node


def make_summary_node():
    agent_fn = make_summary_agent()

    def node(state: ScoreState) -> ScoreState:
        summary_text = agent_fn(state.get("content", ""), state.get("scores", {}))
        state["summary"] = summary_text
        return state

    return node
