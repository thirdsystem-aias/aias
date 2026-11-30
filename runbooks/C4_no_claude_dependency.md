# C4 · Website, its build and the deposit scripts: Claude dependency check (Mon Nov 30, 2026)

**Result: no functional dependency on Claude, Anthropic APIs or Claude-only tools.** Everything below runs with every API key removed from the environment.

## What was checked
- **Website** (`github.com/thirdsystem-aias/website`, `origin/main` 1677e79): `package.json`, `next.config.mjs`, `vercel.json`, `.github/workflows/ci.yml`, `scripts/`, `src/`, `tests/`, `boards/`, `content/`.
  - Dependencies: next, react, react-dom, @vercel/analytics; dev: tailwind, postcss, typescript, vitest, playwright, axe-core, htmlparser2. No `@anthropic-ai/*`, no `openai`, no MCP package.
  - Environment: the code reads only `PW_CHROME` (local browser tests). Vercel project has no environment variables (README). Static export (`output: 'export'`).
  - Network from build scripts: none to any AI host (hosts named in scripts are schema.org, ssrn.com, osf.io, orcid.org, fonts.googleapis.com, etc., as page links).
  - Every "Claude"/"Anthropic"/"OpenAI" hit is page content (model names in study text, data and tests), not code that calls a service.
  - **Rebuilt from scratch with all keys unset** (fresh local clone of 1677e79 in /tmp, `npm ci --include=dev`, `npm run build`): exit 0; check-held clean; check-links 2,204 internal links and assets OK across 83 pages. `npm test`: 23 files, 336 tests passed.
  - Deploy: push to `main` → Vercel builds on its own Node; GitHub Actions CI runs build, unit and browser tests. Neither involves Claude.
- **Deposit and upload scripts**: `scripts/osf_upload.py`, `_worktrees/_runner_tmp/osf_deposit/osf_deposit.py`, `scripts/january_move/{jm_common,osf_registration,zenodo_deposit}.py` (branch `january-move`), `scripts/generate_ssrn_packet.py`, `scripts/v20_osf_deposit.sh`, `assemble_v18_osf_deposit.sh`: standard library only (urllib); tokens `OSF_TOKEN`, `ZENODO_TOKEN`; zero calls to Anthropic. The only "Claude" string is a comment in `assemble_v18_osf_deposit.sh`.

## Soft dependencies and risks found (not API calls, but they matter in lean mode)
1. **Page source format.** The site's source of truth is `boards/*.dc.html`, "designed and approved on the Gate A canvas" (README: change the board on the canvas, copy the file into `boards/`). The files are plain HTML in git and the build only reads them, so pages can be edited by hand; the canvas is an authoring convenience, not a build step. If the canvas is a Claude tool, editing pages after Dec 9 means editing the HTML directly (and re-running `python3 scripts/*_data.py` where the build asks for it).
2. **`osf_deposit.py` is not in git.** It lives only in `~/aias/_worktrees/_runner_tmp/osf_deposit/` (untracked scratch). A copy with its tests and README is now in `runbooks/vendor/` (SHA-256 ad7a10d8…b02b; 24/24 tests pass); the wrappers fall back to it.
3. **Node is not installed system-wide.** Local builds use a portable Node at `~/aias/_worktrees/_node/node-v24.11.0-darwin-arm64/bin`. Vercel and CI are unaffected. Locally: prefix `PATH=~/aias/_worktrees/_node/node-v24.11.0-darwin-arm64/bin:$PATH`.
4. **`NODE_ENV=production` is set in the login shell**, so a plain `npm ci` skips dev dependencies and `npm run build` fails (`htmlparser2` not found). Use `npm ci --include=dev`.
5. **Keys in `~/.zshrc`.** `OSF_TOKEN`, `SERPAPI_KEY`, `DATAFORSEO_*`, `ANTHROPIC_API_KEY*` are exported as literal values in `~/.zshrc`; only `ZENODO_TOKEN` is read from the keychain. Not a Claude dependency; a hygiene risk. Recommended: move them to keychain items of the same names, as `ZENODO_TOKEN` is.
6. **Process dependencies on claude.ai pages.** The control panel is a claude.ai artifact, and the Claims Register (the site ships only approved claims) appears to be kept there or in project docs (not verified). Reading them works on any tier; the build does not read them.
7. **Text only:** the SSRN packet template asks to "update memory … userMemories" (a Claude memory step). Ignore it in lean mode; the runbooks log the abstract ID instead.
