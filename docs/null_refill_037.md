# Can Satellite Error Create The Piscivore Refill Deficit? (Stages 037-038)

Counts are simulated from a piscivore model that responds only to current water. The wetness record is then degraded and the matched-water model refitted. Any refill effect found is an artefact.

Observed: ratio 0.17 (log effect -1.78), 195 refill lake-years.

| Error level | Clean fits | Median refill years | Mean artefact ratio | Range | At least as strong as observed |
| --- | ---: | ---: | ---: | --- | ---: |
| base | 39 of 40 | 136 | 0.42 | 0.26-0.77 | 0 |
| harsh | 20 of 40 | 84 | 0.32 | 0.14-1.77 | 2 |
| noise | 39 of 40 | 56 | 0.33 | 0.10-1.00 | 5 |

Removing the mean base-level artefact on the log scale leaves a ratio of about 0.40. This is a rough guide, not an estimate: it assumes the error model is right and that artefact and effect add. Using the 10th to 90th percentile of the simulated artefacts instead of their mean gives 0.27 to 0.58, and the harsh level's mean gives 0.53. None of these include sampling error in the observed ratio.

The error levels are assumptions, not calibrated to a known truth. The harsh level loses over half the real number of refill years and many of its fits are unstable, so it is a stress test, not a likely case.

## Piscivores by species

| Species | Count ratio, refilled / sustained (95% CI) | Lake-years seen: refilled | Sustained |
| --- | --- | ---: | ---: |
| Australian pelican | 0.08 (0.05-0.16) | 40 | 484 |
| Little pied cormorant | 0.09 (0.03-0.31) | 8 | 167 |
| Pied cormorant | 0.09 (0.03-0.25) | 15 | 237 |
| Darter | 0.11 (0.05-0.24) | 13 | 271 |
| Little black cormorant | 0.19 (0.08-0.43) | 16 | 312 |
| Great cormorant | 0.23 (0.10-0.54) | 24 | 276 |
| Great crested grebe | 0.25 (0.01-6.16) | 3 | 23 |
| Silver gull | 0.61 (0.23-1.65) | 29 | 177 |
| Gull-billed tern | 0.76 (0.11-5.28) | 6 | 63 |
| Whiskered tern | 0.82 (0.25-2.69) | 23 | 139 |

## Does error alone mimic the species pattern?

Same base-level simulations, refitted with a refill effect per species.

| Species | Observed ratio | Mean artefact ratio | Simulations at least as low as observed |
| --- | ---: | ---: | ---: |
| Australian pelican | 0.08 | 0.43 | 0 of 40 |
| Little pied cormorant | 0.09 | 0.25 | 2 of 40 |
| Pied cormorant | 0.09 | 0.29 | 1 of 40 |
| Darter | 0.11 | 0.40 | 0 of 40 |
| Little black cormorant | 0.19 | 0.29 | 6 of 40 |
| Great cormorant | 0.23 | 0.40 | 3 of 40 |
| Great crested grebe | 0.25 | 0.34 | 10 of 23 |
| Silver gull | 0.61 | 0.64 | 21 of 40 |
| Gull-billed tern | 0.76 | 0.67 | 22 of 40 |
| Whiskered tern | 0.82 | 0.92 | 18 of 40 |

Pelican, darter and cormorants against gull and terns, difference in mean log ratio: observed -1.79; simulated mean -0.77, range -1.76 to 0.69. Error alone therefore produces part of this contrast as well. The grouping was chosen after seeing the species results.
