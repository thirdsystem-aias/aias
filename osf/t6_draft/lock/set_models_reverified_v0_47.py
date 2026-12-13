#!/usr/bin/env python3
"""Lock-day step before the manifest (osf/v47/prereg/LOCK_STEPS.md step 1): record that the model IDs and prices were
re-verified from the vendors' pages, in the draft tree, then regenerate the collection code. No model call, no network.

It rewrites only the text between `# >>> MODELS_BLOCK` and `# <<< MODELS_BLOCK` in osf/t6_draft/scripts/_fork_v0_47.py:
MODELS_VERIFIED_ON (every model keyed to the date given), MODELS_REVERIFIED = True, and MODELS_TODO (a DONE line naming
the date and the pages read). Then it runs `_fork_v0_47.py`, which regenerates acquire_v0_47.py and budget_v0_47.py.
The pre-registrant re-runs the tests and the dry run afterwards (step 1 names the commands). Any change to an ID or a
price found on the pages is made first, in the fork parts, and recorded in anchor/DEVIATIONS.md.

Usage: python3 osf/t6_draft/lock/set_models_reverified_v0_47.py --date YYYY-MM-DD --pages "PAGE; PAGE; ..." [--dry-run]
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
FORK = HERE.parent / "scripts" / "_fork_v0_47.py"
BLOCK = re.compile(r"# >>> MODELS_BLOCK[^\n]*\n.*?# <<< MODELS_BLOCK", re.S)
MODEL_KEYS = ("gemini-4-carbon", "gpt-6.3-astra", "others")


def new_block(date, pages):
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date):
        raise SystemExit("REFUSED: --date must be YYYY-MM-DD")
    pages = pages.strip()
    if len(pages) < 10 or "'''" in pages or '"""' in pages or "\\" in pages or '"' in pages:
        raise SystemExit("REFUSED: --pages must name the pages read (10 characters or more; no quotes or backslashes)")
    ver = ", ".join(f'"{k}": "{date}"' for k in MODEL_KEYS)
    return ("# >>> MODELS_BLOCK (replaced by lock/set_models_reverified_v0_47.py at the lock; nothing else edits it)\n"
            f"MODELS_VERIFIED_ON = {{{ver}}}\n"
            "MODELS_REVERIFIED = True\n"
            f'MODELS_TODO = ("DONE: model IDs (PANEL, EXTRA_ARMS) and prices (budget_v0_47.py) re-verified on {date} from: {pages}")\n'
            "# <<< MODELS_BLOCK")


def apply(text, date, pages):
    """Pure function: the fork source with the block replaced. Refuses unless the block appears exactly once."""
    if len(BLOCK.findall(text)) != 1:
        raise SystemExit("REFUSED: the MODELS_BLOCK markers are not present exactly once")
    return BLOCK.sub(lambda m: new_block(date, pages), text, count=1)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", required=True)
    ap.add_argument("--pages", required=True)
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(argv)
    out = apply(FORK.read_text(encoding="utf-8"), a.date, a.pages)
    if a.dry_run:
        print(BLOCK.search(out).group(0))
        return 0
    FORK.write_text(out, encoding="utf-8")
    r = subprocess.run([sys.executable, str(FORK)], capture_output=True, text=True)
    sys.stdout.write(r.stdout[:400])
    sys.stderr.write(r.stderr)
    return r.returncode


if __name__ == "__main__":
    sys.exit(main())
