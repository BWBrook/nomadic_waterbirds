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
INK, MUTED, GRID, BLUE, GREY = "#1f1f1f", "#5c5c5c", "#e4e4e4", "#257de0", "#8a8a8a"
plt.rcParams.update({"font.family": "sans-serif", "font.sans-serif": ["Helvetica", "Arial", "DejaVu Sans"], "font.size": 9, "axes.edgecolor": MUTED,
                     "text.color": INK, "axes.labelcolor": INK, "xtick.color": MUTED, "ytick.color": INK, "axes.linewidth": 0.6})


def forest(ax, rows, xlab, lim, ticks):
    """rows: (label, estimate, lower, upper, colour) from top to bottom; None leaves a gap."""
    ys, labs = [], []
    for y, r in enumerate(rows):
        if r is None:
            continue
        lab, e, lo, hi, c = r
        ax.plot([max(lo, lim[0]), min(hi, lim[1])], [-y, -y], color=c, lw=2, solid_capstyle="round", zorder=2)
        ax.plot(e, -y, "o", ms=7, color=c, mec="white", mew=1.2, zorder=3)
        ax.text(1.02, -y, f"{e:.2f} ({lo:.2f}\u2013{hi:.2f})", transform=ax.get_yaxis_transform(), va="center", fontsize=8, color=INK)
        ys.append(-y); labs.append(lab)
    ax.axvline(1, color=MUTED, lw=0.9, zorder=1)
    ax.set_xscale("log"); ax.set_xlim(*lim); ax.set_xticks(ticks); ax.set_xticklabels([f"{t:g}" for t in ticks]); ax.xaxis.minorticks_off()
    ax.set_yticks(ys); ax.set_yticklabels(labs); ax.set_ylim(-len(rows) + 0.4, 0.6); ax.tick_params(axis="y", length=0); ax.grid(axis="x", color=GRID, lw=0.6); ax.set_axisbelow(True)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.set_xlabel(xlab)


def get(item, group):
    r = E[(E["item"] == item) & (E.group == group)].iloc[0]
    return r.estimate, r.lower, r.upper


XL = "Birds counted on refilled lakes relative to long-wet lakes (log scale)"
f, ax = plt.subplots(1, 1, figsize=(6.6, 5.2))
rows = [("Fish-eaters" if g == "Piscivores" else g, *get("within_lake", g), BLUE if g == "Piscivores" else GREY) for g in ("Piscivores", "Large waders", "Herbivores", "Ducks", "Shorebirds")] + [None]
rows += [("  " + s, *get("species_within", s), BLUE) for s in E[E["item"] == "species_within"].sort_values("estimate").group]
forest(ax, rows, XL, (0.02, 4), [0.03, 0.1, 0.3, 1, 3])
ax.text(0, 1.015, "Bird groups", transform=ax.transAxes, fontsize=9, fontweight="bold"); ax.text(0.02, -4.95, "Fish-eating species", transform=ax.get_yaxis_transform(), fontsize=9, fontweight="bold", va="center")
f.savefig(OUT / "fig1_groups_species.png", dpi=300, bbox_inches="tight"); f.savefig(OUT / "fig1_groups_species.pdf", bbox_inches="tight"); plt.close(f)

f, axs = plt.subplots(2, 1, figsize=(6.6, 5.4), gridspec_kw={"height_ratios": [4, 6], "hspace": 0.62})
forest(axs[0], [(k, *get(f"years_since_dry_{i}", "Piscivores"), BLUE) for i, k in (("1", "1 year"), ("2", "2 years"), ("3", "3 years"), ("4-5", "4\u20135 years"))],
       "Fish-eating birds relative to lakes wet for five or more years (log scale)", (0.1, 4), [0.1, 0.3, 1, 3])
axs[0].text(0, 1.06, "a  Time since the lake was last recorded dry", transform=axs[0].transAxes, fontsize=9, fontweight="bold")
N = [("0", "no error"), ("0.07", "7 points"), ("0.15", "15 points"), ("0.30", "30 points"), ("0.15d", "15 points and dry misread as wet")]
r2 = [("Observed", *get("within_lake", "Piscivores"), BLUE)] + [(f"Simulated, {n}", *get(f"observer_error_null_{k}", "Piscivores"), GREY) for k, n in N]
forest(axs[1], r2, "Fish-eating birds on refilled lakes relative to long-wet lakes (log scale)", (0.1, 4), [0.1, 0.3, 1, 3])
axs[1].text(0, 1.05, "b  Could errors in recorded water level create the drop?", transform=axs[1].transAxes, fontsize=9, fontweight="bold")
f.savefig(OUT / "fig2_recovery_error.png", dpi=300, bbox_inches="tight"); f.savefig(OUT / "fig2_recovery_error.pdf", bbox_inches="tight"); plt.close(f)
print("ok")
