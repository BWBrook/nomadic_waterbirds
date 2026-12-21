"""October hydrology windows per unit-year (Design 031, section 4.2-4.4).

History ends with September because flight dates are not public. Uses only
quality-passing months (quality != "fail"). Calendar time is preserved: a
window's mean is over observed months, and its coverage (observed / calendar
months) is reported. A window with coverage below 0.5 is set missing.

Per unit-year:
- rel_*: wetness relative to the unit's own 1987-2025 99th-percentile wet
  area (wet area / P99), so lake masks and large floodplain hulls are
  comparable; abs_wet_km2_now keeps absolute extent.
- now: August-September maximum. Windows count back from September
  (lag 1 = September): w1_3 = Jul-Sep, w4_6 = Apr-Jun, w7_12 = Oct-Mar
  of the previous austral year, w13_24 = the 12 months before that.
- refill: now wet (rel >= 0.1) and the wet spell began within the last 6
  months after >= 6 consecutive observed-dry months; censored (NA) when the
  dry run reaches the start of the record or a gap > 3 months.
- sustained: wet in >= 10 of the 12 observed months to September (needs
  >= 10 observed).
- limb: "filling" if now - w4_6 >= +0.1, "drying" if <= -0.1, else "stable".
- regional_wet_frac_{100,250,750}: September regional wet / valid area.

The function `windows()` is reused by the simulation script.
Writes artifacts/hydro_windows_032/unit_year.parquet.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
LAKES = ROOT / "artifacts/lakes_031/output/lake_hydrology_031_monthly.csv.gz"
FLOOD = ROOT / "artifacts/floodplain_027/output/floodplain_hydrology_027_monthly.csv.gz"
REGIONAL = ROOT / "artifacts/regional_031/regional_monthly.csv.gz"
OUT = ROOT / "artifacts/hydro_windows_032/unit_year.parquet"
WET = 0.1  # relative wetness threshold for 'wet' (10% of the unit's P99 extent)
YEARS = range(1989, 2020)  # 24-month history needs 1987 onwards


def window_mean(r: pd.Series, end: pd.Period, k0: int, k1: int) -> tuple[float, float]:
    """Mean of observed months from lag k0 to k1 inclusive (lag 1 = `end`)."""
    idx = [end - (k - 1) for k in range(k0, k1 + 1)]
    v = r.reindex(idx)
    cov = v.notna().mean()
    return (float(v.mean()) if cov >= 0.5 else np.nan), float(cov)


def refill_state(r: pd.Series, end: pd.Period) -> tuple[float, float]:
    """(refill flag, months since wet onset); NA if censored."""
    hist = r.loc[:end]
    if hist.empty or pd.isna(hist.get(end)):
        return np.nan, np.nan
    obs = hist.dropna()
    wet = obs >= WET
    if not wet.iloc[-1]:
        return 0.0, np.nan
    # walk back through the current wet spell
    i = len(wet) - 1
    while i >= 0 and wet.iloc[i]:
        i -= 1
    if i < 0:
        return np.nan, np.nan  # wet since record start: censored
    onset = wet.index[i + 1]
    since = (end - onset).n
    # dry run before onset (observed months), broken by gaps > 3 months
    j, last = i, wet.index[i + 1]
    dry = 0
    while j >= 0 and not wet.iloc[j]:
        if (last - wet.index[j]).n > 4:
            break
        dry += 1
        last = wet.index[j]
        j -= 1
    censored = j < 0
    if dry >= 6 and since <= 6:
        return 1.0, float(since)
    if censored and dry < 6:
        return np.nan, float(since)
    return 0.0, float(since)


def windows(rel: pd.Series, year: int) -> dict:
    end = pd.Period(f"{year}-09", "M")
    out = {}
    now = rel.reindex([end - 1, end])
    out["now"] = float(now.max()) if now.notna().any() else np.nan
    for name, k0, k1 in (("w1_3", 1, 3), ("w4_6", 4, 6), ("w7_12", 7, 12), ("w13_24", 13, 24)):
        out[name], out[f"{name}_cov"] = window_mean(rel, end, k0, k1)
    last12 = rel.reindex([end - k for k in range(12)])
    out["sustained"] = float((last12 >= WET).sum() >= 10) if last12.notna().sum() >= 10 else np.nan
    out["refill"], out["months_since_onset"] = refill_state(rel, end)
    d = out["now"] - out["w4_6"] if pd.notna(out["now"]) and pd.notna(out["w4_6"]) else np.nan
    out["limb"] = np.nan if pd.isna(d) else ("filling" if d >= 0.1 else "drying" if d <= -0.1 else "stable")
    return out


def load_monthly() -> pd.DataFrame:
    cols = ["support_id", "month", "quality", "current_wet_area_m2"]
    m = pd.concat([pd.read_csv(LAKES, usecols=cols).assign(unit_type="lake"),
                   pd.read_csv(FLOOD, usecols=cols).assign(unit_type="complex")], ignore_index=True)
    m.loc[m.quality == "fail", "current_wet_area_m2"] = np.nan
    p99 = m.groupby("support_id").current_wet_area_m2.quantile(0.99)
    m["rel"] = np.clip(m.current_wet_area_m2 / m.support_id.map(p99).replace(0, np.nan), 0, 1)
    m["t"] = pd.PeriodIndex(m.month, freq="M")
    return m, p99


def main() -> None:
    m, p99 = load_monthly()
    reg = pd.read_csv(REGIONAL)
    reg = reg[reg.month.str.endswith("-09")]
    reg["frac"] = reg.regional_wet_km2 / reg.regional_valid_km2.replace(0, np.nan)
    reg = reg.pivot_table(index=["support_id", "month"], columns="radius_km", values="frac")
    reg.columns = [f"regional_wet_frac_{c}" for c in reg.columns]
    reg = reg.reset_index()
    reg["year"] = reg.month.str[:4].astype(int)
    rows = []
    for (sid, utype), g in m.groupby(["support_id", "unit_type"]):
        rel = g.set_index("t").rel.sort_index()
        absa = g.set_index("t").current_wet_area_m2.sort_index()
        for y in YEARS:
            r = {"unit_id": sid, "unit_type": utype, "year": y, **windows(rel, y)}
            e = pd.Period(f"{y}-09", "M")
            a = absa.reindex([e - 1, e])
            r["abs_wet_km2_now"] = float(a.max()) / 1e6 if a.notna().any() else np.nan
            r["p99_wet_km2"] = float(p99.get(sid, np.nan)) / 1e6
            rows.append(r)
    u = pd.DataFrame(rows).merge(reg.drop(columns="month").rename(columns={"support_id": "unit_id"}),
                                 on=["unit_id", "year"], how="left")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    u.to_parquet(OUT)
    print(u.describe(include="all").T[["count", "mean"]].to_string())


if __name__ == "__main__":
    main()
