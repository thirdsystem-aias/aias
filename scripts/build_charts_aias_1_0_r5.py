#!/usr/bin/env python3
"""Figures for revision r5 of the AIAS 1.0 synthesis paper (December 23, 2026).

The six figures locked at tag aias-1-0-charts-locked stay in reports/figs/aias_1_0/.
This script writes corrected versions to reports/figs/aias_1_0_r5/. Its values come from
osf/aias_1_0/aias_1_0_r5_recompute.json, recomputed from the stored answers.

Usage: python scripts/build_charts_aias_1_0_r5.py
"""
import json
import logging
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.font_manager as fm
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Patch

logging.getLogger("matplotlib.font_manager").setLevel(logging.ERROR)
REPO = Path(__file__).resolve().parent.parent
DATA = json.loads((REPO / "osf/aias_1_0/aias_1_0_r5_recompute.json").read_text())
OUT = REPO / "reports/figs/aias_1_0_r5"
INDIGO, LILAC, VIOLET, CYAN = "#37237B", "#7B5FB8", "#A560E8", "#3E8EC9"
INK, GRAY, SOFT, LINE = "#1A1A1A", "#555555", "#777777", "#CCCCCC"
CELL = {"A": INDIGO, "B": VIOLET, "C": CYAN}
SSRN = {"v0.16": "6791999", "v0.17": "6802261", "v0.18": "6806558",
        "v0.19": "6809182", "v0.20": "6811441", "v0.21": "6815378"}

for folder in (Path.home() / ".fonts/Akkurat", Path.home() / "Library/Fonts"):
    if folder.exists():
        for f in list(folder.glob("*.otf")) + list(folder.glob("*.ttf")):
            if "akkurat" in f.name.lower():
                fm.fontManager.addfont(str(f))
plt.rcParams["font.family"] = ["Akkurat Pro", "DejaVu Sans"]


def page(h, title, subtitle, source):
    fig = plt.figure(figsize=(9.4, h))
    fig.text(0.05, 1 - 0.22 / h, title, fontsize=15, fontweight="bold", color=INK, va="top")
    fig.text(0.05, 1 - 0.55 / h, subtitle, fontsize=11, color=GRAY, va="top")
    fig.add_artist(plt.Line2D([0.05, 0.95], [1 - 0.85 / h] * 2, color=INDIGO, lw=0.8))
    fig.text(0.05, 0.12 / h, source, fontsize=9, style="italic", color=SOFT, va="bottom")
    return fig


def clean(ax, grid):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(LINE)
    ax.set_axisbelow(True)
    ax.grid(axis=grid, color=LINE, alpha=0.4, lw=0.5)
    ax.tick_params(labelsize=10.5, colors=INK)


def save(fig, name):
    fig.savefig(OUT / name)
    plt.close(fig)
    print("wrote", name)


def chart_01():
    fig = page(5.2, "Three layers of brand availability",
               "The proposal. Whether the third layer is distinct from the other two is an open question",
               "Source: conceptual diagram.")
    ax = fig.add_axes([0.05, 0.10, 0.90, 0.70]); ax.set_xlim(0, 12); ax.set_ylim(0, 6); ax.axis("off")
    for x, name, sub, cite, c in (
            (2, "Mental Availability", "The buyer's memory\nsupplies the brand", "Sharp 2010", LILAC),
            (6, "Physical Availability", "The buyer finds\nthe brand on sale", "Sharp 2010;\nRomaniuk and Sharp 2021", LILAC),
            (10, "AI Availability", "An AI assistant\nnames the brand", "This paper measures\none component, Presence", INDIGO)):
        ax.add_patch(FancyBboxPatch((x - 1.7, 1.9), 3.4, 3.1, boxstyle="round,pad=0.05,rounding_size=0.12",
                                    facecolor=c, edgecolor="none"))
        ax.text(x, 4.2, name, ha="center", va="center", fontsize=14, fontweight="bold", color="white")
        ax.text(x, 3.0, sub, ha="center", va="center", fontsize=11.5, color="white")
        ax.text(x, 1.5, cite, ha="center", va="top", fontsize=10, style="italic", color=GRAY)
    save(fig, "chart_01_three_layers.pdf")


def chart_02():
    fig = page(4.9, "Six studies, five categories, three procedures",
               "Only v0.20 and v0.21 used the full procedure that this paper describes",
               "Source: phase papers v0.16 to v0.21 (SSRN numbers above) and their registrations.")
    ax = fig.add_axes([0.03, 0.10, 0.94, 0.68]); ax.set_xlim(-0.5, 5.5); ax.set_ylim(0, 5); ax.axis("off")
    rows = (("v0.16", "Kitchen knives", "No recognition\nquestion\nSearch data compared\nTwo models scored", LINE),
            ("v0.17", "Premium cookware", "Recognition asked\nfor four brands\nOne recall channel", LINE),
            ("v0.18", "Indie fragrance", "Recognition for all\nOne recall channel", LILAC),
            ("v0.19", "Headphones", "Recognition for all\nTwo recall channels\nNo Identity Load\ncontrast", LILAC),
            ("v0.20", "Skincare", "Full procedure", INDIGO), ("v0.21", "Cosmetics", "Full procedure", INDIGO))
    ax.plot([0, 5], [3.9, 3.9], color=LINE, lw=1.5, zorder=1)
    for i, (v, cat, txt, c) in enumerate(rows):
        ax.scatter([i], [3.9], s=230, color=c, edgecolor="white", lw=2, zorder=3)
        ax.text(i, 4.4, v, ha="center", va="bottom", fontsize=12.5, fontweight="bold", color=INK)
        ax.text(i, 3.45, cat, ha="center", va="top", fontsize=11.5, fontweight="bold", color=INDIGO)
        ax.text(i, 2.85, txt, ha="center", va="top", fontsize=10, color=GRAY, linespacing=1.4)
        ax.text(i, 0.75, "SSRN " + SSRN[v], ha="center", va="top", fontsize=9, style="italic", color=SOFT)
    save(fig, "chart_02_studies.pdf")


def chart_03():
    fig = page(5.8, "Brands that the models recognize and rarely name",
               "Recognized by five or six of six models, and named in at most 2 of 18 answers to category questions",
               "Source: recounted from the stored answers of v0.17 to v0.21. v0.16 asked no recognition question.\n"
               "In v0.17 recognition was asked for four brands only. Cells A, B and C are defined in each study.")
    ax = fig.add_axes([0.08, 0.21, 0.87, 0.58])
    v18 = DATA["v18"]["iwachu"]
    data = [("v0.17\nPremium cookware", {"J": 1}, "4 asked"),
            ("v0.18\nIndie fragrance", {"A": v18["cell_a_designer_niche"], "B": v18["cell_b_indie_artisan"]}, "of 24"),
            ("v0.19\nHeadphones", DATA["v19"]["wave 1"]["iwachu"], "of 16"),
            ("v0.20\nSkincare", DATA["v20"]["wave 1"]["iwachu"], "of 24"),
            ("v0.21\nCosmetics", DATA["v21"]["wave 1"]["iwachu"], "of 24")]
    for i, (lab, d, n) in enumerate(data):
        b = 0
        for k in ("J", "A", "B", "C"):
            if d.get(k):
                ax.bar(i, d[k], bottom=b, width=0.58, color=CELL.get(k, SOFT), edgecolor="white", lw=1.5)
                ax.text(i, b + d[k] / 2, str(d[k]), ha="center", va="center", color="white", fontsize=11.5, fontweight="bold")
                b += d[k]
        ax.text(i, b + 0.3, f"{b} {'of ' + n if n[0] == '4' else n}", ha="center", va="bottom", fontsize=11.5, fontweight="bold", color=INK)
    ax.set_xticks(range(5)); ax.set_xticklabels([d[0] for d in data]); ax.set_ylim(0, 16)
    ax.set_ylabel("Brands", fontsize=11, color=INK); clean(ax, "y")
    ax.legend(handles=[Patch(color=CELL[c], label=f"Cell {c}") for c in "ABC"] + [Patch(color=SOFT, label="Japanese cell")],
              loc="upper left", frameon=False, fontsize=10.5, ncol=4)
    save(fig, "chart_03_recognized_rarely_named.pdf")


def chart_04():
    fig = page(5.6, "Type 2 brands: named for popularity, rarely named as best",
               "The registered bar is three brands in Cell B. Second wave: June 10, 2026, counted afterwards",
               "Source: v0.20 and v0.21 (May 22, 2026) and the repeat in v0.34, recounted from the stored answers.\n"
               "Bracketed figures: answers to the three \"best\" questions, then to the three \"popular\" questions, each of 18.")
    ax = fig.add_axes([0.07, 0.17, 0.40, 0.62])
    s = [(f"v0.{v}", DATA[f"v{v}"][f"wave {k}"]["type2"], k) for v in (20, 21) for k in (1, 2)]
    for i, (v, t, k) in enumerate(s):
        b = sum(x[1] == "B" for x in t); o = len(t) - b
        ax.bar(i, b, width=0.6, color=VIOLET, edgecolor="white"); ax.bar(i, o, bottom=b, width=0.6, color=LINE, edgecolor="white")
        ax.text(i, b / 2, str(b), ha="center", va="center", color="white", fontweight="bold", fontsize=12)
        ax.text(i, b + o / 2, str(o) if o else "", ha="center", va="center", color=INK, fontweight="bold", fontsize=12)
    ax.axhline(3, color=INK, lw=0.9, ls="--"); ax.text(-0.42, 3.07, "bar for Cell B", fontsize=9.5, color=INK, va="bottom")
    ax.set_xticks(range(4)); ax.set_xticklabels(["v0.20\nfirst wave", "v0.20\nsecond", "v0.21\nfirst wave", "v0.21\nsecond"])
    ax.set_ylim(0, 6.8); ax.set_yticks(range(0, 7)); ax.set_ylabel("Brands", fontsize=11); clean(ax, "y")
    ax.legend(handles=[Patch(color=VIOLET, label="Cell B"), Patch(color=LINE, label="Other cells")], frameon=False, fontsize=10.5, loc="upper left")
    for col, (v, t, k) in enumerate(s):
        x, y = (0.52 if col % 2 == 0 else 0.745), (0.80 if col < 2 else 0.49)
        fig.text(x, y, f"{v}, {'first' if k == 1 else 'second'} wave", fontsize=11, fontweight="bold", color=INDIGO, va="top")
        for j, (b, c, m, n) in enumerate(t):
            fig.text(x, y - 0.05 - 0.043 * j, f"{b.replace('Anastasia Beverly Hills', 'Anastasia B. H.')}, {c} ({m}, {n})", fontsize=10, color=INK, va="top")
    save(fig, "chart_04_type2.pdf")


def chart_05():
    fig = page(6.6, "Popularity mentions minus \"best\" mentions, by cell",
               "δ with 95% intervals, eight brands per cell. Filled: first wave. Hollow: second wave, post hoc",
               "Source: v0.20 and v0.21 (May 22, 2026) and the repeat in v0.34 (June 10, 2026), recounted from the stored answers, with\n"
               "short names and curly apostrophes read. Intervals resample brands only. A: prestige. B: celebrity. C: clinical or drugstore.")
    ax = fig.add_axes([0.17, 0.17, 0.78, 0.60]); y = 0; ticks = []
    for v, name in ((21, "Cosmetics"), (20, "Skincare")):
        for c in "CBA":
            for k, dy in ((1, 0.16), (2, -0.16)):
                d = DATA[f"v{v}"][f"wave {k}"][f"delta {c}"]; m, (lo, hi) = d[0], d[1]
                ax.plot([lo, hi], [y + dy] * 2, color=CELL[c], lw=2.4 if k == 1 else 1.3, solid_capstyle="round")
                ax.scatter([m], [y + dy], s=62, zorder=3, color=CELL[c] if k == 1 else "white", edgecolor=CELL[c], lw=1.4)
                f = lambda q: f"{q + 1e-9:+.2f}".replace("-", "−") if q >= 0 else f"{q - 1e-9:+.2f}".replace("-", "−")
                ax.text(hi + 0.35, y + dy, f"{f(m)}  [{f(lo)}, {f(hi)}]", va="center", fontsize=9.5 if k == 1 else 8.8, color=INK if k == 1 else GRAY)
            ticks.append((y, f"{name}, {c}")); y += 1
        y += 0.45
    ax.axvline(0, color=INK, lw=0.8); ax.set_yticks([t[0] for t in ticks]); ax.set_yticklabels([t[1] for t in ticks])
    ax.set_xlim(-8, 15.5); ax.set_ylim(-0.6, y - 0.75); ax.set_xlabel("δ: mean popularity mentions minus mean \"best\" mentions, per brand", fontsize=10.5); clean(ax, "x")
    fig.text(0.17, 0.835, "Skincare: INDETERMINATE under the locked rule. Cosmetics: CONFIRMED, retrospective.", fontsize=10.5, color=INK, va="center")
    save(fig, "chart_05_delta.pdf")


def chart_06():
    fig = page(5.8, "Brands outside the list that the cosmetics answers keep naming",
               "Answers naming each brand, of 18 to the \"best\" questions and 18 to the \"popular\" questions, first wave",
               "Source: v0.21 (May 22, 2026) and the repeat in v0.34 (June 10, 2026), recounted from the stored answers. The threshold of 6 was\n"
               "set from Glossier's own count, and the list of 50 outside brands was committed after the study had been scored.")
    ax = fig.add_axes([0.08, 0.20, 0.48, 0.58]); plain = lambda b: {"Dior Beauty": "Dior", "Chanel Beauty": "Chanel"}.get(b, b); w1 = [(plain(b), m, n) for b, m, n in DATA["v21"]["off panel >=6 wave 1"]]; w2 = {plain(b): (m, n) for b, m, n in DATA["v21"]["off panel >=6 wave 2"]}
    pos = {"Estée Lauder": (1.9, 0.85, "right"), "Clinique": (0.35, -0.02, "left"), "Make Up For Ever": (0.35, 0.35, "left"), "Chanel": (0.45, -0.25, "left"), "Urban Decay": (0.45, 0.25, "left")}
    for b, m, n in w1:
        c = VIOLET if m == 0 else INDIGO if n == 0 else CYAN
        ax.scatter([m], [n], s=110, color=c, edgecolor="white", lw=1.2, zorder=3, clip_on=False)
        dx, dy, ha = pos.get(b, (0.4, 0.1, "left")); ax.text(m + dx, n + dy, b, fontsize=10.5, ha=ha, va="center", color=INK)
    ax.set_xlim(-0.6, 15); ax.set_ylim(-0.6, 15); ax.set_xlabel("\"Best\" questions", fontsize=11); ax.set_ylabel("\"Popular\" questions", fontsize=11)
    clean(ax, "both")
    fig.text(0.61, 0.79, "Total of 36 answers", fontsize=11, fontweight="bold", color=INK, va="top")
    for x, t in ((0.83, "First"), (0.91, "Second")):
        fig.text(x, 0.73, t, fontsize=10, color=GRAY, va="top", ha="center")
    names = [b for b, *_ in sorted(w1, key=lambda z: -z[1] - z[2])] + [b for b in w2 if b not in {z[0] for z in w1}]
    tot = {b: m + n for b, m, n in w1}
    for j, b in enumerate(names):
        yy = 0.675 - 0.049 * j
        fig.text(0.61, yy, b, fontsize=10.5, color=INK, va="top")
        fig.text(0.83, yy, str(tot.get(b, "under 6")), fontsize=10.5, color=INK, va="top", ha="center")
        fig.text(0.91, yy, str(sum(w2[b])) if b in w2 else "under 6", fontsize=10.5, color=INK, va="top", ha="center")
    fig.legend(handles=[Patch(color=INDIGO, label="\"Best\" only"), Patch(color=VIOLET, label="\"Popular\" only"), Patch(color=CYAN, label="Both")],
               loc="lower left", bbox_to_anchor=(0.60, 0.10), ncol=3, columnspacing=1.0, handlelength=1.2, frameon=False, fontsize=9)
    save(fig, "chart_06_outside_brands.pdf")


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for f in (chart_01, chart_02, chart_03, chart_04, chart_05, chart_06):
        f()
