"""Write docs/regional_context_042.md from artifacts/regional_042/."""
import glob
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
N = {"Du": "Ducks", "He": "Herbivores", "La": "Large waders", "Pi": "Piscivores", "Sh": "Shorebirds"}
c = pd.concat(map(pd.read_csv, glob.glob(str(ROOT / "artifacts/regional_042/*.csv"))))
c = c.sort_values("p").reset_index(drop=True); m = len(c)
c["q"] = np.minimum.accumulate((c.p * m / (c.index + 1))[::-1])[::-1].clip(upper=1)  # Benjamini-Hochberg over all tests
T = {"reg": "Regional water, at average local water", "pfc:reg": "Local water x regional water (H4)", "refill:reg": "Refill x regional water"}
L = ["# Regional Water And The Local Response (Stage 042)", "",
     "Wet lakes only, with aerial observers' history. Log effects per +1 SD of regional water relative to the lake's own "
     "mean. H4 predicts a negative local x regional term: a steeper local response when the region is dry. "
     f"`q` adjusts for all {m} tests. No held-out test or error simulation has been run for these terms.", "",
     "| Term | Guild | Radius (km) | Estimate (95% CI) | p | q |", "| --- | --- | ---: | --- | ---: | ---: |"]
for t in T:
    for r in c[c.term == t].sort_values(["guild", "km"]).itertuples():
        L.append(f"| {T[t]} | {N[r.guild]} | {r.km} | {r.est:+.2f} ({r.est - 1.96 * r.se:+.2f}, {r.est + 1.96 * r.se:+.2f}) | {r.p:.2g} | {r.q:.2g} |")
L += ["", f"Fits with warnings: {int((~c.ok).sum() / 3)} of {m // 3}."]
L += ["", "## Reading", "",
      "- Neither the response to local water nor the refill effect clearly depends on regional water: no interaction "
      "survives adjustment for the number of tests. H4 as written is not supported. The intervals are wide.",
      "- Ducks and shorebirds are more numerous at a given wet lake when the surrounding region is dry (per SD of "
      "extra regional water at 250 km: ducks about 27% fewer, shorebirds about 36% fewer). This fits birds "
      "concentrating where water remains. It is a main effect, not the interaction H4 specified, and is preliminary."]
(ROOT / "docs/regional_context_042.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
