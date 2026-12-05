#!/usr/bin/env python3
"""pdf_prep_v1_30.py SRC DST: the temporary copy build_pdf_v1_30.sh turns into the PDF. Layout only; the locked
markdown is not changed. (1) An underscore right after a combining mark (the hat of π̂) is escaped, so pandoc
doesn't read it as the start of italics. (2) In table rows, each inline code span becomes raw LaTeX \\texttt{}
with a break point after every "/", "_" and "." so long paths wrap inside their column."""
import re
import sys

TEX = {"\\": r"\textbackslash{}", "_": r"\_", "#": r"\#", "%": r"\%", "&": r"\&", "$": r"\$",
       "{": r"\{", "}": r"\}", "~": r"\textasciitilde{}", "^": r"\textasciicircum{}"}


def tt(code):
    out = []
    for ch in code:
        out.append(TEX.get(ch, ch))
        if ch in "/_.":
            out.append(r"\allowbreak{}")
    return r"\texttt{" + "".join(out) + "}"


def main(src, dst):
    s = open(src, encoding="utf-8").read().replace("̂_", "̂\\_")
    lines = []
    for ln in s.split("\n"):
        if ln.startswith("|") and "`" in ln:
            ln = re.sub(r"`([^`]+)`", lambda m: tt(m.group(1)), ln)
        lines.append(ln)
    open(dst, "w", encoding="utf-8").write("\n".join(lines))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
