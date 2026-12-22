# Blocked validation of the Design 031 models for one guild (section 7).
#
# Usage: Rscript R/validate_guild_034.R <guild> [cores]
#
# Fold types (related rows always held out together):
#   forward  - fit on years <= t, predict t+1..t+3, t in 2001, 2004, 2007, 2010, 2013, 2016
#   band     - leave one EAWS band out (10 folds)
#   episode  - hold out the driest third, then the wettest third, of years, ranked
#              by eastern-Australia September regional wetness (bird-independent)
#   region   - leave river regions out, grouped into 8 folds by a fixed shuffle
# Held-out units and years enter with their random effects set to zero
# (allow.new.levels), so prediction cannot borrow their own counts; the score
# integrates over the variance of those unseen effects.
#
# Scores per held-out row: negative-binomial log predictive density (using the
# fitted species dispersion). The decisive comparison is the paired gain in
# summed log score of each model over the one before it (static -> now -> hist
# -> histreg) on identical rows. Within-unit anomaly skill (Spearman of
# predicted versus observed counts across years within a unit-species with
# >= 4 held-out years) comes mainly from the band, region and episode folds,
# where whole units or many years are held out.
#
# Output: artifacts/validation_034/<guild>_scores.csv (one row per fold x model)
# and <guild>_preds.parquet (one row per held-out row x model, with its log
# score), summarised by scripts/summarise_validation_034.py. Summed log scores
# are dominated by a few huge flocks, so the summary uses paired, unit-level
# comparisons rather than raw sums.

suppressPackageStartupMessages({ library(glmmTMB); library(data.table); library(arrow); library(parallel) })
args <- commandArgs(trailingOnly = TRUE)
guild_sel <- args[1]
cores <- if (length(args) > 1) as.integer(args[2]) else 4L
out_dir <- "artifacts/validation_034"; dir.create(out_dir, showWarnings = FALSE, recursive = TRUE)

src <- readLines("R/fit_guild_033.R")
# reuse the data preparation and formulas from the fitting script
prep_end <- grep("^res <- list\\(\\)", src) - 1
commandArgs <- function(trailingOnly = TRUE) c(guild_sel)
eval(parse(text = src[1:prep_end]))
rm(commandArgs)
out_dir <- "artifacts/validation_034"  # the fitting script's preamble sets its own out_dir
fold_dir <- file.path(out_dir, "folds"); dir.create(fold_dir, showWarnings = FALSE, recursive = TRUE)

# fold definitions -----------------------------------------------------------
yr_reg <- d[, .(regw = mean(reg250)), by = year]
dry_years <- yr_reg[order(regw)][1:ceiling(.N / 3), year]
wet_years <- yr_reg[order(-regw)][1:ceiling(.N / 3), year]
band_of <- unique(d[, .(uid, band)])
set.seed(34)
rr <- unique(d$river_region); rr_fold <- setNames(sample(rep(1:8, length.out = length(rr))), rr)
folds <- c(
  lapply(c(2001, 2004, 2007, 2010, 2013, 2016), function(t)
    list(type = "forward", id = paste0("fwd", t), train = d$year <= t, test = d$year %in% (t + 1):(t + 3))),
  lapply(sort(unique(d$band)), function(b)
    list(type = "band", id = paste0("band", b), train = d$band != b, test = d$band == b)),
  list(list(type = "episode", id = "dry_third", train = !(d$year %in% dry_years), test = d$year %in% dry_years),
       list(type = "episode", id = "wet_third", train = !(d$year %in% wet_years), test = d$year %in% wet_years)),
  lapply(1:8, function(k) { f <- rr_fold[as.character(d$river_region)] == k
    list(type = "region", id = paste0("region", k), train = !f, test = f) })
)

# Marginal NB log density: integrates over the normal random effects whose levels
# were not seen in training (sd per row), on a fixed grid. Plugging in zero for
# them is overconfident and lets a few flocks dominate the score.
Z <- seq(-6, 6, length.out = 121); LW <- dnorm(Z, log = TRUE); LW <- LW - log(sum(exp(LW)))
nb_logdens <- function(y, mu, theta, sd) {
  lp <- vapply(seq_along(Z), function(k) LW[k] + dnbinom(y, size = theta, mu = mu * exp(sd * Z[k]), log = TRUE),
               numeric(length(y)))
  m <- do.call(pmax, as.data.frame(lp)); m + log(rowSums(exp(lp - m)))
}

run_fold <- function(f) {
  # resume: each finished fold is saved and reused on rerun
  cache <- file.path(fold_dir, sprintf("%s_%s.rds", guild_sel, f$id))
  if (file.exists(cache)) return(readRDS(cache))
  tr <- d[f$train]; te <- d[f$test]
  # keep only test species/classes/regions seen in training
  te <- te[species %in% tr$species & wetland_class %in% tr$wetland_class & trend_region %in% tr$trend_region]
  if (nrow(te) < 50) return(NULL)
  out <- list(); preds <- list(); coefs <- list()
  for (m in names(forms)) {
    # one thread per fit: parallelism is across folds, and nested threads oversubscribe the machine
    fit <- tryCatch(glmmTMB(as.formula(forms[[m]]), data = tr, family = nbinom2, dispformula = ~ species,
                            control = glmmTMBControl(parallel = 1)),
                    error = function(e) NULL)
    if (is.null(fit)) next
    mu <- predict(fit, newdata = te, type = "response", allow.new.levels = TRUE)
    th <- predict(fit, newdata = te, type = "disp", allow.new.levels = TRUE)  # nbinom2 theta per row
    vc <- vapply(VarCorr(fit)$cond, function(v) v[1, 1], numeric(1))
    stopifnot(all(c("species:uid", "species:fyear", "visit") %in% names(vc)))
    new_uid <- !(paste(te$species, te$uid) %in% paste(tr$species, tr$uid))
    new_yr <- !(paste(te$species, te$year) %in% paste(tr$species, tr$year))
    sd_new <- sqrt(vc[["species:uid"]] * new_uid + vc[["species:fyear"]] * new_yr + vc[["visit"]])
    ld <- nb_logdens(te$count, mu, th, sd_new)
    cf <- summary(fit)$coefficients$cond
    hk <- intersect(c("refill", "drying", "filling", "w7_12_w", "w13_24_w", "now_w:reg250"), rownames(cf))
    if (length(hk)) coefs[[m]] <- data.table(guild = guild_sel, fold_type = f$type, fold = f$id, model = m,
                                             term = hk, est = cf[hk, 1], z = cf[hk, 3])
    out[[m]] <- data.table(guild = guild_sel, fold_type = f$type, fold = f$id, model = m, n = nrow(te),
                           logscore = sum(ld), converged = fit$fit$convergence == 0,
                           pdHess = isTRUE(fit$sdr$pdHess))
    preds[[m]] <- data.table(te[, .(uid, species, year, count)], model = m, mu = mu, theta = th, sd_new = sd_new, ld = ld,
                             fold_type = f$type, fold_id = f$id)
  }
  r <- list(scores = rbindlist(out), preds = rbindlist(preds), coefs = rbindlist(coefs))
  tmp <- paste0(cache, ".part"); saveRDS(r, tmp); file.rename(tmp, cache)  # never leave a half-written fold
  r
}

only <- Sys.getenv("NW_FOLD")  # run a single fold, for timing
if (only == "list") { cat(paste0("FOLD ", vapply(folds, `[[`, "", "id")), sep = "\n"); quit(save = "no") }
if (nzchar(only)) {
  print(system.time(run_fold(Filter(function(f) f$id == only, folds)[[1]]))); quit(save = "no")
}
res <- mclapply(folds, run_fold, mc.cores = cores, mc.preschedule = FALSE)
bad <- vapply(res, inherits, logical(1), what = "try-error")
if (any(bad)) stop("folds failed: ", paste(vapply(folds[bad], `[[`, "", "id"), collapse = ", "))
res <- res[!vapply(res, is.null, logical(1))]
scores <- rbindlist(lapply(res, `[[`, "scores"))
fwrite(scores, file.path(out_dir, sprintf("%s_scores.csv", guild_sel)))
preds <- rbindlist(lapply(res, `[[`, "preds"))
preds[, guild := guild_sel]
fwrite(rbindlist(lapply(res, `[[`, "coefs")), file.path(out_dir, sprintf("%s_foldcoefs.csv", guild_sel)))
write_parquet(preds, file.path(out_dir, sprintf("%s_preds.parquet", guild_sel)))
print(scores[, .(logscore = sum(logscore)), by = .(fold_type, model)])
