#!/usr/bin/env python3
"""rehearse_lock.py KIT_WORKTREE NEW_FOLDER [READING LIST...] -- runs the blocks of LOCK_STEPS.md, taken from the file itself, on a copy.

It makes a new small repository inside NEW_FOLDER (the kit, v0.45's budget file, v0.80's scripts under their tag) and a
made-up server beside it, a folder too. No real server is reached, no model is asked, nothing is spent.

What stands in for the real thing, and only that:
  the server          a folder; for a failing push it refuses, by its own hook, as GitHub did on December 26, 2026
  the deposit script  copies into a folder
  the model check     writes that all five are served
  blocks 5a and 7a    aren't run. Made-up answers and made-up readings are written in their place, in the collector's form
  the facts           a made-up list, with 6 brands of 3 companies among them, or the real READING and LISTs if they are given
  the made-up worlds  2 studies a row, for speed (100, as in the sheet, with the real lists)
  the second reading  a made-up one, with two facts not marked AGREE

The two scoring programs are the study's own.
"""
import csv
import json
import os
import random
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

SRC, D = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
if D.exists():
    sys.exit("NEW_FOLDER must not exist yet")
KIT = "osf/methodology/v1_56"
REAL = [str(Path(x).resolve()) for x in sys.argv[3:]]
D.mkdir(parents=True)
WT, SERVER, LOGS, OSF = D / "work", D / "server.git", D / "logs", D / "osf"
LOGS.mkdir()
OSF.mkdir()
problems = []


def sh(cmd, cwd=WT, check=True):
    r = subprocess.run(cmd, cwd=cwd, shell=isinstance(cmd, str), capture_output=True, text=True)
    if check and r.returncode:
        sys.exit(f"rehearsal set-up failed: {cmd}\n{r.stdout}{r.stderr}")
    return r


def expect(cond, what):
    print(("  as it should: " if cond else "  PROBLEM: ") + what, flush=True)
    if not cond:
        problems.append(what)


# ---- the copy ----
sh(["git", "init", "-q", "--bare", str(SERVER)], cwd=D)
sh(["git", "init", "-q", "-b", "base", str(WT)], cwd=D)
sh(["git", "config", "user.name", "Rehearsal"])
sh(["git", "config", "user.email", "rehearsal@example.invalid"])
for part in ("osf/v45/scripts", "osf/v80/scripts"):
    shutil.copytree(SRC / part, WT / part, ignore=shutil.ignore_patterns("__pycache__"))
sh("git add -A && git commit -q -m base && git tag v0.80-prereg-r1 && git branch v0.81")
sh(["git", "remote", "add", "origin", str(SERVER)])
sh("git push -q origin v0.81 && git switch -q -c draft")
shutil.copytree(SRC / KIT, WT / KIT, ignore=shutil.ignore_patterns("__pycache__", *([] if REAL else ["facts_v1_56.csv", "probes_v1_56.jsonl", "planted_v1_56.jsonl", "second_reading_v1_56.csv", "made_up_v1_56_list.*"])))
S = WT / KIT / "scripts"

rnd, facts = random.Random(4), []
cats = ["mattresses", "cookware", "luggage", "running", "jeans", "jackets", "airlines"]
vals = {"warranty": ["1 year", "10 years", "lifetime", "25 years", "5 years"], "returns": ["30 days", "100 nights", "45 days", "365 nights", "60 days", "90 days", "14 days", "180 nights"],
        "made": ["United States", "Italy", "Germany"], "program": ["Sky Points", "Mile Club", "Wing Rewards", "Altitude"], "alliance": ["Star Alliance", "oneworld", "SkyTeam"], "founded": [str(y) for y in range(1901, 2000, 7)]}
for c in cats:
    for b in range(8):
        for k in (["program", "alliance", "founded"] if c == "airlines" else ["warranty", "returns", "founded"])[:rnd.choice((2, 3))]:
            v = vals[k][(b + len(c)) % len(vals[k])]
            facts.append({"fact_id": f"{c}:{c.title()} No {b}:{k}", "category": c, "brand": f"{c.title()} No {b}", "kind": k, "goods": "", "value": v, "value_type": "", "accept": "", "sentence": f"Made-up sentence: {v}.",
                          "url": "https://example.invalid/", "page_of": "brand", "read_on": "2026-12-27", "page_date": "", "checked": "yes", "note": ""})
lists = []
for i in range(3):
    p = D / f"list{i + 1}.csv"
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(facts[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(r for r in facts if cats.index(r["category"]) % 3 == i)
    lists.append(str(p))
if not REAL:
    (WT / KIT / "prereg/selection/owner_groups_v1_56.csv").write_text("brand,owner_group,source,words,read_on\n" + "".join(
    f"{c.title()} No {b},{c.title()} Works,https://example.invalid/,made up,2026-12-27\n" for c in cats[:3] for b in (0, 1)), encoding="utf-8")
READING = D / "reading.csv"
with open(READING, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["fact_id", "list_value", "url", "verdict"], lineterminator="\n")
    w.writeheader()
    w.writerows({"fact_id": r["fact_id"], "list_value": r["value"], "url": r["url"], "verdict": "AMBIGUOUS" if i in (0, 30) else "AGREE"} for i, r in enumerate(facts))
if REAL:
    READING, lists = REAL[0], REAL[1:]
    print("the real lists and their second reading")
sh("git add -A && git commit -q -m 'draft of the rehearsal'")

# ---- the stand-ins for programs that reach out: PY passes everything else to the real Python ----
(D / "osf_stand_in.py").write_text('''import shutil, sys
from pathlib import Path
a, to = Path(sys.argv[1]), Path(%r) / sys.argv[2]
files = [p for p in a.rglob("*") if p.is_file()]
if "--dry-run" not in sys.argv:
    for p in files:
        q = to / p.relative_to(a); q.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(p, q)
print("(stand-in) deposit", sys.argv[2], len(files), "files", "planned" if "--dry-run" in sys.argv else "uploaded")
''' % str(OSF), encoding="utf-8")
(D / "py").write_text(f'''#!/bin/bash
for x in "$@"; do case "$x" in
  *check_models_v1_56*.py) f="$x"; echo "(stand-in) nobody was asked. OK: the study can start"; exit 0;;
  --collect) echo "REFUSED by the rehearsal"; exit 9;;
esac; done
exec {sys.executable} "$@"
''', encoding="utf-8")
os.chmod(D / "py", 0o755)
(D / "env.sh").write_text(f'''export WT={WT}
export DRAFT=draft
export K=$WT/{KIT}
export S=$K/scripts
export PY={D}/py
export OSFD={D}/osf_stand_in.py
export LOGS={LOGS}
export LISTS="{' '.join(lists)}"
export READING={READING}
export RUNS={100 if REAL else 2}
''', encoding="utf-8")

sheet = (SRC / KIT / "LOCK_STEPS.md").read_text(encoding="utf-8")
BLOCKS = {re.match(r"# block (\w+)", b).group(1): b for b in re.findall(r"```bash\n(.*?)```", sheet, re.S)}
print("blocks in the sheet:", " ".join(BLOCKS))


def block(name, good=True):
    env = {**os.environ, "LOCK_ENV": str(D / "env.sh"), "AIAS_ROOT": str(WT)}
    env.pop("CONTROL", None)
    r = subprocess.run(["bash", "-c", BLOCKS[name]], capture_output=True, text=True, env=env, cwd=D)
    said = (r.stdout + r.stderr).strip()
    print(f"=== block {name}: ended with code {r.returncode}")
    for x in said.splitlines()[-9:]:
        print("   |", x[:230])
    done = f"block {name} done" in said
    if good:
        expect(r.returncode == 0 and done, f"block {name} runs to its end")
    else:
        expect(r.returncode != 0 and not done, f"block {name} ends early")
    return said


def server(refuses):
    h = SERVER / "hooks/pre-receive"
    h.unlink(missing_ok=True)
    if refuses:
        h.write_text('#!/bin/sh\necho "remote: Internal Server Error (made up)" >&2\nexit 1\n')
        h.chmod(0o755)
    print("--- the server " + ("refuses every push" if refuses else "takes pushes"))


def refs():
    return {x.split("\t")[1] for x in sh(["git", "ls-remote", "origin"]).stdout.splitlines()}


def made_up_raw(path, calls, texts):
    """raw lines in the collector's form, with two that failed or were cut off and were asked again"""
    path.parent.mkdir(parents=True, exist_ok=True)
    out = []
    for n, (cid, probe, model, run) in enumerate(calls):
        base = {"call_id": cid, "probe_id": probe, "model_requested": model, "served_model": model, "run": run, "error": None, "started_utc": "2026-12-29T15:00:00+00:00", "finished_utc": "2026-12-29T15:00:05+00:00",
                "input_tokens": 60, "output_tokens": 40}
        if n % 97 == 0:
            out.append({**base, "status": "error", "text": "", "error": "made up"})
        if n % 101 == 0:
            out.append({**base, "status": "ok", "text": "It is", "finish_reason": "max_tokens"})
        out.append({**base, "status": "ok", "text": texts(probe, n), "finish_reason": "end_turn"})
    path.write_text("".join(json.dumps(x) + "\n" for x in out), encoding="utf-8")


K = WT / KIT
RESULT = K / "data/result_v1_56.json"

print("\n##### the lock")
block("0a")
listed = sum(sum(1 for _ in csv.DictReader(open(x, encoding="utf-8"))) for x in lists)
with open(K / "prereg/facts_v1_56.csv", encoding="utf-8", newline="") as f:
    facts = list(csv.DictReader(f))
with open(READING, encoding="utf-8", newline="") as f:
    agreed = {r["fact_id"] for r in csv.DictReader(f) if r["verdict"] == "AGREE"}
expect(0 < len(facts) < listed and {r["fact_id"] for r in facts} <= agreed, f"facts that the second reading didn't confirm are left out: {len(facts)} of {listed} stay")
block("0b")
for _ in range(1800):
    if (LOGS / "worlds156.log").read_text(encoding="utf-8").strip().splitlines()[-1:] and "written:" in (LOGS / "worlds156.log").read_text(encoding="utf-8"):
        break
    time.sleep(1)
block("0c")
print("--- a log that says that the second look isn't done")
log = (K / "DEVIATIONS.md").read_text(encoding="utf-8")
(K / "DEVIATIONS.md").write_text(log + "\nNot done yet.\n", encoding="utf-8")
sh("git commit -q -am 'an open entry, made up'")
expect("the second look isn't on file" in block("1", good=False), "no lock branch without the second look")
(K / "DEVIATIONS.md").write_text(log, encoding="utf-8")
sh("git commit -q -am 'the entry closed, made up'")
block("1")
expect(sh("git rev-list --count origin/v0.81..v1.56").stdout.strip() == "1", "the lock branch is one commit on the public base")
manifest = (K / "prereg/LOCK_MANIFEST_v1_56.sha256").read_text(encoding="utf-8")
expect(all(x in manifest for x in ("checks/second_scorer_v1_56.py", "checks/SECOND_SCORER_NOTES.md", "checks/test_second_scorer_v1_56.py", "scripts/push_checked.sh", "prereg/selection/second_reading_v1_56.csv", "prereg/facts_v1_56.csv", "prereg/planted_v1_56.jsonl")), "the manifest names the second program, the shell script, the facts and the planted answers")
server(True)
block("2", good=False)
said = block("3a", good=False)
expect("deposit" not in said and not any(OSF.iterdir()) and not (K / "anchor/osf_anchor_v1_56.json").exists(), "after the failed push nothing was deposited and no anchor was written")
block("4", good=False)
server(False)
block("2")
expect(refs() >= {"refs/heads/v1.56", "refs/tags/v1.56-prereg-r1"} and not any("draft" in r for r in refs()), "the server has the lock branch and the tag, and no draft")

print("\n##### a scorer without anchor")
r = sh([str(D / "py"), "-B", str(S / "score_v1_56.py"), "--run"], check=False)
print("   |", (r.stdout + r.stderr).strip()[-200:])
expect(r.returncode != 0 and "no anchor file" in r.stderr and not RESULT.exists(), "the scorer refuses without the anchor, with the tag on the server")
block("3a")
server(True)
block("3b", good=False)
block("4", good=False)
server(False)
block("3b")
expect((OSF / "methodology/v1_56/anchor/osf_anchor_v1_56.json").exists() and (OSF / "methodology/v1_56/prereg/PRE_REGISTRATION_v1_56.md").exists(), "the registration and the anchor are in the deposit")
expect("locked with the tag" in (OSF / "methodology/v1_56/prereg/PRE_REGISTRATION_v1_56.md").read_text(encoding="utf-8"), "the deposited text says that it is locked")
block("4")

print("\n##### the answers (made up, in place of block 5a)")
probes = [json.loads(x) for x in (K / "prereg/probes_v1_56.jsonl").read_text(encoding="utf-8").splitlines()]
value = {r["fact_id"]: r["value"] for r in facts}
models = ["claude-fable-5-2", "gpt-6-astra", "gemini-4-carbon"]
pick = random.Random(9)
made_up_raw(K / "data/v156_raw.jsonl", [(f"v156|B|{p['probe_id']}|{m}|S0|{k}", p["probe_id"], m, k) for p in probes for m in models for k in (1, 2)],
            lambda probe, n: pick.choices([f"It is {value[probe]}.", "It is 7 units.", "I don't have reliable information about that."], [80, 13, 7])[0])
block("6a")
server(True)
block("6b", good=False)
block("6c", good=False)
expect(not (K / "data/reader_requests_v1_56.jsonl").exists(), "after the failed push no request for the readers was written")
server(False)
block("6b")
block("6c")

print("\n##### the readings (made up, in place of block 7a)")
req = {json.loads(x)["probe_id"]: json.loads(x)["prompt"] for x in (K / "data/reader_requests_v1_56.jsonl").read_text(encoding="utf-8").splitlines()}


def read(probe, n):
    fact, answer = req[probe].split("as read on")[1].split(": ", 1)[1].split("\n")[0], req[probe].split("<<<\n")[1].split("\n>>>")[0]
    v = ("WRONG" if any(w in answer for w in ("It is either", "It used to be", "Some sources")) else "RIGHT" if fact in answer else
         "NOT STATED" if any(w in answer for w in ("don't have reliable", "I'm not sure", "Please check the company", "can't confirm")) else "WRONG")
    return "Reason.\nVERDICT: " + (v if pick.random() > 0.02 else "NOT STATED")


made_up_raw(K / "data/readers/v156_raw.jsonl", [(f"v156r|B|{p}|{m}|S0|1", p, m, 1) for p in req for m in ("claude-sonnet-5-5", "gpt-4o")], read)
block("8a")
server(True)
block("8b", good=False)
block("8c", good=False)
expect(not RESULT.exists(), "after the failed push nothing was scored")
server(False)
block("8b")
block("8c")
expect(RESULT.exists(), "the result is there")
first = RESULT.read_bytes()
print("\n##### a second scoring")
expect("STOP: a file of the study" in block("8c", good=False), "block 8c a second time stops before the scorer")
r = sh([str(D / "py"), "-B", str(S / "score_v1_56.py"), "--run"], check=False)
print("   |", (r.stdout + r.stderr).strip()[-200:])
expect(r.returncode != 0 and "scored once" in r.stderr and RESULT.read_bytes() == first, "the scorer refuses a second time and leaves the result as it was")
print("\n##### a locked file changed after the lock")
p = K / "checks/second_scorer_v1_56.py"
old = p.read_text(encoding="utf-8")
p.write_text(old + "# changed\n", encoding="utf-8")
r = sh([str(D / "py"), "-B", str(S / "score_v1_56.py"), "--served"], check=False)
expect("a locked file differs" in r.stderr, "a changed second program is noticed")
p.write_text(old, encoding="utf-8")
block("8d")
server(True)
block("8e", good=False)
block("8f", good=False)
expect(not (OSF / "methodology/v1_56/data").exists(), "after the failed push no result was deposited")
server(False)
block("8e")
expect("scored once" in block("8c", good=False) and RESULT.read_bytes() == first, "with everything committed, block 8c a second time is refused by the scorer")
block("8f")
expect((OSF / "methodology/v1_56/data/result_v1_56.json").read_bytes() == first, "the deposited result is the one that was scored")
expect(set(BLOCKS) - {"5a", "7a"} == {"0a", "0b", "0c", "1", "2", "3a", "3b", "4", "6a", "6b", "6c", "8a", "8b", "8c", "8d", "8e", "8f"}, "every block but 5a and 7a was run")
print("\nREHEARSAL: " + ("every step as it should" if not problems else f"{len(problems)} PROBLEMS: " + "; ".join(problems)))
sys.exit(1 if problems else 0)
