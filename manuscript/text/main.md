# Fewer waterbirds after a dry year? An unresolved effect in eastern Australian aerial surveys

> **Draft for review, 22 December 2026. Not peer reviewed, and not for citation.** It replaces two earlier drafts whose main results did not survive review. Section 3.4 gives the full sequence.

<div id="authors"></div>

## Abstract

A wetland that was dry a year ago can look the same from the air as one that was not. We asked whether waterbirds use the two alike. The Eastern Australian Waterbird Survey counts birds each October and records how full each wetland is. We compared counts at the same wetlands after a dry October and after a wetter one, at similar current water, from 2009 to 2019. For fish-eating birds, an index of counts was [33]{.C35}% lower after a dry October, with an interval that just reaches no change (ratio [0.67]{.C35}, 95% interval [0.47]{.C35}–[1.00]{.C35}; [109]{.C38} wetlands). When current water was matched more closely, the difference shrank to [14]{.C36}% ([0.86]{.C36}, [0.61]{.C36}–[1.45]{.C36}; [87]{.C38} wetlands). It vanished at that closer match when we left out pelicans, or either of two single years. Other groups leaned the same way, so nothing marks it as an effect on fish-eaters. Two volunteer datasets did not confirm it. We had twice reported something stronger. Those results rested on comparisons that mixed two eras of recording, on a statistical test that raised too many false alarms, and on a loose match of current water. These data neither establish that a dry year leaves a mark on waterbirds nor rule it out. We report every step, because the same traps await others who look for the effects of history in long-term counts.

## 1. Introduction

Many wetlands in eastern Australia fill, dry and fill again. Once refilled, a wetland may look much like one that has held water throughout. Its food web may not be the same. Drying can remove fish and reset plants and invertebrates, and recovery takes time. A bird choosing where to feed may respond to that history as well as to the water in front of it.

Australian waterbirds follow water across very large areas. Numbers rise and fall with river flow and rainfall [@kingsford2017ContinentalImpactsWater], the wetlands that matter most differ between wet and dry years [@bino2015PrioritizingWetlandsWaterbirds], and responses to flooding have been studied in arid regions [@roshier2002ResponsesWaterbirdsFlooding]. At Fortescue Marsh, total counts peaked five to eight months after large floods [@fleming2026FortyYearsSurveys]. Delayed responses by fish-eating birds have been described for desert wetlands [@kingsford2010AustralianWaterbirdsTime]. Comparisons between lakes give a mixed picture. Regulated lakes with stable water held fewer birds than lakes that flood and dry, yet fish-eaters were similarly abundant on both [@kingsford2004ImposedHydrologicalStability].

A comparison between lakes cannot separate a wetland's recent history from its lasting character. We therefore compared each wetland with itself, at similar current fullness, across many wetlands. At the outset we predicted more ducks and large waders after refilling, because newly flooded ground can be rich in food, and fewer fish-eaters or no change.

We did not get a clear answer. We think the attempt is worth reporting in full for two reasons. It narrows how large an effect could be hiding in one long-running aerial survey. And it shows how a plausible, seemingly confirmed result can arise from the way a survey is recorded and tested.

## 2. Methods

### 2.1 Survey

The Eastern Australian Waterbird Survey counts waterbirds from the air each October along ten fixed bands [@kingsford2020AerialSurveysWaterbirds]. The public release lists counts by species, wetland and year, visits with no birds, and the observers' estimate of how full each wetland was. We used the survey's own feeding groups: fish-eaters (pelican, darter, cormorants, grebes, gulls and terns), ducks, herbivores, large waders (ibis, spoonbills, egrets, herons and others) and shorebirds. Every record in a group was counted, including birds identified only as an egret or a tern. A group not recorded on a visit was scored as zero.

### 2.2 Which visits were compared

We used counts from 2009 to 2019. In the [224]{.C31} lakes we had studied in detail, the public record contains no reading of a completely dry lake before 2008 and [532]{.C31} from then on. We do not know why. Starting in 2009 means that both a count and the October before it come from the period when dry wetlands were recorded.

A visit was *refilled* if the wetland was at most 5% full the previous October, and a *comparison* visit if it was then at least 50% full. The wetland had to be at least 10% full when counted. History here means these October snapshots only. What happened between them is unknown. Each refilled visit needed a comparison visit at the same wetland with current fullness within 25 percentage points, and each comparison visit needed a refilled one. This left [109]{.C38} wetlands, with [132]{.C38} refilled and [240]{.C38} comparison visits. A closer match, within 10 points, left [87]{.C38} wetlands, with [100]{.C38} and [168]{.C38} visits.

We excluded rivers, creeks, channels, bores, irrigated land, sewage works, unnamed records, records with unstable coordinates and a drained reservoir. Survey sites matched to the same mapped waterbody were merged, using only years when every part was surveyed. A few fullness readings contradicted the same visit, for example birds counted on a wetland recorded as empty. We treated those as unknown.

We also looked separately at [39]{.C38} wetlands that lay more than 2 km from any lake in our earlier models and were not matched to the same waterbody. We call these the new wetlands. They are new places in the same survey, and [18]{.C38} of them could not be matched to any mapped waterbody. Some had been screened in earlier steps, though not used to relate birds to water history in a model.

### 2.3 Estimate and test

For each feeding group we regressed log(1 + count) on refilling, with a separate effect for every wetland and every year, and a curve for current fullness (log fullness, with a change of slope at half full). We report the exponential of the refill effect as a ratio. Below 1, the index is lower after a dry October. It is an index, close to a ratio of typical counts, and not a ratio of total bird numbers. More than half of refilled visits had no fish-eaters at all, so the one added to every count matters, and large flocks count for little.

Floods refill many wetlands at once, so visits in the same region and year are not independent. We therefore took p values from a bootstrap that keeps all visits in a survey band and year together (a wild cluster bootstrap with the no-effect case imposed, 9,999 draws). Each 95% interval holds the effects that the same test does not reject. To check the test, we simulated [2,000]{.C44} data sets with an effect of exactly zero at each of four settings, keeping the real pattern of refilling and drawing errors from the real residuals, with shocks shared within a band and carried over between years. The bootstrap gave false alarms in [4.7]{.C44}% to [7.2]{.C44}% of them, against an intended 5%. It is therefore slightly too lenient when dependence is strong.

### 2.4 What was and was not fixed in advance

Three comparisons of refilled and other wetlands had rules fixed in advance: the volunteer surveys, a clean re-test and a test on new wetlands (steps 4, 6 and 7 of Table 1). So did a test of recovery over time, since withdrawn with the model it used. The estimates in Sections 3.1 to 3.3 did not. They repeat step 7 after correcting faults that independent reviews had found, so the earlier result was known. The list of final estimates was committed before they were computed, apart from two small additions noted in Supplement S1, and all of them are in the supplement. They should be read as a corrected description and not as a fresh test.

## 3. Results

### 3.1 Fish-eaters: lower after a dry October, but only under a loose match

With current water matched within 25 points, the ratio for fish-eaters was [0.67]{.C35} ([0.47]{.C35}–[1.00]{.C35}, p = [0.05]{.C35}; Fig. [1](#fig-groups)). Within 10 points it was [0.86]{.C36} ([0.61]{.C36}–[1.45]{.C36}, p = [0.49]{.C36}). The estimate changed between 20 points ([0.66]{.C37}) and 15 points ([0.84]{.C37}), and was [0.81]{.C37} at 5 points, where few wetlands remain (Fig. [2](#fig-checks)a).

We cannot say why closer matching weakens the estimate, or show that the change exceeds chance. Refilled visits were less full than comparison visits overall ([70.5]{.C38}% against [78]{.C38}%), but within a wetland the average gap was under one point at either width. Closer matching also drops wetlands. Those that survive the 10-point rule already gave a weaker ratio at 25 points ([0.75]{.C37}, [0.53]{.C37}–[1.20]{.C37}).

Fish-eaters were seen on [43]{.C42}% of refilled visits and [55]{.C42}% of comparison visits. After adjustment for place, year and current water the difference was [6]{.C42} percentage points, with an interval from [14]{.C42} points fewer to [3]{.C42} points more.

### 3.2 No sign that it is about fish-eaters

Large waders had almost the same ratio as fish-eaters within 25 points ([0.69]{.C39}, [0.47]{.C39}–[1.00]{.C39}) and faded in the same way within 10 ([0.87]{.C39}, [0.64]{.C39}–[1.37]{.C39}). We had predicted an increase. Ducks, for which we had also predicted an increase, had a ratio of [0.63]{.C39} ([0.35]{.C39}–[1.06]{.C39}), which closer matching left almost unchanged ([0.65]{.C39}, [0.34]{.C39}–[1.18]{.C39}). Herbivores and shorebirds were below 1 as well, with wide intervals. After adjustment for five groups, none of these differences is significant.

Compared with the average of the other four groups, fish-eaters had a ratio of [0.95]{.C39} ([0.63]{.C39}–[1.41]{.C39}) within 25 points and [1.15]{.C39} ([0.82]{.C39}–[1.66]{.C39}) within 10. The data give no indication of a response particular to fish-eaters, though the intervals leave room for a moderate one.

In the new wetlands the ratios within 25 points were lower for fish-eaters ([0.57]{.C40}, [0.37]{.C40}–[0.91]{.C40}), large waders ([0.50]{.C40}, [0.21]{.C40}–[0.99]{.C40}) and ducks ([0.44]{.C40}, [0.20]{.C40}–[0.97]{.C40}). These samples are small, and the result depends on sites we could not match to a map: on the [21]{.C38} mapped new wetlands the fish-eater ratio was [0.78]{.C40} ([0.40]{.C40}–[1.64]{.C40}). Within 10 points, ducks were at [0.30]{.C40} ([0.16]{.C40}–[0.53]{.C40}), the strongest single contrast we found. It rests on [32]{.C38} refilled visits and was one of twenty such estimates. It also weakens on mapped sites ([0.57]{.C40}, [0.18]{.C40}–[1.74]{.C40}), and the volunteer surveys point the other way (Section 3.5). We treat it as a lead only.

### 3.3 Checks for and against an effect

Several checks weaken the case (Fig. [2](#fig-checks)b). At the 25-point match the fish-eater ratio was [0.80]{.C41} ([0.62]{.C41}–[1.09]{.C41}) without pelicans, [0.82]{.C41} ([0.57]{.C41}–[1.16]{.C41}) without 2012 and [0.84]{.C41} ([0.61]{.C41}–[1.19]{.C41}) without 2016. At the 10-point match nothing remained in any of the three ([0.98]{.C41}, [1.09]{.C41} and [1.08]{.C41}).

The p value also depends on which visits are assumed to be related. Grouping them by wetland gave [0.03]{.C50}, by 2-degree square [0.07]{.C50} and by whole year [0.13]{.C50}, though eleven years are few for such a test. Comparing wetlands only with others in the same band and year gave a similar ratio ([0.62]{.C50}), with intervals from [0.42]{.C50}–[0.94]{.C50} to [0.25]{.C50}–[1.67]{.C50} depending on the grouping.

Some checks are consistent with an effect. Every 25-point estimate for fish-eaters was below 1. Where the wetland had been recorded as completely dry, and not just nearly so, the ratio was [0.61]{.C41} ([0.41]{.C41}–[0.91]{.C41}). A placebo comparison, using dryness in the October *after* the count, gave [1.12]{.C43} ([0.71]{.C43}–[1.81]{.C43}), and [0.96]{.C43} ([0.53]{.C43}–[1.75]{.C43}) after allowing for the previous October. That shows no drop, but the interval is too wide to count for much.

### 3.4 How the estimate changed

Table 1 lists every main estimate in the order it was made (Fig. [3](#fig-sequence)).

| Step | Fish-eater ratio | Outcome |
|---|---|---|
| 1. First models, months of satellite water history | [0.85]{.C30 .superseded} ([0.51]{.C30 .superseded}–[1.43]{.C30 .superseded}) | Withdrawn. Compared wet lakes with dry ones, and made ducks look [5.6]{.C30 .superseded} times as abundant on refilled lakes |
| 2. Wet lakes only, months of satellite history | [0.17]{.C30 .superseded} ([0.11]{.C30 .superseded}–[0.26]{.C30 .superseded}) | Withdrawn. Satellite error alone produced a false decline in simulations |
| 3. Observers' October water record, 1988–2019 | [0.30]{.C30 .superseded} ([0.20]{.C30 .superseded}–[0.45]{.C30 .superseded}) | Withdrawn with step 5 |
| 4. Volunteer surveys, rules fixed in advance (odds ratios) | Birdata [0.59]{.C10} ([0.43]{.C10}–[0.83]{.C10}); eBird [0.69]{.C10} ([0.46]{.C10}–[1.03]{.C10}) | Not confirmed: Birdata inconclusive, eBird failed |
| 5. Within-lake model, 1988–2019 (first draft) | [0.22]{.C01 .superseded} ([0.11]{.C01 .superseded}–[0.44]{.C01 .superseded}) | Withdrawn. Change in recording, and a model that leaned towards declines |
| 6. Clean re-test, [49]{.C25} lakes, rules fixed in advance | [0.74]{.C25} ([0.45]{.C25}–[1.23]{.C25}) | Not supported (p = [0.28]{.C25}) |
| 7. Sixty wetlands outside the earlier models, rules fixed in advance (second draft) | [0.61]{.C23 .superseded} ([0.44]{.C23 .superseded}–[0.84]{.C23 .superseded}) | Met its rule, but the test was too lenient |
| 8. All wetlands, same method as 7 (second draft) | [0.64]{.C21 .superseded} ([0.49]{.C21 .superseded}–[0.84]{.C21 .superseded}) | Withdrawn as a confirmed effect |
| 9. Corrected, water within 25 points | [0.67]{.C35} ([0.47]{.C35}–[1.00]{.C35}) | Borderline |
| 10. Corrected, water within 10 points | [0.86]{.C36} ([0.61]{.C36}–[1.45]{.C36}) | Unclear |

Table: Every main estimate for fish-eaters, in the order made. Ratios below 1 mean a lower index after a dry year. Samples and methods differ between steps. Steps 1 to 5 modelled expected bird numbers or odds. Steps 6 to 10 use the log(1 + count) index.

*The first draft* reported [78]{.C01 .superseded}% fewer fish-eaters. Nearly all its refilled visits dated from 2008 or later, while its comparison visits reached back to 1988, before dry lakes were recorded. With the refill labels shuffled, the model averaged a ratio of [0.78]{.C34}, and [0.63]{.C34} on the later years alone, where it should have averaged 1. It also aimed at a different quantity. It modelled the expected number of birds of each species, which a few large flocks can dominate. The index used since then is steadier but answers a narrower question.

*The clean re-test* removed those faults and supported no change in any group. Its plan said that in that case the paper would claim no drop. We then saw that the observers' own water record allowed a test on many more wetlands, and ran one. That set aside a rule after its result was known. The new test also made fish-eaters the single main comparison, dropped the satellite check on water, and widened the definition of a new wetland, which raised the sample from 20 to 60. The widening came before the new estimate was seen.

*The second draft* reported that test as a confirmation, and a decline in large waders as well. Reviewers found four faults, which we verified. The shuffle test treated each wetland's years as interchangeable. In simulations with no effect it raised false alarms in [7.2]{.C44}% to [10.7]{.C44}% of data sets on the 60 wetlands and [7.8]{.C44}% to [22.8]{.C44}% on all 135, against an intended 5%. Matching on current water had been applied to comparison visits only, so [21]{.C48} of [187]{.C48} refilled visits had no close match. A slip in a text filter had left out spoonbills and the Caspian tern. And some unsuitable or duplicated sites had been kept. Correcting the sample moved the fish-eater ratio little, from [0.64]{.C45} to [0.67]{.C35}. What changed was the certainty attached to it, and the finding that it depends on how closely water is matched. We withdraw both claims of confirmation.

### 3.5 Volunteer surveys

The volunteer test used satellite water history and whether a species was reported. Both datasets had ratios below 1 for fish-eaters (Table 1). Neither met the rules we had set, because errors in the satellite history and lasting differences between lakes could produce ratios of that size. Only [21]{.C11} lakes in Birdata and [22]{.C11} in eBird had been surveyed in both states. Ducks were reported *more* often near refilled lakes in both (odds ratios [1.82]{.C47} and [1.91]{.C47}), the opposite of the aerial counts. Supplement S3 gives the details.

## 4. Discussion

We cannot say whether waterbirds use a wetland less in the year after it was dry. The fish-eater estimates lean that way under a loose match on current water. But the evidence there is borderline, and under a close match it is too weak to support an effect. It leans on pelicans and on two years, and we could not show it to be stronger in fish-eaters than in other birds. An estimate that passes at one reasonable setting and fails at the next is not a finding.

Nor is this evidence of no effect. With water matched within 10 points, the index could be anything from [39]{.C36}% lower to [45]{.C36}% higher after a dry October. By a rough calculation, a decline smaller than about [46]{.C36}% could easily be missed. The data do speak against a drop in this index as large as our first figure. They do not test that figure directly, because it described expected numbers. Changes in the largest gatherings remain poorly known.

If there is an effect, its cause is open. We had expected a lack of fish to matter most. That would predict a decline concentrated in fish-eaters, which we did not see. A shift shared by all groups could instead reflect differences in water that fullness does not capture, such as depth, birds that are harder to see over newly flooded plants, a general shortage of food, or birds spread thinly when much of a region floods. Models of this survey suggest that pelicans, darters and cormorants leave surveyed wetlands after rain [@caley2022InferringPopulationTrends]. We measured none of these.

The limits are plain. All the aerial estimates come from one survey, taken once a year. Fullness is an observer's estimate, and its errors may persist between years. A wetland's state between Octobers is unknown, so a "dry year" here means one dry October. The count index gives little weight to large gatherings, which may matter most to some species. The corrected estimates followed a long series of analyses of the same data.

### What we would tell others

Four lessons apply to any attempt to find effects of history in long-term counts.

1. **Check when each state began to be recorded.** In the lakes we first modelled, dry readings appear only from 2008. A comparison that spans such a change confuses history with era.
2. **Test the test on the real design.** Shuffling labels within sites showed that our first model leaned. It could not show that the shuffle test itself was too lenient. Simulations that kept the actual pattern of refilling did, and the problem grew when errors were shared across regions and carried over between years.
3. **Vary the matching width.** One reasonable width gave a borderline decline and another an unclear one. Reporting a single width would have hidden the main uncertainty.
4. **A new sample from the same survey is not independent confirmation.** Ours added new places, but they shared observers, floods and methods with everything before them. The test also came after a planned one had failed.

### What would settle it

More of the same data would help slowly. By the same rough calculation, detecting a [20]{.C36}% decline at the closer match would take [seven]{.C36} to eight times as much independent information. For a survey flown once a year, that means decades. Direct measurement would be more informative. Fish, other prey and birds could be sampled together, several times a year, on wetlands that have just refilled and on neighbours that have stayed wet, with water depth measured and not estimated from the air. That would test whether food differs, whether birds respond to it, and how long any difference lasts.

## Data and code

Aerial counts are public (figshare, doi 10.6084/m9.figshare.11853387.v3). Volunteer records are frozen as a GBIF download (doi 10.15468/dl.cvgj5k). Satellite water data are from Digital Earth Australia. Code, the plans fixed in advance, every check, the reviews and the evidence behind both withdrawn drafts are at https://github.com/BWBrook/nomadic_waterbirds.

## Use of AI

Claude (Anthropic; Opus 5.5 and Opus 5.6) designed and ran the analyses and drafted the text under Barry W. Brook's direction. Codex (OpenAI; Astra 6.3) and Gemini (Google; Neon and Carbon) independently reviewed the study design and each of three drafts, and found the main faults in them. Both agreed with the conclusion of the third. This version answers that last review and has not been reviewed again. Final scientific review by the human author is pending.

## References
