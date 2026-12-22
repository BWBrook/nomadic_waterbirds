# Satellite-error null for the citizen-science test (docs/prespec_cs_043.md).
# Usage: Rscript R/cs_null_045.R <birdata|ebird> <base|noise|none> <cores>
source("R/cs_test_044.R"); library(parallel)
a <- commandArgs(trailingOnly = TRUE); src <- a[1]; level <- a[2]
d <- cs_data(src, design = "artifacts/cs_043/all_surveys.csv")
gf <- sprintf("artifacts/cs_043/%s_gen.rds", src)
if (file.exists(gf)) gen <- readRDS(gf) else {
  gen <- glmmTMB(cs_formula(src, refill = FALSE), data = d, family = binomial, control = glmmTMBControl(parallel = 4)); saveRDS(gen, gf) }
stopifnot(gen$fit$convergence == 0)
nd <- copy(d)[, visit := factor(paste("new", visit))]  # lake-month effects are redrawn, all others kept
eta <- predict(gen, nd, type = "link", allow.new.levels = TRUE); sv <- sqrt(VarCorr(gen)$cond$visit[1, 1])
one <- function(i) {
  set.seed(4500 + i + 1000 * (level == "noise") + 2000 * (level == "none"))
  z <- copy(d)[, y := rbinom(.N, 1, plogis(eta + rnorm(nlevels(nd$visit), 0, sv)[as.integer(nd$visit)]))]
  n <- fread(sprintf("artifacts/cs_043/null_%s_%d.csv", level, i))
  z <- merge(z[, !c("now", "state", "prev")], n, by = "event_id"); z <- z[species %in% z[, sum(y), by = species][V1 >= 20, species]]
  r <- cs_fit(prep(z), src); b <- summary(r$m)$coefficients$cond["refill", ]
  data.table(rep = i, est = b[1], se = b[2], refilled = uniqueN(z[state == "refilled", event_id]), slope = r$slope, ok = good(r$m))
}
r <- mclapply(1:40, one, mc.cores = as.integer(a[3]), mc.preschedule = FALSE)
bad <- vapply(r, inherits, logical(1), what = "try-error"); if (any(bad)) print(r[bad][[1]])
r <- rbindlist(r[!bad])[, `:=`(source = src, level = level)]; fwrite(r, sprintf("artifacts/cs_043/nullfit_%s_%s.csv", src, level))
print(r[, .(reps = .N, ok = sum(ok), refilled = median(refilled), mean_OR = round(exp(mean(est)), 2), p5_OR = round(exp(quantile(est, .05)), 3), min_OR = round(exp(min(est)), 2)), by = .(source, level)])
