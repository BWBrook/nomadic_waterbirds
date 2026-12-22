"""Apply the pre-specified verdict rules (docs/prespec_cs_043.md) and write docs/cs_replication_044.md."""
import glob
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
D = ROOT / "artifacts/cs_043"
t = pd.concat(map(pd.read_csv, glob.glob(str(D / "test_*.csv")))).set_index(["source", "variant"])
b = pd.read_csv(D / "benchmark.csv"); bench = b[(b.guild == "Pi") & (b.history == "satellite")].est.iloc[0]
n = pd.concat(map(pd.read_csv, glob.glob(str(D / "nullfit_*.csv"))))
w = pd.concat(map(pd.read_csv, glob.glob(str(D / "within_*.csv"))))
NAME = {"birdata": "Birdata", "ebird": "eBird"}
VAR = {"primary": "Primary", "droptop": "Without the lake with most refilled surveys", "overlap": "Overlapping current wetness",
       "wide": "Within 500 m", "ducks": "Ducks (specificity)"}
x = np.exp
L = ["# Citizen-Science Replication Of The Piscivore Refill Deficit (Stages 043-046)", "",
     "Plan: [prespec_cs_043.md](prespec_cs_043.md), pushed before outcomes were seen (commit 4173930). Odds ratios (OR) "
     "compare the odds of seeing a species on refilled and on sustained lakes at similar current water.", "", "## Verdict", "",
     "| | Birdata (headline) | eBird |", "| --- | --- | --- |"]
rows = {k: [] for k in ("OR (95% CI)", "Interval below 1", "Satellite-error threshold (stricter 5th percentile)", "OR below threshold",
                        "OR without top lake", f"Whole interval above benchmark {x(bench):.2f}", "**Verdict**")}
out = {}
for s in NAME:
    p = t.loc[(s, "primary")]; lo, hi = p.est - 1.96 * p.se, p.est + 1.96 * p.se
    q = n[(n.source == s) & n.level.isin(["base", "noise"])]; assert q.groupby("level").rep.nunique().eq(40).all() and q.level.nunique() == 2
    thr = q[q.ok].groupby("level").est.quantile(.05).min(); top = t.loc[(s, "droptop")].est
    rep = hi < 0 and p.est < thr and top < 0
    v = "Replicates" if rep else "Fails to replicate" if p.est >= 0 or lo > bench else "Inconclusive"; out[s] = v
    for k, c in zip(rows, [f"{x(p.est):.2f} ({x(lo):.2f}-{x(hi):.2f})", "yes" if hi < 0 else "no", f"{x(thr):.2f}", "yes" if p.est < thr else "no",
                           f"{x(top):.2f}", f"yes ({x(lo):.3f} against {x(bench):.3f})" if lo > bench else f"no ({x(lo):.3f} against {x(bench):.3f})", f"**{v}**"]):
        rows[k].append(c)
L += [f"| {k} | " + " | ".join(c) + " |" for k, c in rows.items()]
L += ["", "## All pre-specified fits", "", "| Dataset | Fit | Surveys refilled / sustained | Seen: refilled / sustained | OR (95% CI) |", "| --- | --- | ---: | ---: | --- |"]
for s in NAME:
    for v in VAR:
        r = t.loc[(s, v)]
        L.append(f"| {NAME[s]} | {VAR[v]} | {r.surveys_refilled:,} / {r.surveys_sustained:,} | {100 * r.raw_refilled:.0f}% / {100 * r.raw_sustained:.0f}% | {r.OR:.2f} ({r.lo:.2f}-{r.hi:.2f}) |")
L += ["", "## Simulated satellite error", "", "No refill effect is built in, so any deficit is an artefact.", "",
      "| Dataset | Error level | Mean OR | 5th percentile |", "| --- | --- | ---: | ---: |"]
for (s, l), g in n[n.ok].groupby(["source", "level"]):
    L.append(f"| {NAME[s]} | {l} | {x(g.est.mean()):.2f} | {x(g.est.quantile(.05)):.2f} |")
L += ["", "`none` adds no error and should give about 1. A likely reason it gives less is that lasting differences between "
      "lakes also feed the refill term: lakes that often dry out are poorer for piscivores in every year.", "", "## Each lake compared with itself (not pre-specified)", "",
      "Added after the `none` result. Each lake's share of refilled visits and mean current water enter separately. Aerial values are count "
      "ratios; the others are odds ratios.", "", "| Dataset | Guild | Lakes used | Lakes seen in both states | Within-lake ratio (95% CI) |", "| --- | --- | --- | ---: | --- |"]
for r in w.sort_values(["guild", "source", "lakes"], ascending=[False, True, True]).itertuples():
    L.append(f"| {NAME.get(r.source, 'Aerial')} | {'Piscivores' if r.guild == 'Pi' else 'Ducks'} | {r.lakes} | {r.lakes_both} | {r.within_lake} |")
L += ["", "## Reading", "",
      "- The citizen-science data do not confirm the aerial result. Both datasets lean the same way, and Birdata's interval excludes 1, "
      "but satellite error and lasting lake differences could produce deficits of this size on their own.",
      "- eBird fails narrowly under the written rule. Its estimate is still below 1.",
      "- The threshold is strict. Its simulations keep the fitted lake differences, which may include some of any real effect.",
      "- The test is weaker than planned. Only 21 (Birdata) and 22 (eBird) lakes were surveyed in both states, history had to come from "
      "the satellite, and seen or not seen is a blunter measure than counts.",
      "- The aerial result survives comparing each lake only with itself: ratio 0.22 (0.11-0.44) for piscivores. It remains the main "
      "evidence, without independent confirmation.",
      "- Ducks are seen more often on refilled lakes in both datasets. The aerial counts do not show this, so it is a lead, not a finding.",
      "", "## Departures from the plan", "",
      "- The generating model for the satellite-error null was fitted to all surveys with known current wetness, including dry lakes. The plan "
      "did not say which surveys to use.",
      "- The `none` level (Birdata only) and the within-lake models were added."]
(ROOT / "docs/cs_replication_044.md").write_text("\n".join(L) + "\n")
print("\n".join(L[:17])); print(out)
