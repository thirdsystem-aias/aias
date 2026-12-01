# v1.22 C11 re-audit (pass 3): if the run stops (Mac restart, crash, kill)

Kit note, branch `v1.22-reaudit-kit`, written Tue 2026-12-01. Not a locked file; it changes no rule.

## The locked rule

- Pass 3 is v1.13 Part II's protocol, unchanged: v1.22 `prereg/PRE_REGISTRATION_v1_22.md` l.165 (§6): "Re-audit (C11) | right after t₅'s last call (v0.45's collection and, if used, the C5 arm), when no paid job runs on the Mac, est. Dec 3–5 | lock | Part II pass 3 (protocol unchanged; robots.txt; ≥ 10 s per host)".
- The protocol's resume rule, v1.13 `prereg/website_audit_protocol_v1_13.md` l.35 (Mac load plan): "It can be stopped at any time without affecting a collection; **a stopped pass is re-run from its start inside its window**."
- Precedent: v1.13 `postlock/DEVIATIONS_continued_v1_13.md` Entry 15 (l.89–92): pass 1 was cut off by a restart after 21 of 112 units; the cut-off records were copied unchanged to `audit/cutoff_2026-11-12/` (with their SHA-256), the note was logged **before** the re-run, and pass 1 was re-run from its first unit with the same command. The cut-off records enter no statistic.
- There is no resume-from-the-middle. The collector refuses while its records file exists (`reaudit_pass3_v1_22.py` l.77–78: "exists (pass 3 runs once)"), so a partial file has to be moved aside first.

Pass 3's "window" is not dated in the locked text: only "right after t₅'s last call … when no paid job runs on the Mac, est. Dec 3–5". The kit's `REAUDIT_NOT_AFTER` (default 2026-12-06 05:59:59 UTC = Sat Dec 5, 23:59:59 CT) is a kit default read from "est. Dec 3–5", not a locked bound.

## Steps (runner, or Pablo)

Signs of a stop: `~/aias/_worktrees/_runner_tmp/v122_reaudit/status.json` stuck at `running` with no live PID, or `failed`; the records file exists but `window_pass3.json` (written only at the end) does not.

```zsh
P=~/aias/_worktrees/v1.22-pipeline/osf/methodology/v1_22/data/reaudit
ps -axo pid,command | grep reaudit_pass3 | grep -v grep          # must print nothing (else it is still running)
ls -la $P; wc -l $P/v1_22_reaudit_records_pass3.jsonl; test -f $P/window_pass3.json && echo "FINISHED - do not re-run"
C=$P/cutoff_$(date -u +%Y-%m-%dT%H%MZ); mkdir -p $C
mv $P/v1_22_reaudit_records_pass3.jsonl $C/ && mv $P/raw $C/raw     # raw stays git-ignored (raw/.gitignore inside)
shasum -a 256 $C/v1_22_reaudit_records_pass3.jsonl
```

Then append a dated note (ex ante for Stage 1) to `postlock/DEVIATIONS_continued_v1_22.md` on `v1.22-pipeline` in Entry 15's form (when it stopped, how many units were written, the cut-off file's SHA-256, "re-run from its start under the protocol's rule; the cut-off records enter no statistic"), commit, and re-start with `zsh start_reaudit.sh` (all refusal checks run again; the start must still be after t₅'s last call with no paid job running). Writing that DEVIATIONS note is a Claude/Pablo step: the kit never writes into the locked record by itself.
