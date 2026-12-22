"""Matched pairs within lakes, 2009-2019 only (stage 058), following Codex's review point R04.

One pair per refilled lake-year: the long-wet year of the same lake within 10
points of percent full, nearest in time (ties: nearest percent full, then
earlier). Counts are not consulted when pairing. Reports the ratio of summed
counts, its range when any one lake is left out, a 95% bootstrap over lakes, and
the split of lakes. The placebo pairs long-wet years with other long-wet years
in the same way. Writes docs/matched_pairs_058.md.
"""
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
N = {"Pi": "Piscivores", "La": "Large waders", "Du": "Ducks", "He": "Herbivores", "Sh": "Shorebirds"}
d = pd.read_parquet(ROOT / "artifacts/aerial_032/analysis.parquet", columns=["uid", "year", "guild", "count", "percent_full"]).dropna(subset=["percent_full"])
v = d.groupby(["uid", "year", "guild"])["count"].sum().unstack().reset_index().merge(d.drop_duplicates(["uid", "year"])[["uid", "year", "percent_full"]], on=["uid", "year"])
v = v.merge(v[["uid", "year", "percent_full"]].assign(year=lambda x: x.year + 1).rename(columns={"percent_full": "prev"}), on=["uid", "year"])
v = v[(v.year >= 2009) & (v.percent_full >= 10)]
R, S = v[v.prev <= 5], v[v.prev >= 50]


def pair(a, b):
    m = a.merge(b, on="uid", suffixes=("_r", "_s"))
    m = m[m.year_r != m.year_s].assign(dp=lambda x: (x.percent_full_r - x.percent_full_s).abs(), dy=lambda x: (x.year_r - x.year_s).abs())
    return m[m.dp <= 10].sort_values(["uid", "year_r", "dy", "dp", "year_s"]).drop_duplicates(["uid", "year_r"])


def summary(m, g, rng):
    k = m.groupby("uid")[[f"{g}_r", f"{g}_s"]].sum()
    r, s = k.iloc[:, 0].values.astype(float), k.iloc[:, 1].values.astype(float)
    loo = (r.sum() - r) / np.maximum(s.sum() - s, 1)
    i = rng.integers(0, len(k), (4000, len(k)))
    b = r[i].sum(1) / np.maximum(s[i].sum(1), 1)
    lg = np.log1p(m[f"{g}_r"]) - np.log1p(m[f"{g}_s"])
    lk = lg.groupby(m.uid).mean().values
    bl = lk[rng.integers(0, len(lk), (4000, len(lk)))].mean(1)
    return dict(lakes=len(k), pairs=len(m), ratio=r.sum() / s.sum(), ci=np.percentile(b, [2.5, 97.5]), loo=(loo.min(), loo.max()), lower=int((r < s).sum()), higher=int((r > s).sum()),
                gm=np.exp(lk.mean()), gmci=np.exp(np.percentile(bl, [2.5, 97.5])), seen=((m[f"{g}_r"] > 0).mean(), (m[f"{g}_s"] > 0).mean()))


rng = np.random.default_rng(58)
P, Q = pair(R, S), pair(S, S)
print("pairs", len(P), "lakes", P.uid.nunique(), "median year gap", P.dy.median(), "| placebo pairs", len(Q), "lakes", Q.uid.nunique())
L = ["# Matched Pairs Within Lakes, 2009-2019 (Stage 058)", "", f"{len(P)} refilled lake-years on {P.uid.nunique()} lakes, each paired with the nearest-in-time long-wet year of the same lake "
     f"within 10 points of percent full (median gap {P.dy.median():.0f} years). Pairing ignored bird counts. The per-lake ratio is the geometric mean of (count + 1) ratios, so no single large "
     "flock dominates it.", "", "| Group | Seen: refilled / long-wet | Ratio of summed counts (95% CI) | Range leaving out one lake | Per-lake ratio (95% CI) | Placebo per-lake ratio (95% CI) | Lakes lower / higher |",
     "| --- | ---: | --- | --- | --- | --- | ---: |"]
for g, n in N.items():
    a, q = summary(P, g, rng), summary(Q, g, rng)
    L.append(f"| {n} | {100 * a['seen'][0]:.0f}% / {100 * a['seen'][1]:.0f}% | {a['ratio']:.2f} ({a['ci'][0]:.2f}-{a['ci'][1]:.2f}) | {a['loo'][0]:.2f}-{a['loo'][1]:.2f} | "
             f"{a['gm']:.2f} ({a['gmci'][0]:.2f}-{a['gmci'][1]:.2f}) | {q['gm']:.2f} ({q['gmci'][0]:.2f}-{q['gmci'][1]:.2f}) | {a['lower']} / {a['higher']} |")
(ROOT / "docs/matched_pairs_058.md").write_text("\n".join(L) + "\n")
print("\n".join(L[4:]))
