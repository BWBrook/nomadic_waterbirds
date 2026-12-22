"""Refill effect on wetlands never analysed before (stage 061). Plan: docs/plan_fresh_061.md.

Uses only the aerial observers' own records, 2008-2019. Method as the primary
of scripts/clean_060.py, without the satellite term.
Usage: python scripts/fresh_061.py <design|calibrate|run>
"""
import subprocess
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import clean_060 as c60  # noqa: E402

G = c60.G
LINEAR = r"River|Creek|Canal|Drain|Channel|Anabranch|Branch|Watercourse|Irrigat|Rice"


def data(which: str) -> pd.DataFrame:
    a = pd.read_csv(ROOT / "data/figshare/aws_1983_2019_1a.csv", low_memory=False)
    a = a[(a.Program == "EAWS") & (a.Year >= 2008)].rename(columns={"Wetland ID": "uid", "Year": "year"})
    place = a.groupby("uid").agg(name=("Name", "first"), la=("Latitude", lambda s: s.max() - s.min()), lo=("Longitude", lambda s: s.max() - s.min()))
    ok = place[(place.la <= 0.02) & (place.lo <= 0.02) & ~place.name.fillna("").str.contains(LINEAR, case=False)].index
    # "fresh" = not among the 224 lakes whose birds were ever related to water history
    scr = set()
    for s in pd.read_csv(ROOT / "docs/frame_031_units.csv").aws_ids.astype(str):
        scr |= {int(x) for x in s.split(";")}
    a = a[a.uid.isin(ok) & (~a.uid.isin(scr) if which == "fresh" else True)]
    v = a.groupby(["uid", "year"]).agg(percent_full=("Percent_full", "first"), band=("Band", "first")).reset_index()
    v = v[v.percent_full.between(0, 100)]
    v = v.merge(v[["uid", "year", "percent_full"]].assign(year=lambda x: x.year + 1).rename(columns={"percent_full": "prev"}), on=["uid", "year"])
    v = v[(v.percent_full >= 10) & ((v.prev <= 5) | (v.prev >= 50))]
    v["refill"] = (v.prev <= 5).astype(int)
    r = v[v.refill == 1].groupby("uid").percent_full.apply(np.array)
    v = v[v.uid.isin(r.index)]
    v = v[(v.refill == 1) | np.array([min(abs(r[x] - p)) <= 25 for x, p in zip(v.uid, v.percent_full)])]
    v = v[v.groupby("uid").refill.transform("nunique") == 2]
    tax = pd.read_csv(ROOT / "docs/taxonomy_concordance_031.csv").set_index("aerial_common_name").aerial_guild
    b = a.assign(guild=a.Common_name.map(tax)).dropna(subset=["guild"])
    b = b.groupby(["uid", "year", "guild"]).Sum_of_count.sum().unstack().reindex(columns=list(G)).reset_index()
    v = v.merge(b, on=["uid", "year"], how="left")
    v[list(G)] = v[list(G)].fillna(0)
    return v.sort_values(["uid", "year"]).reset_index(drop=True)


def controls(d):
    p = np.log(d.percent_full / 100)
    return np.hstack([pd.get_dummies(d.uid, dtype=float).values, pd.get_dummies(d.year, dtype=float).values[:, 1:], np.c_[p, np.maximum(p - np.log(.5), 0)]])


def fast(X):
    """Residual maker for the controls, so each shuffle is a single regression."""
    q, _ = np.linalg.qr(X)
    q, s, _ = np.linalg.svd(X, full_matrices=False)
    q = q[:, s > 1e-9 * s[0]]
    return lambda z: z - q @ (q.T @ z)


def effect(M, y, t):
    k = M(t)
    return float(k @ y / (k @ k))


def main(mode):
    for which in ("fresh", "all"):
        d = data(which); X = controls(d); M = fast(X); t = d.refill.values.astype(float)
        print(f"== {which}: {len(d)} visits, {int(t.sum())} refilled, {d.uid.nunique()} wetlands, {d.band.nunique()} bands")
        rng = np.random.default_rng(61)
        n = 2000 if mode == "calibrate" else 10000
        sh = [c60.shuffle(d, rng) for _ in range(n)]
        if mode == "design":
            print(d.groupby("refill").percent_full.describe().round(0).to_string()); continue
        Y = {g: np.log1p(d[g].values) for g in G}
        P = {g: np.array([effect(M, Y[g], k) for k in sh]) for g in G}
        if mode == "calibrate":
            print(pd.DataFrame({g: dict(mean_ratio=np.exp(P[g].mean()), p5=np.exp(np.percentile(P[g], 5)), p95=np.exp(np.percentile(P[g], 95)), detectable=np.exp(-2.8 * P[g].std()), share_seen=(Y[g] > 0).mean()) for g in G}).T.round(2).to_string()); continue
        for f in ("docs/plan_fresh_061.md", "scripts/fresh_061.py"):
            if subprocess.run(["git", "ls-files", "--error-unmatch", f], cwd=ROOT, capture_output=True).returncode or subprocess.run(["git", "diff", "--quiet", "HEAD", "--", f], cwd=ROOT).returncode:
                sys.exit("commit the plan and this script first")
        R = []
        b = {g: effect(M, Y[g], t) for g in G}
        oth = [g for g in G if g != "Pi"]
        b["Pi_vs_others"], P["Pi_vs_others"] = b["Pi"] - np.mean([b[g] for g in oth]), P["Pi"] - np.mean([P[g] for g in oth], axis=0)
        for g in b:
            lo = hi = np.nan
            if g in G:
                q = np.array([effect(M, Y[g] - b[g] * t, k) for k in sh]); lo, hi = np.exp(b[g] - np.percentile(q, 97.5)), np.exp(b[g] - np.percentile(q, 2.5))
                seen = [(d[g][d.refill == k] > 0).mean() for k in (1, 0)]
            else:
                seen = [np.nan, np.nan]
            R.append((which, g, np.exp(b[g]), lo, hi, (1 + (np.abs(P[g] - P[g].mean()) >= abs(b[g] - P[g].mean())).sum()) / (1 + n), *seen))
        r = pd.DataFrame(R, columns=["sample", "guild", "ratio", "lo", "hi", "p", "seen_refilled", "seen_comparison"])
        k = r[r.guild != "Pi_vs_others"].sort_values("p").index
        r["p_holm"] = np.nan; r.loc[k, "p_holm"] = np.minimum(1, np.maximum.accumulate(r.p[k].values * np.arange(len(k), 0, -1)))
        r.to_csv(ROOT / f"artifacts/fresh_061_{which}.csv", index=False); print(r.round(3).to_string(index=False))


if __name__ == "__main__":
    main(sys.argv[1])
