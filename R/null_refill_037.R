# Could satellite error alone produce the piscivore refill deficit?
# Counts are simulated from a piscivore model with current water only (no
# history), using the observed wetness as truth. The analyst's data come from
# scripts/null_covariates_037.py. Each replicate is refitted with the "matched"
# model of R/check_refill_035.R. Usage: Rscript R/null_refill_037.R <cores> [base|harsh] [species]
a0 <- commandArgs(trailingOnly = TRUE); cores <- as.integer(a0[1]); level <- if (length(a0) > 1) a0[2] else "base"
chk <- readLines("R/check_refill_035.R")
src <- readLines("R/fit_guild_033.R"); commandArgs <- function(trailingOnly = TRUE) "Pi"
eval(parse(text = src[1:(grep("^res <- list\\(\\)", src) - 1)])); rm(commandArgs)
library(splines); library(parallel)
variant <- "matched"; eval(parse(text = chk[grep("^f <- ", chk)]))
gen_f <- sub("+ species:pf + refill ", "", f, fixed = TRUE); stopifnot(gen_f != f)
gen <- glmmTMB(as.formula(gen_f), data = d, family = nbinom2, dispformula = ~ species, control = glmmTMBControl(parallel = 4))
stopifnot(gen$fit$convergence == 0)
# "species" as a third argument fits a refill effect per species, to see whether
# error alone mimics the diver versus surface-feeder pattern of stage 038.
by_sp <- length(a0) > 2 && a0[3] == "species"
f_fit <- if (by_sp) sub("+ refill ", "+ species:refill ", f, fixed = TRUE) else f; stopifnot(!by_sp || f_fit != f)
base <- unique(d[, .(uid, year, species, wetland_class, log_area, trend_region, yr, fyear)])
one <- function(i) {
  set.seed(3700 + i)
  z <- merge(base, fread(sprintf("artifacts/null_037/cov_%s_%d.csv", level, i)), by = c("uid", "year"))[!is.na(true_now)]
  z[, visit := factor(paste("new", uid, year))]
  nd <- copy(z)[, now := true_now]
  eta <- predict(gen, nd, type = "link", allow.new.levels = TRUE)
  v <- rnorm(nlevels(z$visit), 0, sqrt(VarCorr(gen)$cond$visit[1, 1]))[as.integer(z$visit)]
  z[, count := rnbinom(.N, size = predict(gen, nd, type = "disp", allow.new.levels = TRUE), mu = exp(eta + v))]
  z <- droplevels(z[!is.na(now) & now >= 0.1 & !is.na(refill) & (refill == 1 | sustained %in% 1)])
  fit <- glmmTMB(as.formula(f_fit), data = z, family = nbinom2, dispformula = ~ species, control = glmmTMBControl(parallel = 1))
  if (by_sp) {
    b <- summary(fit)$coefficients$cond; b <- b[grepl(":refill$", rownames(b)), ]
    return(data.table(rep = i, species = sub("^species(.*):refill$", "\\1", rownames(b)), est = b[, 1], z = b[, 3],
                      ok = fit$fit$convergence == 0 && isTRUE(fit$sdr$pdHess)))
  }
  b <- summary(fit)$coefficients$cond["refill", ]
  data.table(rep = i, est = b[1], z = b[3], refill_years = uniqueN(z[refill == 1, visit]),
             ok = fit$fit$convergence == 0 && isTRUE(fit$sdr$pdHess))
}
r <- mclapply(1:40, one, mc.cores = cores, mc.preschedule = FALSE)
bad <- vapply(r, inherits, logical(1), what = "try-error"); if (any(bad)) print(r[bad][[1]])
if (by_sp) {
  r <- rbindlist(r[!bad]); fwrite(r, sprintf("artifacts/null_037/null_%s_species.csv", level))
  cat("replicates", uniqueN(r$rep), "clean", uniqueN(r[ok == TRUE, rep]), "\n"); quit(save = "no")
}
r <- rbindlist(r[!bad]); fwrite(r, sprintf("artifacts/null_037/null_%s.csv", level))
obs <- fread("artifacts/refill_035/Pi_matched.csv")
cat(sprintf("replicates %d (fit warnings %d); median refill years %g (real %d)\n", nrow(r), sum(!r$ok), median(r$refill_years), obs$refill_years))
cat(sprintf("null estimate: mean %.2f, range %.2f to %.2f; |z|>1.96 in %.0f%%, largest |z| %.2f\n", mean(r$est), min(r$est), max(r$est), 100 * mean(abs(r$z) > 1.96), max(abs(r$z))))
cat(sprintf("observed: estimate %.2f, z %.2f\n", obs$est, obs$z))
