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
FIN, NOTP = R + "final_071.py", "Not pre-specified; one aerial survey"
yr = "; ".join(f"without {y} " + g(f"check: without {y}") for y in range(2009, 2020))
fa = d[d["item"].str.startswith("size: ")]
rng = {k: fa[fa["item"].str.contains(k)].estimate for k in ("60 wetlands", "135 wetlands", "within 25", "within 10")}
lad = "; ".join(f"{r.group} {r.estimate} ({r.lower}, {r.upper})" + f" [{r.wetlands:.0f}, {r.n_refilled:.0f}, {r.n_comparison:.0f}]" for r in d[d["item"].str.startswith("corrections")].itertuples())
NEW = [
    ("C35", "Refill ratio for fish-eaters, water within 25 points", g("all_within_25") + "; ~33 percent lower (~0 to ~53); 0.05", "corrected estimate", E, FIN, NOTP + "; not robust to closer water matching"),
    ("C36", "Refill ratio for fish-eaters, water within 10 points", g("all_within_10") + "; ~14 percent lower (~39 lower to ~45 higher); " + one("smallest_decline_likely_seen_10") + " percent smallest decline likely to be detected; " + one("times_the_information_for_a_20_percent_decline_10") + " times the information for a ~20 percent decline; ~7 to ~8", "corrected estimate; detectable sizes are illustrative, from the interval width by a normal approximation at 80 percent power, with information proportional to visits", E, FIN, NOTP + "; interval includes no change"),
    ("C37", "Refill ratios for fish-eaters and large waders at other matching widths", "; ".join(g(f"all_within_{c}") for c in (100, 20, 15, 5)) + "; " + "; ".join(LA + " " + g(f"all_within_{c}", LA) for c in (100, 20, 15, 5)) + "; same 87 wetlands, wide match " + g("wetlands of the 10-point sample, 25-point visits"), "sensitivity", E, FIN, "Samples change with the width"),
    ("C38", "Samples after correction", "109 wetlands, 132 refilled, 240 comparison; within 10 points 87 wetlands, 100 and 168; new 39 wetlands, 48 and 68; new within 10 points 27, 32, 43; mapped 21 and 17; unmapped 18 and 10; mean fullness 70.5 and 77.9 percent; within 10 points 73.9 and 80.8; gap within wetlands -0.82 and -0.66 points; within 5 points 61", "count", E, FIN, "Wetlands seen in both states, 2009-2019"),
    ("C39", "Refill ratios for the other groups", "; ".join(f"{k} {g(f'all_within_{c}', k)}" for c in (25, 10) for k in (LA, DU, HE, SH, OT)), "corrected estimates", E, FIN, NOTP + "; none passes adjustment for five groups"),
    ("C40", "Refill ratios on wetlands outside the earlier models", "; ".join(f"{k} {g(f'new_within_{c}', k)}" for c in (25, 10) for k in (PI, LA, DU, HE, SH, OT)) + "; " + "; ".join(f"{m} {k} {g(f'new_{m}_within_{c}', k)}" for m in ("mapped", "unmapped") for c in (25, 10) for k in (PI, DU)), "corrected estimates", E, FIN, NOTP + "; small samples"),
    ("C41", "Checks on the corrected fish-eater ratio", "; ".join(k + " " + g("check: " + k) for k in ("without pelicans", "pelicans only", "recorded area present and steady", "completely dry before", "log(0.5+count)", "log(2+count)", "sites merged only where the map match was checked, within 25", "sites merged only where the map match was checked, within 10", "without 2012, within 10", "without 2016, within 10", "without pelicans, within 10", "no zero readings with a surveyed area, within 25", "no zero readings with a surveyed area, within 10")) + "; " + yr, "sensitivity", E, FIN, "Not re-tests"),
    ("C42", "Share of visits with fish-eaters", f"unadjusted {one('seen_percent_refilled_within_25')} and {one('seen_percent_comparison_within_25')} percent; adjusted difference in points {g('seen or not, percentage points, within 25')}; within 10 points {g('seen or not, percentage points, within 10')}; ~6; ~14 fewer; ~3 more", "description and corrected estimate", E, FIN, NOTP),
    ("C43", "Placebo: dry in the October after the count", g("placebo: dry the year after") + "; allowing for last year " + g("placebo: allowing for last year's water") + "; 74 wetlands", "check", E, FIN, "Inconclusive; shares hydrology with the main comparison"),
    ("C44", "False alarms with no effect present, percent", "; ".join(f"{k} " + ", ".join(map(str, v)) for k, v in rng.items()) + "; 2000 simulated data sets each", "simulation with zero effect, each test on its own design, residuals drawn from the real ones", E, R + "final_071.py size", "Fish-eaters only; depends on the simulated dependence"),
    ("C45", "Fish-eater and large-wader ratios as each correction is added", lad, "sensitivity", E, R + "recheck_067.py ladder", "Order of corrections is arbitrary"),
    ("C46", "Clean re-test, all groups and total birds", "typical 0.74 (0.45-1.23) 0.28; 0.83 (0.44-1.67) 0.61; 0.56 (0.33-1.01) 0.05; 0.84 (0.59-1.21) 0.35; 0.74 (0.38-1.38) 0.36; total 0.32 0.16; 1.20 0.67; 1.05 0.96; 2.96 0.17; 0.24 0.44; Holm p for fish-eaters ~1.00", "pre-specified; no group supported", "docs/plan_clean_060.md", R + "clean_060.py run", "Shuffle test, since found too lenient"),
    ("C47", "Volunteer surveys, further pre-specified fits and simulations", "ducks 1.82 (1.12-2.97); 1.91 (1.28-2.86); without top lake 0.54 (0.37-0.80); 0.63 (0.43-0.92); overlapping water 0.49 (0.26-0.90); 0.44 (0.32-0.60); no error 0.73 (added later); within 500 m 0.57 (0.42-0.79); 0.65 (0.44-0.98)", "pre-specified, except the no-error simulation", "docs/cs_replication_044.md", "Rscript R/cs_test_044.R birdata primary", "Satellite history; lasting lake differences not removed"),
    ("C48", "Fault in the stage 061 matching", "21 of 187 refilled visits unmatched", "recount", "docs/recheck_067.md", R + "recheck_067.py checks", "Second draft only"),
    ("C50", "Main fish-eater ratio under other clusters, without and with band-by-year effects", "; ".join(f"{c}{x} {g(f'clusters: {c}{x}')}" for c in ("band-year", "2-degree square", "wetland", "year") for x in ("", ", within band and year")), "sensitivity", E, FIN, "Eleven years only; within band and year few groups hold both states"),
    ("C51", "Planned specificity test in the clean re-test", g("clean_ratio", OT, False).split(" ")[0] + "; p 0.967", "pre-specified; not supported", E, R + "clean_060.py run", "Shuffle test"),
    ("C49", "Matched pairs within lakes, 2009-2019", "0.59 (0.33-1.07); 64 lakes", "exploratory", "docs/matched_pairs_058.md", "uv run --with pandas --with pyarrow --with numpy python scripts/matched_pairs_058.py", "Overlaps the other samples"),
]
for i, c, v, b, ev, rep, lim in NEW:
    rows.append(dict(zip(F, [i, "provisional", c, v, b, ev, "", rep, lim, ""])))
with open(P, "w", newline="") as f:
    w = csv.DictWriter(f, F); w.writeheader(); w.writerows(rows)
print(len(rows), "claims")
