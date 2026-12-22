# Citizen-science replication test, exactly as pre-specified in docs/prespec_cs_043.md.
# Usage: Rscript R/cs_test_044.R <birdata|ebird> <primary|droptop|ducks|overlap|wide>
suppressPackageStartupMessages({ library(glmmTMB); library(data.table); library(arrow); library(splines) })
cs_formula <- function(src, slope = TRUE, refill = TRUE) as.formula(paste(
  "y ~ species + species:ns(cur, 3) + sin(2 * pi * mon / 12) + cos(2 * pi * mon / 12)",
  if (src == "birdata") "+ protocol" else "+ log1p(land_species)", if (refill) "+ refill", if (refill && slope) "+ (0 + refill | uid)",
  "+ (1 | species:uid) + (1 | species:fyear) + (1 | visit)", if (src == "ebird") "+ (1 | observer_id)"))
cs_data <- function(src, guild = "Pi", dist = 200, design = "artifacts/cs_043/design.csv") {
  e <- fread(design)[source == src & lake_dist_m <= dist]
  tax <- fread("docs/taxonomy_concordance_031.csv")[aerial_guild == guild]
  map <- tax[, .(gbif = strsplit(gbif_species, ";")[[1]]), by = .(species = aerial_common_name)]
  det <- as.data.table(read_parquet("artifacts/bird_events_029/detections.parquet", col_select = c("event_id", "species")))
  det <- unique(merge(det[event_id %in% e$event_id], map, by.x = "species", by.y = "gbif")[, .(event_id, species = species.y)])
  d <- CJ(event_id = e$event_id, species = tax$aerial_common_name)[, y := 0L][det, on = .(event_id, species), y := 1L]
  d <- merge(d, e, by = "event_id"); d <- d[species %in% d[, sum(y), by = species][V1 >= 20, species]]
  prep(d)
}
prep <- function(d) {
  d[, `:=`(refill = as.integer(state == "refilled"), cur = now, mon = as.integer(substr(m, 6, 7)), fyear = factor(substr(m, 1, 4)),
           visit = factor(paste(uid, m)), species = factor(species), uid = factor(uid), protocol = factor(protocol), observer_id = factor(observer_id))]
  droplevels(d)
}
good <- function(m) !is.null(m) && m$fit$convergence == 0 && isTRUE(m$sdr$pdHess)
cs_fit <- function(d, src) {
  go <- function(s) tryCatch(glmmTMB(cs_formula(src, s), data = d, family = binomial, control = glmmTMBControl(parallel = 1)), error = function(e) NULL)
  m <- go(TRUE); slope <- TRUE
  if (!good(m)) { m <- go(FALSE); slope <- FALSE }  # the fallback stated in the plan
  list(m = m, slope = slope)
}
if (sys.nframe() == 0L) {
  a <- commandArgs(trailingOnly = TRUE); src <- a[1]; v <- a[2]
  d <- cs_data(src, if (v == "ducks") "Du" else "Pi", if (v == "wide") 500 else 200)
  if (v == "droptop") { top <- unique(d[refill == 1, .(event_id, uid)])[, .N, by = uid][order(-N)][1, uid]; d <- droplevels(d[uid != top]) }
  if (v == "overlap") { r <- if (src == "birdata") c(.37, .99) else c(.47, .92); d <- droplevels(d[now >= r[1] & now <= r[2]]) }
  t0 <- Sys.time(); r <- cs_fit(d, src); b <- summary(r$m)$coefficients$cond["refill", ]
  if (v == "primary") saveRDS(r$m, sprintf("artifacts/cs_043/%s_fit.rds", src))
  s <- unique(d[, .(event_id, uid, refill)])
  o <- data.table(source = src, variant = v, species = uniqueN(d$species), surveys_refilled = s[refill == 1, .N], surveys_sustained = s[refill == 0, .N],
    lakes_refilled = s[refill == 1, uniqueN(uid)], lakes_sustained = s[refill == 0, uniqueN(uid)], est = b[1], se = b[2],
    OR = round(exp(b[1]), 2), lo = round(exp(b[1] - 1.96 * b[2]), 2), hi = round(exp(b[1] + 1.96 * b[2]), 2), p = signif(b[4], 2),
    lake_slope = r$slope, ok = good(r$m), raw_refilled = round(d[refill == 1, mean(y)], 3), raw_sustained = round(d[refill == 0, mean(y)], 3),
    secs = round(as.numeric(Sys.time() - t0, units = "secs")))
  fwrite(o, sprintf("artifacts/cs_043/test_%s_%s.csv", src, v))
}
