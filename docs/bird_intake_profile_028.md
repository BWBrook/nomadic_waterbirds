# Bird Data Intake Profile (first pass)

Date: 2026-12-21. Source: GBIF download `10.15468/dl.cvgj5k` (1,049,415
records; Birdata and EOD eBird within circles around the 331 frame
waterbodies; see `docs/gbif_downloads_026_manifest.json`). The figures below
are a first profile, before records are assigned to waterbody polygons.

| | Birdata | EOD eBird |
| --- | ---: | ---: |
| Records | 334,897 | 714,518 |
| Surveys / checklists (`eventID`) | 18,365 | 42,098 |
| Years | 1998–2026 | 1939–2025 |
| Median list length (species) | 14 | 14 |
| Lists with one species | 5.3% | 11.4% |
| Lists with fewer than 5 species | 13% | 22% |
| Records without a count | 54% | 18% |
| Records spatially generalised | 2,382 | 0 |

Birdata protocol surveys: 500 m area search 6,452; 2-ha 20-minute 5,284;
5 km area search 1,773. Non-protocol: incidental 2,991, fixed route 897,
bird list 366, 2-ha non-20-minute 304, 5-minute point 298. Observer counts
are present (`samplingEffort`) for 97% of Birdata records.

## Consequences

- **EOD includes incomplete or targeted checklists.** One list in nine names
  a single species, so EOD cannot be treated as complete lists. As planned in
  Memo 026, it enters as reporting-rate data with list length as effort, and
  with a minimum list length to be fixed by a sensitivity analysis (for
  example, 5 or 10 species).
- **Birdata counts are partial.** Over half of Birdata records have no count.
  Birdata therefore carries detection/non-detection, and relative abundance
  comes mainly from EOD counts and the aerial surveys.
- **Sensitive records.** 2,382 Birdata records are spatially generalised.
  They are excluded from wetland assignment and listed by species at intake.
- **Volume.** About 13,500 Birdata protocol surveys and 42,000 EOD
  checklists fall near the frame. EOD effort has risen steeply (2,139
  checklists in 2020, 6,630 in 2025), so year and effort must be modelled
  explicitly.

Next: assign events to waterbody and floodplain polygons (with a distance
rule for area searches), deduplicate between Birdata and EOD, and build the
event × species detection matrix joined to month-level hydrology.
