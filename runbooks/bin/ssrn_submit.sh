#!/usr/bin/env bash
# SSRN after the pause (pause runs to Sun 2027-01-31): one submission or revision, Mon/Wed/Fri mornings only,
# at most 3 a week, never a batch; Pablo signs in and submits himself. Runbook: RB-07_ssrn_after_pause.md.
# Builds the packet with scripts/generate_ssrn_packet.py (local, no network) and checks the house rules.
#   runbooks/bin/ssrn_submit.sh --paper PATH/paper_draft.md --kind new|revision [--ssrn-id N] --dry-run
#   runbooks/bin/ssrn_submit.sh --paper PATH/paper_draft.md --kind revision --ssrn-id 6809182 --go
. "$(dirname "$0")/_lib.sh"
usage() { say "usage: ssrn_submit.sh --paper FILE.md --kind new|revision [--ssrn-id N] [--pdf FILE.pdf] [--phase vN.NN|aias_1_0] (--dry-run|--go)"; usage_common; }
parse_mode "$@"
set -- ${ARGS[@]+"${ARGS[@]}"}
PAPER=""; KIND=""; SID=""; PDF=""; PHASE=""
while [ $# -gt 0 ]; do case "$1" in --paper) PAPER="$2"; shift 2 ;; --kind) KIND="$2"; shift 2 ;; --ssrn-id) SID="$2"; shift 2 ;; --pdf) PDF="$2"; shift 2 ;; --phase) PHASE="$2"; shift 2 ;; *) usage; exit 64 ;; esac; done
[ -f "$PAPER" ] || { usage; die "paper not found: $PAPER" 64; }
case "$KIND" in new|revision) ;; *) usage; exit 64 ;; esac
start_log "ssrn_submit"
SLOG="$LOG_DIR/ssrn_log.tsv"          # date, weekday, kind, ssrn id, paper, abstract id: the pacing record
T=$(today); D=$(dow); WK=$(date +%G-W%V)

say "1. Calendar and pacing"
if [[ "$T" < "2027-02-01" ]]; then
  [ "$MODE" = go ] && bad "SSRN is paused until 2027-01-31 (Pablo, Nov 24: the Jan 31 pause stays)" || warn "before 2027-02-01: SSRN paused (fine for a dry run)"
else ok "after the pause"; fi
case "$D" in Mon|Wed|Fri) ok "today is $D" ;; *) [ "$MODE" = go ] && bad "today is $D: submit only Mon, Wed or Fri morning" || warn "today is $D (Mon/Wed/Fri only)" ;; esac
NW=$(awk -F'\t' -v w="$WK" '$7==w' "$SLOG" 2>/dev/null | wc -l | tr -d ' ')
ND=$(awk -F'\t' -v d="$T" '$1==d' "$SLOG" 2>/dev/null | wc -l | tr -d ' ')
[ "$NW" -lt 3 ] && ok "$NW submission(s) logged this week ($WK); max 3" || bad "already $NW this week ($WK)"
[ "$ND" -eq 0 ] && ok "none logged today" || bad "one already logged today: one per day"

say "2. The paper"
grep -q "During the preparation of this work the author used AI tools (Anthropic's Claude) to assist with study design, analysis and writing. The author reviewed and edited all content and takes full responsibility for it." "$PAPER" \
  && ok "AI-use statement present, verbatim" || bad "AI-use statement missing or not verbatim (CLAUDE.md, AI-use statement)"
if grep -q -F '**JEL codes:**' "$PAPER"; then ok "JEL label reads **JEL codes:**"
elif [ "$KIND" = revision ]; then warn "no **JEL codes:** label: keep the JEL codes already on SSRN (revision)"
else bad "JEL label not exactly **JEL codes:** (the packet generator misses it)"; fi
for x in 7685126 6927958 6880959; do grep -q "ssrn_id: *$x\|abstract_id: *$x" "$PAPER" && bad "paper carries declined/withdrawn SSRN ID $x: never resubmit as is"; done
case "$PAPER" in */v1_[0-9]*) warn "methodology paper (v1.N): no SSRN by default (CLAUDE.md SSRN rule, Nov 11)";; esac
[ "$KIND" = revision ] && { [ -n "$SID" ] && ok "revision of SSRN $SID" || bad "--ssrn-id required for a revision"; }
[ -z "$PDF" ] || { [ -f "$PDF" ] && ok "PDF $PDF ($(stat -f %z "$PDF") bytes)" || bad "PDF not found: $PDF"; }

say "3. Packet (local; scripts/generate_ssrn_packet.py)"
OUT="$LOG_DIR/ssrn_packet_$(basename "${PAPER%.md}")_$(date +%Y%m%d).md"
offline "$PY" "$AIAS/scripts/generate_ssrn_packet.py" --paper "$PAPER" ${PHASE:+--phase "$PHASE"} --output "$OUT" > /tmp/ssrn_gen.$$ 2>&1 && ok "packet: $OUT" || bad "packet generator failed: /tmp/ssrn_gen.$$"
if [ -f "$OUT" ]; then
  PT=$(grep -m1 -E '^title:' "$PAPER" | sed 's/^title: *//; s/^"//; s/"$//')
  grep -q -F "${PT:0:60}" "$OUT" && ok "packet title matches the paper: ${PT:0:70}" || bad "packet title does not match the paper title (v0.23/v0.37 packets once carried another phase's text)"
fi

if [ "$MODE" = dry ]; then summary; say "Dry run only: nothing submitted, nothing logged."; exit 0; fi
[ "${FAILS:-0}" -eq 0 ] || die "a check failed; do not submit"
say "Open SSRN, sign in yourself, and submit using the packet (title, abstract, keywords, JEL, PDF)."
open "https://papers.ssrn.com/" 2>/dev/null; open "$OUT" 2>/dev/null
say "When SSRN shows the abstract ID, type it here (or press Return to log without it):"
read -r AID
printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$T" "$D" "$KIND" "${SID:--}" "$PAPER" "${AID:--}" "$WK" >> "$SLOG" && ok "logged in $SLOG"
say "Then: corrections log row (if a revision fixes a listed error), website SSRN link, CLAUDE.md registry at the next Claude run."
summary
