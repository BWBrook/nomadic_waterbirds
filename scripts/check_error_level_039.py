"""Which simulated error level resembles the real satellite record? (stage 039)

Compares satellite current wetness with the independent reading of current
water (aerial percent full in the real data, `pf` in the simulations) over the
same lake-years. Concealment under old wet spells should make the satellite
read low, relative to that reading, at sustained lakes compared with refilled
ones. Writes docs/error_level_039.md.
"""
import glob
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
a = pd.read_parquet(ROOT / "artifacts/aerial_032/analysis.parquet",
                    columns=["uid", "year", "now", "refill", "sustained", "percent_full"]).drop_duplicates(["uid", "year"])
a = a[a.year >= 1989]
a["pf"] = a.percent_full / 100
keys = a.dropna(subset=["now", "pf"])[["uid", "year"]]


def stats(d: pd.DataFrame) -> dict:
    w = d.dropna(subset=["now", "pf"])
    gap = w.now - w.pf
    return {"rank correlation": w.now.corr(w.pf, method="spearman"),
            "satellite minus reading, refilled": gap[w.refill == 1].median(),
            "satellite minus reading, sustained": gap[w.sustained == 1].median(),
            "refill lake-years": int(((w.refill == 1) & (w.now >= 0.1)).sum())}


rows = {"real": stats(a)}
for lv in ("base", "harsh", "noise"):
    s = pd.DataFrame([stats(pd.read_csv(f).merge(keys, on=["uid", "year"]))
                      for f in glob.glob(str(ROOT / f"artifacts/null_037/cov_{lv}_*.csv"))])
    rows[lv] = s.mean().to_dict()
t = pd.DataFrame(rows).T
t["sustained minus refilled gap"] = t.iloc[:, 2] - t.iloc[:, 1]
L = ["# Which Simulated Error Level Resembles The Real Record? (Stage 039)", "",
     f"Same lake-years throughout ({len(keys):,} with both readings). Simulated values are means over 40 replicates.", "",
     "| Source | " + " | ".join(t.columns) + " |", "| --- |" + " ---: |" * len(t.columns)]
L += [f"| {i} | " + " | ".join(f"{v:.0f}" if "lake-years" in c else f"{v:+.2f}" for c, v in r.items()) + " |" for i, r in t.iterrows()]
L += ["", "No level reproduces the real record. The real satellite reading shows no extra shortfall at long-wet lakes, which the "
      "simulated concealment predicts, and every level leaves far fewer refill lake-years than were observed. Removing "
      "concealment (`noise`) did not remove the artefact. The error-adjusted ratios in null_refill_037.md are therefore "
      "indicative only; aerial_history_040.md avoids satellite history altogether."]
(ROOT / "docs/error_level_039.md").write_text("\n".join(L) + "\n")
print("\n".join(L))
