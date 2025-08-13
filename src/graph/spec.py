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
    "entry": "clarity",
    "nodes": [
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
        {
            "key": "summary",
            "title": "Overall Summary",
            "instruction": (
                "Synthesize the evaluation results into a concise paragraph of highlights and opportunities."
            ),
        },
    ],
    "edges": [
        {"source": "clarity", "target": "audience"},
        {"source": "audience", "target": "structure"},
        {"source": "structure", "target": "credibility"},
        {"source": "credibility", "target": "tone"},
        {"source": "tone", "target": "summary"},
        {"source": "summary", "target": "END"},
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


