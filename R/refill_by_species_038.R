# Matched-water refill effect for each species of one guild (stage 038).
# Usage: Rscript R/refill_by_species_038.R <guild>
g <- commandArgs(trailingOnly = TRUE)[1]; chk <- readLines("R/check_refill_035.R")
commandArgs <- function(trailingOnly = TRUE) c(g, "matched")
eval(parse(text = chk[1:(grep("^fit <- glmmTMB", chk) - 1)]))
fs <- sub("+ refill ", "+ species:refill ", f, fixed = TRUE); stopifnot(fs != f)
fit <- glmmTMB(as.formula(fs), data = d, family = nbinom2, dispformula = ~ species, control = glmmTMBControl(parallel = 1))
b <- summary(fit)$coefficients$cond; b <- b[grepl(":refill$", rownames(b)), ]
n <- d[count > 0, .(seen_refilled = sum(refill == 1), seen_sustained = sum(refill == 0)), by = species]
o <- merge(data.table(species = sub("^species(.*):refill$", "\\1", rownames(b)), ratio = round(exp(b[, 1]), 2),
  lo = round(exp(b[, 1] - 1.96 * b[, 2]), 2), hi = round(exp(b[, 1] + 1.96 * b[, 2]), 2)), n, by = "species", all.x = TRUE)
o[, ok := fit$fit$convergence == 0 && isTRUE(fit$sdr$pdHess)]; fwrite(o, sprintf("artifacts/refill_035/%s_species.csv", g)); print(o)
