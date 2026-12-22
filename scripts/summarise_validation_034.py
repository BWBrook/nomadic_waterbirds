"""Summarise blocked validation (Design 031, section 7) and calibrate history terms.

1. Out-of-sample gain. For each guild, fold type and model step (now vs static,
   hist vs now, histreg vs hist), held-out per-row log scores are paired on
   identical rows and summed within unit x species (the unit of independent
   replication). Reported: the median paired gain per unit-species, the share
   of unit-species that improve, and a 95% interval for the mean gain from a
   cluster bootstrap over units (2,000 draws). Raw sums are not used, because
   a handful of very large flocks dominate them.
2. Within-unit anomaly skill: Spearman correlation between predicted and
   observed counts across held-out years within a unit-species (>= 6 years),
   averaged, by model.
3. Calibrated significance of history terms. The null z distribution for each
   term comes from simulations with an instantaneous true response and
   degraded wetness (artifacts/sim_032/null_raw.csv, scenarios A and A2). A
   fitted term is called supported only if its |z| exceeds the 97.5th
   percentile of the null |z| (one-sided in the direction leakage cannot
   produce, if the null mean is shifted).

Writes docs/validation_034_summary.md.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parents[1]
VAL = ROOT / "artifacts/validation_034"
MOD = ROOT / "artifacts/models_033"
NULL = ROOT / "artifacts/sim_032/null_raw.csv"
OUT = ROOT / "docs/validation_034_summary.md"
STEPS = [("now", "static"), ("hist", "now"), ("histreg", "hist")]
TERMS = {"refill": "refill", "drying": "drying", "filling": "filling", "w7_12_w": "w7_12", "w13_24_w": "w13_24"}


def boot_mean(x: pd.Series, groups: pd.Series, n: int = 2000, seed: int = 1) -> tuple[float, float]:
    rng = np.random.default_rng(seed)
    by = x.groupby(groups.values).sum()
    cnt = x.groupby(groups.values).size()
    idx = np.arange(len(by))
    means = []
    for _ in range(n):
        s = rng.choice(idx, len(idx))
        means.append(by.values[s].sum() / cnt.values[s].sum())
    return tuple(np.percentile(means, [2.5, 97.5]))


def main() -> None:
    L = ["# Blocked Validation And Calibrated History Terms (Stage 034)", "",
         "Built by `scripts/summarise_validation_034.py` from `R/validate_guild_034.R` and "
         "`R/fit_guild_033.R`. Gains are held-out log-score differences per held-out row "
         "(positive = the richer model predicts better).", "",
         "**The refill rows in sections 3 and 4 do not test H1.** Their reference class includes dry lakes. "
         "See refill_check_035.md for the comparison at matched current water. The section 4 thresholds come from "
         "single-species simulations and are approximate for multi-species guild models.", "",
         "## 1. Out-of-sample gain by model step", "",
         "| Guild | Fold type | Step | Rows | Mean gain/row (95% CI, unit bootstrap) | Median gain per unit-species | Share improved |",
         "| --- | --- | --- | ---: | --- | ---: | ---: |"]
    anom_rows, gains = [], []
    for f in sorted(VAL.glob("*_preds.parquet")):
        p = pd.read_parquet(f)
        g = p.guild.iloc[0]
        w = p.pivot_table(index=["fold_type", "fold_id", "uid", "species", "year"], columns="model",
                          values="ld").reset_index()
        for ft, x in w.groupby("fold_type"):
            for new, old in STEPS:
                if new not in x or old not in x:
                    continue
                d = (x[new] - x[old]).dropna()
                xx = x.loc[d.index]
                lo, hi = boot_mean(d, xx.uid)
                gains.append((g, ft, new, d.mean(), lo))
                us = d.groupby([xx.uid.values, xx.species.values]).sum()
                L.append(f"| {g} | {ft} | {new} vs {old} | {len(d):,} | {d.mean():+.3f} ({lo:+.3f}, {hi:+.3f}) | "
                         f"{us.median():+.3f} | {(us > 0).mean():.2f} |")
        q = p[p.fold_type.isin(["band", "region"])]
        for m, x in q.groupby("model"):
            r = x.groupby(["fold_id", "uid", "species"]).apply(
                lambda z: stats.spearmanr(z.mu, z["count"]).statistic if len(z) >= 6 and z["count"].std() > 0
                else np.nan, include_groups=False)
            anom_rows.append({"guild": g, "model": m, "mean_rho": np.nanmean(r), "n": int(r.notna().sum())})
    L += ["", "## 2. Within-unit anomaly skill (band and region folds)", "",
          "| Guild | static | now | hist | histreg | unit-species |", "| --- | ---: | ---: | ---: | ---: | ---: |"]
    if anom_rows:
        a = pd.DataFrame(anom_rows).pivot(index="guild", columns="model", values="mean_rho")
        n = pd.DataFrame(anom_rows).groupby("guild").n.max()
        for g, r in a.iterrows():
            L.append(f"| {g} | " + " | ".join(f"{r.get(m, np.nan):.3f}" for m in
                                               ["static", "now", "hist", "histreg"]) + f" | {n[g]} |")
    # pre-registered rule (Design 031, section 7)
    L += ["", "## 3. Pre-registered test: history versus current water alone", "",
          "Success needs a held-out gain in at least 2 of 4 fold types and the same refill sign in at least "
          "80% of folds. `CI > 0` counts fold types whose whole interval is positive.", "",
          "| Guild | Fold types with mean gain > 0 | Fold types with CI > 0 | Refill sign agreement | "
          "Median refill estimate | Folds | Passes |", "| --- | ---: | ---: | ---: | ---: | ---: | --- |"]
    for f in sorted(VAL.glob("*_foldcoefs.csv")):
        c = pd.read_csv(f)
        c = c[(c.model == "hist") & (c.term == "refill")]
        g = c.guild.iloc[0]
        gg = [x for x in gains if x[0] == g and x[2] == "hist"]
        pos, sure = sum(x[3] > 0 for x in gg), sum(x[4] > 0 for x in gg)
        agree = max((c.est > 0).mean(), (c.est < 0).mean())
        L.append(f"| {g} | {pos} of {len(gg)} | {sure} of {len(gg)} | {agree:.2f} | {c.est.median():+.3f} | "
                 f"{len(c)} | {'yes' if pos >= 2 and agree >= 0.8 else 'no'} |")
    bad = pd.concat([pd.read_csv(f) for f in VAL.glob("*_scores.csv")])
    ok = bad.converged & bad.pdHess
    L += ["", f"Fits: {len(bad)}; not converged or without a positive-definite Hessian: {int((~ok).sum())}"
          + (" (" + ", ".join(f"{r.guild} {r.fold} {r.model}" for r in bad[~ok].itertuples()) + ")." if (~ok).any() else ".")]
    # 4. calibrated history terms
    L += ["", "## 4. History terms against the measurement-error null", "",
          "Null: |z| of each term when the true response is instantaneous but wetness is degraded "
          "(scenarios A and A2, simulation). `null97.5` is the 97.5th percentile of null |z|; `null mean est` "
          "shows the direction leakage pushes the estimate.", "",
          "| Guild | Model | Term | Estimate | z | null97.5 | null mean est | Supported |",
          "| --- | --- | --- | ---: | ---: | ---: | ---: | --- |"]
    if NULL.exists():
        nl = pd.read_csv(NULL)
        nl["z"] = stats.norm.isf(nl.p / 2) * np.sign(nl.est)
        thr = nl.groupby("term").agg(q=("z", lambda z: np.percentile(np.abs(z), 97.5)), m=("est", "mean"))
        for f in sorted(MOD.glob("*_hist*_coef.csv")):
            c = pd.read_csv(f)
            for _, r in c[c.term.isin(TERMS)].iterrows():
                t = TERMS[r.term]
                q, m = thr.loc[t, "q"], thr.loc[t, "m"]
                z = r["z value"]
                ok = abs(z) > q or (np.sign(z) != np.sign(m) and abs(z) > 1.96)
                L.append(f"| {r.guild} | {r.model} | {r.term} | {r.Estimate:+.3f} | {z:+.2f} | {q:.2f} | "
                         f"{m:+.3f} | {'yes' if ok else 'no'} |")
    OUT.write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
