"""Write docs/null_refill_037.md: can satellite error alone create the piscivore refill deficit?"""
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
obs = pd.read_csv(ROOT / "artifacts/refill_035/Pi_matched.csv").iloc[0]
L = ["# Can Satellite Error Create The Piscivore Refill Deficit? (Stages 037-038)", "",
     "Counts are simulated from a piscivore model that responds only to current water. The wetness record is then "
     "degraded and the matched-water model refitted. Any refill effect found is an artefact.", "",
     f"Observed: ratio {obs.ratio:.2f} (log effect {obs.est:.2f}), {obs.refill_years} refill lake-years.", "",
     "| Error level | Clean fits | Median refill years | Mean artefact ratio | Range | At least as strong as observed |",
     "| --- | ---: | ---: | ---: | --- | ---: |"]
for lv in ("base", "harsh", "noise"):
    r = pd.read_csv(ROOT / f"artifacts/null_037/null_{lv}.csv"); n = len(r); r = r[r.ok]
    L.append(f"| {lv} | {len(r)} of {n} | {r.refill_years.median():.0f} | {np.exp(r.est.mean()):.2f} | "
             f"{np.exp(r.est.min()):.2f}-{np.exp(r.est.max()):.2f} | {(r.est <= obs.est).sum()} |")
b = pd.read_csv(ROOT / "artifacts/null_037/null_base.csv"); b = b[b.ok]
harsh = pd.read_csv(ROOT / "artifacts/null_037/null_harsh.csv"); harsh = harsh[harsh.ok]
L += ["", f"Removing the mean base-level artefact on the log scale leaves a ratio of about {np.exp(obs.est - b.est.mean()):.2f}. "
      "This is a rough guide, not an estimate: it assumes the error model is right and that artefact and effect add. "
      f"Using the 10th to 90th percentile of the simulated artefacts instead of their mean gives "
      f"{np.exp(obs.est - b.est.quantile(.9)):.2f} to {np.exp(obs.est - b.est.quantile(.1)):.2f}, and the harsh level's mean gives "
      f"{np.exp(obs.est - harsh.est.mean()):.2f}. None of these include sampling error in the observed ratio.", "",
      "The error levels are assumptions, not calibrated to a known truth. The harsh level loses over half the real "
      "number of refill years and many of its fits are unstable, so it is a stress test, not a likely case.", "",
      "## Piscivores by species", "", "| Species | Count ratio, refilled / sustained (95% CI) | Lake-years seen: refilled | Sustained |",
      "| --- | --- | ---: | ---: |"]
for r in pd.read_csv(ROOT / "artifacts/refill_035/Pi_species.csv").sort_values("ratio").itertuples():
    L.append(f"| {r.species} | {r.ratio:.2f} ({r.lo:.2f}-{r.hi:.2f}) | {r.seen_refilled} | {r.seen_sustained} |")
sn = pd.read_csv(ROOT / "artifacts/null_037/null_base_species.csv"); sn = sn[sn.ok & (sn.est.abs() < 10)]
so = pd.read_csv(ROOT / "artifacts/refill_035/Pi_species.csv").set_index("species").ratio
L += ["", "## Does error alone mimic the species pattern?", "",
      "Same base-level simulations, refitted with a refill effect per species.", "",
      "| Species | Observed ratio | Mean artefact ratio | Simulations at least as low as observed |", "| --- | ---: | ---: | ---: |"]
for k in so.sort_values().index:
    e = sn[sn.species == k].est
    L.append(f"| {k} | {so[k]:.2f} | {np.exp(e.mean()):.2f} | {(np.exp(e) <= so[k]).sum()} of {len(e)} |")
FISH = ["Australian pelican", "Darter", "Great cormorant", "Little black cormorant", "Little pied cormorant", "Pied cormorant"]
SURF = ["Silver gull", "Whiskered tern", "Gull-billed tern"]
w = sn.pivot(index="rep", columns="species", values="est").dropna(subset=FISH + SURF)
gap = w[FISH].mean(axis=1) - w[SURF].mean(axis=1); og = np.log(so[FISH]).mean() - np.log(so[SURF]).mean()
L += ["", f"Pelican, darter and cormorants against gull and terns, difference in mean log ratio: observed {og:.2f}; "
      f"simulated mean {gap.mean():.2f}, range {gap.min():.2f} to {gap.max():.2f}. Error alone therefore produces part of this "
      "contrast as well. The grouping was chosen after seeing the species results."]
(ROOT / "docs/null_refill_037.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
