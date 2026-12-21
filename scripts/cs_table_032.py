"""Citizen-science survey-by-species table joined to monthly hydrology (Design 030, section 6).

For every non-duplicate event assigned to a lake or complex unit
(scripts/bird_events_029.py), one row per analysis species (the 36 aerial
species, docs/taxonomy_concordance_031.csv): detected 0/1, count if given.
Non-detection is meaningful only for Birdata protocol surveys; EOD rows carry
list length so reporting-rate models can adjust for it. Hydrology is the
unit's monthly series in the event's month (lake: Waterbodies route; complex:
floodplain Water Observations route), with 1- and 3-month lags.

Output (ignored): artifacts/cs_032/cs_detections.parquet.
Committed: docs/cs_table_032_summary.md.
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
EV = ROOT / "artifacts/bird_events_029/events.parquet"
DET = ROOT / "artifacts/bird_events_029/detections.parquet"
TAX = ROOT / "docs/taxonomy_concordance_031.csv"
HYD_WB = ROOT / "artifacts/waterbodies_hydrology_026/output/waterbodies_hydrology_026_monthly.csv.gz"
HYD_FP = ROOT / "artifacts/floodplain_027/output/floodplain_hydrology_027_monthly.csv.gz"
OUT = ROOT / "artifacts/cs_032"
SUMMARY = ROOT / "docs/cs_table_032_summary.md"
HCOLS = ["prop_wet", "wet_prop_lag_1m", "wet_prop_lag_3m", "cumulative_wet_months_12m",
         "consecutive_dry_months_prior", "novel_after_dry_flag", "drying_velocity_1m"]


def main() -> None:
    ev = pd.read_parquet(EV)
    ev = ev[ev.duplicate_of.isna()]
    tax = pd.read_csv(TAX)
    name_map = {g: r.aerial_common_name for r in tax.itertuples() for g in r.gbif_species.split(";")}
    guild = dict(zip(tax.aerial_common_name, tax.aerial_guild))
    det = pd.read_parquet(DET)
    det["species"] = det.species.map(name_map)
    det = det.dropna(subset=["species"]).groupby(["event_id", "species"], as_index=False)["count"].max()
    long = []
    for utype in ("lake", "complex"):
        e = ev[ev[f"{utype}_unit"].notna()][["event_id", "dataset", "protocol", "is_protocol_survey",
                                              "observers", "observer_id", "date", "time", "list_length",
                                              "n_waterbird_species", f"{utype}_unit", f"{utype}_dist_m"]]
        e = e.rename(columns={f"{utype}_unit": "unit_id", f"{utype}_dist_m": "dist_m"})
        e["unit_type"] = utype
        long.append(e)
    e = pd.concat(long, ignore_index=True)
    e["month"] = e.date.dt.strftime("%Y-%m")
    wb = pd.read_csv(HYD_WB, usecols=["uid", "month"] + HCOLS).rename(columns={"uid": "unit_id"})
    fp = pd.read_csv(HYD_FP, usecols=["support_id", "month", "quality"] + HCOLS).rename(columns={"support_id": "unit_id"})
    fp.loc[fp.quality == "fail", HCOLS] = None
    hyd = pd.concat([wb, fp.drop(columns="quality")], ignore_index=True)
    e = e.merge(hyd, on=["unit_id", "month"], how="left")
    grid = e.merge(pd.DataFrame({"species": tax.aerial_common_name}), how="cross")
    grid = grid.merge(det, on=["event_id", "species"], how="left")
    grid["detected"] = grid.set_index(["event_id", "species"]).index.isin(
        det.set_index(["event_id", "species"]).index)
    grid["guild"] = grid.species.map(guild)
    OUT.mkdir(parents=True, exist_ok=True)
    grid.to_parquet(OUT / "cs_detections.parquet")
    L = ["# Citizen-Science Survey Table (Stage 032)", "",
         "Built by `scripts/cs_table_032.py`. One row per event x analysis species (36 aerial species).", "",
         "| Unit type | Dataset | Events | With hydrology that month | Years |", "| --- | --- | ---: | ---: | --- |"]
    for (ut, ds), g in e.groupby(["unit_type", "dataset"]):
        L.append(f"| {ut} | {ds} | {len(g):,} | {g.prop_wet.notna().sum():,} | "
                 f"{g.date.dt.year.min()}-{g.date.dt.year.max()} |")
    bp = grid[grid.is_protocol_survey]
    rate = bp.groupby("species").detected.mean().sort_values(ascending=False)
    L += ["", f"Birdata protocol-survey detection rate across lake and complex units, top and bottom species:", ""]
    L += [f"- {k}: {v:.3f}" for k, v in pd.concat([rate.head(6), rate.tail(6)]).items()]
    SUMMARY.write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
