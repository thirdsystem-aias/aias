# v0.46 (#76) r2 PDFs: OSF upload list (NOT uploaded)

Sun 29 Nov 2026, runner lane A, on Pablo's 9:00 am go ("#76 PDFs: r2 go"). Project ec6wh, osfstorage, folder
`v46-stage2/`, beside the r1 files already there (r1 is kept; every row below is a new file, so no OSF file gets a new
version). SHA-256 and bytes computed on the Mac from the committed files. Nothing has been uploaded.

| # | Local path (branch, commit) | Published OSF path | SHA-256 | Bytes |
|---|---|---|---|---|
| 1 | osf/v46/stage2/stage2_manuscript_r2.pdf (v0.46-stage2-r2, 7fa2256) | v46-stage2/osf/v46/stage2/stage2_manuscript_r2.pdf | 8bfb26c7aef09b0f9cf4081e98676b339dba9a4c839a67822052dfef9f6375cc | 245,246 |
| 2 | osf/v46/stage2/stage2_manuscript_r2.md (v0.46-stage2-r2, 7fa2256) | v46-stage2/osf/v46/stage2/stage2_manuscript_r2.md | 81ecf1416254f5b21aae6916d444e41d2ffc7fdd43115b4a77cba90a7cb0c6a9 | 122,005 |
| 3 | osf/v46/stage2/stage2_manuscript_template_r2.md (v0.46-stage2-r2, 02afd72) | v46-stage2/osf/v46/stage2/stage2_manuscript_template_r2.md | ebbbe27d7ecf95b0f423fb6c43b4fefbc3ece82dc656ed76f92116cb3f205408 | 31,937 |
| 4 | reports/briefs/v0_46/TS-BR-v0.46-r2_asked-to-pick-one-brand-for-a-buyer-ai-models-chose-the.pdf (brief-v0-46-r2, 9541239) | v46-stage2/reports/briefs/v0_46/TS-BR-v0.46-r2_asked-to-pick-one-brand-for-a-buyer-ai-models-chose-the.pdf | 120a7903fa2236022a4172f42d14aad0a856e435c1f49da1302786695dd8c313 | 80,149 |
| 5 | reports/briefs/v0_46/brief_v0_46_r2_provenance.json (brief-v0-46-r2, 9541239) | v46-stage2/reports/briefs/v0_46/brief_v0_46_r2_provenance.json | 4e6e5bb57bf17028798d0ad43742282b6ad2b4620b6bd243526bd93365be5a0c | 14,597 |

Not re-uploaded, because they are unchanged: `fill_stage2_v0_46.py` (cab7513b…) and `build_stage2_pdf_v0_46.py`
(9a43b6d3…), already in v46-stage2; r2 is filled with `fill_stage2_v0_46.py --rev=r2` and built with
`build_stage2_pdf_v0_46.py --source <abs path>/stage2_manuscript_r2.md --output <abs path>/stage2_manuscript_r2.pdf`
from commit 12280eb. The numbers ledger `stage2_numbers_v0_46.json` is byte-identical (658907c7…). The PDF is built by
xelatex, which stamps a creation date, so a rebuild gives the same text and a different hash.
