"""Append results to the plan in docs/recovery_049.md (the plan text above the marker is left untouched)."""
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
P = ROOT / "docs/recovery_049.md"
D = ROOT / "artifacts/obs_047"
r = pd.concat(pd.read_csv(D / f"recovery_{g}.csv") for g in ("Pi", "Du"))
n = pd.read_csv(D / "recovery_n_Pi.csv").set_index("cls")
f = lambda e, s: f"{np.exp(e):.2f} ({np.exp(e - 1.96 * s):.2f}-{np.exp(e + 1.96 * s):.2f})"
c = r[r.model == "class"].assign(t=lambda x: x.term.str[3:]).set_index(["guild", "t"])
L = ["", "## Results", "", "Ratios to lakes wet for at least 5 recorded years, each lake compared with itself (95% CI).", "",
     "| Years since dry | Lake-years | Lakes | Piscivores | Ducks |", "| --- | ---: | ---: | --- | --- |"]
for k in ("1", "2", "3", "4-5"):
    L.append(f"| {k} | {n.lake_years[k]} | {n.lakes[k]} | " + " | ".join(f(c.est[(g, k)], c.se[(g, k)]) for g in ("Pi", "Du")) + " |")
t = r[r.model == "trend"].set_index("guild")
L += [f"| 6+ (reference) | {n.lake_years['6+']} | {n.lakes['6+']} | 1 | 1 |", f"| Trend per year, years 1-5 | | | {f(*t.loc['Pi', ['est', 'se']])} | {f(*t.loc['Du', ['est', 'se']])} |", "",
      "- **Verdict under the plan: supported.** The piscivore trend interval lies above no change.",
      "- The shape is not a gradual return. Numbers are low in year 1 and close to the reference from year 2, so the trend rests mainly on year 1, "
      "which was already known to be low. Years 2 to 5 have few lake-years and wide intervals.",
      "- Ducks were predicted to show no trend, and their estimate is about the same size, though less certain. The trend is therefore not "
      "specific to piscivores and is weak evidence for fish recovery as the cause."]
s = P.read_text().split("\n## Results")[0].rstrip("\n")
P.write_text(s + "\n" + "\n".join(L) + "\n"); print("\n".join(L))
