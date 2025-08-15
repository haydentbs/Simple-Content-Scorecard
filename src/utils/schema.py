from typing import Any, Dict
from typing_extensions import TypedDict, Annotated


def merge_score_dicts(left: Dict[str, Dict[str, Any]], right: Dict[str, Dict[str, Any]]) -> Dict[str, Dict[str, Any]]:
    """Reducer for merging metric score updates from parallel nodes.
    Right takes precedence on key conflicts (should not normally conflict).
    """
    merged: Dict[str, Dict[str, Any]] = {}
    if left:
        merged.update(left)
    if right:
        merged.update(right)
    return merged


class ScoreState(TypedDict, total=False):
    content: str
    scores: Annotated[Dict[str, Dict[str, Any]], merge_score_dicts]  # metric_key -> { score: int, rationale: str }
    top3actions: str
    summary: str
