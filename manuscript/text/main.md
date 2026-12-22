# Fish-eating waterbirds are scarcer on Australian lakes in the first year after refilling

> **Under major revision. Do not cite.** Two independent reviews (`docs/reviews/draft_054_*.md`) found that the headline
> estimate is overstated: the survey only began recording dry lakes in 2008, water levels were not matched closely enough, and the
> model leans towards finding a drop. The size of the effect, and whether it is limited to fish-eating birds, are being re-estimated.

<div id="authors"></div>

## Abstract

Two lakes can hold the same water today and have very different pasts. One may have been dry a year ago, the other wet for years. Counts of waterbirds are usually related to how much water is present, so it is unclear whether that past matters. We used the Eastern Australian Waterbird Survey, flown each October, to compare lakes that had been dry one year earlier with lakes that had been at least half full, at similar current water and with each lake compared with itself. Across [215]{.C02} lakes from 1988 to 2019, counts of fish-eating birds were [78]{.C01}% lower on refilled lakes (ratio [0.22]{.C01}, 95% interval [0.11]{.C01}–[0.44]{.C01}). Herbivores and large waders leaned the same way with less certainty, and ducks, which we had expected to be more abundant, showed no clear change. Simulated errors in the recorded water level did not reproduce the fish-eater deficit. It was confined to the first year, although later years were thinly sampled. The result is not yet confirmed independently: a replication test with rules fixed in advance was inconclusive in Birdata and failed in eBird. Water history appears to matter for which birds use a lake, and counts made soon after refilling may understate the fish-eating birds a lake can support.

## 1. Introduction

From the air in October, a lake that filled last winter can look much like one that has held water for five years. Whether waterbirds treat the two alike is less obvious. Drying removes fish, resets plants and invertebrates, and leaves a refilled lake to be recolonised. A bird that eats fish may find little there, while one that eats seeds or invertebrates may find a great deal.

Much is known about how Australian waterbirds follow water. Their numbers track river flow and rainfall across whole basins [@kingsford2017ContinentalImpactsWater], and rain changes both population growth and the share of birds present on surveyed wetlands [@caley2022InferringPopulationTrends]. At Fortescue Marsh, total counts peaked five to eight months after large floods [@fleming2026FortyYearsSurveys]. Different wetlands matter most in wet and in dry years [@bino2015PrioritizingWetlandsWaterbirds]. Lakes held at stable levels by regulation support fewer birds than lakes that flood and dry, although fish-eating birds were an exception, with similar numbers on both [@kingsford2004ImposedHydrologicalStability].

These studies mostly compare different lakes, or relate birds to a mixture of present and past water. That leaves a narrower question open. When the same lake holds a similar amount of water, does it matter whether it was dry a year ago? We expected ducks and large waders to be more abundant on refilled lakes, because newly flooded ground is productive, and fish-eating birds to be scarcer or unchanged. We tested this with 32 years of aerial counts, checked whether errors in the water record could mislead us, and tried to replicate the result with ground surveys by volunteers.

## 2. Methods

### 2.1 Bird counts and lakes

The Eastern Australian Waterbird Survey counts waterbirds from the air each October along ten fixed bands [@kingsford2020AerialSurveysWaterbirds]. We used the public release of the counts. It records surveyed wetlands with no birds, and the observers' estimate of how full each wetland was. We kept wetlands surveyed in at least ten years that matched a mapped waterbody of similar size, and removed rivers, channels and mismatched locations. Wetlands sharing one waterbody were merged. Reservoirs and other artificial lakes stayed in, with lake type as a covariate.

We analysed 36 species recorded in at least 100 lake-years, in the survey's five feeding groups: fish-eaters (piscivores), ducks, herbivores, large waders and shorebirds. The fish-eaters were Australian pelican, darter, four cormorants, great crested grebe, silver gull, gull-billed tern and whiskered tern. A species not recorded on a surveyed lake was scored as zero.

### 2.2 Water now and a year ago

Water history came from the same observers, one October earlier. A lake was *refilled* if it had been at most 5% full a year before, and *long-wet* if it had been at least 50% full. Every lake in the comparison was at least 10% full at the time of the count. This gave [1,967]{.C02} lake-years, of which [157]{.C02} were refilled, on [215]{.C02} lakes. Of those lakes, [105]{.C02} were counted in both states.

### 2.3 Models

We fitted one negative binomial mixed model per feeding group, with a separate dispersion for each species. Current water entered as a three-parameter spline for each species. Other terms were species, lake area by species, lake type, and a linear trend for each species in each of three regions (Murray–Darling Basin, Lake Eyre Basin and coast). Random effects covered species by lake, species by year, and each lake visit.

Lakes that often dry may differ from lakes that seldom do, whatever their recent past. We therefore entered each lake's own average history and average water level as separate terms, and let the refill effect vary between lakes. The refill effect then compares a lake with itself. We report it as a ratio of counts, with 95% intervals.

### 2.4 Could errors in the water record create an effect?

If current water is recorded with error, last year's water can stand in for it and produce a false effect of history. We simulated counts that depended on current water and lake but not on history, added error to every reading of water level, reclassified every lake-year, and refitted the model. Repeat readings within a survey put a floor of 7 percentage points on the error, although most looked copied. Attributing all disagreement with satellite images to the observers gave a ceiling of 30 points. We ran 24 simulations at each of five settings, including one in which dry lakes could be misread as holding water. We also refitted the model to lakes that satellite images confirmed were holding water [satellite data: Digital Earth Australia Water Observations].

### 2.5 Other checks

Fish-eating birds leave surveyed wetlands after rain [@caley2022InferringPopulationTrends], so we added the amount of surface water within 100 and 750 km and, separately, an effect for every species in every survey band and year. We grouped lake-years by time since the lake was last recorded dry, with lakes wet in at least five consecutive earlier surveys as the reference, and stated the expected pattern before fitting. We also asked whether refill history improved predictions for survey bands, river regions and years left out of the fit. That test used a simpler model without the within-lake terms.

### 2.6 Replication with volunteer surveys

We used Birdata area searches from BirdLife Australia and eBird checklists, both from public GBIF downloads, within 200 m of the same lakes. The comparison, the prediction and the rules for success and failure were written down and published in the project repository before we examined how sightings related to lake history. No aerial water record exists for these dates, so history came from satellite images. To count as replicated, the odds of seeing a fish-eating species had to be lower on refilled lakes, with an interval below 1, and lower than satellite error alone would produce in 95% of simulations.

### 2.7 Order of analysis

Several choices followed earlier results, and readers should weigh them accordingly. Our first models compared refilled lakes with all other lakes, including dry ones, and suggested that ducks favoured refilled lakes. That effect vanished once all lakes in the comparison held water. We then found that satellite error could create part of the fish-eater deficit, and moved to the observers' own water record. The within-lake terms were added after a simulation showed that lasting differences between lakes could pass as an effect of refilling. The volunteer-survey test and the time-since-dry test were specified in advance. The Supplement gives the full sequence.

## 3. Results

### 3.1 Fish-eaters were scarcer on refilled lakes

At similar current water, counts of fish-eating birds on a refilled lake were about one-fifth of those on the same lake when it had stayed wet (ratio [0.22]{.C01}, [0.11]{.C01}–[0.44]{.C01}; Fig. [1](#fig-groups)). The estimate was below 1 for all nine species that could be estimated, and the interval excluded 1 for seven. Great crested grebe was too rarely counted.

Fish-eaters were not clearly alone. Herbivores were also fewer on refilled lakes ([0.54]{.C03}, [0.29]{.C03}–[0.99]{.C03}), and large waders leaned the same way ([0.40]{.C03}, [0.15]{.C03}–[1.08]{.C03}). Ducks, which we had expected to increase, showed no clear change ([0.64]{.C03}, [0.32]{.C03}–[1.27]{.C03}), nor did shorebirds ([1.51]{.C03}, [0.71]{.C03}–[3.23]{.C03}). The intervals overlap, so we do not claim that the deficit is specific to fish-eaters.

### 3.2 Recording error and dispersal did not explain the deficit

None of the [120]{.C07} simulations produced a deficit as large as the observed one (Fig. [2](#fig-checks)b). With random error in water level, the average simulated ratio stayed between [0.82]{.C07} and [0.85]{.C07}, much the same as with no error, so the method itself leans slightly towards a deficit. The one setting that produced a substantial false effect let dry lakes be misread as wet (average [0.50]{.C07}, lowest [0.27]{.C07}).

Restricting the data to lakes that satellite images confirmed held water left the deficit in place ([0.30]{.C05}, [0.15]{.C05}–[0.62]{.C05}). Its size changed with the restriction. Among confirmed lakes at least half full it was [0.47]{.C05} ([0.23]{.C05}–[0.93]{.C05}), and where satellite and observers also agreed about the previous year it was [0.13]{.C05} ([0.03]{.C05}–[0.49]{.C05}). Allowing for regional water, or comparing lakes only within the same survey band and year, did not change the estimate ([0.22]{.C06} in both cases).

### 3.3 The deficit was confined to the first year

Compared with lakes wet for at least five years, fish-eater counts were lower one year after a lake was dry ([0.41]{.C08}, [0.19]{.C08}–[0.87]{.C08}) and close to the reference after two years ([0.89]{.C08}, [0.41]{.C08}–[1.94]{.C08}; Fig. [2](#fig-checks)a). The intervals for later years are wide, because few lakes were followed for that long. Our stated test, a rising trend over the first five years, was met ([1.32]{.C08} per year, [1.04]{.C08}–[1.69]{.C08}), but it rests mainly on the first year. Ducks showed a similar trend with less certainty ([1.32]{.C08}, [0.96]{.C08}–[1.81]{.C08}).

### 3.4 Prediction and replication were weak

Knowing a lake's refill history slightly improved predictions of fish-eater counts for survey bands and river regions left out of the fit. It did not improve predictions for later years, where it made them slightly worse.

The volunteer surveys did not confirm the result. In Birdata, fish-eating species were seen less often on refilled lakes (odds ratio [0.59]{.C10}, [0.43]{.C10}–[0.83]{.C10}), but one in twenty simulations with satellite error alone gave a ratio below [0.44]{.C10}, so the test was inconclusive under our rules. In eBird the association was weaker ([0.69]{.C10}, [0.46]{.C10}–[1.03]{.C10}) and the test narrowly failed. Comparing each lake with itself gave ratios of [0.70]{.C11} ([0.49]{.C11}–[1.01]{.C11}) in Birdata and [0.77]{.C11} ([0.50]{.C11}–[1.19]{.C11}) in eBird. Only [21]{.C11} and [22]{.C11} lakes, respectively, had been surveyed in both states.

## 4. Discussion

Two lakes with similar water can differ in the birds they hold, depending on whether they were dry a year ago. In the aerial record the difference was large for fish-eating birds and seemed to last about a year. The direction was the same under every check we could apply to the aerial data. The size was not: point estimates ran from about half to nearly nine-tenths fewer birds, depending on which lakes were kept.

The simplest explanation is that fish need time to return. We did not measure fish, and the evidence for this is indirect. The first-year timing fits, and nearly all fish-eating species declined together. Two results sit less comfortably with it. Herbivores and large waders also leaned towards fewer birds, which suggests that refilled lakes may be poorer habitat in more general ways. Numbers recovered abruptly rather than gradually, and ducks showed a similar trend. A lake that refills by October may also have had water for only weeks or many months, and our yearly record cannot separate these.

Our results need reconciling with the finding that fish-eaters were similarly abundant on stable and on naturally drying lakes [@kingsford2004ImposedHydrologicalStability]. The comparisons differ. Theirs averaged over all phases of 12 lakes, and they suggested that introduced fish thrived in regulated lakes. Ours isolates one phase within each lake. We also found that lakes which dried more often held fewer fish-eaters overall, a comparison between lakes that is open to many other influences.

Three limits matter most. First, the result comes from one survey. The volunteer data leaned in the same direction but could not confirm it, partly because few lakes had been visited in both states and partly because their water history came from satellites. Second, the analysis evolved. The fish-eater deficit survived each change, but it was not the effect we set out to find, and our prediction for ducks was not supported. Third, these are associations in counts from the air. Birds may be harder to see on newly flooded vegetation, and observers' errors that persist from year to year would not have been caught by our simulations.

If the first-year deficit is real, it has a practical side. A single count soon after a lake refills, whether naturally or through environmental water, may understate its value to fish-eating birds, and a lake that dries every few years may seldom reach that value. The direct test is to sample fish and birds together on the same lakes for two or three years after refilling. Repeated ground counts at lakes that dry and refill would also settle whether the aerial result can be replicated.

## Data and code

Aerial counts are public (figshare, doi 10.6084/m9.figshare.11853387.v3). Volunteer records are frozen as GBIF downloads (doi 10.15468/dl.cvgj5k). Satellite water data are from Digital Earth Australia. Code, the pre-specified test plans and the evidence table are at https://github.com/BWBrook/nomadic_waterbirds.

## Use of AI

Claude (Anthropic; Opus 5.5 and Opus 5.6) designed and ran the analyses and drafted the text under Barry W. Brook's direction. Codex (OpenAI; Astra 6.3) and Gemini (Google; Neon) independently reviewed the study design and this draft. Final scientific review by the human author is pending.

## References
