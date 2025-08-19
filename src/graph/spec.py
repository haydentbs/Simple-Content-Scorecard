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


# Declarative graph specification for financial content analysis.
# Metrics are designed for finance industry content going to clients.
GRAPH_SPEC: GraphSpec = {
    "entry": "parallel_metrics",
    "nodes": [
        {
            "key": "parallel_metrics",
            "title": "Parallel Metrics Evaluation",
            "instruction": "Evaluate all metrics in parallel",
        },
        {
            "key": "clarity",
            "title": "Financial Clarity & Accessibility",
            "instruction": (
                "Assess how clearly complex financial concepts are explained for client understanding. "
                "Evaluate use of plain language, clear definitions, and avoidance of unnecessary jargon. "
                "Content should be accessible to the target client sophistication level."
            ),
        },
        {
            "key": "compliance",
            "title": "Regulatory Compliance & Risk Disclosure",
            "instruction": (
                "Evaluate adherence to financial regulatory requirements and best practices. "
                "Check for proper risk disclosures, disclaimers, and compliance with relevant "
                "financial regulations (SEC, FINRA, etc.). Ensure no misleading statements."
            ),
        },
        {
            "key": "accuracy",
            "title": "Financial Accuracy & Data Integrity",
            "instruction": (
                "Assess factual accuracy of financial information, calculations, and market data. "
                "Check for current/relevant data, proper sourcing, and mathematical correctness. "
                "Verify that performance claims are substantiated and timeframes are clear."
            ),
        },
        {
            "key": "client_focus",
            "title": "Client-Centric Value Proposition",
            "instruction": (
                "Evaluate how well the content addresses client needs, goals, and pain points. "
                "Assess whether benefits and value are clearly articulated from the client perspective. "
                "Check for personalized insights and actionable recommendations."
            ),
        },
        {
            "key": "professional_tone",
            "title": "Professional Tone & Trust Building",
            "instruction": (
                "Assess whether the tone conveys expertise, reliability, and trustworthiness. "
                "Evaluate balance between confidence and humility, appropriate formality level, "
                "and consistency with firm's brand voice and client relationship standards."
            ),
        },
        {
            "key": "structure",
            "title": "Logical Structure & Executive Summary",
            "instruction": (
                "Judge the logical flow and organization of financial content. "
                "Check for clear executive summary, logical progression of ideas, "
                "appropriate use of headings, charts, and visual aids for financial data."
            ),
        },
        {
            "key": "actionability",
            "title": "Actionable Insights & Next Steps",
            "instruction": (
                "Evaluate whether the content provides clear, actionable next steps for clients. "
                "Assess if recommendations are specific, implementable, and tied to client goals. "
                "Check for clear calls-to-action and follow-up guidance."
            ),
        },
        {
            "key": "join",
            "title": "Join All Metrics",
            "instruction": "Wait for all metric evaluations to complete",
        },
        {
            "key": "top3actions",
            "title": "Top 3 Financial Content Improvements",
            "instruction": (
                "Based on the evaluation scores and rationales, identify the top 3 most important "
                "and actionable improvements that would have the biggest impact on financial content quality. "
                "Prioritize compliance, accuracy, and client value improvements."
            ),
        },
        {
            "key": "summary",
            "title": "Financial Content Assessment Summary",
            "instruction": (
                "Synthesize the evaluation results into a concise paragraph highlighting key strengths "
                "and critical areas for improvement, with focus on financial industry standards and client impact."
            ),
        },
    ],
    "edges": [
        {"source": "parallel_metrics", "target": "clarity"},
        {"source": "parallel_metrics", "target": "compliance"},
        {"source": "parallel_metrics", "target": "accuracy"},
        {"source": "parallel_metrics", "target": "client_focus"},
        {"source": "parallel_metrics", "target": "professional_tone"},
        {"source": "parallel_metrics", "target": "structure"},
        {"source": "parallel_metrics", "target": "actionability"},
        {"source": "clarity", "target": "join"},
        {"source": "compliance", "target": "join"},
        {"source": "accuracy", "target": "join"},
        {"source": "client_focus", "target": "join"},
        {"source": "professional_tone", "target": "join"},
        {"source": "structure", "target": "join"},
        {"source": "actionability", "target": "join"},
        {"source": "join", "target": "top3actions"},
        {"source": "top3actions", "target": "summary"},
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


