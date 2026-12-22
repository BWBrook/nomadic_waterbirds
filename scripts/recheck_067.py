"""Re-estimate the main result with the faults named in the second reviews fixed (stage 067).

Changes from scripts/fresh_061.py, all made together:
  sites    unnamed records, bores, a mislocated sewage works, a drained reservoir and river or
           creek names cut short in the file are dropped; records sharing one mapped waterbody are merged
  new      "new" wetlands share no waterbody with, and lie over 2 km from, any lake analysed before
  species  every record in the survey's own feeding group counts, not a list of 36 species
  match    fullness matching works both ways: refilled visits need a close comparison visit too
  tests    a studentised shuffle test, and wild cluster bootstraps (null imposed) that keep whole
           band-years, or whole 2-degree squares, together
"ladder" makes the changes one at a time, to show which of them matter.
"checks" repeats the checks already reported for stage 061 on the corrected sample.
"null" simulates counts with no refill effect while keeping the real pattern of refilling, with
shocks shared by a survey band in a year and carried over between years, and counts how often each
test wrongly finds an effect at p < 0.05.
Not pre-specified: every change follows a fault named after the stage 061 result was known.
Usage: python scripts/recheck_067.py <run|ladder|checks|null>
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import fresh_061 as f61  # noqa: E402

N = {"Pi": "Fish-eaters", "La": "Large waders", "Du": "Ducks", "He": "Herbivores", "Sh": "Shorebirds"}
BAD = f61.LINEAR + r"|\bRiv\b|\bRive\b|\bCree\b|\bCre\b|\bCk\b|Bore\b|Bore No|Sewage|Mokoan"


def visits(strict=False, drop_surveyed=False, checked_merges=False):
    """strict (used from stage 071) also drops sites named "Unnamed" and treats as unknown any
    fullness that contradicts the same visit: birds counted at 0% full, or two different readings.
    drop_surveyed also treats 0% full as unknown where a positive area was surveyed.
    checked_merges merges sites only where the match to a mapped waterbody passed the checks of
    docs/frame_031_units.csv, and otherwise keeps survey sites apart."""
    a = pd.read_csv(ROOT / "data/figshare/aws_1983_2019_1a.csv", low_memory=False)
    a = a[(a.Program == "EAWS") & (a.Year >= 2008)].rename(columns={"Wetland ID": "id", "Year": "year"})
    p = a.groupby("id").agg(name=("Name", "first"), la=("Latitude", np.ptp), lo=("Longitude", np.ptp), lat=("Latitude", "median"), lon=("Longitude", "median"))
    p = p[p.name.notna() & (p.la <= .02) & (p.lo <= .02) & ~p.name.fillna("").str.contains(BAD + ("|Unnamed" if strict else ""), case=False)]
    s = pd.read_csv(ROOT / "docs/wetland_frame_screen_026.csv").dropna(subset=["uid"]).set_index("aws_wetland_id").uid
    p["uid"] = [s.get(i, f"id{i}") for i in p.index]
    u = pd.read_csv(ROOT / "docs/frame_031_units.csv")
    if checked_merges:
        s = {int(i): q.uid for q in u.itertuples() for i in str(q.aws_ids).split(";")}
        p["uid"] = [s.get(i, f"id{i}") for i in p.index]
    used = {int(x) for q in u.aws_ids.astype(str) for x in q.split(";")}
    b = a[a.id.isin(used)].groupby("id")[["Latitude", "Longitude"]].median()
    near = [np.hypot((b.Latitude - r.lat) * 111.2, (b.Longitude - r.lon) * 111.2 * np.cos(np.radians(r.lat))).min() for r in p.itertuples()]
    p["old"] = p.index.isin(used) | p.uid.isin(set(u.uid)) | (np.array(near) <= 2)
    a = a[a.id.isin(p.index)].merge(p[["uid", "lat", "lon"]], left_on="id", right_index=True)
    if strict:
        k = a.groupby(["id", "year"])
        zero = k.Percent_full.transform("min") == 0
        bad = (zero & (k.Sum_of_count.transform("sum") > 0)) | (k.Percent_full.transform("nunique") > 1)
        if drop_surveyed:
            bad |= zero & (k.Survey_Wetland_Area.transform("max") > 0)
        a.loc[bad, "Percent_full"] = np.nan
    w = a.groupby(["uid", "id", "year"]).agg(pf=("Percent_full", "first"), area=("Wetland_Area", "max"), band=("Band", "first"), lat=("lat", "first"), lon=("lon", "first")).reset_index()
    w = w[w.pf.between(0, 100)]
    n = w.groupby("uid").id.nunique()
    w = w[w.groupby(["uid", "year"]).id.transform("nunique") == w.uid.map(n)]  # merged waterbodies need every part counted
    w["area"] = w.area.fillna(1).clip(lower=1)
    v = w.assign(z=w.pf * w.area).groupby(["uid", "year"]).agg(z=("z", "sum"), area=("area", "sum"), band=("band", "first"), lat=("lat", "mean"), lon=("lon", "mean")).reset_index()
    v["percent_full"] = v.z / v.area
    c = a.groupby(["uid", "year", "Functional_group"]).Sum_of_count.sum().unstack().reindex(columns=list(N)).reset_index()
    v = v.merge(c, on=["uid", "year"], how="left")
    v[list(N)] = v[list(N)].fillna(0)
    v = v.merge(v[["uid", "year", "percent_full"]].assign(year=lambda x: x.year + 1).rename(columns={"percent_full": "prev"}), on=["uid", "year"])
    v = v.merge(v[["uid", "year", "percent_full"]].assign(year=lambda x: x.year - 1).rename(columns={"percent_full": "next"}), on=["uid", "year"], how="left")
    v["old"] = v.uid.map(p.groupby("uid").old.any())
    v.attrs["ids"] = dict(p.uid)
    v["mapped"] = ~v.uid.astype(str).str.startswith("id")
    return v[v.percent_full >= 10]


def match(v, cal):
    d = v[(v.prev <= 5) | (v.prev >= 50)].copy()
    d["refill"] = (d.prev <= 5).astype(int)
    while True:
        k = []
        for _, g in d.groupby("uid"):
            gap = np.abs(g.percent_full.values[:, None] - g.percent_full.values[None, :])
            k.append(pd.Series(((gap <= cal) & (g.refill.values[:, None] != g.refill.values[None, :])).any(1), index=g.index))
        k = pd.concat(k).reindex(d.index)
        if k.all():
            return d.sort_values(["uid", "year"]).reset_index(drop=True)
        d = d[k]


def analyse(d, y, rng, n_shuffle=3000, n_wild=1999, full=True):
    X = f61.controls(d)
    M = f61.fast(X)
    t = d.refill.values.astype(float)
    rk = np.linalg.matrix_rank(X)
    df = len(y) - rk - 1
    my, mt = M(y), M(t)
    b = mt @ my / (mt @ mt)
    stat = lambda k: (k @ my / (k @ k)) / np.sqrt(((my - (k @ my / (k @ k)) * k) ** 2).sum() / df / (k @ k))
    T = stat(mt)
    p = np.mean([abs(stat(M(f61.c60.shuffle(d, rng)))) >= abs(T) for _ in range(n_shuffle)]) if n_shuffle else np.nan
    out = dict(ratio=np.exp(b), p_shuffle_t=p)
    cl = {"bandyear": d.band.astype(str) + "_" + d.year.astype(str), "square": (d.lat // 2).astype(str) + "_" + (d.lon // 2).astype(str)}
    for nm, c in cl.items():
        inv = np.unique(c, return_inverse=True)[1]
        G = inv.max() + 1
        S = np.zeros((G, len(y)))
        S[inv, np.arange(len(y))] = mt
        def ct(yy):
            my_ = M(yy); bb = mt @ my_ / (mt @ mt); e = my_ - bb * mt
            return bb, np.sqrt(G / (G - 1) * (len(y) - 1) / df * ((S @ e) ** 2).sum()) / (mt @ mt)
        bb, se = ct(y)
        T0 = bb / se
        r0, f0 = my, y - my  # null imposed
        W = [ct(f0 + r0 * rng.choice([-1., 1.], G)[inv]) for _ in range(n_wild)]
        TW = np.array([x[0] / x[1] for x in W])
        q = np.percentile(np.abs(TW), 95)
        out |= {f"p_{nm}": np.mean(np.abs(TW) >= abs(T0)), f"lo_{nm}": np.exp(bb - q * se), f"hi_{nm}": np.exp(bb + q * se), f"n_{nm}": G}
    return out


def ladder():
    rng = np.random.default_rng(68)
    s61 = f61.data("all")
    raw = pd.read_csv(ROOT / "data/figshare/aws_1983_2019_1a.csv", low_memory=False)
    raw = raw[(raw.Program == "EAWS") & (raw.Year >= 2008)]
    pos = raw.groupby("Wetland ID").agg(name=("Name", "first"), lat=("Latitude", "median"), lon=("Longitude", "median"))
    own = raw.groupby(["Wetland ID", "Year", "Functional_group"]).Sum_of_count.sum().unstack().reindex(columns=list(N)).fillna(0)
    s61 = s61.merge(pos, left_on="uid", right_index=True)
    a = s61
    sym = lambda z: match(z.drop(columns="refill"), 25)
    full = a.copy()
    full[list(N)] = own.reindex(pd.MultiIndex.from_frame(full[["uid", "year"]])).fillna(0).values
    clean = full[full.name.notna() & ~full.name.fillna("").str.contains(BAD, case=False)]
    steps = {"as published": a, "match both ways": sym(a), "+ every species in the group": sym(full), "+ drop doubtful sites": sym(clean), "+ merge parts of one waterbody": match(visits(), 25)}
    R = []
    for k, d in steps.items():
        d = d.sort_values(["uid", "year"]).reset_index(drop=True)
        for g in ("Pi", "La"):
            x = analyse(d, np.log1p(d[g].values), rng, 1000, 999)
            R.append(dict(step=k, group=N[g], wetlands=d.uid.nunique(), refilled=int(d.refill.sum()), comparison=int((d.refill == 0).sum()), **{q: x[q] for q in ("ratio", "p_shuffle_t", "p_bandyear", "lo_bandyear", "hi_bandyear", "p_square")}))
    r = pd.DataFrame(R).sort_values("group", kind="stable")
    r.to_csv(ROOT / "artifacts/recheck_067_ladder.csv", index=False)
    print(r.round(3).to_string(index=False))


def checks():
    rng = np.random.default_rng(70)
    v = visits()
    v["Pi_nopel"] = 0.
    a = pd.read_csv(ROOT / "data/figshare/aws_1983_2019_1a.csv", low_memory=False)
    a = a[(a.Program == "EAWS") & (a.Year >= 2008) & (a.Common_name == "Australian pelican")].rename(columns={"Wetland ID": "id", "Year": "year"})
    s = pd.read_csv(ROOT / "docs/wetland_frame_screen_026.csv").dropna(subset=["uid"]).set_index("aws_wetland_id").uid
    pel = a.assign(uid=[s.get(i, f"id{i}") for i in a.id]).groupby(["uid", "year"]).Sum_of_count.sum()
    v["pel"] = pel.reindex(pd.MultiIndex.from_frame(v[["uid", "year"]])).fillna(0).values
    v["Pi_nopel"] = (v.Pi - v.pel).clip(lower=0)
    swap = v[v.next.notna()].drop(columns="prev").rename(columns={"next": "prev"})
    S = {"main, within 25 points": (match(v, 25), "Pi"), "within 15 points": (match(v, 15), "Pi"), "within 10 points": (match(v, 10), "Pi"),
         "without pelicans": (match(v, 25), "Pi_nopel"), "pelicans only": (match(v, 25), "pel"),
         "without 2012": (match(v[v.year != 2012], 25), "Pi"), "without 2016": (match(v[v.year != 2016], 25), "Pi"),
         "placebo: dry the year after": (match(swap, 25), "Pi")}
    R = []
    for k, (d, g) in S.items():
        x = analyse(d, np.log1p(d[g].values), rng, 1000, 999)
        R.append(dict(check=k, wetlands=d.uid.nunique(), refilled=int(d.refill.sum()), comparison=int((d.refill == 0).sum()), **{q: x[q] for q in ("ratio", "lo_bandyear", "hi_bandyear", "p_bandyear", "p_shuffle_t", "p_square")}))
    r = pd.DataFrame(R); r.to_csv(ROOT / "artifacts/recheck_067_checks.csv", index=False); print(r.round(3).to_string(index=False))
    # same wetlands as the 10-point sample, but every visit the 25-point rule allows: is it the wetlands or the visits that change?
    e = S["main, within 25 points"][0]; e = e[e.uid.isin(S["within 10 points"][0].uid)].reset_index(drop=True)
    x = analyse(e, np.log1p(e.Pi.values), rng, 1000, 999)
    print("25-point visits on the 10-point wetlands:", e.uid.nunique(), len(e), {q: round(float(x[q]), 3) for q in ("ratio", "lo_bandyear", "hi_bandyear", "p_bandyear")})
    # is the closer match really different from the main one? resample whole band-years for both together
    d1, d2 = S["main, within 25 points"][0], S["within 10 points"][0]
    keys = pd.unique(pd.concat([d.band.astype(str) + "_" + d.year.astype(str) for d in (d1, d2)]))
    D = []
    for _ in range(600):
        wt = pd.Series(rng.exponential(1, len(keys)), keys); b = []
        for d in (d1, d2):
            r_ = np.sqrt((d.band.astype(str) + "_" + d.year.astype(str)).map(wt).values)
            b.append(np.linalg.lstsq(np.c_[d.refill, f61.controls(d)] * r_[:, None], np.log1p(d.Pi.values) * r_, rcond=None)[0][0])
        D.append(b[1] - b[0])
    print("10-point over 25-point ratio, 95%:", np.exp(np.percentile(D, [2.5, 50, 97.5])).round(2))


def null(sims=600, B=299):
    rng = np.random.default_rng(69)
    d = match(visits(), 25)
    X = f61.controls(d); M = f61.fast(X); t = d.refill.values.astype(float); mt = M(t)
    n = len(d); df = n - np.linalg.matrix_rank(X) - 1
    y = np.log1p(d.Pi.values); fit0 = y - M(y); sd = np.sqrt((M(y) ** 2).sum() / df)
    K = np.array([M(f61.c60.shuffle(d, rng)) for _ in range(B)]); K = np.vstack([mt, K]); kk = (K ** 2).sum(1)
    by = np.unique(d.band.astype(str) + "_" + d.year.astype(str), return_inverse=True)[1]
    bands, years = np.unique(d.band, return_inverse=True)[1], (d.year - d.year.min()).values
    wet = np.unique(d.uid, return_inverse=True)[1]
    S = np.zeros((by.max() + 1, n)); S[by, np.arange(n)] = mt
    def cr(E):  # columns are outcomes
        Z = M(E); b = mt @ Z / (mt @ mt); e = Z - np.outer(mt, b)
        return b / np.sqrt(((S @ e) ** 2).sum(0))
    out = []
    for share, rho in ((0, 0), (.25, 0), (.25, .6), (.5, .6)):
        rej = np.zeros(3)
        for _ in range(sims):
            ar = lambda m: (lambda w: np.array([w := (rho * w + np.sqrt(1 - rho ** 2) * rng.normal(size=m)) for _ in range(years.max() + 1)]))(rng.normal(size=m))
            shock = ar(bands.max() + 1)[years, bands]
            own = ar(wet.max() + 1)[years, wet]
            z = np.maximum(0, fit0 + sd * (np.sqrt(share) * shock + np.sqrt(1 - share) * own))
            z = np.log1p(np.round(np.expm1(z)))
            mz = M(z); b = K @ mz / kk; se = np.sqrt((mz @ mz - b ** 2 * kk) / df / kk)
            r0 = mz; T0 = cr(z[:, None])[0]
            W = cr((z - r0)[:, None] + r0[:, None] * rng.choice([-1., 1.], (by.max() + 1, B))[by])
            rej += [np.mean(np.abs(b) >= abs(b[0])) < .05, np.mean(np.abs(b / se) >= abs(b[0] / se[0])) < .05, np.mean(np.abs(W) >= abs(T0)) < .05]
        out.append(dict(shared_by_band_year=share, carry_over=rho, original_shuffle=rej[0] / sims, studentised_shuffle=rej[1] / sims, wild_band_year=rej[2] / sims))
        print(out[-1], flush=True)
    pd.DataFrame(out).to_csv(ROOT / "artifacts/recheck_067_null.csv", index=False)


if __name__ == "__main__":
    if sys.argv[1] != "run":
        sys.exit({"ladder": ladder, "checks": checks, "null": null}[sys.argv[1]]())
    v = visits()
    rng = np.random.default_rng(67)
    R = []
    for cal in (25, 10):
        for lab, z in (("all", v), ("new", v[~v.old])):
            d = match(z, cal)
            for g in N:
                R.append(dict(sample=lab, caliper=cal, group=N[g], wetlands=d.uid.nunique(), refilled=int(d.refill.sum()), comparison=int((d.refill == 0).sum()), **analyse(d, np.log1p(d[g].values), rng, 2000 if g in ("Pi", "La") else 500, 999)))
            print(lab, cal, "median fullness", d.groupby("refill").percent_full.median().round(0).to_dict(), flush=True)
    d = match(v, 25)
    yr = {int(k): round(analyse(d[d.year != k].groupby("uid").filter(lambda g: g.refill.nunique() == 2).reset_index(drop=True), np.log1p(d[d.year != k].groupby("uid").filter(lambda g: g.refill.nunique() == 2).Pi.values), rng, 0, 19)["ratio"], 2) for k in sorted(d.year.unique())}
    r = pd.DataFrame(R)
    r.to_csv(ROOT / "artifacts/recheck_067.csv", index=False)
    print(r.round(3).to_string(index=False))
    print("fish-eaters, leaving out each year:", yr)
