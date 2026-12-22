# Recheck Of The Main Result After The Second Reviews (Stage 067)

Date: 2026-12-22. **The stage 061 result (fish-eaters about 36% fewer after a dry
October) does not stand as a confirmed effect.** Not pre-specified: each change follows a
fault that Codex or Gemini named after the result was known
(`docs/reviews/draft_065_*.md`). Code: `scripts/recheck_067.py`.

The paper quotes the final run of these estimates (`scripts/final_068.py`, 9,999 draws),
which differs from this page in the second decimal at most.

## Faults confirmed

- **The shuffle test was too lenient.** With no effect present and the real pattern of
  refilling kept, it found one at p < 0.05 in 11-19% of simulated data sets, not 5%.
  Codex got 8% with a simpler simulation. A bootstrap that keeps whole survey bands
  together in a year gave 5.5-7.7% and is used below.
- **Matching on current water worked one way only.** 21 of 187 refilled visits had no
  comparison visit within 25 points.
- **Species were dropped by a coding slip.** The filter for "sp." also removed both
  spoonbills and Caspian tern. Unidentified egrets and terns were left out too. The
  brief wrongly said spoonbills were counted.
- **Some sites should not have been used:** unnamed records, a drained reservoir, a
  mislocated sewage works, and rivers whose names were cut short. Parts of one waterbody
  were treated as separate wetlands.

## Fish-eaters with these fixed

Ratios compare log(1 + count), so they describe an index and not bird numbers.

| Check | Wetlands | Refilled / comparison visits | Ratio (95%) | p |
| --- | ---: | ---: | --- | ---: |
| **Main: current water within 25 points** | 112 | 135 / 244 | 0.66 (0.45-0.98) | 0.045 |
| Within 15 points | 92 | 105 / 184 | 0.81 (0.54-1.23) | 0.33 |
| Within 10 points | 90 | 103 / 171 | 0.84 (0.55-1.26) | 0.40 |
| Without pelicans | 112 | 135 / 244 | 0.80 (0.60-1.08) | 0.14 |
| Without 2012 | 98 | 113 / 196 | 0.80 (0.58-1.10) | 0.20 |
| Without 2016 | 72 | 84 / 137 | 0.82 (0.59-1.15) | 0.24 |
| Placebo: dry the year *after* the count | 74 | 89 / 145 | 1.12 (0.71-1.78) | 0.64 |
| Only wetlands outside the earlier models | 42 | 51 / 72 | 0.57 (0.36-0.90) | 0.019 |
| The same, within 10 points | 30 | 35 / 46 | 0.71 (0.47-1.07) | 0.11 |

The p value moves by about 0.005 between bootstrap runs.

The move from 25 to 10 points is larger than chance would give (ratio of ratios 1.28,
95% 1.08-1.63). About half of it comes from which wetlands remain: the 25-point visits on
the 10-point wetlands give 0.74 (0.49-1.11).

Large waders, now with spoonbills and all egrets: 0.68 (0.47-0.99) within 25 points and
0.85 (0.61-1.18) within 10. Ducks, herbivores and shorebirds are also below 1, with
intervals that include 1.

## Reading

Every version points to fewer fish-eaters after a dry year, and the placebo does not.
But the size depends on how closely current water is matched, and the evidence is
borderline at best. The data neither establish a legacy of drying nor rule one out.
