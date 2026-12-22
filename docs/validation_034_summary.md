# Blocked Validation And Calibrated History Terms (Stage 034)

Built by `scripts/summarise_validation_034.py` from `R/validate_guild_034.R` and `R/fit_guild_033.R`. Gains are held-out log-score differences per held-out row (positive = the richer model predicts better).

**The refill rows in sections 3 and 4 do not test H1.** Their reference class includes dry lakes. See refill_check_035.md for the comparison at matched current water. The section 4 thresholds come from single-species simulations and are approximate for multi-species guild models.

## 1. Out-of-sample gain by model step

| Guild | Fold type | Step | Rows | Mean gain/row (95% CI, unit bootstrap) | Median gain per unit-species | Share improved |
| --- | --- | --- | ---: | --- | ---: | ---: |
| Du | band | now vs static | 19,752 | -0.197 (-0.460, -0.022) | +0.006 | 0.55 |
| Du | band | hist vs now | 19,752 | -0.025 (-0.058, -0.003) | +0.001 | 0.54 |
| Du | band | histreg vs hist | 19,752 | -0.060 (-0.142, -0.005) | +0.008 | 0.59 |
| Du | episode | now vs static | 11,864 | -0.002 (-0.012, +0.009) | -0.018 | 0.43 |
| Du | episode | hist vs now | 11,864 | +0.004 (+0.002, +0.006) | +0.004 | 0.60 |
| Du | episode | histreg vs hist | 11,864 | +0.009 (+0.005, +0.012) | +0.014 | 0.68 |
| Du | forward | now vs static | 14,424 | +0.017 (+0.008, +0.024) | +0.007 | 0.60 |
| Du | forward | hist vs now | 14,424 | +0.003 (+0.001, +0.006) | +0.000 | 0.54 |
| Du | forward | histreg vs hist | 14,424 | +0.001 (-0.003, +0.005) | +0.003 | 0.61 |
| Du | region | now vs static | 16,776 | +0.008 (+0.001, +0.016) | +0.003 | 0.52 |
| Du | region | hist vs now | 16,776 | -0.000 (-0.002, +0.002) | +0.002 | 0.55 |
| Du | region | histreg vs hist | 16,776 | +0.003 (-0.002, +0.011) | +0.009 | 0.61 |
| He | band | now vs static | 17,283 | +0.018 (+0.012, +0.024) | +0.028 | 0.59 |
| He | band | hist vs now | 17,283 | -0.000 (-0.001, +0.000) | +0.001 | 0.53 |
| He | band | histreg vs hist | 17,283 | -0.000 (-0.001, +0.000) | -0.001 | 0.47 |
| He | episode | now vs static | 10,381 | +0.019 (+0.005, +0.034) | -0.009 | 0.44 |
| He | episode | hist vs now | 10,381 | +0.000 (-0.001, +0.002) | +0.001 | 0.55 |
| He | episode | histreg vs hist | 10,381 | -0.001 (-0.002, +0.001) | +0.001 | 0.54 |
| He | forward | now vs static | 12,621 | -0.269 (-0.911, +0.046) | +0.006 | 0.57 |
| He | forward | hist vs now | 12,621 | -0.062 (-0.182, -0.002) | -0.000 | 0.49 |
| He | forward | histreg vs hist | 12,621 | -0.059 (-0.183, +0.004) | -0.001 | 0.40 |
| He | region | now vs static | 14,679 | +0.014 (+0.008, +0.020) | +0.020 | 0.57 |
| He | region | hist vs now | 14,679 | -0.000 (-0.001, +0.000) | +0.002 | 0.54 |
| He | region | histreg vs hist | 14,679 | -0.001 (-0.001, -0.000) | +0.000 | 0.52 |
| La | band | now vs static | 17,283 | -0.010 (-0.030, +0.002) | -0.000 | 0.50 |
| La | band | hist vs now | 17,283 | -0.004 (-0.013, +0.001) | +0.007 | 0.57 |
| La | band | histreg vs hist | 17,283 | +0.001 (-0.007, +0.007) | +0.026 | 0.62 |
| La | episode | now vs static | 10,381 | +0.006 (+0.000, +0.012) | +0.004 | 0.62 |
| La | episode | hist vs now | 10,381 | -0.001 (-0.003, +0.001) | -0.000 | 0.50 |
| La | episode | histreg vs hist | 10,381 | -0.001 (-0.005, +0.002) | +0.003 | 0.58 |
| La | forward | now vs static | 12,621 | +0.003 (-0.000, +0.007) | +0.005 | 0.58 |
| La | forward | hist vs now | 12,621 | +0.000 (-0.001, +0.001) | +0.001 | 0.52 |
| La | forward | histreg vs hist | 12,621 | +0.001 (-0.002, +0.003) | +0.009 | 0.64 |
| La | region | now vs static | 14,679 | -0.000 (-0.004, +0.002) | -0.000 | 0.50 |
| La | region | hist vs now | 14,679 | -0.000 (-0.002, +0.001) | +0.004 | 0.56 |
| La | region | histreg vs hist | 14,679 | -0.000 (-0.006, +0.007) | +0.028 | 0.64 |
| Pi | band | now vs static | 24,690 | +0.010 (+0.003, +0.017) | +0.018 | 0.60 |
| Pi | band | hist vs now | 24,690 | +0.004 (+0.001, +0.006) | +0.003 | 0.57 |
| Pi | band | histreg vs hist | 24,690 | +0.001 (-0.001, +0.004) | +0.001 | 0.58 |
| Pi | episode | now vs static | 14,830 | +0.024 (+0.013, +0.035) | +0.001 | 0.56 |
| Pi | episode | hist vs now | 14,830 | -0.001 (-0.005, +0.003) | +0.000 | 0.52 |
| Pi | episode | histreg vs hist | 14,830 | -0.003 (-0.007, -0.001) | +0.001 | 0.60 |
| Pi | forward | now vs static | 18,030 | +0.025 (+0.018, +0.032) | +0.017 | 0.68 |
| Pi | forward | hist vs now | 18,030 | +0.004 (+0.000, +0.008) | +0.000 | 0.50 |
| Pi | forward | histreg vs hist | 18,030 | -0.001 (-0.003, +0.000) | +0.000 | 0.57 |
| Pi | region | now vs static | 20,970 | +0.010 (+0.003, +0.017) | +0.014 | 0.60 |
| Pi | region | hist vs now | 20,970 | +0.003 (+0.000, +0.005) | +0.003 | 0.57 |
| Pi | region | histreg vs hist | 20,970 | +0.002 (-0.001, +0.006) | +0.005 | 0.63 |
| Sh | band | now vs static | 9,876 | +0.047 (-0.003, +0.119) | +0.003 | 0.53 |
| Sh | band | hist vs now | 9,876 | -0.033 (-0.070, -0.004) | +0.002 | 0.56 |
| Sh | band | histreg vs hist | 9,876 | +0.014 (-0.011, +0.041) | +0.018 | 0.62 |
| Sh | episode | now vs static | 5,932 | -0.005 (-0.015, +0.007) | -0.002 | 0.47 |
| Sh | episode | hist vs now | 5,932 | -0.002 (-0.006, +0.002) | +0.002 | 0.58 |
| Sh | episode | histreg vs hist | 5,932 | -0.020 (-0.041, -0.004) | -0.017 | 0.35 |
| Sh | forward | now vs static | 7,212 | -0.006 (-0.012, -0.000) | +0.000 | 0.55 |
| Sh | forward | hist vs now | 7,212 | -0.001 (-0.004, +0.001) | +0.000 | 0.57 |
| Sh | forward | histreg vs hist | 7,212 | +0.002 (-0.005, +0.006) | +0.001 | 0.60 |
| Sh | region | now vs static | 8,388 | +0.011 (-0.001, +0.027) | +0.021 | 0.62 |
| Sh | region | hist vs now | 8,388 | +0.005 (-0.002, +0.018) | +0.005 | 0.58 |
| Sh | region | histreg vs hist | 8,388 | +0.006 (-0.001, +0.015) | +0.019 | 0.61 |

## 2. Within-unit anomaly skill (band and region folds)

| Guild | static | now | hist | histreg | unit-species |
| --- | ---: | ---: | ---: | ---: | ---: |
| Du | 0.175 | 0.267 | 0.255 | 0.259 | 1261 |
| He | 0.217 | 0.327 | 0.319 | 0.320 | 1095 |
| La | 0.135 | 0.168 | 0.166 | 0.158 | 943 |
| Pi | 0.138 | 0.223 | 0.230 | 0.228 | 1445 |
| Sh | 0.055 | 0.106 | 0.105 | 0.117 | 527 |

## 3. Pre-registered test: history versus current water alone

Success needs a held-out gain in at least 2 of 4 fold types and the same refill sign in at least 80% of folds. `CI > 0` counts fold types whose whole interval is positive.

| Guild | Fold types with mean gain > 0 | Fold types with CI > 0 | Refill sign agreement | Median refill estimate | Folds | Passes |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| Du | 2 of 4 | 2 of 4 | 1.00 | +1.655 | 26 | yes |
| He | 1 of 4 | 0 of 4 | 1.00 | +0.972 | 26 | no |
| La | 1 of 4 | 0 of 4 | 0.73 | -0.124 | 26 | no |
| Pi | 3 of 4 | 3 of 4 | 0.88 | -0.157 | 26 | yes |
| Sh | 1 of 4 | 0 of 4 | 1.00 | +1.469 | 26 | no |

Fits: 520; not converged or without a positive-definite Hessian: 16 (He fwd2004 static, He fwd2004 now, Pi fwd2001 histreg, Pi fwd2004 histreg, Sh fwd2004 hist, Sh fwd2004 histreg, Sh fwd2010 now, Sh fwd2010 hist, Sh band3 histreg, Sh band6 hist, Sh band9 hist, Sh band10 static, Sh wet_third now, Sh region1 hist, Sh region7 now, Du fwd2004 static).

## 4. History terms against the measurement-error null

Null: |z| of each term when the true response is instantaneous but wetness is degraded (scenarios A and A2, simulation). `null97.5` is the 97.5th percentile of null |z|; `null mean est` shows the direction leakage pushes the estimate.

| Guild | Model | Term | Estimate | z | null97.5 | null mean est | Supported |
| --- | --- | --- | ---: | ---: | ---: | ---: | --- |
| Du | hist | refill | +1.724 | +5.31 | 2.35 | +0.028 | yes |
| Du | hist | drying | +0.658 | +2.44 | 2.96 | +0.058 | no |
| Du | hist | filling | -0.616 | -3.07 | 2.54 | -0.028 | yes |
| Du | hist | w7_12_w | +0.966 | +1.99 | 2.75 | +0.098 | no |
| Du | hist | w13_24_w | +0.684 | +1.71 | 2.00 | +0.005 | no |
| Du | histreg | refill | +1.781 | +5.47 | 2.35 | +0.028 | yes |
| Du | histreg | drying | +0.432 | +1.60 | 2.96 | +0.058 | no |
| Du | histreg | filling | -0.325 | -1.59 | 2.54 | -0.028 | no |
| Du | histreg | w7_12_w | +1.291 | +2.64 | 2.75 | +0.098 | no |
| Du | histreg | w13_24_w | +0.767 | +1.91 | 2.00 | +0.005 | no |
| He | hist | refill | +0.911 | +3.23 | 2.35 | +0.028 | yes |
| He | hist | drying | +0.521 | +2.09 | 2.96 | +0.058 | no |
| He | hist | filling | -0.271 | -1.54 | 2.54 | -0.028 | no |
| He | hist | w7_12_w | +0.702 | +1.66 | 2.75 | +0.098 | no |
| He | hist | w13_24_w | +0.167 | +0.48 | 2.00 | +0.005 | no |
| He | histreg | refill | +0.898 | +3.19 | 2.35 | +0.028 | yes |
| He | histreg | drying | +0.525 | +2.11 | 2.96 | +0.058 | no |
| He | histreg | filling | -0.233 | -1.31 | 2.54 | -0.028 | no |
| He | histreg | w7_12_w | +0.720 | +1.71 | 2.75 | +0.098 | no |
| He | histreg | w13_24_w | +0.183 | +0.53 | 2.00 | +0.005 | no |
| La | hist | refill | -0.193 | -0.66 | 2.35 | +0.028 | no |
| La | hist | drying | +0.734 | +3.14 | 2.96 | +0.058 | yes |
| La | hist | filling | -0.225 | -1.26 | 2.54 | -0.028 | no |
| La | hist | w7_12_w | -0.108 | -0.26 | 2.75 | +0.098 | no |
| La | hist | w13_24_w | -0.060 | -0.17 | 2.00 | +0.005 | no |
| La | histreg | refill | -0.152 | -0.51 | 2.35 | +0.028 | no |
| La | histreg | drying | +0.646 | +2.73 | 2.96 | +0.058 | no |
| La | histreg | filling | -0.048 | -0.26 | 2.54 | -0.028 | no |
| La | histreg | w7_12_w | +0.055 | +0.13 | 2.75 | +0.098 | no |
| La | histreg | w13_24_w | +0.018 | +0.05 | 2.00 | +0.005 | no |
| Pi | hist | refill | -0.165 | -0.62 | 2.35 | +0.028 | no |
| Pi | hist | drying | +0.321 | +1.54 | 2.96 | +0.058 | no |
| Pi | hist | filling | -0.755 | -4.99 | 2.54 | -0.028 | yes |
| Pi | hist | w7_12_w | +1.024 | +2.79 | 2.75 | +0.098 | yes |
| Pi | hist | w13_24_w | +0.335 | +1.11 | 2.00 | +0.005 | no |
| Pi | histreg | refill | -0.140 | -0.53 | 2.35 | +0.028 | no |
| Pi | histreg | drying | +0.269 | +1.29 | 2.96 | +0.058 | no |
| Pi | histreg | filling | -0.683 | -4.43 | 2.54 | -0.028 | yes |
| Pi | histreg | w7_12_w | +1.099 | +2.97 | 2.75 | +0.098 | yes |
| Pi | histreg | w13_24_w | +0.346 | +1.14 | 2.00 | +0.005 | no |
| Sh | hist | refill | +1.756 | +3.51 | 2.35 | +0.028 | yes |
| Sh | hist | drying | +0.434 | +1.05 | 2.96 | +0.058 | no |
| Sh | hist | filling | -0.422 | -1.34 | 2.54 | -0.028 | no |
| Sh | hist | w7_12_w | +0.285 | +0.38 | 2.75 | +0.098 | no |
| Sh | hist | w13_24_w | -0.115 | -0.18 | 2.00 | +0.005 | no |
| Sh | histreg | refill | +1.889 | +3.45 | 2.35 | +0.028 | yes |
| Sh | histreg | drying | +0.332 | +0.76 | 2.96 | +0.058 | no |
| Sh | histreg | filling | -0.055 | -0.15 | 2.54 | -0.028 | no |
| Sh | histreg | w7_12_w | +0.722 | +0.86 | 2.75 | +0.098 | no |
| Sh | histreg | w13_24_w | -0.445 | -0.64 | 2.00 | +0.005 | no |
