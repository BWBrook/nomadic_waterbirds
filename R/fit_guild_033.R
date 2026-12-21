# Fit the Design 031 abundance models for one guild (section 5.1).
#
# Usage: Rscript R/fit_guild_033.R <guild> [model ...]
#   guild: Du, He, La, Pi, Sh
#   model: static, now, hist, histreg (default: all four, nested in that order)
#
# Data: artifacts/aerial_032/analysis.parquet (scripts/aerial_table_032.py),
# docs/unit_regions_032.csv. Years 1989-2019 (full 24-month history).
#
# Hydrology terms are split into each unit's mean ("_b", between) and the
# year's departure from it ("_w", within). Inference on hydrological memory
# rests on the within terms. Current water enters twice: satellite
# August-September relative wetness (now) and the aerial observers' October
# percent full (pf). Two independent measurements of current water reduce the
# chance that lag terms soak up measurement error (docs/simulate_memory_032*.md).
#
# History terms are common to the guild. Species random slopes on refill and
# drying gave singular fits with 4-10 species per guild, so species
# heterogeneity is examined separately rather than in these models.
#
# Outputs: artifacts/models_033/<guild>_<model>.rds and a coefficient CSV.

suppressPackageStartupMessages({
  library(glmmTMB); library(data.table); library(arrow)
})
args <- commandArgs(trailingOnly = TRUE)
guild_sel <- args[1]
models <- if (length(args) > 1) args[-1] else c("static", "now", "hist", "histreg")
out_dir <- "artifacts/models_033"; dir.create(out_dir, showWarnings = FALSE, recursive = TRUE)

d <- as.data.table(read_parquet("artifacts/aerial_032/analysis.parquet"))
reg <- fread("docs/unit_regions_032.csv")[unit_type == "lake", .(uid = support_id, trend_region, river_region)]
d <- merge(d, reg, by = "uid")
d <- d[guild == guild_sel & year >= 1989 & year <= 2019]
d[, pf := percent_full / 100]
d[, drying := as.integer(limb == "drying")]
d[, filling := as.integer(limb == "filling")]
need <- c("now", "pf", "w7_12", "w13_24", "refill", "limb", "regional_wet_frac_250")
d <- d[complete.cases(d[, ..need])]
# within / between decomposition (unit means over the rows used)
for (v in c("now", "pf", "w7_12", "w13_24")) {
  d[, paste0(v, "_b") := mean(get(v)), by = uid]
  d[, paste0(v, "_w") := get(v) - get(paste0(v, "_b"))]
}
d[, reg250 := as.numeric(scale(log(regional_wet_frac_250 + 1e-4)))]
d[, log_area := as.numeric(scale(log(wb_area_m2)))]
d[, yr := (year - 2004) / 10]
d[, `:=`(species = factor(species), uid = factor(uid), fyear = factor(year),
         visit = factor(paste(uid, year)), trend_region = factor(trend_region),
         wetland_class = factor(wetland_class))]
cat(sprintf("%s: %d rows, %d units, %d years, %d species\n", guild_sel, nrow(d), uniqueN(d$uid),
            uniqueN(d$year), uniqueN(d$species)))

base <- "count ~ species + species:log_area + wetland_class + species:trend_region:yr + (1 | species:uid) + (1 | species:fyear) + (1 | visit)"
forms <- list(
  static  = base,
  now     = paste(base, "+ species:(now_b + now_w + pf_w)"),
  hist    = paste(base, "+ species:(now_b + now_w + pf_w) + refill + drying + filling + w7_12_w + w13_24_w"),
  histreg = paste(base, "+ species:(now_b + now_w + pf_w) + refill + drying + filling + w7_12_w + w13_24_w",
                  "+ now_w:reg250 + reg250")
)
res <- list()
for (m in models) {
  t0 <- Sys.time()
  fit <- tryCatch(glmmTMB(as.formula(forms[[m]]), data = d, family = nbinom2, dispformula = ~ species,
                          control = glmmTMBControl(parallel = 4)),
                  error = function(e) { message(m, ": ", conditionMessage(e)); NULL })
  el <- as.numeric(difftime(Sys.time(), t0, units = "secs"))
  if (is.null(fit)) next
  saveRDS(fit, file.path(out_dir, sprintf("%s_%s.rds", guild_sel, m)))
  cf <- as.data.table(summary(fit)$coefficients$cond, keep.rownames = "term")
  cf[, `:=`(guild = guild_sel, model = m)]
  fwrite(cf, file.path(out_dir, sprintf("%s_%s_coef.csv", guild_sel, m)))
  res[[m]] <- data.table(guild = guild_sel, model = m, logLik = as.numeric(logLik(fit)), AIC = AIC(fit),
                         df = attr(logLik(fit), "df"), n = nobs(fit), seconds = round(el),
                         converged = fit$fit$convergence == 0, pdHess = fit$sdr$pdHess)
  print(res[[m]])
}
fwrite(rbindlist(res), file.path(out_dir, sprintf("%s_fitstats.csv", guild_sel)))
