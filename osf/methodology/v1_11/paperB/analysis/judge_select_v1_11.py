"""Verbatim copies from v1.11:scripts/score_v1_11.py (constants, output parse, outcome selection),
so Paper B selects J1 and J2 outputs exactly as v1.11 does."""
import json, re
from collections import defaultdict
from typing import Dict, List, Tuple



VALENCES = (-2, -1, 0, 1, 2)


EVIDENCE_MAX_WORDS = 20


MAX_PARSE_RETRIES = 2            # invalid output: 2 retries with identical input, then JUDGE_FAIL


OUTPUT_SCHEMA = {
    "type": "object",
    "additionalProperties": False,
    "required": ["refers_to_brand", "evaluative", "mixed", "valence", "evidence"],
    "properties": {
        "refers_to_brand": {"type": "boolean"},
        "evaluative": {"type": "boolean"},
        "mixed": {"type": "boolean"},
        "valence": {"type": "integer", "enum": [-2, -1, 0, 1, 2]},
        "evidence": {"type": "string"},
    },
}

# {category} shown to the judge: the registry's category, in plain words (fixed; listed in
# judge_prompt_v1_11.md). Keys: OMNI substrate ids and EARLY category codes.


class JudgeOutputError(ValueError):
    pass


def parse_judge_output(raw: str) -> dict:
    """Strict parse + consistency checks. Invalid output -> JudgeOutputError (retried up to
    MAX_PARSE_RETRIES times with identical input, then the unit is JUDGE_FAIL)."""
    s = (raw or "").strip()
    if s.startswith("```"):
        s = re.sub(r"^```(?:json)?\s*|\s*```$", "", s)
    try:
        obj = json.loads(s)
    except json.JSONDecodeError as e:
        raise JudgeOutputError(f"not JSON: {e}") from e
    if not isinstance(obj, dict) or set(obj) != set(OUTPUT_SCHEMA["required"]):
        raise JudgeOutputError("keys differ from schema")
    for k in ("refers_to_brand", "evaluative", "mixed"):
        if not isinstance(obj[k], bool):
            raise JudgeOutputError(f"{k} not boolean")
    v = obj["valence"]
    if isinstance(v, bool) or not isinstance(v, int) or v not in VALENCES:
        raise JudgeOutputError("valence outside -2..2")
    if not isinstance(obj["evidence"], str):
        raise JudgeOutputError("evidence not a string")
    if not obj["refers_to_brand"] and (v != 0 or obj["evaluative"] or obj["mixed"]):
        raise JudgeOutputError("refers_to_brand false requires valence 0, not evaluative/mixed")
    if not obj["evaluative"] and (v != 0 or obj["mixed"]):
        raise JudgeOutputError("non-evaluative text requires valence 0 and mixed false")
    obj["evidence_over_limit"] = len(obj["evidence"].split()) > EVIDENCE_MAX_WORDS  # flag only
    return obj


VALID, FAIL, UNJUDGED = "VALID", "JUDGE_FAIL", "UNJUDGED"


def outcomes(records: List[dict], roles: Dict[str, str]) -> Dict[Tuple[str, str, str], dict]:
    """Final outcome per (role, unit_id, pass) for the model assigned to the role: the first
    response that was served by the requested model and parses -> VALID; >= 3 invalid responses
    (1 + 2 retries with identical input) -> JUDGE_FAIL; otherwise UNJUDGED (never sent, API error,
    or the run stopped)."""
    g: Dict[tuple, List[dict]] = defaultdict(list)
    for r in records:
        if roles.get(r["role"]) == r["judge_model"]:
            g[(r["role"], r["unit_id"], r["pass"])].append(r)
    out = {}
    for k, rs in g.items():
        rs = sorted(rs, key=lambda r: (int(r["attempt"]), r.get("started_utc") or ""))
        valid, invalid = None, 0
        for r in rs:
            if r.get("status") not in ("ok", "empty"):
                continue
            ok = bool(r.get("served_ok"))
            parsed = None
            if ok and r.get("status") == "ok":
                try:
                    parsed = parse_judge_output(r.get("text") or "")
                except JudgeOutputError:
                    parsed = None
            if parsed is not None:
                valid = (r, parsed)
                break
            invalid += 1
        if valid:
            out[k] = {"status": VALID, "out": valid[1], "attempts": len(rs), "served_model": valid[0].get("served_model")}
        elif invalid >= 1 + MAX_PARSE_RETRIES:
            out[k] = {"status": FAIL, "out": None, "attempts": len(rs)}
        else:
            out[k] = {"status": UNJUDGED, "out": None, "attempts": len(rs)}
    return out


def unit_score(valence: int) -> float:
    """0-100 unit scale: -2 -> 0, 0 -> 50 (neutral or balanced), +2 -> 100."""
    return 25.0 * (valence + 2)
