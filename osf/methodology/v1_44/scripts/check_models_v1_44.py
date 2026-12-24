#!/usr/bin/env python3
"""check_models_v1_44.py -- asks each vendor's free model-list address whether every model of the panel is still served
under this account, and records it in data/v144_availability.json. No question is asked and nothing is billed. Keys are read
from the environment and never printed.  Usage: check_models_v1_44.py --write"""
import json
import os
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone

import config_v1_44 as K

OUT = K.DATA / "v144_availability.json"


def request(provider, model):
    if provider == "anthropic":
        return "https://api.anthropic.com/v1/models/" + model, {"x-api-key": os.environ["ANTHROPIC_API_KEY"], "anthropic-version": "2023-06-01"}
    if provider == "openai":
        return "https://api.openai.com/v1/models/" + model, {"Authorization": "Bearer " + os.environ["OPENAI_API_KEY"]}
    return "https://generativelanguage.googleapis.com/v1beta/models/" + model, {"x-goog-api-key": os.environ.get("GOOGLE_API_KEY") or os.environ["GEMINI_API_KEY"]}


def http(url, headers):
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code


def check(fetch=http):
    """200 -> served; 404 -> not served; anything else -> unknown, which stops the check instead of dropping a model."""
    out = {}
    for m in K.PANEL:
        code = fetch(*request(m["provider"], m["model_id"]))
        if code not in (200, 404):
            sys.exit(f"STOP: {m['model_id']}: the model list answered {code}; try again")
        out[m["model_id"]] = {"available": code == 200, "http": code}
    return out


if __name__ == "__main__":
    if sys.argv[1:] != ["--write"]:
        sys.exit(__doc__)
    models = check()
    old = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {}
    old.pop("served_check_utc", None)                                         # a new list needs a new served-model check
    OUT.write_text(json.dumps({**old, "models": models, "checked_utc": datetime.now(timezone.utc).isoformat()}, indent=1) + "\n", encoding="utf-8")
    bad = K.blocking([k for k, v in models.items() if v["available"]])
    print({k: v["available"] for k, v in models.items()})
    print("STOP: the study can't start; missing: " + ", ".join(bad) if bad else "OK: the study can start")
    sys.exit(1 if bad else 0)
