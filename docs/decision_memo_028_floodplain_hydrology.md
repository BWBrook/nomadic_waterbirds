# Decision Memo 028: Floodplain Breeding-Complex Hydrology, 1987–2025

Date: 2026-12-21. Barry approved running this on Nectar at 3XL.

## What was run

Seventeen supports were chosen by aerial-survey breeding records (nests and
broods, 1983–2019). Their definitions are in
`docs/floodplain_supports_027.csv`, built by
`scripts/floodplain_supports_027.py`.

- Twelve Ramsar sites use their official DCCEEW polygons: Macquarie
  Marshes, Narran Lake, Gwydir, Kerang, Currawinya, Barmah Forest, NSW
  Central Murray State Forests, Paroo River, Coorong and Lower Lakes,
  Hattah-Kulkyne, Riverland, and Fivebough-Tuckerbil.
- Five major breeding complexes have no Ramsar boundary: Lowbidgee,
  Booligal, Lake Cowal, Lake Brewster and Paroo Overflow. For each, the
  support is the convex hull of its aerial-survey points, buffered by 3 km,
  after dropping points more than 60 km from the complex median. These
  hulls include dry land, so wet area in m² is their primary metric.

`scripts/floodplain_hydrology_027.py` replaces the Goal 004–019 chain with
about 250 lines. It uses the same pixel rules, scene-selection policy and
quality classes. On Kerang for September–December 2022 it reproduces the
audited Goal 019 rows exactly: scene counts, pixel counts, proportion wet,
wet area and quality class. The full run covered 7,956 support-months and
took 308 s on Nectar `c3.3xlarge`. No scene read failed. The monthly table is
ignored in Git and stored at
`nectar:/data/share/nomadic_waterbirds/floodplain_027/`. The summary is
`docs/floodplain_hydrology_027_summary.csv`.

## What the series show

The annual maximum wet area follows the known episodes. Wet area is low
through the Millennium Drought (2003–2008) and high in 2010–2012, 2016 and
2022. In 2022, Lowbidgee and Booligal each reached about 750 km².

## Known limitation: water under vegetation

Water Observations detects open water. The Macquarie Marshes series peaks at
54 km² in 1990 and only about 5 km² in 2010, although its reed beds and
lignum were extensively flooded then. Gwydir shows the same pattern, and
NSW Central Murray Forests (river red gum) fails the quality rule in
223 of 468 months. For these vegetated sites, wetness is a lower bound and
an index of open water, not an inundation extent.

One remedy is to add a vegetated-inundation signal, such as the DEA
Wetlands Insight Tool approach of combining Water Observations, Tasselled Cap
wetness and Fractional Cover. That is a separate, larger task. It is worth
doing only if the breeding analysis is weak without it. The aerial
surveys' own wetland area and percent full provide an independent check
on that question.
