"""Aerial-survey wetland-year table joined to hydrology (Design 030, section 3).

Units
- lake: a frame DEA Waterbodies polygon (docs/wetland_frame_026.csv). Aerial
  wetland IDs that share a polygon are summed.
- complex: a floodplain breeding support (Memo 028). All aerial wetland IDs
  whose point lies inside the support (or within 1 km) are summed, and the
  number of aerial subunits surveyed that year is kept as an effort covariate.

A unit-year is "surveyed" when any aerial row exists for it, including the
explicit "Zero Count" rows. Every species in the analysis list then gets a
row: count 0 if the species was not recorded.

Hydrology at survey time (October of year y), from quality-passing months:
- wet_now: max proportion wet over Sep-Oct; wet_area_now_km2 likewise
- lag_k (k = 0..24): monthly proportion wet k months before October
- wet_months_12: wet months in the 12 months to October
- dry_run_before_wet: if October is wet, the length of the dry run that ended
  at the start of the current wet spell (0 if wet throughout the last 12
  months); missing if October is not wet
- drying_3m: proportion wet 3 months before minus now
- regional_wet_250: area-weighted proportion wet of frame Waterbodies peers
  within 250 km in October (excluding the unit itself)

Outputs (ignored): artifacts/aerial_031/aerial_unit_year.parquet (unit-year
covariates) and aerial_counts.parquet (unit-year-species counts).
Committed: docs/aerial_table_031_summary.md.
"""

from __future__ import annotations

from pathlib import Path

import geopandas as gpd
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
AWS = ROOT / "data/figshare/aws_1983_2019_1a.csv"
FRAME = ROOT / "docs/wetland_frame_026.csv"
WB = ROOT / "artifacts/screen_026/raw/wb"
FLOOD = ROOT / "artifacts/floodplain_027/supports.geojson"
HYD_WB = ROOT / "artifacts/waterbodies_hydrology_026/output/waterbodies_hydrology_026_monthly.csv.gz"
HYD_FP = ROOT / "artifacts/floodplain_027/output/floodplain_hydrology_027_monthly.csv.gz"
OUT = ROOT / "artifacts/aerial_031"
SUMMARY = ROOT / "docs/aerial_table_031_summary.md"
YEARS = (1987, 2019)
MIN_DETECTIONS = 100  # species kept if detected in >= this many unit-years
NON_SPECIES = ("Zero Count", "sp.", "Unidentified", "Small waders", "Large waders", "Small grebes")
LAGS = 24


def load_aws() -> pd.DataFrame:
    d = pd.read_csv(AWS, low_memory=False)
    d = d[d.Year.between(*YEARS)].rename(columns={"Wetland ID": "aws_id"})
    return d


def unit_map(d: pd.DataFrame) -> pd.DataFrame:
    """aws_id -> unit_id for lake and complex units (an aws_id may map to both)."""
    frame = pd.read_csv(FRAME)
    lake = frame[["aws_wetland_id", "uid"]].rename(columns={"aws_wetland_id": "aws_id", "uid": "unit_id"})
    lake["unit_type"] = "lake"
    pts = (d.groupby("aws_id")[["Latitude", "Longitude"]].median().dropna().reset_index())
    g = gpd.GeoDataFrame(pts, geometry=gpd.points_from_xy(pts.Longitude, pts.Latitude), crs=4326).to_crs(3577)
    fp = gpd.read_file(FLOOD)[["support_id", "geometry"]]
    j = gpd.sjoin(g.assign(geometry=g.buffer(1000)), fp, predicate="intersects")
    comp = j[["aws_id", "support_id"]].rename(columns={"support_id": "unit_id"})
    comp["unit_type"] = "complex"
    return pd.concat([lake, comp], ignore_index=True).drop_duplicates()


def hydro_features(m: pd.DataFrame, key: str, area_col: str | None) -> pd.DataFrame:
    """Per unit-year October features from a monthly table (month as YYYY-MM)."""
    m = m.copy()
    m["p"] = m.prop_wet.where(m.quality != "fail") if "quality" in m else m.prop_wet
    if "quality" in m and m.quality.isin(["missing"]).any():
        m.loc[m.quality == "missing", "p"] = np.nan
    m["t"] = pd.PeriodIndex(m.month, freq="M")
    out = []
    for u, g in m.groupby(key):
        g = g.set_index("t").sort_index()
        p = g.p
        area = g[area_col] if area_col else None
        for y in range(YEARS[0], YEARS[1] + 1):
            oct_ = pd.Period(f"{y}-10", "M")
            if oct_ not in p.index:
                continue
            r = {key: u, "year": y}
            so = p.loc[pd.Period(f"{y}-09", "M"):oct_]
            r["wet_now"] = so.max()
            if area is not None:
                r["wet_area_now_km2"] = area.loc[pd.Period(f"{y}-09", "M"):oct_].max() / 1e6
            for k in range(LAGS + 1):
                t = oct_ - k
                r[f"lag_{k}"] = p.get(t, np.nan)
            last12 = p.loc[oct_ - 11:oct_]
            r["wet_months_12"] = (last12 >= 0.05).sum() if last12.notna().sum() >= 6 else np.nan
            r["obs_months_12"] = int(last12.notna().sum())
            # dry run preceding the current wet spell
            if pd.notna(r["wet_now"]) and r["wet_now"] >= 0.05:
                hist = p.loc[:oct_].dropna()[::-1]
                flags = (hist >= 0.05).values
                i = 0
                while i < len(flags) and flags[i]:
                    i += 1
                j = i
                while j < len(flags) and not flags[j]:
                    j += 1
                # count calendar months spanned by the dry run, not observations
                if i < len(flags):
                    t_start, t_end = hist.index[min(j, len(flags)) - 1], hist.index[i]
                    r["dry_run_before_wet"] = (t_end - t_start).n + 1
                else:
                    r["dry_run_before_wet"] = 0
                r["wet_spell_months"] = (hist.index[0] - hist.index[i - 1]).n + 1 if i > 0 else 0
            else:
                r["dry_run_before_wet"] = np.nan
                r["wet_spell_months"] = 0
            r["drying_3m"] = p.get(oct_ - 3, np.nan) - p.get(oct_, np.nan)
            out.append(r)
    return pd.DataFrame(out)


def regional(units: pd.DataFrame, wbm: pd.DataFrame) -> pd.DataFrame:
    """Area-weighted October proportion wet of frame Waterbodies within 250 km of each unit."""
    frame_uids = pd.read_csv(FRAME).uid.unique()
    wb = gpd.read_file(WB, columns=["uid", "area_m2"],
                       where="uid IN ({})".format(",".join(f"'{u}'" for u in frame_uids)))
    wbc = wb.set_index("uid")
    cen = wbc.geometry.centroid
    fp = gpd.read_file(FLOOD).set_index("support_id")
    ucen = pd.concat([cen.rename("g"), fp.geometry.centroid.rename("g")])
    octs = wbm[wbm.month.str.endswith("-10")].pivot(index="month", columns="uid", values="prop_wet")
    octs = octs[[u for u in wbc.index if u in octs.columns]]
    a = wbc.area_m2.loc[octs.columns].values
    xy = np.c_[cen.loc[octs.columns].x, cen.loc[octs.columns].y]
    rows = []
    for u in units.unit_id.unique():
        c = ucen.loc[u]
        d = np.hypot(xy[:, 0] - c.x, xy[:, 1] - c.y) / 1000
        nb = (d <= 250) & (octs.columns != u)
        v = octs.values[:, nb]
        w = np.where(np.isnan(v), 0, a[nb])
        num = (np.nan_to_num(v) * w).sum(1)
        den = w.sum(1)
        for mo, n, dd in zip(octs.index, num, den):
            rows.append({"unit_id": u, "year": int(mo[:4]), "regional_wet_250": n / dd if dd > 0 else np.nan,
                         "regional_peers_250": int(nb.sum())})
    return pd.DataFrame(rows)


def main() -> None:
    d = load_aws()
    um = unit_map(d)
    d = d.merge(um, on="aws_id")
    is_sp = ~d.Common_name.str.contains("|".join(NON_SPECIES), regex=True, na=True)
    # unit-year attributes
    uy = d.groupby(["unit_type", "unit_id", "Year"]).agg(
        program=("Program", lambda s: "/".join(sorted(set(s)))), band=("Band", "max"),
        n_subunits=("aws_id", "nunique"), aerial_wetland_area_ha=("Wetland_Area", "max"),
        aerial_percent_full=("Percent_full", "max")).reset_index().rename(columns={"Year": "year"})
    sp = d[is_sp]
    det = sp.groupby(["Common_name", "Functional_group"]).apply(
        lambda g: g.groupby(["unit_id", "Year"]).ngroups, include_groups=False).rename("unit_years")
    keep = det[det >= MIN_DETECTIONS].reset_index()
    counts = (sp.groupby(["unit_type", "unit_id", "Year", "Common_name"])
              .agg(count=("Sum_of_count", "sum"), nests=("Sum_of_nests", "sum"), broods=("Sum_of_broods", "sum"))
              .reset_index().rename(columns={"Year": "year", "Common_name": "species"}))
    grid = uy[["unit_type", "unit_id", "year"]].merge(keep.rename(columns={"Common_name": "species",
                                                                         "Functional_group": "guild"}), how="cross")
    grid = grid.merge(counts, on=["unit_type", "unit_id", "year", "species"], how="left")
    grid[["count", "nests", "broods"]] = grid[["count", "nests", "broods"]].fillna(0).astype(int)
    # hydrology
    wbm = pd.read_csv(HYD_WB)
    fpm = pd.read_csv(HYD_FP)
    hl = hydro_features(wbm.assign(quality=np.where(wbm.n_valid > 0, "ok", "missing")), "uid", None)
    hl = hl.rename(columns={"uid": "unit_id"})
    hc = hydro_features(fpm, "support_id", "current_wet_area_m2").rename(columns={"support_id": "unit_id"})
    hyd = pd.concat([hl, hc], ignore_index=True)
    reg = regional(uy, wbm)
    uy = uy.merge(hyd, on=["unit_id", "year"], how="left").merge(reg, on=["unit_id", "year"], how="left")
    OUT.mkdir(parents=True, exist_ok=True)
    uy.to_parquet(OUT / "aerial_unit_year.parquet")
    grid.to_parquet(OUT / "aerial_counts.parquet")
    # summary
    L = ["# Aerial Wetland-Year Table (Stage 031)", "",
         "Built by `scripts/aerial_table_031.py` from the 1983-2019 aerial survey release "
         "(figshare 10.6084/m9.figshare.11853387.v3), years 1987-2019.", "",
         "| Unit type | Units | Unit-years | With October hydrology | With regional wetness |",
         "| --- | ---: | ---: | ---: | ---: |"]
    for t, g in uy.groupby("unit_type"):
        L.append(f"| {t} | {g.unit_id.nunique()} | {len(g):,} | {g.wet_now.notna().sum():,} | "
                 f"{g.regional_wet_250.notna().sum():,} |")
    both = uy.dropna(subset=["wet_now", "aerial_percent_full"])
    rho = both[["wet_now", "aerial_percent_full"]].corr(method="spearman").iloc[0, 1]
    L += ["", f"Species kept (detected in >= {MIN_DETECTIONS} unit-years): {len(keep)}; "
          f"rows in the unit-year-species table: {len(grid):,}.", "",
          f"Check: Spearman correlation of satellite Sep-Oct wetness with aerial percent full "
          f"over {len(both):,} unit-years = {rho:.2f}.", "",
          "| Guild | Species | Unit-years with detection | Breeding unit-years |", "| --- | ---: | ---: | ---: |"]
    for gname, g in grid.groupby("guild"):
        L.append(f"| {gname} | {g.species.nunique()} | {(g['count'] > 0).sum():,} | "
                 f"{((g.nests + g.broods) > 0).sum():,} |")
    SUMMARY.write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
