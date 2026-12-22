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
