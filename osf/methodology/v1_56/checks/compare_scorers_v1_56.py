#!/usr/bin/env python3
"""compare_scorers_v1_56.py -- runs the second scoring program beside the first and compares every label and figure.
The writer of the second program runs it only after the checksum of that program is committed. No model is called.

  compare_scorers_v1_56.py --cases     on the made-up cases (made_up_cases_v1_56.py), in a folder that is removed again
  compare_scorers_v1_56.py --result    on data/coded_v1_56.csv, against data/result_v1_56.json as the first program left it

The last line is "LABELS AND FIGURES: THE SAME" or "DIFFERENT", and then the program ends with an error code.
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
SECOND = HERE / "second_scorer_v1_56.py"
sys.path.insert(0, str(HERE.parent / "scripts"))
sys.dont_write_bytecode = True
import config_v1_56 as K     # noqa: E402
import score_v1_56 as S      # noqa: E402


def leaves(x, path=""):
    if isinstance(x, dict):
        for k in x:
            yield from leaves(x[k], f"{path}/{k}")
    elif not path.startswith("/study"):
        yield path, x


def differences(a, b):
    a, b = dict(leaves(a)), dict(leaves(b))
    out = [f"{k}: only in the {'first' if k in a else 'second'}" for k in sorted(set(a) ^ set(b))]
    for k in sorted(set(a) & set(b)):
        x, y = a[k], b[k]
        number = all(isinstance(v, (int, float)) and not isinstance(v, bool) for v in (x, y))
        if (abs(x - y) > 1e-9) if number else (x != y or type(x) is not type(y)):
            out.append(f"{k}: {x} and {y}")
    return out


def second(coded, facts, out):
    return subprocess.run([sys.executable, "-B", str(SECOND), str(coded), str(facts), str(out)], capture_output=True, text=True)


def cases():
    bad = 0
    with tempfile.TemporaryDirectory(prefix="v156_cases_") as t:
        t = Path(t)
        subprocess.run([sys.executable, "-B", str(HERE / "made_up_cases_v1_56.py"), str(t)], check=True)
        for name, c in json.loads((t / "cases.json").read_text(encoding="utf-8")).items():
            try:
                first, stopped = S.score(S.read(t / f"{name}.csv"), c["facts"]), False
            except SystemExit as e:
                first, stopped = None, "STOP" in str(e)
            r = second(t / f"{name}.csv", c["facts"], t / "second.json")
            if c["stop"]:
                d = [] if stopped and r.returncode and "STOP" in r.stdout + r.stderr else [f"first stops: {stopped}; second ends with {r.returncode}: {(r.stdout + r.stderr).strip()[-200:]}"]
            elif r.returncode or stopped:
                d = [f"first stops: {stopped}; second ends with {r.returncode}: {(r.stdout + r.stderr).strip()[-300:]}"]
            else:
                d = differences(first, json.loads((t / "second.json").read_text(encoding="utf-8")))
            (t / "second.json").unlink(missing_ok=True)
            print(f"{name}: " + ("the same" + ("" if c["stop"] else f" ({first['fact_check']}, {len(dict(leaves(first)))} labels and figures)") if not d else "DIFFERENT"))
            for x in d[:20]:
                print("   ", x)
            bad += bool(d)
    return bad


def result():
    out = K.DATA / "second_result_v1_56.json"
    r = second(K.CODED, K.N_PROBES, out)
    if r.returncode:
        print((r.stdout + r.stderr).strip()[-500:])
        return 1
    d = differences(json.loads(K.RESULT.read_text(encoding="utf-8")), json.loads(out.read_text(encoding="utf-8")))
    for x in d:
        print("   ", x)
    return len(d)


if __name__ == "__main__":
    if sys.argv[1:] not in (["--cases"], ["--result"]):
        sys.exit(__doc__)
    if not SECOND.exists():
        sys.exit("STOP: no second scoring program")
    n = cases() if sys.argv[1] == "--cases" else result()
    print("LABELS AND FIGURES: THE SAME" if not n else "DIFFERENT")
    sys.exit(1 if n else 0)
