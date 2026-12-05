#!/usr/bin/env python3
"""
fill_paper_v1_26.py -- fills papers/v1_26/v1_26_paper_template.md from v1.26's committed outputs (Coverage Paper B,
wording study) and writes the filled draft and its provenance.

No result number is typed in the template or here: every {{KEY}} is a value from papers/v1_26/v126_values.py, which
reads it by code from the registered verdict file, the S-Q+ files, the guard log and raw records, the cost record,
Paper A's verdict file or the locked scorer's constants, and records file, JSON path (or derivation), raw value and
format. Verdict words are printed as the scorer wrote them. The fill refuses an unknown key and any template syntax
left over. Design facts quoted from the locked pre-registration (category sizes, cue types, output cap, seeds, bands
of the separability tests) are written in the template as the pre-registration states them.

Usage (from the worktree root): python3 papers/v1_26/fill_paper_v1_26.py
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import v126_values as VV  # noqa: E402

TEMPLATE = HERE / "v1_26_paper_template.md"
DRAFT = HERE / "v1_26_paper_draft.md"
PROV = HERE / "v1_26_paper_draft_provenance.json"


def main():
    v, _ = VV.load()
    text = TEMPLATE.read_text(encoding="utf-8")
    used, missing = set(), set()

    def rep(m):
        k = m.group(1)
        if k not in v.vals:
            missing.add(k)
            return m.group(0)
        used.add(k)
        return v.vals[k]

    out = re.sub(r"\{\{([A-Za-z0-9_]+)\}\}", rep, text)
    if missing:
        sys.exit(f"ERROR: keys not in v126_values: {sorted(missing)}")
    for bad in ("{{", "{%"):
        if bad in out:
            sys.exit(f"ERROR: template syntax {bad!r} left in the filled paper")
    DRAFT.write_text(out, encoding="utf-8")
    VV.write_provenance(v, PROV, {"template": str(TEMPLATE.relative_to(VV.ROOT)),
                                  "draft": str(DRAFT.relative_to(VV.ROOT)),
                                  "keys_used": sorted(used)})
    print(f"filled {len(used)} keys -> {DRAFT.relative_to(VV.ROOT)}; provenance {PROV.relative_to(VV.ROOT)}")


if __name__ == "__main__":
    main()
