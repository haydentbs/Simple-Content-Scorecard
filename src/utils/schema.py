from typing import Any, Dict, TypedDict


class ScoreState(TypedDict, total=False):
    content: str
    scores: Dict[str, Dict[str, Any]]  # metric_key -> { score: int, rationale: str }
