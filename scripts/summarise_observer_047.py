"""Write docs/observer_error_047.md: can observer error in percent full explain the aerial piscivore deficit?"""
import glob
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
D = ROOT / "artifacts/obs_047"
OBS = pd.read_csv(ROOT / "artifacts/cs_043/within_aerial_Pi_all.csv").within_lake.iloc[0]
r0 = float(OBS.split()[0])
LV = [("0", "No error (check on the simulation)"), ("0.07", "7 points: repeat readings, mostly copied"), ("0.15", "15 points"),
      ("0.30", "30 points: all satellite disagreement blamed on observers"), ("0.15d", "15 points, and dry lakes can be misread as wet")]
L = ["# Could Observer Error Explain The Aerial Piscivore Deficit? (Stages 047-048)", "",
     f"Observed within-lake ratio: **{OBS}**. Counts are simulated with no refill effect, readings of percent full are given random error, and "
     "the same model is refitted. Ratios below 1 are artefacts.", "", "| Error in one reading (sd) | Simulations | Mean ratio | Range | As low as observed |",
     "| --- | ---: | ---: | --- | ---: |"]
tot = low = 0
for k, name in LV:
    r = pd.read_csv(D / f"null_{k}.csv"); r = r[r.ok]; tot += len(r); low += (r.est <= np.log(r0)).sum()
    L.append(f"| {name} | {len(r)} | {np.exp(r.est.mean()):.2f} | {np.exp(r.est.min()):.2f}-{np.exp(r.est.max()):.2f} | {(r.est <= np.log(r0)).sum()} |")
c = pd.concat(map(pd.read_csv, glob.glob(str(D / "confirmed_*.csv"))))
V = {"confirmed": "Satellite also shows water now", "half": "As above, and at least half full", "history": "As above, and both sources agree about last year"}
L += ["", "## When current water is beyond doubt", "", "| Lakes kept | Guild | Refill / sustained lake-years | Lakes in both states | Within-lake ratio (95% CI) |",
      "| --- | --- | ---: | ---: | --- |"]
for g, gn in (("Pi", "Piscivores"), ("Du", "Ducks")):
    for v in V:
        r = c[(c.guild == g) & (c.variant == v)].iloc[0]
        L.append(f"| {V[v]} | {gn} | {r.refill_years} / {r.sustained_years:,} | {r.lakes_both} | {r.ratio:.2f} ({r.lo:.2f}-{r.hi:.2f}) |")
L[-4] = L[-4].replace("As above, and both", "Water confirmed, and both"); L[-1] = L[-1].replace("As above, and both", "Water confirmed, and both")
L += ["", "## Reading", "", f"- None of {tot} simulations reached the observed deficit, so random observer error is an unlikely explanation.",
      "- Misreading dry lakes as wet is the one error that creates a sizeable false deficit. Keeping only lakes with confirmed water leaves the "
      "piscivore deficit in place.",
      "- The size is uncertain: point estimates run from 53% to 87% fewer across these versions.",
      "- With no error the simulation gives a ratio a little below 1, so the within-lake model still has a small downward bias.",
      "- Errors that persist from year to year, or that depend on bird numbers, were not simulated."]
assert low == 0
(ROOT / "docs/observer_error_047.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
