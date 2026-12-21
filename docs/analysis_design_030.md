# Analysis Design 030: Aerial-Survey Reaction Norms, Citizen-Science Transfer Test

Date: 2026-12-22. Status: superseded by `analysis_design_031.md` after independent review. Supersedes the
model-family and validation parts of `analysis_plan.md`.

## 1. Why the design changes

The original plan put citizen-science checklists at the centre and used the
aerial surveys only for validation. The data now in hand reverse that order.

- The **aerial surveys** (Kingsford, Porter & Brandis, 1983–2019) count every
  waterbird species on every wetland in fixed survey bands each October. They
  record explicit zero counts, nests and broods. Within the 355-wetland frame
  (Memo 027) there are **5,507 wetland-years from 1987 to 2019 across 11
  bands**. Of these, 1,628 are surveyed-but-empty years. **32 species** have at
  least 300 wetland-year detections. The surveys cover the arid and inland
  wetlands where citizen science is thin, and they include the floodplain
  breeding complexes (Memo 028).
- The **citizen-science data** are rich but narrow. About 40,000 surveys fall
  on frame wetlands (Stage 029), but they are concentrated on southern and
  coastal sites. They contribute almost nothing at Macquarie, Narran, Gwydir
  or Booligal. EOD includes incomplete checklists, and over half of Birdata
  records have no count.
- **Hydrology** now spans 1987–2025 at monthly resolution for every frame
  wetland and floodplain complex.

The aerial surveys therefore carry the primary inference. The citizen-science
data provide a stronger test than "validation": whether reaction norms
estimated from October aerial counts transfer to a different observation
process, other seasons, finer spatial units and years after 2019 that the
aerial data do not cover.

## 2. Question and hypotheses

**Question.** How do waterbird species and guilds redistribute among wetlands
in response to each wetland's hydrological history and to regional water
scarcity? Which wetlands act as drought refuges, flood-pulse foraging sites
and breeding sites?

The brief's hypotheses are kept and made testable:

- **H1 (lag structure).** Guilds differ in how far back their response to
  wetness reaches. Ducks and other dabblers respond to wetness in the last
  1–3 months. Piscivores and colonial breeders respond to persistence over
  6–24 months. Test with a distributed-lag term over 0–24 months before the
  survey, and compare the estimated lag profiles across guilds.
- **H2 (novelty).** Given the same current wet area, a wetland that has
  re-wetted after at least 6 dry months holds more nomadic dabblers than a
  persistently wet one. Test with a novelty term (time since last dry spell)
  added to current wetness.
- **H3 (context).** The local wetness response is steeper when regional water
  is scarce. This is the refuge signal. Test with a local × regional-wetness
  interaction, using peer wetlands within 250 km.
- **H4 (refuges are not breeding engines).** Wetlands with high relative use
  in dry years are different from wetlands with high nest and brood
  probability in wet years. Test by comparing posterior wetland role scores
  from the abundance model and the breeding model (§5).
- **H5 (traits).** Species-level deviations from guild curves are partly
  predictable from traits (breeding strategy, diet, nomadism index). This is
  a second-stage analysis on the posterior species curves, reported as
  exploratory.

## 3. Data structure

- **Unit:** wetland × year (October survey). Lake units are DEA Waterbodies
  polygons. Floodplain complexes are treated as single units, with their
  aerial subunits summed.
- **Response:** count by species, with a zero when a surveyed wetland-year has
  no record of that species. Breeding is a separate response: nests plus
  broods, for colonial breeders (ibis, spoonbills, cormorants, pelican,
  egrets, terns).
- **Hydrology** comes from the monthly series before each survey, using only
  quality-passing months: current wet area (September–October maximum), the
  distributed lag of monthly proportion wet over 0–24 months, persistence (wet
  months in the past 12), novelty (length of the dry run before the most
  recent wetting), drying velocity, and regional proportion wet within
  250 km.
- **Covariates and offsets:** log wetland area as an offset or covariate;
  survey program (EAWS or MDB); band. Static wetland type (open lake, swamp,
  vegetated floodplain) enters because aerial detectability differs by
  vegetation.

## 4. Models

- **Engine:** R `mgcv::bam`, using hierarchical GAMs (Pedersen et al. 2019,
  model "GS"). Each guild gets a global smooth, and each species within it a
  factor-smooth deviation. Fitting is fast enough to repeat inside the
  blocked validation. `brms` is a later option if full posteriors are needed
  for role uncertainty. For now, role uncertainty comes from
  parametric-bootstrap simulation from the `mgcv` posterior.
- **Abundance:** negative binomial (or Tweedie if the dispersion warrants it).
  Random effects for wetland, year and band × year. Hurdle versions are
  compared if zeros are under-predicted.
- **Distributed lag:** a `mgcv` linear functional term. Lag and value matrices
  enter a tensor smooth `te(lag, wetness, by = lag_weights)`, in the style of
  a distributed lag non-linear model (DLNM).
- **Breeding:** hurdle model, with breeding occurrence (binomial) and nest
  count given breeding (negative binomial). Fitted on colonial breeders,
  where the main term is persistence.
- **Temporal trend:** a smooth of year per guild. This absorbs the documented
  long-term declines (Kingsford et al. 2017), so that reaction norms are not
  confounded with trend.

## 5. Wetland roles

Derived from the fitted models. For each wetland the model is simulated under
three standardised regional states (dry, median, wet), each with its own
observed hydrology. The roles are:

- **Drought refuge:** high predicted share of regional abundance under dry
  regional states.
- **Flood-pulse site:** predicted use rises steeply with the novelty term and
  drops as the wetland dries.
- **Breeding site:** high predicted probability of breeding under wet states.
- **Low response or uncertain:** none of the above.

Each role score is reported with a 90% interval from 1,000 simulations. Maps
show the probability of each role, not only the most likely class.

## 6. Validation (blocked)

1. **Spatial:** leave one survey band out (11 folds).
2. **Hydrological regime:** hold out the Millennium Drought (2001–2009), the
   2010–2012 floods and the 2016 flood in separate folds.
3. **Transfer (the citizen-science test):** predict Birdata protocol-survey
   detection and non-detection at frame lake units, by month, for 2010–2025,
   from the aerial-fitted models. Predicted relative abundance is converted to
   detection probability through a one-parameter calibration per species. This
   is the only parameter fitted on citizen-science data, and it uses 2010–2015
   only. Scored on 2016–2025 and on months other than September–November.
   EOD reporting rates (list-length-adjusted) are a second, weaker test.

Metrics: rank correlation of predicted versus observed counts by
wetland-year; AUC and calibration for the transfer test; a pre-specified
"guild curve recovered" criterion, namely that the sign and shape of the H1–H3
terms are stable across folds. Random folds are reported only as a
diagnostic.

## 7. Robustness

- **Synthetic sampling bias (brief requirement).** Applied to the transfer
  test. Simulate citizen-science sampling concentrated near towns, roads and
  popular wetlands, and check whether the transfer score would show false
  support.
- **Hydrology error:** refit using the aerial observers' October percent full
  in place of satellite current wetness. Report where conclusions change.
- **Vegetated wetlands:** refit without the floodplain complexes whose open
  water under-represents inundation (Macquarie, Gwydir, Central Murray
  Forests).

## 8. What would change this design

- If transfer to citizen science fails for most guilds, the paper reports that
  October aerial reaction norms are season- or method-specific. That is a
  result in itself. In that case a separate citizen-science model with effort
  terms becomes a second analysis.
- If the aerial floodplain units are too few to fit breeding persistence
  (fewer than about 15 breeding wetland-years per guild), breeding becomes a
  descriptive analysis.

## 9. Novelty check (to verify with literature)

Kingsford et al. (2017, *Global Change Biology*) model the same aerial data
against river flow and rainfall with one-year lags, at band and basin scale.
The present design differs in four ways:

- wetland-level satellite hydrology with explicit history (persistence,
  novelty, drying, and regional scarcity as an interaction);
- guild-level hierarchical reaction norms with distributed lags;
- wetland roles with uncertainty;
- a cross-method transfer test.

The literature check must confirm that no published study has already fitted
wetland-level reaction norms to Landsat-derived history in these data.
