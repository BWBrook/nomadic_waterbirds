# Within-lake aerial refill effect when current water is beyond doubt (stage 048).
#   confirmed  the satellite also shows water now (relative wetness >= 0.1)
#   half       as confirmed, and observers put the lake at least half full
#   history    as confirmed, and the satellite agrees about last year: mostly dry
#              (<= 0.1) for refilled, wet (>= 0.3) for sustained
# Usage: Rscript R/aerial_confirmed_048.R <guild> <confirmed|half|history>
a48 <- commandArgs(trailingOnly = TRUE); g <- a48[1]; v <- a48[2]
code <- readLines("R/aerial_history_040.R"); commandArgs <- function(trailingOnly = TRUE) c(g, "aerial")
eval(parse(text = code[1:(grep("^fit <- glmmTMB", code) - 1)]))
v <- a48[2]; stopifnot(v %in% c("confirmed", "half", "history"))  # the sourced lines reassign v
w <- as.data.table(read_parquet("artifacts/hydro_windows_032/unit_year.parquet", col_select = c("unit_id", "year", "now")))
d <- merge(d, w[, .(uid = unit_id, year = year + 1L, sat_prev = now)], by = c("uid", "year"), all.x = TRUE)
d <- d[!is.na(now) & now >= 0.1]
if (v == "half") d <- d[pf >= 0.5]
if (v == "history") d <- d[!is.na(sat_prev) & ((refill == 1 & sat_prev <= 0.1) | (refill == 0 & sat_prev >= 0.3))]
ly <- unique(d[, .(uid, visit, refill, pf)]); d <- droplevels(merge(d, ly[, .(refill_b = mean(refill), cur_b = mean(pf)), by = uid], by = "uid"))
f48 <- sub("+ refill ", "+ refill + refill_b + species:cur_b + (0 + refill | uid) ", f, fixed = TRUE); stopifnot(f48 != f)
fit <- glmmTMB(as.formula(f48), data = d, family = nbinom2, dispformula = ~ species, control = glmmTMBControl(parallel = 1))
b <- summary(fit)$coefficients$cond["refill", ]
fwrite(data.table(guild = g, variant = v, refill_years = ly[, sum(refill)], sustained_years = ly[, sum(refill == 0)], lakes_both = ly[, uniqueN(refill), by = uid][, sum(V1 == 2)],
  ratio = round(exp(b[1]), 2), lo = round(exp(b[1] - 1.96 * b[2]), 2), hi = round(exp(b[1] + 1.96 * b[2]), 2), ok = fit$fit$convergence == 0 && isTRUE(fit$sdr$pdHess)),
  sprintf("artifacts/obs_047/confirmed_%s_%s.csv", g, v))
