#!/usr/bin/env python3
"""
rehearse_v0_64.py -- AIAS(TM) v0.64 (r2): the full OFFLINE rehearsal, one command.

  interface check (fake) -> length check (fake) -> acquire (fake, 429/empty/served/length faults) -> code (fake judge)
  -> score (rehearsal; S-Q primary and S-Q0 replays) -> a separate NoSearch run (terminal pause, release refused, nothing sent after)

Only localhost traffic: a fake OpenAI-compatible server is started on --port (a free port above 4400; 4321 and 4325-4336
are refused) and stopped by its own process handle at the end. The fake replays gpt-6-astra's recorded t5 S0 answers
(Part 1, 202 calls, from git tag v0.45-acquisition-locked) and gpt-6.2-astra's recorded v0.46 choice answers (Part 2,
252 calls, commit 33e3fbb0), so Muse's replayed Part 1 pi_hat must equal v0.45's recorded pi_hat for that model EXACTLY
(checked by the scorer: `rehearsal_replay_check`). The dummy key is `test-not-a-key`; no real key is read.
Everything is written under --root (never osf/v64/data). Exit 0 iff every step behaved as designed.
"""
import argparse
import json
import os
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
PY = sys.executable
FAULTS = {"http429_at": 3, "empty_at": 15, "served_at": 40, "length_at_choice": 20}
FAULTS_NOSEARCH = {"citations_at_choice": 5}     # MC_NoSearch is terminal (W36 decision 11): tested in its own run
REPLAY_MODEL = "gpt-6-astra"


def git_show(ref, path):
    return subprocess.run(["git", "-C", str(REPO), "show", f"{ref}:{path}"], check=True, capture_output=True).stdout.decode()


def make_inputs(d):
    d.mkdir(parents=True, exist_ok=True)
    t5 = [json.loads(l) for l in git_show("v0.45-acquisition-locked", "osf/v45/data/t5_raw.jsonl").splitlines() if l.strip()]
    p1 = [r for r in t5 if r["model_requested"] == REPLAY_MODEL and r["condition"] == "S0" and r["status"] == "ok"]
    v46 = [json.loads(l) for l in git_show("33e3fbb0", "osf/v46/data/v46_raw.jsonl").splitlines() if l.strip()]
    p2 = [r for r in v46 if r.get("part") == "choice" and r["model_requested"] == "gpt-6.2-astra" and r["status"] == "ok"]
    for name, rows in (("replay_part1.jsonl", p1), ("replay_part2.jsonl", p2)):
        (d / name).write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
    return d / "replay_part1.jsonl", d / "replay_part2.jsonl", len(p1), len(p2)


def get_json(url):
    with urllib.request.urlopen(url, timeout=10) as r:
        return json.loads(r.read())


def run(cmd, **kw):
    p = subprocess.run([PY, *map(str, cmd)], capture_output=True, text=True, cwd=str(HERE), **kw)
    return p.returncode, (p.stdout + p.stderr)


def start_server(port, p1, p2, faults):
    url = f"http://127.0.0.1:{port}"
    srv = subprocess.Popen([PY, str(HERE / "fake_meta_server_v0_64.py"), "--port", str(port), "--replay-part1", str(p1),
                            "--replay-part2", str(p2), "--faults", json.dumps(faults)], stdout=subprocess.DEVNULL,
                           stderr=subprocess.DEVNULL, cwd=str(HERE))
    for _ in range(50):
        try:
            get_json(url + "/_state")
            break
        except Exception:
            time.sleep(0.2)
    return srv, url


def nosearch_run(root, port, p1, p2):
    """MC_NoSearch (W36 decision 11): the flagged response is excluded, M pauses at once, the pause cannot be released,
    a further pass sends nothing."""
    data = root / "run_nosearch"
    data.mkdir(parents=True, exist_ok=True)
    srv, url = start_server(port, p1, p2, FAULTS_NOSEARCH)
    out = []
    try:
        rc1, _ = run(["acquire_v0_64.py", "--rehearse", url, "--data-dir", data])
        n1 = get_json(url + "/_state")
        rc2, txt2 = run(["acquire_v0_64.py", "--rehearse", url, "--data-dir", data, "--release-stop-rule", "--note", "rehearsal"])
        rc3, _ = run(["acquire_v0_64.py", "--rehearse", url, "--data-dir", data])
        n3 = get_json(url + "/_state")
        raw = [json.loads(l) for l in (data / "v64_raw.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
        flagged = [r for r in raw if r.get("mc_nosearch")]
        out.append(("NoSearch: pause at once (exit 7), citations fault fired", rc1 == 7 and "citations" in n1.get("fired", []), f"rc={rc1}"))
        out.append(("NoSearch: release refused, later pass sends nothing", rc2 != 0 and "terminal" in txt2 and rc3 != 0 and n3["n_chat"] == n1["n_chat"],
                    f"release rc={rc2}, rerun rc={rc3}, calls {n1['n_chat']}->{n3['n_chat']}"))
        out.append(("NoSearch: the flagged response is excluded (not an ok answer), earlier answers stand",
                    len(flagged) == 1 and flagged[0].get("status") != "ok" and sum(1 for r in raw if r.get("status") == "ok") >= 200,
                    f"flagged={len(flagged)}, ok={sum(1 for r in raw if r.get('status') == 'ok')}"))
    finally:
        srv.terminate()
        srv.wait(timeout=10)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("--root", required=True, help="rehearsal folder (outside osf/v64)")
    ap.add_argument("--port", type=int, default=4411)
    ap.add_argument("--draws", type=float, default=0.02, help="scale of the 10,000 draws in the scored rehearsal")
    a = ap.parse_args()
    root = Path(a.root).resolve()
    if root.is_relative_to((REPO / "osf/v64").resolve()):
        sys.exit("refusing: the rehearsal folder must be outside osf/v64")
    if a.port < 4400 or 4321 <= a.port <= 4336:
        sys.exit("refusing: use a free localhost port above 4400")
    data, out, steps = root / "run", root / "score", []
    p1, p2, n1, n2 = make_inputs(root / "inputs")
    url = f"http://127.0.0.1:{a.port}"
    srv, url = start_server(a.port, p1, p2, FAULTS)
    try:
        data.mkdir(parents=True, exist_ok=True)
        rc, txt = run(["interface_check_v0_64.py", "--fake", url, "--out", data / "interface_check_fake.json"])
        steps.append(("interface check (fake)", rc == 0, txt.strip().splitlines()[-1][:160] if txt.strip() else ""))
        rc, txt = run(["length_check_v0_64.py", "--fake", url, "--out", data / "length_check_fake.json"])
        steps.append(("length check (fake, NON-STUDY, 9 prompts)", rc == 0, txt.strip().splitlines()[-1][:160] if txt.strip() else ""))
        rcs = []
        for _ in range(8):
            rc, txt = run(["acquire_v0_64.py", "--rehearse", url, "--data-dir", data])
            rcs.append(rc)
            if rc == 7:
                run(["acquire_v0_64.py", "--rehearse", url, "--data-dir", data, "--release-stop-rule", "--note", "rehearsal"])
                continue
            break
        steps.append(("collection (exit codes per pass; 7 = stop rule, released)", rcs[-1] == 0, str(rcs)))
        state = get_json(url + "/_state")
        steps.append(("every fault fired once (429, empty, served, length)",
                      sorted(state.get("fired", [])) == sorted(["429", "empty", "served", "length"]),
                      json.dumps(state.get("fired"))))
        rc, txt = run(["code_v0_64.py", "--raw", data / "v64_raw.jsonl", "--out", data / "coded", "--judge", "fake"])
        steps.append(("coding (v0.42 coder, fake judge)", rc == 0, txt.strip().splitlines()[-1][:160] if txt.strip() else ""))
        rc, txt = run(["score_v0_64.py", "--rehearse", "--data-dir", data, "--out-dir", out, "--draws", a.draws,
                       "--replay-model", REPLAY_MODEL])
        steps.append(("scoring (gates G1-G3, Part 1, Part 2)", rc == 0, txt.strip().splitlines()[-1][:160] if txt.strip() else ""))
        v = json.load(open(out / "v64_verdicts.json", encoding="utf-8")) if (out / "v64_verdicts.json").exists() else {}
        rcv = v.get("rehearsal_replay_check", {})
        for k, what in (("S-Q", "S-Q coding vs the panel's S-Q pi_hat"), ("S-Q0", "unmapped coding (S-Q0) vs the panel's primary pi_hat")):
            r_ = rcv.get(k, {})
            steps.append((f"replayed Part 1 pi_hat == v0.45's recorded pi_hat, {what} (112 units, exact)",
                          r_.get("exact_matches") == 112 and r_.get("max_abs_diff") == 0.0, json.dumps(r_)[:160]))
    finally:
        srv.terminate()
        srv.wait(timeout=10)
    steps.extend(nosearch_run(root, a.port, p1, p2))
    ok = all(s[1] for s in steps)
    for name, good, note in steps:
        print(f"{'PASS' if good else 'FAIL'}  {name}  {note}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
