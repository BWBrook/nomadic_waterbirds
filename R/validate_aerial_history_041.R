# Held-out test of the satellite-free refill contrast (stage 041): the "aerial"
# model of R/aerial_history_040.R with and without refill, on the fold types and
# marginal scoring of R/validate_guild_034.R.
# Usage: NW_CORES=4 [NW_TREND=none] Rscript R/validate_aerial_history_041.R <guild>
g <- commandArgs(trailingOnly = TRUE)[1]; suppressPackageStartupMessages(library(parallel))
src <- readLines("R/aerial_history_040.R"); val <- readLines("R/validate_guild_034.R")
commandArgs <- function(trailingOnly = TRUE) c(g, "aerial")
eval(parse(text = src[1:(grep("^fit <- glmmTMB", src) - 1)]))
u <- fread("docs/unit_regions_032.csv")[unit_type == "lake"]
d[, river_region := u$river_region[match(as.character(uid), u$support_id)]]; stopifnot(!anyNA(d$river_region))
d[, reg250 := log(regional_wet_frac_250 + 1e-4)]
eval(parse(text = val[grep("^yr_reg <- ", val):(grep("^run_fold <- ", val) - 1)]))
nt <- Sys.getenv("NW_TREND") == "none"
if (nt) { f0 <- f; f <- sub("+ species:trend_region:yr ", "", f, fixed = TRUE); stopifnot(f != f0) }
fm <- list(water = sub("+ refill ", "", f, fixed = TRUE), refill = f); stopifnot(fm$water != f)
one <- function(k) {
  tr <- droplevels(d[k$train]); te <- d[k$test]
  te <- te[species %in% tr$species & wetland_class %in% tr$wetland_class & trend_region %in% tr$trend_region]
  if (nrow(te) < 50 || uniqueN(tr[refill == 1, visit]) < 20) return(NULL)
  r <- te[, .(uid = as.character(uid), species = as.character(species), year, count, refill)]
  for (m in names(fm)) {
    fit <- glmmTMB(as.formula(fm[[m]]), data = tr, family = nbinom2, dispformula = ~ species, control = glmmTMBControl(parallel = 1))
    vc <- vapply(VarCorr(fit)$cond, function(v) v[1, 1], numeric(1))
    s <- sqrt(vc[["species:uid"]] * !(paste(te$species, te$uid) %in% paste(tr$species, tr$uid)) +
              vc[["species:fyear"]] * !(paste(te$species, te$year) %in% paste(tr$species, tr$year)) + vc[["visit"]])
    r[[paste0("ld_", m)]] <- nb_logdens(te$count, predict(fit, te, type = "response", allow.new.levels = TRUE),
                                        predict(fit, te, type = "disp", allow.new.levels = TRUE), s)
  }
  data.table(guild = g, fold_type = k$type, fold = k$id, r, est = fixef(fit)$cond[["refill"]],
             ok = fit$fit$convergence == 0 && isTRUE(fit$sdr$pdHess))
}
res <- mclapply(folds, one, mc.cores = as.integer(Sys.getenv("NW_CORES", "1")), mc.preschedule = FALSE)
bad <- vapply(res, inherits, logical(1), what = "try-error"); if (any(bad)) { print(res[bad][[1]]); stop("a fold failed") }
fwrite(rbindlist(res), sprintf("artifacts/aerial_history_040/%s_heldout%s.csv.gz", g, if (nt) "_notrend" else ""))
