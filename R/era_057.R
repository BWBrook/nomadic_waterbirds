# Headline model restricted to the period when dry lakes were recorded (stage 057).
#   full      all years, as published in the first draft
#   era       2009-2019, so that both the count and the previous October fall in 2008 or later
#   no2016    era without 2016, which supplies many refills
#   half      era, lakes at least half full now
#   close     era, within-lake: long-wet years kept only if within 10 points of one of the lake's refilled years
# Usage: Rscript R/era_057.R <guild> <variant> [permutation number, 0 = none]
a57 <- commandArgs(trailingOnly = TRUE); g <- a57[1]
code <- readLines("R/aerial_history_040.R"); commandArgs <- function(trailingOnly = TRUE) c(g, "aerial")
eval(parse(text = code[1:(grep("^fit <- glmmTMB", code) - 1)])); v57 <- a57[2]; pm <- if (length(a57) > 2) as.integer(a57[3]) else 0L
if (v57 != "full") d <- d[year >= 2009]
if (v57 == "no2016") d <- d[year != 2016]
if (v57 == "half") d <- d[pf >= 0.5]
if (v57 == "close") { L <- unique(d[, .(uid, visit, refill, pf)]); r <- L[refill == 1]
  ok <- L[refill == 0][, any(abs(pf - r[uid == .BY$uid, pf]) <= 0.10), by = .(uid, visit)][V1 == TRUE, visit]; d <- d[(refill == 1 | visit %in% ok) & uid %in% intersect(r$uid, L[visit %in% ok, uid])] }
d <- droplevels(d); d <- droplevels(d[species %in% d[, sum(count > 0), by = species][V1 >= 10, species]])
ly <- unique(d[, .(uid, visit, refill, pf)]); d <- merge(d, ly[, .(refill_b = mean(refill), cur_b = mean(pf)), by = uid], by = "uid")
if (pm > 0) { set.seed(5700 + pm); s <- copy(ly)[, new := refill[sample.int(.N)], by = uid]; d[, refill := s$new[match(visit, s$visit)]] }
f57 <- sub("+ refill ", "+ refill + refill_b + species:cur_b + (0 + refill | uid) ", f, fixed = TRUE); stopifnot(f57 != f)
if (uniqueN(d$wetland_class) < 2) f57 <- sub("+ wetland_class ", "", f57, fixed = TRUE)
fit <- glmmTMB(as.formula(f57), data = d, family = nbinom2, dispformula = ~ species, control = glmmTMBControl(parallel = 1))
b <- summary(fit)$coefficients$cond["refill", ]
o <- data.table(guild = g, variant = v57, perm = pm, lake_years = nrow(ly), refill_years = ly[, sum(refill)], lakes_both = ly[, uniqueN(refill), by = uid][, sum(V1 == 2)], species = uniqueN(d$species),
  est = b[1], se = b[2], ratio = round(exp(b[1]), 2), lo = round(exp(b[1] - 1.96 * b[2]), 2), hi = round(exp(b[1] + 1.96 * b[2]), 2), ok = fit$fit$convergence == 0 && isTRUE(fit$sdr$pdHess))
dir.create("artifacts/era_057", showWarnings = FALSE); fwrite(o, sprintf("artifacts/era_057/%s_%s_%d.csv", g, v57, pm))
