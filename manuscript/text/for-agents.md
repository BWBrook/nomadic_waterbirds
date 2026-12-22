# Reproducing this paper

Read `manuscript/estimands.md` first. Every current number is in `manuscript/evidence/results.csv`, written by `scripts/final_071.py`, or in the record named in `manuscript/claims.csv`. Evidence for the withdrawn drafts is in `results_draft1.csv` and `results_draft2.csv` beside it.

## From raw data to the main numbers

1. Download `aws_1983_2019_1a.csv` from figshare (doi 10.6084/m9.figshare.11853387.v3) into `data/figshare/`.
2. Run, from the repository root with `uv run --with pandas --with numpy python -I`: `scripts/recheck_067.py ladder`, `scripts/final_071.py size`, then `scripts/final_071.py run`. All finish within minutes. The `run` step also reads the kept evidence of the second draft.
3. Run `manuscript/figures.py` with matplotlib and pandas, then `make -C manuscript check` and `make -C manuscript`.

Filters, in `recheck_067.visits(strict=True)` and `match`: programme EAWS; 2008 on, so counts from 2009; coordinates that move no more than 0.02 degrees; names not matching `BAD` or `Unnamed`; fullness unknown where birds were counted at 0% full or two readings disagree; at least 10% full now; at most 5% (refilled) or at least 50% (comparison) full the October before; each visit matched to one of the other kind at the same wetland within the stated width.

| Question | Claims | Code and record |
|---|---|---|
| Main estimates, samples, matching width | C35, C36, C37, C38 | `scripts/final_071.py`; `docs/recheck_067.md` |
| Other groups and new wetlands | C39, C40 | `scripts/final_071.py` |
| Checks, share of visits with birds, placebo | C41, C42, C43 | `scripts/final_071.py`; first placebo `docs/placebo_066.md` |
| False alarm rates | C44 | `scripts/final_071.py size` |
| Which visits are kept together | C50 | `scripts/final_071.py run` |
| Effect of each correction | C45, C48 | `scripts/recheck_067.py ladder` and `checks` |
| Clean re-test | C25, C46, C51 | `scripts/clean_060.py run`; `docs/plan_clean_060.md` |
| Matched pairs | C49 | `scripts/matched_pairs_058.py`; `docs/matched_pairs_058.md` |
| When dry lakes were recorded | C31 | `docs/frame_031_visits.csv` |
| Volunteer surveys | C10, C11, C12, C47 | `R/cs_test_044.R`, `R/cs_null_045.R`; `docs/cs_replication_044.md`; plan `docs/prespec_cs_043.md` |
| Lean of the first draft's model | C34 | `R/permutation_056.R`, `R/era_057.R` |
| Regional water | C14 | `R/regional_context_042.R` |
| Second draft, withdrawn | C21 to C24, C26 to C29, C32, C33 | `scripts/fresh_061.py`; `docs/fresh_result_061.md` |
| First draft and before, withdrawn | C01 to C08, C13, C30 | `docs/decision_log.md` |

## Easy mistakes

- Do not quote 36%, 70% or 78% fewer, or anything on recovery time. All are withdrawn.
- Do not quote the 25-point estimate without the 10-point one.
- "Unresolved" does not mean "no effect". The intervals are wide.
- The ratio is of (1 + count). It is not a ratio of bird numbers.
- In the public file, no lake among the 224 is recorded as 0% full before 2008. Do not mix earlier years into a drying comparison.
- `docs/taxonomy_concordance_031.csv` lacks both spoonbills and Caspian tern, because a filter for "sp." was read as a pattern. Current code uses the survey's own groups. The withdrawn analyses keep the fault.
- `scripts/fresh_061.py` matches water one way and its shuffle test is too lenient. It is kept as run.
- "New" wetlands are new places in the same survey.

## Still open

- The full texts of Kingsford, Roshier and Porter (2010), Roshier et al. (2002), Kingsford, Jenkins and Porter (2004) and Kingsford, Bino and Porter (2017) have not been read by the drafting system. The sentence crediting the 2010 paper with describing delayed fish-eater responses rests on the Codex review of the first draft, which reported reading page 879 and Figure 3. Check it against the paper.
- No one other than the drafting system has checked the current estimates, so every claim is provisional. Codex independently rebuilt the third draft's sample and reproduced its estimates (0.66 and 0.84) before the last data corrections, which moved them to 0.67 and 0.86.
- The bootstrap was tested on fish-eaters only, and gives slightly too many false alarms when errors are shared or carried over. It does not allow for dependence between years and within regions at once.
- Fish and other prey, water depth, and visibility over flooded plants were not measured.
