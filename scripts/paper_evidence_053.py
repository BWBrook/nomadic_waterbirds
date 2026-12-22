"""Collect every number the paper quotes into manuscript/evidence/results.csv.

Reads the ignored model outputs under artifacts/, so the committed CSV is the
evidence the claims ledger points to. Ratios compare refilled with sustained
lakes at similar current water; below 1 means fewer birds after refilling.
"""
import glob
import re
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
A = ROOT / "artifacts"
GN = {"Pi": "Piscivores", "Du": "Ducks", "He": "Herbivores", "La": "Large waders", "Sh": "Shorebirds"}
R = []


def add(item, group, est=np.nan, lo=np.nan, hi=np.nan, n1=np.nan, n2=np.nan, note=""):
    R.append({"item": item, "group": group, "estimate": est, "lower": lo, "upper": hi, "n_refilled": n1, "n_comparison": n2, "note": note})


def ci(s):
    return [float(x) for x in re.match(r"([\d.]+) \(([\d.]+)-([\d.]+)\)", s).groups()]


def ex(e, s):
    return [round(float(np.exp(v)), 5) for v in (e, e - 1.96 * s, e + 1.96 * s)]


base = pd.read_csv(A / "aerial_history_040/Pi_aerial.csv").iloc[0]
add("sample_lake_years", "all", base.lake_years, n1=base.refill_years, n2=base.lake_years - base.refill_years, note="lake-years with water now and known history")
for g, name in GN.items():
    w = pd.read_csv(A / f"cs_043/within_aerial_{g}_all.csv").iloc[0]
    add("within_lake", name, *ci(w.within_lake), n1=w.refill_visits, n2=w.lakes_both, note=f"{w.n_lakes} lakes; n_comparison = lakes seen in both states")
    if g == "Pi":
        add("between_lake", name, *ci(w.between_lake), note="share of a lake's visits that were refilled, 0 to 1")
for f in sorted(glob.glob(str(A / "obs_047/confirmed_*.csv"))) + sorted(glob.glob(str(A / "obs_047/dispersal_*.csv"))):
    c = pd.read_csv(f).iloc[0]
    add(("confirmed_" if "confirmed" in f else "dispersal_") + c.variant, GN[c.guild], c.ratio, c.lo, c.hi, n1=c.refill_years)
s = pd.read_csv(A / "obs_047/species_within.csv")
for r in s.itertuples():
    add("species_within", r.term, *ex(r.est, r.se))
for g in ("Pi", "Du"):
    r = pd.read_csv(A / f"obs_047/recovery_{g}.csv"); n = pd.read_csv(A / f"obs_047/recovery_n_{g}.csv").set_index("cls")
    for x in r.itertuples():
        k = x.term.replace("cls", "") if x.model == "class" else "trend"
        add(f"years_since_dry_{k}", GN[g], *ex(x.est, x.se), n1=n.lake_years.get(k, np.nan), n2=n.lakes.get(k, np.nan), note="n = lake-years, lakes" if k != "trend" else "ratio per year")
    for k, v in n.iterrows():
        add(f"share_seen_{k}", GN[g], v.seen, n1=v.lake_years, n2=v.lakes, note="share of species counts above zero")
for f in sorted(glob.glob(str(A / "obs_047/null_*.csv"))):
    x = pd.read_csv(f); x = x[x.ok]; e = np.exp(x.est)
    add("observer_error_null_" + Path(f).stem[5:], "Piscivores", round(np.exp(x.est.mean()), 5), round(e.min(), 5), round(e.max(), 5), n1=len(x), note="mean, lowest, highest of simulations")
for d in ("birdata", "ebird"):
    t = pd.read_csv(A / f"cs_043/test_{d}_primary.csv").iloc[0]
    add(f"{d}_odds_ratio", "Piscivores", *ex(t.est, t.se), n1=t.surveys_refilled, n2=t.surveys_sustained)
    q = pd.concat(pd.read_csv(A / f"cs_043/nullfit_{d}_{l}.csv") for l in ("base", "noise"))
    add(f"{d}_threshold", "Piscivores", round(float(np.exp(q[q.ok].groupby("level").est.quantile(.05).min())), 3))
    w = pd.read_csv(A / f"cs_043/within_{d}_Pi_all.csv").iloc[0]
    add(f"{d}_within_lake", "Piscivores", *ci(w.within_lake), n1=w.refill_visits, n2=w.lakes_both)
b = pd.read_csv(A / "cs_043/benchmark.csv").query("guild == 'Pi' and history == 'satellite'").iloc[0]
add("aerial_benchmark_odds_ratio", "Piscivores", *ex(b.est, b.se))
h = pd.read_csv(A / "aerial_history_040/Pi_heldout_notrend.csv.gz"); h["gain"] = h.ld_refill - h.ld_water
rng = np.random.default_rng(41)
for t in ("band", "region", "forward", "episode"):
    x = h[h.fold_type == t].groupby("uid").gain.agg(["sum", "size"]).values; i = rng.integers(0, len(x), (2000, len(x)))
    v = x[i, 0].sum(1) / x[i, 1].sum(1); add(f"heldout_{t}", "Piscivores", round(x[:, 0].sum() / x[:, 1].sum(), 4), *[round(q, 4) for q in np.percentile(v, [2.5, 97.5])], note="log-score gain per row, no linear trends")
g = A / "obs_047/guilds_within.csv"
if g.exists():
    for r in pd.read_csv(g).itertuples():
        if r.term == "wald_p_all_equal": add("guilds_equal_p", "all", round(r.est, 4), note="Wald test that all five guild effects are equal")
        else: add("guild_joint_" + ("" if r.term == "piscivore" else "ratio_to_piscivore"), GN.get(r.term, "Piscivores"), *ex(r.est, r.se))
d = pd.DataFrame(R); d.to_csv(ROOT / "manuscript/evidence/results.csv", index=False)
print(d.drop(columns="note").to_string(index=False))
