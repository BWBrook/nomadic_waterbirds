"""Screen a wider wetland frame from the aerial surveys and DEA Waterbodies.

Inputs (all public):
- Australian Aerial Waterbird Survey Database 1983-2019 (Kingsford, Porter &
  Brandis; figshare doi 10.6084/m9.figshare.11853387.v3, file
  "UNSW Aerial Survey Waterbirds 1983-2019 1a.csv", saved to
  data/figshare/aws_1983_2019_1a.csv, sha256 4806de3c...d0). It is richer than
  the GBIF copy (10.15468/dl.hmuh4g): wetland IDs, explicit zero counts, nests,
  broods, wetland area and percent full.
- DEA Waterbodies v3 polygons (artifacts/screen_026/raw/wb/, from
  dea-public-data derivative/dea_waterbodies/3-0-0/shapefile/)
- GBIF occurrence API counts of Birdata protocol surveys and EOD eBird
  checklists per candidate wetland (counts only; no records are stored)

Output: docs/wetland_frame_screen_026.csv and a short report.

Run: uv run --with geopandas --with pyogrio --with pandas python -I \
        scripts/wetland_frame_screen_026.py
"""

from __future__ import annotations

import json
import time
import urllib.parse
import urllib.request
from pathlib import Path

import geopandas as gpd
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
AWS = ROOT / "data/figshare/aws_1983_2019_1a.csv"
WB = ROOT / "artifacts/screen_026/raw/wb"
OUT = ROOT / "docs/wetland_frame_screen_026.csv"
CACHE = ROOT / "artifacts/screen_026/gbif_counts_cache.json"

BIRDATA = "4bf1cca8-832c-4891-9e17-7e7a65b7cc81"
EOD = "4fa7b334-ce0d-4e88-aaae-2e0c138d049e"
PROTOCOLS = ["2ha, 20 minute search", "500m area search", "5km area search"]
MIN_AWS_YEARS = 10       # EAWS band wetlands
MIN_MDB_YEARS = 5        # MDB major-wetland program (surveyed since ~2010)
MATCH_M = 1000          # max point-to-polygon distance for a waterbody match
BIRD_BUFFER_M = 1000    # buffer around the waterbody for counting bird surveys
CS_YEARS = "2010,2024"
LINEAR = ("River", "Creek", "Unnamed", "Channel", "Anabranch")


def aws_wetlands() -> pd.DataFrame:
    d = pd.read_csv(AWS, low_memory=False)
    d = d[d.Latitude.notna()]
    g = d.groupby("Wetland ID").agg(
        locality=("Name", "first"), subunit=("Subnumber", "first"),
        program=("Program", lambda s: "/".join(sorted(set(s)))),
        aws_years=("Year", "nunique"), aws_first=("Year", "min"), aws_last=("Year", "max"),
        lat=("Latitude", "median"), lon=("Longitude", "median"),
        coord_variants=("Latitude", lambda s: s.round(3).nunique()),
        aws_area_ha=("Wetland_Area", "median"),
        aws_birds=("Sum_of_count", "sum"), aws_nests=("Sum_of_nests", "sum"),
        aws_broods=("Sum_of_broods", "sum")).reset_index().rename(columns={"Wetland ID": "aws_wetland_id"})
    g["linear_or_generic"] = g.locality.fillna("").str.contains("|".join(LINEAR))
    return g


def match_waterbodies(w: pd.DataFrame) -> gpd.GeoDataFrame:
    pts = gpd.GeoDataFrame(w, geometry=gpd.points_from_xy(w.lon, w.lat), crs=4326).to_crs(3577)
    xmin, ymin, xmax, ymax = pts.total_bounds
    wb = gpd.read_file(WB, bbox=(xmin - 5e3, ymin - 5e3, xmax + 5e3, ymax + 5e3),
                       columns=["uid", "area_m2", "timeseries"])
    wb["geometry"] = wb.geometry.make_valid()
    # Candidate polygons within MATCH_M of each point; keep the nearest (0 if inside).
    near = gpd.sjoin(pts.assign(geometry=pts.buffer(MATCH_M)), wb, how="left", predicate="intersects")
    pt_geom = pts.geometry
    near["wb_dist_m"] = [pt_geom.loc[i].distance(wb.geometry.loc[k]) if pd.notna(k) else float("nan")
                         for i, k in zip(near.index, near.index_right)]
    j = near.assign(geometry=pt_geom.loc[near.index].values)
    j = j.sort_values("wb_dist_m").drop_duplicates("aws_wetland_id").copy()
    j["area_ratio"] = j.area_m2 / 1e4 / j.aws_area_ha.where(j.aws_area_ha > 0)
    geom = wb.set_index("uid").geometry
    j["wb_geom"] = j.uid.map(geom)
    return j


def gbif_count(params: dict, cache: dict) -> int:
    key = json.dumps(params, sort_keys=True)
    if key not in cache:
        url = "https://api.gbif.org/v1/occurrence/search?" + urllib.parse.urlencode(params, doseq=True)
        for attempt in range(5):
            try:
                r = json.load(urllib.request.urlopen(url, timeout=90))
                break
            except Exception:
                time.sleep(2 ** attempt)
        else:
            return -1
        if "facet" in params:
            cache[key] = len(r["facets"][0]["counts"]) if r.get("facets") else 0
        else:
            cache[key] = r["count"]
    return cache[key]


def bird_effort(j: gpd.GeoDataFrame) -> pd.DataFrame:
    cache = json.loads(CACHE.read_text()) if CACHE.exists() else {}
    rows = []
    for _, r in j.iterrows():
        if r.wb_geom is None or pd.isna(r.uid):
            rows.append({}); continue
        area = gpd.GeoSeries([r.wb_geom.buffer(BIRD_BUFFER_M)], crs=3577).to_crs(4326)
        wkt = area.iloc[0].envelope.wkt  # bounding box keeps the API query short
        base = {"geometry": wkt, "year": CS_YEARS, "limit": 0}
        out = {
            "birdata_surveys": gbif_count({**base, "datasetKey": BIRDATA, "samplingProtocol": PROTOCOLS,
                                           "facet": "eventId", "facetLimit": 1000}, cache),
            "eod_checklists": gbif_count({**base, "datasetKey": EOD, "facet": "eventId", "facetLimit": 1000}, cache),
            "eod_records": gbif_count({**base, "datasetKey": EOD}, cache),
        }
        rows.append(out)
        CACHE.write_text(json.dumps(cache))
    return pd.DataFrame(rows, index=j.index)


def main() -> None:
    w = aws_wetlands()
    long_eaws = w.program.str.contains("EAWS") & (w.aws_years >= MIN_AWS_YEARS)
    mdb = w.program.str.contains("MDB") & (w.aws_years >= MIN_MDB_YEARS)
    cand = w[(long_eaws | mdb) & ~w.linear_or_generic].copy()
    j = match_waterbodies(cand)
    j = j.join(bird_effort(j))
    keep = ["aws_wetland_id", "locality", "subunit", "program", "aws_years", "aws_first", "aws_last",
            "aws_birds", "aws_nests", "aws_broods", "aws_area_ha", "lat", "lon", "coord_variants",
            "uid", "area_m2", "area_ratio", "wb_dist_m", "birdata_surveys", "eod_checklists", "eod_records"]
    j[keep].sort_values(["aws_years", "locality"], ascending=[False, True]).to_csv(OUT, index=False)
    print(f"aerial localities: {len(w)}; >= {MIN_AWS_YEARS} yrs non-linear: {len(cand)}; "
          f"waterbody-matched: {j.uid.notna().sum()}")


if __name__ == "__main__":
    main()
    write_frame()


def write_frame() -> None:
    """Freeze the frame: area-consistent waterbody matches, one row per aerial wetland.

    Area consistency: DEA Waterbodies polygon area within 0.1-10x the aerial
    survey's median wetland area (catches gross coordinate errors in the aerial
    data, e.g. coastal lakes recorded at inland longitudes). Bird-model
    candidates have >= 25 Birdata protocol surveys or EOD checklists in
    2010-2024 within the waterbody's 1 km buffer bounding box.
    """
    d = pd.read_csv(OUT)
    d = d[d.uid.notna() & (d.area_ratio.between(0.1, 10) | d.area_ratio.isna())].copy()
    d["bird_model_candidate"] = (d.birdata_surveys >= 25) | (d.eod_checklists >= 25)
    d.to_csv(ROOT / "docs/wetland_frame_026.csv", index=False)
    print(f"frame: {len(d)} aerial wetlands, {d.uid.nunique()} waterbodies, "
          f"{d.bird_model_candidate.sum()} bird-model candidates")
