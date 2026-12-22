"""Final figures for the paper on the corrected sample of stage 067 (stage 068).

The list below was fixed and committed before this script was run; everything on it is reported.
Repeats the stage 067 estimates with 9,999 bootstrap draws and adds what the second reviews
asked for: every matching width, the share of visits with birds, other added constants, wetlands
with a steady recorded area, comparison within band and year, and the contrast between groups.
Not pre-specified as a test: the main result was already known. Writes manuscript/evidence/results.csv.
Usage: python scripts/final_068.py   (run scripts/recheck_067.py null and ladder first)
"""
import os
for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[k] = "1"
import sys  # noqa: E402
from concurrent.futures import ProcessPoolExecutor  # noqa: E402
from pathlib import Path  # noqa: E402

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import recheck_067 as r67  # noqa: E402

N, B = r67.N, 9999


def boot(d, y, X, cluster, seed):
    """Ratio with a wild cluster bootstrap-t (null imposed), as in recheck_067.analyse."""
    rng = np.random.default_rng(seed)
    M = r67.f61.fast(X); t = M(d.refill.values.astype(float)); my = M(y); tt = t @ t
    c = np.unique(cluster, return_inverse=True)[1]; G = c.max() + 1
    S = np.zeros((G, len(y))); S[c, np.arange(len(y))] = t
    k = np.sqrt(G / (G - 1) * (len(y) - 1) / (len(y) - np.linalg.matrix_rank(X) - 1))

    def est(Z):
        b = t @ Z / tt
        return b, k * np.sqrt(((S @ (Z - np.outer(t, b))) ** 2).sum(0)) / tt
    b, se = (float(q[0]) for q in est(my[:, None]))
    T = np.concatenate([np.divide(*est(M(my[:, None] * rng.choice([-1., 1.], (G, m))[c]))) for m in [1111] * 9])
    q = np.percentile(np.abs(T), 95)
    return b, b - q * se, b + q * se, (1 + (np.abs(T) >= abs(b / se)).sum()) / (B + 1)


def job(a):
    item, group, d, y, X, cl, log, seed = a
    X = r67.f61.controls(d) if X is None else X
    by = d.band.astype(str) + "_" + d.year.astype(str)
    b, lo, hi, p = boot(d, y, X, (by if cl == "band-year" else (d.lat // 2).astype(str) + "_" + (d.lon // 2).astype(str)).values, seed)
    f = np.exp if log else (lambda x: 100 * x)
    return dict(item=item, group=group, estimate=round(f(b), 4), lower=round(f(lo), 4), upper=round(f(hi), 4), p=round(p, 4), n_refilled=int(d.refill.sum()),
                n_comparison=int((d.refill == 0).sum()), wetlands=d.uid.nunique(), status="current", note=f"clusters: {cl}")


def main():
    v = r67.visits()
    a = pd.read_csv(ROOT / "data/figshare/aws_1983_2019_1a.csv", low_memory=False)
    a = a[(a.Program == "EAWS") & (a.Year >= 2008)].rename(columns={"Wetland ID": "id", "Year": "year"})
    s = pd.read_csv(ROOT / "docs/wetland_frame_screen_026.csv").dropna(subset=["uid"]).set_index("aws_wetland_id").uid
    a["uid"] = [s.get(i, f"id{i}") for i in a.id]
    pel = a[a.Common_name == "Australian pelican"].groupby(["uid", "year"]).Sum_of_count.sum()
    v["pel"] = pel.reindex(pd.MultiIndex.from_frame(v[["uid", "year"]])).fillna(0).values
    v["nopel"] = (v.Pi - v.pel).clip(lower=0)
    area = a.groupby(["uid", "id", "year"]).Wetland_Area.max().groupby(["uid", "id"]).agg(["min", "max", lambda q: q.isna().any()])
    bad = area[(area.iloc[:, 2]) | (area["max"] > 1.5 * area["min"])].index.get_level_values(0).unique()
    m = {c: r67.match(v, c) for c in (5, 10, 15, 20, 25, 100)}
    d = m[25]; J = []
    L = lambda x: np.log1p(x.values)
    add = lambda item, group, d, y, X=None, cl="band-year", log=True: J.append((item, group, d, y, X, cl, log, 6800 + len(J)))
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
    add("check: square clusters", P, d, L(d.Pi), cl="2-degree square")
    add("check: without pelicans", P, d, L(d.nopel)); add("check: pelicans only", P, d, L(d.pel))
    for y in sorted(d.year.unique()):
        q = r67.match(v[v.year != y], 25); add(f"check: without {y}", P, q, L(q.Pi))
    q = r67.match(v[~v.uid.isin(bad)], 25); add("check: recorded area present and steady", P, q, L(q.Pi))
    q = r67.match(v[(v.prev == 0) | (v.prev >= 50)], 25); add("check: completely dry before", P, q, L(q.Pi))
    for k in (.5, 2):
        add(f"check: log({k:g}+count)", P, d, np.log(k + d.Pi.values))
    for c in (25, 10):
        add(f"seen or not, percentage points, within {c}", P, m[c], (m[c].Pi > 0).values.astype(float), log=False)
    by = pd.get_dummies(d.band.astype(str) + "_" + d.year.astype(str), dtype=float).values
    add("check: within band and year", P, d, L(d.Pi), np.hstack([r67.f61.controls(d), by]), "2-degree square")
    q = r67.match(v[v.next.notna()].drop(columns="prev").rename(columns={"next": "prev"}), 25)
    add("placebo: dry the year after", P, q, L(q.Pi))
    with ProcessPoolExecutor(7) as x:
        R = list(x.map(job, J))
    row = lambda item, group, est, note="", **k: R.append(dict(item=item, group=group, estimate=est, status="current", note=note, **k))
    for c in (25, 10):
        for g in N:
            for k, lab in ((1, "refilled"), (0, "comparison")):
                q = m[c][m[c].refill == k]
                row(f"seen_percent_{lab}_within_{c}", N[g], round(100 * (q[g] > 0).mean(), 1), "unadjusted"); row(f"mean_count_{lab}_within_{c}", N[g], round(q[g].mean(), 1), "unadjusted")
        for k, lab in ((1, "refilled"), (0, "comparison")):
            q = m[c][m[c].refill == k]; row(f"median_fullness_{lab}_within_{c}", "all groups", q.percent_full.median()); row(f"mean_fullness_{lab}_within_{c}", "all groups", round(q.percent_full.mean(), 1))
    z = pd.read_csv(ROOT / "artifacts/recheck_067_null.csv")
    for r in z.itertuples():
        for k in ("original_shuffle", "studentised_shuffle", "wild_band_year"):
            row(f"false alarms: {k}, shared {r.shared_by_band_year}, carry-over {r.carry_over}", "Fish-eaters", round(100 * getattr(r, k), 1), "percent of 600 simulated data sets without an effect that gave p < 0.05")
    for r in pd.read_csv(ROOT / "artifacts/recheck_067_ladder.csv").itertuples():
        R.append(dict(item=f"corrections one at a time: {r.step}", group=r.group, estimate=round(r.ratio, 4), lower=round(r.lo_bandyear, 4), upper=round(r.hi_bandyear, 4), p=round(r.p_bandyear, 3),
                      n_refilled=r.refilled, n_comparison=r.comparison, wetlands=r.wetlands, status="current", note="999 bootstrap draws"))
    o = pd.read_csv(ROOT / "manuscript/evidence/results_draft2.csv")
    keep = o[o["item"].str.match(r"step|clean_|dry_|old_method|fresh_ratio|all_ratio|fresh_sample|all_sample")].copy()
    keep.loc[keep["item"].str.match("fresh_ratio|all_ratio|fresh_sample|all_sample"), ["status", "item"]] = np.column_stack([["superseded"] * keep["item"].str.match("fresh_ratio|all_ratio|fresh_sample|all_sample").sum(), "stage061_" + keep["item"][keep["item"].str.match("fresh_ratio|all_ratio|fresh_sample|all_sample")]])
    r = pd.concat([pd.DataFrame(R), keep]); r.to_csv(ROOT / "manuscript/evidence/results.csv", index=False)
    print(r.drop(columns=["note", "status"]).to_string(index=False))


if __name__ == "__main__":
    main()
