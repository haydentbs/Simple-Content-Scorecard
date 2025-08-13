from typing import Any, Dict, Callable

from langgraph.prebuilt import create_react_agent
from langchain_core.messages import SystemMessage, HumanMessage

from src.utils.config import get_llm
from src.utils.parsing import parse_score_json, parse_critic_json
from src.utils.prompts import (
    build_metric_system_prompt,
    build_summary_system_prompt,
    build_metric_critic_system_prompt,
    build_summary_critic_system_prompt,
)


def make_metric_agent(metric_title: str, instruction: str) -> Callable[[str], Dict[str, Any]]:
    """Create a metric evaluation agent that produces scores and rationales."""
    llm = get_llm()
    agent = create_react_agent(llm, tools=[])
    system_preamble = build_metric_system_prompt(metric_title, instruction)

    def invoke(content: str) -> Dict[str, Any]:
        messages = [
            SystemMessage(content=system_preamble),
            HumanMessage(content=f"Content to evaluate:\n---\n{content}\n---"),
        ]
        result = agent.invoke({"messages": messages})
        final_messages = result.get("messages", [])
        text = final_messages[-1].content if final_messages else "{}"
        return parse_score_json(text)

    return invoke


def make_metric_critic_agent(metric_title: str, instruction: str) -> Callable[[str, Dict[str, Any]], Dict[str, Any]]:
    """Create a metric critic agent that reviews evaluations."""
    llm = get_llm()
    agent = create_react_agent(llm, tools=[])
    system_preamble = build_metric_critic_system_prompt(metric_title)

    def invoke(content: str, evaluation: Dict[str, Any]) -> Dict[str, Any]:
        messages = [
            SystemMessage(content=system_preamble),
            HumanMessage(
                content=(
                    f"Review this evaluation for the {metric_title} metric:\n"
                    f"Evaluation: {evaluation}\n\n"
                    f"Content:\n---\n{content}\n---"
                )
            ),
        ]
        result = agent.invoke({"messages": messages})
        final_messages = result.get("messages", [])
        text = final_messages[-1].content if final_messages else "{}"
        return parse_critic_json(text)

    return invoke


def make_summary_agent() -> Callable[[str, Dict[str, Dict[str, Any]]], str]:
    """Create a summary agent that produces overall summaries."""
    llm = get_llm()
    agent = create_react_agent(llm, tools=[])
    system_preamble = build_summary_system_prompt()

    def invoke(content: str, scores: Dict[str, Dict[str, Any]]) -> str:
        from json import dumps
        messages = [
            SystemMessage(content=system_preamble),
            HumanMessage(
                content=(
                    "Here are the evaluation results as JSON, followed by the original content.\n"
                    "Evaluation results JSON:\n---\n" + dumps(scores) + "\n---\n\n"
                    "Original content:\n---\n" + content + "\n---\n"
                )
            ),
        ]
        result = agent.invoke({"messages": messages})
        final_messages = result.get("messages", [])
        text = final_messages[-1].content if final_messages else ""
        return text.strip()

    return invoke


def make_summary_critic_agent() -> Callable[[str, Dict[str, Dict[str, Any]], str], Dict[str, Any]]:
    """Create a summary critic agent that reviews summaries."""
    llm = get_llm()
    agent = create_react_agent(llm, tools=[])
    system_preamble = build_summary_critic_system_prompt()

    def invoke(content: str, scores: Dict[str, Dict[str, Any]], summary: str) -> Dict[str, Any]:
        from json import dumps
        messages = [
            SystemMessage(content=system_preamble),
            HumanMessage(
                content=(
                    f"Review this summary:\n---\n{summary}\n---\n\n"
                    f"Evaluation scores:\n---\n{dumps(scores)}\n---\n\n"
                    f"Original content:\n---\n{content}\n---"
                )
            ),
        ]
        result = agent.invoke({"messages": messages})
        final_messages = result.get("messages", [])
        text = final_messages[-1].content if final_messages else "{}"
        return parse_critic_json(text)

    return invoke
