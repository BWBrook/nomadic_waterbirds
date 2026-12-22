"""Placebo in time for the stage 061 result (stage 066).

  last year  the paper's comparison: dry (<= 5% full) against at least half full the October BEFORE
  next year  the same, using the October AFTER the count. Last year's dryness cannot act here,
             so a similar deficit would mean the result reflects drying-prone phases in general
  both       both terms in one model, visits with both neighbours recorded
Same wetlands rules, estimator and shuffle test as scripts/fresh_061.py, 2008-2019.
Added after the main result was known. Writes docs/placebo_066.md.
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import fresh_061 as f61  # noqa: E402

N = {"Pi": "Fish-eaters", "La": "Large waders", "Du": "Ducks", "He": "Herbivores", "Sh": "Shorebirds"}


def visits() -> pd.DataFrame:
    a = pd.read_csv(ROOT / "data/figshare/aws_1983_2019_1a.csv", low_memory=False)
    a = a[(a.Program == "EAWS") & (a.Year >= 2008)].rename(columns={"Wetland ID": "uid", "Year": "year"})
    p = a.groupby("uid").agg(name=("Name", "first"), la=("Latitude", np.ptp), lo=("Longitude", np.ptp))
    a = a[a.uid.isin(p[(p.la <= .02) & (p.lo <= .02) & ~p.name.fillna("").str.contains(f61.LINEAR, case=False)].index)]
    v = a.groupby(["uid", "year"]).agg(percent_full=("Percent_full", "first"), band=("Band", "first")).reset_index()
    v = v[v.percent_full.between(0, 100)]
    for k, s in (("prev", 1), ("next", -1)):
        v = v.merge(v[["uid", "year", "percent_full"]].assign(year=lambda x: x.year + s).rename(columns={"percent_full": k}), on=["uid", "year"], how="left")
    tax = pd.read_csv(ROOT / "docs/taxonomy_concordance_031.csv").set_index("aerial_common_name").aerial_guild
    b = a.assign(g=a.Common_name.map(tax)).dropna(subset=["g"]).groupby(["uid", "year", "g"]).Sum_of_count.sum().unstack().reindex(columns=list(N)).reset_index()
    v = v.merge(b, on=["uid", "year"], how="left")
    v[list(N)] = v[list(N)].fillna(0)
    return v[v.percent_full >= 10]


def sample(v, col):
    d = v[(v[col] <= 5) | (v[col] >= 50)].copy()
    d["refill"] = (d[col] <= 5).astype(int)
    r = d[d.refill == 1].groupby("uid").percent_full.apply(np.array)
    d = d[d.uid.isin(r.index)]
    d = d[(d.refill == 1) | np.array([min(abs(r[a] - p)) <= 25 for a, p in zip(d.uid, d.percent_full)])]
    return d[d.groupby("uid").refill.transform("nunique") == 2].sort_values(["uid", "year"]).reset_index(drop=True)


def run(d, g, n=5000):
    y, t, M = np.log1p(d[g].values), d.refill.values.astype(float), f61.fast(f61.controls(d))
    rng = np.random.default_rng(66)
    sh = [f61.c60.shuffle(d, rng) for _ in range(n)]
    b = f61.effect(M, y, t)
    p = np.array([f61.effect(M, y, s) for s in sh]); q = np.array([f61.effect(M, y - b * t, s) for s in sh])
    return np.exp([b, b - np.percentile(q, 97.5), b - np.percentile(q, 2.5)]), (1 + (abs(p - p.mean()) >= abs(b - p.mean())).sum()) / (n + 1)


v = visits()
L = ["# Placebo In Time (Stage 066)", "", "Ratios at a typical wetland, dry against at least half full. If last year's dryness matters in itself, the `next year` column should sit near 1. "
     "Added after the main result was known.", "", "| Group | Dry last year | Dry next year (placebo) |", "| --- | --- | --- |"]
S = {k: sample(v, k) for k in ("prev", "next")}
for g in N:
    c = []
    for k in ("prev", "next"):
        r, p = run(S[k], g)
        c.append(f"{r[0]:.2f} ({r[1]:.2f}-{r[2]:.2f}), p = {p:.3f}")
    L.append(f"| {N[g]} | {c[0]} | {c[1]} |")
L += ["", *[f"- `{k}`: {d.uid.nunique()} wetlands, {int(d.refill.sum())} dry and {int((d.refill == 0).sum())} comparison visits." for k, d in S.items()]]
d = v[v.prev.notna() & v.next.notna()].sort_values(["uid", "year"]).reset_index(drop=True)
d = d[d.groupby("uid").year.transform("size") >= 2]
X = np.c_[(d.prev <= 5).astype(float), (d.next <= 5).astype(float), ((d.prev > 5) & (d.prev < 50)).astype(float), ((d.next > 5) & (d.next < 50)).astype(float)]
M = f61.fast(f61.controls(d)); Z = np.column_stack([M(X[:, i]) for i in range(4)])
u = d.uid.unique(); rng = np.random.default_rng(67)
L += ["", f"Both terms together ({len(d)} visits, {len(u)} wetlands, {int(X[:, 0].sum())} dry before, {int(X[:, 1].sum())} dry after), 95% intervals from resampling wetlands:", ""]
C = f61.controls(d)
for g in N:
    y = np.log1p(d[g].values)
    b = np.linalg.lstsq(Z, y, rcond=None)[0]
    idx = d.uid.map({x: i for i, x in enumerate(u)}).values
    B = []
    for _ in range(400):
        w = np.sqrt(rng.exponential(1, len(u))[idx])[:, None]
        B.append(np.linalg.lstsq(np.c_[X, C] * w, y * w[:, 0], rcond=None)[0][:2])
    lo, hi = np.exp(np.percentile(B, [2.5, 97.5], axis=0))
    df = np.exp(np.percentile(np.array(B)[:, 0] - np.array(B)[:, 1], [2.5, 97.5]))
    L.append(f"- {N[g]}: dry before {np.exp(b[0]):.2f} ({lo[0]:.2f}-{hi[0]:.2f}); dry after {np.exp(b[1]):.2f} ({lo[1]:.2f}-{hi[1]:.2f}); before relative to after {np.exp(b[0] - b[1]):.2f} ({df[0]:.2f}-{df[1]:.2f})")
(ROOT / "docs/placebo_066.md").write_text("\n".join(L) + "\n")
print("\n".join(L[4:]))
