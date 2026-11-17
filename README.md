# govt_summary_library

> **Data & licence.** This shelf indexes builds made from open data used under
> CC BY 4.0 — see [ATTRIBUTION.md](ATTRIBUTION.md) and
> [DATA_SOURCES.yaml](DATA_SOURCES.yaml), and each shelved repository's own
> ATTRIBUTION.md. Demonstration of method only: the data behind these builds is
> modified and partly synthetic, and must not be relied on for operational,
> policy, or reporting purposes.

The Library — a mini Streamlit shelf of the Celnic open-data demonstrators, and
the home of the Government Summary app that reads across them.

Two shelves, one pair of books per app.

The look and feel is taken from the DPG Library foyer
(`library_deploy/apps/dp0000__library_foyer.py`): a grid of spined book covers,
Georgia serif titles, an accent shelf rule, and greyed covers for anything that
cannot be opened yet. All the Snowpark / AD-group / catalogue-table machinery is
gone — the catalogue here is the static `APPS` list at the top of
`app/library.py`.

## The two shelves

| Shelf | What the book links to | Stamp on the cover |
|---|---|---|
| Dashboards | the running Streamlit visualisation | `DASHBOARD` |
| Repositories | the public GitHub source for that same visualisation | `REPO` |

Both books in a pair carry the **same cover** and differ only in the stamped
word, so a dashboard and its source read as two editions of one title. The repo
book is named for what it is linked to — `<app title> — source` — with the
`owner/repo` path as its meta line.

## The covers

Each cover is an SVG generated in `app/library.py`, drawn to the shape of that
app's data rather than being decorative:

| App | Cover |
|---|---|
| Government Summary | agencies ranked on one axis, the summary read |
| The Library | the shelf itself, spine by spine |
| Kāinga Ora / NZ Public Housing | stock bars, with the register climbing over them |
| MSD Social Support Explorer | benefit types stacked into a caseload over time |
| Four Agencies | four agencies, four series, one shared time axis |
| Justice · Education · Primary · Conservation | published school and court coordinates, scattered |
| Mid-Range Org | seven agencies as seven axes, one coverage profile |
| Cities (MCERT) | the H3 price map, hexagon by hexagon |
| NZ Earthquake-Prone Buildings | one register, counted out in three legal statuses |
| Yarraside Venues | day of week against hour, the venue utilisation grid |
| Yarraside Parks Trust | slots as tracks, units reserved against max |

Drawing is deterministic (`Seeded`, an LCG seeded from the app code), so a cover
never redraws differently between runs. `covers/preview.html` is a contact sheet
of all twelve books; `covers/*.svg` are the six jackets on their own.

Note: the jackets are emitted as CSS classes in a `<style>` block, **not** as
inline `style="background-image:url(data:…)"`. Streamlit's HTML sanitiser strips
`data:` URIs out of style attributes but leaves the contents of a `<style>` block
alone.

## Hover cards

Hovering a book raises a card with the story of the data behind it — what is
real, what is synthetic, and what the app is actually for — plus a line naming
what the cover is drawing, the publication state, and the URL. Dashboard cards
drop below the cover; repository cards raise above it, so the bottom shelf never
pushes its card off the foot of the page.

## Shelf list

| App | Dashboard | Repository |
|---|---|---|
| Kāinga Ora / NZ Public Housing | celnic-housing-nz.streamlit.app | celnicconsulting/kainga_ora_housing_nz |
| MSD Social Support Explorer | celnic-msd.streamlit.app | celnicconsulting/msd-social-support-explorer |
| Four Agencies | celnic-four-agencies.streamlit.app | celnicconsulting/corrections_mbie_ird_oranga_tamariki |
| Justice · Education · Primary · Conservation | celnic-justice-education-primary-conservation.streamlit.app | celnicconsulting/justice-education-primary-conservation |
| Mid-Range Org | celnic-mid-range-org.streamlit.app | celnicconsulting/mid_range_org |
| Cities (MCERT) | celnic-cities.streamlit.app | celnicconsulting/cities |
| NZ Earthquake-Prone Buildings | celnic-nz-earthquake-prone-buildings.streamlit.app *(deploying)* | celnicconsulting/nz_earthquake_prone_buildings |
| Yarraside Venues | celnic-yarraside-venues.streamlit.app *(not yet published)* | celnicconsulting/yarraside_booking_apps *(not yet public)* |
| Yarraside Parks Trust | celnic-yarraside-parks.streamlit.app *(not yet published)* | — shares the Venues repository |
| Government Summary | celnic-open-summary.streamlit.app | celnicconsulting/govt_summary_library |
| The Library | — this page — | celnicconsulting/govt_summary_library |

Live books link out in a new tab. The two Yarraside books are greyed and not
clickable because neither app is deployed yet — their URLs sit on the hover card.
Flip `dash_live` or `repo_live` in `APPS` once they are published. To open them
while they are still local, run them from `.claude/launch.json`
(`yarraside-venues` on 8550, `yarraside-parks` on 8551).

The Library has no book on the Dashboards shelf — that book would point at the
page you are already reading. An app opts out of a shelf with the `books` key:

```python
"books": ("repo",),   # Repositories shelf only
```

Both the Government Summary app and the Library live in this one repository, so
their books share a repository URL but carry their own covers. The two Yarraside
apps do the same — one repository, two dashboards — so Yarraside Parks Trust
carries `"books": ("dash",)` and the shared repository book stands with
Yarraside Venues rather than appearing twice.

## Disclaimer

Shown at the top of the app: every book was built to demonstrate the capability
of flipping the data team and generating dashboards in Streamlit. They are
demonstrations of method, not published statistics — **the data they contain is
to be untrusted** and must not be relied on for operational, policy or reporting
purposes.

## Layout

```
app/library.py        the shelf (this app)
app/govt_summary.py   the Government Summary app  (arriving separately)
covers/               the generated jackets, plus a contact sheet
```

## Run

```bash
python -m streamlit run app/library.py
```
