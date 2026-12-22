"""Draw the paper's figures from manuscript/evidence/results.csv.
Run from the repository root: uv run --with matplotlib --with pandas python -I manuscript/figures.py
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
E = pd.read_csv(ROOT / "manuscript/evidence/results.csv")
OUT = ROOT / "manuscript/figures"
OUT.mkdir(exist_ok=True)
INK, MUTED, GRID, BLUE, GREY = "#1f1f1f", "#5c5c5c", "#e4e4e4", "#257de0", "#8a8a8a"
plt.rcParams.update({"font.family": "sans-serif", "font.sans-serif": ["Helvetica", "Arial", "DejaVu Sans"], "font.size": 9, "axes.edgecolor": MUTED,
                     "text.color": INK, "axes.labelcolor": INK, "xtick.color": MUTED, "ytick.color": INK, "axes.linewidth": 0.6})


def get(item, group):
    r = E[(E["item"] == item) & (E.group == group)]
    assert len(r) == 1, (item, group, len(r))
    return tuple(r.iloc[0][["estimate", "lower", "upper"]])


def forest(ax, rows, lim, ticks, labels, xlab, values=True):
    """rows from top: (label, (estimate, lower, upper), colour, filled) or a heading string."""
    ys, labs = [], []
    for y, r in enumerate(rows):
        if isinstance(r, str):
            ax.text(-0.01, -y, r, transform=ax.get_yaxis_transform(), ha="right", va="center", fontweight="bold"); continue
        lab, (e, lo, hi), c, fill = r
        ax.plot([max(lo, lim[0]), min(hi, lim[1])], [-y, -y], color=c, lw=2, solid_capstyle="round", zorder=2)
        ax.plot(e, -y, "o", ms=7, color=c if fill else "white", mec="white" if fill else c, mew=1.2 if fill else 1.8, zorder=3)
        if values: ax.text(1.02, -y, f"{e:.2f} ({lo:.2f}\u2013{hi:.2f})", transform=ax.get_yaxis_transform(), va="center", fontsize=8)
        ys.append(-y); labs.append(lab)
    ax.axvline(1, color=MUTED, lw=0.9, zorder=1); ax.set_xscale("log"); ax.set_xlim(*lim); ax.set_xticks(ticks); ax.set_xticklabels(labels); ax.xaxis.minorticks_off()
    ax.set_yticks(ys); ax.set_yticklabels(labs); ax.set_ylim(-len(rows) + 0.4, 0.6); ax.tick_params(axis="y", length=0); ax.grid(axis="x", color=GRID, lw=0.6); ax.set_axisbelow(True)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.set_xlabel(xlab)


T, TL = [0.5, 0.7, 1, 1.4], ["half as many", "30% fewer", "no difference", "40% more"]
P = "Fish-eaters"
f, ax = plt.subplots(figsize=(6.4, 4.6))
rows = []
for g in (P, "Large waders", "Ducks", "Herbivores", "Shorebirds"):
    rows += [g, ("within 25 points", get("all_within_25", g), BLUE, True), ("within 10 points", get("all_within_10", g), BLUE, False)]
forest(ax, rows, (0.3, 1.6), [0.4, 0.6, 0.8, 1, 1.4], ["0.4", "0.6", "0.8", "1", "1.4"], "Count index after a dry year, relative to the same wetlands after a wetter year (log scale)")
f.savefig(OUT / "fig1_groups.png", dpi=300, bbox_inches="tight"); f.savefig(OUT / "fig1_groups.pdf", bbox_inches="tight"); plt.close(f)

f, axs = plt.subplots(2, 1, figsize=(6.4, 8.2), gridspec_kw={"height_ratios": [6, 12], "hspace": 0.42})
LIM, T, TL, LAB = (0.36, 1.95), [0.4, 0.6, 0.8, 1, 1.4, 1.8], ["0.4", "0.6", "0.8", "1", "1.4", "1.8"], "Fish-eater count index after a dry year, relative to a wetter year (log scale)"
n = lambda c: int(E[(E["item"] == f"all_within_{c}") & (E.group == P)].wetlands.iloc[0])
forest(axs[0], [((f"Within {c} points" if c < 100 else "No matching on water") + f" ({n(c)} wetlands)", get(f"all_within_{c}", P), BLUE, True) for c in (100, 25, 20, 15, 10, 5)], LIM, T, TL, LAB)
axs[0].text(0, 1.04, "a  Closer matching on current water", transform=axs[0].transAxes, fontweight="bold")
forest(axs[1], [("Main, within 25 points", get("all_within_25", P), BLUE, True)] + [(a, get("check: " + b, P), GREY, True) for a, b in
       (("Without pelicans", "without pelicans"), ("Pelicans only", "pelicans only"), ("Without 2012", "without 2012"), ("Without 2016", "without 2016"), ("Completely dry a year before", "completely dry before"), ("Wetlands with a steady recorded area", "recorded area present and steady"))]
       + [("New wetlands only", get("new_within_25", P), GREY, True), ("Without 2012, within 10 points", get("check: without 2012, within 10", P), GREY, True), ("Without 2016, within 10 points", get("check: without 2016, within 10", P), GREY, True),
          ("Without pelicans, within 10 points", get("check: without pelicans, within 10", P), GREY, True), ("Placebo: dry the year after", get("placebo: dry the year after", P), GREY, False)], LIM, T, TL, LAB)
axs[1].text(0, 1.03, "b  Other checks", transform=axs[1].transAxes, fontweight="bold")
f.savefig(OUT / "fig2_checks.png", dpi=300, bbox_inches="tight"); f.savefig(OUT / "fig2_checks.pdf", bbox_inches="tight"); plt.close(f)

f, ax = plt.subplots(figsize=(6.4, 3.5))
forest(ax, [("1  First models", get("step1_first_models", P), GREY, False), ("2  Wet lakes only", get("step2_wet_lakes_only", P), GREY, False), ("3  Observers' water history", get("step3_observer_history", P), GREY, False),
            ("5  Within lakes (first draft)", get("step5_within_lake_1988_2019", P), GREY, False), ("6  Clean re-test", get("clean_ratio", P), BLUE, True), ("7  Sixty other wetlands (second draft)", get("stage061_fresh_ratio", P), GREY, False),
            ("8  All wetlands (second draft)", get("stage061_all_ratio", P), GREY, False), ("9  Corrected, within 25 points", get("all_within_25", P), BLUE, True), ("10  Corrected, within 10 points", get("all_within_10", P), BLUE, True)],
       (0.09, 2.2), [0.1, 0.2, 0.5, 1, 2], ["0.1", "0.2", "0.5", "1", "2"], "Fish-eater ratio, refilled against comparison (log scale)")
f.savefig(OUT / "fig3_sequence.png", dpi=300, bbox_inches="tight"); f.savefig(OUT / "fig3_sequence.pdf", bbox_inches="tight"); plt.close(f)

f, ax = plt.subplots(figsize=(6.4, 2.6))
forest(ax, [("Similar water now", get("all_within_25", P), BLUE, True), ("Very similar water now", get("all_within_10", P), BLUE, True), ("Very similar water, without 2012", get("check: without 2012, within 10", P), GREY, True), ("Very similar water, without 2016", get("check: without 2016, within 10", P), GREY, True)],
       LIM, T, ["60% lower", "40%", "20%", "same", "40% higher", "80%"], "Fish-eater count index after a dry year, compared with the same wetlands after a wetter year", values=False)
f.savefig(OUT / "fig_brief.png", dpi=300, bbox_inches="tight"); plt.close(f)
print("ok")
