from typing import Any, Dict
from typing_extensions import TypedDict


class ScoreState(TypedDict, total=False):
    content: str
    scores: Dict[str, Dict[str, Any]]  # metric_key -> { score: int, rationale: str }
    summary: str
    # Iteration tracking for critic loops
    iterations: Dict[str, int]  # metric_key -> iteration count
    current_evaluations: Dict[str, Dict[str, Any]]  # metric_key -> current evaluation result
