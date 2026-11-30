#!/bin/zsh
# usage: site_checks_private.sh <site worktree> <log> [port]
# = ~/aias/_worktrees/_runner_tmp/r1129b/site_checks.sh with Playwright on a private port (playwright.rehearsal.config.ts,
# untracked in the worktree), so a second lane's server on 4321 is never reused. Times each stage.
export PATH=/Users/pablou/aias/_worktrees/_node/node-v24.11.0-darwin-arm64/bin:$PATH
export PW_CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
export PW_PORT=${3:-47431}
cd $1 || exit 9
L=$2; : > $L
t() { date +%s; }
s=$(t); npx vitest run > $L.vitest 2>&1; echo "VITEST_EXIT=$? $(( $(t)-s ))s" >> $L
s=$(t); npm run build > $L.build 2>&1; echo "BUILD_EXIT=$? $(( $(t)-s ))s" >> $L
s=$(t); npm run check:launch > $L.launch 2>&1; echo "LAUNCH_EXIT=$? $(( $(t)-s ))s" >> $L
s=$(t); npx playwright test --config playwright.rehearsal.config.ts --reporter=line > $L.pw 2>&1; echo "PW_EXIT=$? $(( $(t)-s ))s" >> $L
echo DONE >> $L
