"""Final figures for the paper (stage 071). Replaces the stage 068 run after a third review.

The list of estimates was committed before this script was run; everything on it is reported.
Changes from stage 068, all asked for by the Codex review of the third draft:
  data       fullness readings that contradict the same visit are unknown; "Unnamed" sites dropped
  intervals  the set of effects the bootstrap test does not reject at 5% (test inversion)
  size       false-alarm rates for each test on its own design, with the true effect exactly zero
  extra      cluster choices, mapped new sites, water balance, last year's water in the placebo
Not pre-specified as a test: the main result was already known.
Usage: python scripts/final_071.py <size|run>   (size first; run writes manuscript/evidence/results.csv)
"""
import os
for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[k] = "1"
import sys  # noqa: E402
from concurrent.futures import ProcessPoolExecutor  # noqa: E402
from pathlib import Path  # noqa: E402
from statistics import NormalDist  # noqa: E402

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import recheck_067 as r67  # noqa: E402

N, B = r67.N, 9999
CL = {"band-year": lambda d: d.band.astype(str) + "_" + d.year.astype(str), "2-degree square": lambda d: (d.lat // 2).astype(str) + "_" + (d.lon // 2).astype(str),
      "wetland": lambda d: d.uid.astype(str), "year": lambda d: d.year.astype(str)}


def boot(y, tr, X, cluster, seed):
    """Wild cluster bootstrap-t. p imposes no effect; the interval inverts the same test, with common draws."""
    rng = np.random.default_rng(seed)
    M = r67.f61.fast(X); t = M(tr); my = M(y); tt = t @ t
    c = np.unique(cluster, return_inverse=True)[1]; G = c.max() + 1
    S = np.zeros((G, len(y))); S[c, np.arange(len(y))] = t

    def stat(Z):
        b = t @ Z / tt
        return b, np.sqrt(((S @ (Z - np.outer(t, b))) ** 2).sum(0)) / tt
    b, se = (float(q[0]) for q in stat(my[:, None]))
    W = [rng.choice([-1., 1.], (G, 1111))[c] for _ in range(9)]
    # residuals with effect b0 imposed are my - b0*t: both parts are projected once, then combined
    A = [M(my[:, None] * w) for w in W]; C = [M(t[:, None] * w) for w in W]

    def p(b0):
        n = 0
        for a, c_ in zip(A, C):
            bb, s = stat(a - b0 * c_); n += (np.abs(bb / s) >= abs((b - b0) / se) - 1e-12).sum()
        return (1 + n) / (B + 1)
    out = []
    for sign in (-1, 1):
        step = 0.25 * se
        inside = b
        for i in range(1, 81):  # walk outwards to the last effect not rejected, allowing one gap
            x = b + sign * i * step
            if p(x) >= .05:
                inside = x
            elif x * sign > (inside + sign * 2 * step) * sign:
                break
        lo, hi = inside, inside + sign * step
        for _ in range(7):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if p(m) >= .05 else (lo, m)
        out.append(lo)
    return b, out[0], out[1], p(0.), G


def job(a):
    item, group, d, y, X, cl, log, seed = a
    X = r67.f61.controls(d) if X is None else X
    b, lo, hi, p, G = boot(y, d.refill.values.astype(float), X, CL[cl](d).values, seed)
    f = np.exp if log else (lambda x: 100 * x)
    return dict(item=item, group=group, estimate=round(f(b), 4), lower=round(f(lo), 4), upper=round(f(hi), 4), p=round(p, 4), n_refilled=int(d.refill.sum()),
                n_comparison=int((d.refill == 0).sum()), wetlands=d.uid.nunique(), status="current", note=f"{G} clusters: {cl}")


def size_job(a):
    """Share of data sets with a true effect of exactly zero in which a test gives p < 0.05."""
    name, d, test, share, rho, seed, sims, R = a
    rng = np.random.default_rng(seed)
    X = r67.f61.controls(d); M = r67.f61.fast(X); t = M(d.refill.values.astype(float)); tt = t @ t
    y = np.log1p(d.Pi.values); X1 = np.c_[X, d.refill]; e = r67.f61.fast(X1)(y); fit = y - M(y)
    pool = np.sort(e) * np.sqrt(len(y) / (len(y) - np.linalg.matrix_rank(X1)))
    pool -= pool.mean()
    band = np.unique(d.band, return_inverse=True)[1]; wet = np.unique(d.uid, return_inverse=True)[1]; yr = (d.year - d.year.min()).values
    cl = np.unique(CL["band-year"](d), return_inverse=True)[1]; G = cl.max() + 1
    S = np.zeros((G, len(y))); S[cl, np.arange(len(y))] = t
    if test == "shuffle":
        K = np.array([M(r67.f61.c60.shuffle(d, rng)) for _ in range(R)]); K /= (K ** 2).sum(1)[:, None]

    def ar(m):
        w = rng.normal(size=m); o = [w]
        for _ in range(yr.max()):
            w = rho * w + np.sqrt(1 - rho ** 2) * rng.normal(size=m); o.append(w)
        return np.array(o)

    def stat(Z):
        b = t @ Z / tt
        return b / np.sqrt(((S @ (Z - np.outer(t, b))) ** 2).sum(0))
    cdf = np.vectorize(NormalDist().cdf)
    n = 0
    for _ in range(sims):
        z = np.sqrt(share) * ar(band.max() + 1)[yr, band] + np.sqrt(1 - share) * ar(wet.max() + 1)[yr, wet]
        my = M(fit + np.quantile(pool, cdf(z)))
        if test == "shuffle":  # exactly the stage 061 test: distance from the mean of the shuffles
            P = K @ my; c = P.mean(); p = (1 + (np.abs(P - c) >= abs(t @ my / tt - c)).sum()) / (R + 1)
        else:
            p = (1 + (np.abs(stat(M(my[:, None] * rng.choice([-1., 1.], (G, R))[cl]))) >= abs(stat(my[:, None])[0])).sum()) / (R + 1)
        n += p < .05
    return dict(item=f"size: {name}, {test}, shared {share}, carry-over {rho}", group="Fish-eaters", estimate=round(100 * n / sims, 1), status="current", note=f"percent of {sims} data sets with zero effect; residuals drawn from the real ones; {R} draws per test")


def size(sims=2000, R=499):
    v = r67.visits(strict=True)
    D = [("60 wetlands, second draft", r67.f61.data("fresh"), "shuffle"), ("135 wetlands, second draft", r67.f61.data("all"), "shuffle"),
         ("within 25 points", r67.match(v, 25), "bootstrap"), ("within 10 points", r67.match(v, 10), "bootstrap")]
    J = [(n, d, t, s, r, 7100 + 10 * i + j, sims, R) for i, (n, d, t) in enumerate(D) for j, (s, r) in enumerate(((0, 0), (.25, 0), (.25, .6), (.5, .6)))]
    with ProcessPoolExecutor(8) as x:
        r = pd.DataFrame(x.map(size_job, J))
    r.to_csv(ROOT / "artifacts/size_071.csv", index=False); print(r[["item", "estimate"]].to_string(index=False))


def main():
    v = r67.visits(strict=True)
    a = pd.read_csv(ROOT / "data/figshare/aws_1983_2019_1a.csv", low_memory=False)
    a = a[(a.Program == "EAWS") & (a.Year >= 2008)].rename(columns={"Wetland ID": "id", "Year": "year"})
    ids = r67.visits(strict=True).attrs["ids"]  # only sites kept in the sample
    a = a[a.id.isin(ids)]; a["uid"] = a.id.map(ids)
    pel = a[a.Common_name == "Australian pelican"].groupby(["uid", "year"]).Sum_of_count.sum()
    v["pel"] = pel.reindex(pd.MultiIndex.from_frame(v[["uid", "year"]])).fillna(0).values
    v["nopel"] = (v.Pi - v.pel).clip(lower=0)
    area = a.groupby(["uid", "id", "year"]).Wetland_Area.max().groupby(["uid", "id"]).agg(["min", "max", lambda q: q.isna().any() or (q <= 0).any()])
    bad = area[(area.iloc[:, 2]) | (area["max"] > 1.5 * area["min"])].index.get_level_values(0).unique()
    m = {c: r67.match(v, c) for c in (5, 10, 15, 20, 25, 100)}
    d = m[25]; J = []
    L = lambda x: np.log1p(x.values)
    add = lambda item, group, d, y, X=None, cl="band-year", log=True: J.append((item, group, d, y, X, cl, log, 7000 + len(J)))
    for w, z in (("all", v), ("new", v[~v.old])):
        for c in (25, 10):
            q = r67.match(z, c)
            for g in N:
                add(f"{w}_within_{c}", N[g], q, L(q[g]))
            add(f"{w}_within_{c}", "Fish-eaters against the other four", q, L(q.Pi) - np.mean([L(q[g]) for g in N if g != "Pi"], axis=0))
    for c in (5, 15, 20, 100):
        for g in ("Pi", "La"):
            add(f"all_within_{c}", N[g], m[c], L(m[c][g]))
    e = d[d.uid.isin(m[10].uid)].reset_index(drop=True); P = "Fish-eaters"
    add("wetlands of the 10-point sample, 25-point visits", P, e, L(e.Pi))
    by = pd.get_dummies(CL["band-year"](d), dtype=float).values
    XB = np.hstack([r67.f61.controls(d), by])
    for c in CL:
        add(f"clusters: {c}", P, d, L(d.Pi), cl=c); add(f"clusters: {c}, within band and year", P, d, L(d.Pi), XB, c)
    for lab, z in (("mapped", v[~v.old & v.mapped]), ("unmapped", v[~v.old & ~v.mapped])):
        for c in (25, 10):
            q = r67.match(z, c); add(f"new_{lab}_within_{c}", P, q, L(q.Pi)); add(f"new_{lab}_within_{c}", N["Du"], q, L(q.Du))
    z = r67.visits(strict=True, drop_surveyed=True)
    for c in (25, 10):
        q = r67.match(z, c); add(f"check: no zero readings with a surveyed area, within {c}", P, q, L(q.Pi))
    z = r67.visits(strict=True, checked_merges=True)
    for c in (25, 10):
        q = r67.match(z, c); add(f"check: sites merged only where the map match was checked, within {c}", P, q, L(q.Pi))
    for y in (2012, 2016):
        q = r67.match(v[v.year != y], 10); add(f"check: without {y}, within 10", P, q, L(q.Pi))
    add("check: without pelicans, within 10", P, m[10], L(m[10].nopel))
    add("check: without pelicans", P, d, L(d.nopel)); add("check: pelicans only", P, d, L(d.pel))
    for y in sorted(d.year.unique()):
        q = r67.match(v[v.year != y], 25); add(f"check: without {y}", P, q, L(q.Pi))
    q = r67.match(v[~v.uid.isin(bad)], 25); add("check: recorded area present and steady", P, q, L(q.Pi))
    q = r67.match(v[(v.prev == 0) | (v.prev >= 50)], 25); add("check: completely dry before", P, q, L(q.Pi))
    for k in (.5, 2):
        add(f"check: log({k:g}+count)", P, d, np.log(k + d.Pi.values))
    for c in (25, 10):
        add(f"seen or not, percentage points, within {c}", P, m[c], (m[c].Pi > 0).values.astype(float), log=False)
    q = r67.match(v[v.next.notna()].rename(columns={"prev": "last", "next": "prev"}), 25)
    add("placebo: dry the year after", P, q, L(q.Pi))
    add("placebo: allowing for last year's water", P, q, L(q.Pi), np.c_[r67.f61.controls(q), q["last"] <= 5, q["last"].between(5, 50, inclusive="neither")])
    with ProcessPoolExecutor(8) as x:
        R = list(x.map(job, J))
    row = lambda item, group, est, note="", **k: R.append(dict(item=item, group=group, estimate=est, status="current", note=note, **k))
    for c in (25, 10):
        for g in N:
            for k, lab in ((1, "refilled"), (0, "comparison")):
                q = m[c][m[c].refill == k]
                row(f"seen_percent_{lab}_within_{c}", N[g], round(100 * (q[g] > 0).mean(), 1), "unadjusted"); row(f"mean_count_{lab}_within_{c}", N[g], round(q[g].mean(), 1), "unadjusted")
        for k, lab in ((1, "refilled"), (0, "comparison")):
            q = m[c][m[c].refill == k]; row(f"median_fullness_{lab}_within_{c}", "all groups", q.percent_full.median()); row(f"mean_fullness_{lab}_within_{c}", "all groups", round(q.percent_full.mean(), 1))
    for c in (25, 10):
        q = m[c].groupby(["uid", "refill"]).percent_full.mean().unstack()
        row(f"fullness_gap_within_wetlands_{c}", "all groups", round((q[1] - q[0]).mean(), 2), "refilled minus comparison, percentage points, each wetland weighted equally")
        w = next(q for q in R if q["item"] == f"all_within_{c}" and q["group"] == P)
        se = np.log(w["upper"] / w["lower"]) / 3.92
        row(f"smallest_decline_likely_seen_{c}", P, round(100 * (1 - np.exp(-2.8 * se)), 1), "percent, 80% power, normal approximation from the interval width")
        row(f"times_the_information_for_a_20_percent_decline_{c}", P, round((2.8 * se / np.log(1.25)) ** 2, 1), "same approximation")
    R += pd.read_csv(ROOT / "artifacts/size_071.csv").to_dict("records")
    for r in pd.read_csv(ROOT / "artifacts/recheck_067_ladder.csv").itertuples():
        R.append(dict(item=f"corrections one at a time: {r.step}", group=r.group, estimate=round(r.ratio, 4), lower=round(r.lo_bandyear, 4), upper=round(r.hi_bandyear, 4), p=round(r.p_bandyear, 3),
                      n_refilled=r.refilled, n_comparison=r.comparison, wetlands=r.wetlands, status="current", note="999 bootstrap draws"))
    o = pd.read_csv(ROOT / "manuscript/evidence/results_draft2.csv")
    keep = o[o["item"].str.match(r"step|clean_|dry_|old_method|fresh_ratio|all_ratio|fresh_sample|all_sample")].copy()
    keep.loc[keep["item"].str.match("fresh_ratio|all_ratio|fresh_sample|all_sample"), ["status", "item"]] = np.column_stack([["superseded"] * keep["item"].str.match("fresh_ratio|all_ratio|fresh_sample|all_sample").sum(), "stage061_" + keep["item"][keep["item"].str.match("fresh_ratio|all_ratio|fresh_sample|all_sample")]])
    r = pd.concat([pd.DataFrame(R), keep]); r.to_csv(ROOT / "manuscript/evidence/results.csv", index=False)
    print(r.drop(columns=["note", "status"]).to_string(index=False))


if __name__ == "__main__":
    {"size": size, "run": main}[sys.argv[1]]()
