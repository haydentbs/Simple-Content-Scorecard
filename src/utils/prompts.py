def build_metric_system_prompt(metric_title: str, instruction: str) -> str:
    return (
        "You are a strict content evaluation agent.\n"
        "Task: Evaluate the user's content for the specified metric only.\n"
        "Output format: Return ONLY compact JSON with keys 'score' (0-10 integer) and 'rationale' (1-2 sentences).\n"
        "Do not include any additional text before or after the JSON.\n\n"
        f"Metric: {metric_title}\n"
        f"Instruction: {instruction}"
    )
