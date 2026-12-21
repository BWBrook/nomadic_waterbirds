# Decision Memo 027: Wider Wetland Frame And 1987–2025 Hydrology

Date: 2026-12-21. Status: adopted for the next analysis stage; open to
Barry's review, especially point 4.

## Why

Goals 004–020 produced audited hydrology for 11 supports in 5 complexes over
2018–2024. That is too few wetlands for role classification or region-blocked
validation, and too short to overlap the 1983–2019 aerial surveys used for
validation under Decision Memo 026.

## Frame

Source: the Australian Aerial Waterbird Survey Database 1983–2019 (Kingsford,
Porter & Brandis, figshare `10.6084/m9.figshare.11853387.v3`; CC BY 4.0 on
its GBIF copy, download `10.15468/dl.hmuh4g`). The figshare release is used
because it carries wetland IDs, explicit zero-count rows, nests, broods,
wetland area and percent full; the GBIF copy has none of these.

Rule (`scripts/wetland_frame_screen_026.py`):

1. Eastern Australian Waterbird Survey (EAWS) wetlands surveyed in at least
   10 years, plus Murray–Darling Basin (MDB) program wetlands surveyed in at
   least 5. Rivers, creeks, channels and "Unnamed" aggregates are excluded:
   581 wetlands.
2. Matched to a DEA Waterbodies v3 polygon within 1 km: 457.
3. Area-consistent (polygon area within 0.1–10 times the aerial median
   wetland area). This drops gross coordinate errors in the aerial data, such
   as south-coast NSW lakes recorded at longitude 144 instead of 150: 355
   aerial wetlands on 331 waterbodies (`docs/wetland_frame_026.csv`).
4. Bird-model candidates: at least 25 Birdata protocol surveys or EOD
   checklists in 2010–2024 within the waterbody's 1 km-buffer bounding box:
   124 wetlands. The rest still supply regional water context and aerial
   validation.

Citizen-science effort is skewed south and coastal. Of the 124 candidates,
106 lie south of 32°S; only 10 lie north of 28°S. Inland northern wetlands
will rest mainly on aerial data.

## Hydrology route

Each frame waterbody's DEA Waterbodies v3 per-scene series (`pc_wet`,
1986–present, derived from DEA Water Observations) is aggregated to months
for 1987–2025 (`scripts/waterbodies_hydrology_026.py`). Metrics follow
`hydrology_metric_spec.md` where the inputs allow. Regional water
availability is computed from frame peers within 100 and 250 km. The run
takes under a minute (331 waterbodies, 154,908 waterbody-months), compared
with a remote multi-hour job for 924 rows in Goal 019. The monthly table is
regenerable and kept out of Git. `docs/waterbodies_hydrology_026_summary.csv`
is committed.

This reverses the Goal 003 rule that Waterbodies is screening only. What is
lost:

- Waterbodies polygons are open-water extents (Water Observations frequency
  ≥ 10%), not official wetland boundaries. Rarely flooded margins and
  vegetated floodplain are under-represented.
- DEA leaves `pc_wet` blank when a scene is too obscured, so 24% of
  waterbody-months have no valid scene (16% for the smallest quartile,
  25% for the largest). Missing months stay
  missing; seasonal aggregation is the planned remedy.

### Check against the aerial surveys

The September–November maximum proportion wet rank-correlates with the aerial
observers' October percent full: Spearman ρ = 0.56 pooled over 4,997
wetland-years (0.60 for the October mean), and the per-wetland median ρ is
0.61 (`scripts/validate_hydrology_vs_aerial_026.py`,
`docs/hydrology_vs_aerial_026.csv`). There is disagreement at the extremes.
Of 652 aerial "empty" wetland-years, 162 show at least 5% wet. Of 3,593
wetland-years at least half full, 185 show under 5% wet. Wetlands with a
negative per-wetland ρ need a polygon-match review before modelling.

## Open point for Barry: floodplain breeding sites

Macquarie Marshes and Narran Lake do not enter the frame, because their
vegetated floodplains do not match a Waterbodies polygon of the right size.
Several Gwydir subunits enter with almost no citizen-science effort. These
are the colonial-breeding sites that the breeding hypothesis needs.

The recommended hybrid keeps the Goal 019 Water Observations pipeline over
official polygons for a short list of major floodplain breeding complexes
(Macquarie, Narran, Gwydir, Lowbidgee, Paroo, Booligal and similar). Their
window would extend to 1987. This needs remote compute on `deep-server`.
Until decided, the Goal 019/020 tables stay frozen as they are.
