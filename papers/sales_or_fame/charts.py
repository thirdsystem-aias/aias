#!/usr/bin/env python3
"""The three charts of the joint paper. Each stands beside a table with the same figures. All were designed after the results."""
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / 'scripts'))
import chart_style as cs  # noqa: E402
cs.setup()
INK, GREY, IND, WARM = cs.BLACK, '#6E6E6E', cs.INDIGO, cs.PALETTE['warm_t1']
J = lambda p: json.loads((ROOT / p).read_text(encoding='utf-8'))      # noqa: E731
v72, v73, p72, own = J('osf/v72/data/v72_verdicts.json'), J('osf/v73/data/v73_verdicts.json'), J('papers/v0_72/posthoc_v0_72.json'), json.loads((HERE / 'recompute.json').read_text())
OUT = HERE / 'figs'
OUT.mkdir(exist_ok=True)


def head(fig, title, sub):
    fig.text(.01, .985, title, fontsize=8.6, fontweight='bold', color=INK, va='top')
    fig.text(.01, .985 - .165 / fig.get_figheight(), sub, fontsize=6.9, color=GREY, va='top')


def forest(name, title, sub, rows, height, xmax):
    fig = plt.figure(figsize=(3.35, height))
    head(fig, title, sub)
    ax = fig.add_axes([.345, .31 / height, .63, 1 - .76 / height])
    for i, (lab, r, how) in enumerate(rows):
        col = {'verdict': IND, 'registered': GREY, 'after': GREY}[how]
        ax.plot([r['low'], r['high']], [-i, -i], color=col, lw=1.9, zorder=3, ls=(0, (2, 1.2)) if how == 'after' else '-')
        ax.scatter([r['value']], [-i], s=27, color='white' if how == 'after' else col, edgecolor=col, lw=1.2, zorder=4)
    ax.axvline(.3, color=WARM, lw=1.2, ls=(0, (4, 2)), zorder=2)
    ax.text(.31, .72, 'bar 0.30', fontsize=6.6, color=WARM, va='center')
    ax.set_yticks([-i for i in range(len(rows))]), ax.set_yticklabels([r[0] for r in rows], fontsize=7.4, color=INK)
    ax.set_ylim(-len(rows) + .45, .95), ax.set_xlim(0, xmax), ax.set_xticks([0, .2, .4, .6]), ax.set_xticklabels(['0', '0.2', '0.4', '0.6'], fontsize=7)
    ax.grid(True, axis='x', color='#EAEAEA', lw=.6), ax.set_axisbelow(True), ax.tick_params(length=0)
    ax.set_xlabel('rank correlation, with 95% interval', fontsize=6.9, color=GREY, labelpad=2)
    fig.savefig(OUT / name)
    plt.close(fig)


d = v72['descriptives']
forest('fig_unit.pdf', 'Naming, liters, dollars and price', '188 best sellers in Iowa', [
    ('Liters', v72['tests']['H_Shelf']['main'], 'verdict'), ('Dollars', d['H_Shelf_in_dollars'], 'registered'),
    ('Price,\nequal liters', v72['tests']['H_Upmarket']['main'], 'verdict'), ('Price,\nequal dollars', own['study1']['naming_price_given_dollars'], 'after')], 2.15, .7)
d = v73['descriptives']
forest('fig_firm.pdf', 'Naming and company sales', 'All 107 companies, and without some of them', [('All 107', v73['tests']['H_Sales']['main'], 'verdict')] + [
    (n, d['H_Sales_' + k], 'registered') for k, n in {'without_tied_brands': 'No 11 tied brands', 'without_agency_ties': 'No agency ties', 'without_mergers': 'No mergers', 'without_franchised_chains': 'No franchises', 'without_insurers_of_many_lines': 'No four insurers'}.items()] + [
    ('No 15 tied brands', J('papers/v0_73/posthoc_ties_v0_73.json')['without all fifteen']['H_Sales']['main'], 'after')], 2.6, .7)

fig = plt.figure(figsize=(3.35, 2.2))
head(fig, 'How often the entries are named, by price', 'Mean share of the 60 answers, in %')
ax = fig.add_axes([.17, .13, .80, .62])
for i, x in enumerate(p72['price_thirds']):
    for k, (r, col) in enumerate(((x, IND), (x['best_sellers'], WARM))):
        v, y = 100 * r['mean_naming_rate'], -i + (.19 if k == 0 else -.19)
        ax.barh([y], [v], height=.34, color=col)
        ax.text(v + .7, y, f'{v:.0f}' if v >= 1 and round(v) >= 1 and v > 1 else 'under 1', va='center', fontsize=7, color=INK)
ax.set_yticks([0, -1, -2]), ax.set_yticklabels(['Cheapest', 'Middle', 'Dearest'], fontsize=7.4, color=INK), ax.set_xticks([]), ax.set_xlim(0, 50), ax.tick_params(length=0), ax.spines['bottom'].set_visible(False)
for x, col, lab in ((.17, IND, 'all entries'), (.45, WARM, 'best-selling third of each kind')):
    fig.patches.append(plt.Rectangle((x, .055), .022, .034, color=col, transform=fig.transFigure))
    fig.text(x + .032, .072, lab, fontsize=6.9, va='center', color=INK)
fig.savefig(OUT / 'fig_price.pdf')
plt.close(fig)
print('three charts in', OUT)
