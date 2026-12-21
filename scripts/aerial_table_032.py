"""Primary analysis table for Design 031: EAWS lake unit x year x species.

Units and visits come from scripts/frame_031.py (docs/frame_031_units.csv,
docs/frame_031_visits.csv). Counts are summed over the aerial IDs merged
into each unit. A visited unit-year gets a row for every analysis species
(docs/taxonomy_concordance_031.csv), with a zero count if the species was not
recorded. Hydrology windows come from scripts/hydro_windows_032.py.

Writes artifacts/aerial_032/analysis.parquet and docs/aerial_table_032_summary.md,
which includes the contrast-support table required by Design 031 section 6.3.
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
AWS = ROOT / "data/figshare/aws_1983_2019_1a.csv"
UNITS = ROOT / "docs/frame_031_units.csv"
VISITS = ROOT / "docs/frame_031_visits.csv"
TAX = ROOT / "docs/taxonomy_concordance_031.csv"
WIN = ROOT / "artifacts/hydro_windows_032/unit_year.parquet"
OUT = ROOT / "artifacts/aerial_032/analysis.parquet"
SUMMARY = ROOT / "docs/aerial_table_032_summary.md"


def main() -> None:
    units = pd.read_csv(UNITS)
    vis = pd.read_csv(VISITS)
    tax = pd.read_csv(TAX)
    idmap = {int(a): u for u, ids in zip(units.uid, units.aws_ids) for a in str(ids).split(";")}
    a = pd.read_csv(AWS, low_memory=False).rename(columns={"Wetland ID": "aws_id"})
    a = a[(a.Program == "EAWS") & a.aws_id.isin(idmap) & a.Year.between(1987, 2019)]
    a["uid"] = a.aws_id.map(idmap)
    a = a[a.Common_name.isin(tax.aerial_common_name)]
    c = (a.groupby(["uid", "Year", "Common_name"])
         .agg(count=("Sum_of_count", "sum"), nests=("Sum_of_nests", "sum"), broods=("Sum_of_broods", "sum"))
         .reset_index().rename(columns={"Year": "year", "Common_name": "species"}))
    grid = vis[["uid", "year", "sampled_fraction", "complete_subunits", "percent_full", "any_birds"]].merge(
        tax[["aerial_common_name", "aerial_guild"]].rename(columns={"aerial_common_name": "species",
                                                                   "aerial_guild": "guild"}), how="cross")
    grid = grid.merge(c, on=["uid", "year", "species"], how="left")
    grid[["count", "nests", "broods"]] = grid[["count", "nests", "broods"]].fillna(0).astype(int)
    grid = grid.merge(units[["uid", "wetland_class", "band", "wb_area_m2", "lat", "lon"]], on="uid")
    w = pd.read_parquet(WIN).rename(columns={"unit_id": "uid"})
    grid = grid.merge(w[w.unit_type == "lake"].drop(columns="unit_type"), on=["uid", "year"], how="left")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    grid.to_parquet(OUT)
    uy = grid.drop_duplicates(["uid", "year"])
    L = ["# Design 031 Analysis Table (Stage 032)", "",
         f"Units {uy.uid.nunique()}; visited unit-years {len(uy):,} (1989-2019 have full 24-month history); "
         f"rows {len(grid):,}; species {grid.species.nunique()}.", "",
         f"Unit-years with current wetness: {uy.now.notna().sum():,}; with all four windows: "
         f"{uy[['w1_3', 'w4_6', 'w7_12', 'w13_24']].notna().all(axis=1).sum():,}; "
         f"refill defined (not censored): {uy.refill.notna().sum():,} (refill = 1: {int((uy.refill == 1).sum())}); "
         f"sustained = 1: {int((uy.sustained == 1).sum())}.", "",
         "## Contrast support (Design 031, section 6.3)", ""]
    both_states = uy.groupby("uid").apply(lambda g: (g.refill == 1).any() and (g.sustained == 1).any(),
                                          include_groups=False)
    L.append(f"- Units observed in both refill and sustained states: {int(both_states.sum())} of {uy.uid.nunique()}.")
    limbs = uy.groupby("uid").limb.apply(lambda s: {"filling", "drying"} <= set(s.dropna()))
    L.append(f"- Units observed on both filling and drying limbs: {int(limbs.sum())}.")
    # overlap of current wetness between refill and sustained unit-years
    r1, s1 = uy[uy.refill == 1].now.dropna(), uy[uy.sustained == 1].now.dropna()
    if len(r1) and len(s1):
        lo, hi = max(r1.quantile(.1), s1.quantile(.1)), min(r1.quantile(.9), s1.quantile(.9))
        L.append(f"- Current relative wetness, 10-90% range: refill {r1.quantile(.1):.2f}-{r1.quantile(.9):.2f}, "
                 f"sustained {s1.quantile(.1):.2f}-{s1.quantile(.9):.2f}; overlap {lo:.2f}-{hi:.2f}.")
    L += ["", "| Guild | Species | Detections (unit-years) | In refill years | In drying-limb years |",
          "| --- | ---: | ---: | ---: | ---: |"]
    for g, x in grid.groupby("guild"):
        det = x[x["count"] > 0]
        L.append(f"| {g} | {x.species.nunique()} | {len(det):,} | {int((det.refill == 1).sum()):,} | "
                 f"{int((det.limb == 'drying').sum()):,} |")
    SUMMARY.write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
