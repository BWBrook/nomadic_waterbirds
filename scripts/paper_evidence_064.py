"""Collect every number the current paper quotes into manuscript/evidence/results.csv.

Current results come from stages 060-063. Earlier, withdrawn estimates are
included with status "superseded" so the paper can show the full sequence.
manuscript/evidence/results_draft1.csv keeps the first draft's evidence as it was.
"""
import glob
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
A = ROOT / "artifacts"
sys.path.insert(0, str(ROOT / "scripts"))
import fresh_061 as f61  # noqa: E402

N = {"Pi": "Fish-eaters", "La": "Large waders", "Du": "Ducks", "He": "Herbivores", "Sh": "Shorebirds", "Pi_vs_others": "Fish-eaters against the other four"}
R = []


def add(item, group, est=np.nan, lo=np.nan, hi=np.nan, p=np.nan, n_refilled=np.nan, n_comparison=np.nan, wetlands=np.nan, status="current", note=""):
    R.append(dict(item=item, group=group, estimate=est, lower=lo, upper=hi, p=p, n_refilled=n_refilled, n_comparison=n_comparison, wetlands=wetlands, status=status, note=note))


for w in ("fresh", "all"):
    d = f61.data(w)
    n = dict(n_refilled=int(d.refill.sum()), n_comparison=int((d.refill == 0).sum()), wetlands=d.uid.nunique())
    add(f"{w}_sample", "all groups", note="visits 2009-2019", **n)
    for r in pd.read_csv(A / f"fresh_061_{w}.csv").itertuples():
        add(f"{w}_ratio", N[r.guild], round(r.ratio, 4), round(r.lo, 4), round(r.hi, 4), round(r.p, 4), **n, note=f"Holm p {r.p_holm:.4f}")
    for g in ("Pi", "La"):
        for k, lab in ((1, "refilled"), (0, "comparison")):
            x = d[d.refill == k]
            add(f"{w}_seen_percent_{lab}", N[g], round(100 * (x[g] > 0).mean(), 1), note="percent of visits with any bird")
            add(f"{w}_mean_count_{lab}", N[g], round(x[g].mean(), 1)); add(f"{w}_percent_100plus_{lab}", N[g], round(100 * (x[g] >= 100).mean(), 1))
for r in pd.read_csv(A / "robust_063.csv").itertuples():
    add(f"{r.sample}_check: {r.scale}", r.check, round(r.est, 4), round(r.lo, 4), round(r.hi, 4), round(r.p, 4), n_refilled=r.refilled, wetlands=r.wetlands)
t = (ROOT / "docs/fresh_result_061.md").read_text()
for s, g, br, bp, lo, hi in re.findall(r"^\| (Fresh|All) \(\d+\) \| ([\w-]+(?: waders)?) \|.*?\| ([\d.]+), ([\d.]+) \| ([\d.]+)-([\d.]+) \|$", t, re.M):
    add(f"{s.lower()}_within_band_year", g, float(br), p=float(bp)); add(f"{s.lower()}_band_year_bootstrap", g, np.nan, float(lo), float(hi))
c = pd.read_csv(A / "clean_060_results.csv")
for r in c[c.estimator == "typical"].itertuples():
    add("clean_ratio", N[r.guild], round(r.ratio, 4), round(r.lo_shuffle, 4), round(r.hi_shuffle, 4), round(r.p_shuffle, 4), n_refilled=65, n_comparison=110, wetlands=49)
v = pd.read_csv(ROOT / "docs/frame_031_visits.csv"); z = v.percent_full == 0
add("dry_readings_before_2008", "all groups", int((z & (v.year < 2008)).sum()), n_comparison=int((v.percent_full.notna() & (v.year < 2008)).sum()), note="224 lakes; n_comparison = readings")
add("dry_readings_2008_on", "all groups", int((z & (v.year >= 2008)).sum()), n_comparison=int((v.percent_full.notna() & (v.year >= 2008)).sum()), note="224 lakes; n_comparison = readings")
S = "superseded"
for lab, pat in (("1988-2019", "obs_047/perm/Pi_*.csv"), ("2009-2019", "era_057/Pi_era_*.csv")):
    x = pd.concat(map(pd.read_csv, glob.glob(str(A / pat)))); k = "rep" if "rep" in x else "perm"; x = x[(x[k] > 0) & x.ok]
    add(f"old_method_shuffles_{lab}", "Fish-eaters", round(float(np.exp(x.est.mean())), 3), round(float(np.exp(x.est.min())), 3), round(float(np.exp(x.est.max())), 3), status=S, note=f"mean, lowest and highest of {len(x)} shuffles; an unbiased method would average 1")
for g in ("Pi", "Du"):
    m = pd.read_csv(A / f"models_033/{g}_hist_coef.csv").query("term == 'refill'").iloc[0]
    e, s = m["Estimate"], m["Std. Error"]
    add("step1_first_models", N[g], *[round(float(np.exp(q)), 3) for q in (e, e - 1.96 * s, e + 1.96 * s)], status=S, note="comparison included dry lakes; satellite history")
    m = pd.read_csv(A / f"refill_035/{g}_matched.csv").iloc[0]; add("step2_wet_lakes_only", N[g], m.ratio, m.lo, m.hi, status=S, note="satellite history")
    m = pd.read_csv(A / f"aerial_history_040/{g}_aerial.csv").iloc[0]; add("step3_observer_history", N[g], m.ratio, m.lo, m.hi, status=S)
    m = pd.read_csv(A / f"cs_043/within_aerial_{g}_all.csv").within_lake.iloc[0]; add("step5_within_lake_1988_2019", N[g], *[float(q) for q in re.findall(r"[\d.]+", m)], status=S, note="headline of the first draft")
for s in ("birdata", "ebird"):
    m = pd.read_csv(A / f"cs_043/test_{s}_primary.csv").iloc[0]
    add(f"step4_{s}_odds_ratio", "Fish-eaters", *[round(float(np.exp(q)), 4) for q in (m.est, m.est - 1.96 * m.se, m.est + 1.96 * m.se)], n_refilled=m.surveys_refilled, n_comparison=m.surveys_sustained)
d = pd.DataFrame(R); d.to_csv(ROOT / "manuscript/evidence/results_draft2.csv", index=False)
print(d[~d["item"].str.contains("check|bootstrap|band_year")].drop(columns="note").to_string(index=False))
