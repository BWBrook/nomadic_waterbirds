# Refill Effect At Matched Current Water (Stages 035-036)

The Stage 033 history models compared refilled lakes with every other lake-year, including dry lakes, and entered current water linearly. That is not the contrast Design 031 specifies. Here only lakes that are wet now enter and current water is a spline. `matched` compares refilled with sustained lakes (H1); `slopes` also lets the effect differ by species and lake; `wet` compares refilled with all other wet lake-years. This check was added after seeing the Stage 034 results.

| Guild | Variant | Lake-years | Refill years | Lakes with both states | Count ratio (95% CI) |
| --- | --- | ---: | ---: | ---: | --- |
| Ducks | matched | 1,180 | 195 | 83 | 1.03 (0.61-1.74) |
| Herbivores | matched | 1,180 | 195 | 83 | 1.25 (0.74-2.12) |
| Large waders | matched | 1,180 | 195 | 83 | 0.79 (0.46-1.36) |
| Piscivores | matched | 1,180 | 195 | 83 | 0.17 (0.11-0.26) |
| Shorebirds | matched | 1,180 | 195 | 83 | 1.35 (0.62-2.92) |
| Ducks | slopes | 1,180 | 195 | 83 | 0.92 (0.36-2.39) |
| Herbivores | slopes | 1,180 | 195 | 83 | 1.29 (0.63-2.65) |
| Large waders | slopes | 1,180 | 195 | 83 | 0.16 (0.05-0.58) |
| Piscivores | slopes | 1,180 | 195 | 83 | 0.13 (0.06-0.29) |
| Shorebirds | slopes | 1,180 | 195 | 83 | 0.91 (0.25-3.33) |
| Ducks | wet | 1,827 | 195 | 106 | 1.60 (0.98-2.59) |
| Herbivores | wet | 1,827 | 195 | 106 | 1.26 (0.80-1.97) |
| Large waders | wet | 1,827 | 195 | 106 | 0.66 (0.41-1.07) |
| Piscivores | wet | 1,827 | 195 | 106 | 0.27 (0.18-0.41) |
| Shorebirds | wet | 1,827 | 195 | 106 | 1.59 (0.81-3.11) |

## Held-out gain from adding refill to current water

Mean log-score gain per held-out row; 95% interval from a bootstrap over lakes. Fold types as in Stage 034.

| Guild | Forward | Band | Episode | Region | Same sign across folds | Folds | Folds with a fit warning |
| --- | --- | --- | --- | --- | ---: | ---: | ---: |
| Ducks | +0.0314 (-0.0054, +0.0850) | -0.0072 (-0.0183, -0.0012) | -0.0309 (-0.1524, +0.0597) | -0.0011 (-0.0046, +0.0034) | 0.58 | 26 | 4 |
| Herbivores | -1.4679 (-4.9649, -0.0572) | -0.0005 (-0.0009, -0.0000) | +0.3037 (+0.0867, +0.6026) | -0.0007 (-0.0014, -0.0001) | 0.88 | 26 | 1 |
| Large waders | +0.0198 (+0.0012, +0.0506) | -0.0008 (-0.0028, +0.0009) | -0.0065 (-0.0235, +0.0105) | +0.0104 (-0.0015, +0.0348) | 0.81 | 26 | 2 |
| Piscivores | +0.3160 (+0.0677, +0.6729) | +0.0096 (-0.0018, +0.0211) | -0.0769 (-0.4070, +0.2026) | +0.0060 (-0.0094, +0.0176) | 1.00 | 26 | 0 |
| Shorebirds | -0.1832 (-0.4898, +0.1101) | -0.0032 (-0.0057, -0.0009) | +6.8601 (-0.1162, +19.4833) | -0.0012 (-0.0027, +0.0000) | 0.96 | 26 | 5 |

### Without the linear population trends

Species-by-region linear trends removed, year random effects kept. Run after the table above showed extreme scores in the wet years following drought.

| Guild | Forward | Band | Episode | Region | Same sign across folds | Folds | Folds with a fit warning |
| --- | --- | --- | --- | --- | ---: | ---: | ---: |
| Ducks | -0.0003 (-0.0308, +0.0312) | -0.0097 (-0.0259, -0.0015) | -0.0107 (-0.1153, +0.0797) | -0.0016 (-0.0049, +0.0027) | 0.58 | 26 | 3 |
| Herbivores | -0.0406 (-0.0642, -0.0198) | -0.0002 (-0.0009, +0.0004) | +0.3002 (+0.1135, +0.5990) | -0.0007 (-0.0017, +0.0002) | 0.96 | 26 | 0 |
| Large waders | +0.0036 (-0.0205, +0.0339) | -0.0045 (-0.0144, +0.0005) | -0.0148 (-0.0348, +0.0017) | +0.0019 (-0.0016, +0.0081) | 0.81 | 26 | 1 |
| Piscivores | +0.1417 (+0.0344, +0.2615) | +0.0102 (+0.0019, +0.0196) | -0.0055 (-0.2047, +0.1893) | +0.0086 (-0.0001, +0.0170) | 1.00 | 26 | 0 |
| Shorebirds | -0.0677 (-0.2167, +0.0927) | -0.0019 (-0.0041, +0.0000) | -0.5707 (-1.5449, +0.1493) | -0.0018 (-0.0038, +0.0001) | 1.00 | 26 | 4 |

## Reading

- Ducks: the large Stage 033 refill effect disappears at matched water. H1 is not supported for ducks, though the interval does not rule out a moderate effect either way.
- Piscivores: far fewer birds on refilled lakes, with the same sign in every fold. H1 allowed for fewer or no difference.
- Large waders: H1 predicted more birds. The estimates point to fewer, and depend on the variant.
- Predictive gain: with trends removed, refill improves piscivore prediction in the forward and band folds (intervals above zero), is borderline in the region folds and unclear in the episode folds. No other guild gains consistently.
- Limits: removing the trends was decided after seeing the first scores, and it only partly fixed the instability. A few hundred rows per guild at most still have extreme scores. A predictive gain is also not proof of memory, because refill can stand in for mismeasured current water.
- Satellite error alone produces a sizeable piscivore deficit in simulations, so the ratios above overstate the effect. See null_refill_037.md, and aerial_history_040.md for a version without satellite history.
