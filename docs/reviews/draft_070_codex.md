# Independent review of the third draft (commit 240eeba): Codex (Astra 6.3), via delegate, read-only. Run 2026-12-22. Output verbatim.

VERDICT: Major revision before human-author review. I independently reconstructed the corrected samples, reproduced the headline coefficients, bootstrap results, correction ladder and simulation table, and ran additional sensitivity checks in memory at commit 240eeba. The symmetric matching and guild aggregation now work as described. Important problems remain in interval construction, calibration, site classification and interpretation. I did not refit the historical R models. The repository remains unchanged.

HEADLINE_SUPPORTED: yes — Unresolved is the right ecological conclusion. I reproduced the adjusted fish-eater index ratios of 0.6636 and 0.8354. The negative direction deserves reporting, but its magnitude and uncertainty depend on matching, sample composition, individual years and dependence assumptions. Neither a reliable drying legacy nor its absence is established. The original 78% decline concerned a different estimand, so the corrected index cannot directly rule out that magnitude of change in expected bird numbers.

## R01

- **severity:** major
- **section:** Methods 2.3, all current intervals, scripts/final_068.py:27–41 and scripts/recheck_067.py:94–103
- **problem:** The zero-effect bootstrap p values reproduce. The reported “95% interval” uses the critical value obtained under zero effect to construct a symmetric interval around the observed coefficient. That is not inversion of the restricted bootstrap test. At the published 10-point endpoints, 0.5548 and 1.2579, I obtained bootstrap p values of 0.0173 and 0.0856 using the original seed and draws. Inverting the test instead gave approximately 0.603–1.365. At 25 points I obtained 0.462–0.981. This changes the quantitative bounds emphasized in the discussion and brief.
- **recommendation:** Invert the restricted bootstrap over candidate coefficients using common random draws, as described by [Roodman et al., section 3.5](https://journals.sagepub.com/doi/10.1177/1536867X19830877). Check coverage at nonzero effects and regenerate all affected intervals, figures and claims.
- **confidence:** high

## R02

- **severity:** major
- **section:** Abstract, Methods 2.3, Supplement S2, lesson 2, scripts/recheck_067.py:169–198 and scripts/fresh_061.py:69–94
- **problem:** “A significance test that raised false alarms two to four times too often” misidentifies the simulation. It uses the corrected 112-wetland design, not the historical 60- or 135-wetland designs, and 299 uncentred shuffles rather than 10,000 centred shuffles. The simulated wild test also omits the final code's plus-one correction. More fundamentally, clipping and rounding the fitted null changes its conditional mean. Integrating over the simulated normal errors gave an expected fitted log coefficient of −0.0522, equivalent to 0.949 on exponentiation, despite no latent refill term. Simulated zero frequencies were about 31%, against 49.6% observed. My independent 5,000-dataset empirical null using the actual historical shuffle gave 7.16% rejection for the fresh sample and 7.86% pooled under independent outcomes. The lesson survives, but the quoted historical rates and calibration claim do not.
- **recommendation:** Distinguish a no-direct-effect ecological simulation from a test-size simulation with a known zero regression coefficient. Run each historical and current procedure on its own design, preserve realistic zero frequencies, use identical p-value conventions and report Monte Carlo uncertainty. Describe the existing 10.7–19.3% as a stress test on the corrected design.
- **confidence:** high

## R03

- **severity:** major
- **section:** Methods 2.2, Results 3.2, manuscript/estimands.md:5, scripts/recheck_067.py:30–49
- **problem:** “Shared no waterbody with, and lay more than 2 km from, any lake in our earlier models” exceeds what the mapping establishes. Missing map matches receive a unique synthetic ID, which automatically passes the shared-waterbody check. Twenty of the 42 new wetlands and 12 of the 30 closer-matched new wetlands lack mapped IDs. Restricting to mapped new wetlands gave fish-eater ratios of 0.740 and 1.200, and duck ratios of 0.612 and 0.716, compared with 0.567/0.708 and 0.463/0.350 respectively. These smaller samples change composition, but the sensitivity is substantial. The filter also retains ID 5347, literally named “Unnamed wetland”.
- **recommendation:** Separate verified distinct waterbodies from survey IDs with unknown polygon membership. Report both subsets and their sensitivities, audit neighbouring named complexes and correct the unnamed-site rule. Explain the completeness requirement and area weighting used when merging parts.
- **confidence:** high

## R04

- **severity:** major
- **section:** Methods 2.2, Supplement S5, scripts/recheck_067.py:45–56
- **problem:** The first nonmissing Percent_full is accepted without checking contradictory records. For ID 9366 in 2017 the zero-count row supplies 0% fullness, while records totalling 78 birds report 1.5 ha surveyed on a 2 ha wetland. ID 6241 in 2014 has a zero-fullness row alongside 16 birds with missing fullness. Both determine retained refill classifications. ID 3039 in 2017 reports zero fullness and 0.5 ha surveyed. Excluding the first two suspect lags and rematching gave 0.674 and 0.860. Excluding all three gave 0.689 and 0.898, with the original 25-point bootstrap p rising to 0.0672.
- **recommendation:** Audit contradictory site-year records before constructing lags. Document how zero-count rows, missing fullness and positive surveyed area are reconciled. Treat unresolved histories as unknown in a transparent sensitivity analysis and qualify “completely dry” accordingly.
- **confidence:** high

## R05

- **severity:** major
- **section:** Results 3.1, lesson 3, C48, scripts/recheck_067.py:152–166 and scripts/update_claims_069.py:56
- **problem:** “The change from 25 to 10 points is larger than chance would readily give (ratio of the two estimates 1.28)” reports the median of 600 exponentially weighted refits. The actual ratio is 0.835381/0.663584 = 1.259. The interval uses a different bootstrap from Methods 2.3. My paired delete-band-year jackknife, repeating the matching after each of 93 deletions, gave an approximate interval of 0.89–1.78. The claim of a reliable difference depends on the uncertainty method. The raw 70% versus 77% fullness gap also overstates within-wetland imbalance. Equal-weight within-wetland mean differences were −0.49 and −0.30 percentage points at the two widths.
- **recommendation:** Report 1.26 as the fitted ratio and identify the separate weighting bootstrap explicitly. Present attenuation descriptively unless the contrast procedure is calibrated. Show within-wetland balance and the changing sample. Replace “One width gave a decline and another gave none” with the actual two estimates and their uncertainty.
- **confidence:** high

## R06

- **severity:** major
- **section:** Methods 2.3, Results 3.3, Supplement S5, lesson 4, scripts/final_068.py:44–51,90–91
- **problem:** The within-band-year coefficient correctly includes band-by-year effects, but its uncertainty simultaneously switches to 2-degree spatial squares. The paper's general description of band-year bootstrapping conceals that change. The same expanded model with band-year clustering gave 0.607 (0.384–0.960), compared with the reported square-cluster interval 0.191–1.934. Only 35 of 93 band-years contain both exposure states. The main bootstrap splits repeated wetlands across years. Enumerating the year-level sign patterns instead gave a 25-point p value of 0.129, an exploratory sensitivity with only eleven years. Lesson 4 is directionally right, although “the same evidence” discounts genuinely new observations. Ninety of 123 new visits share a band-year with an earlier-frame visit.
- **recommendation:** Separate the fixed-effect and clustering changes in a small crossed sensitivity table. Report cluster counts and dependence assumptions, including repeated wetlands and shared flood years. Describe new sites as additional but dependent evidence, without claiming independent confirmation.
- **confidence:** high

## R07

- **severity:** major
- **section:** Results 3.3, brief figure caption, manuscript/estimands.md:6, scripts/recheck_067.py:56–59 and scripts/final_068.py:92–93
- **problem:** “A lower count is therefore not simply a feature of the years around a dry spell” does not follow from the placebo. The future-dry comparison uses 74 wetlands, only 51 shared with the main sample, and requires three successive observed years. The actual previous October was dry on 12/89 future-dry visits and 33/145 future-wet visits. It can still affect present counts, contrary to “Last year's dryness cannot act here.” Adding previous-water categories to the placebo model moved its ratio from 1.123 to 0.961. Its wide interval cannot exclude substantial negative associations.
- **recommendation:** Say that future dryness cannot cause an earlier count, while shared hydrology and previous dryness can associate them. Report the observed placebo as inconclusive. If a temporal asymmetry claim is retained, compare lag and lead on common support with both included and test their difference directly.
- **confidence:** high

## R08

- **severity:** major
- **section:** Abstract, Methods 2.3, Supplement S5:86, brief:15–25, scripts/fresh_061.py:49–51 and scripts/final_068.py:67–74,88–89
- **problem:** “Ratios of log(1 + count)” is mathematically wrong. The estimate is an exponentiated adjusted difference in log(1 + count), interpretable as a shifted geometric-mean index ratio. The brief is readable, but “Part of that gap reflects differences in place, year and water. After allowing for those, a measure of bird counts was about 34% lower” moves from detection frequency to a different outcome. Its caption then says “fewer fish-eating birds”. The adjusted detection difference was −6.2 percentage points, with an interval spanning zero. Also, the opening comparison with a wetland that “has held water for years” is unobserved. Fifty-nine of 244 comparison visits followed a refill just one October earlier.
- **recommendation:** Define the index accurately and describe the two current-water regressors as a log-fullness spline with a knot at 50%. Give the brief the adjusted detection result in plain language, then introduce the separate count index and explain why large flocks receive less weight. Use “lower count index” in the caption and specify that history consists of October snapshots.
- **confidence:** high

## R09

- **severity:** major
- **section:** Methods 2.4, Results 3.4, Supplement S1 and S3, scripts/update_claims_069.py:54–56
- **problem:** The disclosure of the failed clean test, subsequent change of decision rule and expansion from 20 to 60 sites is substantially fair. Git supports prospective ordering of stages 060 and 061. However, “Three tests in this project had rules fixed in advance” overlooks the recovery trend test committed at c92e5bc before its results at 7ef13f8, also identified in C08. Conversely, C47 labels the Birdata no-error simulation pre-specified despite docs/cs_replication_044.md:74–77 identifying it as added later. The history also obscures the original six-dry-month versus ten-wet-month exposure, the change from species-level negative-binomial counts to shifted guild totals, and the second draft's additional large-wader claim.
- **recommendation:** Distinguish the three prospective refill comparisons from the separately planned recovery test. Label the no-error simulation exploratory, retain the original volunteer verdicts and explain their withdrawn benchmark. Add exposure and response scale to the chronology, and explicitly withdraw the former large-wader claim. Make clear that stage 060 prohibited making the unsupported claim, rather than prohibiting all further research.
- **confidence:** high

## R10

- **severity:** major
- **section:** Methods 2.4, Supplement S4–S5, scripts/final_068.py:69–77 and scripts/update_claims_069.py:45–48
- **problem:** “All of them are reported here or in the supplement” and “Every current estimate” are false. Six fitted contrasts are missing from S5, including the two blank new-sample fish-eater-versus-others cells (results.csv:19,25) and four large-wader widths (:27,29,31,33). S4 now fulfils the five-group, two-estimator commitment, but omits the planned specificity result (1.008, p=0.967, results.csv:146) and regional bootstrap intervals promised in plan_clean_060.md:37. The latter give 0.38–1.39 for fish-eaters. The discussion's “is no stronger for fish-eaters” also mistakes inconclusive contrasts for equivalence.
- **recommendation:** Fill the six missing fitted contrasts and report the historical specificity and regional checks, or narrow the completeness claims and explicitly index the omitted results. Give the clean fish-eater Holm p of 1.00 alongside its raw 0.28. Say that a stronger fish-eater response could not be established.
- **confidence:** high

## R11

- **severity:** minor
- **section:** Abstract, Results 3.4, Discussion lessons 1–3, scripts/final_068.py:82–83
- **problem:** “Here, dry lakes appear in the record only from 2008” is true for the 224-lake frame, not the entire release. I found eleven EAWS site-years with 0% fullness before 2008 outside that frame. The recording discontinuity is compelling, but its cause remains unknown. The first model's reported 0.78 and 0.63 shuffle averages are geometric means, as implemented in scripts/paper_evidence_064.py:51–53. Finally, “Every fish-eater estimate from the corrected sample was below 1” depends on which checks were listed. Repeating the year exclusions at ten points gave 1.040 without 2012 and 1.034 without 2016, and excluding pelicans gave 0.978.
- **recommendation:** Keep lesson 1 explicitly scoped to the audited frame and describe the observed discontinuity without assigning its cause. Label the shuffle summaries geometric means. Retain lessons 2 and 3 with the calibration and matching qualifications above, and show the closer-match exclusions as exploratory checks or restrict the universal wording to the reported analyses.
- **confidence:** high

## R12

- **severity:** minor
- **section:** Discussion:102,119, brief:46, C36, scripts/update_claims_069.py:44
- **problem:** “Six to seven times as many visits” and the 44% detectable decline are hard-coded in the claims generator. I recovered them approximately from a normal approximation to the interval width, but the calculation assumes information grows proportionally with visits. Dependence, the number of distinct flood events and the need to observe both states make that assumption consequential. “Direct measurement would be faster” has no demonstrated time comparison. The statement that pelicans, darters and cormorants “are known to leave surveyed wetlands after rain” also strengthens [Caley et al.'s model-based dispersal inference](https://link.springer.com/article/10.1007/s10651-021-00510-7).
- **recommendation:** Label the power figures illustrative, show the calculation and assumptions, and update them after correcting the intervals. Express the requirement in independent information or simulate added survey years and events. Present direct prey and depth measurements as a more informative design whose speed and ability to establish mechanism remain uncertain. Attribute the dispersal interpretation to modelling.
- **confidence:** high
