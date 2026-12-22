"""Write docs/aerial_history_040.md: the refill effect using aerial observers' own water history."""
import glob
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
D = ROOT / "artifacts/aerial_history_040"
N = {"Du": "Ducks", "He": "Herbivores", "La": "Large waders", "Pi": "Piscivores", "Sh": "Shorebirds"}
c = pd.concat(map(pd.read_csv, [f for f in glob.glob(str(D / "*.csv"))]))
L = ["# Refill Effect Without Satellite History (Stages 040-041)", "",
     "History here is the aerial observers' percent full one October earlier: dry (at most 5% full) against at least "
     "half full. Only lakes at least 10% full now enter, and current percent full is a spline. `both` adds the "
     "satellite reading of current water. The bird counts are the same as in the satellite version, so this checks "
     "the water history, not the birds. Added after seeing that satellite error could create part of the effect.", "",
     "| Guild | Variant | Lake-years | Refill years | Lakes with both states | Count ratio (95% CI) |", "| --- | --- | ---: | ---: | ---: | --- |"]
for r in c[c.variant != "species"].sort_values(["variant", "guild"]).itertuples():
    L.append(f"| {N[r.guild]} | {r.variant} | {r.lake_years:,} | {r.refill_years} | {r.lakes_with_both} | {r.ratio:.2f} ({r.lo:.2f}-{r.hi:.2f}) |")
L += ["", "## Piscivores by species", "", "| Species | Count ratio (95% CI) |", "| --- | --- |"]
for r in c[c.variant == "species"].sort_values("ratio").itertuples():
    L.append(f"| {r.term} | " + ("not estimable" if not np.isfinite(r.hi) else f"{r.ratio:.2f} ({r.lo:.2f}-{r.hi:.2f})") + " |")
L += ["", "## Held-out gain from adding refill, piscivores", "", "Mean log-score gain per row; 95% interval from a bootstrap over lakes.", "",
      "| Trends | Forward | Band | Episode | Region | Median ratio across folds | Same sign | Folds |", "| --- | --- | --- | --- | --- | ---: | ---: | ---: |"]
rng = np.random.default_rng(41)
for suf, lab in (("", "linear trends"), ("_notrend", "no linear trends")):
    h = pd.read_csv(D / f"Pi_heldout{suf}.csv.gz"); h["gain"] = h.ld_refill - h.ld_water; cells = []
    for t in ["forward", "band", "episode", "region"]:
        x = h[h.fold_type == t].groupby("uid").gain.agg(["sum", "size"]).values
        i = rng.integers(0, len(x), (2000, len(x))); b = x[i, 0].sum(1) / x[i, 1].sum(1); lo, hi = np.percentile(b, [2.5, 97.5])
        cells.append(f"{x[:, 0].sum() / x[:, 1].sum():+.4f} ({lo:+.4f}, {hi:+.4f})")
    f = h.drop_duplicates("fold")
    L.append(f"| {lab} | " + " | ".join(cells) + f" | {np.exp(f.est.median()):.2f} | {max((f.est > 0).mean(), (f.est < 0).mean()):.2f} | {len(f)} |")
L += ["", "## Reading", "",
      "- The piscivore deficit does not depend on satellite history: about 70% fewer birds (interval 55-80%), with or "
      "without the satellite reading of current water.",
      "- Ducks, large waders and shorebirds show no clear effect. The herbivore effect disappears once the second reading "
      "of current water is added.",
      "- Silver gull drops here as well, so the split between fish-chasers and surface-feeders seen in the satellite "
      "version is not reliable.",
      "- Refill adds a small, clear gain in predicting lakes not used in fitting (band and region folds). It adds "
      "nothing for later years, and slightly worsens them without trends.",
      "- Observer error in percent full could still inflate the effect. The analysis is observational, and the cause "
      "(such as slow fish recovery) is untested."]
(ROOT / "docs/aerial_history_040.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
