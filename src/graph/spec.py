from typing import Dict, List, TypedDict


class GraphNodeSpec(TypedDict):
    key: str
    title: str
    instruction: str


class GraphEdgeSpec(TypedDict):
    source: str
    target: str  # Use the literal string "END" to point to terminal END


class GraphSpec(TypedDict, total=False):
    entry: str
    nodes: List[GraphNodeSpec]
    edges: List[GraphEdgeSpec]


# Declarative graph specification. Edit this to change the flow.
# The edges are explicit to make the sequence/branching clear.
GRAPH_SPEC: GraphSpec = {
    "entry": "clarity_eval",
    "nodes": [
        {
            "key": "clarity_eval",
            "title": "Clarity & Readability Evaluation",
            "instruction": (
                "Assess how clear, concise, and readable the content is."
                " Consider organization, plain language, and ease of comprehension."
            ),
        },
        {
            "key": "clarity_critic",
            "title": "Clarity & Readability Critic",
            "instruction": (
                "Critically review the clarity evaluation. Challenge unwarranted assumptions,"
                " fuzzy reasoning, and misalignment with the clarity metric."
            ),
        },
        {
            "key": "audience_eval",
            "title": "Audience Relevance & Engagement Evaluation",
            "instruction": (
                "Evaluate how well the content addresses the intended audience's needs,"
                " interests, and context. Consider hooks, examples, and engagement."
            ),
        },
        {
            "key": "audience_critic",
            "title": "Audience Relevance & Engagement Critic",
            "instruction": (
                "Critically review the audience evaluation. Challenge unwarranted assumptions,"
                " fuzzy reasoning, and misalignment with the audience relevance metric."
            ),
        },
        {
            "key": "structure_eval",
            "title": "Structure & Key Messages Evaluation",
            "instruction": (
                "Judge whether ideas are logically structured, with clear headings, flow,"
                " and well-articulated key messages that are easy to identify."
            ),
        },
        {
            "key": "structure_critic",
            "title": "Structure & Key Messages Critic",
            "instruction": (
                "Critically review the structure evaluation. Challenge unwarranted assumptions,"
                " fuzzy reasoning, and misalignment with the structure metric."
            ),
        },
        {
            "key": "credibility_eval",
            "title": "Credibility & Accuracy Evaluation",
            "instruction": (
                "Rate the factual accuracy, sourcing, and credibility."
                " Look for citations, correctness, and balance."
            ),
        },
        {
            "key": "credibility_critic",
            "title": "Credibility & Accuracy Critic",
            "instruction": (
                "Critically review the credibility evaluation. Challenge unwarranted assumptions,"
                " fuzzy reasoning, and misalignment with the credibility metric."
            ),
        },
        {
            "key": "tone_eval",
            "title": "Tone, Ethics & Professionalism Evaluation",
            "instruction": (
                "Assess whether tone is appropriate, ethical, inclusive, and professional"
                " for the context. Avoids bias and harmful framing."
            ),
        },
        {
            "key": "tone_critic",
            "title": "Tone, Ethics & Professionalism Critic",
            "instruction": (
                "Critically review the tone evaluation. Challenge unwarranted assumptions,"
                " fuzzy reasoning, and misalignment with the tone metric."
            ),
        },
        {
            "key": "summary_eval",
            "title": "Overall Summary Evaluation",
            "instruction": (
                "Synthesize the evaluation results into a concise paragraph of highlights and opportunities."
            ),
        },
        {
            "key": "summary_critic",
            "title": "Overall Summary Critic",
            "instruction": (
                "Critically review the summary. Challenge vagueness, redundancy, or failure"
                " to reflect the evaluations accurately."
            ),
        },
    ],
    "edges": [
        # Clarity evaluation loop (max 3 iterations)
        {"source": "clarity_eval", "target": "clarity_critic"},
        {"source": "clarity_critic", "target": "clarity_eval"},
        {"source": "clarity_critic", "target": "audience_eval"},
        
        # Audience evaluation loop (max 3 iterations)
        {"source": "audience_eval", "target": "audience_critic"},
        {"source": "audience_critic", "target": "audience_eval"},
        {"source": "audience_critic", "target": "structure_eval"},
        
        # Structure evaluation loop (max 3 iterations)
        {"source": "structure_eval", "target": "structure_critic"},
        {"source": "structure_critic", "target": "structure_eval"},
        {"source": "structure_critic", "target": "credibility_eval"},
        
        # Credibility evaluation loop (max 3 iterations)
        {"source": "credibility_eval", "target": "credibility_critic"},
        {"source": "credibility_critic", "target": "credibility_eval"},
        {"source": "credibility_critic", "target": "tone_eval"},
        
        # Tone evaluation loop (max 3 iterations)
        {"source": "tone_eval", "target": "tone_critic"},
        {"source": "tone_critic", "target": "tone_eval"},
        {"source": "tone_critic", "target": "summary_eval"},
        
        # Summary evaluation loop (max 3 iterations)
        {"source": "summary_eval", "target": "summary_critic"},
        {"source": "summary_critic", "target": "summary_eval"},
        {"source": "summary_critic", "target": "END"},
    ],
}


def generate_mermaid_diagram(spec: GraphSpec = GRAPH_SPEC) -> str:
    """Return a Mermaid flowchart of the graph for easy visualization."""
    lines: List[str] = ["flowchart TD"]
    for node in spec.get("nodes", []):
        label = f"{node['key']}[{node['title']}]"
        lines.append(f"    {label}")
    for edge in spec.get("edges", []):
        src = edge["source"]
        tgt = edge["target"]
        tgt_label = "END((END))" if tgt == "END" else tgt
        if tgt == "END":
            lines.append("    END((END))")
        lines.append(f"    {src} --> {tgt_label}")
    return "\n".join(lines)


