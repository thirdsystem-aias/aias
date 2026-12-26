#!/usr/bin/env python3
"""lock_steps_check_v0_99.py -- reads LOCK_STEPS.md and says whether a step could start after a push that failed.
  1. Every block stops at its first failure: it begins like every other block.
  2. A push is followed by questions to origin and by nothing else, then by the line that says that origin has it.
  3. Every block after the first push begins with a push or with a question to origin.
  4. The score asks origin first and looks for the joins in the log.
Section 1 of the lock steps runs it, so the lock can't be made with steps that break these four. Standard library only.
Usage: lock_steps_check_v0_99.py [FILE]"""
import re
import sys
from pathlib import Path

HEAD = ["(", "set -eo pipefail", '. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"', "cd $WT"]
PUSHES = {"3": 1, "5": 1, "8": 1, "9": 1, "10": 1}


def asks(x):
    return x.startswith('test "$(git ls-remote origin refs/') and x.endswith("exit 1; }")


def faults(text):
    blocks = [(m[1], b.splitlines()) for m in re.finditer(r"(?ms)^## (\w+)\. .*?(?=^## |\Z)", text) for b in re.findall(r"(?ms)^```bash\n(.*?)^```", m[0])]
    bad, pushed, n = [], False, {}
    for s, b in blocks:
        if b[:4] != HEAD or b[-1] != ")":
            bad.append(f"section {s}: a block doesn't begin or end like the others, so it may go on after a failure")
            continue
        body = b[4:-1]
        for i, x in enumerate(body):
            if "git push" in x:
                n[s] = n.get(s, 0) + 1
                if not x.startswith("git push origin refs/heads/${BRANCH}:refs/heads/v0.99") or i + 1 == len(body) or not asks(body[i + 1]):
                    bad.append(f"section {s}: a push isn't followed by a question to origin")
                if not body[-1].startswith('echo "ON ORIGIN: ') or [y for y in body[i + 1:-1] if not asks(y)]:
                    bad.append(f"section {s}: after a push comes something else than questions to origin and the line that says so")
        if pushed and body and "git push" not in body[0] and not asks(body[0]):
            bad.append(f"section {s}: a block after a push doesn't ask origin first")
        pushed = pushed or s in n
    if n != PUSHES:
        bad.append(f"the pushes aren't where they were: {n}")
    score = [b for _, b in blocks if any("score_v0_99.py --run" in x for x in b)]
    if len(score) != 1:
        bad.append("the score doesn't stand in exactly one block")
    else:
        b = score[0]
        i = next(k for k, x in enumerate(b) if "score_v0_99.py --run" in x)
        if not b[4].startswith('test "$(git ls-remote origin refs/heads/v0.99 | cut -f1)" = "$(git rev-parse HEAD)"'):
            bad.append("the score doesn't ask origin first")
        if not any("joins_v0_99.csv" in x and "git show HEAD:" in x for x in b[4:i]):
            bad.append("the score doesn't look for the joins in the log")
    return bad, sum(n.values())


if __name__ == "__main__":
    f = Path(sys.argv[1]) if sys.argv[1:] else Path(__file__).resolve().parents[1] / "LOCK_STEPS.md"
    bad, n = faults(f.read_text(encoding="utf-8"))
    print("LOCK STEPS: " + ("; ".join(bad) if bad else f"OK, {n} pushes, each asks origin, and nothing after a push starts without asking"))
    sys.exit(1 if bad else 0)
