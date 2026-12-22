"""Sensitivity checks on the stage 061 result, all reported (stage 063).

Same estimator and shuffle test as scripts/fresh_061.py. Added after the result
was known, so these describe how it behaves and do not re-test it.
Writes artifacts/robust_063.csv and docs/robust_063.md.
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import fresh_061 as f61  # noqa: E402

GULLS = ["Silver gull", "Gull-billed tern", "Whiskered tern"]
raw = pd.read_csv(ROOT / "data/figshare/aws_1983_2019_1a.csv", low_memory=False)
raw = raw[(raw.Program == "EAWS") & (raw.Year >= 2008)].rename(columns={"Wetland ID": "uid", "Year": "year"})
place = raw.groupby("uid").agg(name=("Name", "first"), lat=("Latitude", "median"), lon=("Longitude", "median"), area=("Wetland_Area", "median"))
tax = pd.read_csv(ROOT / "docs/taxonomy_concordance_031.csv").set_index("aerial_common_name").aerial_guild
sp = raw[raw.Common_name.isin(tax.index)].groupby(["uid", "year", "Common_name"]).Sum_of_count.sum().unstack(fill_value=0)
used = {int(x) for s in pd.read_csv(ROOT / "docs/frame_031_units.csv").aws_ids.astype(str) for x in s.split(";")}
U = place[place.index.isin(used)]


def km(a, b):
    return np.hypot((a.lat - b.lat) * 111.2, (a.lon - b.lon) * 111.2 * np.cos(np.radians(a.lat)))


def fit(d, y, n=3000, seed=63):
    d = d.copy()
    d["y"] = np.asarray(y, float)
    d = d[d.groupby("uid").refill.transform("nunique") == 2]
    M, t = f61.fast(f61.controls(d)), d.refill.values.astype(float)
    rng = np.random.default_rng(seed)
    sh = [f61.c60.shuffle(d, rng) for _ in range(n)]
    b = f61.effect(M, d.y.values, t)
    p = np.array([f61.effect(M, d.y.values, s) for s in sh])
    q = np.array([f61.effect(M, d.y.values - b * t, s) for s in sh])
    return b, b - np.percentile(q, 97.5), b - np.percentile(q, 2.5), (1 + (abs(p - p.mean()) >= abs(b - p.mean())).sum()) / (n + 1), d.uid.nunique(), int(t.sum())


R = []
for which in ("fresh", "all"):
    d = f61.data(which)
    S = sp.reindex(pd.MultiIndex.from_frame(d[["uid", "year"]]), fill_value=0).reset_index(drop=True)
    P = [s for s in S.columns if tax[s] == "Pi"]
    near = d.uid.map(lambda i: km(place.loc[i], U).min())
    r = d[d.refill == 1].groupby("uid").percent_full.apply(np.array)
    gap = np.array([min(abs(r[a] - p)) for a, p in zip(d.uid, d.percent_full)])
    V = {"Base": (d.index == d.index, d.Pi), "Without gulls and terns": (True, S[[s for s in P if s not in GULLS]].sum(axis=1)), "Gulls and terns only": (True, S[[s for s in P if s in GULLS]].sum(axis=1)),
         "Water within 10 points": ((d.refill == 1) | (gap <= 10), d.Pi), "At least half full now": (d.percent_full >= 50, d.Pi), "Without 2016": (d.year != 2016, d.Pi),
         "Named wetlands only": (d.uid.map(place.name).notna(), d.Pi), "Comparison at least 80% full before": ((d.refill == 1) | (d.prev >= 80), d.Pi), "Completely dry before (0%)": ((d.refill == 0) | (d.prev == 0), d.Pi)}
    V["Without pelicans"] = (True, S[[s for s in P if s != "Australian pelican"]].sum(axis=1))
    V["Without pelicans, gulls or terns"] = (True, S[[s for s in P if s != "Australian pelican" and s not in GULLS]].sum(axis=1))
    if which == "fresh":
        V["More than 2 km from any lake used before"] = (near > 2, d.Pi)
        n = pd.DataFrame({"uid": d.uid, "km": near}).drop_duplicates()
        print("distance to nearest used lake, km:", n.km.describe().round(1).to_dict(), "| within 1 km:", (n.km <= 1).sum(), "within 2 km:", (n.km <= 2).sum())
        print(place.loc[n[n.km <= 2].uid, ["name", "area"]].assign(km=n.set_index("uid").km.round(2)).to_string())
    for k, (m, y) in V.items():
        m = np.ones(len(d), bool) if m is True else np.asarray(m)
        R.append((which, "log(1+count)", k, *fit(d[m], np.log1p(np.asarray(y)[m]))))
    R.append((which, "seen or not (difference)", "Base", *fit(d, (d.Pi > 0).astype(float))))
    for s in P:
        if (S[s] > 0).sum() >= 10:
            R.append((which, "species", s, *fit(d, np.log1p(S[s].values), 1000)))
    for s in [s for s in S.columns if tax[s] == "La" and (S[s] > 0).sum() >= 10]:
        R.append((which, "large wader species", s, *fit(d, np.log1p(S[s].values), 1000)))
    R.append((which, "large waders", "Water within 10 points", *fit(d[(d.refill == 1) | (gap <= 10)], np.log1p(d.La[(d.refill == 1) | (gap <= 10)]))))
    R.append((which, "large waders", "Without 2016", *fit(d[d.year != 2016], np.log1p(d.La[d.year != 2016]))))
    for c, lab in (("band", "Leave one band out"), ("year", "Leave one year out")):
        z = [fit(d[d[c] != v], np.log1p(d.Pi[d[c] != v]), 50)[0] for v in d[c].unique()]
        R.append((which, "range", lab, np.nan, min(z), max(z), np.nan, d.uid.nunique(), int(d.refill.sum())))
o = pd.DataFrame(R, columns=["sample", "scale", "check", "est", "lo", "hi", "p", "wetlands", "refilled"])
ex = o.scale != "seen or not (difference)"
o.loc[ex, ["est", "lo", "hi"]] = np.exp(o.loc[ex, ["est", "lo", "hi"]])
o.to_csv(ROOT / "artifacts/robust_063.csv", index=False)
L = ["# Sensitivity Of The Fish-eater Result (Stage 063)", "", "Added after the stage 061 result was known. All checks are shown. Ratios are for log(1 + count) at a typical wetland; `seen or not` is a "
     "difference in the share of visits.", "", "| Sample | Scale | Check | Estimate (95% interval) | p | Wetlands | Refilled visits |", "| --- | --- | --- | --- | ---: | ---: | ---: |"]
for x in o.itertuples():
    e = f"{x.lo:.2f} to {x.hi:.2f}" if np.isnan(x.est) else f"{x.est:.2f} ({x.lo:.2f} to {x.hi:.2f})"
    L.append(f"| {x.sample} | {x.scale} | {x.check} | {e} | {'' if np.isnan(x.p) else f'{x.p:.3f}'} | {x.wetlands} | {x.refilled} |")
(ROOT / "docs/robust_063.md").write_text("\n".join(L) + "\n")
print("\n".join(L[4:]))
