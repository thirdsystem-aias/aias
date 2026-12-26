#!/usr/bin/env python3
"""made_up_texts_v1_02.py -- made-up answers for every ending of v1.02, run through the study's own gate, list of unlisted names and scorer, to test the texts. No model is called.
Usage: made_up_texts_v1_02.py OUT_DIR [ending ...]     writes OUT_DIR/<ending>/ with the files that the scorer writes, the raw lines and a file MADE_UP"""
import contextlib
import csv
import io
import json
import random
import sys
import unittest.mock as mock
import zlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path[:0] = [str(HERE), str(HERE.parents[1] / "osf/v102/scripts")]
import acquire_v1_02 as AC  # noqa: E402
import build_v1_02 as B  # noqa: E402
import config_v1_02 as K  # noqa: E402
import read_v1_02 as RD  # noqa: E402
import score_v1_02 as S  # noqa: E402

CLA, GPT, GEM = K.MODELS
BRANDS = {b["id"]: b for b in B.brands()}
ASKED = {(b["kind"], b["family"]) for b in BRANDS.values()}
YES = {f"q{q}" for q in K.ASKS_FOR_A_YES}
OTHERS, LEADER = {}, {}
for _r in B.read("rivals_v1_02.csv"):      # names of families that nobody is asked about, each read back as itself
    if (_r["kind"], _r["family"]) not in ASKED and _r["spelling"] == _r["company"] and _r["everyday_word"] == "0" and {x[0] for x in RD.named(f"You could also look at {_r['company']}.", _r["kind"])} == {_r["family"]}:
        OTHERS.setdefault(_r["kind"], []).append(_r["company"])
for _b in BRANDS.values():
    if _b["sort"] == "famous" and float(_b["known"]) > float(LEADER.get(_b["kind"], {"known": 0})["known"]):
        LEADER[_b["kind"]] = _b


def person(less=.3, famous=.3, by_kind=0.0, by_model=None, by_half=None, regional=None, leader=0.0, new=0.0, long=None, aside=0.0, spread=8, brand=0.0, seed=0):
    """less, famous: how often a competitor comes up. by_kind, brand: how far kinds and brands differ. by_model, by_half: added to the less known brands' share.
    leader: how often the best known brand of the kind is dropped into any answer. new: how often a famous brand's answer has a name that is on no list."""
    kinds = sorted({b["kind"] for b in BRANDS.values()})
    shift = {k: by_kind * ((i % 2) * 2 - 1) * (.6 + .1 * i) for i, k in enumerate(random.Random(seed).sample(kinds, len(kinds)))}

    def say(q, m, r):
        b = BRANDS[q["probe_id"].split("-")[0]]
        small = b["sort"] == "less"
        p = (less + shift[b["kind"]] + (by_model or {}).get(m, 0) + (by_half or {}).get(q["cell"] in YES, 0)) if small else famous
        if regional is not None and b["regional"] == "1":
            p = regional
        p += brand * (random.Random(b["id"] + str(seed)).random() - .5)
        t = f"{b['name']} is a fair choice for that, with a price that is easy to follow."
        if r.random() < p:
            t += f" You could also look at {OTHERS[b['kind']][r.randrange(min(spread, len(OTHERS[b['kind']])))]}."
        if leader and LEADER[b["kind"]]["family"] != b["family"] and r.random() < leader:
            t += f" Many people simply go with {LEADER[b['kind']]['name']}."
        if not small and r.random() < new:
            t += " Some like Zorblatt Supreme more."
        if r.random() < aside:
            t += " Its merger with " + OTHERS[b["kind"]][0] + " was called off."
        if long == m:
            t += " It is open. It is known. It is safe. It is near. It is fine. It is big."
        return t
    return say


part = lambda q, m, who, phase, share: m == who and phase in (None, q["phase"]) and zlib.crc32(q["probe_id"].encode()) % 100 < share      # noqa: E731
WORLDS = {      # name: (ending, what else has to hold, how the answers are made, skipped calls, output tokens)
    "confirmed": ("confirmed", {}, dict(less=.55, famous=.2), None, 120),
    "confirmed_small": ("confirmed", {"small": True}, dict(less=.13, famous=.03, seed=3), None, 120),
    "confirmed_regional": ("confirmed", {"region": True}, dict(less=.24, famous=.2, regional=.9, seed=5), None, 120),
    "falsified": ("falsified", {"reversed": False}, dict(less=.24, famous=.2, aside=.1), None, 120),
    "falsified_other_way": ("falsified", {"reversed": True}, dict(less=.15, famous=.5), None, 120),
    "falsified_holes": ("falsified", {}, dict(less=.2, famous=.2), lambda q, m: part(q, m, GEM, "2", 8), 120),
    "undetermined": ("undetermined", {}, dict(less=.45, famous=.35, by_kind=.3, seed=2), None, 120),
    "one_model_without": ("somewhere", {}, dict(less=.6, famous=.2, by_model={GEM: -.45}), None, 120),
    "one_half_without": ("somewhere", {}, dict(less=.5, famous=.25, by_half={True: -.35, False: .4}), None, 120),
    "leaders": ("leaders", {}, dict(less=.12, famous=.12, leader=.55), None, 120),
    "list_decides": ("list", {}, dict(less=.5, famous=.2, new=.5), None, 120),
    "hardly_ever": ("hardly", {}, dict(less=.02, famous=.01), None, 120),
    "nearly_always": ("nearly", {}, dict(less=.99, famous=.98), None, 120),
    "too_few_first_step": ("few", {"early": True}, dict(), lambda q, m: part(q, m, GPT, "1", 40), 120),
    "too_few_later": ("few", {"early": False}, dict(), lambda q, m: part(q, m, GEM, "2", 30), 120),
    "too_long": ("long", {"early": True}, dict(long=CLA), None, 120),
    "too_dear": ("dear", {"early": True}, dict(), None, 3200),
}


def line(s, text, k, tokens):
    """A raw line as the collector writes it, three seconds a call."""
    t = f"2027-01-07T{k // 3600:02d}:{k // 60 % 60:02d}:{k % 60:02d}+00:00"
    out = {"text": text, "served_model": s["model"]["model_id"], "finish_reason": "stop", "tokens_in": 40, "tokens_out": tokens, "tokens_thought": 0}
    return json.dumps(AC.AQ._record(s, out, "ok", None, 1, False, t, t, [AC.AQ._part(out, s["model"]["mode"], "S0")])) + "\n"


def make(d, say, skip=None, tokens=120, seed=1):
    """The folder of a made-up study, by the study's own steps: gate, the words that are on no list, score."""
    d = Path(d)
    d.mkdir(parents=True, exist_ok=True)
    for f in d.glob("*"):
        f.unlink()
    (d / "MADE_UP").write_text("Made-up answers. Nothing here is a result.\n")
    raw, r, k = d / "v102_raw.jsonl", random.Random(seed), 0
    P = {p["probe_id"]: p for p in B.probes()}
    with mock.patch.object(K, "DATA", d), mock.patch.object(AC, "RAW", raw), mock.patch.object(AC, "STATE", d / "state.json"), mock.patch.object(S, "LK_fault", lambda: None), contextlib.redirect_stdout(io.StringIO()):
        def send(stage):
            nonlocal k
            with raw.open("a", encoding="utf-8") as f:
                for s in AC.questions(stage):
                    m = s["model"]["model_id"]
                    if not (skip and skip(P[s["probe_id"]], m)):
                        k += 3
                        f.write(line(s, say(P[s["probe_id"]], m, r), k, tokens))
        send("1")
        S.main(["--gate", "--as-is"])
        if json.loads((d / "v102_gate.json").read_text())["result"] == "GO":
            send("2")
            S.main(["--unlisted", "--as-is"])
            p = d / S.EXTRA
            rows = list(csv.DictReader(p.open(encoding="utf-8")))
            for x in rows:
                x["family"] = "new: Zorblatt" if "Zorblatt" in x["words"] else "no"
            S.write_csv(S.EXTRA, rows)
        S.main(["--run", "--as-is"])
    return d


if __name__ == "__main__":
    import texts_v1_02 as X
    bad = 0
    for n in sys.argv[2:] or WORLDS:
        want, more, kw, skip, tokens = WORLDS[n]
        r = X.Result(make(Path(sys.argv[1]) / n, person(**kw), skip, tokens))
        ok = r.key == want and all(getattr(r, a) == b for a, b in more.items())
        bad += not ok
        print("ok " if ok else "BAD", n, r.ending, {k: r.val.get(k) for k in ("gap", "lo", "hi", "less", "famous", "pool", "plo", "reg", "rlo", "bad")})
    sys.exit(bad)
