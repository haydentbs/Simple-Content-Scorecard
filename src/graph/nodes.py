from src.agents.factory import make_metric_agent, make_summary_agent, make_metric_critic_agent, make_summary_critic_agent
from src.utils.schema import ScoreState


def make_metric_eval_node(metric_key: str, title: str, instruction: str):
    """Create a metric evaluation node that produces initial scores."""
    agent_fn = make_metric_agent(title, instruction)

    def node(state: ScoreState, _k=metric_key) -> ScoreState:
        # Initialize iteration counter if not present
        if "iterations" not in state:
            state["iterations"] = {}
        if _k not in state["iterations"]:
            state["iterations"][_k] = 0
        
        # Initialize current_evaluations if not present
        if "current_evaluations" not in state:
            state["current_evaluations"] = {}
        
        # Check if we have feedback from a critic to incorporate
        current_iteration = state["iterations"].get(_k, 0)
        if current_iteration > 0:
            # This is a revision, so we need to get feedback from the critic
            # For now, we'll just re-evaluate, but in a more sophisticated version
            # we could pass the critic feedback to the agent
            pass
        
        # Get the evaluation result
        result = agent_fn(state["content"])
        state["current_evaluations"][_k] = result
        
        return state

    return node


def make_metric_critic_node(metric_key: str, title: str, instruction: str):
    """Create a metric critic node that reviews evaluations and decides whether to continue or move to next metric."""
    critic_fn = make_metric_critic_agent(title, instruction)

    def node(state: ScoreState, _k=metric_key) -> ScoreState:
        # Get current evaluation
        current_eval = state["current_evaluations"].get(_k, {})
        
        # Get critic feedback
        critic_result = critic_fn(state["content"], current_eval)
        
        # Check if we should continue iterating or move to next metric
        if critic_result.get("verdict") == "approve" or state["iterations"].get(_k, 0) >= 2:
            # Finalize this metric and move to next
            state["scores"][_k] = current_eval
            state["iterations"][_k] = 0  # Reset for potential future use
            return state
        else:
            # Continue iterating
            state["iterations"][_k] = state["iterations"].get(_k, 0) + 1
            return state

    return node


def make_summary_eval_node():
    """Create a summary evaluation node that produces initial summary."""
    agent_fn = make_summary_agent()

    def node(state: ScoreState) -> ScoreState:
        # Initialize iteration counter if not present
        if "iterations" not in state:
            state["iterations"] = {}
        if "summary" not in state["iterations"]:
            state["iterations"]["summary"] = 0
        
        # Initialize current_evaluations if not present
        if "current_evaluations" not in state:
            state["current_evaluations"] = {}
        
        # Check if we have feedback from a critic to incorporate
        current_iteration = state["iterations"].get("summary", 0)
        if current_iteration > 0:
            # This is a revision, so we need to get feedback from the critic
            # For now, we'll just re-evaluate, but in a more sophisticated version
            # we could pass the critic feedback to the agent
            pass
        
        # Get the summary result
        result = agent_fn(state.get("content", ""), state.get("scores", {}))
        state["current_evaluations"]["summary"] = result
        
        return state

    return node


def make_summary_critic_node():
    """Create a summary critic node that reviews summaries and decides whether to continue or finalize."""
    critic_fn = make_summary_critic_agent()

    def node(state: ScoreState) -> ScoreState:
        # Get current summary
        current_summary = state["current_evaluations"].get("summary", "")
        
        # Get critic feedback
        critic_result = critic_fn(state.get("content", ""), state.get("scores", {}), current_summary)
        
        # Check if we should continue iterating or finalize
        if critic_result.get("verdict") == "approve" or state["iterations"].get("summary", 0) >= 2:
            # Finalize summary
            state["summary"] = current_summary
            state["iterations"]["summary"] = 0  # Reset for potential future use
            return state
        else:
            # Continue iterating
            state["iterations"]["summary"] = state["iterations"].get("summary", 0) + 1
            return state

    return node
