# Aerial benchmark on the seen/not-seen scale, and power of the citizen-science
# design (stage 043). Uses aerial birds only; no citizen-science detections.
# Usage: Rscript R/cs_benchmark_043.R <cores>
suppressPackageStartupMessages({ library(glmmTMB); library(data.table); library(arrow); library(splines); library(parallel) })
cores <- as.integer(commandArgs(trailingOnly = TRUE)[1]); ctl <- glmmTMBControl(parallel = 1)
a <- as.data.table(read_parquet("artifacts/aerial_032/analysis.parquet"))[!is.na(percent_full)]
a[, pf := percent_full / 100]; a[, y := as.integer(count > 0)]
prev <- unique(a[, .(uid, year = year + 1L, p0 = pf)]); sat <- fread("artifacts/cs_043/aerial_sat.csv")
# The refill effect may differ between lakes; SLOPE_SD is the spread assumed in the power runs.
SLOPE_SD <- 0.7
f <- y ~ species + species:ns(cur, 3) + refill + (0 + refill | uid) + (1 | species:uid) + (1 | species:fyear) + (1 | visit)
one <- function(k) {
  d <- a[guild == k$g]
  d <- if (k$h == "aerial") merge(d, prev, by = c("uid", "year"))[pf >= .1 & (p0 <= .05 | p0 >= .5)][, `:=`(refill = as.integer(p0 <= .05), cur = pf)]
       else merge(d[, !c("now")], sat, by = c("uid", "year"))[, `:=`(refill = as.integer(state == "refilled"), cur = now)]
  d <- d[species %in% d[, sum(y), by = species][V1 >= 20, species]]
  d[, `:=`(species = factor(species), uid = factor(uid), fyear = factor(year), visit = factor(paste(uid, year)))]
  m <- glmmTMB(f, data = d, family = binomial, control = ctl); b <- summary(m)$coefficients$cond["refill", ]
  list(row = data.table(guild = k$g, history = k$h, lake_years = uniqueN(d$visit), refill_years = uniqueN(d[refill == 1, visit]), est = b[1], se = b[2],
       OR = round(exp(b[1]), 2), lo = round(exp(b[1] - 1.96 * b[2]), 2), hi = round(exp(b[1] + 1.96 * b[2]), 2), ok = m$fit$convergence == 0 && isTRUE(m$sdr$pdHess)),
       sd = sapply(VarCorr(m)$cond, function(v) sqrt(v[1, 1])), base = d[refill == 0, mean(y), by = species])
}
K <- c(lapply(c("Pi", "Du"), function(g) list(g = g, h = "satellite")), lapply(c("Pi", "Du"), function(g) list(g = g, h = "aerial")))
r <- mclapply(K, one, mc.cores = cores); b <- rbindlist(lapply(r, `[[`, "row")); print(b); fwrite(b, "artifacts/cs_043/benchmark.csv")
sd <- r[[1]]$sd; base <- r[[1]]$base; print(round(sd, 2)); target <- b$est[1]
D <- fread("artifacts/cs_043/design.csv")[lake_dist_m <= 200]
sim <- function(src, or, i) {
  set.seed(4300 + i); z <- CJ(e = seq_len(nrow(D[source == src])), species = base$species); q <- D[source == src]
  z <- cbind(z, q[z$e, .(uid, m, cur = now, refill = as.integer(state == "refilled"))])
  z[, `:=`(visit = factor(paste(uid, m)), su = factor(paste(species, uid)), sy = factor(paste(species, substr(m, 1, 4))))]
  z[, ul := factor(uid)]; eta <- rnorm(nlevels(z$ul), 0, SLOPE_SD)[as.integer(z$ul)] * z$refill + qlogis(base$V1[match(z$species, base$species)]) + or * z$refill + rnorm(nlevels(z$su), 0, sd[["species:uid"]])[as.integer(z$su)] +
    rnorm(nlevels(z$sy), 0, sd[["species:fyear"]])[as.integer(z$sy)] + rnorm(nlevels(z$visit), 0, sd[["visit"]])[as.integer(z$visit)]
  z[, y := rbinom(.N, 1, plogis(eta))]
  t0 <- Sys.time(); m <- glmmTMB(y ~ species + species:ns(cur, 3) + refill + (0 + refill | ul) + (1 | su) + (1 | sy) + (1 | visit), data = z, family = binomial, control = ctl)
  s <- summary(m)$coefficients$cond["refill", ]; data.table(src, true = or, est = s[1], se = s[2], sig = s[1] + 1.96 * s[2] < 0, secs = as.numeric(Sys.time() - t0, units = "secs"))
}
J <- c(lapply(1:24, function(i) list("birdata", target, i)), lapply(1:8, function(i) list("ebird", target, i)))
p <- mclapply(J, function(j) do.call(sim, j), mc.cores = cores, mc.preschedule = FALSE)
bad <- vapply(p, inherits, logical(1), what = "try-error"); if (any(bad)) print(p[bad][[1]])
p <- rbindlist(p[!bad]); fwrite(p, "artifacts/cs_043/power.csv")
print(p[, .(reps = .N, true_OR = round(exp(true[1]), 2), mean_OR = round(exp(mean(est)), 2), mean_se = round(mean(se), 2), power = mean(sig), secs = round(mean(secs))), by = src])
