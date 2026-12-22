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
7. A clean re-test on [49]{.C25} lakes was fixed in advance, with that matched-pair result already known. It supported no change in any group (S4). Its plan said that the paper would then claim none.
8. We set that rule aside when we saw that the observers' own record allowed a test on wetlands outside the earlier models. The new plan dropped the satellite check and made fish-eaters alone the main test. While planning, we widened the definition of a new wetland from those never screened (20) to those outside the [224]{.C31} modelled lakes (60). Forty of the 60 had been screened with bird totals, and five had appeared in an earlier table of birds and water. No estimate from the sample had been seen. The test met its rule, and the second draft reported a confirmed decline.
9. A second pair of reviews found the faults in S2. One judged the headline partly supported and the other not supported. We checked the faults, corrected them and withdrew the claim of confirmation. The estimates in the article come from that correction. The list of final estimates was committed to the repository before they were computed.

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

Effect of each correction on the 25-point estimate, with bootstrap intervals throughout:

| Correction, added in turn | Fish-eaters | Large waders |
|---|---|---|
| Second draft's sample | [0.64]{.C45} ([0.44]{.C45}–[0.91]{.C45}) | [0.76]{.C45} ([0.57]{.C45}–[1.02]{.C45}) |
| Match on water in both directions | [0.66]{.C45} ([0.45]{.C45}–[0.95]{.C45}) | [0.75]{.C45} ([0.54]{.C45}–[1.03]{.C45}) |
| Count every species in the group | [0.66]{.C45} ([0.46]{.C45}–[0.95]{.C45}) | [0.65]{.C45} ([0.47]{.C45}–[0.91]{.C45}) |
| Drop doubtful sites | [0.61]{.C45} ([0.39]{.C45}–[0.94]{.C45}) | [0.71]{.C45} ([0.49]{.C45}–[1.02]{.C45}) |
| Merge sites on one waterbody | [0.66]{.C45} ([0.45]{.C45}–[0.98]{.C45}) | [0.68]{.C45} ([0.47]{.C45}–[0.98]{.C45}) |

How often each test gave p below 0.05 when there was no effect to find. Each row is [600]{.C44} simulated data sets that keep the real pattern of refilling. The intended rate is 5%.

| Shared within band and year | Carried over between years | Shuffle test, second draft | Shuffle test, rescaled | Bootstrap used here |
|---|---|---|---|---|
| none | none | [10.7]{.C44}% | [6.0]{.C44}% | [7.2]{.C44}% |
| a quarter | none | [11.8]{.C44}% | [6.8]{.C44}% | [5.5]{.C44}% |
| a quarter | strong | [16.7]{.C44}% | [11.2]{.C44}% | [7.7]{.C44}% |
| half | strong | [19.3]{.C44}% | [14.2]{.C44}% | [6.5]{.C44}% |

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

Simulations with no satellite error at all still averaged [0.73]{.C47} in Birdata, probably because lakes that often dry out differ from the others in every year. The main model did not separate that from refilling. The benchmark came from an aerial model since withdrawn. The verdicts stand as written, but the test says less than we intended. eBird lists were rebuilt from public occurrence records, and we could not verify that they were complete.

## S4. The clean re-test, all results

Fixed in advance (docs/plan_clean_060.md). The p values are from shuffling and are not adjusted for five groups. None was below 0.05 after adjustment. The shuffle test has since been found too lenient, which does not alter that outcome.

| Group | Typical lake, ratio | p | Total birds, ratio | p |
|---|---|---|---|---|
| Fish-eaters | [0.74]{.C46} ([0.45]{.C46}–[1.23]{.C46}) | [0.28]{.C46} | [0.32]{.C46} | [0.16]{.C46} |
| Ducks | [0.83]{.C46} ([0.44]{.C46}–[1.67]{.C46}) | [0.61]{.C46} | [1.20]{.C46} | [0.67]{.C46} |
| Herbivores | [0.56]{.C46} ([0.33]{.C46}–[1.01]{.C46}) | [0.05]{.C46} | [1.05]{.C46} | [0.96]{.C46} |
| Large waders | [0.84]{.C46} ([0.59]{.C46}–[1.21]{.C46}) | [0.35]{.C46} | [2.96]{.C46} | [0.17]{.C46} |
| Shorebirds | [0.74]{.C46} ([0.38]{.C46}–[1.38]{.C46}) | [0.36]{.C46} | [0.24]{.C46} | [0.44]{.C46} |

## S5. Every current estimate

Ratios of log(1 + count), with 95% bootstrap intervals. Below 1, the index was lower after a dry year.

| Group | All, within 25 points | All, within 10 points | New, within 25 points | New, within 10 points |
|---|---|---|---|---|
| Fish-eaters | [0.66]{.C35} ([0.45]{.C35}–[0.98]{.C35}) | [0.84]{.C36} ([0.55]{.C36}–[1.26]{.C36}) | [0.57]{.C40} ([0.36]{.C40}–[0.90]{.C40}) | [0.71]{.C40} ([0.47]{.C40}–[1.07]{.C40}) |
| Large waders | [0.68]{.C39} ([0.46]{.C39}–[1.00]{.C39}) | [0.85]{.C39} ([0.60]{.C39}–[1.20]{.C39}) | [0.48]{.C40} ([0.24]{.C40}–[0.95]{.C40}) | [0.80]{.C40} ([0.52]{.C40}–[1.23]{.C40}) |
| Ducks | [0.64]{.C39} ([0.38]{.C39}–[1.06]{.C39}) | [0.66]{.C39} ([0.38]{.C39}–[1.14]{.C39}) | [0.46]{.C40} ([0.23]{.C40}–[0.92]{.C40}) | [0.35]{.C40} ([0.18]{.C40}–[0.68]{.C40}) |
| Herbivores | [0.71]{.C39} ([0.38]{.C39}–[1.36]{.C39}) | [0.65]{.C39} ([0.33]{.C39}–[1.27]{.C39}) | [0.69]{.C40} ([0.35]{.C40}–[1.35]{.C40}) | [0.61]{.C40} ([0.32]{.C40}–[1.14]{.C40}) |
| Shorebirds | [0.82]{.C39} ([0.49]{.C39}–[1.39]{.C39}) | [0.82]{.C39} ([0.47]{.C39}–[1.43]{.C39}) | [0.93]{.C40} ([0.66]{.C40}–[1.30]{.C40}) | [1.26]{.C40} ([0.84]{.C40}–[1.88]{.C40}) |
| Fish-eaters against the other four | [0.93]{.C39} ([0.64]{.C39}–[1.36]{.C39}) | [1.13]{.C39} ([0.82]{.C39}–[1.56]{.C39}) | | |

| Check, fish-eaters | Ratio | Wetlands | Refilled / comparison visits |
|---|---|---|---|
| Main, within 25 points | [0.66]{.C35} ([0.45]{.C35}–[0.98]{.C35}) | 112 | 135 / 244 |
| No matching on current water | [0.64]{.C37} ([0.43]{.C37}–[0.96]{.C37}) | 141 | 186 / 361 |
| Within 20 points | [0.65]{.C37} ([0.44]{.C37}–[0.97]{.C37}) | 108 | 130 / 237 |
| Within 15 points | [0.81]{.C37} ([0.53]{.C37}–[1.23]{.C37}) | 92 | 105 / 184 |
| Within 10 points | [0.84]{.C36} ([0.55]{.C36}–[1.26]{.C36}) | 90 | 103 / 171 |
| Within 5 points | [0.81]{.C37} ([0.45]{.C37}–[1.44]{.C37}) | 61 | 66 / 91 |
| Wetlands of the 10-point sample, visits within 25 | [0.74]{.C37} ([0.48]{.C37}–[1.12]{.C37}) | 90 | 112 / 219 |
| Without pelicans | [0.80]{.C41} ([0.60]{.C41}–[1.08]{.C41}) | 112 | 135 / 244 |
| Pelicans only | [0.61]{.C41} ([0.40]{.C41}–[0.91]{.C41}) | 112 | 135 / 244 |
| Completely dry a year before | [0.60]{.C41} ([0.40]{.C41}–[0.91]{.C41}) | 93 | 109 / 197 |
| Recorded area present and steady | [0.70]{.C41} ([0.47]{.C41}–[1.04]{.C41}) | 106 | 127 / 236 |
| 0.5 added to counts, not 1 | [0.64]{.C41} ([0.41]{.C41}–[0.99]{.C41}) | 112 | 135 / 244 |
| 2 added to counts, not 1 | [0.69]{.C41} ([0.49]{.C41}–[0.98]{.C41}) | 112 | 135 / 244 |
| Within the same band and year | [0.61]{.C41} ([0.19]{.C41}–[1.93]{.C41}) | 112 | 135 / 244 |
| Visits kept together by 2-degree square | [0.66]{.C41} ([0.44]{.C41}–[1.00]{.C41}) | 112 | 135 / 244 |
| Without 2009 | [0.69]{.C41} ([0.45]{.C41}–[1.03]{.C41}) | 108 | 127 / 223 |
| Without 2010 | [0.62]{.C41} ([0.41]{.C41}–[0.93]{.C41}) | 106 | 127 / 216 |
| Without 2011 | [0.66]{.C41} ([0.44]{.C41}–[1.00]{.C41}) | 98 | 117 / 194 |
| Without 2012 | [0.80]{.C41} ([0.57]{.C41}–[1.12]{.C41}) | 98 | 113 / 196 |
| Without 2013 | [0.62]{.C41} ([0.41]{.C41}–[0.94]{.C41}) | 106 | 124 / 215 |
| Without 2014 | [0.67]{.C41} ([0.45]{.C41}–[1.00]{.C41}) | 110 | 127 / 232 |
| Without 2015 | [0.62]{.C41} ([0.40]{.C41}–[0.96]{.C41}) | 93 | 110 / 199 |
| Without 2016 | [0.82]{.C41} ([0.59]{.C41}–[1.15]{.C41}) | 72 | 84 / 137 |
| Without 2017 | [0.63]{.C41} ([0.41]{.C41}–[0.96]{.C41}) | 97 | 118 / 199 |
| Without 2018 | [0.73]{.C41} ([0.45]{.C41}–[1.19]{.C41}) | 104 | 124 / 216 |
| Without 2019 | [0.63]{.C41} ([0.40]{.C41}–[1.00]{.C41}) | 94 | 108 / 197 |
| Placebo: dry the year after | [1.12]{.C43} ([0.72]{.C43}–[1.75]{.C43}) | 74 | 89 / 145 |

Fish-eaters were seen on [43]{.C42}% of refilled and [54.5]{.C42}% of comparison visits. The adjusted difference was [−6.2]{.C42} percentage points ([−14.6]{.C42} to [2.2]{.C42}) within 25 points of water and [−4.4]{.C42} ([−12.4]{.C42} to [3.5]{.C42}) within 10.

## S6. Regional water

We expected a steeper response to local water when the surrounding region was dry. No such interaction was convincing after allowing for the number of tests (smallest adjusted p value [0.09]{.C14}). This analysis used the withdrawn comparison period and would need repeating.

## S7. How AI was used

Claude (Anthropic; Opus 5.5 and Opus 5.6) proposed and ran the analyses, wrote the code and drafted the text. Codex (OpenAI; Astra 6.3) and Gemini (Google; Neon) reviewed the design before the main models were fitted, and reviewed the first and second drafts. Their reviews are kept word for word in the repository (docs/reviews). Neither has reviewed this version. Barry W. Brook set the direction, required that all data be public, endorsed the question and chose to report the result as unresolved.
