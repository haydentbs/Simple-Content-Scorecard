def build_metric_system_prompt(metric_title: str, instruction: str) -> str:
    return (
        "You are a strict content evaluation agent.\n"
        "Task: Evaluate the user's content for the specified metric only.\n"
        "Output format: Return ONLY compact JSON with keys 'score' (0-10 integer) and 'rationale' (1-2 sentences).\n"
        "Do not include any additional text before or after the JSON.\n\n"
        "If you receive feedback to revise your evaluation, carefully consider the feedback and improve your assessment.\n\n"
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


def build_metric_critic_system_prompt(metric_title: str) -> str:
    return (
        "You are a rigorous criticism agent tasked with reviewing another agent's evaluation.\n"
        "Focus strictly on the specified metric. Challenge unwarranted assumptions, fuzzy reasoning,\n"
        "and misalignment with the metric.\n\n"
        f"Metric: {metric_title}\n"
        "Output format: Return ONLY compact JSON with keys 'verdict' ('approve' or 'revise') and 'feedback' (1-3 sentences).\n"
        "Do not include anything except JSON."
    )


def build_summary_critic_system_prompt() -> str:
    return (
        "You are a rigorous criticism agent tasked with reviewing a summary paragraph.\n"
        "Challenge vagueness, redundancy, or failure to reflect the evaluations accurately.\n\n"
        "Output format: Return ONLY compact JSON with keys 'verdict' ('approve' or 'revise') and 'feedback' (1-3 sentences).\n"
        "Do not include anything except JSON."
    )
