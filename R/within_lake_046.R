# Is the refill effect a change within lakes, or a difference between lakes? (stage 046)
#
# The aerial (stage 040) and citizen-science (stage 044) models give lakes random
# effects, so lakes that often dry out and are always poor for a guild can pass as
# a refill effect. Here each lake's share of refilled lake-years (and its mean
# current water) enters separately, so `refill` compares a lake with itself.
# `both` also keeps only lakes seen in both states. Not pre-specified: added after
# the zero-error run of R/cs_null_045.R gave an odds ratio of 0.73 instead of 1.
# Usage: Rscript R/within_lake_046.R <aerial|birdata|ebird> <Pi|Du|...> <all|both>
args1 <- commandArgs(trailingOnly = TRUE); src <- args1[1]; g <- args1[2]; keep <- args1[3]
if (src == "aerial") {
  code <- readLines("R/aerial_history_040.R"); commandArgs <- function(trailingOnly = TRUE) c(g, "aerial")
  eval(parse(text = code[1:(grep("^fit <- glmmTMB", code) - 1)])); d[, cur := pf]
} else { source("R/cs_test_044.R"); d <- cs_data(src, g) }
ly <- unique(d[, .(uid, visit, refill, cur)])
if (keep == "both") { ok <- ly[, uniqueN(refill), by = uid][V1 == 2, uid]; d <- droplevels(d[uid %in% ok]); ly <- ly[uid %in% ok] }
d <- merge(d, ly[, .(refill_b = mean(refill), cur_b = mean(cur)), by = uid], by = "uid")
fm <- if (src == "aerial") as.formula(sub("+ refill ", "+ refill + refill_b + species:cur_b + (0 + refill | uid) ", f, fixed = TRUE)) else
  update(cs_formula(src), . ~ . + refill_b + species:cur_b)
fit <- if (src == "aerial") glmmTMB(fm, data = d, family = nbinom2, dispformula = ~ species, control = glmmTMBControl(parallel = 1)) else
  glmmTMB(fm, data = d, family = binomial, control = glmmTMBControl(parallel = 1))
b <- summary(fit)$coefficients$cond
row <- function(k) sprintf("%.2f (%.2f-%.2f)", exp(b[k, 1]), exp(b[k, 1] - 1.96 * b[k, 2]), exp(b[k, 1] + 1.96 * b[k, 2]))
fwrite(data.table(source = src, guild = g, lakes = keep, n_lakes = uniqueN(ly$uid), lakes_both = ly[, uniqueN(refill), by = uid][, sum(V1 == 2)],
  refill_visits = ly[, sum(refill)], within_lake = row("refill"), between_lake = row("refill_b"),
  ok = fit$fit$convergence == 0 && isTRUE(fit$sdr$pdHess)), sprintf("artifacts/cs_043/within_%s_%s_%s.csv", src, g, keep))
