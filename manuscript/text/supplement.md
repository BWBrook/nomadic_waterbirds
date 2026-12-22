# Supplement: Fewer fish-eating birds, led by pelicans, on Australian wetlands that were dry a year earlier

<div id="authors"></div>

## S1. Order of analysis

Dates and reasons for each decision are in the repository's decision log. All steps took place on 21 and 22 December 2026.

1. The project began as a general study of how waterbirds respond to water. Two AI systems from other companies reviewed the design, and the question was narrowed to recent water history at similar current water. The predictions in the Introduction date from then. That design also proposed tests of rising against falling water, of memory at several time scales and of regional scarcity.
2. The first models compared refilled lakes with every other lake, including dry ones. Ducks appeared to gain. Restricting the comparison to wet lakes removed that effect and produced a large apparent decline in fish-eaters.
3. Simulations showed that satellite error could create part of the decline, so water history was taken from the aerial observers instead.
4. The volunteer-survey test was fixed in advance and run (S2).
5. Terms were added to compare each lake with itself. Further checks on observer error, confirmed water and time since drying followed. A first draft reported [78]{.C01 .superseded}% fewer fish-eaters.
6. Two independent reviews judged that draft unready. Our own checks confirmed that dry lakes were not recorded before 2008, that the model leaned towards declines, and that a few large flocks dominated some comparisons.
7. A clean re-test on [49]{.C25} lakes was fixed in advance. It did not support a decline ([0.74]{.C25}, [0.45]{.C25}–[1.23]{.C25}, p = [0.28]{.C25}).
8. We then found that the observers' own record allowed a test on wetlands we had not analysed. The rules were fixed in advance and the test was run. It confirmed a decline.

While planning step 8 we changed the definition of a new wetland. It first excluded wetlands that had only been screened for a map match, which left 20. We widened it to every wetland outside the [224]{.C31} lakes whose birds had been related to water history. This was done before any result was seen.

Results on rising against falling water, on memory at longer time scales, on held-out prediction and on time since drying came from the withdrawn models. We do not rely on them. In the last versions of those models, refill history improved prediction slightly for unseen places and not for later years.

## S2. Volunteer surveys

The plan (docs/prespec_cs_043.md) required an interval wholly below 1, an estimate lower than satellite error would produce in 95% of simulations, and an estimate below 1 without the most influential lake. It set failure as an estimate of 1 or more, or an interval wholly above an aerial benchmark of [0.44]{.C12}.

| | Birdata (main test) | eBird |
|---|---|---|
| Surveys, refilled and comparison | [191]{.C10} and [1,249]{.C10} | [806]{.C10} and [6,494]{.C10} |
| Odds ratio for fish-eaters | [0.59]{.C10} ([0.43]{.C10}–[0.83]{.C10}) | [0.69]{.C10} ([0.46]{.C10}–[1.03]{.C10}) |
| Simulation threshold | [0.44]{.C10} | [0.62]{.C10} |
| Verdict | Inconclusive | Failed |

The simulated threshold also reflects lasting differences between lakes, which the model did not separate from refilling. The benchmark came from an aerial model that has since been withdrawn. The verdicts stand as written, but the test says less than we intended. In both datasets ducks were reported more often near refilled lakes, which the aerial counts do not show. eBird lists were rebuilt from public occurrence records, and we could not verify that they were complete.

## S3. Every sensitivity check

All checks were made after the main result was known. Ratios are for log(1 + count) with the same method. The full table, including single species and large waders, is in docs/robust_063.md.

| Check, fish-eaters | New wetlands | All wetlands |
|---|---|---|
| Main result | [0.61]{.C23} ([0.44]{.C23}–[0.84]{.C23}) | [0.64]{.C21} ([0.49]{.C21}–[0.84]{.C21}) |
| Without pelicans | [0.68]{.C33} ([0.50]{.C33}–[0.92]{.C33}) | [0.76]{.C26} ([0.59]{.C26}–[1.01]{.C26}) |
| Without gulls and terns | [0.74]{.C33} ([0.55]{.C33}–[1.01]{.C33}) | [0.63]{.C26} ([0.49]{.C26}–[0.80]{.C26}) |
| Water matched within 10 points | [0.73]{.C33} ([0.53]{.C33}–[1.02]{.C33}) | [0.77]{.C26} ([0.56]{.C26}–[1.06]{.C26}) |
| At least half full now | [0.61]{.C33} ([0.41]{.C33}–[0.89]{.C33}) | [0.66]{.C26} ([0.48]{.C26}–[0.91]{.C26}) |
| Without 2016 | [0.74]{.C33} ([0.49]{.C33}–[1.09]{.C33}) | [0.72]{.C26} ([0.51]{.C26}–[1.01]{.C26}) |
| Completely dry a year before | [0.63]{.C33} ([0.43]{.C33}–[0.91]{.C33}) | [0.57]{.C26} ([0.42]{.C26}–[0.77]{.C26}) |
| Comparison at least 80% full before | [0.58]{.C33} ([0.37]{.C33}–[0.88]{.C33}) | [0.66]{.C26} ([0.47]{.C26}–[0.92]{.C26}) |
| Named wetlands only | [0.53]{.C33} ([0.37]{.C33}–[0.76]{.C33}) | [0.59]{.C26} ([0.44]{.C26}–[0.80]{.C26}) |
| More than 2 km from any lake used before | [0.63]{.C33} ([0.44]{.C33}–[0.89]{.C33}) | |

## S4. Regional water

We expected a steeper response to local water when the surrounding region was dry. No such interaction was convincing after allowing for the number of tests (smallest adjusted p value [0.09]{.C14}). This analysis also used the withdrawn comparison period and should be repeated.

## S5. How AI was used

Claude (Anthropic; Opus 5.5 and Opus 5.6) proposed and ran the analyses, wrote the code and drafted the text. Codex (OpenAI; Astra 6.3) and Gemini (Google; Neon) reviewed the design before the main models were fitted, and reviewed the first draft. Their reviews are kept word for word in the repository (docs/reviews). Barry W. Brook set the direction, required that all data be public, and endorsed the question.
