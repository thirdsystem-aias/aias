#!/bin/zsh
# All texts of v0.99 from the scored files. Usage: make_texts_v0_99.sh DATA OUT KIT [no-pdf] [final "4 January 2027"]
# DATA holds the files of the locked scorer (for the real study osf/v99/data); KIT is a folder with reports/ts_layout.py, scripts/ and brand/.
setopt pipefail errexit
PY=${PY:-/Users/pablou/aias/venv/bin/python}; D=${1:A}; O=${2:A}; KIT=${3:A}; cd ${0:A:h}/../..
export PATH=/opt/homebrew/bin:/Library/TeX/texbin:$PATH
py() { nice -n 15 $PY -B "$@" }
F=(); G=(); if [[ $4 == final ]]; then F=(--final); G=(--final --date $5); fi
[[ -e $D/events_v0_99.json ]] || py papers/v0_99/fill_v0_99.py --events $D
py papers/v0_99/fill_v0_99.py --data $D --out $O $G
py scripts/site_v0_99.py --data $D --out $O
py scripts/build_charts_v0_99.py --data $D --out $O/figs --style $KIT/scripts
py reports/build_brief_v0_99.py --data $D --chart $O/figs/brief_fig_01.pdf --out $O --layout $KIT $F
[[ $4 == no-pdf ]] && exit 0
W=(); if [[ -e $D/MADE_UP ]]; then W=(--watermark 'MADE-UP TEST, NOT A RESULT'); elif [[ $4 != final ]]; then W=(--watermark 'DRAFT, NOT YET APPROVED'); fi
PYTHONPATH=$KIT/scripts py scripts/build_paper_v0_99.py --source $O/PAPER.md --output $O/v0_99_paper.pdf $W
