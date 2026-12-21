"""Build the GBIF download predicate for Birdata and EOD around the wetland frame.

One geoDistance circle per frame waterbody: centroid plus a radius equal to
1.5 x the equivalent-circle radius of the polygon plus 1 km. Circles
over-include on purpose; records are assigned to waterbody polygons locally.
Writes settings/gbif_birds_026.json.
"""
import json
import math
from pathlib import Path

import geopandas as gpd
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
frame = pd.read_csv(ROOT / "docs/wetland_frame_026.csv")
uids = sorted(frame.uid.unique())
wb = gpd.read_file(ROOT / "artifacts/screen_026/raw/wb", columns=["uid", "area_m2"],
                   where="uid IN ({})".format(",".join(f"'{u}'" for u in uids)))
c = wb.geometry.centroid.to_crs(4326)
circles = []
for (_, r), pt in zip(wb.iterrows(), c):
    km = 1.5 * math.sqrt(r.area_m2 / math.pi) / 1000 + 1.0
    circles.append({"type": "geoDistance", "latitude": round(pt.y, 5), "longitude": round(pt.x, 5),
                    "distance": f"{km:.2f}km"})
pred = {"format": "DWCA", "predicate": {"type": "and", "predicates": [
    {"type": "in", "key": "DATASET_KEY", "values": [
        "4bf1cca8-832c-4891-9e17-7e7a65b7cc81", "4fa7b334-ce0d-4e88-aaae-2e0c138d049e"]},
    {"type": "or", "predicates": circles}]}}
(ROOT / "settings/gbif_birds_026.json").write_text(json.dumps(pred, indent=1) + "\n")
print(len(circles), "circles; max radius", max(float(x["distance"][:-2]) for x in circles), "km")
