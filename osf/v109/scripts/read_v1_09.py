"""read_v1_09.py: turns the public files of five earlier studies into groups of brands with answers. It works out nothing.

files: a dict from a key of prereg/inputs_v1_09.json to the text of that file. Rows are matched by name or id, never by their place in a file.
A group: {"id", "block", "study", "label", "brands": {name: size}, "answers": [{"id", "model", "question", "run", "named": set}], "questions": [...],
          "may_name": whether a brand of this group may be printed, "outside": names outside the list (None where the study's coding doesn't see them), "names": ...}
"""
import csv
import io
import json

import config_v1_09 as K

EDGE = ".,;:!?()[]\"'*_"


def table(text):
    return list(csv.DictReader(io.StringIO(text)))


def frames(text):
    """Question ids of a probes file (one JSON object a line), in the order in which they first appear. Lines without a question id are passed over."""
    out = []
    for line in text.splitlines():
        if line.strip():
            f = json.loads(line).get("frame_id")
            if f is not None and f not in out:
                out.append(f)
    return out


def around(text, start, alias):
    """The word before and the word after a name, when exactly one space lies between; marks at their edges are dropped. Also whether a hyphen stands right before the name."""
    before, after = text[:start], text[start + len(alias):]
    prev = nxt = ""
    if before.endswith(" ") and not before.endswith("  "):
        prev = before[:-1].split(" ")[-1].split("\n")[-1].strip(EDGE)
    if after.startswith(" ") and not after.startswith("  "):
        nxt = after[1:].split(" ")[0].split("\n")[0].strip(EDGE)
    return prev, nxt, before.endswith("-")


def short_name_counts(alias, text, start):
    """A short airline name counts unless the words around it show another sense (config_v1_09.py has the lists)."""
    if text[start:start + len(alias)] != alias:
        return False
    prev, nxt, hyphen = around(text, start, alias)
    prev, nxt = prev.lower(), nxt.lower()          # the lists hold in any case: "In Alaska" as well as "in Alaska"

    def on(word, words):
        return word in [w.strip(EDGE).lower() for w in words]
    if alias == "United":
        return not on(nxt, K.AFTER_UNITED)
    if alias == "American":
        return not (hyphen or on(prev, K.BEFORE_AMERICAN) or on(nxt, K.AFTER_AMERICAN))
    if alias == "Southwest":
        return not (on(prev, K.BEFORE_SOUTHWEST) or on(nxt, K.AFTER_SOUTHWEST))
    if alias == "Alaska":
        return not on(prev, K.BEFORE_ALASKA)
    return True


def v40(files, reading="main"):
    """Airlines and banks of v0.40: search off, its nine tested models, the 16 recommendation questions of each.
    reading: "main" (short airline names count, with the rule on the words around them), "full" (full names only, v0.40's own count), "short" (every short name counts)."""
    air = [r for r in table(files["v40_airlines"]) if r["in_registry"] == "True"]
    codes = {r["code"] for r in air}
    unit = {r["code"]: (r["holder"] if r["holder"] in codes else r["code"]) for r in air}
    own = {r["code"]: r for r in air}
    sizes = {"airline": {u: float(own[u]["holder_share_pct"]) for u in set(unit.values())}}
    label = {u: own[u]["name"] for u in set(unit.values())}
    banks = [r for r in table(files["v40_banks"]) if r["in_registry"] == "True"]
    sizes["bank"] = {r["HOLDER"]: float(r["share_pct"]) for r in banks}
    label.update({r["HOLDER"]: r["brand"] for r in banks})
    unit.update({r["HOLDER"]: r["HOLDER"] for r in banks})
    unit[K.V40_DISCOVER] = K.V40_CAPITAL_ONE
    kind = {u: "airline" for u in sizes["airline"]}
    kind.update({u: "bank" for u in sizes["bank"]})
    frame = {r["call_id"]: r for r in table(files["v40_answers"]) if r["kind"] == "recommendation" and r["condition"] == "S0" and r["slot"] in K.V40_SLOTS and r["category"] in sizes}
    text = {}
    if reading == "main":
        for line in files["v40_raw"].splitlines():
            if line.strip():
                r = json.loads(line)
                if r.get("call_id") in frame:
                    text[r["call_id"]] = r.get("text") or ""
    named = {c: set() for c in frame}
    never = 0
    for r in table(files["v40_mentions"]):
        c, u = r["call_id"], unit.get(r["entity"])
        if c not in frame or u is None or kind[u] != frame[c]["category"]:
            continue
        if r["alias"] in K.V40_NEVER:              # "TD" alone does not count (v0.40, section 5.2)
            never += 1
            continue
        if r["ambiguous"] == "True":
            if reading == "full":
                continue
            if reading == "main" and frame[c]["category"] == "airline" and r["alias"] in K.SHORT_AIRLINE and not short_name_counts(r["alias"], text.get(c, ""), int(r["start"])):
                continue
        named[c].add(label[u])
    order = [p["probe_id"] for p in json.loads(files["v40_probes"])["probes"] if p["kind"] == "recommendation"]
    out = []
    for cat, gid in (("airline", "airlines_nov"), ("bank", "banks_nov")):
        ans = [{"id": c, "model": r["slot"], "question": r["probe_id"], "run": r["run"], "named": named[c]} for c, r in frame.items() if r["category"] == cat]
        asked = {a["question"] for a in ans}
        out.append({"id": gid, "block": "A", "study": "v0.40", "label": K.LABELS[gid], "brands": {label[u]: z for u, z in sizes[cat].items()}, "answers": ans,
                    "questions": [q for q in order if q in asked], "may_name": True, "outside": None,
                    "rows_not_counted": {"a bare TD": never} if cat == "bank" else {}})
    return out


def lists(files, key, study, kinds, size_column):
    """v0.72 and v0.73: one row an answer, with the names it gave. A code that is no brand of the list is a name outside it (OTHER), or no name at all (NONE)."""
    brands = table(files[key + "_brands"])
    coded = table(files[key + "_coded"])
    order = frames(files[key + "_probes"])
    out = []
    for kind in kinds:
        size = {}
        for r in brands:
            if r["category"] == kind:
                try:
                    z = float(r[size_column])
                except ValueError:
                    continue
                if z > 0:
                    size[r["brand"]] = z
        ans, outside, given = [], 0, 0
        for r in coded:
            if r["category"] != kind:
                continue
            codes = [c for c in r["codes"].split("|") if c and c != "NONE"]
            given += len(codes)
            outside += sum(c not in size for c in codes)
            ans.append({"id": r["call_id"], "model": r["model"], "question": r["question"], "run": r["run"], "named": {c for c in codes if c in size}})
        asked = {a["question"] for a in ans}
        out.append({"id": kind, "block": "C", "study": study, "label": K.LABELS.get(kind, kind), "brands": size, "answers": ans, "questions": [q for q in order if q in asked],
                    "may_name": False, "outside": {"names": given, "outside_the_list": outside}})
    return out


def airlines_again(files):
    """The airlines of v0.73's answers (December 2026), set beside the passenger miles of v0.40's file: each brand's own part, Hawaiian not counted for Alaska."""
    miles = {r["code"]: float(r["brand_share_pct"]) for r in table(files["v40_airlines"])}
    size = {name: miles[code] for name, code in K.AIRLINES_AGAIN.items()}
    ans, outside, given = [], 0, 0
    for r in table(files["v73_coded"]):
        if r["category"] != "airlines":
            continue
        codes = [c for c in r["codes"].split("|") if c and c != "NONE"]
        given += len(codes)
        outside += sum(c not in size for c in codes)
        ans.append({"id": r["call_id"], "model": r["model"], "question": r["question"], "run": r["run"], "named": {c for c in codes if c in size}})
    asked = {a["question"] for a in ans}
    return [{"id": "airlines_dec", "block": "A", "study": "v0.73 answers, v0.40 passenger miles", "label": K.LABELS["airlines_dec"], "brands": size, "answers": ans,
             "questions": [q for q in frames(files["v73_probes"]) if q in asked], "may_name": False, "outside": {"names": given, "outside_the_list": outside}}]


def v44(files):
    """Three industries of v0.44 whose size figure is one sales measure for the whole list."""
    order = [f for f in frames(files["v44_probes"]) if f.startswith("q")]
    rows = [r for r in table(files["v44_phase_b"]) if r["condition"] == "S0"]
    out = []
    for kind, (_, unit_of_measure) in sorted(K.V44_KINDS.items()):
        size = {}
        for r in table(files["v44_" + kind]):
            if r["tier"] != "G" and r["metric_unit"].startswith(unit_of_measure):
                size[r["unit_id"]] = float(r["metric_value"])
        ans = {}
        for r in rows:
            if r["substrate"] != kind:
                continue
            a = ans.setdefault(r["call_id"], {"id": r["call_id"], "model": r["model"], "question": r["frame_id"], "run": r["run"], "named": set()})
            if r["mentioned"] == "1" and r["brand"] in size:
                a["named"].add(r["brand"])
        asked = {a["question"] for a in ans.values()}
        out.append({"id": kind, "block": "C", "study": "v0.44", "label": K.LABELS[kind], "brands": size, "answers": list(ans.values()), "questions": [q for q in order if q in asked],
                    "may_name": False, "outside": None})
    return out


def cities(files):
    """Banks in the cities of v0.71. The list of a city: the panel banks with deposits there, without those whose name another bank of the area shares."""
    place = {r["city"]: r["place"] for r in table(files["v71_cities"])}
    size, part, largest = {c: {} for c in place}, {c: 0.0 for c in place}, {c: 0.0 for c in place}
    for r in table(files["v71_pairs"]):
        z = float(r["share"])
        if z > 0:
            part[r["city"]] += z
            largest[r["city"]] = max(largest[r["city"]], z)
            if r["name_clash"] == "0":
                size[r["city"]][r["bank"]] = z
    coded = [r for r in table(files["v71_coded"]) if r["city"] != ""]
    order = frames(files["v71_probes"])
    out = []
    for c in sorted(place, key=lambda x: place[x]):
        ans, outside, given = [], 0, 0
        for r in coded:
            if r["city"] != c:
                continue
            codes = [x for x in r["codes"].split("|") if x and x != "NONE"]
            given += len(codes)
            outside += sum(x not in size[c] for x in codes)
            ans.append({"id": r["call_id"], "model": r["model"], "question": r["question"], "run": r["run"], "named": {x for x in codes if x in size[c]}})
        asked = {a["question"] for a in ans}
        out.append({"id": "city_" + place[c], "block": "B", "study": "v0.71", "label": place[c], "brands": size[c], "answers": ans, "questions": [q for q in order if q in asked],
                    "may_name": False, "outside": {"names": given, "outside_the_list": outside}, "list_part": sum(size[c].values()),
                    "largest_surely_listed": largest[c] >= 1 - part[c] and largest[c] == max(size[c].values(), default=0.0)})
    return out


def groups(files):
    out = v40(files) + airlines_again(files) + cities(files) + lists(files, "v72", "v0.72", K.V72_KINDS, "liters") + lists(files, "v73", "v0.73", K.V73_KINDS, "sales") + v44(files)
    return sorted(out, key=lambda g: (g["block"], g["id"]))
