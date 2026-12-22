"""Dependence checks on the stage 061 result (added afterwards; same samples and estimator).

  band-year   an effect for every survey band in every year, so refilled wetlands are
              compared with others in the same band and year
  boot        bootstrap that resamples band-years as whole clusters
Writes docs/fresh_result_061.md with the pre-specified results and these checks.
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import fresh_061 as f61  # noqa: E402

N = {"Pi": "Fish-eaters", "La": "Large waders", "Du": "Ducks", "He": "Herbivores", "Sh": "Shorebirds"}


def wls(y, t, X, w):
    A = np.c_[t, X] * np.sqrt(w)[:, None]
    return np.linalg.lstsq(A, y * np.sqrt(w), rcond=None)[0][0]


rows = []
for which in ("fresh", "all"):
    d = f61.data(which)
    t = d.refill.values.astype(float)
    X = f61.controls(d)
    by = d.band.astype(str) + "_" + d.year.astype(str)
    Xb = np.hstack([pd.get_dummies(d.uid, dtype=float).values, pd.get_dummies(by, dtype=float).values, X[:, -2:]])
    Mb = f61.fast(Xb)
    k, inv = np.unique(by, return_inverse=True)
    rng = np.random.default_rng(62)
    sh = [f61.c60.shuffle(d, rng) for _ in range(3000)]
    for g in N:
        y = np.log1p(d[g].values)
        b = f61.effect(Mb, y, t)
        p = np.array([f61.effect(Mb, y, s) for s in sh])
        bs = [wls(y, t, X, rng.exponential(1, len(k))[inv]) for _ in range(1000)]
        rows.append((which, g, np.exp(b), (1 + (np.abs(p - p.mean()) >= abs(b - p.mean())).sum()) / 3001, *np.exp(np.percentile(bs, [2.5, 97.5]))))
c = pd.DataFrame(rows, columns=["sample", "guild", "band_year_ratio", "band_year_p", "boot_lo", "boot_hi"])
r = pd.concat(pd.read_csv(ROOT / f"artifacts/fresh_061_{w}.csv") for w in ("fresh", "all")).merge(c, on=["sample", "guild"], how="left")
f = lambda a, b, e: f"{a:.2f} ({b:.2f}-{e:.2f})"
L = ["# Refill Effect On Fresh Wetlands And On All Wetlands (Stages 061-062)", "", "Plan: [plan_fresh_061.md](plan_fresh_061.md) (commit b30d78c), pushed before these results. Ratios are for a typical "
     "wetland, from log(1 + count).", "", "| Sample | Group | Ratio (95% interval) | p | Holm p | Seen: refilled / comparison | Within band and year: ratio, p | Interval, band-years resampled |",
     "| --- | --- | --- | ---: | ---: | ---: | --- | --- |"]
for x in r[r.guild != "Pi_vs_others"].itertuples():
    L.append(f"| {'Fresh (60)' if x.sample == 'fresh' else 'All (135)'} | {N[x.guild]} | {f(x.ratio, x.lo, x.hi)} | {x.p:.3f} | {x.p_holm:.3f} | {100 * x.seen_refilled:.0f}% / {100 * x.seen_comparison:.0f}% | "
             f"{x.band_year_ratio:.2f}, {x.band_year_p:.3f} | {x.boot_lo:.2f}-{x.boot_hi:.2f} |")
v = r[r.guild == "Pi_vs_others"].set_index("sample")
L += ["", f"Fish-eaters against the average of the other four groups: {v.ratio['fresh']:.2f} (p = {v.p['fresh']:.2f}) fresh, {v.ratio['all']:.2f} (p = {v.p['all']:.2f}) all."]
L += ["", "## Verdict under the plan", "",
      "- **Rule 1: confirmed.** Fish-eaters were fewer on fresh wetlands that had been dry the previous October.",
      "- **Rule 2:** the change is claimed for fish-eaters and large waders. It is not claimed for ducks, herbivores or shorebirds, though all lean lower.",
      "- The drop is **not specific to fish-eaters**.", "", "## Reading", "",
      "- Best estimate for fish-eaters, all wetlands: about 36% fewer at a typical wetland (16-51%). This replaces every earlier figure, including 78%.",
      "- The smaller clean test (stage 060) gave 0.74 (0.45-1.23) and did not support a drop on its own. Its interval includes the present estimate.",
      "- The last two columns were added after the result was seen. They address refilling that affects whole regions in one year.",
      "- The fresh wetlands come from the same survey and observers, so errors shared across the survey remain possible. The volunteer surveys did not confirm the effect.",
      "- Nothing here shows why, how long it lasts, or anything about fish."]
(ROOT / "docs/fresh_result_061.md").write_text("\n".join(L) + "\n")
print("\n".join(L[4:]))
