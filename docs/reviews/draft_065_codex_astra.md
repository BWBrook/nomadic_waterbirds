# Independent review of the second draft (commit b0353f4): Codex (Astra 6.3), via codex-delegate, read-only, web search on. Run 2026-12-22. Output verbatim.

VERDICT: Major revision. The second draft is substantially stronger. I independently reconstructed the samples and reproduced the headline coefficients, shuffle p values and intervals at b0353f4. The negative association deserves reporting. The claimed percentage reduction in bird numbers and the strength of confirmation exceed the evidence. I also found a species-selection bug that materially affects the large-wader result. All additional calculations were read-only, exploratory referee checks. I made no repository changes.

HEADLINE_SUPPORTED: partly — The negative association is reproducible. I recovered 0.6103 on the 60 new survey IDs and 0.6356 across 135, with the reported nominal shuffle results. The evidence does not justify headlining a confirmed 36% reduction in bird numbers. The estimand is a shifted-count index, the shuffle test is miscalibrated, and tighter symmetric water matching substantially attenuates the association. Omitting 2016 or pelicans also weakens the pooled result. Retain the directional finding and present 0.64 as a model-dependent descriptive estimate.

## R01

- **severity:** critical
- **section:** Abstract, Methods 2.3, Results 3.1, brief, Figure 1 and manuscript/estimands.md:3
- **problem:** “Equivalent to about 36% fewer birds at a typical wetland” misstates the estimand. scripts/fresh_061.py:49–64,76–90 estimates a common adjusted contrast in log(1 + count), with unequal wetland weights. Exponentiating gives a ratio of geometric means of shifted counts. It does not give the proportional change in expected counts or the median wetland's proportional change. This matters when 57% of refilled visits have zero fish-eaters. My refits with offsets of 0.5, 1 and 2 gave ratios of 0.603, 0.636 and 0.669. The median raw count was zero in both states in the new sample.
- **recommendation:** Lead with a lower aerial count index after a dry or nearly dry October. Define the 36% explicitly as a difference in that index throughout, including the figure axis. Give the unadjusted 43% versus 56% detection frequencies as an accessible complementary result. A percentage claim about bird numbers requires an estimator targeting expected counts.
- **confidence:** high

## R02

- **severity:** critical
- **section:** Methods 2.3, Results 3.1 and the confirmation rule
- **problem:** The shuffle reference distribution permits physically impossible histories. scripts/clean_060.py:90–91 and scripts/fresh_061.py:32–40,71–77 shuffle labels independently within wetlands after selecting visits using their actual histories. Every retained visit is at least 10% full. A retained visit immediately following another retained visit therefore cannot be labelled refilled. I found 60 such forced comparison observations in the new sample and 171 overall. The median shuffle assigned 23 and 57 of them, respectively, to refilled. Moreover, 29 of the 60 new wetlands have just two observations. Year effects and water regressors do not restore exchangeability or preserve the matching rule.
- **recommendation:** Withdraw the claim that p=0.003 establishes confirmation. Keep observed histories fixed for inference and use a justified sampling model or restricted residual bootstrap that preserves within-wetland dependence and shared hydrological events. Demonstrate calibration on the actual design before applying the decision rules again.
- **confidence:** high

## R03

- **severity:** major
- **section:** Methods 2.3, reported 95% intervals and brief “How sure are we?”
- **problem:** “So it does not lean towards a decline” establishes much less than the brief's claim that the method “could find nothing when there was nothing to find.” scripts/fresh_061.py:78–79 checks exp(mean log coefficient). Lines 89–94 construct a plug-in interval by removing the fitted effect once, then shuffling. This is not inversion of the stated test. The observed residualised exposure sum of squares was 29.74 versus a shuffle median of 36.19 in the new sample and 74.80 versus 93.79 overall. In 5,000 null datasets per sample, independently drawing log counts with replacement from each sample's observed distribution while holding the design fixed, I obtained rejection rates of 7.9% and 8.2% and interval coverage of 91.6% and 91.5%. Even this simple independent null fails nominal calibration.
- **recommendation:** Replace the interval procedure with one calibrated for the actual design. Report null rejection and coverage rates, alongside the mean, under independent errors and realistic dependence and zero-count scenarios. The independent diagnostic used NumPy seed 2061 with the published 10,000 shuffles. Remove the unqualified 95% and “plausible range” language meanwhile.
- **confidence:** high

## R04

- **severity:** major
- **section:** Results 3.3 and docs/fresh_result_061.md:5–16
- **problem:** The regional check is reassuring about the point estimate, but insufficient for uncertainty. scripts/fresh_check_062.py:31–42 fits band-by-year effects for the 0.63 coefficient and still uses the invalid within-wetland shuffle for p=0.002. Its separate exponential-weight bootstrap uses X rather than Xb and independently weights band-years, splitting each wetland's serial record. The reported bootstrap interval of 0.50–0.87 therefore belongs to the original estimator. As an exploratory stress test, applying a delete-year jackknife to the actual 11 leave-year-out fits in scripts/robust_063.py:73–75 gave approximate t10 intervals of 0.32–1.15 new and 0.35–1.15 pooled. Those are themselves uncertain with eleven years, but demonstrate meaningful dependence on the uncertainty calculation.
- **recommendation:** Distinguish the two regional checks explicitly. Report wetland and event or year sensitivity side by side, including the 0.80 pooled estimate when 2012 is omitted. Assess small-cluster inference allowing for repeated wetlands and shared flood events. Report that the existing band-year bootstrap also includes 1 for large waders (0.62–1.01).
- **confidence:** high

## R05

- **severity:** major
- **section:** Methods 2.2, Results 3.3, Supplement S3 and Figure 2b
- **problem:** “When current water had to match within 10 points” is inaccurate. scripts/fresh_061.py:37–40 retains every refilled visit once a wetland qualifies. scripts/robust_063.py:49–54 repeats this one-sided restriction. I found 21 of 187 pooled refills without a comparison within 25 points, and 23 of 154 without one within 10 points in the tighter check. Some gaps reach 90 points in that check. Requiring support in both directions gave pooled ratios of 0.657 at 25 points, 0.816 at 10 points and 0.944 at exact fullness (57 wetlands). The corresponding new-sample results were 0.628, 0.737 and 0.893. The changing samples preclude attributing all attenuation to water imbalance.
- **recommendation:** Show the fullness distributions and unsupported observations. Report symmetric matching alongside the frozen analysis, separating the effect of changing wetlands from changing visits. Rebuild eligibility after each restriction. For example, removing 2016 currently leaves 14 pooled comparison visits without a remaining refill match within 25 points.
- **confidence:** high

## R06

- **severity:** major
- **section:** Methods 2.4, Table 1, Supplement S1 and docs/plan_clean_060.md:44–54
- **problem:** The prospective ordering is genuine. Git shows b30d78c as the direct parent of 4ba9d3e, and the remote-tracking reflog records the plan push first. The analysis script was unchanged. But stage 060 explicitly promised “Otherwise the paper makes no such claim.” It failed its five-guild Holm rule. Stage 061 then changed the sample, dropped satellite corroboration and made fish-eaters alone primary. Calling stage 060 simply “a smaller re-test” obscures that change of decision rule and design. Its reported 0.28 is the unadjusted p value, with Holm p=1.00. The new fish-eater result also passes its nominal five-guild adjustment (0.0132), so changing multiplicity alone did not create the result.
- **recommendation:** Explicitly acknowledge superseding the stage 060 stopping rule after seeing its result. Describe stage 061 as a prospectively specified extension following an unsuccessful re-test. Include the 060 secondary total-count result of 0.32, p=0.16, and the promised five-group results or a direct supplementary table reference. Reserve independent confirmation for genuinely independent evidence.
- **confidence:** high

## R07

- **severity:** major
- **section:** Abstract, Methods 2.2, Supplement S1:18 and brief:21–27
- **problem:** “Wetlands we had not analysed before” and especially “ones we had not looked at before” are too broad. I found zero exact wetland-ID overlap with the 233 aerial IDs making up the earlier 224 mapped units. However, 40 of the 60 were previously screened with bird totals, and five (48, 1257, 1451, 9383, 11857) were already in the earlier 031 bird and hydrology tables. See scripts/wetland_frame_screen_026.py:53–60 and scripts/aerial_table_031.py:59–70,153–185. Some new and old IDs also describe neighbouring parts of named complexes. I found no evidence of reuse in the earlier 224-unit fitted models. Excluding the five previously tabulated IDs gave 0.58. The original 20 unscreened IDs gave 0.76, with very limited information.
- **recommendation:** Define these as 60 survey IDs outside the previous modelling frame. Give the 20-to-60 expansion and previous tabulation in the main methods, and explain that the choice preceded the new fitted estimate. Audit shared wetland complexes beyond centroid proximity. Retain the reassuring 57-site distance check and distinguish new sites from new survey years or independent sampling.
- **confidence:** high

## R08

- **severity:** major
- **section:** Methods 2.1–2.2 and scripts/fresh_061.py:23–35
- **problem:** Stable coordinates alone do not guarantee comparable wetland area. Twelve of the 135 IDs have no recorded Wetland_Area, including nine new IDs. For example, ID 3040 is recorded as 100% full with survey areas of 5, 262.5 and 4 ha in successive retained years. ID 7820 has 100% readings for 100 and 271 ha. These are problematic for “the same wetland, at similar current water.” The [survey description](https://www.nature.com/articles/s41597-020-0512-9) distinguishes mapped high-water marks from area estimates on unmapped wetlands. Removing missing-area IDs gave 0.71 new and 0.65 pooled in my check.
- **recommendation:** Audit area consistency for the retained IDs and distinguish percentage fullness from absolute inundated area. Report the known-area sensitivity and explain why the current coordinate and name filters are sufficient for the retained units, or narrow the interpretation accordingly.
- **confidence:** high

## R09

- **severity:** major
- **section:** Methods 2.1, Results 3.2, brief:23 and guild construction
- **problem:** I found a reproducible species-selection error. scripts/aerial_table_031.py:49,157–166 uses “sp.” as an unescaped regular expression. It matches the “spi” in Caspian tern and “spo” in both spoonbill names. Escaping the dot changes the qualifying species list from 36 to 39. All three pass the 100-unit-year threshold. scripts/fresh_061.py:41–45 inherits the truncated concordance. Thus “Large waders, such as ibis, spoonbills and herons, were also fewer” names two species excluded from the analysis. In an in-memory correction, the pooled fish-eater ratio barely changed (0.6356 to 0.6365), but the large-wader ratio changed from 0.7605 to 0.6806.
- **recommendation:** Use literal or explicitly bounded non-species labels, add a regression test for these three names and rebuild the concordance. Preserve the original frozen results and distinguish corrected analyses. Recalculate affected guild contrasts, sensitivities and figures, documenting the implications for the historical volunteer species list.
- **confidence:** high

## R10

- **severity:** major
- **section:** Abstract, Results 3.1, title and brief:17
- **problem:** “Pelicans contributed most of the decline” and “Pelicans account for most of the drop” lack a defined decomposition. The log of one plus a guild sum is non-additive across species. Removing pelicans reduces the absolute fitted log contrast by about 41% pooled and 23% in the new sample. The latter still gives 0.68 (0.50–0.92) without pelicans. Pelicans account for approximately 55% of the unadjusted pooled difference in arithmetic means, a different quantity. Also, “The other species had ratios between 0.84 and 0.99” silently excludes great crested grebe under scripts/robust_063.py:66–68.
- **recommendation:** Say that pelicans had the strongest estimated individual decline and their exclusion attenuated the pooled association. State the ten-positive-visit species threshold and identify the omitted grebe. If retaining a majority contribution claim, specify and calculate the relevant decomposition and its uncertainty.
- **confidence:** high

## R11

- **severity:** major
- **section:** Results 3.2, Discussion and brief:23
- **problem:** “The decline is therefore not specific to fish-eating birds” draws too much from a non-significant difference test. The estimated ratio relative to the other four groups is 0.79, p=0.13. This leaves meaningful differences unresolved. Likewise, “ducks did not rise” and “Neither happened” turn an inconclusive estimate of 0.78 (0.53–1.13) into evidence excluding an increase. The large-wader reversal is important, although its adjusted evidence is sensitive to the uncertainty method and species list.
- **recommendation:** State that the predicted increases were unsupported, the large-wader estimate went in the opposite direction, and the analysis could not establish whether the fish-eater association was stronger than the other groups' average. Give an interval for the between-group contrast before discussing specificity.
- **confidence:** high

## R12

- **severity:** major
- **section:** Abstract, Table 1, Supplement S1 and withdrawn analyses
- **problem:** “Most of the difference came from a change in how the survey recorded dry wetlands and from a model that tended to find declines” assigns causes without a decomposition. The 0/2,007 versus 532/1,872 dry-reading discontinuity is real in the 224-lake frame. Its cause is unknown. The brief generalises it to the survey. The old and new analyses also change response scale, sample, controls and weighting. Table 1 conceals the change from the original six-dry-month versus ten-wet-month satellite contrast to October snapshots. Supplement S1 says prediction improved slightly for unseen places “and not for later years,” understating the negative forward score of −0.0519 with an interval below zero in the no-trend model (C13).
- **recommendation:** Describe the withdrawal as the result of several unresolved biases and changes of estimand. Restrict the dry-recording observation to the examined frame. Give the earlier exposure definitions, acknowledge the matched-pair result already known before stage 060, and state plainly that the earlier model predicted later years worse without trends. Clarify that predictive performance of stage 061 has not been established.
- **confidence:** high

## R13

- **severity:** minor
- **section:** Table 1 and Supplement S2
- **problem:** The Birdata inconclusive and eBird failure verdicts correctly follow the original rules, but the account omits informative pre-specified checks. docs/cs_replication_044.md:17–30 gives overlap odds ratios of 0.49 and 0.44, dominant-lake exclusions of 0.54 and 0.63, and duck odds ratios of 1.82 and 1.91. “Most influential lake” is inaccurate because the exclusion was selected by the number of refilled surveys. Only 21 and 22 lakes were seen in both states. The historical eBird failure concerns an older occurrence benchmark of 0.44, so it cannot reject the present 0.64 count index.
- **recommendation:** Include the short pre-specified secondary-results table, the both-state lake counts and the Birdata no-added-error result of 0.73. Keep both original verdicts and distinguish the historical benchmark from the current estimand. Correct the lake-selection description and identify the exploratory within-lake volunteer estimates.
- **confidence:** high

## R14

- **severity:** major
- **section:** Public brief, especially lines 9–29 and 39
- **problem:** The brief is readable and the revised figure is easier to follow. “Fairly sure there is a drop in this survey” and “The plausible range is 16% to 51% fewer” nevertheless conceal the uncertainty about calibration, overlap and the count scale. The opening comparison with a wetland “that never dried” implies continuous histories. In fact, 41 of 187 refilled visits followed a nonzero fullness reading and 79 comparison visits immediately followed an included refill. “The year after a wetland refills” also shifts the timing by a year relative to what was observed.
- **recommendation:** Use plain language such as “Fish-eaters were recorded on 43% of visits after a dry or nearly dry October, compared with 56% after an October when the wetland was at least half full. Adjusting for place, year and current water also suggested lower counts, although the size of the difference is uncertain.” Explain that closer matching weakened the pattern and that neither continuous inundation, recovery time nor habitat capacity was measured.
- **confidence:** high
