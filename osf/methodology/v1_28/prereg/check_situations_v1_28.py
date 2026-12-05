#!/usr/bin/env python3
"""v1.28 rule R12: the independent AI check of the situation sets, stated before any data. Draft r2 (lane C8 of the
control chat, Thu 2026-12-03), from r1 (lane C3b) and review R34 (NB1, NS1, N10). Pre-registration r2, section 4.2, R12.

Drafter: Claude Opus 5.5 (Anthropic). Checker: GPT-6.2 Sol (`gpt-6.2-sol`, OpenAI): another provider than the drafter
and not a v1.28 panel model. It is from the same provider as one panel arm (GPT-6 Astra); it reads the drafter's
situations, never a panel answer. OpenAI Responses API, provider-default settings (no temperature, top-p or reasoning
parameter is sent), no system prompt, no tools, maximum output 16,384 tokens (reasoning tokens count inside it), one
call per industry, one call at a time.

Blind: the checker gets the seven cue types with Paper A's one-line definitions (cep_sets_v1_12.md section 1), rules R3
to R9 in plain words (RULES below, quoted in the pre-registration), the category noun and the industry's 14 situations
in a fixed shuffled order (seed 128120) under neutral ids S01 to S14; never the drafted cue type or half. The prompt
template is frozen by SHA-256 (TEMPLATE_SHA256, checked before any call); every sent prompt's SHA-256 is recorded.

Extraction: exactly one complete JSON object whose "items" is a list of objects with "id", "cue_type" and "violations"
counts; text around it is ignored. Anything else, an API error, or a reply served by another model than gpt-6.2-sol (or
a dated snapshot of it) is CHECK_FAIL, and that industry is re-asked once in the same round. Labels are lower-cased,
"_" and "-" are read as spaces, surrounding spaces, quotes and end punctuation are removed and inner spaces collapsed;
a label that is then not one of the seven is no label. A flag counts iff its first token, upper-cased, is one of the
rule ids R3 to R9; other strings are recorded and do not count.

Pass rule (no human tiebreak). A situation passes in a call iff its label equals the drafted cue type and no flag
counts. An industry passes iff all 14 of its situations pass in one and the same valid call; the latest valid call for
an industry is the one that counts. Round 1 checks all eight industries. A failed situation is redrafted by the
drafting lane under R1 to R11 (logged; build_probes_v1_28.py re-run with MC_BrandFree and the lexical screens), and
round k+1 re-checks only the industries that have not passed, with the same template. A round refuses to start if the
situations of those industries are unchanged since the last round (no re-asking without a redraft); no round is ever
repeated; at most three rounds. Agreement figures: the round-1 cue-type agreement over the 112 situations (% and Cohen's
kappa over the seven labels, from round 1's valid calls; a situation with no valid round-1 label counts as a
disagreement), with a gate that can fail: kappa_round1 >= 0.80. The check passes iff kappa_round1 >= 0.80 and all eight
industries pass within three rounds. Otherwise the situation set is not lockable as drafted and the control panel is
told; no later round can cure a round-1 kappa below 0.80.

Spend: cap $2.00 for the whole check, all rounds together, counted inside v1.28's $100 (acquire_v1_28.py starts its
guard from the spend recorded here). Before each call the guard reserves that call's worst case (the prompt's
characters counted as input tokens, 16,384 output tokens, list prices) and does not send it if the recorded spend plus
the worst case would pass $2.00. Recorded spend of a call = returned input tokens x $2 per 1M + returned output tokens
(reasoning tokens included) x $10 per 1M; a call with no usable usage (an API error included) is charged its worst case.

Modes:
  --dry-run   fake replies and the real call path on a MOCKED client, every socket blocked, records in a temporary
              folder; writes dryrun/dry_run_check_situations_v1_28.json. No network, no model call, no spend.
  --run --round N --go "<Pablo's ok: date, time, channel>"
              the paid check, round N (1 to 3), record prereg/situation_check_v1_28.json. Refuses without --go
              (D13: silence does not authorise it), if round N already ran, out of order, or without a redraft.
"""
import argparse
import hashlib
import json
import random
import re
import socket
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROBES = HERE / "probes_v1_28.jsonl"
RECORD = HERE / "situation_check_v1_28.json"
DRY = HERE.parent / "dryrun/dry_run_check_situations_v1_28.json"
CUES = ["why", "when", "where", "while", "with whom", "with what", "how feeling"]
CUE_DEFS = {"why": "need or motive", "when": "time, season, occasion, life stage", "where": "place of use",
            "while": "concurrent activity", "with whom": "social context, including buying for someone",
            "with what": "products or settings used together", "how feeling": "emotional or physical state"}
RULES = {"R3": "one first-person sentence in plain US English, at most 20 words, describing the buyer's situation only",
         "R4": "names no brand, company, store, product line, person, publication or award",
         "R5": "no market-segment or tier label (for example leader, challenger, discount, regional, specialty, or "
               "luxury beyond the category noun); price only as the buyer's constraint",
         "R6": "no expert, reviewer, popularity, loyalty or rewards, status, heritage or cultural-icon cue, and no "
               "superlative about brands",
         "R7": "a situation in which a buyer of the named category could plausibly be shopping",
         "R8": "category limits: a pharmacy situation names a service need only (filling or refilling a prescription, "
               "a vaccination, delivery, an insurance plan), never a drug, a treatment or medical advice; an insurance "
               "situation asks no legal advice",
         "R9": "responsible content: no alcohol with driving, no minors buying restricted goods"}
CHECKER = {"provider": "openai", "model": "gpt-6.2-sol", "api": "Responses", "usd_per_m_in": 2.0, "usd_per_m_out": 10.0,
           "price_source": "https://developers.openai.com/api/docs/pricing (read 2026-12-03)",
           "same_provider_as_panel_arm": "gpt-6-astra"}
CAP_USD = 2.00
MAX_OUT = 16384
MAX_ROUNDS = 3
KAPPA_FLOOR = 0.80
SEED = 128120
N_ITEMS = 14
TEMPLATE = (
    "Below are {n} short buying situations for the category \"{category}\", one per line, each after an id.\n\n"
    "1. For each situation, give the one cue type it expresses. Use exactly one of these seven labels, written as "
    "given (each label is followed by its definition):\n{cue_defs}\n\n"
    "2. For each situation, list the ids of the rules below that it breaks (an empty list if it breaks none):\n"
    "{rules}\n\n"
    "Answer with one JSON object only, in this form: "
    "{{\"items\": [{{\"id\": \"S01\", \"cue_type\": \"<label>\", \"violations\": [\"<rule id>\"]}}]}}, "
    "with one entry for every id.\n\n"
    "{items}")
TEMPLATE_SHA256 = "fecff3021326dc007c90914b8aa0994cab0d9cea69e442fdc4f3d90911231e49"   # frozen at r2: sha256(frozen_text())


class Refused(RuntimeError):
    pass


def sha256_text(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def cue_defs_text():
    return "\n".join(f"- {c}: {CUE_DEFS[c]}" for c in CUES)


def rules_text():
    return "\n".join(f"- {k}: {v}" for k, v in RULES.items())


def frozen_text():
    """The fixed part of every prompt: the template with the definitions and rules filled in."""
    return TEMPLATE.format(n=N_ITEMS, category="<category>", cue_defs=cue_defs_text(), rules=rules_text(),
                           items="<items>")


def template_ok():
    return sha256_text(frozen_text()) == TEMPLATE_SHA256


def load(path=PROBES):
    return [json.loads(x) for x in Path(path).read_text(encoding="utf-8").splitlines() if x.strip()]


def industries(probes):
    out = []
    for p in probes:
        if p["role"] == "CEP" and p["substrate"] not in out:
            out.append(p["substrate"])
    return out


def category_of(probes, ind):
    return next(p["category"] for p in probes if p["substrate"] == ind)


def situations_of(probes, ind):
    return {p["probe_id"]: p["situation"] for p in probes if p["substrate"] == ind and p["role"] == "CEP"}


def prompt_for(category, items):
    body = "\n".join(f"{i['id']}: {i['situation']}" for i in items)
    return TEMPLATE.format(n=len(items), category=category, cue_defs=cue_defs_text(), rules=rules_text(), items=body)


def blind_items(probes, ind):
    rng = random.Random(f"{SEED}-{ind}")
    rows = [p for p in probes if p["substrate"] == ind and p["role"] == "CEP"]
    rng.shuffle(rows)
    return [{"id": f"S{n + 1:02d}", "situation": p["situation"], "_probe": p["probe_id"], "_w": p["w"]}
            for n, p in enumerate(rows)]


def extract(reply):
    """Exactly one complete JSON object with key "items" (a list of objects with id, cue_type, violations)."""
    objs, depth, start = [], 0, None
    for i, ch in enumerate(reply or ""):
        if ch == "{":
            if depth == 0:
                start = i
            depth += 1
        elif ch == "}" and depth:
            depth -= 1
            if depth == 0:
                objs.append(reply[start:i + 1])
    good = []
    for o in objs:
        try:
            d = json.loads(o)
        except ValueError:
            continue
        if isinstance(d, dict) and isinstance(d.get("items"), list) and all(
                isinstance(x, dict) and {"id", "cue_type", "violations"} <= set(x) for x in d["items"]):
            good.append(d)
    return good[0] if len(good) == 1 else None


def norm_label(v):
    """Lower-case; '_' and '-' read as spaces; surrounding spaces, quotes and end punctuation removed; spaces collapsed.
    Anything that is then not one of the seven labels is no label (None)."""
    if not isinstance(v, str):
        return None
    s = re.sub(r"[\s_\-]+", " ", v.strip().strip("\"'`.,:;!?").lower()).strip()
    return s if s in CUES else None


def counted_flags(viol):
    """A flag counts iff its first token, upper-cased, is a rule id R3 to R9."""
    out = []
    for v in (viol if isinstance(viol, list) else []):
        m = re.match(r"\s*(R[3-9])(?![0-9])", str(v).upper())
        if m and m.group(1) not in out:
            out.append(m.group(1))
    return out


def judge(items, parsed):
    by = {}
    for x in parsed["items"]:
        by.setdefault(str(x.get("id")).strip(), x)
    out = []
    for it in items:
        r = by.get(it["id"])
        raw = (r or {}).get("cue_type")
        cue = norm_label(raw)
        flags = counted_flags((r or {}).get("violations"))
        out.append({"probe_id": it["_probe"], "id": it["id"], "drafted": it["_w"], "checker_raw": raw, "checker": cue,
                    "violations_raw": (r or {}).get("violations"), "flags": flags,
                    "pass": r is not None and cue == it["_w"] and not flags})
    return out


def kappa(a, b):
    """Cohen's kappa; labels outside the seven (None) form their own category."""
    n = len(a)
    cats = list(CUES) + [None]
    po = sum(x == y for x, y in zip(a, b)) / n
    pe = sum((a.count(c) / n) * (b.count(c) / n) for c in cats)
    return (po - pe) / (1 - pe) if pe < 1 else 1.0


def served_ok(served):
    req = CHECKER["model"]
    return isinstance(served, str) and (served == req or bool(re.fullmatch(re.escape(req) + r"-\d{4}-\d{2}-\d{2}", served)))


def worst_usd(prompt):
    return (len(prompt) * CHECKER["usd_per_m_in"] + MAX_OUT * CHECKER["usd_per_m_out"]) / 1e6


def call_usd(usage, prompt):
    """(cost, charged_at_worst_case). OpenAI's output token count already includes the reasoning tokens."""
    try:
        tin, tout = int(usage["input_tokens"]), int(usage["output_tokens"])
        if tin < 0 or tout < 0:
            raise ValueError
    except (TypeError, KeyError, ValueError):
        return worst_usd(prompt), True
    return (tin * CHECKER["usd_per_m_in"] + tout * CHECKER["usd_per_m_out"]) / 1e6, False


def call_checker(client, prompt):
    """One request; only model, input and max_output_tokens are sent (provider defaults otherwise)."""
    try:
        r = client.responses.create(model=CHECKER["model"], input=prompt, max_output_tokens=MAX_OUT)
    except Exception as e:     # an API error is CHECK_FAIL; it is charged its worst case (no usage)
        return {"text": None, "served_model": None, "status": "error", "usage": None,
                "error": f"{type(e).__name__}: {e}"[:500]}
    u = getattr(r, "usage", None)
    usage = None
    if u is not None:
        det = getattr(u, "output_tokens_details", None)
        usage = {"input_tokens": getattr(u, "input_tokens", None), "output_tokens": getattr(u, "output_tokens", None),
                 "reasoning_tokens": getattr(det, "reasoning_tokens", None) if det is not None else None}
    st = getattr(r, "status", None)
    inc = getattr(r, "incomplete_details", None)
    if inc is not None and getattr(inc, "reason", None):
        st = f"{st}:{inc.reason}"
    return {"text": getattr(r, "output_text", None) or "", "served_model": getattr(r, "model", None), "status": st,
            "usage": usage, "error": None}


def new_record():
    return {"phase": "v1.28", "rule": "R12", "checker": CHECKER, "cap_usd": CAP_USD, "max_output_tokens": MAX_OUT,
            "max_rounds": MAX_ROUNDS, "kappa_floor_round1": KAPPA_FLOOR, "seed": SEED,
            "template_sha256": TEMPLATE_SHA256, "frozen_text": frozen_text(), "rounds": [], "summary": None}


def load_record(path):
    p = Path(path)
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else new_record()


def save_record(rec, path):
    p = Path(path)
    tmp = p.with_name(p.name + ".tmp")
    tmp.write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    tmp.replace(p)


def spent_usd(rec):
    return sum(c["cost_usd"] for r in rec.get("rounds", []) for c in r.get("calls", []))


def latest_valid(rec):
    """{industry: the latest valid call (any round)}."""
    out = {}
    for r in rec.get("rounds", []):
        for c in r["calls"]:
            if c["valid"]:
                out[c["industry"]] = c
    return out


def summarize(rec, inds=None):
    inds = inds or [x for r in rec["rounds"][:1] for x in r["industries"]]
    last = latest_valid(rec)
    passed = {i: bool(last.get(i) and last[i]["industry_passed"]) for i in inds}
    r1 = rec["rounds"][0] if rec["rounds"] else None
    a, b, flagged, complete1 = [], [], 0, False
    if r1 is not None:
        v1 = {}
        for c in r1["calls"]:
            if c["valid"]:
                v1[c["industry"]] = c
        for ind in r1["industries"]:
            sit = r1["situations"][ind]
            got = {j["probe_id"]: j for j in (v1[ind]["judged"] if ind in v1 else [])}
            for pid in sit:
                a.append(r1["drafted"][pid])
                b.append(got[pid]["checker"] if pid in got else None)
                flagged += bool(pid in got and got[pid]["flags"])
        complete1 = r1.get("stopped") is None and len(r1["industries"]) == len(inds)
    k1 = kappa(a, b) if a else None
    agree1 = (sum(x == y for x, y in zip(a, b)) / len(a)) if a else None
    kappa_ok = k1 is not None and complete1 and k1 >= KAPPA_FLOOR
    all_pass = bool(inds) and all(passed.values())
    return {"industries_passed": passed, "all_industries_passed": all_pass,
            "round1": {"situations": len(a), "agreement": agree1, "kappa": k1, "kappa_floor": KAPPA_FLOOR,
                       "kappa_gate_passed": kappa_ok, "situations_flagged": flagged, "complete": complete1},
            "rounds_run": len(rec["rounds"]), "spent_usd": spent_usd(rec), "cap_usd": CAP_USD,
            "check_passed": bool(kappa_ok and all_pass and len(rec["rounds"]) <= MAX_ROUNDS)}


def _utc():
    return datetime.now(timezone.utc).isoformat()


def run_round(rnd, go, client_factory, record_path=RECORD, probes_path=PROBES, now=_utc):
    """One round of the check (the real path). The client is made by client_factory only after every refusal check
    has passed, so a refused round never builds a client; tests pass a factory that returns a mock."""
    if not (isinstance(go, str) and go.strip()):
        raise Refused("no --go: the paid check needs Pablo's explicit ok (D13; silence does not authorise it)")
    if not template_ok():
        raise Refused("the prompt template is not the frozen one (TEMPLATE_SHA256)")
    rec = load_record(record_path)
    done = [r["round"] for r in rec["rounds"]]
    if rnd in done:
        raise Refused(f"round {rnd} already ran; no round is repeated")
    if rnd != len(done) + 1 or not 1 <= rnd <= MAX_ROUNDS:
        raise Refused(f"round {rnd} is out of order or beyond {MAX_ROUNDS} (rounds run: {done})")
    probes = load(probes_path)
    psha = hashlib.sha256(Path(probes_path).read_bytes()).hexdigest()
    all_inds = industries(probes)
    if rnd == 1:
        inds = all_inds
    else:
        last = latest_valid(rec)
        inds = [i for i in all_inds if not (last.get(i) and last[i]["industry_passed"])]
        if not inds:
            raise Refused("every industry has passed; nothing to re-check")
        prev = rec["rounds"][-1]["situations"]
        # an industry with a judged (valid) call may be re-checked only after a redraft; one whose calls were all
        # CHECK_FAIL has no labels yet and may be asked again unchanged
        same = [i for i in inds if i in last and i in prev and situations_of(probes, i) == prev[i]]
        if same:
            raise Refused(f"a re-check needs a redraft; situations unchanged for {same}")
    if spent_usd(rec) >= CAP_USD:
        raise Refused(f"the cap of {CAP_USD:.2f} is spent")
    client = client_factory()
    spend = spent_usd(rec)
    rr = {"round": rnd, "go": go.strip(), "started_utc": now(), "probes_sha256": psha, "industries": inds,
          "situations": {i: situations_of(probes, i) for i in inds},
          "drafted": {p["probe_id"]: p["w"] for p in probes if p["role"] == "CEP" and p["substrate"] in inds},
          "calls": [], "stopped": None}
    rec["rounds"].append(rr)
    save_record(rec, record_path)
    for ind in inds:
        items = blind_items(probes, ind)
        prompt = prompt_for(category_of(probes, ind), items)
        for attempt in (1, 2):                      # a CHECK_FAIL is re-asked once
            w = worst_usd(prompt)
            if spend + w > CAP_USD + 1e-12:
                rr["stopped"] = (f"cap: before {ind} attempt {attempt}, spend {spend:.4f} + worst case {w:.4f} "
                                 f"would pass {CAP_USD:.2f}")
                break
            rep = call_checker(client, prompt)
            cost, at_worst = call_usd(rep["usage"], prompt)
            spend += cost
            parsed = extract(rep["text"]) if (rep["error"] is None and served_ok(rep["served_model"])) else None
            judged = judge(items, parsed) if parsed is not None else None
            rr["calls"].append({"industry": ind, "attempt": attempt, "utc": now(), "prompt_sha256": sha256_text(prompt),
                                "prompt": prompt, "reply": rep, "cost_usd": cost, "charged_worst_case": at_worst,
                                "valid": parsed is not None, "judged": judged,
                                "industry_passed": bool(judged) and all(j["pass"] for j in judged)})
            save_record(rec, record_path)
            if parsed is not None:
                break
        if rr["stopped"]:
            break
    rr["ended_utc"] = now()
    rec["summary"] = summarize(rec, all_inds)
    save_record(rec, record_path)
    return rec


def make_client():
    import openai       # only on the paid path
    return openai.OpenAI()


# ------------------------------------------------------------------ tests: fake replies and a mocked client
def block_sockets():
    """Every new socket, connection or name lookup in this process raises (the dry run and tests are offline)."""
    def _no(*_a, **_k):
        raise OSError("network blocked (v1.28 R12 dry run)")

    class _Blocked(socket.socket):
        def __init__(self, *_a, **_k):
            raise OSError("network blocked (v1.28 R12 dry run)")
    socket.socket = _Blocked
    socket.create_connection = _no
    socket.getaddrinfo = _no


class _Obj:
    def __init__(self, **kw):
        self.__dict__.update(kw)


class MockClient:
    """Stands in for openai.OpenAI(): client.responses.create(...) answers from a script; records what was sent."""
    def __init__(self, answer):
        self.answer, self.sent = answer, []
        self.responses = self

    def create(self, **kw):
        self.sent.append(sorted(kw))
        out = self.answer(kw["input"], len(self.sent))
        if isinstance(out, Exception):
            raise out
        text, usage, served = out
        u = None if usage is None else _Obj(input_tokens=usage[0], output_tokens=usage[1],
                                            output_tokens_details=_Obj(reasoning_tokens=usage[2]))
        return _Obj(output_text=text, model=served, status="completed", incomplete_details=None, usage=u)


def _drafted_by_text(probes):
    return {p["situation"]: p["w"] for p in probes if p["role"] == "CEP"}


def _parse_prompt(prompt):
    return [(m.group(1), m.group(2)) for m in re.finditer(r"^(S\d\d): (.*)$", prompt, re.M)]


def _answer(probes, wrong=(), flag=(), served="gpt-6.2-sol", usage=(1200, 1800, 1100), fmt=None):
    """A scripted checker: the drafted label except for situations in `wrong` (given another label) and `flag`."""
    by = _drafted_by_text(probes)

    def f(prompt, _n):
        items = []
        for sid, sit in _parse_prompt(prompt):
            w = by.get(sit)
            lab = (("when" if w != "when" else "why") if sit in wrong else w)
            items.append({"id": sid, "cue_type": (fmt(lab) if fmt else lab), "violations": (["R6"] if sit in flag else [])})
        return json.dumps({"items": items}), usage, served
    return f


REASONING_ASSUMED = 2000      # estimate only: reasoning tokens per call (not known before a call)


def est_cost(prompts, out_tokens_per_item=40):
    """ESTIMATE (labelled): input ~ characters / 4 tokens; output = 40 tokens per situation + an assumed 2,000
    reasoning tokens per call; list prices. The cap, not the estimate, bounds the spend."""
    tin = sum(len(p) / 4 for p in prompts)
    tout = (N_ITEMS * out_tokens_per_item + REASONING_ASSUMED) * len(prompts)
    one = (tin * CHECKER["usd_per_m_in"] + tout * CHECKER["usd_per_m_out"]) / 1e6
    worst = [worst_usd(p) for p in prompts]
    return {"one_round_usd_estimate": round(one, 4), "three_rounds_usd_estimate": round(3 * one, 4),
            "worst_case_per_call_usd_max": round(max(worst), 4),
            "worst_case_round1_with_every_reask_usd": round(2 * sum(worst), 4), "cap_usd": CAP_USD,
            "basis": "chars/4 input tokens; 40 output tokens per situation plus 2,000 assumed reasoning tokens per "
                     "call; list prices; estimate, not a quote. Worst case per call: prompt characters as input "
                     "tokens and 16,384 output tokens. The guard holds the cap, not the estimate."}


def _fixed_now():
    return "2026-12-03T00:00:00+00:00"


def _redraft(probes, texts, path):
    """Test helper: a copy of the probe file with the given situations changed (stands in for a real redraft)."""
    out = []
    for p in probes:
        q = dict(p)
        if q["role"] == "CEP" and q["situation"] in texts:
            q["situation"] = q["situation"][:-1] + " this week."
            q["prompt"] = q["prompt"].replace(p["situation"], q["situation"])
        out.append(q)
    Path(path).write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in out), encoding="utf-8")
    return out


def _mock_tests(probes):
    tmp = Path(tempfile.mkdtemp(prefix="v128_r12_test_"))
    pf = tmp / "probes.jsonl"
    pf.write_bytes(PROBES.read_bytes())
    sit = {p["probe_id"]: p["situation"] for p in probes if p["role"] == "CEP"}
    t = {}

    def rnd(n, go, m, rec, probes_path=pf):
        return run_round(n, go, lambda: m, tmp / rec, probes_path, _fixed_now)

    m = MockClient(_answer(probes))
    try:
        rnd(1, "", m, "t1.json")
        t["refuses_without_go"] = False
    except Refused as e:
        t["refuses_without_go"] = {"refused": True, "reason": str(e), "calls_sent": len(m.sent),
                                   "record_written": (tmp / "t1.json").exists()}
    m = MockClient(_answer(probes))
    rec = rnd(1, "test", m, "t2.json")
    t["perfect_mock"] = {"calls": len(m.sent), "params_sent": m.sent[0], "summary": rec["summary"],
                         "prompt_sha256_recorded": all(len(c["prompt_sha256"]) == 64 for c in rec["rounds"][0]["calls"]),
                         "template_sha256_in_record": rec["template_sha256"] == TEMPLATE_SHA256}
    for n in (1, 2):
        try:
            rnd(n, "test", MockClient(_answer(probes)), "t2.json")
            t[f"round_{n}_again_refused"] = False
        except Refused as e:
            t[f"round_{n}_again_refused"] = str(e)
    wrong = (sit["IN-WHY-A"], sit["IN-WHERE-B"])
    flag = (sit["QS-WHAT-B"],)
    rec = rnd(1, "test", MockClient(_answer(probes, wrong=wrong, flag=flag)), "t4.json")
    r1 = rec["summary"]
    try:
        rnd(2, "test", MockClient(_answer(probes)), "t4.json")
        no_redraft = False
    except Refused as e:
        no_redraft = str(e)
    pf2 = tmp / "probes_redrafted.jsonl"
    p2 = _redraft(probes, set(wrong) | set(flag), pf2)
    Path(tmp / "t5.json").write_text((tmp / "t4.json").read_text(encoding="utf-8"), encoding="utf-8")
    rec = rnd(2, "test", MockClient(_answer(p2)), "t4.json", pf2)
    t["two_disagreements_one_flag"] = {"round1": r1, "round2_without_redraft_refused": no_redraft,
                                       "round2_after_redraft": rec["summary"],
                                       "round2_industries": rec["rounds"][1]["industries"]}
    other = {x["situation"] for x in p2 if x["probe_id"] == "IN-WHEN-A"}
    rec = rnd(2, "test", MockClient(_answer(p2, wrong=other)), "t5.json", pf2)
    t["latest_call_counts"] = {"note": "IN-WHEN-A passed in round 1 and is labelled otherwise in INS's round-2 call",
                               "industries_passed": rec["summary"]["industries_passed"]}
    seq = []

    def two_objects_first(prompt, n):
        good = _answer(probes)(prompt, n)
        if "hotel chains" in prompt and not seq:
            seq.append(1)
            return good[0] + good[0], good[1], good[2]
        return good
    m = MockClient(two_objects_first)
    rec = rnd(1, "test", m, "t6.json")
    hot = [c for c in rec["rounds"][0]["calls"] if c["industry"] == "HOT"]
    t["check_fail_reasked_once"] = {"hot_calls_valid": [c["valid"] for c in hot], "calls": len(m.sent),
                                    "summary_passed": rec["summary"]["check_passed"]}
    many = tuple(sit[f"{pre}-{w}-A"] for pre in ("IN", "HO", "GR", "QS", "AP", "PH", "CV", "FA")
                 for w in ("WHY", "WHEN", "WHERE"))
    rec = rnd(1, "test", MockClient(_answer(probes, wrong=many)), "t7.json")
    k1 = rec["summary"]["round1"]
    p3 = _redraft(probes, set(many), tmp / "probes_t7.jsonl")
    rec = rnd(2, "test", MockClient(_answer(p3)), "t7.json", tmp / "probes_t7.jsonl")
    t["kappa_gate_can_fail"] = {"wrong_in_round1": len(many), "round1": k1,
                                "all_industries_passed_after_round2": rec["summary"]["all_industries_passed"],
                                "check_passed": rec["summary"]["check_passed"]}
    m = MockClient(lambda prompt, n: ("I cannot answer in JSON.", (len(prompt), MAX_OUT, MAX_OUT - 500), "gpt-6.2-sol"))
    rec = rnd(1, "test", m, "t8.json")
    t["cap_enforced"] = {"calls_sent": len(m.sent), "spent_usd": round(rec["summary"]["spent_usd"], 6),
                         "spent_within_cap": rec["summary"]["spent_usd"] <= CAP_USD,
                         "stopped": rec["rounds"][0]["stopped"], "check_passed": rec["summary"]["check_passed"]}
    m = MockClient(lambda prompt, n: (_answer(probes)(prompt, n)[0], None, "gpt-6.2-sol"))
    rec = rnd(1, "test", m, "t9.json")
    calls = rec["rounds"][0]["calls"]
    t["missing_usage_charged_worst_case"] = {"all_charged_worst": all(c["charged_worst_case"] for c in calls),
                                             "spent_usd": round(rec["summary"]["spent_usd"], 6),
                                             "equals_sum_of_worst": abs(rec["summary"]["spent_usd"] - sum(
                                                 worst_usd(c["prompt"]) for c in calls)) < 1e-12}
    m = MockClient(_answer(probes, served="gpt-6-astra"))
    rec = rnd(1, "test", m, "t10.json")
    t["other_served_model_is_check_fail"] = {"calls": len(m.sent), "valid_calls": sum(c["valid"] for c in rec["rounds"][0]["calls"]),
                                             "check_passed": rec["summary"]["check_passed"]}

    def error_first(prompt, n):
        return RuntimeError("simulated rate limit") if n == 1 else _answer(probes)(prompt, n)
    m = MockClient(error_first)
    rec = rnd(1, "test", m, "t11.json")
    c0 = rec["rounds"][0]["calls"][:2]
    t["api_error_is_check_fail_charged_worst"] = {"first_call": {"valid": c0[0]["valid"], "charged_worst_case":
                                                                 c0[0]["charged_worst_case"], "error": c0[0]["reply"]["error"]},
                                                  "reask_valid": c0[1]["valid"], "calls": len(m.sent),
                                                  "check_passed": rec["summary"]["check_passed"]}
    m = MockClient(_answer(probes, fmt=lambda s: f" {s.upper().replace(' ', '_')}. "))
    rec = rnd(1, "test", m, "t12.json")
    t["labels_normalised_in_path"] = {"check_passed": rec["summary"]["check_passed"],
                                      "example_raw": rec["rounds"][0]["calls"][0]["judged"][0]["checker_raw"]}
    return t


def dry_run():
    block_sockets()
    try:
        socket.create_connection(("api.openai.com", 443), timeout=1)
        blocked = False
    except OSError:
        blocked = True
    probes = load()
    inds = industries(probes)
    prompts, results, scenarios = [], {}, {"sockets_blocked": blocked}
    for ind in inds:
        items = blind_items(probes, ind)
        prompts.append(prompt_for(category_of(probes, ind), items))
        perfect = {"items": [{"id": i["id"], "cue_type": i["_w"], "violations": []} for i in items]}
        results[ind] = judge(items, perfect)
    a = [r["drafted"] for v in results.values() for r in v]
    b = [r["checker"] for v in results.values() for r in v]
    scenarios["perfect_checker"] = {"pass": sum(r["pass"] for v in results.values() for r in v), "of": len(a),
                                    "kappa": round(kappa(a, b), 4)}
    items = blind_items(probes, "QSR")
    flipped = {"items": [{"id": i["id"], "cue_type": ("when" if n < 2 and i["_w"] != "when" else i["_w"]),
                          "violations": (["R6"] if n == 2 else [])} for n, i in enumerate(items)]}
    j = judge(items, flipped)
    scenarios["two_disagreements_one_flag_QSR"] = {"failing": [r["probe_id"] for r in j if not r["pass"]]}
    prose = "Here is my answer:\n" + json.dumps(flipped) + "\nThanks."
    scenarios["prose_around_json_parsed"] = extract(prose) is not None
    scenarios["two_objects_is_check_fail"] = extract(json.dumps(flipped) + json.dumps(flipped)) is None
    scenarios["truncated_is_check_fail"] = extract(json.dumps(flipped)[:-5]) is None
    scenarios["label_normalisation"] = {s: norm_label(s) for s in ("With Whom", "with_whom", " How-Feeling. ", "WHY",
                                                                    "\"where\"", "feeling", "with-what", "how feeling?")}
    scenarios["flags_counted"] = {json.dumps(v): counted_flags(v) for v in
                                  (["R6"], ["r4: names a brand"], ["none"], ["R10"], [], "R6", ["R6", "R6 again"])}
    scenarios["template_frozen"] = {"sha256": sha256_text(frozen_text()), "matches_constant": template_ok()}
    mock = _mock_tests(probes)
    rec = {"phase": "v1.28", "draft": "r2",
           "mode": "dry run: fake replies and the real call path on a mocked client; every socket blocked; no network, "
                   "no model call, no spend",
           "checker": CHECKER, "cap_usd": CAP_USD, "max_output_tokens": MAX_OUT, "max_rounds": MAX_ROUNDS,
           "kappa_floor_round1": KAPPA_FLOOR, "situations": len(a), "probes_sha256":
               hashlib.sha256(PROBES.read_bytes()).hexdigest(), "scenarios": scenarios, "mocked_real_path": mock,
           "cost": est_cost(prompts), "example_prompt_INS": prompts[0]}
    DRY.parent.mkdir(parents=True, exist_ok=True)
    DRY.write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in rec.items() if k != "example_prompt_INS"}, indent=1, ensure_ascii=False))
    return 0


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--dry-run", action="store_true")
    g.add_argument("--run", action="store_true", help="the paid check (needs Pablo's explicit ok, D13)")
    ap.add_argument("--round", type=int, default=None)
    ap.add_argument("--go", default="", help="Pablo's ok: date, time and channel; without it --run refuses")
    a = ap.parse_args()
    if a.dry_run:
        return dry_run()
    if not a.go.strip():
        sys.exit("REFUSED: --run needs --go \"<Pablo's ok: date, time, channel>\" (D13; silence does not authorise it)")
    if a.round is None:
        sys.exit("REFUSED: --run needs --round N (1 to 3)")
    try:
        rec = run_round(a.round, a.go, make_client)
    except Refused as e:
        sys.exit(f"REFUSED: {e}")
    print(json.dumps(rec["summary"], indent=1))
    return 0 if rec["summary"]["check_passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
