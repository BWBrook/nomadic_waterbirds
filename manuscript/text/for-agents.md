# Reproducing this paper

Read `manuscript/estimands.md` first. Every quoted number is a row of `manuscript/evidence/results.csv`, built by `scripts/paper_evidence_053.py` from model outputs under `artifacts/` (ignored by Git). Run R fits with `OMP_NUM_THREADS=1`; nested threads overload the machine.

| Question | Claims | Code |
|---|---|---|
| Lakes, visits and exclusions | C02 | `scripts/frame_031.py`, `scripts/aerial_table_032.py` |
| Refill ratio, each lake compared with itself | C01, C03 | `R/within_lake_046.R aerial <guild> all` |
| By species; differences between groups | C04 | `R/species_within_052.R` |
| Confirmed water | C05 | `R/aerial_confirmed_048.R` |
| Dispersal after rain | C06 | `R/dispersal_check_051.R` |
| Observer error | C07 | `R/null_observer_047.R` |
| Years since dry | C08 | `R/recovery_049.R`; plan in `docs/recovery_049.md` |
| Volunteer surveys | C10, C11, C12 | `scripts/cs_design_043.py`, `R/cs_test_044.R`, `R/cs_null_045.R`; plan in `docs/prespec_cs_043.md` |
| Held-out prediction | C13 | `R/validate_aerial_history_041.R` |
| Regional water | C14 | `R/regional_context_042.R` |

## Easy mistakes

- `R/fit_guild_033.R` and `docs/validation_034_summary.md` use a comparison group that includes dry lakes. Their refill results do not answer the paper's question.
- Models without the lake-average terms (`R/aerial_history_040.R`) mix differences between lakes into the refill effect.
- Satellite-based history creates false deficits (`docs/null_refill_037.md`).
- Several R scripts evaluate the setup lines of `R/aerial_history_040.R`, which assigns `a`, `g`, `v`, `d` and `f`. Set your own variables afterwards.
- The held-out test (C13) used the simpler model.

## Still open

Fish were not measured. Errors that persist between years were not simulated. The review by Kingsford, Roshier and Porter (2010, doi 10.1071/MF09088) and the full text of Kingsford, Jenkins and Porter (2004) have not been read, and could change what the paper can call new.
