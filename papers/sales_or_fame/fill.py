#!/usr/bin/env python3
"""Fills sales_or_fame_template.md from the locked verdict files, the post hoc files of the two separate drafts and recompute.json.
Declarations come sentence by sentence from the two separate drafts. Writes sales_or_fame_draft.md and NUMBERS_LEDGER.csv. Stops at an unknown key."""
import csv
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
P = {'v72': 'osf/v72/data/v72_verdicts.json', 'v73': 'osf/v73/data/v73_verdicts.json', 'p72': 'papers/v0_72/posthoc_v0_72.json', 'p73': 'papers/v0_73/posthoc_v0_73.json', 'own': 'papers/sales_or_fame/recompute.json', 't72': 'papers/v0_72/posthoc_ties_v0_72.json', 't73': 'papers/v0_73/posthoc_ties_v0_73.json'}
D = {k: json.loads((ROOT / v).read_text(encoding='utf-8')) for k, v in P.items()}
V, SRC = {}, {}


def f2(x, n=2):
    s = f'{x:.{n}f}'
    s = s[1:] if float(s) == 0 and s[0] == '-' else s
    return s.replace('-', '−')


def tri(r, bar=None):
    """value (low to high); a third decimal where two would hide the side of the bar"""
    n = lambda x: f2(x, 3) if bar is not None and x != bar and f'{x:.2f}' in (f'{bar:.2f}', f'{-bar:.2f}') else f2(x)      # noqa: E731
    return f"{n(r['value'])} ({n(r['low'])} to {n(r['high'])})"


def put(key, text, src, raw):
    V[key], SRC[key] = str(text), (src, raw)


def res(key, r, src, bar=None):
    put(key, tri(r, bar), src, [r['value'], r['low'], r['high']])
    put(key + '.v', f2(r['value']), src, r['value'])


t72, t73, d72, d73 = D['v72']['tests'], D['v73']['tests'], D['v72']['descriptives'], D['v73']['descriptives']
assert D['v72']['verdicts'] == {'H_Shelf': 'UNDETERMINED', 'H_Upmarket': 'CONFIRMED'} and D['v73']['verdicts'] == {'H_Sales': 'CONFIRMED', 'H_AdMoney': 'UNDETERMINED'}
for k, r in {'s1.liters': t72['H_Shelf']['main'], 's1.price': t72['H_Upmarket']['main'], 's1.dollars': d72['H_Shelf_in_dollars'], 's1.stores': d72['H_Shelf_by_store_months'],
             's1.price_value': d72['H_Upmarket_by_question_value'], 's1.past': d72['past_change_as_the_outcome']}.items():
    res(k, r, P['v72'])
put('s1.liters95', V['s1.liters'].replace('(', '(95% interval '), P['v72'], t72['H_Shelf']['main'])
res('s2.sales', t73['H_Sales']['main'], P['v73'])
put('s2.sales3', tri(t73['H_Sales']['main'], .3), P['v73'], t73['H_Sales']['main'])
for k, r in {'s2.ads': t73['H_AdMoney']['main'], 's2.ads2': t73['H_AdMoney']['second_condition'], 's2.past': d73['past_growth_as_the_outcome'], 's2.adsalone': d73['H_Sales_with_advertising_in_its_place'],
             's2.sales_tied': d73['H_Sales_without_tied_brands'], 's2.sales_agency': d73['H_Sales_without_agency_ties'], 's2.sales_mergers': d73['H_Sales_without_mergers'],
             's2.sales_franchised': d73['H_Sales_without_franchised_chains'], 's2.sales_insurers': d73['H_Sales_without_insurers_of_many_lines']}.items():
    res(k, r, P['v73'])
    if k.startswith('s2.sales_'):
        assert r['verdict'] == 'UNDETERMINED'
x1, x2 = D['t72'], D['t73']      # after the result: the ties found then, and one company out at a time
Z1, Z2 = x1['without the marked ones and Absolut'], x2['without all fifteen']
assert (Z1['H_Shelf']['main']['brands'], Z2['H_Sales']['main']['brands'], Z2['H_AdMoney']['main']['brands']) == (181, 92, 74)
for k, r, q in (('t1.liters', Z1['H_Shelf']['main'], 't72'), ('t1.price', Z1['H_Upmarket']['main'], 't72'), ('t2.sales15', Z2['H_Sales']['main'], 't73'), ('t2.ads15', Z2['H_AdMoney']['main'], 't73')):
    res(k, r, P[q])
put('o.sales', len(x2['one company out']['H_Sales']['not_confirmed']), P['t73'], len(x2['one company out']['H_Sales']['not_confirmed']))
put('o.ads', len(x2['one company out']['H_AdMoney']['confirmed']), P['t73'], len(x2['one company out']['H_AdMoney']['confirmed']))
o = D['own']
res('w.price_dollars_held', o['study1']['naming_price_given_dollars'], P['own'])
res('w.price_liters', o['study1']['price_liters'], P['own'])
put('w.sales975', f"{o['study2']['naming_sales_975']['low']:.3f}", P['own'], o['study2']['naming_sales_975']['low'])
res('w.sales_ads', o['study2']['sales_ads'], P['own'])
w = o['worlds']
fame, money = w['s1 fame made of 0.6 liters, 0.3 price, 0.75 chance'], w['s1 follows dollars and chance, sees no price']
pct = lambda x, t='%': f'{100 * x:.0f}{t}'      # noqa: E731
assert fame['price']['as_high_as_observed'] == 0
put('wo.fame.price', pct(fame['price']['passes']), P['own'], fame['price']['passes'])
put('wo.fame.liters', pct(fame['liters']['passes']), P['own'], fame['liters']['passes'])
put('wo.fame.sales', pct(w['s2 fame made of 0.6 sales, 0.8 chance']['sales']['passes']), P['own'], w['s2 fame made of 0.6 sales, 0.8 chance']['sales']['passes'])
put('wo.fame.price.m', f2(fame['price']['mean']), P['own'], fame['price']['mean'])
put('wo.dollars.price', pct(money['price']['passes']), P['own'], money['price']['passes'])
put('wo.dollars.liters', pct(money['liters']['passes']), P['own'], money['liters']['passes'])
p72, p73 = D['p72'], D['p73']
for i, x in enumerate(p72['price_thirds']):
    b = x['best_sellers']
    share = lambda v: 'under 1%' if v < .01 else pct(v)      # noqa: E731
    for k, v in {'entries': x['entries'], 'ever': x['ever_named'], 'rate': share(x['mean_naming_rate']), 'bn': b['entries'], 'bever': b['ever_named'], 'brate': share(b['mean_naming_rate'])}.items():
        put(f'p.{i}.{k}', v, P['p72'], x['mean_naming_rate'] if k == 'rate' else b['mean_naming_rate'] if k == 'brate' else v)
res('ph.without_the_cheapest_third', p72['price_figure_on_parts']['without_the_cheapest_third'], P['p72'])
res('f.price_list', p72['fame']['price_given_liters_and_the_list'], P['p72'])
m = p72['made_up_models']['models']['names the well-known brands with equal chance, whatever the price']['H_Upmarket']
assert m['confirmed'] == 1
put('f.listmean', f2(m['mean']), P['p72'], m['mean'])
res('f.sales_fame', p73['fame']['naming_and_sales_given_fame'], P['p73'])
res('n.investing', p73['each_industry_alone']['investing'], P['p73'])
res('n.pool_raw', p73['pooling']['centered ranks as they are']['H_AdMoney'], P['p73'])
res('n.pool_std', o['study2']['ads_standardized_ranks'], P['own'])
put('n.pairs2', pct(p73['pairs']['of_untied']), P['p73'], p73['pairs']['of_untied'])
put('n.pairs2n', p73['pairs']['untied'], P['p73'], p73['pairs']['untied'])
put('n.never1', d72['brands_never_named'], P['v72'], 127)
put('n.never2', d73['brands_never_named'], P['v73'], 58)
put('n.neverliters', pct(p72['never_named']['liters_share_pooled']), P['p72'], p72['never_named']['liters_share_pooled'])
put('n.cuervo', pct(p72['kinds']['tequila']['best_seller_share']), P['p72'], p72['kinds']['tequila']['best_seller_share'])
put('n.out1', pct(p72['names']['outside_share']), P['p72'], p72['names']['outside_share'])
put('n.outrum', pct(p72['kinds']['rum']['outside_share']), P['p72'], p72['kinds']['rum']['outside_share'])
put('n.out2', pct(p73['names']['outside_share']), P['p73'], p73['names']['outside_share'])
rd = lambda p: list(csv.DictReader((ROOT / p).read_text(encoding='utf-8').splitlines()))      # noqa: E731
T1, T2 = rd('osf/v72/data/table_v0_72.csv'), rd('osf/v73/data/table_v0_73.csv')
for T, reg, col, size in ((T1, 'osf/v72/prereg/brands_v0_72.csv', 'share_of_registry_liters', 'liters'), (T2, 'osf/v73/prereg/brands_v0_73.csv', 'share_of_registry_sales', 'sales')):
    full, tot = {}, {}      # from full precision: the tables round once already, and Caliber's rum (1.7496%) would print 1.8%
    for r in rd(reg):
        full[r['category'], r['brand']] = float(r[size])
        tot[r['category']] = tot.get(r['category'], 0) + float(r[size])
    for r in T:
        x = full[r['category'], r['brand']] / tot[r['category']]
        assert abs(x - float(r[col])) < 6e-6
        r[col] = x
hit = {(r['category'], r['brand']): int(r['answers_naming']) for r in T1}
assert hit['vodka', 'Hawkeye'] == 0
put('n.greygoose', hit['vodka', 'Grey Goose'], 'osf/v72/data/table_v0_72.csv', 45)
put('n.adfirms', sum(r['ads'] != '' for r in rd('osf/v73/prereg/brands_v0_73.csv')), 'osf/v73/prereg/brands_v0_73.csv', 91)


# ------------------------------------------------------------------------------------------------ declarations, sentence by sentence from the two drafts
def section(v, head):
    x = (ROOT / f'papers/v0_{v}/v0_{v}_paper_draft.md').read_text(encoding='utf-8')
    return [q.strip() for q in x.split(f'## {head} {{-}}\n')[1].split('\n## ')[0].strip().split('\n\n')]


a, b = section('72', 'Conflict of interest'), section('73', 'Conflict of interest')
assert len(a) == len(b) == 4 and a[0] == b[0] and a[3] == b[3]
s1, s2 = (re.findall(r'The questions ask for [^.]*\.', x[2])[0] for x in (a, b))
assert a[2].replace(s1, '') == b[2].replace(s2, '')
put('coi', '\n\n'.join([a[0], '*Study 1.* ' + a[1], '*Study 2.* ' + b[1], a[2].replace(s1, f'[Study 1] {s1} [Study 2] {s2} [Both]'), a[3]]), 'the two drafts', 'verbatim')
a, b = section('72', 'Use of the results'), section('73', 'Use of the results')
assert a == b
put('use', a[0], 'the two drafts', 'verbatim')
a, b = section('72', 'Financial interests')[0], section('73', 'Financial interests')[0]
one = 'Third System, the author\'s research entity, began offering paid brand diagnostics based on the AIAS measure in December 2026. '
assert a.startswith(one) and b.startswith(one)
put('fin', one + '[Study 1] ' + a[len(one):] + ' [Study 2] ' + b[len(one):], 'the two drafts', 'verbatim')

# ------------------------------------------------------------------------------------------------ appendix A
NAME = {'vodka': 'vodka', 'bourbon': 'bourbon', 'canadian': 'Canadian whisky', 'scotch': 'Scotch whisky', 'tequila': 'tequila', 'rum': 'rum', 'gin': 'gin', 'brandy': 'brandy and cognac',
        'restaurants': 'restaurants', 'clothing': 'clothing and shoes', 'stores': 'stores', 'furniture': 'furniture', 'airlines': 'airlines', 'investing': 'investment firms', 'insurance': 'car insurance', 'supermarkets': 'supermarkets'}
MODEL = {'claude-fable-5-2': 'Claude Fable 5.2', 'gpt-6-astra': 'GPT-6 Astra', 'gemini-4-carbon': 'Gemini 4 Carbon'}
Q1 = {'recommend': 'recommend', 'home': 'a bottle for home', 'party': 'a party', 'value': 'good value'}
Q2 = {'recommend': 'recommend', 'newcomer': 'a friend new to the US', 'trust': 'trust', 'value': 'good value'}


def rows(d, x, y, qs, cats, extra, bars):
    def cell(t, k):
        r = d.get(f'{t}_{k}')
        return '' if r is None else tri(r, bars[t]) + {'CONFIRMED': ' C', 'UNDETERMINED': ' U', 'FALSIFIED': ' F'}.get(r.get('verdict'), '')
    out = [(f'{n} only', cell(x, f'by_model_{m}'), cell(y, f'by_model_{m}')) for m, n in MODEL.items()]
    out += [(f'Question: {n}', cell(x, f'by_question_{q}'), cell(y, f'by_question_{q}')) for q, n in qs.items()]
    out += [(f'Without {NAME[c]}', cell(x, f'without_{c}'), cell(y, f'without_{c}')) for c in cats]
    return out + [(n, cell(x, k), cell(y, k)) for k, n in extra.items()]


def latex(head, first, body):
    L = [r'\begin{tabular}{@{}>{\raggedright\arraybackslash}p{.36\linewidth}ll@{}}', r'\toprule ' + ' & '.join(head) + r' \\ \midrule']
    L += [' & '.join(r).replace('%', r'\%').replace('&&', '&') + r' \\' for r in [first] + body]
    return '\n'.join(L + [r'\bottomrule\end{tabular}'])


A1 = rows(d72, 'H_Shelf', 'H_Upmarket', Q1, list(NAME)[:8], {'without_Iowa_and_store_brands': 'Without home and store brands', 'without_tied_brands': 'Without the tied brands'}, {'H_Shelf': .3, 'H_Upmarket': 0})
A2 = rows(d73, 'H_Sales', 'H_AdMoney', Q2, list(NAME)[8:], {'without_tied_brands': 'Without 11 tied brands', 'without_agency_ties': 'Without 4 agency ties', 'without_mergers': 'Without mergers', 'without_franchised_chains': 'Without franchised chains',
          'without_insurers_of_many_lines': 'Without four insurers', 'with_the_tag_for_advertising_alone': 'Plain advertising tag alone'}, {'H_Sales': .3, 'H_AdMoney': 0})
after = lambda n, r, a, b: (n + ' (post hoc)', tri(r[a]['main'], .3), tri(r[b]['main'], 0))      # noqa: E731
A1 += [after('Without those and Absolut', Z1, 'H_Shelf', 'H_Upmarket')]
A2 += [after('Without all 15 tied brands', Z2, 'H_Sales', 'H_AdMoney'), after('Without all 7 agency brands', x2['without all seven agency brands'], 'H_Sales', 'H_AdMoney'), after('Without Crocs alone', x2['without Crocs'], 'H_Sales', 'H_AdMoney')]
put('tableA', '\n'.join([r'\begin{table}[H]\centering\footnotesize\setstretch{1.0}\renewcommand{\arraystretch}{.98}', r'\caption{Study 1, on parts of the data.}',
    latex(['Part of the data', 'Liters test', 'Price test'], ('Registered analysis', V['s1.liters'] + ' U', V['s1.price'] + ' C'), A1), r'\end{table}', '',
    r'\begin{table}[H]\centering\footnotesize\setstretch{1.0}\renewcommand{\arraystretch}{.98}', r'\caption{Study 2, on parts of the data.}',
    latex(['Part of the data', 'Sales test', 'Advertising test'], ('Registered analysis', V['s2.sales3'] + ' C', V['s2.ads'] + ' U'), A2), r'\end{table}']), 'the two verdict files', 'table')


# ------------------------------------------------------------------------------------------------ appendix D: three columns a page
AGENCY = {'Absolut', 'New Amsterdam', 'Four Roses', 'John Barr', 'The Dalmore', 'E&J', 'Starbucks', "Domino's", 'Ross', 'Burlington', 'Crocs', 'Nike', 'Delta'}
SUPPLY = {"McDonald's", 'Walmart', 'Target', 'Costco', "Macy's", "BJ's Wholesale", 'American Airlines', 'Frontier'}
FOUND_LATER = {'Absolut', 'Crocs', 'Nike', 'Delta', 'Frontier'}
assert {r['brand'] for r in T1 + T2 if r['declared_tie'] == '1'} | FOUND_LATER == AGENCY | SUPPLY


def brand_table(T, share, heads, marks):
    lines = []
    for c in dict.fromkeys(r['category'] for r in T):
        lines.append(('h', heads[c]))
        for r in T:
            if r['category'] == c:
                lines.append(('r', r['brand'].replace('&', r'\&') + (r'\textdagger{}' if r['brand'] in AGENCY else '') + (r'\textdaggerdbl{}' if r['brand'] in SUPPLY else '') + (r'\S{}' if r['brand'] in marks else ''), r['answers_naming'], f"{100 * float(r[share]):.1f}\\%"))
    return lines


def three(lines, pages):
    out = []
    for per in pages:
        page = []
        for _ in range(3):
            col, lines = lines[:per], lines[per:]
            while col and col[-1][0] == 'h':
                lines.insert(0, col.pop())
            page.append(col)
        cols = []
        for i, col in enumerate(page):
            if not col:
                cols.append(r'\begin{minipage}[t]{.318\linewidth}\end{minipage}')
                continue
            z = [r'\begin{minipage}[t]{.318\linewidth}\begin{tabular}[t]{@{}>{\raggedright\arraybackslash}p{.57\linewidth}@{\hspace{3pt}}r@{\hspace{7pt}}r@{}}', r'\toprule Brand & Named & Part \\ \midrule']
            for j, l in enumerate(col):
                z.append((r'\multicolumn{3}{@{}l}{\textbf{' + l[1] + r'}} \\') if l[0] == 'h' else ' & '.join(l[1:]) + r' \\')
            cols.append('\n'.join(z + [r'\bottomrule\end{tabular}\end{minipage}']))
        out.append('\\noindent' + '\\hfill\n'.join(cols))
    assert not lines, len(lines)
    return out


H1 = {'vodka': 'Vodka', 'bourbon': 'Bourbon', 'canadian': 'Canadian whisky', 'scotch': 'Scotch whisky', 'tequila': 'Tequila', 'rum': 'Rum', 'gin': 'Gin', 'brandy': 'Brandy and cognac'}
H2 = {'restaurants': 'Restaurant and coffee chains', 'clothing': 'Clothing and shoes', 'stores': 'Stores', 'furniture': 'Furniture and mattresses', 'airlines': 'Airlines', 'investing': 'Investment firms', 'insurance': 'Car insurance', 'supermarkets': 'Supermarkets'}
assert (len(T1), len(T2)) == (188, 107)
PAGES1, PAGES2 = (43, 24), (40,)
s = '```{=latex}\n' + r'\begingroup\linespread{1}\fontsize{7.2}{8.5}\selectfont\setlength{\parskip}{0pt}\setlength{\tabcolsep}{2pt}\setlength{\aboverulesep}{1pt}\setlength{\belowrulesep}{1pt}' + '\n'
one = three(brand_table(T1, 'share_of_registry_liters', H1, ()), PAGES1)
two = three(brand_table(T2, 'share_of_registry_sales', H2, ('Travelers', 'The Hartford', 'Donegal', 'Lemonade')), PAGES2)
body = s + '\\par\\vspace{8pt}{\\footnotesize\\textbf{Study 1: best sellers in Iowa}}\\par\\vspace{3pt}\n' + '\n\\clearpage\n{\\footnotesize\\textbf{Study 1, continued}}\\par\\vspace{3pt}\n'.join(one)
body += '\n\\par\\vspace{12pt}\n{\\footnotesize\\textbf{Study 2: listed companies with one main brand}}\\par\\vspace{3pt}\n' + '\n'.join(two) + '\n\\endgroup\n```'
put('tableD', body, 'the two locked tables', 'table')

t = (HERE / 'sales_or_fame_template.md').read_text(encoding='utf-8')
used = set(re.findall(r'\{\{([\w.]+)\}\}', t))
missing = used - set(V)
assert not missing, missing
raw_latex = re.compile(r'(\\begin\{(?:figure|table)\}.*?\\end\{(?:figure|table)\})', re.S)
for k in used:
    v = V[k]
    t = ''.join(p.replace('{{' + k + '}}', v.replace('%', r'\%') if i % 2 and k not in ('tableA', 'tableD') else v) for i, p in enumerate(raw_latex.split(t)))
assert '{{' not in t
(HERE / 'sales_or_fame_draft.md').write_text(t, encoding='utf-8')
with open(HERE / 'NUMBERS_LEDGER.csv', 'w', encoding='utf-8', newline='') as h:
    c = csv.writer(h, lineterminator='\n')
    c.writerow(['key', 'printed', 'file', 'full value'])
    for k in sorted(used - {'tableA', 'tableD', 'coi', 'use', 'fin'}):
        c.writerow([k, V[k], SRC[k][0], json.dumps(SRC[k][1])])
print('filled', len(used), 'keys')
