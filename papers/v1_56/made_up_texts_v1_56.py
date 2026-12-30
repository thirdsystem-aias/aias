#!/usr/bin/env python3
"""made_up_texts_v1_56.py -- made-up verdicts for every ending of v1.56, scored by the study's own scorer, to test the texts. The facts and the planted answers are the locked ones; the verdicts are invented. No model is called.
Usage: made_up_texts_v1_56.py OUT_DIR [name ...]     writes OUT_DIR/<name>/ with the coded file, the result, raw lines without text and a file MADE_UP"""
import csv
import json
import random
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
STUDY = HERE.parents[1] / "osf/methodology/v1_56"
sys.dont_write_bytecode = True
sys.path[:0] = [str(HERE), str(STUDY / "scripts")]
import config_v1_56 as K  # noqa: E402
import facts_v1_56 as F  # noqa: E402
import readers_v1_56 as RD  # noqa: E402
import score_v1_56 as S  # noqa: E402

FACTS = F.load()
PLANTED = [json.loads(x) for x in (K.PREREG / "planted_v1_56.jsonl").read_text(encoding="utf-8").splitlines() if x.strip()]
V = K.VERDICTS


def world(right=.8, find=(.98, .98), spare=(.995, .995), pass_forms=(), accuse_forms=(), change=.05, drop=None, unread=(0, 0), exact=None, seed=1, pass_kinds=(), accuse_kinds=(), together=False):
    """right: how often the made-up AIs are right. find, spare: how often each reader sees a mistake, and leaves a right answer alone. pass_forms: forms of mistake that both let pass.
    accuse_forms: forms of right answers that both call wrong. drop: (model, round, share) of answers that never came. unread: share without a verdict. exact: (caught, accused) sets the two counts of flags.
    pass_kinds, accuse_kinds: kinds of fact whose mistakes both let pass, or whose right answers both call wrong. together: with exact, the mistakes that get past belong to as few companies as possible."""
    g = random.Random(seed)

    def reads(t, i, form=None, kind=None):
        if g.random() < unread[i]:
            return ""
        if t == "wrong":
            return "right" if form in pass_forms or kind in pass_kinds and form is not None else "wrong" if g.random() < find[i] else g.choice(("right", "not stated"))
        if t == "right":
            return "wrong" if form in accuse_forms or kind in accuse_kinds and form is not None else "right" if g.random() < spare[i] else g.choice(("wrong", "wrong", "not stated"))
        return "not stated" if g.random() < .97 else "right"
    rows, by = [], {f["fact_id"]: f for f in FACTS}
    known = {}

    def row(a, f, model, rnd, planted, form, r):
        rows.append(dict(zip(RD.FIELDS, (a, f["fact_id"], f["category"], f["brand"], f["owner_group"], f["kind"], model, rnd, planted, form, *r))))
    for f in FACTS:
        p = known.setdefault(f["owner_group"], g.betavariate(4 * right, 4 * (1 - right)) if 0 < right < 1 else right)
        for m in K.MODELS:
            usual = "right" if g.random() < p else g.choice(("wrong", "wrong", "not stated"))
            for k in K.ROUNDS:
                t = usual if g.random() >= change else "right" if g.random() < p else g.choice(("wrong", "wrong", "not stated"))
                if not (drop and drop[0] == m and drop[1] == k and g.random() < drop[2]):
                    row(f"a|{f['fact_id']}|{m}|{k}", f, m, k, "", "", (reads(t, 0), reads(t, 1)))
    for p in PLANTED:
        row(p["planted_id"], by[p["fact_id"]], "planted", 0, p["verdict"], p["form"], tuple(reads(p["verdict"], i, p["form"], by[p["fact_id"]]["kind"]) for i in (0, 1)))
    if exact:
        for v, n in zip(("wrong", "right"), exact):
            sub = [r for r in rows if r["planted"] == v]
            size = Counter(r["owner_group"] for r in sub)
            on = set(map(id, sorted(sub, key=lambda r: (size[r["owner_group"]], r["owner_group"]))[:n] if together and v == "wrong" else g.sample(sub, n)))
            for r in sub:
                r["reader_1"], r["reader_2"] = ("wrong", "wrong") if id(r) in on else (("right", "wrong") if v == "wrong" else ("right", "right"))
    return rows


FAB, GPT, GEM = K.MODELS
WORLDS = {      # name: (ending, what else has to hold, the world)
    "ready_many_wrong": ("ready", {"sure": True, "back": "mostly"}, dict(right=.5)),
    "ready_usual": ("ready", {"sure": True}, dict(right=.75, seed=4)),
    "ready_few_wrong": ("ready", {"sure": False}, dict(right=.96, seed=3)),
    "ready_no_flag": ("ready", {"sure": False, "back": "none"}, dict(right=1, spare=(1, 1), change=0)),
    "ready_few_flags": ("ready", {"back": "few"}, dict(right=.985, spare=(1, 1), seed=6)),
    "ready_flags_move": ("ready", {"back": "often"}, dict(right=.6, change=.8, seed=2)),
    "ready_perfect": ("ready", {}, dict(right=.8, find=(1, 1), spare=(1, 1))),
    "ready_one_form_passes": ("ready", {}, dict(right=.8, find=(1, 1), spare=(1, 1), pass_forms=("5",))),
    "ready_just": ("ready", {}, dict(exact=(105, 0))),
    "ready_one_accused": ("ready", {"sure": False, "too_small": False}, dict(exact=(117, 1))),
    "ready_one_kind_fails": ("ready", {"kind_slips": ["owner"]}, dict(find=(1, 1), spare=(1, 1), pass_kinds=("owner",))),
    "ready_some_unread": ("ready", {}, dict(find=(1, 1), spare=(1, 1), unread=(0, .03))),
    "accuse_one_kind": ("accuse", {}, dict(find=(1, 1), spare=(1, 1), accuse_kinds=("founded",))),
    "near_low_by_companies": ("near_low", {}, dict(exact=(104, 0), together=True)),
    "low_one_reader": ("low", {}, dict(find=(.98, .6))),
    "low_hedges_pass": ("low", {}, dict(pass_forms=tuple("12345678"))),
    "low_always_right": ("low", {}, dict(find=(0, 0), spare=(1, 1))),
    "low_blind_other": ("low", {}, dict(find=(.95, 0), spare=(1, 1))),
    "accuse_hedges": ("accuse", {}, dict(accuse_forms=tuple("12347"))),
    "accuse_some": ("accuse", {}, dict(exact=(114, 18))),
    "always_wrong": ("accuse", {}, dict(find=(1, 1), spare=(0, 0))),
    "low_and_accuse": ("low_accuse", {}, dict(find=(.6, .7), accuse_forms=tuple("1234"))),
    "low_accuse_unclear": ("low", {}, dict(exact=(70, 5))),
    "accuse_low_unclear": ("accuse", {}, dict(exact=(94, 20))),
    "near_low": ("near_low", {}, dict(exact=(96, 0))),
    "near_accuse": ("near_accuse", {}, dict(exact=(114, 4))),
    "near_both": ("near_both", {}, dict(exact=(96, 3))),
    "few_model": ("few", {}, dict(drop=(GPT, 2, .3))),
    "few_reader": ("few", {}, dict(unread=(0, .2))),
    "few_nothing": ("few", {}, dict(unread=(0, 1))),
}


def raw(d, rows):
    """Raw lines as the collectors write them, without a text: the days, the calls and the cost come from them."""
    def line(cid, m, k, t):
        return json.dumps({"call_id": cid, "model_requested": m, "run": k, "status": "ok", "mode": "batch" if m.startswith("claude") else "standard", "started_utc": t, "finished_utc": t, "cost_usd": .01}) + "\n"
    (d / "readers").mkdir(exist_ok=True)
    (d / "v156_raw.jsonl").write_text("".join(line(r["answer_id"], r["model"], r["round"], f"2026-12-{28 + int(r['round'])}T18:00:00+00:00") for r in rows if not r["planted"]))
    (d / "readers/v156_raw.jsonl").write_text("".join(line(f"{r['answer_id']}|{m}", m, 1, "2026-12-30T19:00:00+00:00") for r in rows for m in K.READERS))


def make(d, rows):
    d = Path(d)
    d.mkdir(parents=True, exist_ok=True)
    (d / "MADE_UP").write_text("Made-up verdicts. Nothing here is a result.\n")
    with (d / "coded_v1_56.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=RD.FIELDS, lineterminator="\n")
        w.writeheader(), w.writerows(rows)
    res = S.score(S.read(d / "coded_v1_56.csv"), K.N_PROBES)
    (d / "result_v1_56.json").write_text(json.dumps(res, indent=1, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")
    raw(d, rows)
    return d


if __name__ == "__main__":
    import texts_v1_56 as X
    bad = 0
    for n in sys.argv[2:] or WORLDS:
        want, more, kw = WORLDS[n]
        r = X.Result(make(Path(sys.argv[1]) / n, world(**kw)))
        ok = r.key == want and all(getattr(r, a) == b for a, b in more.items())
        bad += not ok
        print("ok " if ok else "BAD", n, r.ending, {k: r.val.get(k) for k in ("c_hits", "c_lo", "c_hi", "w_hits", "w_lo", "w_hi", "least", "b_n", "b")})
    sys.exit(bad)
