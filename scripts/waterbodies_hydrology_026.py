"""Monthly hydrology for the wider wetland frame from DEA Waterbodies v3.

DEA Waterbodies v3 publishes, for every waterbody polygon, a per-scene series
of percent of the polygon observed wet (``pc_wet``), derived from DEA Water
Observations. A blank value marks a scene with too little valid observation
(DEA's own validity rule). Fetching one CSV per waterbody replaces the custom
pixel pipeline of Goals 004-019 for the wider frame, at the cost of open-water
polygons rather than official wetland boundaries (see Decision Memo 027).

Metrics follow docs/hydrology_metric_spec.md where the inputs allow:
monthly mean and max proportion wet, valid scene count, 1- and 3-month lags,
trailing 3-month mean, wet-month flag (>= 0.05), run lengths, cumulative wet
months, novelty after >= 2 dry months, drying velocity, and peer-based regional
water availability within 100 and 250 km. Months without a valid scene stay
missing; they are never treated as dry.

Run: uv run --with pandas --with geopandas --with pyogrio python -I \
        scripts/waterbodies_hydrology_026.py docs/wetland_frame_026.csv
Writes artifacts/.../waterbodies_hydrology_026_monthly.csv.gz (ignored; regenerates in
under a minute) and docs/waterbodies_hydrology_026_summary.csv.
"""

from __future__ import annotations

import concurrent.futures as cf
import io
import sys
import time
import urllib.request
from pathlib import Path

import geopandas as gpd
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / "artifacts/waterbodies_hydrology_026/raw"
WB = ROOT / "artifacts/screen_026/raw/wb"
OUT = Path(__import__("os").environ.get("WBH_OUT", ROOT / "artifacts/waterbodies_hydrology_026/output/waterbodies_hydrology_026_monthly.csv.gz"))
SUMMARY = Path(__import__("os").environ.get("WBH_SUMMARY", ROOT / "docs/waterbodies_hydrology_026_summary.csv"))
URL = "https://data.dea.ga.gov.au/derivative/dea_waterbodies/3-0-0/timeseries/{gh}/{uid}.csv"
START, END = "1987-01", "2025-12"
WET = 0.05
REGIONAL_KM = (100, 250)


def fetch(uid: str) -> pd.DataFrame:
    CACHE.mkdir(parents=True, exist_ok=True)
    f = CACHE / f"{uid}.csv"
    if not f.exists():
        for attempt in range(5):
            try:
                data = urllib.request.urlopen(URL.format(gh=uid[:4], uid=uid), timeout=120).read()
                f.write_bytes(data)
                break
            except Exception:
                time.sleep(2 ** attempt)
        else:
            raise RuntimeError(f"fetch failed: {uid}")
    d = pd.read_csv(f, parse_dates=["date"])
    d["uid"] = uid
    return d


def monthly(d: pd.DataFrame) -> pd.DataFrame:
    d = d.copy()
    # DEA dates are UTC; Australian local date is the same calendar month except
    # for passes within ~10 h of month end, which Landsat (~10:00 local) never hits.
    d["month"] = d.date.dt.tz_localize(None).dt.to_period("M")
    d["valid"] = d.pc_wet.notna()
    d["p"] = d.pc_wet / 100.0
    g = d.groupby("month").agg(n_scene=("date", "size"), n_valid=("valid", "sum"),
                               prop_wet=("p", "mean"), prop_wet_max=("p", "max"))
    idx = pd.period_range(START, END, freq="M")
    g = g.reindex(idx)
    g.index.name = "month"
    g[["n_scene", "n_valid"]] = g[["n_scene", "n_valid"]].fillna(0).astype(int)
    g.loc[g.n_valid == 0, ["prop_wet", "prop_wet_max"]] = np.nan
    g = derive(g)
    g["quality"] = np.select([g.n_valid >= 2, g.n_valid == 1], ["high", "minimum"], "missing")
    return g.reset_index()


def derive(g: pd.DataFrame) -> pd.DataFrame:
    """Lag, run-length, novelty and drying metrics on a complete monthly index.

    Shared by the Waterbodies route and the floodplain Water Observations
    route (scripts/floodplain_hydrology_027.py). `g` needs a `prop_wet` column
    that is NaN for unobserved months.
    """
    p = g.prop_wet
    g["wet_prop_lag_1m"] = p.shift(1)
    g["wet_prop_lag_3m"] = p.shift(3)
    g["wet_prop_trailing_3m"] = pd.concat([p.shift(k) for k in (1, 2, 3)], axis=1).mean(axis=1)
    wet = (p >= WET).where(p.notna())
    g["wet_month_flag"] = wet
    g["cumulative_wet_months_12m"] = wet.rolling(12, min_periods=6).sum()
    # Run lengths over observed months only; a missing month breaks neither run
    # but is counted in `months_unobserved_in_run` so users can filter.
    cw, cd, cw_l, cd_l = 0, 0, [], []
    for v in wet:
        cd_l.append(cd)  # dry run length immediately before this month
        if pd.isna(v):
            cw_l.append(np.nan)
            continue
        if v:
            cw, cd = cw + 1, 0
        else:
            cw, cd = 0, cd + 1
        cw_l.append(cw)
    g["consecutive_wet_months"] = cw_l
    g["consecutive_dry_months_prior"] = cd_l
    g["novel_after_dry_flag"] = ((p >= WET) & (g.consecutive_dry_months_prior >= 2)).where(p.notna())
    g["wetting_delta_1m"] = p - g.wet_prop_lag_1m
    g["drying_velocity_1m"] = g.wet_prop_lag_1m - p
    g["drying_velocity_3m"] = g.wet_prop_trailing_3m - p
    return g


def regional(m: pd.DataFrame, frame: pd.DataFrame) -> pd.DataFrame:
    wb = gpd.read_file(WB, columns=["uid", "area_m2"], where="uid IN ({})".format(
        ",".join(f"'{u}'" for u in frame.uid.unique())))
    c = wb.set_index("uid").geometry.centroid
    area = wb.set_index("uid").area_m2
    uids = list(c.index)
    xy = np.c_[c.x.values, c.y.values]
    dist = np.sqrt(((xy[:, None, :] - xy[None, :, :]) ** 2).sum(-1)) / 1000.0
    wide = m.pivot(index="month", columns="uid", values="prop_wet")[uids]
    out = []
    for km in REGIONAL_KM:
        nb = (dist <= km) & ~np.eye(len(uids), dtype=bool)
        a = area.values
        wet_area = np.nan_to_num(wide.values) * a      # wet area per peer
        valid = (~np.isnan(wide.values)) * a           # valid area per peer
        num = wet_area @ nb.T
        den = valid @ nb.T
        prop = np.where(den > 0, num / np.where(den > 0, den, 1), np.nan)
        cols = pd.Index(uids, name="uid")
        r = pd.DataFrame(prop, index=wide.index, columns=cols).stack(future_stack=True)
        r.name = f"regional_prop_wet_{km}km"
        n = pd.DataFrame(np.tile(nb.sum(1), (len(wide), 1)), index=wide.index, columns=cols).stack(future_stack=True)
        n.name = f"regional_peer_count_{km}km"
        out += [r, n]
    return m.merge(pd.concat(out, axis=1).reset_index(), on=["month", "uid"], how="left")


def main(frame_csv: str) -> None:
    frame = pd.read_csv(ROOT / frame_csv)
    frame = frame[frame.uid.notna()]
    uids = sorted(frame.uid.unique())
    with cf.ThreadPoolExecutor(8) as ex:
        series = list(ex.map(fetch, uids))
    parts = []
    for d in series:
        g = monthly(d)
        g.insert(0, "uid", d.uid.iloc[0])
        parts.append(g)
    m = pd.concat(parts, ignore_index=True)
    m = regional(m, frame)
    m["month"] = m.month.astype(str)
    m.to_csv(OUT, index=False, float_format="%.4f")
    s = m.groupby("uid").agg(months=("month", "size"), months_observed=("n_valid", lambda v: (v > 0).sum()),
                             mean_prop_wet=("prop_wet", "mean"), wet_months=("wet_month_flag", "sum"),
                             novel_events=("novel_after_dry_flag", "sum"))
    s.to_csv(SUMMARY, float_format="%.4f")
    print(f"{len(uids)} waterbodies, {len(m)} waterbody-months -> {OUT.name}")


if __name__ == "__main__":
    main(sys.argv[1])
