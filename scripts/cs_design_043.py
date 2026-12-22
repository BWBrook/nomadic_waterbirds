"""Survey design tables for the citizen-science replication (stage 043).

Reads survey metadata and satellite wetness only. It does NOT read any
citizen-science species or detection data, so the plan in
docs/prespec_cs_043.md could be fixed before outcomes were seen.

History mirrors docs/aerial_history_040.md using satellite wetness, relative to
each lake's own 99th percentile: `now` is the wettest reading this month or
last; `prev` is the mean 11-13 months earlier. Refilled = now >= 0.1 and
prev <= 0.05. Sustained = now >= 0.1 and prev >= 0.5.

Writes artifacts/cs_043/design.csv (surveys) and aerial_sat.csv (the same
history definition at each lake's October aerial visit).
"""
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "artifacts/cs_043"


def wetness() -> tuple[pd.DataFrame, pd.DataFrame]:
    m = pd.read_csv(ROOT / "artifacts/lakes_031/output/lake_hydrology_031_monthly.csv.gz",
                    usecols=["support_id", "month", "quality", "current_wet_area_m2"])
    m.loc[m.quality == "fail", "current_wet_area_m2"] = np.nan
    p99 = m.groupby("support_id").current_wet_area_m2.quantile(0.99).replace(0, np.nan)
    m["rel"] = np.clip(m.current_wet_area_m2 / m.support_id.map(p99), 0, 1)
    w = m.pivot(index="month", columns="support_id", values="rel").sort_index()
    w.index = pd.PeriodIndex(w.index, freq="M")
    return history(w)


def history(w: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """(now, prev) from a complete month x lake table of relative wetness."""
    return w.rolling(2, min_periods=1).max(), w.rolling(3, min_periods=1).mean().shift(11)


def attach(d: pd.DataFrame, now: pd.DataFrame, prev: pd.DataFrame) -> pd.DataFrame:
    d = d.copy()
    for name, t in (("now", now), ("prev", prev)):
        s = t.stack()
        d[name] = s.reindex(pd.MultiIndex.from_arrays([d.m, d.uid])).to_numpy()
    wet = d.now >= 0.1
    d["state"] = np.select([wet & (d.prev <= 0.05), wet & (d.prev >= 0.5)], ["refilled", "sustained"], "other")
    return d


def surveys() -> pd.DataFrame:
    e = pd.read_parquet(ROOT / "artifacts/bird_events_029/events.parquet",
                        columns=["event_id", "dataset", "protocol", "observers", "observer_id", "date", "list_length",
                                 "n_waterbird_species", "duplicate_of", "lake_unit", "lake_dist_m"])
    units = set(pd.read_csv(ROOT / "docs/frame_031_units.csv").uid)
    e = e[e.duplicate_of.isna() & e.lake_unit.isin(units)].rename(columns={"lake_unit": "uid"})
    e["source"] = np.select([e.dataset == "eod", e.protocol.isin(["2ha, 20 minute search", "500m area search"])],
                            ["ebird", "birdata"], "drop")
    e = e[(e.source == "birdata") | ((e.source == "ebird") & (e.list_length >= 5))]
    e["land_species"] = (e.list_length - e.n_waterbird_species).clip(lower=0)
    e["m"] = e.date.dt.to_period("M")
    return e.drop(columns=["duplicate_of", "dataset", "n_waterbird_species"])


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    now, prev = wetness()
    d = attach(surveys(), now, prev)
    d = d[d.state != "other"]
    d.to_csv(OUT / "design.csv", index=False)
    a = pd.read_csv(ROOT / "docs/frame_031_visits.csv", usecols=["uid", "year"])
    a["m"] = pd.PeriodIndex(a.year.astype(str) + "-10", freq="M")
    attach(a, now, prev).query("state != 'other'").drop(columns="m").to_csv(OUT / "aerial_sat.csv", index=False)
    x = d[d.lake_dist_m <= 200]
    for s, z in x.groupby("source"):
        r, q = z[z.state == "refilled"], z[z.state == "sustained"]
        lo, hi = max(r.now.quantile(.05), q.now.quantile(.05)), min(r.now.quantile(.95), q.now.quantile(.95))
        o = z[z.now.between(lo, hi)]
        print(s, "refilled", len(r), "sustained", len(q), "| lakes", r.uid.nunique(), q.uid.nunique(),
              "| share of refilled at top lake", round(r.uid.value_counts(normalize=True).iloc[0], 2),
              f"| overlap {lo:.2f}-{hi:.2f}:", o.state.value_counts().to_dict(), "lakes", o.groupby("state").uid.nunique().to_dict())
