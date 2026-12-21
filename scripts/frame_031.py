"""Rebuild the primary survey frame (Design 031, section 3).

- EAWS only (bands 1-10), 1987-2019; MDB and the 2008 national survey are
  excluded from the primary frame.
- Candidate aerial wetlands: EAWS wetlands surveyed in >= 10 years and matched
  to a DEA Waterbodies polygon (docs/wetland_frame_screen_026.csv).
- Exclusions: river, creek, lock, canal, drain and channel names; aerial area 0;
  polygon area outside 0.1-10x the aerial area; negative satellite-vs-aerial
  wetness correlation (docs/hydrology_vs_aerial_026.csv).
- One unit per Waterbodies polygon: aerial IDs that share a polygon are merged.
- Wetland class from names: reservoir_dam, treatment_pond, saline, coastal
  (estuary, inlet, lagoon or lake within 10 km of the coast at lon > 150 or lat
  < -37.5), natural (otherwise).
- Visit register: one row per unit-year with the number of aerial IDs surveyed,
  whether any birds were recorded, and the sampled fraction
  (Survey_Wetland_Area / Wetland_Area, capped at 1) where both are present.

Writes docs/frame_031_units.csv, docs/frame_031_visits.csv and
artifacts/frame_031/lake_units.geojson (support_id = uid; ignored).
"""

from __future__ import annotations

from pathlib import Path

import geopandas as gpd
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
AWS = ROOT / "data/figshare/aws_1983_2019_1a.csv"
SCREEN = ROOT / "docs/wetland_frame_screen_026.csv"
RHO = ROOT / "docs/hydrology_vs_aerial_026.csv"
WB = ROOT / "artifacts/screen_026/raw/wb"
LINEAR = r"River|Creek|Lock|Canal|Drain|Channel|Anabranch|Unnamed"
CLASS_RULES = [
    ("treatment_pond", r"Sewage|Treatment|Ponds?\b|Works"),
    ("reservoir_dam", r"Dam\b|Reservoir|Weir|Storage|Mine|Basin|Jindabyne|Dartmouth|Eildon|Hume|Burrendong|Mokoan"),
    ("saline", r"\bsalt\b|Saline|Salt\b|Tyrrell|Lock Iel"),
    ("coastal", r"Estuary|Inlet|Lagoon|Broadwater|Coorong|Murray Mouth|Lake Illawarra|Lake Illawara"),
]


def main() -> None:
    aws = pd.read_csv(AWS, low_memory=False).rename(columns={"Wetland ID": "aws_id"})
    aws = aws[(aws.Program == "EAWS") & aws.Year.between(1987, 2019) & (aws.Band > 0)]
    scr = pd.read_csv(SCREEN)
    scr = scr[scr.program.str.contains("EAWS") & (scr.aws_years >= 10) & scr.uid.notna()].copy()
    rho = pd.read_csv(RHO).rename(columns={"aws_wetland_id": "aws_wetland_id"})
    scr = scr.merge(rho, on="aws_wetland_id", how="left")
    reasons = pd.Series("", index=scr.index)
    reasons[scr.locality.fillna("").str.contains(LINEAR)] += "linear_or_generic;"
    reasons[scr.aws_area_ha.fillna(0) <= 0] += "aerial_area_zero;"
    reasons[~scr.area_ratio.between(0.1, 10)] += "area_mismatch;"
    reasons[scr.rho < 0] += "negative_wetness_agreement;"
    scr["exclusion"] = reasons.str.rstrip(";")
    keep = scr[scr.exclusion == ""]
    units = keep.groupby("uid").agg(
        names=("locality", lambda s: "; ".join(sorted(set(s.dropna().astype(str))))),
        aws_ids=("aws_wetland_id", lambda s: ";".join(str(int(x)) for x in sorted(s))),
        n_aws_ids=("aws_wetland_id", "nunique"), aws_area_ha=("aws_area_ha", "sum"),
        wb_area_m2=("area_m2", "first"), lat=("lat", "median"), lon=("lon", "median"),
        rho_wetness=("rho", "median")).reset_index()
    cls = pd.Series("natural", index=units.index)
    for name, pat in reversed(CLASS_RULES):
        cls[units.names.str.contains(pat, case=False, regex=True)] = name
    units["wetland_class"] = cls
    bands = aws.groupby("aws_id").Band.agg(lambda s: s.mode().iloc[0])
    units["band"] = units.aws_ids.map(lambda s: int(bands.get(int(s.split(";")[0]), -1)))
    # visit register
    idmap = {int(a): u for u, ids in zip(units.uid, units.aws_ids) for a in ids.split(";")}
    a = aws[aws.aws_id.isin(idmap)].copy()
    a["uid"] = a.aws_id.map(idmap)
    a["birds"] = a.Common_name != "Zero Count"
    vis = a.groupby(["uid", "Year"]).agg(
        aws_ids_surveyed=("aws_id", "nunique"), any_birds=("birds", "any"),
        replicates=("Replicate", "nunique"), wetland_area_ha=("Wetland_Area", "max"),
        survey_area_ha=("Survey_Wetland_Area", "max"), percent_full=("Percent_full", "max")).reset_index()
    vis["sampled_fraction"] = np.clip(vis.survey_area_ha / vis.wetland_area_ha.replace(0, np.nan), 0, 1)
    vis = vis.merge(units[["uid", "n_aws_ids"]], on="uid")
    vis["complete_subunits"] = vis.aws_ids_surveyed == vis.n_aws_ids
    units.to_csv(ROOT / "docs/frame_031_units.csv", index=False)
    vis.rename(columns={"Year": "year"}).to_csv(ROOT / "docs/frame_031_visits.csv", index=False)
    scr[scr.exclusion != ""][["aws_wetland_id", "locality", "subunit", "uid", "exclusion"]].to_csv(
        ROOT / "docs/frame_031_exclusions.csv", index=False)
    wb = gpd.read_file(WB, columns=["uid"], where="uid IN ({})".format(",".join(f"'{u}'" for u in units.uid)))
    wb = wb.rename(columns={"uid": "support_id"})
    wb["geometry"] = wb.geometry.make_valid()
    out = ROOT / "artifacts/frame_031/lake_units.geojson"
    out.parent.mkdir(parents=True, exist_ok=True)
    wb.to_file(out, driver="GeoJSON")
    print(f"candidates {len(scr)}, excluded {int((scr.exclusion != '').sum())}, units {len(units)}, "
          f"unit-years {len(vis)}")
    print(units.wetland_class.value_counts().to_string())
    print(scr.exclusion.str.split(";").explode().value_counts().to_string())
    print(vis.sampled_fraction.describe().round(2).to_dict(), "complete subunits", vis.complete_subunits.mean().round(3))
    print("bands", units.band.value_counts().sort_index().to_dict())


if __name__ == "__main__":
    main()
