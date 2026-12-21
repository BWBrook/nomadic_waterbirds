# Decision Memo 026: Bird Data From Open Public Sources Only

Date: 2026-12-21. Decided by Barry Brook; supersedes the eBird Basic Dataset
request route of Goals 022–023.

## Decision

The project will be reproducible from openly downloadable public data alone.
It will not use gated requests, data-sharing agreements or special
permissions. The eBird Basic Dataset (EBD) request prepared in Goal 023 was
never submitted and is withdrawn. Its files remain as provenance only.

## Bird data streams

All three streams are published on GBIF and can be frozen as DOI-stamped GBIF
occurrence downloads. Fields and counts below were checked against the GBIF
API on 2026-12-21.

| Stream | GBIF dataset | Licence | Role |
| --- | --- | --- | --- |
| BirdLife Australia, Birdata | `4bf1cca8-832c-4891-9e17-7e7a65b7cc81` | CC BY-NC 4.0 | Primary occurrence stream. Protocol surveys (2-ha 20-min, 500 m area, 5 km area) record all species, so missing species are non-detections. |
| EOD – eBird Observation Dataset | `4fa7b334-ce0d-4e88-aaae-2e0c138d049e` | CC BY 4.0 | Secondary, higher-volume reporting-rate stream. |
| Australian Waterbird Surveys (1983–2018) | `dc269b2f-de33-4c46-9b42-1954d723de0d` | CC BY 4.0 | Independent validation and long-run hindcast (Kingsford et al. 2020, *Sci Data* 7:172). |

ALA remains taxonomy and context only. The Murray–Darling Basin waterbird
survey dataset on GBIF (`0a6a9256-…`, 2014–2015 only) is a minor supplement to
the aerial surveys.

### What each stream carries

- **Birdata:** `eventID` (survey), `samplingProtocol`, `samplingEffort`
  (observer count), counts, coordinates with uncertainty. Protocol counts for
  2018–2024 (all Australia): 500 m area 2.41M records, 2-ha 20-min 1.69M,
  incidental 0.79M, 5 km area 0.55M. Use protocol surveys only; incidental
  records and bird lists are excluded from non-detection inference.
- **EOD:** `eventID` (eBird checklist ID), `recordedBy` (observer ID),
  `locality` (location ID), `eventDate`, `eventTime`, `individualCount`.
  It lacks duration, distance, protocol, number of observers and the
  all-species-reported flag. EOD is refreshed annually.
- **Aerial surveys:** annual October counts by named wetland, coordinates,
  `organismQuantity`. Breeding status is described in the dataset but was not
  present in the GBIF records sampled; check the *Sci Data* release before
  planning a breeding layer.

## Design consequences

1. **Observation model.** Birdata protocol surveys carry the detection or
   non-detection model. EOD is modelled as reporting-rate data: list length
   as the effort proxy, an observer random effect, a minimum list-length
   threshold, and time of day. Reaction curves from the two streams must be
   compared, and a disagreement between them is a reportable result. Whether EOD
   includes incomplete checklists is undocumented and must be tested at
   intake (for example, from the distribution of list lengths per location).
2. **Duplicates.** Some Birdata surveys may also be entered into eBird.
   Deduplicate across streams by observer, date, time and location before
   any joint model.
3. **Wetland set.** Over 2018–2024, rough bounding boxes around the five
   current complexes hold 18 (Narran) to more than 1,000 (Kerang) EOD
   checklists and 71–822 Birdata surveys. That is too thin per support-month
   for role classification or region-blocked validation. The wetland set
   must widen. Aerial-survey wetlands are the preferred frame because they
   provide validation.
4. **Time window.** The aerial surveys run 1983–2018 and DEA Water
   Observations begin in 1987. The hydrology window extends to
   1987–2024 so the aerial validation overlaps it and the hindcast spans the
   Millennium Drought and the 2010–2012 floods.
5. **Licensing.** Birdata is non-commercial. Derived tables built from it are
   shared under CC BY-NC 4.0 in a separately licensed location, not under the
   repository's CC BY-SA 4.0 content licence.
6. **Sensitive species.** Both citizen-science streams obscure sensitive
   records. Taxa affected (for example Australasian Bittern, Australian
   Painted-snipe) are excluded from reaction-norm inference or reported as
   coverage only.
7. **Reproducibility.** Every bird input is a GBIF download with a DOI,
   recorded in a manifest with its query, date and checksum. GBIF
   credentials are read from the environment and never committed.

## Superseded material

Goals 022–023 files (`ebird_request_text_023.md`, the submission checklist,
the intake plan and QA contract) are retained as history. The QA contract's
checks on effort, duplicates, support assignment and sensitive records carry
over to the GBIF streams where the fields exist.
