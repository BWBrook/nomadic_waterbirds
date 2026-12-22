# Refill effect without satellite history (stage 040).
#
# History comes from the aerial observers' percent full one October earlier:
# refilled = lake was dry (<= 5% full) last October; sustained = it was at least
# half full. Only lakes holding water now (>= 10% full) enter, and current
# percent full is a spline. This does not depend on satellite error, though
# observer error in percent full remains.
#   aerial   current water from the observers only
#   both     satellite current wetness added as a second reading
#   species  as aerial, with a refill effect per species
# Usage: Rscript R/aerial_history_040.R <guild> <aerial|both|species>
suppressPackageStartupMessages({ library(glmmTMB); library(data.table); library(arrow); library(splines) })
a <- commandArgs(trailingOnly = TRUE); g <- a[1]; v <- a[2]
d <- as.data.table(read_parquet("artifacts/aerial_032/analysis.parquet"))[guild == g & !is.na(percent_full)]
d <- merge(d, fread("docs/unit_regions_032.csv")[unit_type == "lake", .(uid = support_id, trend_region)], by = "uid")
prev <- unique(d[, .(uid, year = year + 1L, prev = percent_full / 100)]); stopifnot(!anyDuplicated(prev[, .(uid, year)]))
d <- merge(d, prev, by = c("uid", "year")); d[, pf := percent_full / 100]
d <- d[pf >= 0.1 & (prev <= 0.05 | prev >= 0.5)]; d[, refill := as.integer(prev <= 0.05)]
if (v == "both") d <- d[!is.na(now)]
d[, log_area := as.numeric(scale(log(wb_area_m2)))][, yr := (year - 2004) / 10]
for (k in c("species", "uid", "trend_region", "wetland_class")) set(d, j = k, value = factor(d[[k]]))
d[, `:=`(fyear = factor(year), visit = factor(paste(uid, year)))]; uy <- unique(d[, .(uid, year, refill, pf)])
f <- paste("count ~ species + species:log_area + wetland_class + species:trend_region:yr + species:ns(pf, 3)",
           if (v == "both") "+ species:ns(now, 3)" else "", if (v == "species") "+ species:refill" else "+ refill",
           "+ (1 | species:uid) + (1 | species:fyear) + (1 | visit)")
fit <- glmmTMB(as.formula(f), data = d, family = nbinom2, dispformula = ~ species, control = glmmTMBControl(parallel = 1))
b <- summary(fit)$coefficients$cond; b <- b[grepl("refill$", rownames(b)), , drop = FALSE]
out <- data.table(guild = g, variant = v, term = sub(":refill$", "", sub("^species", "", rownames(b))), lake_years = nrow(uy),
  refill_years = sum(uy$refill), lakes_with_both = uy[, any(refill == 1) & any(refill == 0), by = uid][, sum(V1)],
  pf_refilled = uy[refill == 1, median(pf)], pf_sustained = uy[refill == 0, median(pf)], est = round(b[, 1], 3),
  ratio = round(exp(b[, 1]), 2), lo = round(exp(b[, 1] - 1.96 * b[, 2]), 2), hi = round(exp(b[, 1] + 1.96 * b[, 2]), 2),
  ok = fit$fit$convergence == 0 && isTRUE(fit$sdr$pdHess))
dir.create("artifacts/aerial_history_040", showWarnings = FALSE); fwrite(out, sprintf("artifacts/aerial_history_040/%s_%s.csv", g, v))
