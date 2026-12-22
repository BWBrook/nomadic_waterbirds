"""Model-free check of the headline (stage 055).

Each refilled lake-year is paired with long-wet years of the same lake whose
percent full is within 10 points. Reports, by feeding group, the share of visits
with any bird of the group, the mean of log(1 + total count), and a ratio from a
bootstrap over lakes. Writes docs/paired_check_055.md.
"""
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
d = pd.read_parquet(ROOT / "artifacts/aerial_032/analysis.parquet", columns=["uid", "year", "guild", "count", "percent_full"]).dropna(subset=["percent_full"])
N = {"Pi": "Piscivores", "La": "Large waders", "He": "Herbivores", "Du": "Ducks", "Sh": "Shorebirds"}
v = d.groupby(["uid", "year", "guild"]).agg(n=("count", "sum"), pf=("percent_full", "first")).reset_index()
v["pf"] /= 100
p = v[["uid", "year", "pf"]].drop_duplicates().assign(year=lambda x: x.year + 1).rename(columns={"pf": "prev"})
v = v.merge(p, on=["uid", "year"])
v = v[v.pf >= 0.1]
rng = np.random.default_rng(55)
L = ["# Paired Check Without A Model (Stage 055)", "", "Refilled lake-years paired with long-wet years of the same lake at a water level within 10 points. Pairs weight each refilled "
     "year equally. Ratios are of mean total counts, with a 95% interval from a bootstrap over lakes.", "",
     "| Group | Lakes | Refilled years | Any seen: refilled / long-wet | Ratio of mean counts (95% CI) | Lakes lower / higher after refilling | Share lower: refilled / placebo (95% range) |", "| --- | ---: | ---: | ---: | --- | ---: | ---: |"]
for g, name in N.items():
    x = v[v.guild == g]
    a, b = x[x.prev <= 0.05], x[x.prev >= 0.5]
    m = a.merge(b, on="uid", suffixes=("_r", "_s"))
    m = m[(m.pf_r - m.pf_s).abs() <= 0.10]
    q = m.groupby(["uid", "year_r"]).agg(r=("n_r", "first"), s=("n_s", "mean"), ss=("n_s", lambda z: (z > 0).mean())).reset_index()
    k = q.groupby("uid").agg(r=("r", "sum"), s=("s", "sum"), sr=("r", lambda z: (z > 0).sum()), ss=("ss", "sum"), n=("r", "size"))
    i = rng.integers(0, len(k), (4000, len(k)))
    bs = k.r.values[i].sum(1) / np.maximum(k.s.values[i].sum(1), 1e-9)
    lo, hi = np.percentile(bs, [2.5, 97.5])
    # placebo: treat one random long-wet year per lake as if it were refilled, matched the same way
    c = b.merge(b, on="uid", suffixes=("_r", "_s"))
    c = c[(c.year_r != c.year_s) & ((c.pf_r - c.pf_s).abs() <= 0.10) & c.uid.isin(k.index)]
    c = c.groupby(["uid", "year_r"]).agg(r=("n_r", "first"), s=("n_s", "mean")).reset_index()
    pl = []
    for _ in range(500):
        z = c.iloc[rng.permutation(len(c))].drop_duplicates("uid")
        z = z[z.r != z.s]
        pl.append((z.r < z.s).mean())
    low = (k.r < k.s).sum() / max(1, (k.r != k.s).sum())
    L.append(f"| {name} | {len(k)} | {k.n.sum()} | {100 * k.sr.sum() / k.n.sum():.0f}% / {100 * k.ss.sum() / k.n.sum():.0f}% | {k.r.sum() / k.s.sum():.2f} ({lo:.2f}-{hi:.2f}) | {(k.r < k.s).sum()} / {(k.r > k.s).sum()} | {100 * low:.0f}% / {100 * np.mean(pl):.0f}% ({100 * np.percentile(pl, 2.5):.0f}-{100 * np.percentile(pl, 97.5):.0f}%) |")
L += ["", "A single skewed count tends to fall below the mean of several, so more than half of lakes would be lower by chance. The placebo treats a "
      "random long-wet year as if it were refilled. Only the excess over the placebo is informative. Year-to-year and regional changes are not "
      "controlled here."]
(ROOT / "docs/paired_check_055.md").write_text("\n".join(L) + "\n")
print("\n".join(L))
