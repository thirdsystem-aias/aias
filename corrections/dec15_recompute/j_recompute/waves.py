"""Three-wave per-brand metrics (t1 May, t2 June, t3 November) for the published coding
and the apostrophe re-code, cached as a pickle in the results folder. Own extraction (recio); the
frame dict order follows v0.41's load_wave (first mention) so float J matches the v0.41 tables.
Also returns the raw t3 frames, counts and recognition needed by the frame-structure nulls."""
import os
import pickle
import sys

import os as _os
sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import recio as IO
import v18_rebuild as V18
import v19_candidates as V19

import os as _os
CACHE = _os.path.join(_os.environ.get("RECOMPUTE_OUT") or _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "results"), "cache", "waves.pkl")


def build():
    out = {}
    for coding, recode in (("published", False), ("recode", True)):
        for tag in ("t1", "t2", "t3"):
            IO.FIRST_MENTION_ORDER[0] = True
            fr, cnt, od = V18.wave_frames(V19.PB[tag], recode)
            IO.FIRST_MENTION_ORDER[0] = False
            rg = V19.recog(V19.PA[tag])
            out[(coding, tag)] = {"metrics": V19.wave(tag, recode), "frames": fr, "counts": cnt,
                                  "orders": od, "recog": rg}
    return out


def load():
    if os.path.exists(CACHE):
        return pickle.load(open(CACHE, "rb"))
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    w = build()
    pickle.dump(w, open(CACHE, "wb"))
    return w


if __name__ == "__main__":
    w = load()
    for k, v in w.items():
        print(k, {s: len(v["metrics"][s]) for s in v["metrics"]})
