#!/usr/bin/env bash
# Shared helpers for the continuity wrappers (runbooks/bin/*.sh).
# Plain bash 3.2 (the macOS default); no Claude, no AI tool, no network in this file.
# Secrets: only NAMES of env vars / keychain items appear here; values are never printed or written.

set -u

AIAS="${AIAS:-$HOME/aias}"
WT="$AIAS/_worktrees"
RB_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"     # runbooks/
LOG_DIR="${CONTINUITY_LOG_DIR:-$AIAS/logs/continuity}"
OSF_DEPOSIT="${OSF_DEPOSIT:-$WT/_runner_tmp/osf_deposit/osf_deposit.py}"
OSF_DEPOSIT_VENDORED="$RB_DIR/vendor/osf_deposit.py"           # copy kept in git in case _runner_tmp is lost
PY="${PY:-python3}"

# Every secret the program uses, by name. A dry run removes all of them from the environment,
# so a bug in a called script cannot reach a paid or public API.
SECRET_VARS="ANTHROPIC_API_KEY ANTHROPIC_API_KEY_LEGACY OPENAI_API_KEY GOOGLE_API_KEY GEMINI_API_KEY \
DATAFORSEO_LOGIN DATAFORSEO_PASSWORD SERPAPI_KEY OSF_TOKEN ZENODO_TOKEN ZENODO_SANDBOX_TOKEN KEEPA_API_KEY"

MODE=""          # dry | go
STEP="${STEP:-step}"

say()  { printf '%s\n' "$*"; }
hr()   { say "------------------------------------------------------------------"; }
die()  { say "STOP: $*"; exit "${2:-2}"; }
ok()   { say "  [ok]   $*"; }
warn() { say "  [WARN] $*"; WARNINGS=$(( ${WARNINGS:-0} + 1 )); }
bad()  { say "  [FAIL] $*"; FAILS=$(( ${FAILS:-0} + 1 )); }

usage_common() {
  say "Modes:  --dry-run   checks and a rehearsal; no paid call, no upload, no public step"
  say "        --go        the real step (asks you to type GO first)"
}

parse_mode() {   # parse_mode "$@"  -> sets MODE, leaves other args in ARGS
  ARGS=()
  for a in "$@"; do
    case "$a" in
      --dry-run) MODE=dry ;;
      --go)      MODE=go ;;
      -h|--help) usage; exit 0 ;;
      *)         ARGS+=("$a") ;;
    esac
  done
  [ -n "$MODE" ] || { usage; exit 64; }
}

start_log() {    # start_log NAME : tee everything to $LOG_DIR/NAME_<mode>_<UTC>.log
  mkdir -p "$LOG_DIR"
  LOG="$LOG_DIR/${1}_${MODE}_$(date -u +%Y%m%dT%H%M%SZ).log"
  exec > >(tee -a "$LOG") 2>&1
  hr; say "$1 | mode: $MODE | $(date '+%a %Y-%m-%d %H:%M %Z') | log: $LOG"; hr
}

offline() {      # offline CMD... : run CMD with every secret removed from its environment
  local args=() v
  for v in $SECRET_VARS; do args+=(-u "$v"); done
  env "${args[@]}" "$@"
}

need_env() {     # need_env NAME... : the variable must be set (value never shown)
  local v
  for v in "$@"; do
    if [ -n "${!v:-}" ]; then ok "env $v is set (value not shown)"; else bad "env $v is NOT set (see the runbook, Prerequisites)"; fi
  done
}

wt_for() {       # wt_for BRANCH : path of the worktree that has BRANCH checked out, or empty
  git -C "$AIAS" worktree list --porcelain | awk -v b="refs/heads/$1" '
    /^worktree /{p=substr($0,10)} $0=="branch " b {print p; exit}'
}

need_wt() {      # need_wt BRANCH : echo the worktree path or stop with the command that creates it
  local p; p="$(wt_for "$1")"
  if [ -z "$p" ]; then
    say "STOP: no worktree has branch $1. Create one (never in ~/aias itself):" >&2
    say "      git -C ~/aias worktree add ~/aias/_worktrees/$1 $1" >&2
    return 2
  fi
  printf '%s' "$p"
}

extract_branch() {   # extract_branch BRANCH PATH... : copy files of BRANCH into a fresh temp dir (dry runs)
  local br="$1"; shift
  local t; t="$(mktemp -d /tmp/continuity.XXXXXX)"
  git -C "$AIAS" archive "$br" "$@" | tar -x -C "$t" || die "git archive $br failed"
  printf '%s' "$t"
}

scratch_checkout() {  # scratch_checkout REF : throw-away local clone of ~/aias at REF in /tmp (dry runs; ~/aias untouched)
  local t sha; t="$(mktemp -d /tmp/continuity_clone.XXXXXX)"
  sha="$(git -C "$AIAS" rev-parse -q --verify "$1^{commit}")" || { say "STOP: unknown ref $1" >&2; return 2; }
  git clone -q --shared --no-checkout "$AIAS" "$t/r" && git -C "$t/r" checkout -q --detach "$sha" || { say "STOP: cannot check out $1" >&2; return 2; }
  printf %s "$t/r"
}

other_paid_running() {   # programme rule: one paid collection at a time on this Mac
  ps -axo pid=,command= | grep -E "acquire_v0_|acquire_v1_|run_acquisition_v|ai_checks_v0_|pull_arm_a.py --pull [0-9]+ --collect|acquire_trends_v0_43" \
    | grep -v -E "grep|$$" || true
}

confirm_go() {   # confirm_go "what will happen"
  say ""; say "ABOUT TO: $1"; say "Type GO (capitals) and press Return to continue, anything else stops."
  local r; read -r r
  [ "$r" = "GO" ] || die "not confirmed; nothing done" 1
}

osf_deposit_path() {
  if [ -f "$OSF_DEPOSIT" ]; then printf '%s' "$OSF_DEPOSIT"; else printf '%s' "$OSF_DEPOSIT_VENDORED"; fi
}

today()  { date +%Y-%m-%d; }
dow()    { date +%a; }

summary() {
  hr
  say "RESULT: ${FAILS:-0} failed check(s), ${WARNINGS:-0} warning(s). Log: ${LOG:-none}"
  [ "${FAILS:-0}" -eq 0 ] || exit 1
}
