# Analysis Design 031: Hydrological Memory In Australia's Waterbirds

Date: 2026-12-22. Replaces Design 030 after two independent reviews:
Codex/Astra 6.3 (`docs/reviews/design_030_codex_astra.md`) and Gemini Neon
(`docs/reviews/design_030_gemini_neon.md`). Both reviewers called for a
major redesign before fitting and agreed on most points. §9 records how
each issue was handled. Barry gave full licence to change the original design
(2026-12-21).

## 1. Question

> **When the same wetland holds the same amount of water, does its recent
> hydrological history predict which waterbirds use it? Does scarcity of
> water elsewhere change that relationship?**

This sharpens the original "reaction norm" idea into a contrast that can be
tested. Current water area at a wetland is the baseline every earlier study
uses. The new claim is that hydrological memory adds explanatory and
predictive value beyond it, and that the length of that memory differs by
guild. The comparisons are made **within wetlands, at matched current
water**. This removes the static site differences (size, permanence,
salinity, location) that dominate between-wetland comparisons.

## 2. Hypotheses (frozen before fitting)

- **H1, refill versus persistence (centrepiece).** At matched current
  wetness, a wetland recently refilled after at least 6 consecutive dry
  months holds different numbers than one that has been inundated
  continuously. The prediction is more for dabbling ducks and large waders,
  and fewer or no difference for piscivores. *Refill* means the October wet
  spell began within the previous 6 months, following a dry run of at least
  6 months. *Sustained* means the wetland was wet in at least 10 of the
  previous 12 months.
- **H2, filling versus drying limb.** At matched current wetness, a
  wetland on the filling limb (wetness rising over the past 3 months) differs
  from one on the drying limb. Drying-limb concentration should be strongest
  for piscivores and waders feeding on concentrated prey.
- **H3, memory length by guild.** Guilds differ in which antecedent window
  adds predictive value: 1–3, 4–6, 7–12 or 13–24 months. The lag resolution
  reported is only what the identifiability simulations (§6.1) show to be
  recoverable.
- **H4, context.** The response to current local wetness is steeper when
  regional water is scarce. Regional water comes from an independent
  surface-water index (§4.3) at 100, 250 and 750 km, not from the surveyed
  network.
- **Breeding (secondary).** Within the known floodplain breeding complexes
  only, the probability of any October breeding evidence rises with
  antecedent persistence more than with current extent. This holds only if
  the replication gate in §5.3 is met; otherwise the breeding work is
  reported descriptively. No claims are made that compare breeding sites
  with refuges across the whole landscape. Those sites were selected on the
  outcome, as Codex pointed out.

Deferred: trait analysis (old H5) and discrete wetland-role maps. Roles are
reported as continuous indices (§7).

## 3. Survey frame (rebuilt before fitting)

1. **Visit register.** One row per program × band × year × wetland ×
   replicate, built from the public aerial release. Each row is classified
   as surveyed with birds, surveyed with zero count, or incomplete coverage,
   using `Survey_Wetland_Area` against `Wetland_Area`. The public export has
   no flight date and no count method, so these gaps are recorded as
   limitations. The sampled fraction is used as an offset or weight where
   coverage is partial.
2. **EAWS is the primary longitudinal sample.** It has 10 bands. The MDB
   program (2007–2018, targeted sites, October–November) is analysed
   separately as a supplement. The 2008 national survey is excluded.
3. **One-to-one physical units.** Aerial IDs that share a polygon are merged.
   Each count goes to exactly one unit per analysis. Lake units and
   floodplain complexes do not overlap.
4. **Exclusions.** River reaches, locks, canals and drains are excluded, as
   are rows with an aerial area of 0. Coordinate-error matches are dropped,
   including any wetland whose satellite-versus-aerial wetness correlation is
   negative.
5. **Wetland class covariate.** Each unit is classed as natural freshwater,
   saline, estuarine or coastal, reservoir or dam, or treatment pond. Dams
   and sewage ponds stay in, because they are genuine artificial refuges.
   They are analysed with a class term and a sensitivity analysis that drops
   them.

## 4. Hydrology (version 2)

1. **One source for all units.** The lean Water Observations extractor (Memo
   028) runs over every lake unit as well as the complexes. The Waterbodies
   route (Memo 027) becomes a cross-check. This gives pixel-level quality
   control and clear-observation coverage for every unit-month, which the
   pre-filtered Waterbodies series lacks.
2. **No leakage past the flight.** The flight date is not public, so history
   ends with **September**. "Current" wetness is the August–September
   maximum. The aerial observers' October percent full serves as an
   independent current-water measurement.
3. **Windows rather than monthly lags.** Antecedent wetness is summarised as
   coverage-weighted means over 1–3, 4–6, 7–12 and 13–24 months before
   October. Calendar time is preserved: missing months are never dropped.
   Each window records its observed fraction, and a window with less than 50%
   coverage is treated as missing. Dry-run lengths that start before the
   first observed month are treated as censored.
4. **Scale.** Wetness is expressed relative to each unit's own 1987–2025
   99th-percentile wet area, so that tight lake masks and large floodplain
   hulls are comparable. Absolute log wet area is kept separately.
5. **Independent regional water.** Monthly surface water is computed wall to
   wall across eastern Australia from Water Observations COG overviews at
   about 1 km. Each unit then gets regional wet area and fraction within 100,
   250 and 750 km, excluding its own footprint.
6. **Vegetated inundation.** For floodplain complexes, a Wetlands Insight
   Tool-style mixed-water indicator (Water Observations plus Tasselled Cap
   wetness) is required before any breeding or persistence claim is made
   there.
7. **Missingness audit.** Coverage is reported by unit, year, sensor era
   (including the Landsat 7 SLC-off era) and wetness state, before any model
   is fitted.

## 5. Models

### 5.1 Abundance (primary)

- One model per guild, fitted with `glmmTMB`: negative binomial with
  species-specific dispersion (`dispformula = ~ species`).
- Fixed effects:
  - species-specific within-wetland current wetness (relative, as a
    deviation from the unit mean), plus the unit mean;
  - log support area as a covariate, not an offset;
  - the H1 and H2 contrasts and the H3 windows as species-specific slopes
    shrunk toward the guild;
  - the H4 interaction;
  - wetland class.
- Random effects: species × unit, species × year, and a visit effect shared
  across species.
- Trend: species-specific linear trends that differ by region (regulated
  Murray–Darling Basin, Lake Eyre Basin and Paroo, coastal), plus year random
  effects. A flexible year smooth is not used.
- Benchmarks fitted on the same rows:
  - static model (unit, species, trend only);
  - current-water-only model;
  - current water plus history (H1–H3);
  - the H4 interaction added to the history model.
- A secondary hurdle model separates zeros from dry basins: positive counts
  are modelled conditional on water present.
- A separate allocation model (unit share of the species-year total among
  contemporaneously surveyed units) checks that the results are not driven by
  population-wide fluctuations.
- Diagnostics: DHARMa residuals, AR(1) within units, Moran's I across units,
  concurvity and VIF gates on the hydrology terms.

### 5.2 Engine and compute

`glmmTMB` is used for cross-validation. `brms` on Nectar is used for final
posteriors only where role uncertainty needs them. The largest guild is
benchmarked through one full validation fold before the full run.

### 5.3 Breeding

The primary endpoint is any breeding evidence (binary), within known
complexes. Nest numbers and broods are analysed separately, never summed. The
replication gate before any fitted breeding model is at least 40 positive
unit-years, spread across at least 8 complexes and at least 4 independent
flood events, with positive cases in held-out folds. Otherwise the breeding
results are case histories.

## 6. Checks before inference

1. **Identifiability simulation.** Simulate counts on the real hydrological
   histories, using known effects that are instantaneous, 1–3 months, 7–12
   months or absent. Report only the H1–H3 contrasts that the fitting
   pipeline recovers.
2. **Measurement-error simulation.** Generate instantaneous responses, then
   impose realistic satellite gaps, vegetation-dependent wetness error and
   wetness-dependent aerial detection. This checks that apparent memory is
   not manufactured, which was Codex's sharpest point.
3. **Contrast support table.** Count units observed in both refill and
   sustained states at overlapping current wetness, and on both filling and
   drying limbs, by guild. Any contrast without support is dropped.

## 7. Validation and outputs

- **Folds:**
  - forward-chaining in time (fit through year t, predict t+1 to t+3);
  - leave-one-band-out;
  - hydrological episodes defined from the regional index rather than from
    bird data;
  - leave-catchment-out.
  Related units are always kept in the same fold. Held-out units are
  predicted without their fitted random effects.
- **Scores:**
  - held-out negative-binomial log score;
  - within-unit anomaly skill (rank correlation of years within a unit);
  - calibration and interval coverage;
  - deviance gain of each benchmark over the one before it.
- **Pre-registered success:** history improves held-out log score over
  current water alone in at least 2 of 4 fold types, and the H1 sign agrees
  in at least 80% of folds.
- **Citizen-science transfer, in three parts:**
  - *Contemporaneous agreement*, 2010–2019. A descriptive check.
  - *Forward transfer*, 2020–2025. A true out-of-era test: aerial models are
    frozen at 2019.
  - *Seasonal transfer*. Calibrated on September–November, scored on other
    months.

  Each part is scored as the incremental log-score or Brier skill of adding
  the aerial prediction to a baseline of site, protocol, season and effort,
  computed within sites. Only 2-ha and 500 m Birdata surveys enter the
  primary test; 5 km searches and EOD are secondary. Survey completeness is
  checked where the public extract allows. Conclusions about transfer are
  limited to the south, where the citizen-science data are.
- **Wetland roles.** Roles are reported as continuous guild-level indices
  over observed historical regimes:
  - dry-state capacity, with a concentration ratio (share in dry regimes
    divided by share in wet regimes);
  - flood-pulse lift (refill against sustained);
  - for the complexes only, breeding contribution.

  Uncertainty is propagated jointly over parameters, random effects and
  regime-year sampling. Discrete classes appear only with stated thresholds
  and a sensitivity analysis.

## 8. Positioning (references to verify before citing)

These are close precedents, named by the reviewers. Each must be read and
verified before it is cited:

- Roshier et al. (2002, *Biol Conserv*);
- Kingsford et al. (2017, *Glob Change Biol*);
- Bino et al. (2015, *PLOS ONE*; 2020, *Biol Conserv*; 2021, *Front Environ
  Sci*);
- Brandis et al. (2024, *Mar Freshw Res*);
- Mokany et al. (2024, *Ecol Indic*);
- Wen et al. (2016);
- Caley et al. (2022);
- Donnelly et al. (2019, 2020).

Fleming et al. (2026), cited by Codex, is also to be verified. The claimed gap
is replicated within-wetland contrasts of hydrological history at matched
current water, hierarchical estimates of guild memory length, and
demonstrated incremental predictive value across independent episodes and an
independent observation method.

## 9. Review dispositions

| Issue (reviewer IDs) | Disposition |
| --- | --- |
| Frame duplicates, overlaps and contamination (G R02, C 03–04) | Adopted (§3). Confirmed on inspection: 29 dams, ponds, drains or mine sites and 32 zero-area rows. |
| Missing months break the 25-month lag (G R03, C 06) | Adopted (§4.1–4.3). |
| Open-water measurement error can manufacture memory (G R04, C 07) | Adopted: measurement-error simulation (§6.2) and vegetated indicator for complexes (§4.6). |
| Aerial observation process (G R05, C 10, C 03) | Partly adopted. Sampled fraction is used. Count method and flight date are not in the public release, which is recorded as a limitation. Results are described as aerial count indices. |
| Lag identifiability and concurvity (G R06, C 11) | Adopted: windows plus simulation (§4.3, §6.1). The distributed-lag model becomes secondary. |
| Single dispersion; missing crossed effects; feasibility (G R07, C 12, C 13) | Adopted (§5.1–5.2). |
| Transfer-test leakage and footprint mismatch (G R08, C 16, C 17) | Adopted (§7). |
| Roles counterfactual and denominator (G R09, C 18) | Adopted: continuous indices over observed regimes (§7). |
| Regional water drawn from the survey network (G R10, C 08) | Adopted: independent wall-to-wall index (§4.5). |
| October phase differs north and south; within-year coupling (G R11, C 01) | Adopted: hydroclimatic zone interaction tested, and allocation model (§5.1). |
| Year smooth absorbs climate (G R12, C 09) | Adopted: regional linear trends plus year random effects (§5.1). |
| Breeding units, sparsity and selection on the outcome (G R13, C 05, C 14) | Adopted (§2, §5.3). |
| Validation folds and metrics (G R14, C 15) | Adopted (§7). |
| Novelty and literature (G R15, C 19) | Adopted (§8); references to be verified. |
| Salinity, regulation and taxonomy covariates (G R16) | Partly adopted: wetland class and frozen taxonomy concordance (`taxonomy_concordance_031.csv`). Regulation status enters as region. |
| Traits (G R17, C 20) | Deferred. |
| Gemini reframe: "functional-niche erosion" in regulated versus unregulated basins | Not adopted as the headline. It is retained as a secondary contrast through region-specific trends and role indices. The within-wetland memory question is more testable and less exposed to confounding by regulation history. |
