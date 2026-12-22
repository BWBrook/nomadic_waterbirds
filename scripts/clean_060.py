"""Clean within-lake test of the refill effect (stage 060). Plan: docs/plan_clean_060.md.

  design     sample sizes only
  calibrate  estimators on shuffled histories only; never prints the real estimate
  run        the real estimates (refuses unless the plan is committed)

Usage: python scripts/clean_060.py <design|calibrate|run>
"""
import subprocess
import sys
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
G = {"Pi": "Fish-eaters", "Du": "Ducks", "He": "Herbivores", "La": "Large waders", "Sh": "Shorebirds"}
BAD = r"Branch|Bore No|\bNo\.\d+ Bore|Armidale Sewage|Mokoan"  # channel, bores, wrong location, drained reservoir
warnings.filterwarnings("ignore")


def data() -> pd.DataFrame:
    u = pd.read_csv(ROOT / "docs/frame_031_units.csv")
    u = u[u.names.notna() & ~u.names.str.contains(BAD, na=False) & (u.rho_wetness >= 0.3)]
    v = pd.read_csv(ROOT / "docs/frame_031_visits.csv")
    v = v[v.uid.isin(u.uid) & v.complete_subunits & v.percent_full.notna()][["uid", "year", "percent_full"]]
    v = v.merge(v.assign(year=v.year + 1).rename(columns={"percent_full": "prev"}), on=["uid", "year"])
    w = pd.read_parquet(ROOT / "artifacts/hydro_windows_032/unit_year.parquet", columns=["unit_id", "year", "now"]).rename(columns={"unit_id": "uid", "now": "sat"})
    v = v.merge(w, on=["uid", "year"])
    v = v[v.year.between(2009, 2019) & (v.percent_full >= 10) & (v.sat >= 0.1) & ((v.prev <= 5) | (v.prev >= 50))]
    v["refill"] = (v.prev <= 5).astype(int)
    # current water must overlap within the lake: keep comparison years within 25 points of one of the lake's refilled years
    r = v[v.refill == 1].groupby("uid").percent_full.apply(np.array)
    v = v[v.uid.isin(r.index)]
    near = np.array([min(abs(r[a] - p)) <= 25 for a, p in zip(v.uid, v.percent_full)])
    v = v[(v.refill == 1) | near]
    v = v[v.groupby("uid").refill.transform("nunique") == 2]
    c = pd.read_parquet(ROOT / "artifacts/aerial_032/analysis.parquet", columns=["uid", "year", "guild", "count"])
    c = c.groupby(["uid", "year", "guild"])["count"].sum().unstack().reset_index()
    reg = pd.read_csv(ROOT / "docs/unit_regions_032.csv").rename(columns={"support_id": "uid"})[["uid", "river_region"]]
    return v.merge(c, on=["uid", "year"]).merge(reg, on="uid").sort_values(["uid", "year"]).reset_index(drop=True)


def controls(d: pd.DataFrame) -> np.ndarray:
    """Lake and year effects plus smooth current water from both sources."""
    p, s = np.log(d.percent_full / 100), np.log(d.sat)
    X = [pd.get_dummies(d.uid, dtype=float).values, pd.get_dummies(d.year, dtype=float).values[:, 1:]]
    X += [np.c_[p, np.maximum(p - np.log(.5), 0), s, np.maximum(s - np.log(.5), 0)]]
    return np.hstack(X)


def typical(y, t, X, w=None):
    """Typical-lake effect: least squares on log(1 + count) with lake and year effects. Returns a log ratio."""
    w = np.ones(len(y)) if w is None else w
    A = np.c_[t, X] * np.sqrt(w)[:, None]
    return np.linalg.lstsq(A, np.log1p(y) * np.sqrt(w), rcond=None)[0][0]


def total(y, t, X, w=None):
    """Effect on expected total counts: Poisson quasi-likelihood with lake and year effects. Returns a log ratio."""
    w = np.ones(len(y)) if w is None else w
    A = np.c_[t, X]
    keep = np.ones(len(y), bool)
    m = np.where(y > 0, y, 0.5) + 0.5
    e = np.log(m)
    b = None
    for _ in range(60):
        mu = np.exp(np.clip(e, -12, 14))
        z = e + (y - mu) / mu
        W = np.sqrt(w * mu)[:, None]
        bn = np.linalg.solve((A * W).T @ (A * W) + 1e-6 * np.eye(A.shape[1]), (A * W).T @ (z * W[:, 0]))
        e = A @ bn
        if b is not None and np.max(np.abs(bn[0] - b[0])) < 1e-6:
            break
        b = bn
    return bn[0]


EST = {"typical": typical, "total": total}


def boot(d, X, y, t, f, rng, n, cl):
    """Percentile interval from a weighted cluster bootstrap."""
    k, inv = np.unique(d[cl], return_inverse=True)
    out = [f(y, t, X, rng.exponential(1, len(k))[inv]) for _ in range(n)]
    return np.percentile(out, [2.5, 97.5]), np.array(out)


def shuffle(d, rng):
    return d.groupby("uid").refill.transform(lambda s: rng.permutation(s.values)).values.astype(float)


def main(mode: str) -> None:
    d = data()
    X = controls(d)
    if mode == "design":
        print(f"lake-years {len(d)}, refilled {d.refill.sum()}, lakes {d.uid.nunique()}, river regions {d.river_region.nunique()}")
        print("refilled by year", d[d.refill == 1].year.value_counts().sort_index().to_dict())
        print(d.groupby("refill")[["percent_full", "sat"]].describe().T.round(2).to_string())
    elif mode == "calibrate":
        rng = np.random.default_rng(60)
        R = []
        for i in range(200):
            t = shuffle(d, rng)
            for g in G:
                y = d[g].values.astype(float)
                for e, f in EST.items():
                    b = f(y, t, X)
                    ci, _ = boot(d, X, y, t, f, rng, 60 if e == "typical" else 30, "uid") if i < 60 else ((np.nan, np.nan), None)
                    R.append((g, e, i, b, *ci))
        r = pd.DataFrame(R, columns=["guild", "estimator", "rep", "est", "lo", "hi"])
        r.to_csv(ROOT / "artifacts/clean_060_calibration.csv", index=False)
        z = r.dropna()
        q = r.groupby(["estimator", "guild"]).est.agg(mean_ratio=lambda s: np.exp(s.mean()), p5=lambda s: np.exp(s.quantile(.05)), p95=lambda s: np.exp(s.quantile(.95)))
        q["false_positive"] = z.assign(f=(z.lo > 0) | (z.hi < 0)).groupby(["estimator", "guild"]).f.mean()
        print(q.round(2).to_string())
    elif mode == "run":
        if subprocess.run(["git", "ls-files", "--error-unmatch", "docs/plan_clean_060.md"], cwd=ROOT, capture_output=True).returncode or \
           subprocess.run(["git", "diff", "--quiet", "HEAD", "--", "docs/plan_clean_060.md", "scripts/clean_060.py"], cwd=ROOT).returncode:
            sys.exit("commit the plan and this script first")
        rng = np.random.default_rng(61)
        t = d.refill.values.astype(float)
        rows = []
        for e, f in EST.items():
            n = 2000 if e == "typical" else 500
            sh = [shuffle(d, rng) for _ in range(n)]
            b = {g: f(d[g].values.astype(float), t, X) for g in G}
            P = {g: np.array([f(d[g].values.astype(float), k, X) for k in sh]) for g in G}
            oth = [g for g in G if g != "Pi"]
            b["Pi_vs_others"], P["Pi_vs_others"] = b["Pi"] - np.mean([b[g] for g in oth]), P["Pi"] - np.mean([P[g] for g in oth], axis=0)
            for g in b:
                lo = hi = np.nan
                if e == "typical" and g != "Pi_vs_others":  # invert the shuffle test: remove the estimated effect, then shuffle
                    y0 = np.expm1(np.log1p(d[g].values.astype(float)) - b[g] * t)
                    q = np.array([f(y0, k, X) for k in sh])
                    lo, hi = b[g] - np.percentile(q, 97.5), b[g] - np.percentile(q, 2.5)
                if e == "typical" and g != "Pi_vs_others":
                    (lr, hr), _ = boot(d, X, d[g].values.astype(float), t, f, np.random.default_rng(63), 1000, "river_region")
                else:
                    lr = hr = np.nan
                m = P[g].mean()
                rows.append((e, g, np.exp(b[g]), np.exp(lo), np.exp(hi), np.exp(lr), np.exp(hr), (1 + np.sum(np.abs(P[g] - m) >= abs(b[g] - m))) / (1 + n), np.exp(m)))
        r = pd.DataFrame(rows, columns=["estimator", "guild", "ratio", "lo_shuffle", "hi_shuffle", "lo_region", "hi_region", "p_shuffle", "shuffle_mean"])
        r["p_holm"] = np.nan
        for e in EST:
            k = r[(r.estimator == e) & (r.guild != "Pi_vs_others")].sort_values("p_shuffle").index
            r.loc[k, "p_holm"] = np.minimum(1, np.maximum.accumulate(r.p_shuffle[k].values * np.arange(len(k), 0, -1)))
        r.to_csv(ROOT / "artifacts/clean_060_results.csv", index=False)
        d.to_parquet(ROOT / "artifacts/clean_060_data.parquet")
        s = d.groupby("refill")[list(G)].agg(lambda x: (x > 0).mean())
        print(r.round(3).to_string(index=False))
        print("share of visits with any of the group\n", s.round(2).to_string())


if __name__ == "__main__":
    main(sys.argv[1])
