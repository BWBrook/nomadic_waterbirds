# Does regional water scarcity change the response to local water (H4) or to
# refill? (stage 042). Same wet lake-years and aerial history as
# R/aerial_history_040.R. Regional water is the wall-to-wall September wet
# fraction within a radius, log scaled, as each lake's departure from its own
# mean, in SD units. Effects are per +1 SD (more water in the region).
# Usage: Rscript R/regional_context_042.R <guild> <100|250|750>
arg0 <- commandArgs(trailingOnly = TRUE); km <- arg0[2]
src <- readLines("R/aerial_history_040.R"); commandArgs <- function(trailingOnly = TRUE) c(arg0[1], "aerial")
eval(parse(text = src[1:(grep("^fit <- glmmTMB", src) - 1)]))
d[, rw := log(get(paste0("regional_wet_frac_", km)) + 1e-4)]
d <- droplevels(d[!is.na(rw)])  # regional windows start in 1989
m <- unique(d[, .(uid, year, rw)])[, .(rm = mean(rw)), by = uid]; d <- merge(d, m, by = "uid"); d[, reg := rw - rm]
d[, reg := reg / sd(unique(d[, .(uid, year, reg)])$reg)][, pfc := pf - 0.75]
f <- sub("+ refill ", "+ refill + reg + pfc:reg + refill:reg ", f, fixed = TRUE)
fit <- glmmTMB(as.formula(f), data = d, family = nbinom2, dispformula = ~ species, control = glmmTMBControl(parallel = 1))
b <- summary(fit)$coefficients$cond; k <- intersect(c("reg", "reg:pfc", "pfc:reg", "refill:reg"), rownames(b)); stopifnot(length(k) == 3)
out <- data.table(guild = g, km = as.integer(km), term = sub("reg:pfc", "pfc:reg", k), est = round(b[k, 1], 3), se = round(b[k, 2], 3),
                  z = round(b[k, 3], 2), p = signif(b[k, 4], 2), ok = fit$fit$convergence == 0 && isTRUE(fit$sdr$pdHess))
dir.create("artifacts/regional_042", showWarnings = FALSE); fwrite(out, sprintf("artifacts/regional_042/%s_%s.csv", g, km))
