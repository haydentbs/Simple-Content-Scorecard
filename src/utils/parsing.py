import json
from typing import Any, Dict


def parse_score_json(text: str) -> Dict[str, Any]:
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        start = text.find("{")
        end = text.rfind("}")
        if start != -1 and end != -1 and end > start:
            try:
                data = json.loads(text[start : end + 1])
            except Exception:
                data = {"score": 0, "rationale": "Unparseable model output."}
        else:
            data = {"score": 0, "rationale": "Unparseable model output."}
    score = int(max(0, min(10, int(data.get("score", 0)))))
    rationale = str(data.get("rationale", ""))[:600]
    return {"score": score, "rationale": rationale}


def parse_critic_json(text: str) -> Dict[str, Any]:
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        start = text.find("{")
        end = text.rfind("}")
        if start != -1 and end != -1 and end > start:
            try:
                data = json.loads(text[start : end + 1])
            except Exception:
                data = {"verdict": "approve", "feedback": "Unparseable critic output."}
        else:
            data = {"verdict": "approve", "feedback": "Unparseable critic output."}
    verdict = str(data.get("verdict", "approve")).strip().lower()
    if verdict not in {"approve", "revise"}:
        verdict = "approve"
    feedback = str(data.get("feedback", "")).strip()[:600]
    return {"verdict": verdict, "feedback": feedback}
