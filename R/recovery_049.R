# Recovery after refilling, as planned in docs/recovery_049.md.
# Usage: Rscript R/recovery_049.R <Pi|Du>
suppressPackageStartupMessages({ library(glmmTMB); library(data.table); library(arrow); library(splines) })
g <- commandArgs(trailingOnly = TRUE)[1]
d <- as.data.table(read_parquet("artifacts/aerial_032/analysis.parquet"))[guild == g & !is.na(percent_full)]
d <- merge(d, fread("docs/unit_regions_032.csv")[unit_type == "lake", .(uid = support_id, trend_region)], by = "uid")
d[, pf := percent_full / 100]; P <- unique(d[, .(uid, year, pf)]); setkey(P, uid, year)
since <- function(u, y) {  # years since dry; 6 = six or more, or five recorded wet Octobers before with none dry; NA = unknown
  for (k in 1:5) { p <- P[.(u, y - k), pf]; if (is.na(p)) return(NA_real_); if (p <= 0.05) return(k); if (p < 0.1) return(NA_real_) }
  6
}
P[, k := mapply(since, uid, year)]
d <- merge(d, P[, .(uid, year, k)], by = c("uid", "year"))[pf >= 0.1 & !is.na(k)]
d[, cls := factor(fifelse(k >= 6, "6+", fifelse(k >= 4, "4-5", as.character(k))), levels = c("6+", "1", "2", "3", "4-5"))]
d[, `:=`(log_area = as.numeric(scale(log(wb_area_m2))), yr = (year - 2004) / 10, fyear = factor(year), visit = factor(paste(uid, year)),
         recent = as.integer(k < 6), x = fifelse(k >= 6, 0, fifelse(k >= 4, 4.5, k)))]
for (v in c("species", "uid", "trend_region", "wetland_class")) set(d, j = v, value = factor(d[[v]]))
ly <- unique(d[, .(uid, visit, cls, recent, x, pf)])
m <- ly[, .(cur_b = mean(pf), b1 = mean(cls == "1"), b2 = mean(cls == "2"), b3 = mean(cls == "3"), b4 = mean(cls == "4-5"), rec_b = mean(recent), x_b = mean(x)), by = uid]
d <- droplevels(merge(d, m, by = "uid"))
base <- "count ~ species + species:log_area + wetland_class + species:trend_region:yr + species:ns(pf, 3) + species:cur_b + (1 | species:uid) + (1 | species:fyear) + (1 | visit) + (0 + recent | uid)"
fit <- function(add) glmmTMB(as.formula(paste(base, add)), data = d, family = nbinom2, dispformula = ~ species, control = glmmTMBControl(parallel = 1))
get <- function(m, rows, what) { b <- summary(m)$coefficients$cond[rows, , drop = FALSE]
  data.table(guild = g, model = what, term = rows, est = b[, 1], se = b[, 2], ok = m$fit$convergence == 0 && isTRUE(m$sdr$pdHess)) }
a <- get(fit("+ cls + b1 + b2 + b3 + b4"), paste0("cls", c("1", "2", "3", "4-5")), "class")
b <- get(fit("+ recent + x + rec_b + x_b"), "x", "trend")
n <- merge(ly[, .(lake_years = .N, lakes = uniqueN(uid)), by = cls], d[, .(seen = round(mean(count > 0), 3)), by = cls], by = "cls")[, guild := g]
fwrite(rbind(a, b), sprintf("artifacts/obs_047/recovery_%s.csv", g)); fwrite(n, sprintf("artifacts/obs_047/recovery_n_%s.csv", g))
o <- rbind(a, b); print(o[, .(guild, model, term, ratio = round(exp(est), 2), lo = round(exp(est - 1.96 * se), 2), hi = round(exp(est + 1.96 * se), 2), ok)]); print(n)
