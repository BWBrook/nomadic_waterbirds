# Within-lake refill effect for each piscivore, and a direct test of whether the
# effect differs between guilds (stage 052). Aerial observers' history throughout.
# Usage: Rscript R/species_within_052.R <species|guilds>
what <- commandArgs(trailingOnly = TRUE)[1]
code <- readLines("R/aerial_history_040.R"); prep <- code[1:(grep("^fit <- glmmTMB", code) - 1)]
load_guild <- function(g) { e <- new.env(parent = globalenv()); e$commandArgs <- function(trailingOnly = TRUE) c(g, "aerial"); eval(parse(text = prep), e)
  x <- e$d; x[, G := g]; ly <- unique(x[, .(uid, visit, refill, pf)]); list(d = merge(x, ly[, .(refill_b = mean(refill), cur_b = mean(pf)), by = uid], by = "uid"), f = e$f) }
suppressPackageStartupMessages({ library(glmmTMB); library(data.table); library(splines) })
ctl <- glmmTMBControl(parallel = 2); dir.create("artifacts/obs_047", showWarnings = FALSE)
if (what == "species") {
  p <- load_guild("Pi"); d <- droplevels(p$d[species != "Great crested grebe"])  # never counted on a refilled lake: not estimable
  f <- sub("+ refill ", "+ species:refill + species:refill_b + species:cur_b + (0 + refill | uid) ", p$f, fixed = TRUE); stopifnot(f != p$f)
  m <- glmmTMB(as.formula(f), data = d, family = nbinom2, dispformula = ~ species, control = ctl)
  b <- summary(m)$coefficients$cond; b <- b[grepl(":refill$", rownames(b)), ]
  o <- data.table(term = sub("^species(.*):refill$", "\\1", rownames(b)), est = b[, 1], se = b[, 2])
} else {
  p <- lapply(c("Pi", "Du", "He", "La", "Sh"), load_guild); d <- rbindlist(lapply(p, `[[`, "d"), use.names = TRUE)
  for (k in c("species", "uid", "trend_region", "wetland_class", "fyear", "visit")) set(d, j = k, value = factor(as.character(d[[k]])))
  d[, `:=`(G = factor(G, levels = c("Pi", "Du", "He", "La", "Sh")), gu = factor(paste(G, uid)), gv = factor(paste(G, visit)))]
  f <- p[[1]]$f; f <- sub("(1 | visit)", "(1 | visit) + (1 | gv)", f, fixed = TRUE)
  f <- sub("+ refill ", "+ refill + refill:G + G:refill_b + species:cur_b + (0 + refill | gu) ", f, fixed = TRUE)
  m <- glmmTMB(as.formula(f), data = d, family = nbinom2, dispformula = ~ species, control = ctl)
  b <- summary(m)$coefficients$cond; V <- vcov(m)$cond; k <- grep("^refill:G", rownames(b), value = TRUE); stopifnot(length(k) == 4)
  w <- as.numeric(t(b[k, 1]) %*% solve(V[k, k]) %*% b[k, 1])
  o <- rbind(data.table(term = c("piscivore", sub("refill:G", "", k)), est = b[c("refill", k), 1], se = b[c("refill", k), 2]),
             data.table(term = "wald_p_all_equal", est = pchisq(w, 4, lower.tail = FALSE), se = NA))
}
o[, ok := m$fit$convergence == 0 && isTRUE(m$sdr$pdHess)]; fwrite(o, sprintf("artifacts/obs_047/%s_within.csv", what))
print(o[, .(term, ratio = round(exp(est), 2), lo = round(exp(est - 1.96 * se), 2), hi = round(exp(est + 1.96 * se), 2), raw = signif(est, 3), ok)])
