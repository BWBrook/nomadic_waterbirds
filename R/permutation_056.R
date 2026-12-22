# Within-lake permutation test of the headline (stage 056). The refill label is
# shuffled among each lake's own lake-years, keeping bird counts, water level and
# year in place, and the within-lake model of R/within_lake_046.R is refitted.
# Usage: Rscript R/permutation_056.R <guild> <cores> <reps>
a56 <- commandArgs(trailingOnly = TRUE); g <- a56[1]
code <- readLines("R/aerial_history_040.R"); commandArgs <- function(trailingOnly = TRUE) c(g, "aerial")
eval(parse(text = code[1:(grep("^fit <- glmmTMB", code) - 1)])); library(parallel)
ly <- unique(d[, .(uid, visit, refill, pf)])
d <- merge(d, ly[, .(refill_b = mean(refill), cur_b = mean(pf)), by = uid], by = "uid")
f56 <- sub("+ refill ", "+ refill + refill_b + species:cur_b + (0 + refill | uid) ", f, fixed = TRUE); stopifnot(f56 != f)
one <- function(i) {
  cache <- sprintf("artifacts/obs_047/perm/%s_%d.csv", g, i); if (file.exists(cache)) return(fread(cache))
  z <- copy(d)
  if (i > 0) { set.seed(5600 + i); s <- copy(ly)[, new := refill[sample.int(.N)], by = uid]; z[, refill := s$new[match(visit, s$visit)]] }
  m <- glmmTMB(as.formula(f56), data = z, family = nbinom2, dispformula = ~ species, control = glmmTMBControl(parallel = 1))
  b <- summary(m)$coefficients$cond["refill", ]
  o <- data.table(rep = i, est = b[1], z = b[3], ok = m$fit$convergence == 0 && isTRUE(m$sdr$pdHess)); fwrite(o, cache); o
}
r <- mclapply(0:as.integer(a56[3]), one, mc.cores = as.integer(a56[2]), mc.preschedule = FALSE)
r <- rbindlist(r[!vapply(r, inherits, logical(1), what = "try-error")]); fwrite(r, sprintf("artifacts/obs_047/perm_%s.csv", g))
o <- r[rep == 0]; p <- r[rep > 0 & ok == TRUE]
cat(sprintf("%s observed %.2f (z %.2f) | permutations %d: mean %.2f, range %.2f-%.2f, sd(log) %.2f vs model se %.2f, share |z|>1.96 %.2f, as low as observed %d\n",
  g, exp(o$est), o$z, nrow(p), exp(mean(p$est)), exp(min(p$est)), exp(max(p$est)), sd(p$est), o$est / o$z, mean(abs(p$z) > 1.96), sum(p$est <= o$est)))
