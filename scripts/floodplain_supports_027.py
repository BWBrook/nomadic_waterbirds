"""Define the floodplain breeding-complex supports for the 1987-2025 extraction.

Two kinds of support, both from public sources:

- Ramsar: the official Ramsar polygon(s) from the DCCEEW Ramsar Wetlands
  service, dissolved per site.
- Aerial footprint: for major breeding complexes without a Ramsar boundary,
  the convex hull of the complex's aerial-survey wetland points (Kingsford et
  al., figshare 10.6084/m9.figshare.11853387.v3) buffered by 3 km. This is
  coarser than an official boundary and includes dry land, so wet area (m2)
  is the primary metric for these supports, not proportion wet.

Complexes were chosen by total aerial-survey nests and broods (see Decision
Memo 028). Writes the geometry to artifacts/floodplain_027/supports.geojson
(ignored) and the support table with geometry hashes to
docs/floodplain_supports_027.csv.
"""

from __future__ import annotations

import hashlib
import json
import urllib.parse
import urllib.request
from pathlib import Path

import geopandas as gpd
import pandas as pd
from shapely.geometry import shape

ROOT = Path(__file__).resolve().parents[1]
RAMSAR = "https://gis.environment.gov.au/gispubmap/rest/services/ogc_services/Ramsar_Wetlands/MapServer/0/query"
AWS = ROOT / "data/figshare/aws_1983_2019_1a.csv"
OUT_GEO = ROOT / "artifacts/floodplain_027/supports.geojson"
OUT_CSV = ROOT / "docs/floodplain_supports_027.csv"

RAMSAR_SITES = {  # support_id: REFCODE
    "fp_macquarie": 337, "fp_narran": 1291, "fp_gwydir": 993, "fp_kerang": 265,
    "fp_currawinya": 791, "fp_barmah": 262, "fp_central_murray_forests": 995,
    "fp_paroo_river": 1716, "fp_coorong_lower_lakes": 321, "fp_hattah": 264,
    "fp_riverland": 377, "fp_fivebough": 1224,
}
AERIAL_COMPLEXES = {  # support_id: aerial-survey 'Name' values
    "fp_lowbidgee": ["Lowbidgee", "Lowbidgee Floodplain", "Talpee Creek", "Caira Cutting Floodplain",
                     "Pollen Creek", "Nimming Creek", "Waugorah Creek"],
    "fp_booligal": ["Booligal", "Booligal wetlands"],
    "fp_lake_cowal": ["Lake Cowal"],
    "fp_lake_brewster": ["Lake Brewster"],
    "fp_paroo_overflow": ["Paroo Overflow Lakes"],
}
BUFFER_M = 3000
OUTLIER_M = 60_000


def ramsar(refcode: int) -> gpd.GeoDataFrame:
    q = urllib.parse.urlencode({"where": f"REFCODE={refcode}", "outFields": "RAMSAR_NAME,REFCODE",
                                "returnGeometry": "true", "outSR": 4326, "f": "geojson"})
    gj = json.load(urllib.request.urlopen(f"{RAMSAR}?{q}", timeout=120))
    g = gpd.GeoDataFrame.from_features(gj["features"], crs=4326).to_crs(3577)
    return g


def main() -> None:
    rows = []
    for sid, ref in RAMSAR_SITES.items():
        g = ramsar(ref)
        geom = g.geometry.make_valid().union_all()
        rows.append({"support_id": sid, "support_type": "ramsar", "name": g.RAMSAR_NAME.iloc[0],
                     "source": f"DCCEEW Ramsar Wetlands service REFCODE={ref}", "geometry": geom})
    aws = pd.read_csv(AWS, low_memory=False, usecols=["Name", "Latitude", "Longitude"]).dropna()
    for sid, names in AERIAL_COMPLEXES.items():
        p = aws[aws.Name.isin(names)].drop_duplicates(["Latitude", "Longitude"])
        pts = gpd.GeoSeries(gpd.points_from_xy(p.Longitude, p.Latitude), crs=4326).to_crs(3577)
        # Drop gross coordinate errors: points > OUTLIER_M from the complex's median point.
        med = gpd.points_from_xy([pts.x.median()], [pts.y.median()])[0]
        dropped = int((pts.distance(med) > OUTLIER_M).sum())
        pts = pts[pts.distance(med) <= OUTLIER_M]
        geom = pts.union_all().convex_hull.buffer(BUFFER_M)
        rows.append({"support_id": sid, "support_type": "aerial_footprint", "name": names[0],
                     "source": f"hull of {len(pts)} aerial-survey points ({dropped} outliers > {OUTLIER_M // 1000} km dropped) from names ({'; '.join(names)}) + {BUFFER_M} m",
                     "geometry": geom})
    gdf = gpd.GeoDataFrame(rows, crs=3577)
    gdf["area_km2"] = (gdf.area / 1e6).round(2)
    gdf["geometry_sha256"] = [hashlib.sha256(g.wkb).hexdigest() for g in gdf.geometry]
    OUT_GEO.parent.mkdir(parents=True, exist_ok=True)
    gdf.to_file(OUT_GEO, driver="GeoJSON")
    gdf.drop(columns="geometry").to_csv(OUT_CSV, index=False)
    print(gdf.drop(columns=["geometry", "geometry_sha256", "source"]).to_string())


if __name__ == "__main__":
    main()
