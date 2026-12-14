"""Shared harness. Applies exactly two switches to the locked scorers, nothing else.

  TIES=1  equal scores share a rank (scores rounded to 9 decimals before ranking; scipy rankdata and
          spearmanr both patched).
  NORM=1  curly apostrophes (U+2019, U+2018) in stored answers are read as a straight apostrophe when
          brand names are matched in the v0.20 and v0.21 answers (all waves), as in the Nov 30 erratum.

Run with HOME pointing at a folder whose 'aias' entry links to the tree, and AIAS_ROOT set to the tree.
"""
import os, sys, json, math
import numpy as np

ROOT = os.environ["AIAS_ROOT"]
TIES = os.environ.get("TIES") == "1"
NORM = os.environ.get("NORM") == "1"
NORM_V22 = os.environ.get("NORM_V22") == "1"   # probe only: is v0.22 touched?
for p in ("/osf/methodology/v1_7/scoring", "/osf/methodology/v1_9/scripts", "/osf/v41/scripts", "/prereg", "/scripts"):
    sys.path.insert(0, ROOT + p)

from scipy import stats
import scipy.stats._stats_py as _sp

if TIES:
    _o = stats.rankdata
    def _rd(x, *a, **k):
        return _o(np.round(np.asarray(x, dtype=float), 9), *a, **k)
    stats.rankdata = _rd
    _sp.rankdata = _rd

if NORM or NORM_V22:
    import importlib
    Q = str.maketrans({"’": "'", "‘": "'"})
    mods = (["score_v20", "score_v21"] if NORM else []) + (["score_v22"] if NORM_V22 else [])
    for name in mods:
        mod = importlib.import_module(name)
        o = mod.detect_mention
        def f(t, b, o=o):
            return o((t or "").translate(Q), b)
        mod.detect_mention = f


def clean(o):
    if isinstance(o, (float, np.floating)):
        return None if not math.isfinite(o) else float(o)
    if isinstance(o, np.integer):
        return int(o)
    if isinstance(o, np.bool_):
        return bool(o)
    if isinstance(o, dict):
        return {str(k): clean(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [clean(v) for v in o]
    if isinstance(o, np.ndarray):
        return clean(o.tolist())
    return o


def flat(d, p=""):
    out = {}
    if isinstance(d, dict):
        for k, v in d.items():
            out.update(flat(v, p + "/" + str(k)))
    elif isinstance(d, list):
        if all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in d) and len(d) <= 12:
            for i, v in enumerate(d):
                out[p + f"[{i}]"] = v
        else:
            for i, v in enumerate(d):
                out.update(flat(v, p + f"[{i}]"))
    elif isinstance(d, (int, float, str, bool)):
        out[p] = d
    return out
