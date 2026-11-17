# Attribution

This repository is a shelf: a Streamlit index of the Celnic open-data
demonstrators. It is **not** an official publication of any agency named
on it, and no agency has endorsed it.

The demonstrators it links to are built on open data that has been
**modified** (downloaded, staged, transformed, and in places mixed with
synthetic records) — treat every figure in them as untrusted
demonstration output.

## How the licences on this shelf were checked

Every dataset behind every book was checked twice. First from each build's own
records; then, on 30 August 2026, **online against the publisher's own page,
catalogue record or item metadata** — dataset by dataset, not agency by agency.

That distinction is the whole point. A licence is a property of a dataset, not
of the ministry that published it: the same agency will publish CC BY 4.0
statistics, CC BY 3.0 NZ releases and all-rights-reserved reports from one
domain. Checking per agency looks like diligence and is not.

Each manifest records, per dataset, the licence, **where it was read from**, and
how strong that evidence is:

| Basis | Meaning |
|---|---|
| `dataset_page` | read from that dataset's own page, catalogue record or item metadata |
| `agency_record` | only an agency-wide statement was found — flagged, not treated as confirmed |
| `unverified` | no licence could be established — recorded as such, never guessed |

**`unverified` is a result, not a blank.** Where a publisher's site could not be
read, or states no licence, the manifest says so. Nothing is inferred from an
agency's general position, and no default is ever supplied — an assumed licence
that reads like a checked one is worse than an admitted gap.

## What the check changed

It found real errors, in both directions:

- **CC BY 4.0 was asserted on 17 datasets in one build and was correct on 4.**
  The rest are CC BY 3.0 NZ — a different licence with a different attribution
  URL.
- **A licence can go stale.** MSD moved from CC BY 3.0 NZ to CC BY 4.0 between
  its December 2017 and March 2018 releases. A build that read a pre-2018 file
  carried the old licence across the whole series.
- **One build's "CC BY 4.0" was a dataclass default** that no source ever
  overrode, and it had reached the published app as an asserted fact.
- **An agency-wide fallback can be wrong in the restrictive direction.** One
  ministry's site-wide statement is CC BY **NC** — non-commercial — and does not
  govern the datasets it appears to cover, which are CC BY 4.0 at dataset level.
  Falling back to it would have published a restriction that does not exist.
- **One publisher's own statement contradicts itself**, naming CC BY 3.0 NZ
  while printing a BY-NC-ND URL beside it, in successive annual reports. It is
  recorded as ambiguous and referred to the publisher rather than resolved here.

## What the check removed

One source failed, and was dropped rather than published.

Four Ministry for Primary Industries fisheries layers are served from MPI's
public geospatial portal and its public ArcGIS hub. Two of them — the General
and Amateur Fisheries Management Areas — carry, in their own item metadata:

> "For internal use only unless granted permission from the data owner."

The other two, Quota Management Areas and Benthic Protection Areas, carry no
licence grant at all. MPI's site-wide CC BY statement is expressly subject to
"except where otherwise stated", so it does not reach them.

They are publicly downloadable. That is not the same as being licensed for
re-use, and absence of a grant is not permission. **So they were not used.**
Everything built from them was removed from the published repository: the real
area table, a synthetic catch surface whose modelled tonnages sat over 240 real
stock codes and area names from the same layers, and a derived count. The tab
that displayed them now explains why it is empty. Permission has been sought.

This is stated as a matter of record, not as a complaint about MPI — the terms
may simply be inherited metadata on an internal layer that was later exposed.
Either way, the published terms are what a re-user has to go on.

**A source that has to be dropped is the process succeeding, not failing.** The
purpose of a provenance manifest is to make that decision possible and visible;
a pipeline that published the data anyway, or quietly assumed a licence, would
have produced a fuller demonstrator and a worse one.

## Shelved repositories

| Build | Publishers | Attribution |
|---|---|---|
| Kāinga Ora / NZ Public Housing | Kāinga Ora; Ministry of Housing and Urban Development (HUD) | [ATTRIBUTION.md](https://github.com/celnicconsulting/kainga_ora_housing_nz/blob/main/ATTRIBUTION.md) |
| MSD Social Support Explorer | Ministry of Social Development (MSD) | [ATTRIBUTION.md](https://github.com/celnicconsulting/msd-social-support-explorer/blob/main/ATTRIBUTION.md) |
| Four Agencies | Department of Corrections; Ministry of Business, Innovation and Employment (MBIE); Inland Revenue (IRD); Oranga Tamariki | [ATTRIBUTION.md](https://github.com/celnicconsulting/corrections_mbie_ird_oranga_tamariki/blob/main/ATTRIBUTION.md) |
| Justice · Education · Primary · Conservation | Ministry of Justice; Ministry of Education; Ministry for Primary Industries; Department of Conservation | [ATTRIBUTION.md](https://github.com/celnicconsulting/justice-education-primary-conservation/blob/main/ATTRIBUTION.md) |
| Mid-Range Org | Ministry of Health; Ministry for the Environment (MfE); Land Information New Zealand (LINZ); and further agencies not named on the shelf | [ATTRIBUTION.md](https://github.com/celnicconsulting/mid_range_org/blob/main/ATTRIBUTION.md) |
| Cities (MCERT) | not named on the shelf — see that repository's manifest | [ATTRIBUTION.md](https://github.com/celnicconsulting/cities/blob/main/ATTRIBUTION.md) |
| NZ Earthquake-Prone Buildings | Ministry of Business, Innovation and Employment (MBIE) | [ATTRIBUTION.md](https://github.com/celnicconsulting/nz_earthquake_prone_buildings/blob/main/ATTRIBUTION.md) |
| Yarraside Venues / Yarraside Parks Trust | none — invented organisations, fully synthetic records | [ATTRIBUTION.md](https://github.com/celnicconsulting/yarraside_booking_apps/blob/main/ATTRIBUTION.md) |
| Government Summary / The Library | none of its own — it summarises the builds above | [ATTRIBUTION.md](https://github.com/celnicconsulting/govt_summary_library/blob/main/ATTRIBUTION.md) |

Every book on this shelf lists its own sources and licences, per dataset, with
the evidence each was established from. Source data © the named publishers,
used under the licence recorded against each dataset in that build's own
manifest — principally CC BY 4.0
(https://creativecommons.org/licenses/by/4.0/), with a substantial number under
CC BY 3.0 New Zealand (https://creativecommons.org/licenses/by/3.0/nz/).
Attribution does not imply endorsement. Agency names appear as text only — this repository
reproduces no emblem, crest, logo or other official mark.
