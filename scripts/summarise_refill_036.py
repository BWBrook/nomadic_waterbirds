"""Summarise the matched-water refill check and its held-out test (stages 035-036).

Writes docs/refill_check_035.md from artifacts/refill_035/.
"""
import glob
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
D = ROOT / "artifacts/refill_035"
NAMES = {"Du": "Ducks", "He": "Herbivores", "La": "Large waders", "Pi": "Piscivores", "Sh": "Shorebirds"}
c = pd.concat(map(pd.read_csv, glob.glob(str(D / "*_matched.csv")) + glob.glob(str(D / "*_slopes.csv")) + glob.glob(str(D / "*_wet.csv"))))
L = ["# Refill Effect At Matched Current Water (Stages 035-036)", "",
     "The Stage 033 history models compared refilled lakes with every other lake-year, including dry lakes, and "
     "entered current water linearly. That is not the contrast Design 031 specifies. Here only lakes that are wet "
     "now enter and current water is a spline. `matched` compares refilled with sustained lakes (H1); `slopes` "
     "also lets the effect differ by species and lake; `wet` compares refilled with all other wet lake-years. "
     "This check was added after seeing the Stage 034 results.", "",
     "| Guild | Variant | Lake-years | Refill years | Lakes with both states | Count ratio (95% CI) |",
     "| --- | --- | ---: | ---: | ---: | --- |"]
for r in c.sort_values(["variant", "guild"]).itertuples():
    L.append(f"| {NAMES[r.guild]} | {r.variant} | {r.lake_years:,} | {r.refill_years} | {r.lakes_with_both} | "
             f"{r.ratio:.2f} ({r.lo:.2f}-{r.hi:.2f}) |")
L += ["", "## Held-out gain from adding refill to current water", "",
      "Mean log-score gain per held-out row; 95% interval from a bootstrap over lakes. Fold types as in Stage 034.", "",
      "| Guild | Forward | Band | Episode | Region | Same sign across folds | Folds | Folds with a fit warning |",
      "| --- | --- | --- | --- | --- | ---: | ---: | ---: |"]
rng = np.random.default_rng(36)
for suf, g in [(s, g) for s in ("", "_notrend") for g in NAMES]:
    if suf and g == "Du":
        L += ["", "### Without the linear population trends", "",
              "Species-by-region linear trends removed, year random effects kept. Run after the table above showed "
              "extreme scores in the wet years following drought.", "",
              "| Guild | Forward | Band | Episode | Region | Same sign across folds | Folds | Folds with a fit warning |",
              "| --- | --- | --- | --- | --- | ---: | ---: | ---: |"]
    h = pd.read_csv(D / f"{g}_heldout{suf}.csv.gz")
    h["gain"] = h.ld_refill - h.ld_water
    cells = []
    for t in ["forward", "band", "episode", "region"]:
        x = h[h.fold_type == t].groupby("uid").gain.agg(["sum", "size"]).values
        i = rng.integers(0, len(x), (2000, len(x)))
        b = x[i, 0].sum(1) / x[i, 1].sum(1)
        lo, hi = np.percentile(b, [2.5, 97.5])
        cells.append(f"{x[:, 0].sum() / x[:, 1].sum():+.4f} ({lo:+.4f}, {hi:+.4f})")
    f = h.drop_duplicates("fold")
    L.append(f"| {NAMES[g]} | " + " | ".join(cells) + f" | {max((f.est > 0).mean(), (f.est < 0).mean()):.2f} | {len(f)} | "
             f"{int((~(f.good_water & f.good_refill)).sum())} |")
L += ["", "## Reading", "",
      "- Ducks: the large Stage 033 refill effect disappears at matched water. H1 is not supported for ducks, "
      "though the interval does not rule out a moderate effect either way.",
      "- Piscivores: far fewer birds on refilled lakes, with the same sign in every fold. H1 allowed for fewer or "
      "no difference.",
      "- Large waders: H1 predicted more birds. The estimates point to fewer, and depend on the variant.",
      "- Predictive gain: with trends removed, refill improves piscivore prediction in the forward and band folds "
      "(intervals above zero), is borderline in the region folds and unclear in the episode folds. No other guild "
      "gains consistently.",
      "- Limits: removing the trends was decided after seeing the first scores, and it only partly fixed the "
      "instability. A few hundred rows per guild at most still have extreme scores. A predictive gain is also not "
      "proof of memory, because refill can stand in for mismeasured current water.",
      "- Satellite error alone produces a sizeable piscivore deficit in simulations, so the ratios above overstate "
      "the effect. See null_refill_037.md, and aerial_history_040.md for a version without satellite history."]
(ROOT / "docs/refill_check_035.md").write_text("\n".join(L) + "\n")
print("\n".join(L))
