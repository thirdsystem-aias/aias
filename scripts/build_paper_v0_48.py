#!/usr/bin/env python3
"""
AIAS v0.48 (Option B panel-overlap paper) -- paper builder (thin pandoc wrapper; forked from build_paper_v1_28.py on branch v1.28-paper).
Reads the FILLED paper (papers/v0_48/v0_48_paper_draft.md, written by papers/v0_48/fill_paper_v0_48.py),
applies the Unicode->LaTeX substitutions for Carlito glyph gaps, runs pandoc + xelatex, writes the PDF.

Refuses to build a source that still contains template syntax ({{, {%), and refuses a source whose filled
provenance says it is synthetic unless --watermark is given (the stamp goes on every page).

Usage (real run):
  python3 scripts/build_paper_v0_48.py
Synthetic test:
  python3 scripts/build_paper_v0_48.py --source /tmp/v048_pipeline_test/paper/v0_48_paper_draft.md \
      --output /tmp/v048_pipeline_test/paper/v0_48_paper.pdf --watermark "SYNTHETIC TEST — NOT RESULTS"
"""

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAPER_DIR = ROOT / "papers" / "v0_48"
sys.path.insert(0, str(ROOT / "scripts"))

# Unicode -> LaTeX substitutions (Carlito glyph gaps): the v0.41/v0.42 list, plus ₄ ₅ ₆ for t4-t6.
# Curly quotes ‘ ’ “ ” are deliberately NOT substituted: Carlito has the glyphs, and the old ` / `` / '' forms
# were read by pandoc as code-span openers (quoted words garbled, text swallowed).
UNICODE_SUBS = [
    (" ", r"\,"),
    ("–", "--"),
    ("—", "---"),
    ("…", r"\ldots{}"),
    ("™", r"\textsuperscript{TM}"),
    ("×", r"$\times$"),
    ("≥", r"$\geq$"),
    ("≤", r"$\leq$"),
    ("≠", r"$\neq$"),
    ("∞", r"$\infty$"),
    ("∈", r"$\in$"),
    ("⊆", r"$\subseteq$"),
    ("▶", r"$\blacktriangleright$"),
    ("∧", r"$\wedge$"),
    ("✓", r"\checkmark"),
    ("ρ", r"$\rho$"),
    ("Δ", r"$\Delta$"),
    ("·", r"$\cdot$"),
    ("μ", r"$\mu$"),
    ("′", r"$'$"),
    ("−", "-"),
    ("≫", r"$\gg$"),
    ("→", r"$\rightarrow$"),
    ("≈", r"$\approx$"),
    ("±", r"\textpm{}"),
    ("₁", r"$_{1}$"),
    ("₂", r"$_{2}$"),
    ("₃", r"$_{3}$"),
    ("₄", r"$_{4}$"),
    ("₅", r"$_{5}$"),
    ("₆", r"$_{6}$"),
    ("ₜ", r"$_{t}$"),
    ("φ", r"$\varphi$"),
    ("π̂", r"$\hat\pi$"),
    ("⁻", "-"),
    ("β", r"$\beta$"),
    ("δ", r"$\delta$"),
    ("θ", r"$\theta$"),
    ("π", r"$\pi$"),
]


def apply_subs(text: str) -> str:
    """Substitutions apply to the body only: the YAML header (title, subtitle) keeps ™ for the PDF metadata."""
    m = re.match(r"\A---\n.*?\n---\n", text, re.DOTALL)
    head, body = (text[:m.end()], text[m.end():]) if m else ("", text)
    for old, new in UNICODE_SUBS:
        body = body.replace(old, new)
    body = re.sub(r"(?<=Cov)\*", r"\\*", body)   # "Cov*" in running text: a literal asterisk, never emphasis
    body = re.sub(r"(?<![\w$\-])-(\d+\.\d+)", r"\\mbox{-\1}", body)   # (from v1.28) never break a negative number
    return head + body


def main(argv=None):
    ap = argparse.ArgumentParser(description="Build the v0.48 panel-overlap paper PDF")
    ap.add_argument("--source", type=Path, default=PAPER_DIR / "v0_48_paper_draft.md")
    ap.add_argument("--output", type=Path, default=PAPER_DIR / "v0_48_paper.pdf")
    ap.add_argument("--watermark", default=None)
    ap.add_argument("--log", type=Path, default=None, help="write the pandoc/xelatex log (verbose) to this file")
    a = ap.parse_args(argv)
    if not a.source.exists():
        sys.exit(f"ERROR: source not found: {a.source}")
    raw = a.source.read_text(encoding="utf-8")
    for bad in ("{{", "{%"):
        if bad in raw:
            sys.exit(f"ERROR: {a.source} still contains template syntax {bad!r}; run fill_paper_v0_48.py first")
    prov = Path(str(a.source).replace(".md", "_provenance.json"))
    synthetic = json.loads(prov.read_text())["synthetic"] if prov.exists() else False
    if synthetic and not a.watermark:
        sys.exit("ERROR: synthetic source: --watermark is required")
    a.output.parent.mkdir(parents=True, exist_ok=True)
    tmp = a.output.parent / "_build_tmp_v0_48.md"
    tmp.write_text(apply_subs(raw), encoding="utf-8")
    cmd = ["pandoc", str(tmp), "-o", str(a.output), "--pdf-engine=xelatex",
           f"--resource-path={PAPER_DIR}:{a.source.parent}", "--standalone",
           f"--lua-filter={PAPER_DIR / 'tables_as_tabular.lua'}"]
    if a.log:
        cmd.append("--verbose")
    print(f"Building: {a.source} -> {a.output}")
    r = subprocess.run(cmd, capture_output=True, text=True, cwd=str(PAPER_DIR))
    tmp.unlink(missing_ok=True)
    if a.log:
        a.log.write_text(r.stdout + "\n=== stderr ===\n" + r.stderr, encoding="utf-8")
    if r.returncode != 0:
        print(f"ERROR: pandoc failed (exit {r.returncode})\n{r.stderr}")
        sys.exit(1)
    missing = sorted(set(re.findall(r"Missing character: There is no (.) ", r.stderr + r.stdout)))
    if missing:
        print(f"WARNING: Carlito glyph gaps (add to UNICODE_SUBS): {missing}")
    if a.watermark:
        sys.exit("ERROR: no watermark module on this branch; v0.48 is built only from the real outputs")
        print(f"  watermark on {n} pages: {a.watermark}")
    from pypdf import PdfReader
    print(f"Built: {a.output} ({a.output.stat().st_size / 1024:.0f} KB, {len(PdfReader(str(a.output)).pages)} pages)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
