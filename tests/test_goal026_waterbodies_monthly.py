"""Unit checks for the DEA Waterbodies monthly aggregation (Decision Memo 027)."""
import importlib.util
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

pytest.importorskip("geopandas")
spec = importlib.util.spec_from_file_location(
    "wbh", Path(__file__).resolve().parents[1] / "scripts/waterbodies_hydrology_026.py")
wbh = importlib.util.module_from_spec(spec)
spec.loader.exec_module(wbh)


def series(rows):
    d = pd.DataFrame(rows, columns=["date", "pc_wet"])
    d["date"] = pd.to_datetime(d.date, utc=True)
    return d


def test_missing_months_are_not_dry_and_novelty_follows_dry_run():
    d = series([("1987-01-10", 0.0), ("1987-02-10", 0.0), ("1987-03-10", None),
                ("1987-04-10", 40.0), ("1987-04-26", 60.0)])
    g = wbh.monthly(d).set_index("month")
    m = lambda s: pd.Period(s, "M")
    assert np.isnan(g.loc[m("1987-03"), "prop_wet"])          # blank scene stays missing
    assert g.loc[m("1987-03"), "quality"] == "missing"
    assert g.loc[m("1987-04"), "prop_wet"] == pytest.approx(0.5)
    assert g.loc[m("1987-04"), "n_valid"] == 2
    assert g.loc[m("1987-04"), "consecutive_dry_months_prior"] == 2  # missing month neither breaks nor extends
    assert bool(g.loc[m("1987-04"), "novel_after_dry_flag"])
    assert np.isnan(g.loc[m("1987-05"), "prop_wet"])          # unobserved month is not zero
