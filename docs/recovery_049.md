# Do Piscivores Return Gradually After A Lake Refills? (Stage 049)

## Plan (pushed before fitting)

If piscivores are scarce on refilled lakes because fish take time to recover,
their numbers should rise with each year of continuous water.

- **Data:** aerial counts, lakes at least 10% full in October.
- **Exposure:** years since the lake was last recorded dry (at most 5% full), in
  classes 1, 2, 3, 4-5, and 6 or more. Every October in between must have been
  recorded, with at least 10% water. The top class also takes lakes with at
  least 5 recorded wet Octobers in a row before the current one and no dry
  record in that run. Other lake-years are left out.
- **Model:** as in `R/within_lake_046.R`, with a term per class, 6+ as the
  reference, and each lake's share of years in every class entered separately,
  so that each lake is compared with itself.
- **Prediction:** the ratio to the 6+ class is lowest in year 1 and rises towards 1.
- **Test:** a linear trend across years 1 to 5 since drying (4-5 scored as 4.5), within
  lakes. Supported if the 95% interval for the trend lies above 0. Not
  supported otherwise.
- **Comparison:** the same model for ducks, where no trend is predicted.

Year 1 is the class already found to be low, so the informative part is
whether years 2 to 5 lie between it and the reference.

## Results

Ratios to lakes wet for at least 5 recorded years, each lake compared with itself (95% CI).

| Years since dry | Lake-years | Lakes | Piscivores | Ducks |
| --- | ---: | ---: | --- | --- |
| 1 | 157 | 114 | 0.41 (0.19-0.87) | 0.63 (0.22-1.80) |
| 2 | 81 | 65 | 0.89 (0.41-1.94) | 1.06 (0.36-3.13) |
| 3 | 37 | 31 | 1.11 (0.46-2.65) | 0.56 (0.16-1.92) |
| 4-5 | 31 | 16 | 0.83 (0.31-2.24) | 2.12 (0.58-7.78) |
| 6+ (reference) | 607 | 83 | 1 | 1 |
| Trend per year, years 1-5 | | | 1.32 (1.04-1.69) | 1.32 (0.96-1.81) |

- **Verdict under the plan: supported.** The piscivore trend interval lies above no change.
- The shape is not a gradual return. Numbers are low in year 1 and close to the reference from year 2, so the trend rests mainly on year 1, which was already known to be low. Years 2 to 5 have few lake-years and wide intervals.
- Ducks were predicted to show no trend, and their estimate is about the same size, though less certain. The trend is therefore not specific to piscivores and is weak evidence for fish recovery as the cause.
