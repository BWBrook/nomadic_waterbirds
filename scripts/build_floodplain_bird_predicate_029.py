"""GBIF predicate for Birdata + EOD around the 17 floodplain supports (Memo 028).

The first bird download (10.15468/dl.cvgj5k) was drawn around the 331 frame
waterbodies only, so it misses most of the floodplain complexes (Macquarie,
Narran, Gwydir, Booligal, Lake Brewster). This supplement uses each support's
bounding box buffered by 1 km. Overlap with the first download is removed by
gbifID at intake. Writes settings/gbif_floodplain_birds_029.json.
"""
import json
from pathlib import Path

import geopandas as gpd

ROOT = Path(__file__).resolve().parents[1]
s = gpd.read_file(ROOT / "artifacts/floodplain_027/supports.geojson")
boxes = s.geometry.buffer(1000).envelope.to_crs(4326)
# shapely envelopes are counter-clockwise, as GBIF requires.
preds = [{"type": "within", "geometry": b.wkt} for b in boxes]
pred = {"format": "DWCA", "predicate": {"type": "and", "predicates": [
    {"type": "in", "key": "DATASET_KEY", "values": [
        "4bf1cca8-832c-4891-9e17-7e7a65b7cc81", "4fa7b334-ce0d-4e88-aaae-2e0c138d049e"]},
    {"type": "or", "predicates": preds}]}}
(ROOT / "settings/gbif_floodplain_birds_029.json").write_text(json.dumps(pred, indent=1) + "\n")
print(len(preds), "boxes")
