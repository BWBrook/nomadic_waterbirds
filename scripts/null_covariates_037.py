"""Degraded hydrology replicates for the matched-water refill null (stage 037).

Treats the observed 1987-2025 series as the truth, degrades it with the error
model of simulate_memory_032.py, and recomputes now, refill and sustained.
`pf` is an independent noisy reading of true current water (sd 0.25), standing
in for the aerial percent full. Writes artifacts/null_037/cov_<level>_<rep>.csv.
"""
import multiprocessing as mp
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import hydro_windows_032 as hw  # noqa: E402
import simulate_memory_032 as sm  # noqa: E402

REPS = 40
LEVEL = sys.argv[1] if len(sys.argv) > 1 else "base"  # "base" as in stage 032, "harsh" or "noise"
if LEVEL == "harsh":  # more gaps, near-total concealment in old wet spells, noisier readings
    def degrade(rel, vegetated, rng):
        r = rel.copy()
        r[rng.random(len(r)) < 0.25] = np.nan
        if vegetated:
            wet = (rel >= hw.WET).values
            age = np.zeros(len(wet))
            for i in range(1, len(wet)):
                age[i] = age[i - 1] + 1 if wet[i] else 0
            r = r * (1 - 0.9 * np.clip(age / 6, 0, 1) * rng.uniform(0.5, 1, len(r)))
        return np.clip(r + rng.normal(0, 0.08, len(r)), 0, 1).where(r.notna())
    sm.degrade, sm.PF_SD = degrade, 0.35
if LEVEL == "noise":  # no concealment (stage 039 finds none in the real record), noisier satellite reading
    def degrade(rel, vegetated, rng):
        r = rel.copy()
        r[rng.random(len(r)) < 0.15] = np.nan
        return np.clip(r + rng.normal(0, 0.15, len(r)), 0, 1).where(r.notna())
    sm.degrade, sm.PF_SD = degrade, 0.30


def one(rep: int) -> None:
    rng = np.random.default_rng([37, rep])
    m, _ = hw.load_monthly()
    m = m[m.unit_type == "lake"]
    u = pd.read_csv(ROOT / "docs/frame_031_units.csv")
    natural = set(u.loc[u.wetland_class == "natural", "uid"])
    series = {s: g.set_index("t").rel.sort_index() for s, g in m.groupby("support_id")}
    d = sm.build(series, {s: s in natural for s in series}, rng, True)[["unit_id", "year", "now", "refill", "sustained"]]
    w = pd.read_parquet(hw.OUT, columns=["unit_id", "year", "now"]).rename(columns={"now": "true_now"})
    d = d.merge(w, on=["unit_id", "year"]).rename(columns={"unit_id": "uid"})
    d["pf"] = np.clip(d.true_now + rng.normal(0, sm.PF_SD, len(d)), 0, 1)
    d.to_csv(ROOT / f"artifacts/null_037/cov_{LEVEL}_{rep}.csv", index=False)


if __name__ == "__main__":
    with mp.get_context("fork").Pool(7) as p:
        p.map(one, range(1, REPS + 1))
