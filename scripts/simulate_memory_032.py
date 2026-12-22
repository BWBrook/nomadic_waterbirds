"""Identifiability and measurement-error simulations (Design 031, section 6.1-6.2).

Question: with the real hydrological histories of the frame units, can the
pipeline (a) recover a true hydrological-memory effect, and (b) avoid
inventing one when the true response is instantaneous but the satellite
wetness is measured with realistic error?

The measured 1987-2025 relative wetness series is treated as the truth. Bird
counts are simulated from it under five scenarios:
  A  instantaneous: log mu = a_u + 1.0*now
  A2 instantaneous + wetness-dependent aerial detection, p = 1 - 0.4*now
  B  short memory: 0.5*now + 0.8*w1_3
  C  long memory: 0.5*now + 0.8*w7_12
  D  refill effect: 1.0*now + 0.7*refill
Counts are negative binomial (alpha = 1) with lognormal unit intercepts.

The analyst sees a degraded wetness series:
  - extra missing months (a further 15% at random, keeping the real gaps);
  - vegetation concealment: in units classed natural or complex, wetness is
    progressively attenuated as a wet spell ages (by 0 to 60% after 6+ months);
  - classification noise N(0, 0.05), clipped to [0, 1].
Windows are recomputed from the degraded series with hydro_windows_032.windows.

Fit: NB GLM with unit fixed effects on now + w1_3 + w4_6 + w7_12 + w13_24 +
refill (complete cases). For each scenario and coefficient the script reports
the rejection rate at p < 0.05 and the mean estimate over replicates. A
memory term with a false-positive rate well above 5% under A or A2 cannot
be interpreted.

Writes docs/simulate_memory_032.md.
"""

from __future__ import annotations

import sys
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import hydro_windows_032 as hw  # noqa: E402

UNITS = ROOT / "docs/frame_031_units.csv"
_os = __import__("os")
OUT = ROOT / ("docs/simulate_memory_032" + ("_pf" if _os.environ.get("SIM_PF") == "1" else "")
              + ("_limb" if _os.environ.get("SIM_LIMB") == "1" else "") + ".md")
REPS = int(__import__("os").environ.get("SIM_REPS", 100))
# SIM_PF=1 adds an independent second measure of current water, mimicking the
# aerial observers' percent full (truth + N(0, PF_SD), clipped to [0, 1]), as an
# extra covariate. This tests whether a second current-water measurement stops
# lag windows from standing in for mismeasured current water.
WITH_PF = __import__("os").environ.get("SIM_PF") == "1"
PF_SD = 0.25
# SIM_LIMB=1 replaces the short windows with the filling/drying limb dummies used
# by the fitted models (R/fit_guild_033.R).
WITH_LIMB = __import__("os").environ.get("SIM_LIMB") == "1"
HYD = (["now", "w7_12", "w13_24", "refill", "drying", "filling"] if WITH_LIMB
       else ["now", "w1_3", "w4_6", "w7_12", "w13_24", "refill"])
TERMS = HYD + (["pf"] if WITH_PF else [])
SCEN = {
    "A": {"now": 1.0},
    "A2": {"now": 1.0, "_detect": True},
    "B": {"now": 0.5, "w1_3": 0.8},
    "C": {"now": 0.5, "w7_12": 0.8},
    "D": {"now": 1.0, "refill": 0.7},
    "E": {"now": 0.7, "drying": 0.6},
}


def degrade(rel: pd.Series, vegetated: bool, rng) -> pd.Series:
    r = rel.copy()
    r[rng.random(len(r)) < 0.15] = np.nan
    if vegetated:
        wet = (rel >= hw.WET).astype(int).values
        age = np.zeros(len(wet))
        for i in range(1, len(wet)):
            age[i] = age[i - 1] + 1 if wet[i] else 0
        r = r * (1 - 0.6 * np.clip(age / 6, 0, 1) * rng.uniform(0.5, 1, len(r)))
    r = np.clip(r + rng.normal(0, 0.05, len(r)), 0, 1).where(r.notna())
    return r


def build(series: dict, vegetated: dict, rng, degrade_it: bool) -> pd.DataFrame:
    rows = []
    for sid, rel in series.items():
        s = degrade(rel, vegetated[sid], rng) if degrade_it else rel
        for y in hw.YEARS:
            rows.append({"unit_id": sid, "year": y, **hw.windows(s, y)})
    d = pd.DataFrame(rows)
    d["drying"] = (d.limb == "drying").astype(float).where(d.limb.notna())
    d["filling"] = (d.limb == "filling").astype(float).where(d.limb.notna())
    return d


def main() -> None:
    import statsmodels.api as sm
    warnings.filterwarnings("ignore")
    rng = np.random.default_rng(20261222)
    m, _ = hw.load_monthly()
    units = pd.read_csv(UNITS)
    natural = set(units.loc[units.wetland_class == "natural", "uid"])
    series = {sid: g.set_index("t").rel.sort_index() for sid, g in m.groupby("support_id")}
    vegetated = {sid: (sid in natural) or sid.startswith("fp_") for sid in series}
    truth = build(series, vegetated, rng, degrade_it=False).set_index(["unit_id", "year"])
    results = []
    for rep in range(REPS):
        seen = build(series, vegetated, rng, degrade_it=True).set_index(["unit_id", "year"])
        a_u = pd.Series(rng.normal(1.5, 1.0, len(series)), index=list(series))
        for name, beta in SCEN.items():
            if _os.environ.get("SIM_SCEN") and name not in _os.environ["SIM_SCEN"].split(","):
                continue
            t = truth.copy()
            eta = a_u.reindex(t.index.get_level_values(0)).values.copy()
            for k, b in beta.items():
                if not k.startswith("_"):
                    eta = eta + b * t[k].fillna(0).values
            mu = np.exp(eta)
            if beta.get("_detect"):
                mu = mu * (1 - 0.4 * t["now"].fillna(0).values)
            y = rng.negative_binomial(1, 1 / (1 + mu))  # NB2 with alpha = 1
            d = seen[HYD].copy()
            if WITH_PF:
                d["pf"] = np.clip(t["now"].values + rng.normal(0, PF_SD, len(t)), 0, 1)
            d["y"] = y
            ok = t["now"].notna().values
            d = d[ok].dropna()
            X = pd.get_dummies(d.index.get_level_values(0), drop_first=True, dtype=float)
            X.index = d.index
            X = pd.concat([d[TERMS], X], axis=1)
            X = sm.add_constant(X)
            try:
                f = sm.GLM(d.y, X, family=sm.families.NegativeBinomial(alpha=1.0)).fit()
            except Exception:
                continue
            for k in TERMS:
                results.append({"scenario": name, "rep": rep, "term": k, "est": f.params[k],
                                "p": f.pvalues[k], "n": len(d)})
        if rep % 10 == 0:
            print(f"rep {rep}", flush=True)
    r = pd.DataFrame(results)
    raw = _os.environ.get("SIM_RAW")
    if raw:
        r.to_csv(ROOT / raw, index=False)
    tab = r.groupby(["scenario", "term"]).agg(reject=("p", lambda p: (p < 0.05).mean()),
                                               mean_est=("est", "mean"), n=("n", "median")).reset_index()
    true = {(s, k): v for s, b in SCEN.items() for k, v in b.items() if not k.startswith("_")}
    tab["true"] = [true.get((s, k), 0.0) for s, k in zip(tab.scenario, tab.term)]
    L = ["# Memory Identifiability And Measurement-Error Simulation (Stage 032)", "",
         f"Built by `scripts/simulate_memory_032.py`; {REPS} replicates per scenario; real 1989-2019 "
         "hydrological histories of the Design 031 units; degraded wetness as the analyst's input. "
         "`reject` = share of replicates with p < 0.05.", "",
         "| Scenario | Term | True effect | Mean estimate | Reject rate | Median n |",
         "| --- | --- | ---: | ---: | ---: | ---: |"]
    for x in tab.itertuples():
        L.append(f"| {x.scenario} | {x.term} | {x.true:.2f} | {x.mean_est:.2f} | {x.reject:.2f} | {int(x.n)} |")
    OUT.write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
