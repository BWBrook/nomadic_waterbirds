"""Independent regional surface-water index for eastern Australia (Design 031, section 4.5).

Wall to wall, monthly, 1987-2025, from DEA Water Observations COG overviews
(overview factor 32, about 960 m), mosaicked onto a 1 km EPSG:3577 grid over
lon 135-154 E, lat 10-39.5 S. For every grid cell and month the script
counts clear and wet observations across all scenes. Each analysis unit then
gets, per month and radius (100, 250, 750 km), the observed wet area and the
valid (clear) area within a disk around its centroid, excluding cells inside
the unit's own footprint. Disk sums use FFT convolution.

This replaces the frame-peer regional metric, which drew only on surveyed,
polygon-matched wetlands (Codex review 08, Gemini review R10).

Outputs:
- artifacts/regional_031/regional_monthly.csv.gz: unit x month x radius
- artifacts/regional_031/grid_5km/<YYYY-MM>.npz: 5 km wet and clear sums,
  kept for maps

Run (Nectar):
  uv run --with rasterio --with geopandas --with pyogrio --with pandas --with scipy \
      python -I scripts/regional_water_031.py --workers 60
"""

from __future__ import annotations

import argparse
import json
import multiprocessing as mp
import os
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from floodplain_hydrology_027 import BASE, PREFIX, WRS_URL, http, months  # noqa: E402

UNITS = [ROOT / "artifacts/frame_031/lake_units.geojson", ROOT / "artifacts/floodplain_027/supports.geojson"]
WRS_ZIP = ROOT / "artifacts/floodplain_027/raw/WRS2_descending_0.zip"
OUT = ROOT / "artifacts/regional_031"
BBOX = (135.0, -39.5, 154.0, -10.0)
RES = 1000.0
RADII_KM = (100, 250, 750)
OVR_LEVEL = 2  # overviews are [8, 16, 32]; level index 2 -> factor 32
# Ocean is open water in Water Observations; cells off the land polygon are
# masked out. Natural Earth 10 m land (public domain).
LAND_URL = "https://naciscdn.org/naturalearth/10m/physical/ne_10m_land.zip"
LAND_ZIP = ROOT / "artifacts/regional_031/raw/ne_10m_land.zip"

os.environ.setdefault("GDAL_DISABLE_READDIR_ON_OPEN", "EMPTY_DIR")
os.environ.setdefault("GDAL_HTTP_MAX_RETRY", "5")
os.environ.setdefault("GDAL_HTTP_RETRY_DELAY", "2")

_STATE: dict = {}


def grid():
    from pyproj import Transformer
    from rasterio.transform import from_origin
    t = Transformer.from_crs(4326, 3577, always_xy=True)
    xs, ys = t.transform([BBOX[0], BBOX[2], BBOX[0], BBOX[2]], [BBOX[1], BBOX[1], BBOX[3], BBOX[3]])
    x0, x1 = np.floor(min(xs) / RES) * RES, np.ceil(max(xs) / RES) * RES
    y0, y1 = np.floor(min(ys) / RES) * RES, np.ceil(max(ys) / RES) * RES
    w, h = int((x1 - x0) / RES), int((y1 - y0) / RES)
    return from_origin(x0, y1, RES, RES), (h, w)


def pathrows() -> list[tuple[str, str]]:
    import geopandas as gpd
    from shapely.geometry import box
    if not WRS_ZIP.exists():
        WRS_ZIP.parent.mkdir(parents=True, exist_ok=True)
        WRS_ZIP.write_bytes(http(WRS_URL))
    wrs = gpd.read_file(f"zip://{WRS_ZIP}")
    hit = wrs[wrs.intersects(box(*BBOX))]
    return sorted({(f"{int(p):03d}", f"{int(r):03d}") for p, r in zip(hit.PATH, hit.ROW)})


def list_keys(path: str, row: str, month: str) -> list[str]:
    y, m = month.split("-")
    xml = http(f"{BASE}/?" + urllib.parse.urlencode(
        {"list-type": "2", "prefix": PREFIX.format(p=path, r=row, y=y, m=m), "max-keys": "1000"})).decode()
    return [k for k in re.findall(r"<Key>([^<]+)</Key>", xml) if k.endswith("_water.tif")]


def month_mosaic(task: tuple[str, list[tuple[str, str]]]):
    """Wet and clear observation counts on the 1 km grid for one month."""
    month, prs = task
    cache = OUT / "months" / f"{month}.npz"
    if cache.exists():
        z = np.load(cache)
        return month, z["wet"], z["clear"], int(z["n_read"]), int(z["n_fail"])
    import rasterio
    from rasterio.warp import Resampling, reproject, transform_bounds
    from rasterio.windows import from_bounds
    t, shape = grid()
    wet = np.zeros(shape, np.uint16)
    clear = np.zeros(shape, np.uint16)
    n_read = n_fail = 0
    for p, r in prs:
        for key in list_keys(p, r, month):
            try:
                with rasterio.open(f"/vsicurl/{BASE}/{key}", overview_level=OVR_LEVEL) as src:
                    b = transform_bounds(src.crs, "EPSG:3577", *src.bounds)
                    win = from_bounds(*b, transform=t).round_offsets().round_lengths()
                    r0, c0 = max(0, win.row_off), max(0, win.col_off)
                    r1, c1 = min(shape[0], win.row_off + win.height), min(shape[1], win.col_off + win.width)
                    if r1 <= r0 or c1 <= c0:
                        continue
                    dst = np.ones((r1 - r0, c1 - c0), np.uint8)
                    wt = rasterio.windows.transform(rasterio.windows.Window(c0, r0, c1 - c0, r1 - r0), t)
                    reproject(source=src.read(1), destination=dst, src_transform=src.transform, src_crs=src.crs,
                              src_nodata=None, dst_nodata=None, dst_transform=wt, dst_crs="EPSG:3577",
                              resampling=Resampling.nearest)
            except Exception:
                n_fail += 1
                continue
            n_read += 1
            c = (dst == 0) | (dst == 128)
            clear[r0:r1, c0:c1] += c
            wet[r0:r1, c0:c1] += dst == 128
    cache.parent.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(cache, wet=wet, clear=clear, n_read=n_read, n_fail=n_fail)
    return month, wet, clear, n_read, n_fail


def unit_geometry(t, shape):
    """Unit centroids (row, col) and own-footprint cell masks on the 1 km grid."""
    import geopandas as gpd
    from rasterio.features import rasterize
    us = []
    for f in UNITS:
        g = gpd.read_file(f)[["support_id", "geometry"]].to_crs(3577)
        us.append(g)
    g = pd_concat(us)
    out = {}
    for sid, geom in zip(g.support_id, g.geometry):
        c = geom.centroid
        col, row = ~t * (c.x, c.y)
        foot = rasterize([(geom.buffer(RES), 1)], out_shape=shape, transform=t, fill=0, dtype="uint8")
        out[sid] = (int(row), int(col), np.nonzero(foot))
    return out


def pd_concat(frames):
    import pandas as pd
    return pd.concat(frames, ignore_index=True)


def land_mask(t, shape) -> np.ndarray:
    import geopandas as gpd
    from rasterio.features import rasterize
    from shapely.geometry import box
    if not LAND_ZIP.exists():
        LAND_ZIP.parent.mkdir(parents=True, exist_ok=True)
        LAND_ZIP.write_bytes(http(LAND_URL))
    land = gpd.read_file(f"zip://{LAND_ZIP}").clip(box(*BBOX)).to_crs(3577)
    return rasterize([(g, 1) for g in land.geometry], out_shape=shape, transform=t, fill=0,
                     dtype="uint8").astype(bool)


def disk(radius_km: float) -> np.ndarray:
    n = int(radius_km * 1000 / RES)
    yy, xx = np.mgrid[-n:n + 1, -n:n + 1]
    return ((xx ** 2 + yy ** 2) <= n * n).astype(np.float32)


def regional_rows(month, wet, clear, units, kernels, land):
    from scipy.signal import fftconvolve
    frac = np.divide(wet, clear, out=np.zeros(wet.shape, np.float32), where=clear > 0)  # wet fraction per cell
    frac *= land
    valid = ((clear > 0) & land).astype(np.float32)
    rows = []
    sums = {}
    for km, k in kernels.items():
        sums[km] = (fftconvolve(frac, k, mode="same"), fftconvolve(valid, k, mode="same"))
    cell_km2 = (RES / 1000) ** 2
    for sid, (r, c, foot) in units.items():
        own_wet = float(frac[foot].sum())
        own_valid = float(valid[foot].sum())
        for km, (sw, sv) in sums.items():
            if not (0 <= r < wet.shape[0] and 0 <= c < wet.shape[1]):
                continue
            w = max(0.0, float(sw[r, c]) - own_wet) * cell_km2
            v = max(0.0, float(sv[r, c]) - own_valid) * cell_km2
            rows.append((sid, month, km, round(w, 3), round(v, 1)))
    return rows


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=os.cpu_count())
    ap.add_argument("--start", default="1987-01")
    ap.add_argument("--end", default="2025-12")
    a = ap.parse_args()
    import pandas as pd
    prs = pathrows()
    t, shape = grid()
    print(f"{len(prs)} path/rows; grid {shape}", flush=True)
    tasks = [(m, prs) for m in months(a.start, a.end)]
    units = unit_geometry(t, shape)
    kernels = {km: disk(km) for km in RADII_KM}
    land = land_mask(t, shape)
    rows, t0, log = [], time.time(), []
    with mp.get_context("spawn").Pool(a.workers) as pool:
        for i, (month, wet, clear, n_read, n_fail) in enumerate(pool.imap_unordered(month_mosaic, tasks), 1):
            rows += regional_rows(month, wet, clear, units, kernels, land)
            log.append({"month": month, "scenes_read": n_read, "scenes_failed": n_fail,
                        "valid_land_km2": int(((clear > 0) & land).sum()),
                        "wet_land_km2": round(float((np.divide(wet, clear, out=np.zeros(wet.shape, np.float32),
                                                               where=clear > 0) * land).sum()), 1)})
            # 5 km summary grid for maps
            h5, w5 = shape[0] // 5, shape[1] // 5
            f5 = lambda x: x[:h5 * 5, :w5 * 5].reshape(h5, 5, w5, 5).sum((1, 3))
            frac = np.divide(wet, clear, out=np.zeros(wet.shape, np.float32), where=clear > 0) * land
            (OUT / "grid_5km").mkdir(parents=True, exist_ok=True)
            np.savez_compressed(OUT / "grid_5km" / f"{month}.npz", wet_km2=f5(frac).astype(np.float32),
                                valid_km2=f5(((clear > 0) & land).astype(np.float32)).astype(np.float32))
            if i % 24 == 0 or i == len(tasks):
                print(f"{i}/{len(tasks)} months, {time.time() - t0:.0f} s", flush=True)
    df = pd.DataFrame(rows, columns=["support_id", "month", "radius_km", "regional_wet_km2", "regional_valid_km2"])
    df = df.sort_values(["support_id", "month", "radius_km"])
    df.to_csv(OUT / "regional_monthly.csv.gz", index=False)
    pd.DataFrame(log).sort_values("month").to_csv(OUT / "month_log.csv", index=False)
    print(f"done: {len(df)} rows")


if __name__ == "__main__":
    main()
