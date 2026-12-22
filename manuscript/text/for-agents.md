# Reproducing this paper

Read `manuscript/estimands.md` first. Every current number is a row of `manuscript/evidence/results.csv`, built by `scripts/paper_evidence_064.py` from outputs under `artifacts/` (ignored by Git). The first draft's evidence is kept in `manuscript/evidence/results_draft1.csv`.

| Question | Claims | Code and record |
|---|---|---|
| Main result and samples | C21, C22, C23, C24, C28 | `scripts/fresh_061.py run`; plan `docs/plan_fresh_061.md`; result `docs/fresh_result_061.md` |
| Behaviour on shuffled labels | C29, C34 | `scripts/fresh_061.py calibrate`; old method `R/permutation_056.R`, `R/era_057.R` |
| Regional clustering | C32 | `scripts/fresh_check_062.py` |
| Sensitivity checks and species | C26, C27, C33 | `scripts/robust_063.py`; `docs/robust_063.md` |
| Clean re-test | C25 | `scripts/clean_060.py run`; `docs/plan_clean_060.md` |
| When dry lakes were recorded | C31 | `docs/frame_031_visits.csv` |
| Volunteer surveys | C10, C11, C12 | `R/cs_test_044.R`, `R/cs_null_045.R`; plan `docs/prespec_cs_043.md` |
| Regional water | C14 | `R/regional_context_042.R` |
| Withdrawn estimates | C01 to C08, C13, C30 | see `docs/decision_log.md` |

## Easy mistakes

- The 70% and 78% figures, and anything on recovery time, came from withdrawn models.
- In the public survey file, no lake in our set is recorded as 0% full before 2008. Do not mix earlier years into a drying comparison.
- The ratio is for (1 + count) at a typical wetland. It is not a ratio of total birds.
- "New" wetlands are new places, not a new survey.
- The sensitivity checks were chosen after the result was known.

## Still open

- The full texts of Kingsford, Roshier and Porter (2010), Roshier et al. (2002), Kingsford, Jenkins and Porter (2004) and Kingsford, Bino and Porter (2017) have not been read by the drafting system. The sentence crediting the 2010 review with describing delayed fish-eater responses rests on the Codex review of the first draft, which reported reading page 879 and Figure 3. Check it against the paper.
- Fish and other prey were not measured. Errors that persist between years, and visibility over flooded vegetation, were not tested.
