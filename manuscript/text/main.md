# Fewer waterbirds after a dry year? An unresolved effect in eastern Australian aerial surveys

> **Draft for review, 22 December 2026. Not peer reviewed, and not for citation.** It replaces two earlier drafts whose main results did not survive review. Section 3.4 gives the full sequence.

<div id="authors"></div>

## Abstract

A wetland that has just refilled can look the same from the air as one that has held water for years. We asked whether waterbirds use the two alike. The Eastern Australian Waterbird Survey counts birds each October and records how full each wetland is. We compared counts at the same wetlands after a dry year and after a wetter one, at similar current water, from 2009 to 2019. For fish-eating birds, an index of counts was [34]{.C35}% lower after a dry year (ratio [0.66]{.C35}, 95% interval [0.45]{.C35}–[0.98]{.C35}; [112]{.C38} wetlands). When current water was matched more closely, the difference shrank to [16]{.C36}% and the interval included no change ([0.84]{.C36}, [0.55]{.C36}–[1.26]{.C36}; [90]{.C38} wetlands). It was also unclear without pelicans, or without either of two single years. Other groups shifted in the same direction, so nothing marks it as an effect on fish-eaters. Two volunteer datasets did not confirm it. We had twice reported something stronger. Those results rested on a change in how the survey recorded dry wetlands, and on a significance test that raised false alarms two to four times too often. These data neither establish that drying leaves a mark on waterbirds a year later nor rule it out. We report every step, because the same traps await others who look for the effects of history in long-term counts.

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

A visit was *refilled* if the wetland was at most 5% full the previous October, and a *comparison* visit if it was then at least 50% full. The wetland had to be at least 10% full when counted. Each refilled visit needed a comparison visit at the same wetland with current fullness within 25 percentage points, and each comparison visit needed a refilled one. This left [112]{.C38} wetlands, with [135]{.C38} refilled and [244]{.C38} comparison visits. A closer match, within 10 points, left [90]{.C38} wetlands, with [103]{.C38} and [171]{.C38} visits.

Rivers, creeks, channels, bores, irrigated land, unnamed records, records with unstable coordinates, a drained reservoir and a wrongly located site were excluded. Survey sites on the same mapped waterbody were merged. We also looked separately at [42]{.C38} wetlands that shared no waterbody with, and lay more than 2 km from, any lake in our earlier models. We call these the new wetlands. They are new places in the same survey. Some had been screened in earlier steps, though not used to relate birds to water history in a model.

### 2.3 Estimate and test

For each feeding group we regressed log(1 + count) on refilling, with a separate effect for every wetland and every year and two terms for current fullness. The result is a ratio. Below 1, the index is lower after a dry year. It is an index and not a ratio of bird numbers. More than half of refilled visits had no fish-eaters at all, and adding one to every count then matters.

Floods refill many wetlands at once, so visits in the same region and year are not independent. We therefore took intervals and p values from a bootstrap that keeps all visits in a survey band and year together (a wild cluster bootstrap with the no-effect case imposed, 9,999 draws). To check it, we simulated [600]{.C44} data sets at each of four settings with no effect, keeping the real pattern of refilling, with shocks shared within a band and carried over between years. The bootstrap gave false alarms in [5.5]{.C44}% to [7.7]{.C44}% of them, close to the intended 5% but slightly too often.

### 2.4 What was and was not fixed in advance

Three tests in this project had rules fixed in advance: the volunteer surveys, a clean re-test and a test on new wetlands (steps 4, 6 and 7 of Table 1). The estimates in Sections 3.1 to 3.3 did not. They repeat the last of those tests after correcting faults that two independent reviews had found, so the earlier result was known. The list of final estimates was committed before they were computed, and all of them are reported here or in the supplement. They should be read as a corrected description and not as a fresh test.

## 3. Results

### 3.1 Fish-eaters: lower after a dry year, but only under a loose match

With current water matched within 25 points, the ratio for fish-eaters was [0.66]{.C35} ([0.45]{.C35}–[0.98]{.C35}, p = [0.04]{.C35}; Fig. [1](#fig-groups)). Within 10 points it was [0.84]{.C36} ([0.55]{.C36}–[1.26]{.C36}, p = [0.39]{.C36}). The estimate changed between 20 points ([0.65]{.C37}) and 15 points ([0.81]{.C37}) and stayed near [0.81]{.C37} at 5 points, where few wetlands remain (Fig. [2](#fig-checks)a).

The change from 25 to 10 points is larger than chance would readily give (ratio of the two estimates [1.28]{.C48}, [1.08]{.C48}–[1.63]{.C48}). It has two sources that we cannot fully separate. Refilled wetlands held less water when counted, [70]{.C38}% full on average against [77]{.C38}%, so a loose match may leave some effect of present water. But closer matching also drops wetlands. The wetlands that survive the 10-point rule already gave a weaker ratio at 25 points ([0.74]{.C37}, [0.48]{.C37}–[1.12]{.C37}).

Fish-eaters were seen on [43]{.C42}% of refilled visits and [54.5]{.C42}% of comparison visits. After adjustment for place, year and current water the difference was [6]{.C42} percentage points, with an interval from [15]{.C42} points fewer to [2]{.C42} points more.

### 3.2 No sign that it is about fish-eaters

Large waders had almost the same ratio as fish-eaters within 25 points ([0.68]{.C39}, [0.46]{.C39}–[1.00]{.C39}) and the same loss of strength within 10 ([0.85]{.C39}, [0.60]{.C39}–[1.20]{.C39}). We had predicted an increase. Ducks, for which we had also predicted an increase, had a ratio of [0.64]{.C39} ([0.38]{.C39}–[1.06]{.C39}), which closer matching left almost unchanged ([0.66]{.C39}, [0.38]{.C39}–[1.14]{.C39}). Herbivores and shorebirds were below 1 as well, with wide intervals. After adjustment for five groups, none of these differences is significant.

Compared with the average of the other four groups, fish-eaters had a ratio of [0.93]{.C39} ([0.64]{.C39}–[1.36]{.C39}). The estimate gives no indication of a response particular to fish-eaters, though the interval leaves room for a moderate one.

In the new wetlands the ratios within 25 points were lower for fish-eaters ([0.57]{.C40}, [0.36]{.C40}–[0.90]{.C40}), large waders ([0.48]{.C40}, [0.24]{.C40}–[0.95]{.C40}) and ducks ([0.46]{.C40}, [0.23]{.C40}–[0.92]{.C40}). Within 10 points, on [30]{.C38} wetlands, fish-eaters were at [0.71]{.C40} ([0.47]{.C40}–[1.07]{.C40}) and ducks at [0.35]{.C40} ([0.18]{.C40}–[0.68]{.C40}). The duck result is the strongest single contrast among the group estimates. It rests on [35]{.C38} refilled visits, it was one of twenty such estimates, and the volunteer surveys point the other way (Section 3.5), so we treat it as a lead only.

### 3.3 Checks for and against an effect

Several checks weaken the case (Fig. [2](#fig-checks)b). Without pelicans the 25-point ratio was [0.80]{.C41} ([0.60]{.C41}–[1.08]{.C41}). Without 2012 it was [0.80]{.C41} ([0.57]{.C41}–[1.12]{.C41}), and without 2016 it was [0.82]{.C41} ([0.59]{.C41}–[1.15]{.C41}). When wetlands were compared only with others in the same band and year, the ratio was similar but the interval was too wide to be useful ([0.61]{.C41}, [0.19]{.C41}–[1.93]{.C41}).

Others are consistent with one. Every fish-eater estimate from the corrected sample was below 1. Where the wetland had been completely dry, and not just nearly so, the ratio was [0.60]{.C41} ([0.40]{.C41}–[0.91]{.C41}). And in a placebo comparison, using dryness in the October *after* the count, the ratio was [1.12]{.C43} ([0.72]{.C43}–[1.75]{.C43}). A lower count is therefore not simply a feature of the years around a dry spell, although that interval is also wide.

### 3.4 How the estimate changed

Table 1 lists every main estimate in the order it was made (Fig. [3](#fig-sequence)).

| Step | Fish-eater ratio | Outcome |
|---|---|---|
| 1. First models, satellite water history | [0.85]{.C30 .superseded} ([0.51]{.C30 .superseded}–[1.43]{.C30 .superseded}) | Withdrawn. Compared wet lakes with dry ones, and made ducks look [5.6]{.C30 .superseded} times as abundant on refilled lakes |
| 2. Wet lakes only, satellite history | [0.17]{.C30 .superseded} ([0.11]{.C30 .superseded}–[0.26]{.C30 .superseded}) | Withdrawn. Satellite error alone produced a false decline in simulations |
| 3. Observers' water history, 1988–2019 | [0.30]{.C30 .superseded} ([0.20]{.C30 .superseded}–[0.45]{.C30 .superseded}) | Withdrawn with step 5 |
| 4. Volunteer surveys, rules fixed in advance (odds ratios) | Birdata [0.59]{.C10} ([0.43]{.C10}–[0.83]{.C10}); eBird [0.69]{.C10} ([0.46]{.C10}–[1.03]{.C10}) | Not confirmed: Birdata inconclusive, eBird failed |
| 5. Within-lake model, 1988–2019 (first draft) | [0.22]{.C01 .superseded} ([0.11]{.C01 .superseded}–[0.44]{.C01 .superseded}) | Withdrawn. Change in recording, and a model that leaned towards declines |
| 6. Clean re-test, [49]{.C25} lakes, rules fixed in advance | [0.74]{.C25} ([0.45]{.C25}–[1.23]{.C25}) | Not supported (p = [0.28]{.C25}) |
| 7. Sixty wetlands outside the earlier models, rules fixed in advance (second draft) | [0.61]{.C23 .superseded} ([0.44]{.C23 .superseded}–[0.84]{.C23 .superseded}) | Met its rule, but the test was too lenient |
| 8. All wetlands, same method as 7 (second draft) | [0.64]{.C21 .superseded} ([0.49]{.C21 .superseded}–[0.84]{.C21 .superseded}) | Withdrawn as a confirmed effect |
| 9. Corrected, water within 25 points | [0.66]{.C35} ([0.45]{.C35}–[0.98]{.C35}) | Borderline |
| 10. Corrected, water within 10 points | [0.84]{.C36} ([0.55]{.C36}–[1.26]{.C36}) | Unclear |

Table: Every main estimate for fish-eaters, in the order made. Ratios below 1 mean a lower index after a dry year. Samples, scales and methods differ between steps.

*The first draft* reported [78]{.C01 .superseded}% fewer fish-eaters. Nearly all its refilled visits dated from 2008 or later, while its comparison visits reached back to 1988, before dry lakes were recorded. With the refill labels shuffled, the model averaged a ratio of [0.78]{.C34}, where it should have averaged 1. Refilled lakes also held less water when counted.

*The clean re-test* removed those faults and found no supported change. Its plan said that in that case the paper would claim none. We then saw that the observers' own water record allowed a test on many more wetlands, and ran one. That set aside a stopping rule after its result was known. While planning it we also widened the definition of a new wetland, which raised the sample from 20 to 60. This was done before the new estimate was seen.

*The second draft* reported that test as a confirmation. Reviewers found four faults, which we verified. The shuffle test treated each wetland's years as interchangeable. In the simulations of Section 2.3 it raised false alarms in [10.7]{.C44}% to [19.3]{.C44}% of data sets, against an intended 5%. Matching on current water had been applied to comparison visits only, so [21]{.C48} of [187]{.C48} refilled visits had no close match. A slip in a text filter had left out spoonbills and the Caspian tern. And some unsuitable or duplicated sites had been kept. Correcting the sample moved the fish-eater ratio little, from [0.64]{.C45} to [0.66]{.C45}. What changed was the certainty attached to it, and the finding that it depends on how closely water is matched.

### 3.5 Volunteer surveys

The volunteer test used satellite water history and whether a species was reported. Both datasets had ratios below 1 for fish-eaters (Table 1). Neither met the rules we had set, because errors in the satellite history and lasting differences between lakes could produce ratios of that size. Only [21]{.C11} lakes in Birdata and [22]{.C11} in eBird had been surveyed in both states. Ducks were reported *more* often near refilled lakes in both (odds ratios [1.82]{.C47} and [1.91]{.C47}), the opposite of the aerial counts. Supplement S3 gives the details.

## 4. Discussion

We cannot say whether waterbirds use a wetland less in the year after it was dry. The estimates for fish-eaters lean that way throughout, and the placebo does not. But the evidence is borderline when current water is matched loosely, and too weak to support an effect when it is matched closely. It leans on pelicans and on two years, and is no stronger for fish-eaters than for the other groups together. An estimate that passes at one reasonable setting and fails at the next is not a finding.

Nor is this evidence of no effect. With water matched within 10 points, the data are compatible with anything from [45]{.C36}% lower to [26]{.C36}% higher. A decline smaller than about [44]{.C36}% could easily be missed at that width. What the data do speak against, in this index, is the very large decline we first reported.

If there is an effect, its cause is open. We had expected a lack of fish to matter most. That would predict a decline concentrated in fish-eaters, which we did not see. A shift shared by all groups could instead reflect remaining differences in current water or depth, birds that are harder to see over newly flooded plants, a general shortage of food, or birds spread thinly when much of a region floods. Pelicans, darters and cormorants are known to leave surveyed wetlands after rain [@caley2022InferringPopulationTrends]. We measured none of these.

The limits are plain. All the aerial estimates come from one survey, taken once a year. Fullness is an observer's estimate, and its errors may persist between years. A wetland's state between Octobers is unknown, so a "dry year" is one dry October. The count index gives little weight to large gatherings, which may matter most to some species. The corrected estimates followed a long series of analyses of the same data.

### What we would tell others

Four lessons apply to any attempt to find effects of history in long-term counts.

1. **Check when each state began to be recorded.** Here, dry lakes appear in the record only from 2008. A comparison that spans such a change confuses history with era.
2. **Test the test with the real exposure.** Shuffling labels within sites showed that our first model leaned. It did not show that the shuffle test itself was too lenient. Only simulations that kept the actual pattern of floods, and errors shared across regions and years, did that.
3. **Vary the matching width, and match both ways.** One width gave a decline and another gave none. Reporting a single width would have hidden the main uncertainty.
4. **Treat a new sample from the same survey as the same evidence.** Our "confirmation" used new places but shared observers, floods and methods with everything before it. It also came after a planned test had failed.

### What would settle it

More of the same data would help slowly. To detect a [20]{.C36}% decline at the closer match would take roughly [six]{.C36} to seven times as many visits. Direct measurement would be faster. Fish, other prey and birds could be sampled together, several times a year, on wetlands that have just refilled and on neighbours that have stayed wet, with water depth measured and not estimated from the air. That would test whether food differs, whether birds respond to it, and how long any difference lasts.

## Data and code

Aerial counts are public (figshare, doi 10.6084/m9.figshare.11853387.v3). Volunteer records are frozen as a GBIF download (doi 10.15468/dl.cvgj5k). Satellite water data are from Digital Earth Australia. Code, the plans fixed in advance, every check, the reviews and the evidence behind both withdrawn drafts are at https://github.com/BWBrook/nomadic_waterbirds.

## Use of AI

Claude (Anthropic; Opus 5.5 and Opus 5.6) designed and ran the analyses and drafted the text under Barry W. Brook's direction. Codex (OpenAI; Astra 6.3) and Gemini (Google; Neon) independently reviewed the study design and both earlier drafts, and found the main faults in them. They have not reviewed this version. Final scientific review by the human author is pending.

## References
