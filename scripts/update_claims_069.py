"""Add the unresolved-effect claims to manuscript/claims.csv and supersede the second draft's (stage 069)."""
import csv
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
P, E = ROOT / "manuscript/claims.csv", "manuscript/evidence/results.csv"
rows = [r for r in csv.DictReader(open(P)) if int(r["id"][1:]) <= 34]
F = list(rows[0])
OLD = {"C21": "C35", "C22": "C38", "C23": "C40", "C24": "C39", "C26": "C41", "C27": "C41", "C28": "C42", "C29": "C44", "C32": "C41", "C33": "C40"}
for r in rows:
    if r["id"] in OLD:
        r["status"], r["superseded_by"] = "superseded", OLD[r["id"]]
        r["evidence"] = r["evidence"].replace("evidence/results.csv", "evidence/results_draft2.csv")
    elif r["superseded_by"] in OLD:
        r["superseded_by"] = OLD[r["superseded_by"]]
    if r["id"] == "C34":
        r["value"], r["claim"] = "all years 0.78; from ~2009 on 0.626", "Mean ratio with shuffled labels, withdrawn model, by period"
        r["reproduce"] = "Rscript R/permutation_056.R Pi 8 100; Rscript R/era_057.R"
d = pd.read_csv(ROOT / E)
PI, LA, DU, HE, SH, OT = "Fish-eaters", "Large waders", "Ducks", "Herbivores", "Shorebirds", "Fish-eaters against the other four"


def g(i, k=PI, p=True):
    x = d[(d["item"] == i) & (d.group == k)]
    assert len(x) == 1, (i, k)
    x = x.iloc[0]
    return f"{x.estimate} ({x.lower}, {x.upper})" + (f" p {x.p}" if p else "")


def one(i, k=PI):
    return str(d[(d["item"] == i) & (d.group == k)].estimate.iloc[0])


R = "uv run --with pandas --with numpy python -I scripts/"
FIN, NOTP = R + "final_068.py", "Not pre-specified; one aerial survey"
yr = "; ".join(f"without {y} " + g(f"check: without {y}") for y in range(2009, 2020))
fa = d[d["item"].str.startswith("false alarms")]
rng = {k: fa[fa["item"].str.contains(k)].estimate for k in ("original_shuffle", "studentised", "wild")}
lad = "; ".join(f"{r.group} {r.estimate} ({r.lower}, {r.upper})" + f" [{r.wetlands:.0f}, {r.n_refilled:.0f}, {r.n_comparison:.0f}]" for r in d[d["item"].str.startswith("corrections")].itertuples())
NEW = [
    ("C35", "Refill ratio for fish-eaters, water within 25 points", g("all_within_25") + "; ~34 percent lower (~2-~55)", "corrected estimate", E, FIN, NOTP + "; not robust to closer water matching"),
    ("C36", "Refill ratio for fish-eaters, water within 10 points", g("all_within_10") + "; ~16 percent lower (~45 lower to ~26 higher); ~44 percent smallest decline likely to be detected; ~6 to ~7 times the data for a ~20 percent decline", "corrected estimate; detectable size from the interval width at 80 percent power", E, FIN, NOTP + "; interval includes no change"),
    ("C37", "Refill ratio for fish-eaters at other matching widths", "; ".join(g(f"all_within_{c}") for c in (100, 20, 15, 5)) + "; same 90 wetlands, wide match " + g("wetlands of the 10-point sample, 25-point visits"), "sensitivity", E, FIN, "Samples change with the width"),
    ("C38", "Samples after correction", "112 wetlands, 135 refilled, 244 comparison; within 10 points 90 wetlands, 103 and 171; new 42 wetlands, 51 and 72; new within 10 points 30, 35, 46; mean fullness 70.0 and 77.3 percent; within 10 points 73.1 and 80.1", "count", E, FIN, "Wetlands seen in both states, 2009-2019"),
    ("C39", "Refill ratios for the other groups", "; ".join(f"{k} {g(f'all_within_{c}', k)}" for c in (25, 10) for k in (LA, DU, HE, SH, OT)), "corrected estimates", E, FIN, NOTP + "; none passes adjustment for five groups"),
    ("C40", "Refill ratios on wetlands outside the earlier models", "; ".join(f"{k} {g(f'new_within_{c}', k)}" for c in (25, 10) for k in (PI, LA, DU, HE, SH)), "corrected estimates", E, FIN, NOTP + "; small samples"),
    ("C41", "Checks on the corrected fish-eater ratio", "; ".join(k + " " + g("check: " + k) for k in ("without pelicans", "pelicans only", "recorded area present and steady", "completely dry before", "log(0.5+count)", "log(2+count)", "square clusters", "within band and year")) + "; " + yr, "sensitivity", E, FIN, "Not re-tests"),
    ("C42", "Share of visits with fish-eaters", f"unadjusted {one('seen_percent_refilled_within_25')} and {one('seen_percent_comparison_within_25')} percent; adjusted difference in points {g('seen or not, percentage points, within 25')}; within 10 points {g('seen or not, percentage points, within 10')}; ~6; ~15 fewer; ~4", "description and corrected estimate", E, FIN, NOTP),
    ("C43", "Placebo: dry in the October after the count", g("placebo: dry the year after") + "; 74 wetlands", "check", E, FIN, "Wide interval"),
    ("C44", "False alarms with no effect present, percent", "; ".join(f"{k} " + ", ".join(map(str, v)) for k, v in rng.items()) + "; 600 simulated data sets", "simulation keeping the real pattern of refilling", E, R + "recheck_067.py null", "Fish-eaters only; depends on the simulated dependence"),
    ("C45", "Fish-eater and large-wader ratios as each correction is added", lad, "sensitivity", E, R + "recheck_067.py ladder", "Order of corrections is arbitrary"),
    ("C46", "Clean re-test, all groups and total birds", "typical 0.74 (0.45-1.23) 0.28; 0.83 (0.44-1.67) 0.61; 0.56 (0.33-1.01) 0.05; 0.84 (0.59-1.21) 0.35; 0.74 (0.38-1.38) 0.36; total 0.32 0.16; 1.20 0.67; 1.05 0.96; 2.96 0.17; 0.24 0.44", "pre-specified; no group supported", "docs/plan_clean_060.md", R + "clean_060.py run", "Shuffle test, since found too lenient"),
    ("C47", "Volunteer surveys, further pre-specified fits and simulations", "ducks 1.82 (1.12-2.97); 1.91 (1.28-2.86); without top lake 0.54 (0.37-0.80); 0.63 (0.43-0.92); overlapping water 0.49 (0.26-0.90); 0.44 (0.32-0.60); no error 0.73; within 500 m 0.57 (0.42-0.79); 0.65 (0.44-0.98)", "pre-specified", "docs/cs_replication_044.md", "Rscript R/cs_test_044.R birdata primary", "Satellite history; lasting lake differences not removed"),
    ("C48", "Faults in the stage 061 matching, and change with closer matching", "21 of 187 refilled visits unmatched; ratio of ratios 1.28 (1.08-1.63)", "recount; band-year bootstrap", "docs/recheck_067.md", R + "recheck_067.py checks", "About half of the change comes from which wetlands remain"),
    ("C49", "Matched pairs within lakes, 2009-2019", "0.59 (0.33-1.07); 64 lakes", "exploratory", "docs/matched_pairs_058.md", "uv run --with pandas --with pyarrow --with numpy python scripts/matched_pairs_058.py", "Overlaps the other samples"),
]
for i, c, v, b, ev, rep, lim in NEW:
    rows.append(dict(zip(F, [i, "provisional", c, v, b, ev, "", rep, lim, ""])))
with open(P, "w", newline="") as f:
    w = csv.DictWriter(f, F); w.writeheader(); w.writerows(rows)
print(len(rows), "claims")
