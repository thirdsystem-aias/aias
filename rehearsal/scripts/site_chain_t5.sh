#!/bin/zsh
# SYNTHETIC REHEARSAL: website hand-off for v0.45 on a local rehearsal-* site branch, then every check, timed.
# usage: zsh rehearsal/scripts/site_chain_t5.sh SITE CASEDIR LOG [PORT]
#   SITE: a website worktree on a rehearsal-* branch (from origin/main, with the Dec MONTHS commit 1e0cdfd until it is
#   on main), npm ci done, playwright.rehearsal.config.ts copied in (untracked). PORT defaults to 4411.
set -e
WT=${0:A:h:h:h}
SITE=${1:A}; D=${2:A}; L=$3; PORT=${4:-4411}
export PATH=/Users/pablou/aias/_worktrees/_node/node-v24.11.0-darwin-arm64/bin:$PATH
export PW_CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
export PW_PORT=$PORT
TT=$WT/rehearsal/times.tsv
step() { printf "$1\t$2\t$(date +%H:%M:%S)\tsynthetic ${D:t}\n" >> $TT; }
S=$(date +%H:%M:%S)
python3 $WT/rehearsal/scripts/wire_site_t5.py $SITE $D $D/paper/v0_45_paper_SYNTHETIC.pdf $D/paper/v0_45_paper_draft_SYNTHETIC.md \
  $D/brief/SYNTHETIC_TS-BR-v0.45-r1_*.pdf(N[1]) --synthetic --method-src ~/aias/_worktrees/_runner_tmp/r1129_reh/method_src_base \
  --method-src-out ~/aias/_worktrees/_runner_tmp/t5r/method_src_${D:t}
step "site hand-off (wire_site_t5.py: DATA, abstract, plain, LEDGER, explorer fixture)" $S
cd $SITE
S=$(date +%H:%M:%S)
python3 scripts/methodology_data.py --src ~/aias/_worktrees/_runner_tmp/t5r/method_src_${D:t} > $L.md1 2>&1 || true
npm run build > $L.build1 2>&1
python3 scripts/methodology_data.py --src ~/aias/_worktrees/_runner_tmp/t5r/method_src_${D:t} > $L.md2 2>&1
step "methodology_data --src, build, methodology_data again" $S
S=$(date +%H:%M:%S)
python3 $WT/rehearsal/scripts/site_fixtures_t5.py $SITE $D/_score/v45_verdicts.json
python3 $WT/rehearsal/scripts/site_e2e_fixtures_t5.py $SITE $D/_score/v45_verdicts.json
step "unit and e2e test fixtures (counts from the verdict file)" $S
: > $L
t() { date +%s; }
set +e
S=$(date +%H:%M:%S); s=$(t); npx vitest run > $L.vitest 2>&1; echo "VITEST_EXIT=$? $(( $(t)-s ))s" >> $L; step "vitest" $S
S=$(date +%H:%M:%S); s=$(t); npm run build > $L.build 2>&1; echo "BUILD_EXIT=$? $(( $(t)-s ))s" >> $L; step "npm run build (incl. check-held, check-links)" $S
S=$(date +%H:%M:%S); s=$(t); npm run check:launch > $L.launch 2>&1; echo "LAUNCH_EXIT=$? $(( $(t)-s ))s" >> $L; step "npm run check:launch" $S
S=$(date +%H:%M:%S); s=$(t); npx playwright test --config playwright.rehearsal.config.ts --reporter=line > $L.pw 2>&1; echo "PW_EXIT=$? $(( $(t)-s ))s" >> $L; step "Playwright (private port $PORT)" $S
echo DONE >> $L
