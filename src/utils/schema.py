from typing import Any, Dict
from typing_extensions import TypedDict


class ScoreState(TypedDict, total=False):
    content: str
    scores: Dict[str, Dict[str, Any]]  # metric_key -> { score: int, rationale: str }
    summary: str
