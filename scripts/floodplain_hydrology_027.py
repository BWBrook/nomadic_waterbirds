"""Monthly DEA Water Observations metrics for floodplain breeding supports, 1987-2025.

A lean replacement for the Goal 004-019 chain, keeping its pixel rules
(docs/hydrology_metric_spec.md) and its scene-selection policy:

- scenes: every `*_water.tif` under
  derivative/ga_ls_wo_3/1-6-0/<path>/<row>/<yyyy>/<mm>/ on the public
  dea-public-data bucket, for WRS-2 descending path/rows whose footprints
  intersect the support (USGS WRS2_descending_0 shapefile);
- grid: EPSG:3577, 30 m, aligned to multiples of 30 m, over the support
  bounds; each scene is reprojected onto it with nearest-neighbour;
- pixel classes: 0 clear dry, 128 clear wet, anything else invalid
  (including the no-data value 1 and every caution bit);
- per support-month: scenes, clear pixel-observations, per-pixel wet
  fraction over clear observations, wet area, valid area, proportion wet,
  clear-observation fraction and the quality class from the spec.

Work runs in parallel over support-months, writing one JSON shard each, so a
rerun resumes. Derived metrics reuse `derive()` from
waterbodies_hydrology_026.py.

Run (on Nectar):
  uv run --with rasterio --with geopandas --with pyogrio --with pandas \
      python -I scripts/floodplain_hydrology_027.py --workers 60
"""

from __future__ import annotations

import argparse
import json
import multiprocessing as mp
import os
import sys
import time
import urllib.parse
import urllib.request
import zipfile
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
# Another support set can be run by setting NW_SUPPORTS (a GeoJSON with
# support_id) and NW_TAG (output name); used for the Design 031 lake units.
TAG = os.environ.get("NW_TAG", "floodplain_027")
NAME = os.environ.get("NW_NAME", "floodplain_hydrology_027")
SUPPORTS = Path(os.environ.get("NW_SUPPORTS", ROOT / "artifacts/floodplain_027/supports.geojson"))
WRS_ZIP = ROOT / "artifacts/floodplain_027/raw/WRS2_descending_0.zip"
WRS_URL = ("https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/"
           "s3fs-public/atoms/files/WRS2_descending_0.zip")
SHARDS = ROOT / f"artifacts/{TAG}/shards"
OUT = ROOT / f"artifacts/{TAG}/output/{NAME}_monthly.csv.gz"
SUMMARY = ROOT / f"docs/{NAME}_summary.csv"
BASE = "https://dea-public-data.s3.ap-southeast-2.amazonaws.com"
PREFIX = "derivative/ga_ls_wo_3/1-6-0/{p}/{r}/{y}/{m}/"
START, END = "1987-01", "2025-12"
PIX = 30.0

os.environ.setdefault("GDAL_DISABLE_READDIR_ON_OPEN", "EMPTY_DIR")
os.environ.setdefault("GDAL_HTTP_MAX_RETRY", "5")
os.environ.setdefault("GDAL_HTTP_RETRY_DELAY", "2")
os.environ.setdefault("CPL_VSIL_CURL_ALLOWED_EXTENSIONS", ".tif")

_SUPPORT_CACHE: dict = {}


def months(start: str = START, end: str = END) -> list[str]:
    y, m = map(int, start.split("-"))
    ye, me = map(int, end.split("-"))
    out = []
    while (y, m) <= (ye, me):
        out.append(f"{y:04d}-{m:02d}")
        y, m = (y + 1, 1) if m == 12 else (y, m + 1)
    return out


def http(url: str) -> bytes:
    for attempt in range(6):
        try:
            return urllib.request.urlopen(url, timeout=90).read()
        except Exception:
            time.sleep(min(60, 2 ** attempt))
    raise RuntimeError(f"failed: {url}")


def list_scenes(path: str, row: str, month: str) -> list[str]:
    y, m = month.split("-")
    prefix = PREFIX.format(p=path, r=row, y=y, m=m)
    keys, token = [], None
    while True:
        q = {"list-type": "2", "prefix": prefix, "max-keys": "1000"}
        if token:
            q["continuation-token"] = token
        xml = http(f"{BASE}/?{urllib.parse.urlencode(q)}").decode()
        keys += [k for k in __import__("re").findall(r"<Key>([^<]+)</Key>", xml) if k.endswith("_water.tif")]
        if "<IsTruncated>true</IsTruncated>" not in xml:
            return keys
        token = __import__("re").search(r"<NextContinuationToken>([^<]+)<", xml).group(1)


def pathrows(supports) -> dict[str, list[tuple[str, str]]]:
    import geopandas as gpd
    if not WRS_ZIP.exists():
        WRS_ZIP.parent.mkdir(parents=True, exist_ok=True)
        WRS_ZIP.write_bytes(http(WRS_URL))
    wrs = gpd.read_file(f"zip://{WRS_ZIP}").to_crs(3577)
    out = {}
    for sid, geom in zip(supports.support_id, supports.geometry):
        hit = wrs[wrs.intersects(geom)]
        out[sid] = sorted((f"{int(p):03d}", f"{int(r):03d}") for p, r in zip(hit.PATH, hit.ROW))
    return out


def support_grid(sid: str):
    """Grid transform, shape and boolean mask for a support (cached per process)."""
    if sid not in _SUPPORT_CACHE:
        import geopandas as gpd
        from rasterio.features import rasterize
        from rasterio.transform import from_origin
        g = gpd.read_file(SUPPORTS)
        geom = g.set_index("support_id").geometry.loc[sid]
        x0, y0, x1, y1 = geom.bounds
        x0, y1 = np.floor(x0 / PIX) * PIX, np.ceil(y1 / PIX) * PIX
        w, h = int(np.ceil((x1 - x0) / PIX)), int(np.ceil((y1 - y0) / PIX))
        t = from_origin(x0, y1, PIX, PIX)
        mask = rasterize([(geom, 1)], out_shape=(h, w), transform=t, fill=0, dtype="uint8").astype(bool)
        _SUPPORT_CACHE[sid] = (t, (h, w), mask)
    return _SUPPORT_CACHE[sid]


def extract(task: tuple[str, str, list[tuple[str, str]]]) -> dict:
    sid, month, prs = task
    shard = SHARDS / sid / f"{month}.json"
    if shard.exists():
        return json.loads(shard.read_text())
    import rasterio
    from rasterio.warp import Resampling, reproject
    t, shape, mask = support_grid(sid)
    clear = np.zeros(shape, np.uint16)
    wet = np.zeros(shape, np.uint16)
    keys = sorted(k for p, r in prs for k in list_scenes(p, r, month))
    n_read, invalid_obs, failed = 0, 0, []
    for key in keys:
        dst = np.ones(shape, np.uint8)  # 1 = DEA no-data
        try:
            with rasterio.open(f"/vsicurl/{BASE}/{key}") as src:
                reproject(source=rasterio.band(src, 1), destination=dst, src_nodata=None, dst_nodata=None,
                          dst_transform=t, dst_crs="EPSG:3577", resampling=Resampling.nearest)
        except Exception as exc:  # recorded, never silently treated as dry
            failed.append(f"{key}: {type(exc).__name__}")
            continue
        n_read += 1
        c = ((dst == 0) | (dst == 128)) & mask
        clear += c
        wet += (dst == 128) & mask
        invalid_obs += int((~c & mask & (dst != 1)).sum())
    n_pix = int(mask.sum())
    clear_px = (clear > 0) & mask
    frac = np.divide(wet, clear, out=np.zeros(shape, float), where=clear > 0)
    clear_obs = int(clear[mask].sum())
    row = {
        "support_id": sid, "month": month, "path_rows": ";".join(f"{p}/{r}" for p, r in prs),
        "n_scene_listed": len(keys), "n_scene_read": n_read, "n_scene_failed": len(failed),
        "failures": failed[:5], "n_pixel_support": n_pix, "clear_obs_count": clear_obs,
        "invalid_obs_count": invalid_obs,
        "clear_obs_fraction": clear_obs / (n_read * n_pix) if n_read and n_pix else None,
        "valid_pixel_fraction": float(clear_px.sum() / n_pix) if n_pix else None,
        "current_wet_area_m2": float(frac[clear_px].sum() * PIX * PIX),
        "valid_support_area_m2": float(clear_px.sum() * PIX * PIX),
    }
    row["prop_wet"] = (row["current_wet_area_m2"] / row["valid_support_area_m2"]
                       if row["valid_support_area_m2"] else None)
    vpf, cof = row["valid_pixel_fraction"] or 0, row["clear_obs_fraction"] or 0
    row["quality"] = ("high" if n_read >= 2 and vpf >= 0.8 and cof >= 0.4 else
                      "minimum" if n_read >= 1 and vpf >= 0.5 and cof >= 0.2 else "fail")
    if not failed:  # only complete months are cached; failed reads retry on rerun
        shard.parent.mkdir(parents=True, exist_ok=True)
        shard.write_text(json.dumps(row))
    return row


def finalise(rows: list[dict]) -> None:
    import pandas as pd
    sys.path.insert(0, str(ROOT / "scripts"))
    from waterbodies_hydrology_026 import derive
    d = pd.DataFrame(rows)
    parts = []
    for sid, g in d.groupby("support_id"):
        g = g.set_index("month").sort_index().copy()
        g.loc[g.quality == "fail", "prop_wet"] = np.nan  # quality-fail months are missing, not dry
        g["prop_wet"] = g.prop_wet.astype(float)
        g = derive(g)
        g["wet_area_lag_1m"] = g.current_wet_area_m2.where(g.quality != "fail").shift(1)
        parts.append(g.reset_index())
    out = pd.concat(parts, ignore_index=True).drop(columns=["failures"])
    OUT.parent.mkdir(parents=True, exist_ok=True)
    out.to_csv(OUT, index=False, float_format="%.5g")
    s = out.groupby("support_id").agg(
        months=("month", "size"), months_failed_quality=("quality", lambda q: int((q == "fail").sum())),
        months_scene_failures=("n_scene_failed", lambda v: int((v > 0).sum())),
        scenes_read=("n_scene_read", "sum"), mean_prop_wet=("prop_wet", "mean"),
        max_wet_area_km2=("current_wet_area_m2", lambda v: v.max() / 1e6),
        wet_months=("wet_month_flag", "sum"), novel_events=("novel_after_dry_flag", "sum"))
    s.to_csv(SUMMARY, float_format="%.4g")
    print(s.to_string())


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=os.cpu_count())
    ap.add_argument("--supports", default="", help="comma-separated support_ids (default all)")
    ap.add_argument("--start", default=START)
    ap.add_argument("--end", default=END)
    a = ap.parse_args()
    import geopandas as gpd
    sup = gpd.read_file(SUPPORTS)
    if a.supports:
        sup = sup[sup.support_id.isin(a.supports.split(","))]
    prs = pathrows(sup)
    (ROOT / f"artifacts/{TAG}").mkdir(parents=True, exist_ok=True)
    (ROOT / f"artifacts/{TAG}/pathrows.json").write_text(json.dumps(prs, indent=1))
    tasks = [(sid, m, prs[sid]) for sid in sup.support_id for m in months(a.start, a.end)]
    # Largest supports first so the slowest tasks don't trail at the end.
    area = dict(zip(sup.support_id, sup.geometry.area))
    tasks.sort(key=lambda x: -area[x[0]])
    t0, rows = time.time(), []
    with mp.get_context("spawn").Pool(a.workers) as pool:
        for i, r in enumerate(pool.imap_unordered(extract, tasks, chunksize=1), 1):
            rows.append(r)
            if i % 200 == 0 or i == len(tasks):
                print(f"{i}/{len(tasks)} support-months, {time.time() - t0:.0f} s", flush=True)
    if a.supports or a.start != START or a.end != END:
        print("partial run: shards written, summary not finalised")
        return
    finalise(rows)


if __name__ == "__main__":
    main()
