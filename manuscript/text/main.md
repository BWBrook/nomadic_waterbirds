# Fewer fish-eating birds, led by pelicans, on Australian wetlands that were dry a year earlier

> **Draft for review, 22 December 2026. Not for citation.** A later recheck weakened the main result (`docs/recheck_067.md`), and this text has not yet been updated. An earlier draft reported a much larger effect. Section 3.4 explains why that figure was withdrawn.

<div id="authors"></div>

## Abstract

A wetland that has just refilled and one that has held water for years can look alike from the air. We asked whether waterbirds use them alike. The Eastern Australian Waterbird Survey counts birds each October and records how full each wetland is. We compared counts at the same wetland, at similar current water, between years when it had been dry the previous October and years when it had been at least half full. In a test fixed in advance on [60]{.C22} wetlands we had not analysed before, fish-eating birds were fewer after a dry year (ratio [0.61]{.C23}, 95% interval [0.44]{.C23}–[0.84]{.C23}). Across all [135]{.C22} usable wetlands the ratio was [0.64]{.C21} ([0.49]{.C21}–[0.84]{.C21}), or about [36]{.C21}% fewer at a typical wetland. Pelicans contributed most of the decline. Large waders were also fewer, although we had predicted more of them, and ducks did not increase as predicted. The effect weakened when water was matched more closely. A smaller re-test was inconclusive, and records from volunteer surveys did not confirm the pattern. We had first estimated a decline of [78]{.C01 .superseded}%. Most of the difference came from a change in how the survey recorded dry wetlands and from a model that tended to find declines. Recent drying is associated with which birds use a wetland, but the size and cause of the association remain open.

## 1. Introduction

Many wetlands in eastern Australia fill, dry and fill again. Once refilled, a wetland may look much like one that has held water throughout. Its food web may not be the same. Drying can remove fish and reset plants and invertebrates, and recovery takes time. A bird choosing where to feed may respond to that history as well as to the water in front of it.

Australian waterbirds are known to follow water across very large areas. Numbers rise and fall with river flow and rainfall [@kingsford2017ContinentalImpactsWater], the wetlands that matter most differ between wet and dry years [@bino2015PrioritizingWetlandsWaterbirds], and responses to flooding have been studied in arid regions [@roshier2002ResponsesWaterbirdsFlooding]. At Fortescue Marsh, total counts peaked five to eight months after large floods [@fleming2026FortyYearsSurveys]. Delayed responses by fish-eating birds, as fish populations build after flooding, have already been described for desert wetlands [@kingsford2010AustralianWaterbirdsTime]. A lag of this kind is therefore an expectation, and we do not claim to have discovered it. Evidence from comparisons between lakes is mixed. Regulated lakes with stable water held fewer birds than lakes that flood and dry, yet fish-eaters were similarly abundant on both [@kingsford2004ImposedHydrologicalStability].

What has been missing is a comparison that holds the place and the current water constant. We compared each wetland with itself, across many wetlands, at similar fullness. At the outset we predicted more ducks and large waders after refilling, because newly flooded ground can be rich in food, and fewer fish-eaters or no change. We also report how our own estimate changed, because the reasons may matter to others who use long-running surveys.

## 2. Methods

### 2.1 Survey

The Eastern Australian Waterbird Survey counts waterbirds from the air each October along ten fixed bands [@kingsford2020AerialSurveysWaterbirds]. The public release lists counts by species, wetland and year, visits with no birds, and the observers' estimate of how full each wetland was. We grouped species as the survey does: fish-eaters, ducks, herbivores, large waders and shorebirds. Fish-eaters were Australian pelican, darter, four cormorants, great crested grebe, silver gull, gull-billed tern and whiskered tern. Species not recorded on a visit were scored as zero. Records not identified to species were left out.

### 2.2 Which visits were compared

We used counts from 2009 to 2019. In the [224]{.C31} lakes we had studied in detail, the public record contains no reading of a completely dry lake before 2008 and [532]{.C31} from then on. We do not know why. Restricting the years means that both a count and the October before it come from the period when dry wetlands were recorded.

A visit was *refilled* if the wetland was at most 5% full the previous October, and a *comparison* visit if it was then at least 50% full. The wetland had to be at least 10% full at the time of the count. We kept only wetlands visited in both states, and only comparison visits within 25 percentage points of fullness of one of that wetland's refilled visits. Rivers, creeks, channels, irrigated land and records with unstable coordinates were excluded.

This left [135]{.C22} wetlands with [187]{.C22} refilled and [281]{.C22} comparison visits. Of these, [60]{.C22} wetlands, with [82]{.C22} refilled and [99]{.C22} comparison visits, had not been among the lakes in our earlier analyses. We call them the new wetlands.

### 2.3 Estimate and test

For each feeding group we regressed log(1 + total count) on refilling, with a separate effect for every wetland and every year and two terms for current fullness. The wetland effects mean that each wetland is compared only with itself. The result is a ratio describing a typical wetland. It gives little weight to rare, very large flocks. Because one is added to each count, the ratio is an index and only approximates the change in numbers where few birds are present.

To test it, we shuffled the refilled and comparison labels among each wetland's own visits 10,000 times and re-estimated the ratio. The p value is the share of shuffles at least as extreme as the observed result, and the intervals come from the same procedure. On shuffled data the method averaged a ratio of [0.99]{.C29} to [1.00]{.C29}, so it does not lean towards a decline.

### 2.4 What was fixed in advance

Before estimating the effect on the new wetlands we published the sample, the method and two rules in the project repository. The decline in fish-eaters would count as confirmed if the ratio in the new wetlands was below 1 with p below 0.05. A change in any other group would be claimed only if it was significant across all wetlands after correction for five groups and fell in the same direction in the new wetlands. The sample sizes and the behaviour of the method on shuffled data were known when the rules were set. Earlier estimates from other lakes in the same survey were known too.

All sensitivity checks in Section 3.3 were chosen after the result was known.

## 3. Results

### 3.1 Fish-eaters were fewer after a dry year

In the new wetlands, the ratio for fish-eaters was [0.61]{.C23} ([0.44]{.C23}–[0.84]{.C23}, p = [0.003]{.C23}), which met the rule for confirmation (Fig. [1](#fig-groups)). Across all wetlands it was [0.64]{.C21} ([0.49]{.C21}–[0.84]{.C21}), equivalent to about [36]{.C21}% fewer birds at a typical wetland. The interval runs from [16]{.C21}% to [51]{.C21}% fewer.

Fish-eaters were seen on [43]{.C28}% of refilled visits and [56]{.C28}% of comparison visits. Gatherings of 100 or more occurred on [7]{.C28}% and [13.5]{.C28}% of visits. Pelicans showed the clearest decline of any species ([0.59]{.C27}, [0.48]{.C27}–[0.74]{.C27}). The other species had ratios between [0.84]{.C27} and [0.99]{.C27}, and most of their intervals included 1.

### 3.2 Large waders fell too, and ducks did not rise

Large waders, for which we had predicted an increase, were fewer after a dry year in the new wetlands ([0.60]{.C24}, [0.43]{.C24}–[0.83]{.C24}) and across all wetlands ([0.76]{.C24}, [0.62]{.C24}–[0.93]{.C24}). Ducks, for which we had also predicted an increase, showed no clear change ([0.78]{.C24}, [0.53]{.C24}–[1.13]{.C24}). Herbivores and shorebirds showed none either, though all five groups had ratios below 1. Fish-eaters did not fall significantly more than the average of the other four groups (p = [0.13]{.C24}). The decline is therefore not specific to fish-eating birds.

### 3.3 The size depends on how the comparison is made

The direction held in every check, but the size and certainty did not (Fig. [2](#fig-sequence)b). Three checks matter most. Without pelicans the ratio was [0.76]{.C26} ([0.59]{.C26}–[1.01]{.C26}). When current water had to match within 10 points instead of 25, it was [0.77]{.C26} ([0.56]{.C26}–[1.06]{.C26}). Without 2016, which supplied about a quarter of the refilled visits, it was [0.72]{.C26} ([0.51]{.C26}–[1.01]{.C26}). Each of these intervals just includes no change. Leaving out any single band gave ratios between [0.60]{.C26} and [0.68]{.C26}.

Refilling often affects a whole region in the same year. Comparing wetlands only with others in the same survey band and year gave a similar ratio ([0.63]{.C32}, p = [0.002]{.C32}).

### 3.4 How the estimate changed

The present estimate is the last in a sequence, and earlier versions were wrong or too strong (Table 1, Fig. [2](#fig-sequence)a).

| Step | Fish-eater ratio | Outcome |
|---|---|---|
| 1. First models, satellite water history, comparison included dry lakes | [0.85]{.C30 .superseded} ([0.51]{.C30 .superseded}–[1.43]{.C30 .superseded}) | Withdrawn. Ducks appeared [5.6]{.C30 .superseded} times as abundant on refilled lakes, an artefact of comparing wet lakes with dry ones |
| 2. Wet lakes only, satellite history | [0.17]{.C30 .superseded} ([0.11]{.C30 .superseded}–[0.26]{.C30 .superseded}) | Withdrawn. Satellite error alone produced part of the decline in simulations |
| 3. Observers' water history, 1988–2019 | [0.30]{.C30 .superseded} ([0.20]{.C30 .superseded}–[0.45]{.C30 .superseded}) | Withdrawn, for the reasons below |
| 4. Volunteer surveys, rules fixed in advance (odds ratios) | Birdata [0.59]{.C10} ([0.43]{.C10}–[0.83]{.C10}); eBird [0.69]{.C10} ([0.46]{.C10}–[1.03]{.C10}) | Did not confirm: Birdata inconclusive, eBird failed |
| 5. Within-lake model, 1988–2019 (first draft) | [0.22]{.C01 .superseded} ([0.11]{.C01 .superseded}–[0.44]{.C01 .superseded}) | Withdrawn, for the reasons below |
| 6. Clean re-test on [49]{.C25} lakes, rules fixed in advance | [0.74]{.C25} ([0.45]{.C25}–[1.23]{.C25}) | Inconclusive (p = [0.28]{.C25}) |
| 7. New wetlands, rules fixed in advance | [0.61]{.C23} ([0.44]{.C23}–[0.84]{.C23}) | Confirmed |
| 8. All wetlands | [0.64]{.C21} ([0.49]{.C21}–[0.84]{.C21}) | Current best estimate |

Table: Every main estimate for fish-eaters, in the order made. Ratios below 1 mean fewer birds after a dry year. Methods differ between steps.

The first draft's figure, [78]{.C01 .superseded}% fewer, failed for three reasons. Nearly all refilled visits dated from 2008 or later, while the comparison visits reached back to 1988, before dry lakes were recorded. The model tended to find declines: with labels shuffled it averaged a ratio of [0.78]{.C34}, where it should have averaged 1. And refilled lakes held less water at the time of the count than the lakes they were compared with. Two independent reviews of that draft identified these problems.

## 4. Discussion

Australian wetlands that had been dry a year earlier held fewer fish-eating birds than the same wetlands at similar water in other years. The decline was confirmed in wetlands we had not examined before. It is moderate, about a third, and it is led by pelicans. It is also accompanied by a decline in large waders that we did not expect.

These results fit the idea that a refilled wetland takes time to become good habitat for birds that need fish or other large prey. They do not demonstrate it. We did not measure fish or any other food. A fish-specific explanation would predict a decline confined to fish-eaters, and we did not find that. Our prediction that ducks and large waders would gain from newly flooded ground was not supported. We looked only in October, however, and productive conditions soon after flooding could have passed by then, or lain elsewhere.

The comparison with earlier work is instructive. Kingsford and colleagues found fish-eaters similarly abundant on stable and on naturally drying lakes [@kingsford2004ImposedHydrologicalStability]. That study compared different lakes under different management. Ours compares the same wetland after different years. A temporary decline after drying is compatible with similar long-run averages, but we have not shown that it is temporary. An earlier analysis suggested recovery in the second year. It used the withdrawn comparison, and we no longer rely on it.

Five limits govern how much weight the result can bear. First, everything rests on one survey. New wetlands are a fresh sample of places, but not of observers or methods. The volunteer surveys did not confirm the pattern, although few lakes had been visited in both states. Second, the closer the match in current water, the weaker the effect. Some of it may still reflect refilled wetlands holding less water, or water of a different depth. Third, pelicans, darters and cormorants leave surveyed wetlands after rain [@caley2022InferringPopulationTrends], and refilling follows rain. Comparing wetlands within the same band and year reduces that problem but does not remove it. Fourth, fullness is an observer's estimate, and birds may be harder to see over newly flooded vegetation. Fifth, the main test was fixed in advance, but it followed many earlier analyses of the same survey, including the clean re-test that did not find a clear effect.

The path to this estimate carries a practical warning. A change in what a survey records can look like a change in ecology, and a plausible model can lean towards the answer one expects. Shuffling the variable of interest within sites showed the lean at once. We recommend it as a routine check before interpreting history effects in long-term counts.

The next step is direct. Fish, other prey and birds should be sampled together on the same wetlands for several years after refilling. That would test whether food explains the decline, show how long it lasts, and free the question from a single aerial survey. Until then, a count made the year after a wetland refills may be a poor guide to how many fish-eating birds, and pelicans in particular, it can support.

## Data and code

Aerial counts are public (figshare, doi 10.6084/m9.figshare.11853387.v3). Volunteer records are frozen as a GBIF download (doi 10.15468/dl.cvgj5k). Satellite water data are from Digital Earth Australia. Code, the plans fixed in advance, every sensitivity check and the withdrawn draft's evidence are at https://github.com/BWBrook/nomadic_waterbirds.

## Use of AI

Claude (Anthropic; Opus 5.5 and Opus 5.6) designed and ran the analyses and drafted the text under Barry W. Brook's direction. Codex (OpenAI; Astra 6.3) and Gemini (Google; Neon) independently reviewed the study design and the first draft, and found the main faults in it. Final scientific review by the human author is pending.

## References
