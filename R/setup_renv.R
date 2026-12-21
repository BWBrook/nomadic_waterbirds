# One-off: initialise renv for the modelling stage (Design 031) and record the lockfile.
renv::init(bare = TRUE, restart = FALSE)
renv::install(c("glmmTMB", "DHARMa", "arrow", "data.table"), prompt = FALSE)
renv::snapshot(packages = c("glmmTMB", "DHARMa", "arrow", "data.table", "TMB", "Matrix"), prompt = FALSE)
