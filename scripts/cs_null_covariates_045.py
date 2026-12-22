"""Degraded-wetness survey designs for the satellite-error null of docs/prespec_cs_043.md.

Observed wetness is the truth. Each replicate degrades it at the `base` or
`noise` error level (stages 032 and 039) and reclassifies every survey.
Writes artifacts/cs_043/all_surveys.csv and null_<level>_<rep>.csv.
"""
import multiprocessing as mp
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import cs_design_043 as cd  # noqa: E402
import simulate_memory_032 as sm  # noqa: E402

REPS = 40
LEVELS = sys.argv[1:] or ["base", "noise"]  # "none" adds no error: a check on the simulation itself


def noise(rel, _veg, rng):  # as the "noise" level in null_covariates_037.py
    r = rel.copy()
    r[rng.random(len(r)) < 0.15] = np.nan
    return np.clip(r + rng.normal(0, 0.15, len(r)), 0, 1).where(r.notna())


def rel_table() -> pd.DataFrame:
    keep = {}
    orig = cd.history
    cd.history = lambda w: keep.setdefault("w", w) is None or (w, w)
    cd.wetness()
    cd.history = orig
    return keep["w"]


def one(job):
    level, rep = job
    rng = np.random.default_rng([45, level == "noise", rep])
    w = rel_table()
    u = pd.read_csv(ROOT / "docs/frame_031_units.csv")
    natural = set(u.loc[u.wetland_class == "natural", "uid"])
    f = {"base": sm.degrade, "noise": noise, "none": lambda r, _v, _g: r}[level]
    dw = pd.DataFrame({c: f(w[c], c in natural, rng) for c in w}, index=w.index)
    dw.index.name, dw.columns.name = "month", "support_id"
    e = cd.surveys()
    d = cd.attach(e[e.lake_dist_m <= 200][["event_id", "uid", "m"]], *cd.history(dw))
    d[d.state != "other"][["event_id", "now", "state"]].to_csv(cd.OUT / f"null_{level}_{rep}.csv", index=False)


if __name__ == "__main__":
    e = cd.surveys()
    d = cd.attach(e[e.lake_dist_m <= 200], *cd.wetness())
    d[d.now.notna()].to_csv(cd.OUT / "all_surveys.csv", index=False)
    with mp.get_context("fork").Pool(8) as p:
        p.map(one, [(lv, r) for lv in LEVELS for r in range(1, REPS + 1)])
