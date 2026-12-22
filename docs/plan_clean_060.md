# Plan: One Clean Test Of The Refill Effect (Stage 060)

Date: 2026-12-22. Pushed before the script was run on the real histories. Both
reviews of the first draft asked for this test (`reviews/draft_054_*.md`).

**What was already known.** Many earlier estimates on overlapping data had been
seen, including matched pairs for 2009-2019 (`matched_pairs_058.md`: fish-eaters
0.59, 0.33-1.07 per lake). This is a disciplined re-test, not an independent one.
Sample sizes and shuffled histories were examined while choosing the method. The
real estimates from this method were not.

## Sample

Fixed without reference to bird counts (`scripts/clean_060.py`, `data`):

- Counts from 2009-2019, so that both the count and the October before it fall in
  the period when dry lakes were recorded.
- Lakes with a name and satellite-observer agreement on water of at least 0.3.
  Channels, bores, a drained reservoir and a wrongly located site are dropped,
  as are visits that missed part of a merged lake.
- At least 10% full by the observers, and holding water by satellite.
- *Refilled*: at most 5% full the previous October. *Comparison*: at least 50% full.
- Only lakes seen in both states, and only comparison years within 25 points of
  fullness of one of that lake's refilled years.

This leaves 175 lake-years on 49 lakes, of which 65 are refilled.

## Method

- **Primary, the typical lake:** least squares on log(1 + total count of the group),
  with an effect for every lake and every year, and current water from both
  observers and satellite. The result is a ratio for a typical lake.
- **Secondary, total birds:** Poisson quasi-likelihood with the same terms. It is
  dominated by large gatherings.
- **Significance:** the refill label is shuffled among each lake's own years (2,000
  shuffles, 500 for the secondary). Intervals for the primary come from inverting
  this test. A bootstrap over river regions is also shown.

On 200 shuffled histories both methods averaged a ratio of 0.94 to 1.02, so
neither leans towards a drop. Bootstrap intervals over lakes were too narrow, which
is why shuffles decide. The primary has 90% of shuffled ratios for fish-eaters
between about 0.66 and 1.55, so it can miss drops smaller than about 40%.

## Rules

1. **A drop in fish-eaters at a typical lake is supported** if the primary ratio is
   below 1 and its shuffle p value, Holm-adjusted for five groups, is below 0.05.
   Otherwise the paper makes no such claim.
2. **The drop is specific to fish-eaters** only if fish-eaters fall more than the
   average of the other four groups, with a shuffle p value below 0.05.
3. **A loss of large gatherings** may be reported from the secondary method if its
   Holm-adjusted p value is below 0.05. It is labelled secondary.
4. Results for all five groups and both methods are reported whatever they show.
   The other groups are judged by the same rule as fish-eaters.

## Result (added after the run)

| Group | Typical lake: ratio (95% interval), p | Total birds: ratio, p |
| --- | --- | --- |
| Fish-eaters | 0.74 (0.45-1.23), 0.28 | 0.32, 0.16 |
| Ducks | 0.83 (0.44-1.67), 0.61 | 1.20, 0.67 |
| Herbivores | 0.56 (0.33-1.01), 0.05 | 1.05, 0.96 |
| Large waders | 0.84 (0.59-1.21), 0.35 | 2.96, 0.17 |
| Shorebirds | 0.74 (0.38-1.38), 0.36 | 0.24, 0.44 |

No Holm-adjusted p value was below 0.25. Rule 1 is not met, so this test does not
support a drop in fish-eaters. Rules 2 and 3 are not met either.
