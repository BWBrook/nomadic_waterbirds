# Supplement: Fewer waterbirds after a dry year?

<div id="authors"></div>

## S1. Order of analysis

Dates and reasons for each decision are in the repository's decision log. All the analyses of birds against water history took place on 21 and 22 December 2026.

1. The project began as a general study of how waterbirds respond to water. Two AI systems from other companies reviewed the design, and the question was narrowed to recent water history at similar current water. The predictions in the Introduction date from then. That design also proposed tests of rising against falling water, of memory at several time scales and of regional scarcity.
2. The first models compared refilled lakes with every other lake, including dry ones. Ducks appeared to gain. Restricting the comparison to wet lakes removed that effect and produced a large apparent decline in fish-eaters.
3. Simulations showed that satellite error could create part of the decline, so water history was taken from the aerial observers instead.
4. The volunteer-survey test was fixed in advance and run (S3).
5. Terms were added to compare each lake with itself. Checks on observer error, confirmed water and time since drying followed. The first draft reported [78]{.C01 .superseded}% fewer fish-eaters.
6. Two independent reviews judged that draft unready. Our own checks confirmed that dry lakes were not recorded before 2008, that the model leaned towards declines (an average ratio of [0.78]{.C34} with shuffled labels, and [0.63]{.C34} on the later years alone), and that a few large flocks dominated some comparisons. Matched pairs of years at the same lake gave [0.59]{.C49} ([0.33]{.C49}–[1.07]{.C49}).
7. A clean re-test on [49]{.C25} lakes was fixed in advance, with that matched-pair result already known. It supported no change in any group (S4). Its plan said that the paper would then claim no drop.
8. We set that rule aside when we saw that the observers' own record allowed a test on wetlands outside the earlier models. The new plan dropped the satellite check and made fish-eaters alone the main test. While planning, we widened the definition of a new wetland from those never screened (20) to those outside the [224]{.C31} modelled lakes (60). Forty of the 60 had been screened with bird totals, and five had appeared in an earlier table of birds and water. No estimate from the sample had been seen. The test met its rule, and the second draft reported a confirmed decline.
9. A second pair of reviews found the faults in S2. One judged the headline partly supported and the other not supported. We checked the faults, corrected them and withdrew the claim of confirmation. A third pair of reviews agreed that the result is unresolved, and asked for better intervals, a fairer check of the tests and further data checks (S2). The estimates in the article come from that last revision. The lists of estimates were committed to the repository before they were computed, except the check on site merging and the two rows of rough power calculation, which were added after.

Results on rising against falling water, on memory at longer time scales, on prediction and on time since drying came from the withdrawn models, and we do not rely on them. In those models, refill history improved prediction slightly for unseen places ([0.002]{.C13 .superseded}) and made it worse for later years ([−0.052]{.C13 .superseded}, interval [−0.114]{.C13 .superseded} to [−0.004]{.C13 .superseded}). We have not tested how well the corrected model predicts.

## S2. What the second reviews found and what we did

| Finding | Checked | Action |
|---|---|---|
| Shuffle test too lenient | Yes, by simulation (below) | Replaced by a bootstrap over survey bands and years |
| Matching on water worked one way | Yes, [21]{.C48} of [187]{.C48} refilled visits had no match | Both kinds of visit must be matched |
| Spoonbills and Caspian tern left out by a text filter | Yes | Every record in the survey's groups is counted |
| Unsuitable and duplicated sites | Yes | Dropped or merged |
| The ratio is an index and not bird numbers | Agreed | Wording changed, and 0.5 or 2 added to counts in place of 1 (S5) |
| Some sites have no recorded area, or one that changes | Yes | Checked without them (S5) |
| Single years matter | Yes | Every year is shown (S5) |
| A planned stopping rule was set aside | Agreed | Stated in the article |
| Earlier results reported incompletely | Agreed | Tables below |

The third reviews led to these further changes.

| Finding | Checked | Action |
|---|---|---|
| Intervals did not match the test | Yes | Intervals now invert the test |
| The simulation did not use each test's own design | Yes | Repeated on each design, with a known zero effect |
| Contradictory fullness readings | Yes | Treated as unknown |
| New wetlands include unmapped sites | Yes, [18]{.C38} of [39]{.C38} | Both kinds shown separately (S5) |
| Change with matching width called larger than chance | Not supported by a fair method | Claim removed |
| Placebo read too strongly | Yes, last year's water had not been allowed for | Added, and called inconclusive |
| Result depends on which visits are kept together | Yes | Four choices shown (S5) |
| Merging of sites used unchecked map matches | Yes, no effect on the estimate | Shown (S5) |

Effect of the first corrections on the 25-point estimate, with symmetric bootstrap intervals from 999 draws. The last corrections, prompted by a third review, dropped sites named "Unnamed" and contradictory fullness readings. They gave [0.67]{.C35} for fish-eaters and [0.69]{.C39} for large waders.

| Correction, added in turn | Fish-eaters | Large waders |
|---|---|---|
| Second draft's sample | [0.64]{.C45} ([0.44]{.C45}–[0.91]{.C45}) | [0.76]{.C45} ([0.57]{.C45}–[1.02]{.C45}) |
| Match on water in both directions | [0.66]{.C45} ([0.45]{.C45}–[0.95]{.C45}) | [0.75]{.C45} ([0.54]{.C45}–[1.03]{.C45}) |
| Count every species in the group | [0.66]{.C45} ([0.46]{.C45}–[0.95]{.C45}) | [0.65]{.C45} ([0.47]{.C45}–[0.91]{.C45}) |
| Drop doubtful sites | [0.61]{.C45} ([0.39]{.C45}–[0.94]{.C45}) | [0.71]{.C45} ([0.49]{.C45}–[1.02]{.C45}) |
| Merge sites on one waterbody | [0.66]{.C45} ([0.45]{.C45}–[0.98]{.C45}) | [0.68]{.C45} ([0.47]{.C45}–[0.98]{.C45}) |

How often each test gave p below 0.05 when the true effect was exactly zero. Each cell is [2,000]{.C44} simulated data sets that keep the real pattern of refilling, with errors drawn from the real residuals. "Shared" is the share of the variation common to a band in a year. "Carried over" is a year-to-year correlation of 0.6. The intended rate is 5%. An earlier version of this check used cruder errors and gave higher rates for the shuffle test (docs/recheck_067.md).

| Test | Design | Independent errors | A quarter shared | A quarter shared, carried over | Half shared, carried over |
|---|---|---|---|---|---|
| Shuffle, second draft | 60 wetlands | [7.2]{.C44}% | [7.4]{.C44}% | [9.1]{.C44}% | [10.7]{.C44}% |
| Shuffle, second draft | 135 wetlands | [7.8]{.C44}% | [12.1]{.C44}% | [16.9]{.C44}% | [22.8]{.C44}% |
| Bootstrap used here | Within 25 points | [4.7]{.C44}% | [5.6]{.C44}% | [7.0]{.C44}% | [7.1]{.C44}% |
| Bootstrap used here | Within 10 points | [5.1]{.C44}% | [6.0]{.C44}% | [6.4]{.C44}% | [7.2]{.C44}% |

## S3. Volunteer surveys

The plan (docs/prespec_cs_043.md) required an interval wholly below 1, an estimate lower than satellite error would produce in 95% of simulations, and an estimate below 1 without the lake that had most refilled surveys. It set failure as an estimate of 1 or more, or an interval wholly above an aerial benchmark of [0.44]{.C12}.

| | Birdata (main test) | eBird |
|---|---|---|
| Surveys, refilled and comparison | [191]{.C10} and [1,249]{.C10} | [806]{.C10} and [6,494]{.C10} |
| Odds ratio for fish-eaters | [0.59]{.C10} ([0.43]{.C10}–[0.83]{.C10}) | [0.69]{.C10} ([0.46]{.C10}–[1.03]{.C10}) |
| Simulation threshold | [0.44]{.C10} | [0.62]{.C10} |
| Without the lake with most refilled surveys | [0.54]{.C47} ([0.37]{.C47}–[0.80]{.C47}) | [0.63]{.C47} ([0.43]{.C47}–[0.92]{.C47}) |
| Overlapping current water only | [0.49]{.C47} ([0.26]{.C47}–[0.90]{.C47}) | [0.44]{.C47} ([0.32]{.C47}–[0.60]{.C47}) |
| Surveys within 500 m | [0.57]{.C47} ([0.42]{.C47}–[0.79]{.C47}) | [0.65]{.C47} ([0.44]{.C47}–[0.98]{.C47}) |
| Ducks | [1.82]{.C47} ([1.12]{.C47}–[2.97]{.C47}) | [1.91]{.C47} ([1.28]{.C47}–[2.86]{.C47}) |
| Each lake compared with itself (added later) | [0.70]{.C11} ([0.49]{.C11}–[1.01]{.C11}) | [0.77]{.C11} ([0.50]{.C11}–[1.19]{.C11}) |
| Verdict | Inconclusive | Failed |

Simulations with no satellite error, added after the plan, still averaged [0.73]{.C47} in Birdata, probably because lakes that often dry out differ from the others in every year. The main model did not separate that from refilling. The benchmark came from an aerial model since withdrawn. The verdicts stand as written, but the test says less than we intended. eBird lists were rebuilt from public occurrence records, and we could not verify that they were complete.

## S4. The clean re-test, all results

Fixed in advance (docs/plan_clean_060.md). The p values are from shuffling and are not adjusted for five groups. None was below 0.05 after adjustment (fish-eaters, adjusted p = [1.00]{.C46}). The planned test of whether fish-eaters fell more than the other groups gave a ratio of [1.01]{.C51} (p = [0.97]{.C51}). A bootstrap over river regions gave 0.38–1.39 for fish-eaters. The shuffle test has since been found too lenient, which does not alter that outcome.

| Group | Typical lake, ratio | p | Total birds, ratio | p |
|---|---|---|---|---|
| Fish-eaters | [0.74]{.C46} ([0.45]{.C46}–[1.23]{.C46}) | [0.28]{.C46} | [0.32]{.C46} | [0.16]{.C46} |
| Ducks | [0.83]{.C46} ([0.44]{.C46}–[1.67]{.C46}) | [0.61]{.C46} | [1.20]{.C46} | [0.67]{.C46} |
| Herbivores | [0.56]{.C46} ([0.33]{.C46}–[1.01]{.C46}) | [0.05]{.C46} | [1.05]{.C46} | [0.96]{.C46} |
| Large waders | [0.84]{.C46} ([0.59]{.C46}–[1.21]{.C46}) | [0.35]{.C46} | [2.96]{.C46} | [0.17]{.C46} |
| Shorebirds | [0.74]{.C46} ([0.38]{.C46}–[1.38]{.C46}) | [0.36]{.C46} | [0.24]{.C46} | [0.44]{.C46} |

## S5. Every current estimate

Each ratio is the exponential of the adjusted difference in log(1 + count), with a 95% interval from inverting the bootstrap test. Below 1, the index was lower after a dry year.

| Group | All, within 25 points | All, within 10 points | New, within 25 points | New, within 10 points |
|---|---|---|---|---|
| Fish-eaters | [0.67]{.C35} ([0.47]{.C35}–[1.00]{.C35}) | [0.86]{.C36} ([0.61]{.C36}–[1.45]{.C36}) | [0.57]{.C40} ([0.37]{.C40}–[0.91]{.C40}) | [0.74]{.C40} ([0.46]{.C40}–[1.14]{.C40}) |
| Large waders | [0.69]{.C39} ([0.47]{.C39}–[1.00]{.C39}) | [0.87]{.C39} ([0.64]{.C39}–[1.37]{.C39}) | [0.50]{.C40} ([0.21]{.C40}–[0.99]{.C40}) | [0.85]{.C40} ([0.50]{.C40}–[1.38]{.C40}) |
| Ducks | [0.63]{.C39} ([0.35]{.C39}–[1.06]{.C39}) | [0.65]{.C39} ([0.34]{.C39}–[1.18]{.C39}) | [0.44]{.C40} ([0.20]{.C40}–[0.97]{.C40}) | [0.30]{.C40} ([0.16]{.C40}–[0.53]{.C40}) |
| Herbivores | [0.74]{.C39} ([0.39]{.C39}–[1.43]{.C39}) | [0.69]{.C39} ([0.38]{.C39}–[1.45]{.C39}) | [0.78]{.C40} ([0.39]{.C40}–[1.55]{.C40}) | [0.72]{.C40} ([0.34]{.C40}–[1.52]{.C40}) |
| Shorebirds | [0.80]{.C39} ([0.47]{.C39}–[1.34]{.C39}) | [0.79]{.C39} ([0.47]{.C39}–[1.38]{.C39}) | [0.85]{.C40} ([0.58]{.C40}–[1.22]{.C40}) | [1.10]{.C40} ([0.72]{.C40}–[1.77]{.C40}) |
| Fish-eaters against the other four | [0.95]{.C39} ([0.63]{.C39}–[1.41]{.C39}) | [1.15]{.C39} ([0.82]{.C39}–[1.66]{.C39}) | [0.93]{.C40} ([0.52]{.C40}–[1.78]{.C40}) | [1.11]{.C40} ([0.66]{.C40}–[1.78]{.C40}) |

New wetlands, split by whether the site could be matched to a mapped waterbody:

| Sample | Wetlands | Fish-eaters | Ducks |
|---|---|---|---|
| Mapped, within 25 points | [21]{.C38} | [0.78]{.C40} ([0.40]{.C40}–[1.64]{.C40}) | [0.53]{.C40} ([0.23]{.C40}–[1.27]{.C40}) |
| Mapped, within 10 points | [17]{.C38} | [1.25]{.C40} ([0.59]{.C40}–[2.25]{.C40}) | [0.57]{.C40} ([0.18]{.C40}–[1.74]{.C40}) |
| Unmapped, within 25 points | [18]{.C38} | [0.41]{.C40} ([0.13]{.C40}–[2.29]{.C40}) | [0.57]{.C40} ([0.05]{.C40}–[6.33]{.C40}) |
| Unmapped, within 10 points | [10]{.C38} | [0.60]{.C40} ([0.11]{.C40}–[3.20]{.C40}) | [0.26]{.C40} ([0.21]{.C40}–[0.33]{.C40}) |

The unmapped samples are too small for these intervals to be reliable. For ducks within 10 points, the interval leaves out 1 although the test itself gave p = [0.08]{.C40}.

Matching width:

| Current water matched | Wetlands | Fish-eaters | Large waders |
|---|---|---|---|
| Not at all | 138 | [0.65]{.C37} ([0.45]{.C37}–[0.98]{.C37}) | [0.74]{.C37} ([0.54]{.C37}–[1.00]{.C37}) |
| Within 25 points | 109 | [0.67]{.C35} ([0.47]{.C35}–[1.00]{.C35}) | [0.69]{.C39} ([0.47]{.C39}–[1.00]{.C39}) |
| Within 20 points | 105 | [0.66]{.C37} ([0.45]{.C37}–[0.98]{.C37}) | [0.66]{.C37} ([0.45]{.C37}–[0.95]{.C37}) |
| Within 15 points | 89 | [0.84]{.C37} ([0.58]{.C37}–[1.43]{.C37}) | [0.89]{.C37} ([0.66]{.C37}–[1.38]{.C37}) |
| Within 10 points | 87 | [0.86]{.C36} ([0.61]{.C36}–[1.45]{.C36}) | [0.87]{.C39} ([0.64]{.C39}–[1.37]{.C39}) |
| Within 5 points | 61 | [0.81]{.C37} ([0.49]{.C37}–[1.48]{.C37}) | [0.92]{.C37} ([0.64]{.C37}–[1.36]{.C37}) |

Which visits are kept together, 25-point match:

| Visits kept together | Main model | p | Within the same band and year | p |
|---|---|---|---|---|
| Same band and year | [0.67]{.C50} ([0.47]{.C50}–[1.00]{.C50}) | [0.05]{.C50} | [0.62]{.C50} ([0.42]{.C50}–[0.94]{.C50}) | [0.04]{.C50} |
| Same wetland | [0.67]{.C50} ([0.47]{.C50}–[0.96]{.C50}) | [0.03]{.C50} | [0.62]{.C50} ([0.37]{.C50}–[1.02]{.C50}) | [0.06]{.C50} |
| Same 2-degree square | [0.67]{.C50} ([0.45]{.C50}–[1.04]{.C50}) | [0.07]{.C50} | [0.62]{.C50} ([0.25]{.C50}–[1.67]{.C50}) | [0.26]{.C50} |
| Same year | [0.67]{.C50} ([0.45]{.C50}–[1.15]{.C50}) | [0.13]{.C50} | [0.62]{.C50} ([0.44]{.C50}–[1.35]{.C50}) | [0.18]{.C50} |

Each row of that table was run with its own random draws, so the first differs from the main result in the third decimal.

| Other checks, fish-eaters | Ratio | Wetlands | Refilled / comparison visits |
|---|---|---|---|
| Wetlands of the 10-point sample, visits within 25 | [0.75]{.C37} ([0.53]{.C37}–[1.20]{.C37}) | 87 | 109 / 215 |
| Without pelicans | [0.80]{.C41} ([0.62]{.C41}–[1.09]{.C41}) | 109 | 132 / 240 |
| Without pelicans, within 10 points | [0.98]{.C41} ([0.76]{.C41}–[1.50]{.C41}) | 87 | 100 / 168 |
| Pelicans only | [0.63]{.C41} ([0.43]{.C41}–[0.93]{.C41}) | 109 | 132 / 240 |
| Recorded completely dry a year before | [0.61]{.C41} ([0.41]{.C41}–[0.91]{.C41}) | 90 | 106 / 193 |
| Recorded area present and steady | [0.72]{.C41} ([0.50]{.C41}–[1.08]{.C41}) | 103 | 124 / 232 |
| Dry readings with a surveyed area unknown | [0.69]{.C41} ([0.49]{.C41}–[1.03]{.C41}) | 108 | 131 / 239 |
| The same, within 10 points | [0.90]{.C41} ([0.65]{.C41}–[1.54]{.C41}) | 86 | 99 / 167 |
| Sites merged only on checked map matches | [0.67]{.C41} ([0.47]{.C41}–[1.00]{.C41}) | 109 | 132 / 240 |
| The same, within 10 points | [0.86]{.C41} ([0.62]{.C41}–[1.46]{.C41}) | 87 | 100 / 168 |
| 0.5 added to counts, not 1 | [0.64]{.C41} ([0.43]{.C41}–[1.00]{.C41}) | 109 | 132 / 240 |
| 2 added to counts, not 1 | [0.71]{.C41} ([0.52]{.C41}–[0.99]{.C41}) | 109 | 132 / 240 |
| Without 2009 | [0.70]{.C41} ([0.48]{.C41}–[1.07]{.C41}) | 105 | 124 / 220 |
| Without 2010 | [0.62]{.C41} ([0.43]{.C41}–[0.93]{.C41}) | 103 | 124 / 212 |
| Without 2011 | [0.67]{.C41} ([0.47]{.C41}–[1.02]{.C41}) | 95 | 114 / 190 |
| Without 2012 | [0.82]{.C41} ([0.57]{.C41}–[1.16]{.C41}) | 95 | 110 / 192 |
| Without 2013 | [0.63]{.C41} ([0.43]{.C41}–[0.95]{.C41}) | 103 | 121 / 211 |
| Without 2014 | [0.68]{.C41} ([0.45]{.C41}–[1.02]{.C41}) | 107 | 124 / 228 |
| Without 2015 | [0.63]{.C41} ([0.41]{.C41}–[0.98]{.C41}) | 91 | 108 / 196 |
| Without 2016 | [0.84]{.C41} ([0.61]{.C41}–[1.19]{.C41}) | 70 | 82 / 134 |
| Without 2017 | [0.64]{.C41} ([0.41]{.C41}–[0.98]{.C41}) | 95 | 116 / 196 |
| Without 2018 | [0.73]{.C41} ([0.48]{.C41}–[1.23]{.C41}) | 102 | 122 / 214 |
| Without 2019 | [0.65]{.C41} ([0.43]{.C41}–[1.04]{.C41}) | 92 | 106 / 195 |
| Without 2012, within 10 points | [1.09]{.C41} ([0.71]{.C41}–[1.83]{.C41}) | 75 | 85 / 132 |
| Without 2016, within 10 points | [1.08]{.C41} ([0.73]{.C41}–[1.66]{.C41}) | 53 | 60 / 92 |
| Placebo: dry the year after | [1.12]{.C43} ([0.71]{.C43}–[1.81]{.C43}) | 74 | 89 / 145 |
| Placebo, allowing for the October before | [0.96]{.C43} ([0.53]{.C43}–[1.75]{.C43}) | 74 | 89 / 145 |

Fish-eaters were seen on [43]{.C42}% of refilled and [55]{.C42}% of comparison visits. The adjusted difference was [−6.4]{.C42} percentage points ([−13.6]{.C42} to [2.9]{.C42}) within 25 points of water and [−4.7]{.C42} ([−14.2]{.C42} to [4.8]{.C42}) within 10. Mean counts and mean fullness for each group are in manuscript/evidence/results.csv.

## S6. Regional water

We expected a steeper response to local water when the surrounding region was dry. No such interaction was convincing after allowing for the number of tests (smallest adjusted p value [0.09]{.C14}). This analysis used the withdrawn comparison period and would need repeating.

## S7. How AI was used

Claude (Anthropic; Opus 5.5 and Opus 5.6) proposed and ran the analyses, wrote the code and drafted the text. Codex (OpenAI; Astra 6.3) and Gemini (Google; Neon, and Carbon for the third draft) reviewed the design before the main models were fitted, and reviewed the first two drafts. Their reviews are kept word for word in the repository (docs/reviews). They also reviewed the third draft and agreed with its conclusion. This version answers that review. Barry W. Brook set the direction, required that all data be public, endorsed the question and chose to report the result as unresolved.
