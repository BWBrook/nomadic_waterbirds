"""Write the current claims into manuscript/claims.csv and mark the first draft's as superseded (stage 064)."""
import csv
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
P = ROOT / "manuscript/claims.csv"
E = "manuscript/evidence/results.csv"
rows = [r for r in csv.DictReader(open(P)) if int(r["id"][1:]) <= 14]
F = list(rows[0])
OLD = {"C01": "C21", "C02": "C22", "C03": "C24", "C04": "C27", "C05": "C26", "C06": "C32", "C07": "C29", "C08": "C21", "C13": "C21"}
for r in rows:
    if r["id"] in OLD:
        r["status"], r["superseded_by"] = "superseded", OLD[r["id"]]
    r["evidence"] = r["evidence"].replace("evidence/results.csv", "evidence/results_draft1.csv")
d = pd.read_csv(ROOT / E)


def g(i, k):
    x = d[(d["item"] == i) & (d.group == k)]
    assert len(x) == 1, (i, k)
    x = x.iloc[0]
    return f"{x.estimate} ({x.lower}-{x.upper})"


KS = ["Without pelicans", "Without gulls and terns", "Water within 10 points", "At least half full now", "Without 2016", "Completely dry before (0%)", "Comparison at least 80% full before", "Named wetlands only"]
band = d[(d["item"] == "all_check: range") & (d.group == "Leave one band out")].iloc[0]
sp = d[d["item"] == "all_check: species"]
R = "uv run --with pandas --with pyarrow --with numpy python scripts/"
ONE = "One aerial survey; not confirmed by volunteer surveys"
NEW = [
    ("C21", "Refill ratio for fish-eaters, all wetlands", g("all_ratio", "Fish-eaters") + "; ~36 percent fewer (~16-~51)", "best estimate; method and rules fixed in advance", R + "fresh_061.py run", ONE + "; includes lakes analysed before"),
    ("C22", "Samples", "135 wetlands, 187 refilled, 281 comparison; 60 new wetlands, 82 refilled, 99 comparison", "count", R + "fresh_061.py design", "Wetlands seen in both states, 2009-2019"),
    ("C23", "Refill ratio for fish-eaters, new wetlands", g("fresh_ratio", "Fish-eaters") + "; p 0.0033", "pre-specified primary test", R + "fresh_061.py run", ONE),
    ("C24", "Refill ratios for other groups", "large waders new " + g("fresh_ratio", "Large waders") + ", all " + g("all_ratio", "Large waders") + "; ducks all " + g("all_ratio", "Ducks") + "; fish-eaters against others p 0.1305", "pre-specified rules", R + "fresh_061.py run", ONE),
    ("C25", "Clean re-test for fish-eaters", g("clean_ratio", "Fish-eaters") + "; p 0.2769; 49 lakes", "pre-specified; not supported", R + "clean_060.py run", "Could miss declines smaller than about 40 percent"),
    ("C26", "Sensitivity of the all-wetland ratio", "; ".join(g("all_check: log(1+count)", k) for k in KS) + f"; leaving out one band {band.lower}-{band.upper}", "sensitivity, chosen after the result", R + "robust_063.py", "Not a re-test"),
    ("C27", "Single-species ratios, all wetlands", "; ".join(f"{r.group} {r.estimate}" + (f" ({r.lower}-{r.upper})" if "pelican" in r.group else "") for r in sp.itertuples()), "sensitivity, chosen after the result", R + "robust_063.py", "Not adjusted for the number of species"),
    ("C28", "Raw share of visits with fish-eaters, all wetlands", "seen on 42.8 and 56.2 percent; 100 or more on 7.0 and 13.5 percent", "description", R + "paper_evidence_064.py", "Not adjusted for water or year"),
    ("C29", "Mean ratio with shuffled labels, current method", "0.99 to 1.00", "method check", R + "fresh_061.py calibrate", "Shows no lean on average"),
    ("C30", "Withdrawn estimates", "; ".join(g(i, "Fish-eaters") for i in ("step1_first_models", "step2_wet_lakes_only", "step3_observer_history")) + "; ducks " + str(d[(d["item"] == "step1_first_models") & (d.group == "Ducks")].estimate.iloc[0]), "withdrawn", "see docs/decision_log.md", "Withdrawn"),
    ("C31", "Dry readings in the lakes studied in detail", "0 before the change; 532 from then on (~2008); 224 lakes", "count from the public release", R + "paper_evidence_064.py", "Reason for the change unknown"),
    ("C32", "Ratio within band and year, all wetlands", "0.63; p 0.002", "check added after the result", R + "fresh_check_062.py", "Not a re-test"),
    ("C33", "Sensitivity of the new-wetland ratio", "; ".join(g("fresh_check: log(1+count)", k) for k in KS + ["More than 2 km from any lake used before"]), "sensitivity, chosen after the result", R + "robust_063.py", "Not a re-test"),
    ("C34", "Mean ratio with shuffled labels, withdrawn method", "0.78", "method check", "Rscript R/permutation_056.R Pi 8 100", "An unbiased method would average 1"),
]
for i, c, v, b, rep, lim in NEW:
    ev = "docs/plan_fresh_061.md" if i == "C29" else E
    rows.append(dict(zip(F, [i, "superseded" if i == "C30" else "provisional", c, v, b, ev, "", rep, lim, "C21" if i == "C30" else ""])))
with open(P, "w", newline="") as f:
    w = csv.DictWriter(f, F)
    w.writeheader()
    w.writerows(rows)
print(len(rows), "claims")
