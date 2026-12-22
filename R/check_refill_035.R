# Does the refill effect survive a comparison at matched current water?
#
# In R/fit_guild_033.R the reference class (refill = 0) includes lakes that are
# dry now, and current water enters linearly, so "refill" could absorb a
# wet-versus-dry nonlinearity. Here only lakes that are wet now (relative
# wetness >= 0.1) enter, current water is a natural spline per species, and:
#   wet      refill against every other wet lake-year
#   matched  refill against sustained only (wet >= 10 of 12 months): Design 031 H1
#   slopes   matched, plus species- and lake-specific refill effects, which
#            widens the interval if the effect is not shared
# Usage: Rscript R/check_refill_035.R <guild> <wet|matched|slopes>
args0 <- commandArgs(trailingOnly = TRUE); variant <- args0[2]
src <- readLines("R/fit_guild_033.R")
commandArgs <- function(trailingOnly = TRUE) args0[1]
eval(parse(text = src[1:(grep("^res <- list\\(\\)", src) - 1)])); rm(commandArgs)
library(splines)
d <- d[now >= 0.1]
if (variant != "wet") d <- d[refill == 1 | sustained %in% 1]
d <- droplevels(d); uy <- unique(d[, .(uid, year, refill, now)])
f <- "count ~ species + species:log_area + wetland_class + species:trend_region:yr + species:ns(now, 3) + species:pf + refill + (1 | species:uid) + (1 | species:fyear) + (1 | visit)"
if (variant == "slopes") f <- paste(f, "+ (0 + refill | species) + (0 + refill | uid)")
fit <- glmmTMB(as.formula(f), data = d, family = nbinom2, dispformula = ~ species, control = glmmTMBControl(parallel = 1))
b <- summary(fit)$coefficients$cond["refill", ]
both <- uy[, .(b = any(refill == 1) & any(refill == 0)), by = uid]
out <- data.table(guild = args0[1], variant, lake_years = nrow(uy), refill_years = sum(uy$refill == 1), lakes_with_both = sum(both$b),
  now_refill = round(mean(uy[refill == 1, now]), 2), now_other = round(mean(uy[refill == 0, now]), 2),
  est = round(b[1], 2), ratio = round(exp(b[1]), 2), lo = round(exp(b[1] - 1.96 * b[2]), 2), hi = round(exp(b[1] + 1.96 * b[2]), 2),
  z = round(b[3], 2), conv = fit$fit$convergence == 0, pdHess = isTRUE(fit$sdr$pdHess))
dir.create("artifacts/refill_035", showWarnings = FALSE)
fwrite(out, sprintf("artifacts/refill_035/%s_%s.csv", args0[1], variant))
