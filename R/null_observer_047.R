# Could errors in the aerial observers' percent full create the piscivore
# refill deficit? (stage 047)
#
# The recorded percent full is treated as the truth. Counts come from a model with
# current water and lake effects but no refill effect. Readings then get random
# error, every lake-year is reclassified, and the within-lake model of
# R/within_lake_046.R is refitted. Levels (sd of one reading, as a share of full):
#   0      check on the simulation, should give a ratio near 1
#   0.07   floor: disagreement between repeat readings, most of which look copied
#   0.15   middle
#   0.30   ceiling: all disagreement with the satellite blamed on the observers
#   0.15d  as 0.15, but dry lakes can also be misread as holding water
# In the other levels a dry lake is always read as dry.
# Usage: Rscript R/null_observer_047.R <cores> <reps> <level> [level ...]
suppressPackageStartupMessages({ library(glmmTMB); library(data.table); library(arrow); library(splines); library(parallel) })
a <- commandArgs(trailingOnly = TRUE); cores <- as.integer(a[1]); reps <- as.integer(a[2]); levels_ <- a[-(1:2)]
d <- as.data.table(read_parquet("artifacts/aerial_032/analysis.parquet"))[guild == "Pi" & !is.na(percent_full)]
d <- merge(d, fread("docs/unit_regions_032.csv")[unit_type == "lake", .(uid = support_id, trend_region)], by = "uid")
d[, `:=`(truth = percent_full / 100, log_area = as.numeric(scale(log(wb_area_m2))), yr = (year - 2004) / 10, fyear = factor(year))]
for (k in c("species", "uid", "trend_region", "wetland_class")) set(d, j = k, value = factor(d[[k]]))
base <- "count ~ species + species:log_area + wetland_class + species:trend_region:yr + species:ns(pf, 3)"
re <- "+ (1 | species:uid) + (1 | species:fyear) + (1 | visit)"
d[, `:=`(pf = truth, visit = factor(paste(uid, year)))]
gf <- "artifacts/obs_047/gen.rds"
if (file.exists(gf)) gen <- readRDS(gf) else { gen <- glmmTMB(as.formula(paste(base, re)), data = d[truth >= 0.05], family = nbinom2, dispformula = ~ species,
  control = glmmTMBControl(parallel = 4)); saveRDS(gen, gf) }
stopifnot(gen$fit$convergence == 0)
nd <- copy(d)[, visit := factor(paste("new", visit))]
eta <- predict(gen, nd, type = "link", allow.new.levels = TRUE); th <- predict(gen, nd, type = "disp", allow.new.levels = TRUE)
sv <- sqrt(VarCorr(gen)$cond$visit[1, 1]); L <- unique(d[, .(uid, year, truth)])
one <- function(j) {
  set.seed(47000 + 100 * match(j$lv, c("0", "0.07", "0.15", "0.30", "0.15d")) + j$i); s <- as.numeric(sub("d", "", j$lv))
  y <- rnbinom(nrow(d), size = th, mu = exp(eta + rnorm(nlevels(nd$visit), 0, sv)[as.integer(nd$visit)]))
  y[d$truth < 0.05] <- 0L                                   # no birds on a lake that is truly dry
  r <- copy(L)[, read := pmin(1, pmax(0, truth + rnorm(.N, 0, s)))]
  if (!grepl("d", j$lv)) r[truth <= 0.05, read := truth]
  p <- r[, .(uid, year = year + 1, prev = read)]
  z <- merge(merge(copy(d)[, `:=`(count = y, pf = NULL)], r[, .(uid, year, pf = read)], by = c("uid", "year")), p, by = c("uid", "year"))
  z <- z[pf >= 0.1 & (prev <= 0.05 | prev >= 0.5)][, refill := as.integer(prev <= 0.05)]
  ly <- unique(z[, .(uid, visit, refill, pf)]); z <- droplevels(merge(z, ly[, .(refill_b = mean(refill), cur_b = mean(pf)), by = uid], by = "uid"))
  m <- glmmTMB(as.formula(paste(base, "+ refill + refill_b + species:cur_b + (0 + refill | uid)", re)), data = z, family = nbinom2, dispformula = ~ species,
               control = glmmTMBControl(parallel = 1))
  b <- summary(m)$coefficients$cond["refill", ]
  data.table(level = j$lv, rep = j$i, est = b[1], se = b[2], refill_years = ly[, sum(refill)], ok = m$fit$convergence == 0 && isTRUE(m$sdr$pdHess))
}
J <- unlist(lapply(levels_, function(l) lapply(seq_len(reps), function(i) list(lv = l, i = i))), recursive = FALSE)
R <- mclapply(J, one, mc.cores = cores, mc.preschedule = FALSE)
bad <- vapply(R, inherits, logical(1), what = "try-error"); if (any(bad)) print(R[bad][[1]])
R <- rbindlist(R[!bad]); for (l in unique(R$level)) fwrite(R[level == l], sprintf("artifacts/obs_047/null_%s.csv", l))
print(R[, .(reps = .N, ok = sum(ok), refill_years = median(refill_years), mean_ratio = round(exp(mean(est[ok])), 2), lowest = round(exp(min(est[ok])), 2), highest = round(exp(max(est[ok])), 2), below_0.22 = sum(est[ok] <= log(0.22))), by = level])
