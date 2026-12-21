"""Build survey (event) tables from the frozen GBIF bird download and assign them to wetlands.

Input: GBIF download 10.15468/dl.cvgj5k (Birdata + EOD eBird), unpacked to
data/gbif/birds_frame/occurrence.txt and slimmed to occ_slim.parquet.

Steps
1. Events: one row per Birdata survey or eBird checklist (`eventID`), with
   dataset, protocol, observers, observer ID (EOD), date, time, location,
   list length and number of waterbird species. Records that the provider
   spatially generalised (sensitive species) are dropped from location and
   flagged by species; they never place an event.
2. Assignment to two unit families, kept separate:
   - lake units: the 331 frame DEA Waterbodies polygons (Memo 027);
   - complex units: the 17 floodplain breeding supports (Memo 028).
   An event is assigned when its point lies within the unit polygon buffered
   by a protocol tolerance: 200 m for 2-ha searches and 5-minute points,
   500 m for 500 m area searches and EOD checklists, 0 m (inside only) for
   5 km area searches and lists of unknown extent. Incidental searches,
   fixed routes and bird lists are kept but marked non-protocol. With several
   candidate lake units the nearest wins (distance 0 if inside).
3. Duplicates: the same visit entered in both Birdata and eBird. Pairs on the
   same date whose points lie within 500 m and whose species lists overlap
   with Jaccard >= 0.7 are flagged; the Birdata copy is kept when it is a
   protocol survey, otherwise the EOD copy.

Outputs (ignored, regenerable): artifacts/bird_events_029/events.parquet,
detections.parquet. Committed: docs/bird_events_029_summary.md.
"""

from __future__ import annotations

from pathlib import Path

import geopandas as gpd
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OCC = ROOT / "data/gbif/birds_frame/occ_slim.parquet"
FRAME = ROOT / "docs/wetland_frame_026.csv"
WB = ROOT / "artifacts/screen_026/raw/wb"
FLOOD = ROOT / "artifacts/floodplain_027/supports.geojson"
OUT = ROOT / "artifacts/bird_events_029"
SUMMARY = ROOT / "docs/bird_events_029_summary.md"

DS = {"4bf1cca8-832c-4891-9e17-7e7a65b7cc81": "birdata", "4fa7b334-ce0d-4e88-aaae-2e0c138d049e": "eod"}
# Wetland-dependent families. Shorebird families are kept but tagged, because the
# brief defers a shorebird module; gulls and terns (Laridae) likewise.
WATERBIRD_FAMILIES = {
    "Anatidae": "duck", "Podicipedidae": "grebe", "Phalacrocoracidae": "piscivore",
    "Anhingidae": "piscivore", "Pelecanidae": "piscivore", "Ardeidae": "heron",
    "Threskiornithidae": "large_wader", "Ciconiidae": "large_wader", "Gruidae": "large_wader",
    "Rallidae": "rail", "Charadriidae": "shorebird", "Scolopacidae": "shorebird",
    "Recurvirostridae": "shorebird", "Rostratulidae": "shorebird", "Laridae": "gull_tern",
}
TOL = {"2ha, 20 minute search": 200, "2ha, non-20 minute search": 200, "5 minute point search": 200,
       "500m area search": 500, "5km area search": 0, "Incidental search": 500,
       "Fixed route search": 0, "Bird list": 0}
PROTOCOL = {"2ha, 20 minute search", "500m area search", "5km area search"}


def events(d: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    d = d.copy()
    d["ds"] = d.datasetKey.map(DS)
    d["generalised"] = d.dataGeneralizations.notna()
    d = d[d.species.notna() & (d.taxonRank.isin(["SPECIES", "SUBSPECIES"]))]
    d["guild"] = d.family.map(WATERBIRD_FAMILIES)
    d["count"] = pd.to_numeric(d.individualCount, errors="coerce")
    d["event_id"] = d.ds + ":" + d.eventID
    loc = d[~d.generalised].groupby("event_id")[["decimalLatitude", "decimalLongitude"]].first().astype(float)
    eff = d.samplingEffort.str.extract(r"(\d+)")[0].astype(float)
    d["observers"] = eff
    ev = d.groupby("event_id").agg(
        dataset=("ds", "first"), protocol=("samplingProtocol", "first"), observers=("observers", "first"),
        observer_id=("recordedBy", "first"), date=("eventDate", "first"), time=("eventTime", "first"),
        list_length=("species", "nunique"),
        n_waterbird_species=("guild", lambda g: g.notna().sum()),
        n_generalised=("generalised", "sum"))
    ev = ev.join(loc, how="inner")
    ev["date"] = pd.to_datetime(ev.date.str[:10], errors="coerce")
    ev = ev[ev.date.notna()]
    ev["protocol"] = ev.protocol.where(ev.dataset == "birdata", "eod_checklist")
    ev["is_protocol_survey"] = ev.protocol.isin(PROTOCOL)
    det = d[d.event_id.isin(ev.index) & ~d.generalised][["event_id", "species", "family", "guild", "count"]]
    det = det.groupby(["event_id", "species"], as_index=False).agg(
        family=("family", "first"), guild=("guild", "first"), count=("count", "max"))
    return ev.reset_index(), det


def assign(ev: pd.DataFrame) -> pd.DataFrame:
    pts = gpd.GeoDataFrame(ev, geometry=gpd.points_from_xy(ev.decimalLongitude, ev.decimalLatitude),
                           crs=4326).to_crs(3577)
    tol = pts.protocol.map(TOL).fillna(500)
    frame = pd.read_csv(FRAME)
    uids = frame.uid.unique()
    wb = gpd.read_file(WB, columns=["uid"], where="uid IN ({})".format(",".join(f"'{u}'" for u in uids)))
    wb["geometry"] = wb.geometry.make_valid()
    fp = gpd.read_file(FLOOD)[["support_id", "support_type", "geometry"]]
    out = pts[["event_id"]].copy()
    for name, units, key in (("lake", wb, "uid"), ("complex", fp, "support_id")):
        cand = gpd.sjoin(pts.assign(geometry=pts.buffer(np.maximum(tol, 1))), units[[key, "geometry"]],
                         how="inner", predicate="intersects")
        geom = units.set_index(key).geometry
        cand["dist_m"] = [pts.geometry.loc[i].distance(geom.loc[k]) for i, k in zip(cand.index, cand[key])]
        cand = cand[cand.dist_m <= tol.loc[cand.index]]
        best = cand.sort_values("dist_m").groupby(level=0).first()
        out[f"{name}_unit"] = best[key]
        out[f"{name}_dist_m"] = best.dist_m
        out[f"{name}_candidates"] = cand.groupby(level=0).size()
    return ev.merge(out, on="event_id")


def flag_duplicates(ev: pd.DataFrame, det: pd.DataFrame) -> pd.DataFrame:
    ev = ev.copy()
    ev["duplicate_of"] = pd.NA
    sp = det.groupby("event_id").species.apply(frozenset)
    xy = gpd.GeoSeries(gpd.points_from_xy(ev.decimalLongitude, ev.decimalLatitude), crs=4326).to_crs(3577)
    ev["x"], ev["y"] = xy.x.values, xy.y.values
    b, e = ev[ev.dataset == "birdata"], ev[ev.dataset == "eod"]
    m = b.merge(e, on="date", suffixes=("_b", "_e"))
    m = m[np.hypot(m.x_b - m.x_e, m.y_b - m.y_e) <= 500]
    if len(m):
        jac = [len(sp[a] & sp[c]) / max(1, len(sp[a] | sp[c])) for a, c in zip(m.event_id_b, m.event_id_e)]
        m = m[np.array(jac) >= 0.7]
    for _, r in m.iterrows():
        drop, keep = ((r.event_id_e, r.event_id_b) if r.is_protocol_survey_b else (r.event_id_b, r.event_id_e))
        ev.loc[ev.event_id == drop, "duplicate_of"] = keep
    return ev.drop(columns=["x", "y"])


def main() -> None:
    d = pd.read_parquet(OCC)
    ev, det = events(d)
    ev = assign(ev)
    ev = flag_duplicates(ev, det)
    OUT.mkdir(parents=True, exist_ok=True)
    ev.to_parquet(OUT / "events.parquet")
    det.to_parquet(OUT / "detections.parquet")
    gen = d[d.dataGeneralizations.notna()].species.value_counts()
    a = ev[ev.duplicate_of.isna()]
    lines = ["# Bird Events And Wetland Assignment (Stage 029)", "",
             "Source: GBIF download 10.15468/dl.cvgj5k. Built by `scripts/bird_events_029.py`.", "",
             "| | Birdata protocol | Birdata other | EOD |", "| --- | ---: | ---: | ---: |"]
    def row(label, s):
        bp = s[(s.dataset == "birdata") & s.is_protocol_survey]
        bo = s[(s.dataset == "birdata") & ~s.is_protocol_survey]
        eo = s[s.dataset == "eod"]
        lines.append(f"| {label} | {len(bp):,} | {len(bo):,} | {len(eo):,} |")
    row("Events with a location", ev)
    row("Flagged duplicates (dropped)", ev[ev.duplicate_of.notna()])
    row("Assigned to a lake unit", a[a.lake_unit.notna()])
    row("Assigned to a complex unit", a[a.complex_unit.notna()])
    row("Assigned to either", a[a.lake_unit.notna() | a.complex_unit.notna()])
    lu = a[a.lake_unit.notna()].groupby("lake_unit").size()
    cu = a[a.complex_unit.notna()].groupby("complex_unit").size()
    lines += ["", f"Lake units with at least 1 / 25 / 100 assigned events: {(lu >= 1).sum()} / "
              f"{(lu >= 25).sum()} / {(lu >= 100).sum()} of 331.", "",
              "Assigned events per floodplain complex:", "",
              "| Complex | Events |", "| --- | ---: |"]
    lines += [f"| {k} | {v:,} |" for k, v in cu.sort_values(ascending=False).items()]
    lines += ["", f"Events assigned to more than one candidate lake unit: "
              f"{int((a.lake_candidates > 1).sum()):,} (nearest kept).", "",
              "Spatially generalised (sensitive) records excluded from placement, top species:", ""]
    lines += [f"- {k}: {v}" for k, v in gen.head(10).items()]
    SUMMARY.write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
