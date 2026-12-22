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


def forest(ax, rows, lim, ticks, labels, xlab):
    """rows from top: (label, (estimate, lower, upper), colour, filled) or a heading string."""
    ys, labs = [], []
    for y, r in enumerate(rows):
        if isinstance(r, str):
            ax.text(-0.01, -y, r, transform=ax.get_yaxis_transform(), ha="right", va="center", fontweight="bold"); continue
        lab, (e, lo, hi), c, fill = r
        ax.plot([max(lo, lim[0]), min(hi, lim[1])], [-y, -y], color=c, lw=2, solid_capstyle="round", zorder=2)
        ax.plot(e, -y, "o", ms=7, color=c if fill else "white", mec="white" if fill else c, mew=1.2 if fill else 1.8, zorder=3)
        ax.text(1.02, -y, f"{e:.2f} ({lo:.2f}\u2013{hi:.2f})", transform=ax.get_yaxis_transform(), va="center", fontsize=8)
        ys.append(-y); labs.append(lab)
    ax.axvline(1, color=MUTED, lw=0.9, zorder=1); ax.set_xscale("log"); ax.set_xlim(*lim); ax.set_xticks(ticks); ax.set_xticklabels(labels); ax.xaxis.minorticks_off()
    ax.set_yticks(ys); ax.set_yticklabels(labs); ax.set_ylim(-len(rows) + 0.4, 0.6); ax.tick_params(axis="y", length=0); ax.grid(axis="x", color=GRID, lw=0.6); ax.set_axisbelow(True)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.set_xlabel(xlab)


T, TL = [0.5, 0.7, 1, 1.4], ["half as many", "30% fewer", "no difference", "40% more"]
f, ax = plt.subplots(figsize=(6.4, 4.6))
rows = []
for g in ("Fish-eaters", "Large waders", "Ducks", "Herbivores", "Shorebirds"):
    c = BLUE if g in ("Fish-eaters", "Large waders") else GREY
    rows += [g, ("all 135 wetlands", get("all_ratio", g), c, True), ("60 new wetlands", get("fresh_ratio", g), c, False)]
forest(ax, rows, (0.36, 1.75), T, TL, "Birds at a wetland that was dry a year earlier, compared with the same wetland when it was not")
f.savefig(OUT / "fig1_groups.png", dpi=300, bbox_inches="tight"); f.savefig(OUT / "fig1_groups.pdf", bbox_inches="tight"); plt.close(f)

f, axs = plt.subplots(2, 1, figsize=(6.4, 7.2), gridspec_kw={"height_ratios": [6, 9], "hspace": 0.42})
P = "Fish-eaters"
forest(axs[0], [("First models (withdrawn)", get("step1_first_models", P), GREY, False), ("Wet lakes only, satellite history (withdrawn)", get("step2_wet_lakes_only", P), GREY, False),
                ("Observers' history (withdrawn)", get("step3_observer_history", P), GREY, False), ("Within lakes, first draft (withdrawn)", get("step5_within_lake_1988_2019", P), GREY, False),
                ("Clean re-test, 49 lakes", get("clean_ratio", P), BLUE, True), ("New wetlands, 60", get("fresh_ratio", P), BLUE, True), ("All wetlands, 135", get("all_ratio", P), BLUE, True)],
       (0.09, 2.2), [0.1, 0.2, 0.5, 1, 2], ["0.1", "0.2", "0.5", "1", "2"], "Ratio of fish-eating birds, refilled against comparison (log scale)")
axs[0].text(0, 1.04, "a  How the estimate changed as problems were found", transform=axs[0].transAxes, fontweight="bold")
K = "all_check: log(1+count)"
chk = [("Main result", "Base"), ("Without pelicans", "Without pelicans"), ("Without gulls and terns", "Without gulls and terns"), ("Water matched within 10 points", "Water within 10 points"), ("At least half full now", "At least half full now"),
       ("Without 2016", "Without 2016"), ("Completely dry a year before", "Completely dry before (0%)"), ("Comparison at least 80% full before", "Comparison at least 80% full before"), ("Named wetlands only", "Named wetlands only")]
forest(axs[1], [(a, get(K, b), BLUE if b == "Base" else GREY, True) for a, b in chk], (0.36, 1.35), [0.4, 0.6, 0.8, 1, 1.2], ["0.4", "0.6", "0.8", "1", "1.2"], "Ratio of fish-eating birds, all wetlands (log scale)")
axs[1].text(0, 1.03, "b  How the main result responds to different choices", transform=axs[1].transAxes, fontweight="bold")
f.savefig(OUT / "fig2_sequence_checks.png", dpi=300, bbox_inches="tight"); f.savefig(OUT / "fig2_sequence_checks.pdf", bbox_inches="tight"); plt.close(f)
print("ok")
