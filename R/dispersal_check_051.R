# Is the piscivore refill deficit just birds dispersing after rain? (stage 051)
#
# Caley et al. (2021) report that pelicans, darters and cormorants leave surveyed
# wetlands after recent rain. Refilled lakes also follow rain. Within-lake aerial
# model of R/within_lake_046.R with, in turn:
#   base      no change
#   regional  species-specific effect of regional water within 100 and 750 km,
#             as departures from the lake's own mean
#   bandyear  a species effect for every survey band in every year, so refilled
#             lakes are compared with lakes in the same band and year
# Usage: Rscript R/dispersal_check_051.R <Pi|Du> <base|regional|bandyear>
a51 <- commandArgs(trailingOnly = TRUE); g <- a51[1]
code <- readLines("R/aerial_history_040.R"); commandArgs <- function(trailingOnly = TRUE) c(g, "aerial")
eval(parse(text = code[1:(grep("^fit <- glmmTMB", code) - 1)])); v <- a51[2]
d <- droplevels(d[!is.na(regional_wet_frac_100)])
for (k in c(100, 750)) { x <- log(d[[paste0("regional_wet_frac_", k)]] + 1e-4); m <- tapply(x, d$uid, mean); r <- x - m[as.character(d$uid)]; set(d, j = paste0("r", k), value = as.numeric(r / sd(r))) }
ly <- unique(d[, .(uid, visit, refill, pf)]); d <- merge(d, ly[, .(refill_b = mean(refill), cur_b = mean(pf)), by = uid], by = "uid")
d[, by := factor(paste(band, year))]
add <- c(base = "", regional = "+ species:r100 + species:r750 ", bandyear = "+ (1 | species:by) ")[[v]]
f51 <- sub("+ refill ", paste0("+ refill + refill_b + species:cur_b + (0 + refill | uid) ", add), f, fixed = TRUE); stopifnot(f51 != f)
fit <- glmmTMB(as.formula(f51), data = d, family = nbinom2, dispformula = ~ species, control = glmmTMBControl(parallel = 1))
b <- summary(fit)$coefficients$cond["refill", ]
fwrite(data.table(guild = g, variant = v, lake_years = nrow(ly), refill_years = ly[, sum(refill)], ratio = round(exp(b[1]), 2), lo = round(exp(b[1] - 1.96 * b[2]), 2),
  hi = round(exp(b[1] + 1.96 * b[2]), 2), ok = fit$fit$convergence == 0 && isTRUE(fit$sdr$pdHess)), sprintf("artifacts/obs_047/dispersal_%s_%s.csv", g, v))
