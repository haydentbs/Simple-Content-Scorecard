from typing import List, Dict

# Ordered list of metrics used to dynamically generate nodes and flow order
METRICS: List[Dict[str, str]] = [
    {
        "key": "clarity",
        "title": "Clarity & Readability",
        "instruction": (
            "Assess how clear, concise, and readable the content is."
            " Consider organization, plain language, and ease of comprehension."
        ),
    },
    {
        "key": "audience",
        "title": "Audience Relevance & Engagement",
        "instruction": (
            "Evaluate how well the content addresses the intended audience's needs,"
            " interests, and context. Consider hooks, examples, and engagement."
        ),
    },
    {
        "key": "structure",
        "title": "Structure & Key Messages",
        "instruction": (
            "Judge whether ideas are logically structured, with clear headings, flow,"
            " and well-articulated key messages that are easy to identify."
        ),
    },
    {
        "key": "credibility",
        "title": "Credibility & Accuracy",
        "instruction": (
            "Rate the factual accuracy, sourcing, and credibility."
            " Look for citations, correctness, and balance."
        ),
    },
    {
        "key": "tone",
        "title": "Tone, Ethics & Professionalism",
        "instruction": (
            "Assess whether tone is appropriate, ethical, inclusive, and professional"
            " for the context. Avoids bias and harmful framing."
        ),
    },
]
