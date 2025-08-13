from typing import Any, Dict, Callable

from langgraph.prebuilt import create_react_agent
from langchain_core.messages import SystemMessage, HumanMessage

from src.utils.config import get_llm
from src.utils.parsing import parse_score_json
from src.utils.prompts import build_metric_system_prompt


def make_metric_agent(metric_title: str, instruction: str) -> Callable[[str], Dict[str, Any]]:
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
