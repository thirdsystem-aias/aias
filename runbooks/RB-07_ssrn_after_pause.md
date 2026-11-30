# RB-07 · SSRN after the pause (from Mon 2027-02-01)

**What.** SSRN submissions and revisions are paused to Sun 2027-01-31 (v0.44 was the one exception, Nov 24). After that: corrections of posted papers (revisions) and new papers, **at most 3 a week, one per day, Mon/Wed/Fri mornings, never a batch**; Pablo signs in and submits himself; a declined or removed paper is never resubmitted as is; methodology papers (v1.N) do not go to SSRN by default. Rules: CLAUDE.md "AI-use statement and SSRN pacing", "SSRN rule (Nov 11)", SSRN registry row v0.44.

**When.** Mon/Wed/Fri mornings from **Mon 2027-02-01**. Suggested order (revisions first; corrections log r1 final, O8; check each is still open):
| Slot | Paper (SSRN ID) | Why |
|---|---|---|
| Mon Feb 1 | AIAS 1.0 (6817841) r2, branch `aias1-ssrn-rev` 0f6cced | disclosure fix (if not already sent Nov 27 — check the corrections log row 6) |
| Wed Feb 3 | v0.19 (6809182) | Denon correction |
| Fri Feb 5 | v0.34 (6915458) | Denon correction |
| Mon–Fri Feb 8–12 | v0.35 (6921758), v0.37 (7685199), v0.24 (6838802) | "since March 2017" / Denon; author-name escape |
| from Feb 15 | v0.44 (7751758) data statement (after staff review); then new papers in the venue plan's order | |
v0.36 (6927958) was declined and v0.31 withdrawn: never resubmit them as they are.

**Prerequisites.** The revised PDF and its markdown source on the paper's branch; Pablo's SSRN login (he signs in; no password in any file).

**The one command**
```
cd ~/aias/_worktrees/continuity-runbooks
runbooks/bin/ssrn_submit.sh --paper PATH/paper.md [--phase aias_1_0] --kind revision --ssrn-id 6817841 --pdf PATH/paper.pdf --dry-run
runbooks/bin/ssrn_submit.sh ... --go     # opens SSRN and the packet; you submit; it logs the abstract ID
```

**Expected cost: $0.** No paid step; SSRN charges nothing and no run log records a fee.

**Checks.** After the pause; Mon/Wed/Fri; ≤3 logged this ISO week and none today (log `~/aias/logs/continuity/ssrn_log.tsv`); AI-use statement verbatim; `**JEL codes:**` label (new papers; revisions keep SSRN's codes); not a declined/withdrawn ID; packet built by `scripts/generate_ssrn_packet.py` and its title matches the paper.

**When a check fails**
- **F1 · Wrong day / week full / before Feb 1.** Wait for the next Mon/Wed/Fri slot. Never two in a day.
- **F2 · AI-use statement or JEL label missing.** Do not submit. The paper needs a rebuild (pandoc pipeline; Claude run).
- **F3 · Packet generator fails ("cannot infer phase").** Add `--phase` (e.g. `aias_1_0`, `v0.19`).
- **F4 · Packet title differs from the paper.** Do not submit; the packet carries another phase's text. Rebuild the packet from the final paper.
- **F5 · SSRN rejects or removes.** Final, no appeal. Record it in the log and the corrections log; the website and OSF copies stand.

**Outputs.** Packet `~/aias/logs/continuity/ssrn_packet_*.md`; pacing log `ssrn_log.tsv`. Afterwards (next Claude run): corrections-log row, website SSRN link, CLAUDE.md SSRN registry.
