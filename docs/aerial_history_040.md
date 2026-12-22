# Refill Effect Without Satellite History (Stages 040-041)

History here is the aerial observers' percent full one October earlier: dry (at most 5% full) against at least half full. Only lakes at least 10% full now enter, and current percent full is a spline. `both` adds the satellite reading of current water. The bird counts are the same as in the satellite version, so this checks the water history, not the birds. Added after seeing that satellite error could create part of the effect.

| Guild | Variant | Lake-years | Refill years | Lakes with both states | Count ratio (95% CI) |
| --- | --- | ---: | ---: | ---: | --- |
| Ducks | aerial | 1,967 | 157 | 105 | 0.82 (0.48-1.40) |
| Herbivores | aerial | 1,967 | 157 | 105 | 0.60 (0.38-0.97) |
| Large waders | aerial | 1,967 | 157 | 105 | 0.67 (0.39-1.17) |
| Piscivores | aerial | 1,967 | 157 | 105 | 0.30 (0.20-0.45) |
| Shorebirds | aerial | 1,967 | 157 | 105 | 1.54 (0.74-3.20) |
| Ducks | both | 1,830 | 156 | 103 | 0.91 (0.53-1.55) |
| Herbivores | both | 1,830 | 156 | 103 | 0.79 (0.49-1.27) |
| Large waders | both | 1,830 | 156 | 103 | 0.76 (0.44-1.33) |
| Piscivores | both | 1,830 | 156 | 103 | 0.32 (0.21-0.48) |
| Shorebirds | both | 1,830 | 156 | 103 | 1.41 (0.67-2.98) |

## Piscivores by species

| Species | Count ratio (95% CI) |
| --- | --- |
| Great crested grebe | not estimable |
| Little pied cormorant | 0.22 (0.06-0.80) |
| Australian pelican | 0.23 (0.12-0.44) |
| Darter | 0.23 (0.10-0.54) |
| Great cormorant | 0.31 (0.11-0.82) |
| Pied cormorant | 0.31 (0.12-0.79) |
| Silver gull | 0.33 (0.13-0.85) |
| Little black cormorant | 0.37 (0.16-0.88) |
| Gull-billed tern | 0.52 (0.09-3.05) |
| Whiskered tern | 0.71 (0.20-2.56) |

## Held-out gain from adding refill, piscivores

Mean log-score gain per row; 95% interval from a bootstrap over lakes.

| Trends | Forward | Band | Episode | Region | Median ratio across folds | Same sign | Folds |
| --- | --- | --- | --- | --- | ---: | ---: | ---: |
| linear trends | -0.0181 (-0.0874, +0.0348) | +0.0024 (+0.0007, +0.0042) | -0.0290 (-0.0797, +0.0114) | +0.0021 (+0.0005, +0.0037) | 0.29 | 1.00 | 23 |
| no linear trends | -0.0519 (-0.1167, -0.0012) | +0.0020 (+0.0005, +0.0035) | +0.0065 (-0.0258, +0.0335) | +0.0018 (+0.0004, +0.0033) | 0.32 | 1.00 | 23 |

## Reading

- The piscivore deficit does not depend on satellite history: about 70% fewer birds (interval 55-80%), with or without the satellite reading of current water.
- Ducks, large waders and shorebirds show no clear effect. The herbivore effect disappears once the second reading of current water is added.
- Silver gull drops here as well, so the split between fish-chasers and surface-feeders seen in the satellite version is not reliable.
- Refill adds a small, clear gain in predicting lakes not used in fitting (band and region folds). It adds nothing for later years, and slightly worsens them without trends.
- Observer error in percent full could still inflate the effect. The analysis is observational, and the cause (such as slow fish recovery) is untested.
