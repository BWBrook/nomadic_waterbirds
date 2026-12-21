"""Drainage division and river region for each analysis unit.

Source: BoM Geofabric Hydrology Reporting Regions V2.1 (CC BY 3.0 AU;
data.gov.au dataset 0c6c30e7), layers AWRADrainageDivision and RiverRegion.
Used for region-specific trends (Design 031, section 5.1) and
leave-catchment-out validation folds (section 7). The trend region groups
divisions as mdb, lake_eyre (incl. Bulloo), coastal, and other.
Writes docs/unit_regions_032.csv.
"""
from pathlib import Path

import geopandas as gpd
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
GDB = ROOT / "artifacts/regions_032/hr/HR_Regions_GDB_V2_1/HR_Regions.gdb"
units = pd.concat([gpd.read_file(ROOT / "artifacts/frame_031/lake_units.geojson").assign(unit_type="lake"),
                   gpd.read_file(ROOT / "artifacts/floodplain_027/supports.geojson")[["support_id", "geometry"]]
                   .assign(unit_type="complex")], ignore_index=True)
pts = units.set_geometry(units.geometry.representative_point())
out = pts[["support_id", "unit_type"]].copy()
for layer, col, name in (("AWRADrainageDivision", "division", "Division"),
                         ("RiverRegion", "river_region", "RivRegName")):
    g = gpd.read_file(GDB, layer=layer).to_crs(3577)
    j = gpd.sjoin_nearest(pts[["support_id", "geometry"]], g[[name, "geometry"]], how="left", max_distance=50_000)
    out[col] = j.drop_duplicates("support_id").set_index("support_id")[name].reindex(out.support_id).values


def trend_region(d: str) -> str:
    d = str(d)
    if "Murray" in d:
        return "mdb"
    if "Lake Eyre" in d or "Bulloo" in d:
        return "lake_eyre"
    if "Coast" in d or "Tasmania" in d:
        return "coastal"
    return "other"


out["trend_region"] = out.division.map(trend_region)
out.to_csv(ROOT / "docs/unit_regions_032.csv", index=False)
print(out.division.value_counts().to_string()); print(out.trend_region.value_counts().to_string())
print("river regions:", out.river_region.nunique(), " missing:", out.division.isna().sum())
