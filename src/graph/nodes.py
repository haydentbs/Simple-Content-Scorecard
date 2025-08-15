from src.agents.factory import make_metric_agent, make_summary_agent, make_top3actions_agent
from src.utils.schema import ScoreState


def make_metric_node(metric_key: str, title: str, instruction: str):
	agent_fn = make_metric_agent(title, instruction)

	def node(state: ScoreState, _k=metric_key) -> ScoreState:
		result = agent_fn(state["content"])
		# Return only the updated scores fragment; rely on reducer to merge
		return {"scores": {_k: result}}

	return node


def make_summary_node():
	agent_fn = make_summary_agent()

	def node(state: ScoreState) -> ScoreState:
		summary_text = agent_fn(state.get("content", ""), state.get("scores", {}))
		return {"summary": summary_text}

	return node


def make_top3actions_node():
	agent_fn = make_top3actions_agent()

	def node(state: ScoreState) -> ScoreState:
		actions = agent_fn(state.get("content", ""), state.get("scores", {}))
		return {"top3actions": actions}

	return node


def make_parallel_metrics_node():
	"""Coordination node to fan-out; returns no updates."""
	def node(state: ScoreState) -> ScoreState:
		return {}

	return node


def make_join_node():
	"""Join node to fan-in; returns no updates (acts as barrier)."""
	def node(state: ScoreState) -> ScoreState:
		return {}

	return node
