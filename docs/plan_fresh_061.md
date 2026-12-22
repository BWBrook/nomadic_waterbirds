# Plan: The Refill Effect On Wetlands Never Analysed Before (Stage 061)

Date: 2026-12-22. Pushed before any real estimate from this sample was seen. The
clean test (stage 060) had already found no supported drop: fish-eaters 0.74
(0.45-1.23), p = 0.28, on 49 lakes.

## Why a new sample

The earlier work kept only 224 lakes that matched a satellite map and had ten or
more survey years. The observers' own water record needs neither. Birds on the
remaining wetlands have never been related to water history in this project.

**Definitions changed while planning, without seeing results.** "Never analysed"
first also excluded wetlands that had only been screened for a map match. That
left 20 wetlands, so the line was moved to the 224 lakes used in models. The
sizes below and the behaviour on shuffled histories were known when this was
written.

## Samples (`scripts/fresh_061.py`)

Counts from 2009-2019. Rivers, creeks, channels and irrigation, and records whose
location shifts by more than 0.02 degrees, are dropped by name and position.
Water now at least 10% full. *Refilled*: at most 5% full the previous October.
*Comparison*: at least 50% full. Only wetlands seen in both states, with current
fullness within 25 points.

| | Wetlands | Refilled visits | Comparison visits | Smallest fish-eater ratio change detectable with about 80% power |
| --- | ---: | ---: | ---: | ---: |
| **Fresh** | 60 | 82 | 99 | 0.62 |
| All, including lakes analysed before | 135 | 187 | 281 | 0.68 |

## Method

Least squares on log(1 + total count of the group), with an effect for every
wetland and year, and current fullness. 10,000 shuffles of the refill label within
wetlands give p values and intervals. On shuffled histories the average ratio is
0.99 to 1.00.

## Rules

1. **Primary, fresh sample, fish-eaters only.** The drop is confirmed if the ratio is
   below 1 with p below 0.05. It is not confirmed otherwise.
2. **All five groups, full sample.** A change in any group is claimed only if its
   Holm-adjusted p value is below 0.05 and its fresh-sample ratio is on the same
   side of 1.
3. If neither holds, the paper reports that no effect of the previous year's
   dryness was detected, with the pooled interval as the bound on what could have
   been missed. No further subsets will be searched for a fish-eater effect.
