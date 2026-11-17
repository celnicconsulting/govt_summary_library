"""
====================THE LIBRARY====================
A mini Streamlit library of the Celnic open-data demonstrators.

Look and feel is lifted from the DPG Library foyer (dp0000__library_foyer.py):
a grid of spined book covers on titled shelves, Georgia serif titles, an accent
shelf rule, and greyed covers for anything that cannot be opened yet. All the
Snowpark / AD-group / catalogue-table machinery is gone — the catalogue here is
the static APPS list below.

Two shelves, one pair of books per app:

    Dashboards      the running Streamlit visualisation
    Repositories    the public GitHub source for that same visualisation

Both books in a pair carry the SAME cover — a small SVG drawn to the shape of
that app's data — and differ only in the word stamped across it, DASHBOARD or
REPO. Hovering a book raises a card telling the story of the data behind it.

An app can opt out of a shelf with `books`. The Library is on the Repositories
shelf only: a DASHBOARD book for it would point at the page you are reading.
"""

# ====================IMPORTS====================
import base64
import colorsys
import html
import math

import streamlit as st

st.set_page_config(layout="wide", page_title="The Library", page_icon="\U0001F4DA")

ACCENT = "#FFD100"   # spine highlight, shelf rule, stamped word
INK = "#12312A"      # shelf-head text, hover card ground

# ====================CATALOGUE====================
# One app, two books. `chart` names the cover drawing; `hue` seeds its palette.
APPS = [
    {
        "code": "housing-nz",
        "title": "Kāinga Ora / NZ Public Housing",
        "emoji": "🏘️",
        "chart": "supply_demand",
        "hue": 0.09,
        "dash_url": "https://celnic-housing-nz.streamlit.app",
        "dash_live": True,
        "dash_meta": "Public housing · live",
        "repo_url": "https://github.com/celnicconsulting/kainga_ora_housing_nz",
        "repo_live": True,
        "repo_meta": "celnicconsulting/kainga_ora_housing_nz",
        "story": (
            "Public housing supply set against the demand queued behind it. "
            "Kāinga Ora stock and HUD register returns are real; the H3 stock map, "
            "the bedroom-mismatch cut of the register and the whole asset and "
            "maintenance backlog are synthetic. The centrepiece is the subsidy gap "
            "— market rent against income-related rent, the difference the Crown "
            "carries on every tenancy."
        ),
        "cover_note": "Cover: stock bars, with the register climbing over them.",
    },
    {
        "code": "msd",
        "title": "MSD Social Support Explorer",
        "emoji": "🤝",
        "chart": "stacked_area",
        "hue": 0.42,
        "dash_url": "https://celnic-msd.streamlit.app",
        "dash_live": True,
        "dash_meta": "Social support · live",
        "repo_url": "https://github.com/celnicconsulting/msd-social-support-explorer",
        "repo_live": True,
        "repo_meta": "celnicconsulting/msd-social-support-explorer",
        "story": (
            "Who is on a main benefit, where they are, and what else they draw. "
            "Nine tabs run from main-benefit counts by region, ethnicity and benefit "
            "type through emergency housing and the social housing register, hardship "
            "grants, StudyLink against total tertiary participation, and NZ Super and "
            "the Veteran's Pension — then puts every programme's spend on one axis. "
            "Counts, dollars and percentages never share an axis."
        ),
        "cover_note": "Cover: benefit types stacked into a caseload over time.",
    },
    {
        "code": "corrections-mbie-ird-oranga-tamariki",
        "title": "Four Agencies",
        "emoji": "🏛️",
        "chart": "four_sparks",
        "hue": 0.70,
        "dash_url": "https://celnic-four-agencies.streamlit.app/",
        "dash_live": True,
        "dash_meta": "Corrections · MBIE · IRD · Oranga Tamariki",
        "repo_url": "https://github.com/celnicconsulting/corrections_mbie_ird_oranga_tamariki",
        "repo_live": True,
        "repo_meta": "celnicconsulting/corrections_mbie_ird_oranga_tamariki",
        "story": (
            "Four departments on one record: Corrections, MBIE, Inland Revenue and "
            "Oranga Tamariki. Prison and community sentence populations, the labour "
            "market and building consents, revenue and debt, and children in care — "
            "each series carried with its own provenance mark: measured, derived, "
            "modelled, suppressed, series break, correction. The joins between the "
            "four are where the interesting questions sit."
        ),
        "cover_note": "Cover: four agencies, four series, one shared time axis.",
    },
    {
        "code": "justice-education-primary-conservation",
        "title": "Justice · Education · Primary · Conservation",
        "emoji": "⚖️",
        "chart": "dot_map",
        "hue": 0.55,
        "dash_url": "https://celnic-justice-education-primary-conservation.streamlit.app",
        "dash_live": True,
        "dash_meta": "Four portfolios · live",
        "repo_url": "https://github.com/celnicconsulting/justice-education-primary-conservation",
        "repo_live": True,
        "repo_meta": "celnicconsulting/justice-education-primary-conservation",
        "story": (
            "One app, four portfolios, switched from the sidebar. Justice brings "
            "victimisation, courts and legal aid; Education brings attendance, rolls "
            "and attainment — and a school map where every coordinate is real, "
            "published, and plotted as it stands; Primary Industries and Conservation "
            "follow the same shape. Within each portfolio the measured data is met "
            "first and the modelled data last."
        ),
        "cover_note": "Cover: real published school and court coordinates, scattered.",
    },
    {
        "code": "mid-range-org",
        "title": "Mid-Range Org",
        "emoji": "🧭",
        "chart": "radar",
        "hue": 0.03,
        "dash_url": "https://celnic-mid-range-org.streamlit.app",
        "dash_live": True,
        "dash_meta": "Seven agencies · live",
        "repo_url": "https://github.com/celnicconsulting/mid_range_org",
        "repo_live": True,
        "repo_meta": "celnicconsulting/mid_range_org",
        "story": (
            "Seven mid-sized agencies held on one platform to test whether the shape "
            "scales sideways. GDP, CPI, labour and migration; trade by partner and the "
            "treaty register; gaming proceeds and the charities register; NZ Health "
            "Survey indicators carried with their confidence intervals; the greenhouse "
            "gas inventory and MfE river water quality; LINZ cadastre and address "
            "density. Every element on screen traces to a row of the mart contract."
        ),
        "cover_note": "Cover: seven agencies as seven axes, one coverage profile.",
    },
    {
        "code": "cities",
        "title": "Cities (MCERT)",
        "emoji": "🌆",
        "chart": "hex_heat",
        "hue": 0.86,
        "dash_url": "https://celnic-cities.streamlit.app",
        "dash_live": True,
        "dash_meta": "MCERT · live",
        "repo_url": "https://github.com/celnicconsulting/cities",
        "repo_live": True,
        "repo_meta": "celnicconsulting/cities",
        "story": (
            "Cities, Environment, Regions and Transport — the property record read "
            "geographically. House price index and sales volumes nationally and by "
            "region, the territorial-authority index laid over H3 hexagons, then one "
            "district at a time down to the value-quartile cut, with the underlying "
            "detail exportable. Every tab is real published data; nothing here is "
            "synthetic."
        ),
        "cover_note": "Cover: the H3 price map, hexagon by hexagon.",
    },
    {
        "code": "nz-earthquake-prone-buildings",
        "title": "NZ Earthquake-Prone Buildings",
        "emoji": "🏚️",
        "chart": "three_status",
        "hue": 0.99,
        "dash_url": "https://celnic-nz-earthquake-prone-buildings.streamlit.app",
        "dash_live": False,
        "dash_meta": "EPB register · deploying",
        "repo_url": "https://github.com/celnicconsulting/nz_earthquake_prone_buildings",
        "repo_live": True,
        "repo_meta": "celnicconsulting/nz_earthquake_prone_buildings",
        "story": (
            "MBIE's national earthquake-prone buildings register, read as a whole — "
            "including the part of it that is legally out of date. The 2026 Amendment "
            "Act removed Auckland from the system and the register still lists those "
            "buildings, so the app never shows one total: it shows the records that "
            "are legally current, the ones the Act removed, and the ones whose status "
            "cannot be resolved from the data. An age map colours every current "
            "building by the years left to its remediation deadline. All real "
            "published data; the legal status is derived by the build and says so."
        ),
        "cover_note": "Cover: one register, counted out in three legal statuses.",
    },
    {
        "code": "yarraside-venues",
        "title": "Yarraside Venues",
        "emoji": "📘",
        "chart": "slot_grid",
        "hue": 0.78,
        "dash_url": "https://celnic-yarraside-venues.streamlit.app",
        "dash_live": False,
        "dash_meta": "Venue hire · OData",
        "repo_url": "https://github.com/celnicconsulting/yarraside_booking_apps",
        "repo_live": False,
        "repo_meta": "celnicconsulting/yarraside_booking_apps",
        "story": (
            "The odd book on the shelf: nothing here is real. Yarraside Venues is an "
            "invented Melbourne venue-hire company, and the app simulates a Bookable "
            "platform OData v4 service against it — ten venues, thirty-two spaces, "
            "1,200 bookings and the invoices and payments behind them, all generated "
            "from seeded RNGs. The explorer builds $select, $filter, $orderby and "
            "$top, shows the GET it would issue with its basic-auth header, and "
            "returns the OData envelope. Built for the Flipping the Data Team talk, "
            "to show an API-shaped source before the API exists."
        ),
        "cover_note": "Cover: day of week against hour, the venue utilisation grid.",
    },
    {
        "code": "yarraside-parks",
        "title": "Yarraside Parks Trust",
        "emoji": "🌿",
        "chart": "capacity_bars",
        "hue": 0.30,
        # one repo holds both Yarraside apps, so the repo book stands with Venues
        "books": ("dash",),
        "dash_url": "https://celnic-yarraside-parks.streamlit.app",
        "dash_live": False,
        "dash_meta": "Parks bookings · REST",
        "repo_url": "https://github.com/celnicconsulting/yarraside_booking_apps",
        "repo_live": False,
        "repo_meta": "celnicconsulting/yarraside_booking_apps",
        "story": (
            "The same trick, worked from a published specification rather than a "
            "screenshot. Yarraside Parks Trust is an invented Melbourne parks "
            "operator; the app simulates the Parks Australia Bookable Things "
            "Bookings API — delivery orgs create products, products carry slots, "
            "agents place reservations. All three pricing types are implemented, and "
            "the specification's worked group-complex example prices at exactly "
            "202.00. Slots carry directly reserved units and the indirect units that "
            "setup and packup time block out. Synthetic throughout."
        ),
        "cover_note": "Cover: slots as tracks, units reserved against max.",
    },
    {
        "code": "govt-summary",
        "title": "Government Summary",
        "emoji": "📈",
        "chart": "ladder",
        "hue": 0.62,
        "dash_url": "https://celnic-open-summary.streamlit.app/",
        "dash_live": True,
        "dash_meta": "Across every shelf · summary",
        "repo_url": "https://github.com/celnicconsulting/govt_summary_library",
        "repo_live": True,
        "repo_meta": "celnicconsulting/govt_summary_library",
        "story": (
            "The read across the whole shelf. Every other book answers one "
            "organisation's questions; this one puts them side by side — what each "
            "platform holds, how much of it is measured against derived and modelled, "
            "how far back each series runs, and where the same population is counted "
            "twice by two agencies. It is a summary of the demonstrators, not a "
            "summary of government."
        ),
        "cover_note": "Cover: agencies ranked on one axis, the summary view.",
    },
    {
        "code": "govt-summary-library",
        "title": "The Library",
        "emoji": "📚",
        "chart": "spines",
        "hue": 0.13,
        "books": ("repo",),          # no dashboard book: this app is the shelf itself
        "dash_url": "",
        "dash_live": False,
        "dash_meta": "",
        "repo_url": "https://github.com/celnicconsulting/govt_summary_library",
        "repo_live": True,
        "repo_meta": "celnicconsulting/govt_summary_library",
        "story": (
            "This shelf, and the summary app that stands on it. One repository holds "
            "both: the foyer you are reading now, which is a static catalogue with no "
            "database behind it, and the Government Summary app that reads across all "
            "the other platforms. There is no dashboard book for the Library — the "
            "dashboard is the page you are already on."
        ),
        "cover_note": "Cover: the shelf itself, spine by spine.",
    },
]

SHELVES = [
    {
        "key": "dash",
        "name": "Dashboards",
        "note": "The running Streamlit visualisation. A live book opens in a new "
                "tab; a greyed one is not published yet — hover it for the story "
                "and the URL it will take.",
        "stamp": "DASHBOARD",
    },
    {
        "key": "repo",
        "name": "Repositories",
        "note": "The public source behind the same visualisation, on GitHub under "
                "celnicconsulting.",
        "stamp": "REPO",
    },
]


# ====================COVER_ART====================
# Each cover is an SVG drawn to the shape of that app's data, encoded as a data
# URI. Both books in a pair share one cover; only the stamped word differs.

class Seeded:
    """Tiny deterministic PRNG, so a cover never redraws differently."""

    def __init__(self, seed):
        self.s = seed & 0x7FFFFFFF or 1

    def next(self):
        self.s = (1103515245 * self.s + 12345) & 0x7FFFFFFF
        return self.s / 0x7FFFFFFF

    def between(self, lo, hi):
        return lo + (hi - lo) * self.next()


def _hex(h, l, s=0.45):
    r, g, b = colorsys.hls_to_rgb(h % 1.0, l, s)
    return f"#{int(r * 255):02x}{int(g * 255):02x}{int(b * 255):02x}"


def _supply_demand(rng, ink, hi):
    """Stock bars with the register climbing over them — supply against demand."""
    out, n = [], 11
    for i in range(n):
        h = 52 + 46 * abs(math.sin(i * 0.7)) + rng.between(-8, 8)
        x = 18 + i * 15.6
        out.append(f'<rect x="{x:.1f}" y="{212 - h:.1f}" width="10.5" height="{h:.1f}" '
                   f'rx="1.5" fill="{ink}" opacity=".62"/>')
    pts = " ".join(f"{18 + i * 15.6 + 5.2:.1f},{188 - i * 9 - rng.between(0, 10):.1f}"
                   for i in range(n))
    out.append(f'<polyline points="{pts}" fill="none" stroke="{hi}" stroke-width="3.4" '
               f'stroke-linecap="round" stroke-linejoin="round"/>')
    return "".join(out)


def _stacked_area(rng, ink, hi):
    """Three benefit types stacked into one caseload."""
    n, xs = 13, [16 + i * 14 for i in range(13)]
    bands, base = [], [212.0] * n
    for k, (col, op) in enumerate(((ink, .80), (ink, .52), (hi, .78))):
        tops = [base[i] - (16 + 14 * k + 12 * math.sin(i * 0.5 + k) + rng.between(0, 9))
                for i in range(n)]
        pts = " ".join(f"{xs[i]:.1f},{tops[i]:.1f}" for i in range(n))
        back = " ".join(f"{xs[i]:.1f},{base[i]:.1f}" for i in reversed(range(n)))
        bands.append(f'<polygon points="{pts} {back}" fill="{col}" opacity="{op}"/>')
        base = tops
    return "".join(bands)


def _four_sparks(rng, ink, hi):
    """Four agencies, four series, one shared time axis."""
    out = []
    for row in range(4):
        y0 = 108 + row * 30
        out.append(f'<line x1="16" y1="{y0 + 12}" x2="184" y2="{y0 + 12}" '
                   f'stroke="{ink}" stroke-width="1" opacity=".45"/>')
        pts = " ".join(
            f"{16 + i * 14:.1f},{y0 + 11 - (7 + 9 * math.sin(i * .8 + row * 1.7) + rng.between(0, 6)):.1f}"
            for i in range(13))
        col = hi if row == 1 else ink
        out.append(f'<polyline points="{pts}" fill="none" stroke="{col}" '
                   f'stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" '
                   f'opacity="{.95 if row == 1 else .72}"/>')
    return "".join(out)


def _dot_map(rng, ink, hi):
    """Published coordinates, plotted where they fall."""
    out = []
    for cx, cy, k in ((66, 132, 26), (128, 176, 22), (92, 214, 18)):
        for _ in range(k):
            a, d = rng.between(0, 6.283), rng.between(0, 1) ** 0.6 * 36
            x, y = cx + math.cos(a) * d, cy + math.sin(a) * d * .8
            if not (14 < x < 186 and 96 < y < 246):
                continue
            r = rng.between(1.6, 4.4)
            col = hi if rng.next() > .72 else ink
            out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{col}" '
                       f'opacity="{rng.between(.45, .92):.2f}"/>')
    return "".join(out)


def _radar(rng, ink, hi):
    """Seven agencies as seven axes, one coverage profile."""
    cx, cy, n, out = 100, 176, 7, []
    for ring in (0.34, 0.67, 1.0):
        pts = " ".join(
            f"{cx + math.cos(-1.5708 + i * 2 * math.pi / n) * 58 * ring:.1f},"
            f"{cy + math.sin(-1.5708 + i * 2 * math.pi / n) * 58 * ring:.1f}"
            for i in range(n))
        out.append(f'<polygon points="{pts}" fill="none" stroke="{ink}" '
                   f'stroke-width="1" opacity=".40"/>')
    pts = []
    for i in range(n):
        a = -1.5708 + i * 2 * math.pi / n
        r = 58 * rng.between(0.42, 0.98)
        out.append(f'<line x1="{cx}" y1="{cy}" x2="{cx + math.cos(a) * 58:.1f}" '
                   f'y2="{cy + math.sin(a) * 58:.1f}" stroke="{ink}" stroke-width="1" '
                   f'opacity=".30"/>')
        pts.append(f"{cx + math.cos(a) * r:.1f},{cy + math.sin(a) * r:.1f}")
    out.append(f'<polygon points="{" ".join(pts)}" fill="{hi}" opacity=".38" '
               f'stroke="{hi}" stroke-width="2.6" stroke-linejoin="round"/>')
    return "".join(out)


def _hex_heat(rng, ink, hi):
    """The H3 price map, hexagon by hexagon."""
    out, r = [], 13.0
    for row in range(6):
        for col in range(7):
            cx = 24 + col * r * 1.74 + (r * .87 if row % 2 else 0)
            cy = 112 + row * r * 1.52
            if cx > 186 or cy > 238:
                continue
            v = rng.next()
            pts = " ".join(
                f"{cx + math.cos(math.pi / 6 + k * math.pi / 3) * (r - 1.4):.1f},"
                f"{cy + math.sin(math.pi / 6 + k * math.pi / 3) * (r - 1.4):.1f}"
                for k in range(6))
            out.append(f'<polygon points="{pts}" fill="{hi if v > .68 else ink}" '
                       f'opacity="{.22 + v * .68:.2f}"/>')
    return "".join(out)


def _ladder(rng, ink, hi):
    """Agencies ranked on one axis — the summary read."""
    out, vals = [], sorted((rng.between(.30, 1.0) for _ in range(8)), reverse=True)
    for i, v in enumerate(vals):
        y = 108 + i * 17
        out.append(f'<rect x="18" y="{y:.1f}" width="{v * 150:.1f}" height="11" rx="2" '
                   f'fill="{hi if i == 0 else ink}" opacity="{.92 if i == 0 else .62}"/>')
    out.append(f'<line x1="17" y1="104" x2="17" y2="{108 + 8 * 17:.0f}" stroke="{ink}" '
               f'stroke-width="1.5" opacity=".55"/>')
    return "".join(out)


def _spines(rng, ink, hi):
    """The shelf itself — books standing, on three shelves."""
    out = []
    for row in range(3):
        base = 150 + row * 42
        out.append(f'<rect x="16" y="{base:.0f}" width="168" height="3.5" fill="{ink}" '
                   f'opacity=".70"/>')
        x = 19.0
        while x < 178:
            w = rng.between(7, 15)
            if x + w > 180:
                break
            h = rng.between(20, 34)
            col = hi if rng.next() > .78 else ink
            out.append(f'<rect x="{x:.1f}" y="{base - h:.1f}" width="{w:.1f}" '
                       f'height="{h:.1f}" rx="1.4" fill="{col}" '
                       f'opacity="{rng.between(.48, .92):.2f}"/>')
            x += w + rng.between(1.2, 3.0)
    return "".join(out)


def _slot_grid(rng, ink, hi):
    """Day of week against hour of day — the utilisation grid a venue books on."""
    out, cols, rows = [], 7, 8
    for c in range(cols):
        for r in range(rows):
            x, y = 18 + c * 24, 104 + r * 16.8
            # evenings and the back of the week carry the load
            v = (0.22 + 0.46 * math.sin((r + 1.4) * 0.42) ** 2
                 + 0.22 * (c >= 4) + rng.between(-0.10, 0.14))
            v = min(max(v, 0.05), 1.0)
            out.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="21" height="14" rx="2.2" '
                       f'fill="{hi if v > .70 else ink}" opacity="{.16 + v * .74:.2f}"/>')
    return "".join(out)


def _capacity_bars(rng, ink, hi):
    """Slots as tracks — units reserved against max, with the buffer blocked off."""
    out = []
    for i in range(8):
        y = 108 + i * 17
        out.append(f'<rect x="18" y="{y:.1f}" width="164" height="11" rx="2.5" '
                   f'fill="{ink}" opacity=".26"/>')
        direct = rng.between(0.22, 0.86)
        out.append(f'<rect x="18" y="{y:.1f}" width="{direct * 164:.1f}" height="11" '
                   f'rx="2.5" fill="{ink}" opacity=".80"/>')
        # indirect_reserved_units: setup and packup time, blocked but not sold
        buf = min(rng.between(0.06, 0.15), 1.0 - direct)
        out.append(f'<rect x="{18 + direct * 164:.1f}" y="{y:.1f}" '
                   f'width="{buf * 164:.1f}" height="11" fill="{hi}" opacity=".78"/>')
    return "".join(out)


def _three_status(rng, ink, hi):
    """One register as a hundred squares: current, removed by the Act, unresolved."""
    out = []
    for i in range(100):
        row, col = divmod(i, 10)
        x, y = 30 + col * 14, 102 + row * 14
        if i < 68:                       # legally current
            fill, op = ink, rng.between(.78, .92)
        elif i < 87:                     # removed by the 2026 Act, still listed
            fill, op = ink, .24
        else:                            # status unresolved
            fill, op = hi, .88
        out.append(f'<rect x="{x}" y="{y}" width="11" height="11" rx="2" '
                   f'fill="{fill}" opacity="{op:.2f}"/>')
    return "".join(out)


CHARTS = {
    "supply_demand": _supply_demand,
    "stacked_area": _stacked_area,
    "four_sparks": _four_sparks,
    "dot_map": _dot_map,
    "radar": _radar,
    "hex_heat": _hex_heat,
    "ladder": _ladder,
    "spines": _spines,
    "slot_grid": _slot_grid,
    "capacity_bars": _capacity_bars,
    "three_status": _three_status,
}


@st.cache_data(show_spinner=False)
def cover_uri(code, chart, hue):
    """The jacket for one app: a gradient ground, its data drawn on it, a scrim."""
    rng = Seeded(sum(ord(c) * (i + 7) for i, c in enumerate(code)))
    c1, c2 = _hex(hue, 0.20), _hex(hue + 0.08, 0.38)
    ink, hi = _hex(hue + 0.04, 0.78, 0.35), ACCENT
    art = CHARTS[chart](rng, ink, hi)
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 300" '
        'width="200" height="300">'
        '<defs>'
        f'<linearGradient id="g" x1="0" y1="0" x2="1" y2="1">'
        f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/>'
        '</linearGradient>'
        '<linearGradient id="s" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0" stop-color="#000" stop-opacity="0"/>'
        '<stop offset="1" stop-color="#000" stop-opacity=".62"/>'
        '</linearGradient>'
        '</defs>'
        '<rect width="200" height="300" fill="url(#g)"/>'
        f'{art}'
        '<rect y="180" width="200" height="120" fill="url(#s)"/>'
        '</svg>'
    )
    b64 = base64.b64encode(svg.encode("utf-8")).decode("ascii")
    return f"data:image/svg+xml;base64,{b64}"


# ====================STYLES====================
# Cover jackets ride in the stylesheet, not on a style attribute: Streamlit's
# HTML sanitiser strips data: URIs out of inline styles, but leaves the contents
# of a <style> block alone.
st.markdown(
    "<style>" + "".join(
        f'.cv-{a["code"]}{{background-image:url("{cover_uri(a["code"], a["chart"], a["hue"])}");}}'
        for a in APPS) + "</style>", unsafe_allow_html=True)

st.markdown(f"""
<style>
.shelf {{ display:grid; grid-template-columns:repeat(auto-fill,minmax(158px,1fr));
          gap:20px; margin:8px 0 26px 0; }}
.wrap {{ position:relative; }}
a.book, div.book {{ aspect-ratio:2/3; display:flex; flex-direction:column;
          justify-content:space-between; padding:12px 12px 12px 20px;
          border-radius:4px 10px 10px 4px; color:white !important;
          text-decoration:none !important; box-shadow:3px 4px 10px rgba(0,0,0,.28);
          position:relative; overflow:hidden; background-size:cover;
          background-position:center; transition:transform .12s ease; }}
a.book::before, div.book::before {{ content:""; position:absolute; left:0; top:0;
          bottom:0; width:9px; background:rgba(0,0,0,.30); }}
a.book:hover {{ transform:translateY(-4px) rotate(-.5deg);
                outline:3px solid {ACCENT}; }}
div.book.locked {{ filter:grayscale(.82) brightness(.72); cursor:not-allowed; }}
.book .emoji {{ font-size:1.7rem; text-shadow:0 1px 3px rgba(0,0,0,.45); }}
.book .stamp {{ position:absolute; left:0; right:0; top:44%;
                transform:translateY(-50%) rotate(-4deg); text-align:center;
                font-family:Georgia,serif; font-weight:700; font-size:1.02rem;
                letter-spacing:.30em; text-indent:.30em; color:{ACCENT};
                text-shadow:0 2px 6px rgba(0,0,0,.65); pointer-events:none; }}
.book .stamp::before, .book .stamp::after {{ content:""; display:block;
                height:2px; background:{ACCENT}; opacity:.85;
                margin:0 20px 6px 20px; }}
.book .stamp::after {{ margin:6px 20px 0 20px; }}
.book .title {{ font-family:Georgia,serif; font-weight:700; font-size:.94rem;
                line-height:1.22; text-shadow:0 1px 3px rgba(0,0,0,.6); }}
.book .meta {{ font-size:.62rem; opacity:.92; text-transform:uppercase;
               letter-spacing:.03em; text-shadow:0 1px 2px rgba(0,0,0,.6);
               word-break:break-word; }}
.tip {{ position:absolute; left:50%; transform:translateX(-50%) translateY(6px);
        top:calc(100% + 8px); width:290px; max-width:78vw; background:{INK};
        color:#f2f4f1; padding:12px 14px; border-left:5px solid {ACCENT};
        border-radius:0 8px 8px 0; box-shadow:0 10px 28px rgba(0,0,0,.42);
        font-size:.76rem; line-height:1.5; opacity:0; visibility:hidden;
        pointer-events:none; transition:opacity .14s ease, transform .14s ease;
        max-height:46vh; overflow:auto; z-index:9999; }}
.wrap:hover .tip {{ opacity:1; visibility:visible; pointer-events:auto;
                    transform:translateX(-50%); }}
.tip.up {{ top:auto; bottom:calc(100% + 8px);
           transform:translateX(-50%) translateY(-6px);
           border-radius:0 8px 8px 0; }}
.wrap:hover .tip.up {{ transform:translateX(-50%); }}
.tip b {{ font-family:Georgia,serif; font-size:.86rem; }}
.tip .cov {{ display:block; margin-top:8px; padding-top:8px;
             border-top:1px solid rgba(255,255,255,.18); opacity:.80;
             font-size:.70rem; }}
.tip .url {{ display:block; margin-top:6px; font-size:.66rem; opacity:.62;
             word-break:break-all; }}
.shelf-head {{ border-left:6px solid {ACCENT}; padding-left:10px;
               margin:26px 0 2px 0; color:{INK}; }}
.disclaimer {{ border-left:6px solid {ACCENT}; background:rgba(255,209,0,.12);
               padding:12px 16px; margin:6px 0 4px 0; font-size:.9rem;
               line-height:1.45; border-radius:0 6px 6px 0; }}
.disclaimer b {{ font-family:Georgia,serif; }}
</style>
""", unsafe_allow_html=True)


# ====================BOOKS====================
def book_html(app, shelf):
    """One book: shared cover, shelf-specific stamp, link, and hover card."""
    stamp = shelf["stamp"]
    if shelf["key"] == "dash":
        url, live, meta = app["dash_url"], app["dash_live"], app["dash_meta"]
        title = app["title"]
        state = "Published and open." if live else "Built locally, not yet published."
    else:
        url, live, meta = app["repo_url"], app["repo_live"], app["repo_meta"]
        title = f'{app["title"]} — source'
        state = "Public on GitHub." if live else "Committed locally, not yet pushed."

    face = (
        f'<div class="emoji">{app["emoji"]}</div>'
        f'<div class="stamp">{stamp}</div>'
        f'<div><div class="title">{html.escape(title)}</div>'
        f'<div class="meta">{html.escape(meta)}</div></div>'
    )
    cv = f'cv-{app["code"]}'
    if live:
        card = (f'<a class="book {cv}" href="{html.escape(url)}" '
                f'target="_blank">{face}</a>')
    else:
        card = f'<div class="book locked {cv}">{face}</div>'

    up = " up" if shelf["key"] == "repo" else ""   # bottom shelf raises its card
    tip = (
        f'<div class="tip{up}"><b>{html.escape(title)}</b><br>{html.escape(app["story"])}'
        f'<span class="cov">{html.escape(app["cover_note"])} · {html.escape(state)}</span>'
        f'<span class="url">{html.escape(url)}</span></div>'
    )
    return f'<div class="wrap">{card}{tip}</div>'


def on_shelf(apps, sh):
    """Books this shelf holds. An app opts out with `books` — the Library has no
    dashboard book, because the dashboard is this page."""
    return [a for a in apps if sh["key"] in a.get("books", ("dash", "repo"))]


def shelf(apps, sh):
    st.markdown('<div class="shelf">' + "".join(book_html(a, sh) for a in apps) + '</div>',
                unsafe_allow_html=True)


ATTRIBUTION_URL = ("https://github.com/celnicconsulting/govt_summary_library"
                   "/blob/main/ATTRIBUTION.md")


def render_attribution():
    """Provenance footer: how the licences were checked, and what that changed.

    The licence check is part of the method being demonstrated, so its results
    belong on the shelf rather than only in the repository.
    """
    with st.expander("Data sources & attribution"):
        st.markdown(
            "Built on open data — modified and partly synthetic; demonstration "
            "of method, not published statistics. Source data is used under the "
            "licence recorded against **each dataset**, mostly **CC BY 4.0** and "
            "a substantial number under **CC BY 3.0 New Zealand**. Full "
            f"provenance: [ATTRIBUTION.md]({ATTRIBUTION_URL})."
        )
        st.markdown(
            "**Checked at source, per dataset.** On 30 August 2026 every dataset "
            "behind every book was re-checked against the publisher's own page, "
            "catalogue record or item metadata — dataset by dataset, not agency "
            "by agency, because one ministry publishes material under several "
            "different licences. Each manifest records the licence, where it was "
            "read from, and how strong that evidence is. Where none could be "
            "established the entry says `unverified`; nothing is assumed."
        )
        st.markdown(
            "**One source was dropped rather than published.** Four Ministry for "
            "Primary Industries fisheries layers are publicly downloadable, but "
            "two carry the note *\"For internal use only unless granted "
            "permission from the data owner\"* in their own metadata and two "
            "carry no licence grant at all. Public availability is not a licence "
            "to re-use, so they were not used: every table built from them was "
            "removed from the published repository, and the tab that showed them "
            "now explains why it is empty. Permission has been sought."
        )
        st.caption(
            "A source that has to be dropped is the process working. The point "
            "of a provenance manifest is to make that call possible and visible."
        )


# ====================MAIN====================
st.title("\U0001F4DA The Library")
st.caption("Celnic open-data demonstrators · a dashboard and a repository for each")

st.markdown(
    '<div class="disclaimer"><b>Disclaimer.</b> Every book on these shelves was built '
    'to demonstrate the capability of flipping the data team and generating dashboards '
    'in Streamlit. They are demonstrations of method, not published statistics - '
    '<b>the data they contain is to be untrusted</b> and must not be relied on for '
    'operational, policy or reporting purposes.</div>',
    unsafe_allow_html=True)
st.caption("Every book lists its sources and licences, per dataset, with the "
           "evidence each was checked against — see ATTRIBUTION.md in each "
           "repository. Where a source could not be licensed, it was dropped "
           "rather than published.")

q = st.text_input("Search the shelves", placeholder="Title, agency, data, status...")
apps = APPS
if q:
    ql = q.lower()
    apps = [a for a in APPS if ql in " ".join(
        [a["title"], a["dash_meta"], a["repo_meta"], a["story"],
         a["dash_url"], a["repo_url"]]).lower()]

n_books = sum(len(on_shelf(apps, sh)) for sh in SHELVES)
st.caption(f'{len(apps)} apps · {n_books} books · '
           f'{sum(a["dash_live"] for a in on_shelf(apps, SHELVES[0]))} dashboards '
           f'published · {sum(a["repo_live"] for a in apps)} repositories public · '
           'hover a cover for the story behind the data')

if not apps:
    st.info("Nothing on the shelves matches that search.")

for sh in SHELVES:
    held = on_shelf(apps, sh)
    if not held:
        continue
    st.markdown(f'<h3 class="shelf-head">{html.escape(sh["name"])}</h3>',
                unsafe_allow_html=True)
    st.caption(sh["note"])
    shelf(held, sh)

with st.expander("Shelf list (URLs)"):
    st.dataframe(
        [{"Book": a["title"],
          "Dashboard": a["dash_url"] or "— this page —",
          "Published": "yes" if a["dash_live"] else
                       ("n/a" if "dash" not in a.get("books", ("dash", "repo")) else "no"),
          "Repository": a["repo_url"], "Public": "yes" if a["repo_live"] else "no"}
         for a in APPS],
        width="stretch", hide_index=True)

render_attribution()
