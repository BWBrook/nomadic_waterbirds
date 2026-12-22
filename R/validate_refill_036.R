# Held-out test of the matched-water refill contrast (Design 031, H1).
# Same data and formula as the "matched" variant of R/check_refill_035.R, same
# fold types and marginal scoring as R/validate_guild_034.R. Compares the model
# with and without the refill term on identical held-out rows.
# Usage: NW_CORES=8 Rscript R/validate_refill_036.R <guild>
g <- commandArgs(trailingOnly = TRUE)[1]
chk <- readLines("R/check_refill_035.R"); val <- readLines("R/validate_guild_034.R")
commandArgs <- function(trailingOnly = TRUE) c(g, "matched")
eval(parse(text = chk[1:(grep("^fit <- glmmTMB", chk) - 1)]))
eval(parse(text = val[grep("^yr_reg <- ", val):(grep("^run_fold <- ", val) - 1)]))  # folds and nb_logdens
# NW_TREND=none drops the species-by-region linear trends, whose extrapolation
# dominated the forward and wet-year folds; year random effects remain.
no_trend <- Sys.getenv("NW_TREND") == "none"
if (no_trend) { f0 <- f; f <- sub("+ species:trend_region:yr ", "", f, fixed = TRUE); stopifnot(f != f0) }
fm <- list(water = sub("+ refill ", "", f, fixed = TRUE), refill = f); stopifnot(fm$water != f)
library(parallel); cores <- as.integer(Sys.getenv("NW_CORES", "1"))
one <- function(k) {
  tr <- droplevels(d[k$train]); te <- d[k$test]
  te <- te[species %in% tr$species & wetland_class %in% tr$wetland_class & trend_region %in% tr$trend_region]
  if (nrow(te) < 50 || uniqueN(tr[refill == 1, visit]) < 20) return(NULL)
  r <- te[, .(uid, species, year, count, refill)]; ok <- TRUE
  for (m in names(fm)) {
    fit <- tryCatch(glmmTMB(as.formula(fm[[m]]), data = tr, family = nbinom2, dispformula = ~ species,
                            control = glmmTMBControl(parallel = 1)), error = function(e) NULL)
    if (is.null(fit)) { ok <- FALSE; break }
    vc <- vapply(VarCorr(fit)$cond, function(v) v[1, 1], numeric(1))
    s <- sqrt(vc[["species:uid"]] * !(paste(te$species, te$uid) %in% paste(tr$species, tr$uid)) +
              vc[["species:fyear"]] * !(paste(te$species, te$year) %in% paste(tr$species, tr$year)) + vc[["visit"]])
    r[[paste0("ld_", m)]] <- nb_logdens(te$count, predict(fit, te, type = "response", allow.new.levels = TRUE),
                                        predict(fit, te, type = "disp", allow.new.levels = TRUE), s)
    r[[paste0("good_", m)]] <- fit$fit$convergence == 0 && isTRUE(fit$sdr$pdHess)
  }
  if (!ok) stop("fit failed in fold ", k$id)
  r$est <- fixef(fit)$cond[["refill"]]
  data.table(guild = g, fold_type = k$type, fold = k$id, r)
}
res <- mclapply(folds, one, mc.cores = cores, mc.preschedule = FALSE)
if (any(vapply(res, inherits, logical(1), what = "try-error"))) stop("a fold failed")
fwrite(rbindlist(res), sprintf("artifacts/refill_035/%s_heldout%s.csv.gz", g, if (no_trend) "_notrend" else ""))
