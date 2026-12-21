"""Check DEA Waterbodies wetness against the aerial surveys' 'Percent_full'.

Aerial observers estimate each wetland's percent full in October. If the
Waterbodies series tracks real inundation, October (and Sept-Nov max)
proportion wet should rank-correlate with it across wetland-years.
Writes docs/hydrology_vs_aerial_026.csv (per-wetland correlations) and prints
the pooled result.
"""
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
aws = pd.read_csv(ROOT / "data/figshare/aws_1983_2019_1a.csv", low_memory=False)
frame = pd.read_csv(ROOT / "docs/wetland_frame_026.csv")
hyd = pd.read_csv(ROOT / "artifacts/waterbodies_hydrology_026/output/waterbodies_hydrology_026_monthly.csv.gz")

pf = (aws.groupby(["Wetland ID", "Year"]).Percent_full.max().reset_index()
      .rename(columns={"Wetland ID": "aws_wetland_id", "Year": "year"}))
pf = pf.merge(frame[["aws_wetland_id", "uid"]], on="aws_wetland_id")
hyd["year"] = hyd.month.str[:4].astype(int)
hyd["mm"] = hyd.month.str[5:7].astype(int)
oct_ = hyd[hyd.mm == 10][["uid", "year", "prop_wet"]].rename(columns={"prop_wet": "wb_oct"})
son = (hyd[hyd.mm.isin([9, 10, 11])].groupby(["uid", "year"]).prop_wet_max.max()
       .rename("wb_son_max").reset_index())
j = pf.merge(oct_, on=["uid", "year"], how="left").merge(son, on=["uid", "year"], how="left")
j = j[j.Percent_full.notna()]
both = j.dropna(subset=["wb_son_max"])
rho = both[["Percent_full", "wb_son_max"]].corr(method="spearman").iloc[0, 1]
rho_oct = j.dropna(subset=["wb_oct"])[["Percent_full", "wb_oct"]].corr(method="spearman").iloc[0, 1]
dry = both.Percent_full == 0
print(f"wetland-years with aerial percent full: {len(j)}; with Sep-Nov Waterbodies data: {len(both)}")
print(f"Spearman rho, percent full vs Sep-Nov max prop wet: {rho:.3f}; vs October mean: {rho_oct:.3f}")
print(f"aerial 'empty' (0%) years: {dry.sum()}; of these Waterbodies max wet >= 0.05: {(both[dry].wb_son_max >= 0.05).sum()}")
print(f"aerial >= 50% full: {(both.Percent_full >= 50).sum()}; of these Waterbodies max wet < 0.05: {((both.Percent_full >= 50) & (both.wb_son_max < 0.05)).sum()}")
per = both.groupby("aws_wetland_id").apply(
    lambda g: pd.Series({"n": len(g), "rho": g[["Percent_full", "wb_son_max"]].corr(method="spearman").iloc[0, 1]
                         if len(g) >= 5 else np.nan}), include_groups=False)
per.to_csv(ROOT / "docs/hydrology_vs_aerial_026.csv", float_format="%.3f")
print(per.rho.describe().round(3).to_string())
