#!/usr/bin/env python3
"""check_dayof.py: run the voice checks on every copy block in day_of_copy/*.md.

A copy block is a line that starts with '> '. Each block is written to
day_of_copy/strings/<release>.txt (one block per line) and checked with
  1. voice_check.py --strings, as written (curly apostrophes, the site's style), and
  2. voice_check.py --strings, with curly apostrophes turned straight, so that the
     contraction patterns ("isn't X, it's Y") are seen by the checker's regexes;
  3. the grep the voice guide's checks use: any dash (em, en, '--'), the guide's
     flagged words, "rather than", "Share of Model"/"SOM", "validated" used as a
     status, "six parts"/"AIAS 6.0" outside the Preview's full name, straight double
     quotes (the site's plain test refuses them);
  4. site limits: a '-sum' block is 61 to 160 characters; a '-lead' block has 2 to 4
     sentences (tests/unit/plain.test.ts).
"""
import re, subprocess, sys, pathlib

HERE = pathlib.Path(__file__).resolve().parent
VC = pathlib.Path.home() / "aias/_worktrees/_runner_tmp/voice/voice_check.py"
SENT = re.compile(r"(?<=[.!?])[\"')\]]*\s+(?=[A-Z0-9\"'(])")
GREP = [
    (r"—|–|--", "dash"),
    (r"\b(leverag\w*|unlock\w*|landscape|robust|seamless\w*|delve\w*|game.changer)\b", "flagged word"),
    (r"\brather than\b", "rather than"),
    (r"\bShare of Model\b|\bSOM\b", "Share of Model"),
    (r"\b(is|are|now|been) validated\b", "validated as a status"),
    (r"\bsix parts\b|AIAS 6\.0(?! Preview)", "six parts / AIAS 6.0 outside the Preview's name"),
    (r"\"", "straight double quote"),
]

def blocks(md):
    out, label = [], None
    for line in md.read_text(encoding="utf-8").splitlines():
        m = re.match(r"\*\*([A-Z0-9][\w.-]+)\*\*", line) or re.match(r"([A-Z0-9][\w.*-]+-[\w*-]+):", line)
        if m:
            label = m.group(1)
        if line.startswith("> "):
            out.append((label, line[2:].strip()))
    return out

def main():
    total_hard, problems = 0, []
    sdir = HERE / "strings"
    sdir.mkdir(exist_ok=True)
    for md in sorted(HERE.glob("*.md")):
        bl = blocks(md)
        if not bl:
            continue
        stem = md.stem
        p1 = sdir / f"{stem}.txt"
        p2 = sdir / f"{stem}.straight.txt"
        p1.write_text("\n".join(t for _, t in bl) + "\n", encoding="utf-8")
        p2.write_text("\n".join(t.replace("’", "'").replace("‘", "'") for _, t in bl) + "\n", encoding="utf-8")
        print(f"#### {md.name}: {len(bl)} copy blocks")
        for p in (p1, p2):
            r = subprocess.run([sys.executable, str(VC), "--strings", str(p)], capture_output=True, text=True)
            print(f"--- voice_check.py --strings {p.relative_to(HERE.parent)}")
            print(r.stdout.strip())
            m = re.search(r"TOTAL HARD: (\d+)", r.stdout)
            total_hard += int(m.group(1)) if m else 999
        g = 0
        for i, (lab, t) in enumerate(bl, 1):
            for pat, name in GREP:
                for m in re.finditer(pat, t):
                    g += 1
                    problems.append(f"{md.name} block {i} ({lab}): grep {name}: ...{t[max(0, m.start()-30):m.end()+30]}...")
            if lab and lab.endswith("-sum") and not (61 <= len(t) <= 160):
                problems.append(f"{md.name} block {i} ({lab}): summary length {len(t)} (61-160)")
            if lab and lab.endswith("-lead"):
                n = len([s for s in SENT.split(t) if s.strip()])
                if not 2 <= n <= 4:
                    problems.append(f"{md.name} block {i} ({lab}): lead has {n} sentences (2-4)")
        print(f"--- grep and site limits: {g} grep hits")
    print("#### problems:")
    print("\n".join(problems) if problems else "none")
    print(f"#### TOTAL HARD over all runs: {total_hard}")
    return 1 if (total_hard or problems) else 0

if __name__ == "__main__":
    sys.exit(main())
