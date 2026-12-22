# Pre-specified Citizen-Science Replication Test (Stage 043)

Date: 2026-12-22. Written and pushed before any citizen-science detection was
related to lake history. The commit that adds this file is the time stamp.

**What was already known.** Overall Birdata detection rates by species had been
seen (`cs_table_032_summary.md`), but not split by lake history. The survey
counts below were made without reading species or detection columns
(`scripts/cs_design_043.py`).

## Claim under test

At similar current water, fish-eating birds are scarcer on lakes that were dry
about a year earlier than on lakes that were already at least half full
(`aerial_history_040.md`).

## Data

- **Birdata (primary):** 2-ha 20-minute and 500 m area searches.
- **eBird, GBIF copy (secondary):** checklists with at least 5 species.
- Surveys within 200 m of one of the 224 Design 031 lakes, duplicates removed.
- Species: the 10 aerial piscivores in `taxonomy_concordance_031.csv`, keeping
  those seen in at least 20 of the surveys used.

| | Refilled surveys (lakes) | Sustained surveys (lakes) | Refilled share from one lake |
| --- | ---: | ---: | ---: |
| Birdata | 191 (34) | 1,249 (62) | 37% |
| eBird | 806 (30) | 6,494 (79) | 39% |

## Comparison

Aerial water records do not cover these survey dates, so history comes from the
satellite. Wetness is relative to each lake's own 99th percentile.

- Current wetness: the wettest reading this month or last, at least 0.1.
- **Refilled:** mean wetness 11-13 months earlier at most 0.05.
- **Sustained:** mean wetness 11-13 months earlier at least 0.5.

## Model

Seen or not seen, per species and survey: binomial mixed model (`glmmTMB`).

- Fixed: species; a 3-df spline of current wetness per species; season (sine and
  cosine of month); refill; Birdata adds protocol, eBird adds log(1 + number
  of non-waterbird species) as effort.
- Random: refill effect by lake; species by lake; species by year; lake-month.
- eBird adds a random observer effect.

If the fit fails, the lake-varying refill effect is dropped first and this is
reported.

## Prediction

The refill odds ratio (OR) is below 1. The benchmark is the aerial data analysed
on the same scale with the same satellite history: **OR 0.44 (0.32-0.60)**.
With the aerial observers' own history it is 0.28 (0.18-0.46). At the benchmark
effect, with lake-to-lake variation, simulated power is 96% for Birdata (24
runs) and 100% for eBird (8 runs). These figures are optimistic, because they
borrow the aerial survey's detection rates.

## Satellite-error null

Satellite error can create a false deficit (`null_refill_037.md`). For each
dataset, detections are simulated from a fitted model with current water and no
refill effect. The wetness record is then degraded, the surveys are reclassified
and the model is refitted, 40 times at the `base` and at the `noise` error
levels. The stricter of the two 5th percentiles is the threshold.

## Verdict, for each dataset

1. **Replicates** if all three hold:
   - the 95% interval for the OR lies below 1;
   - the OR is below the satellite-error threshold;
   - the OR stays below 1 when the lake with most refilled surveys is dropped.
2. **Fails to replicate** if the OR is 1 or more, or if the whole 95% interval lies
   above the benchmark OR of 0.44 without meeting rule 1.
3. **Inconclusive** otherwise. An effect that clears zero but not the
   satellite-error threshold falls here, not under "replicates".

The Birdata verdict is the headline. eBird can support or weaken it but cannot
replace it. Both verdicts are reported whatever they show.

## Secondary checks, which do not change the verdict

- **Specificity:** the same model for the aerial duck species. In the aerial data
  ducks show no clear deficit, so the piscivore effect should be more negative.
- **Overlap:** only surveys whose current wetness lies in the range shared by both
  groups (0.37-0.99 for Birdata, 0.47-0.92 for eBird).
- **Distance:** surveys within 500 m of the lake.

Anything else is exploratory and will be labelled so. Any departure from this
plan is listed in the results.
