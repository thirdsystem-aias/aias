#!/usr/bin/env python3
"""_fork_v0_64.py -- writes acquire_v0_64.py and score_core_v0_64.py from v0.46's locked code by exact, listed text
replacements and verbatim copies (the programme's fork pattern; v0.46's files are never touched).

  acquire_v0_64.py   = _acquire_template_v0_64.py.txt with the functions named in FORK_VERBATIM copied verbatim (by
                       name, through `ast`) from osf/v46/scripts/acquire_v0_46.py at V46_REF (read with `git show`,
                       blob checked), then the REPLACEMENTS_ACQ applied. Each replacement must match exactly once or
                       the fork stops.
  score_core_v0_64.py = osf/v46/scripts/score_v0_46.py at V46_REF with REPLACEMENTS_SCORE applied: v0.64's seeds, the
                       scaled minimum counts and one model slot; every function is otherwise v0.46's, unchanged.

Usage: python3 _fork_v0_64.py          (rewrites both generated files; run from anywhere in the worktree)
       python3 _fork_v0_64.py --check  (exit 1 if a generated file differs from what the fork would write)
"""
import ast
import hashlib
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE))
import config_v0_64 as CFG  # noqa: E402

V46_REF = CFG.V46_REF
TEMPLATE = HERE / "_acquire_template_v0_64.py.txt"
MARK = "#@@VERBATIM_V046@@"

# Copied verbatim from acquire_v0_46.py (module-level names: classes, functions, assignments).
FORK_VERBATIM = ["PAID_COLLECTION", "Refused", "_journal", "process_table", "other_collection_guard", "_raw_lines",
                 "done_ids", "block_cost", "blocks_started", "at_limit", "cut_before_outcome", "StopRule",
                 "make_writer", "lock_guard"]

# (old, new) pairs, each must match exactly once in the text it is applied to.
REPLACEMENTS_ACQ = []   # none: the verbatim functions are copied exactly

# score_v0_46.py -> score_core_v0_64.py
REPLACEMENTS_SCORE = [
    ('SEEDS = {"H1": 460001, "H2": 460002, "H3": 460003, "H4": 460004, "BOOT": 460005, "H5": 460006}',
     'SEEDS = dict(CFG.SEEDS_PART2)   # v0.64 section 2.1 (640011-640016)'),
    ('MIN_VALID = {"H1": 450, "H2": 120, "H3": 200, "H4": 200}   # fixed 2026-11-11 (section 5.4); not scaled by D7',
     'MIN_VALID = dict(CFG.MIN_VALID)   # v0.64 sections 2.5, 2.6: v0.46\'s 450/120/200/200 divided by 3'),
    ('DESIGNED_CHOICE_CALLS = len(B.MODEL_SLOTS) * (DESIGNED["LIST"] + DESIGNED["OPEN"])',
     'DESIGNED_CHOICE_CALLS = 1 * (DESIGNED["LIST"] + DESIGNED["OPEN"])   # v0.64: one model, 252 choice calls'),
    ('MIN_VALID_NO_SPIRITS = {"H1": round(MIN_VALID["H1"] * _SCALE_LIST), "H2": round(MIN_VALID["H2"] * 3 / 4),\n'
     '                        "H3": round(MIN_VALID["H3"] * _SCALE_LIST), "H4": round(MIN_VALID["H4"] * _SCALE_LIST)}',
     'MIN_VALID_NO_SPIRITS = (dict(CFG.MIN_VALID_NO_SPIRITS) if CFG.MIN_VALID_NO_SPIRITS else\n'
     '                        {"H1": round(MIN_VALID["H1"] * _SCALE_LIST), "H2": round(MIN_VALID["H2"] * 3 / 4),\n'
     '                         "H3": round(MIN_VALID["H3"] * _SCALE_LIST), "H4": round(MIN_VALID["H4"] * _SCALE_LIST)})'),
    ('def bootstrap_mean(items, n_boot=N_BOOT, seed=SEEDS["BOOT"]):', 'def bootstrap_mean(items, n_boot=N_BOOT, seed=SEEDS["BOOT"]):   # default seed 640015'),
    ('import build_probes_v0_46 as B  # noqa: E402', 'import config_v0_64 as CFG  # noqa: E402\nimport build_probes_v0_46 as B  # noqa: E402'),
    ('sys.path.insert(0, str(HERE))\n', 'sys.path.insert(0, str(HERE))\nsys.path.insert(0, str(HERE.parents[1] / "v46" / "scripts"))\n'),
    ('N_PERM = 10_000          # H1-H3 permutation draws', 'N_PERM = CFG.N_PERM          # H1-H3 permutation draws'),
]


def git_show(path, ref=V46_REF):
    return subprocess.run(["git", "show", f"{ref}:{path}"], cwd=ROOT, capture_output=True, text=True, check=True).stdout


def apply(text, reps, label):
    for a, b in reps:
        n = text.count(a)
        if n != 1:
            sys.exit(f"[{label}] replacement source found {n} times (expected 1): {a[:90]!r}")
        text = text.replace(a, b)
    return text


def segments(src, names):
    """{name: source text} of the module-level class / function / assignment definitions named in `names`."""
    tree = ast.parse(src)
    lines = src.splitlines(keepends=True)
    out = {}
    for node in tree.body:
        nm = None
        if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
            nm = node.name
        elif isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            nm = node.targets[0].id
        if nm in names:
            start = (node.decorator_list[0].lineno if getattr(node, "decorator_list", None) else node.lineno) - 1
            out[nm] = "".join(lines[start:node.end_lineno])
    missing = [n for n in names if n not in out]
    if missing:
        sys.exit(f"[fork] not found in acquire_v0_46.py: {missing}")
    return out


def generate():
    v46 = git_show("osf/v46/scripts/acquire_v0_46.py")
    blob = subprocess.run(["git", "rev-parse", f"{V46_REF}:osf/v46/scripts/acquire_v0_46.py"], cwd=ROOT,
                          capture_output=True, text=True, check=True).stdout.strip()
    seg = segments(v46, FORK_VERBATIM)
    verbatim = "\n\n".join(seg[n].rstrip("\n") for n in FORK_VERBATIM)
    verbatim = ("# ======================= v0.46 verbatim (FORK_VERBATIM in _fork_v0_64.py; checked by the tests) "
                "=======================\n" + verbatim + "\n")
    tpl = TEMPLATE.read_text(encoding="utf-8")
    tpl = tpl.replace("@@V46_BLOB@@", blob).replace("@@V46_REF@@", V46_REF).replace("@@TAG@@", CFG.PREREG_TAG)
    if tpl.count(MARK) != 1:
        sys.exit("[fork] template marker not found exactly once")
    acq = apply(tpl.replace(MARK, verbatim), REPLACEMENTS_ACQ, "acquire")
    score = apply(git_show("osf/v46/scripts/score_v0_46.py"), REPLACEMENTS_SCORE, "score")
    score = score.replace('"""score_v0_46.py', '"""score_core_v0_64.py -- GENERATED by _fork_v0_64.py from score_v0_46.py at ' + V46_REF +
                          ' by the listed replacements (v0.64 seeds, scaled minimum counts, one model).\nOriginal docstring follows.\n\nscore_v0_46.py', 1)
    return {"acquire_v0_64.py": acq, "score_core_v0_64.py": score}


def main(argv=None):
    check = "--check" in (argv or sys.argv[1:])
    bad = []
    for name, text in generate().items():
        p = HERE / name
        if check:
            if not p.exists() or p.read_text(encoding="utf-8") != text:
                bad.append(name)
        else:
            p.write_text(text, encoding="utf-8")
            print(f"wrote {p.name} (sha256 {hashlib.sha256(text.encode()).hexdigest()[:12]})")
    if bad:
        print("differs from the fork:", bad)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
