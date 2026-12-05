#!/usr/bin/env python3
"""v1.29 (r2, review R43 NB1): print what changed in sections 2, 4 and 9 between two drafts.

Usage (from osf/methodology/v1_29/prereg/):
  python3 -I diff_sections_v1_29.py PRE_REGISTRATION_v1_29_DRAFT_r1.md PRE_REGISTRATION_v1_29_DRAFT_r2.md [out.txt]

A section runs from its level-2 heading ("## 2.", "## 4.", "## 9.") to the next level-2 heading, so its
subsections (### 4.1 and so on) belong to it. Paragraphs are compared as lines; a changed paragraph is printed
with a word-level mark-up, [-removed-] and {+added+}, and long unchanged stretches inside it are shortened to
their first and last six words around "[...]". At the lock, its output on r1 and the text being locked is copied
into Entry 1 (section 14, step b). Standard library only; it reads the two files and writes the optional output
file, nothing else.
"""
import difflib
import hashlib
import re
import sys
from pathlib import Path

SECTIONS = ("2", "4", "9")
KEEP = 6


def sections(text):
    out, cur = {}, None
    for line in text.splitlines():
        if line.startswith("## "):
            m = re.match(r"^## (\d+)\.", line)
            cur = m.group(1) if m else None
            if cur is not None:
                out[cur] = []
        if cur is not None:
            out[cur].append(line)
    return out


def _short(words):
    if len(words) > 2 * KEEP + 4:
        return " ".join(words[:KEEP]) + " [...] " + " ".join(words[-KEEP:])
    return " ".join(words)


def word_diff(a, b):
    wa, wb = a.split(" "), b.split(" ")
    sm = difflib.SequenceMatcher(None, wa, wb, autojunk=False)
    parts = []
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            parts.append(_short(wa[i1:i2]))
            continue
        if i2 > i1:
            parts.append("[-" + " ".join(wa[i1:i2]) + "-]")
        if j2 > j1:
            parts.append("{+" + " ".join(wb[j1:j2]) + "+}")
    return " ".join(parts)


def main(argv):
    if len(argv) not in (3, 4):
        sys.exit(__doc__)
    old_p, new_p = Path(argv[1]), Path(argv[2])
    old_t, new_t = old_p.read_text(encoding="utf-8"), new_p.read_text(encoding="utf-8")
    out = [f"v1.29 section diff (sections {', '.join(SECTIONS)}; paragraphs as lines)",
           f"old: {old_p.name} sha256 {hashlib.sha256(old_p.read_bytes()).hexdigest()}",
           f"new: {new_p.name} sha256 {hashlib.sha256(new_p.read_bytes()).hexdigest()}", ""]
    so, sn = sections(old_t), sections(new_t)
    total = 0
    for s in SECTIONS:
        if s not in so or s not in sn:
            out.append(f"=== Section {s}: MISSING in {'old' if s not in so else 'new'} file")
            total += 1
            continue
        a, b = so[s], sn[s]
        sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
        changes = [c for c in sm.get_opcodes() if c[0] != "equal"]
        out.append(f"=== Section {s}: {len(a)} lines old, {len(b)} lines new, {len(changes)} changed block(s)")
        for op, i1, i2, j1, j2 in changes:
            total += 1
            out.append(f"--- section lines old {i1 + 1}-{i2}, new {j1 + 1}-{j2} ({op})")
            if op == "replace" and (i2 - i1) == (j2 - j1):
                out += [word_diff(x, y) for x, y in zip(a[i1:i2], b[j1:j2])]
            else:
                out += ["- " + x for x in a[i1:i2]]
                out += ["+ " + y for y in b[j1:j2]]
        out.append("")
    out.append(f"Changed blocks in sections {', '.join(SECTIONS)}: {total}")
    text = "\n".join(out) + "\n"
    if len(argv) == 4:
        Path(argv[3]).write_text(text, encoding="utf-8")
    sys.stdout.write(text)


if __name__ == "__main__":
    main(sys.argv)
