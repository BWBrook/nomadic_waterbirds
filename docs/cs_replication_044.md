# Citizen-Science Replication Of The Piscivore Refill Deficit (Stages 043-046)

Plan: [prespec_cs_043.md](prespec_cs_043.md), pushed before outcomes were seen (commit 4173930). Odds ratios (OR) compare the odds of seeing a species on refilled and on sustained lakes at similar current water.

## Verdict

| | Birdata (headline) | eBird |
| --- | --- | --- |
| OR (95% CI) | 0.59 (0.43-0.83) | 0.69 (0.46-1.03) |
| Interval below 1 | yes | no |
| Satellite-error threshold (stricter 5th percentile) | 0.44 | 0.62 |
| OR below threshold | no | no |
| OR without top lake | 0.54 | 0.63 |
| Whole interval above benchmark 0.44 | no (0.427 against 0.440) | yes (0.465 against 0.440) |
| **Verdict** | **Inconclusive** | **Fails to replicate** |

## All pre-specified fits

| Dataset | Fit | Surveys refilled / sustained | Seen: refilled / sustained | OR (95% CI) |
| --- | --- | ---: | ---: | --- |
| Birdata | Primary | 191 / 1,249 | 11% / 24% | 0.59 (0.43-0.83) |
| Birdata | Without the lake with most refilled surveys | 121 / 1,184 | 12% / 25% | 0.54 (0.37-0.80) |
| Birdata | Overlapping current wetness | 115 / 1,119 | 12% / 24% | 0.49 (0.26-0.90) |
| Birdata | Within 500 m | 229 / 1,501 | 11% / 22% | 0.57 (0.42-0.79) |
| Birdata | Ducks (specificity) | 191 / 1,249 | 24% / 20% | 1.82 (1.12-2.97) |
| eBird | Primary | 806 / 6,494 | 18% / 27% | 0.69 (0.46-1.03) |
| eBird | Without the lake with most refilled surveys | 489 / 6,454 | 20% / 27% | 0.63 (0.43-0.92) |
| eBird | Overlapping current wetness | 257 / 4,073 | 16% / 28% | 0.44 (0.32-0.60) |
| eBird | Within 500 m | 854 / 8,068 | 18% / 26% | 0.65 (0.44-0.98) |
| eBird | Ducks (specificity) | 806 / 6,494 | 28% / 16% | 1.91 (1.28-2.86) |

## Simulated satellite error

No refill effect is built in, so any deficit is an artefact.

| Dataset | Error level | Mean OR | 5th percentile |
| --- | --- | ---: | ---: |
| Birdata | base | 0.66 | 0.51 |
| Birdata | noise | 0.60 | 0.44 |
| Birdata | none | 0.73 | 0.49 |
| eBird | base | 0.81 | 0.68 |
| eBird | noise | 0.76 | 0.62 |

`none` adds no error and should give about 1. A likely reason it gives less is that lasting differences between lakes also feed the refill term: lakes that often dry out are poorer for piscivores in every year.

## Each lake compared with itself (not pre-specified)

Added after the `none` result. Each lake's share of refilled visits and mean current water enter separately. Aerial values are count ratios; the others are odds ratios.

| Dataset | Guild | Lakes used | Lakes seen in both states | Within-lake ratio (95% CI) |
| --- | --- | --- | ---: | --- |
| Aerial | Piscivores | all | 105 | 0.22 (0.11-0.44) |
| Aerial | Piscivores | both | 105 | 0.23 (0.11-0.49) |
| Birdata | Piscivores | all | 21 | 0.70 (0.49-1.01) |
| Birdata | Piscivores | both | 21 | 0.69 (0.48-1.01) |
| eBird | Piscivores | all | 22 | 0.77 (0.50-1.19) |
| eBird | Piscivores | both | 22 | 0.78 (0.48-1.29) |
| Aerial | Ducks | all | 105 | 0.64 (0.32-1.27) |
| Aerial | Ducks | both | 105 | 0.48 (0.23-1.02) |
| Birdata | Ducks | all | 21 | 1.31 (0.73-2.34) |
| Birdata | Ducks | both | 21 | 1.37 (0.80-2.35) |
| eBird | Ducks | all | 22 | 1.57 (1.06-2.34) |
| eBird | Ducks | both | 22 | 1.54 (1.04-2.28) |

## Reading

- The citizen-science data do not confirm the aerial result. Both datasets lean the same way, and Birdata's interval excludes 1, but satellite error and lasting lake differences could produce deficits of this size on their own.
- eBird fails narrowly under the written rule. Its estimate is still below 1.
- The threshold is strict. Its simulations keep the fitted lake differences, which may include some of any real effect.
- The test is weaker than planned. Only 21 (Birdata) and 22 (eBird) lakes were surveyed in both states, history had to come from the satellite, and seen or not seen is a blunter measure than counts.
- The aerial result survives comparing each lake only with itself: ratio 0.22 (0.11-0.44) for piscivores. It remains the main evidence, without independent confirmation.
- Ducks are seen more often on refilled lakes in both datasets. The aerial counts do not show this, so it is a lead, not a finding.

## Departures from the plan

- The generating model for the satellite-error null was fitted to all surveys with known current wetness, including dry lakes. The plan did not say which surveys to use.
- The `none` level (Birdata only) and the within-lake models were added.
