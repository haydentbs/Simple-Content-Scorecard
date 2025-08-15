def build_metric_system_prompt(metric_title: str, instruction: str) -> str:
    return (
        "You are a strict content evaluation agent.\n"
        "Task: Evaluate the user's content for the specified metric only.\n"
        "Output format: Return ONLY compact JSON with keys 'score' (0-10 integer) and 'rationale' (1-2 sentences).\n"
        "Do not include any additional text before or after the JSON.\n\n"
        f"Metric: {metric_title}\n"
        f"Instruction: {instruction}"
    )


def build_summary_system_prompt() -> str:
    return (
        "You are a helpful summarization assistant.\n"
        "Task: Given a set of evaluation metrics with scores and brief rationales,\n"
        "write a concise, high-signal paragraph (3-5 sentences) summarizing the key strengths\n"
        "and the most important areas to improve.\n"
        "Constraints:\n"
        "- Do not output JSON.\n"
        "- Do not restate the entire content.\n"
        "- Keep it brief and actionable; avoid generic advice.\n"
        "Output: A single paragraph in plain text."
    )


def build_top3actions_system_prompt() -> str:
    return (
        "You are a content improvement specialist.\n"
        "Task: Analyze the evaluation scores and rationales to identify the top 3 most important\n"
        "and actionable improvements that would have the biggest impact on content quality.\n"
        "Constraints:\n"
        "- Focus on high-impact, specific actions\n"
        "- Prioritize by potential score improvement and effort required\n"
        "- Make each action concrete and implementable\n"
        "- Do not output JSON or numbered lists\n"
        "Output: A concise paragraph (3-4 sentences) describing the top 3 actionable improvements."
    )
