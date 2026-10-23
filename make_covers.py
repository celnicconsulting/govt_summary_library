"""Regenerate covers/ from app/library.py.

The jackets live in the app, not here: this script imports `app/library.py`
with a stub `streamlit` module so the `APPS` catalogue and the `cover_uri`
drawing code are the ones the app actually renders, then writes each jacket to
`covers/<code>.svg` and every book to the `covers/preview.html` contact sheet.

    python make_covers.py
"""
import html
import pathlib
import sys
import types


def _stub_streamlit():
    """A no-op `streamlit` so library.py can be imported outside a script run."""
    st = types.ModuleType("streamlit")

    def cache_data(fn=None, **_kw):
        # supports both @st.cache_data and @st.cache_data(show_spinner=False)
        return fn if callable(fn) else (lambda f: f)

    class Anything(str):
        """Swallows whatever library.py does with a widget: call it, enter it,
        read an attribute off it. It subclasses `str` as the empty string, so
        the search box reads as "no query" and every book stays on the shelf."""

        def __call__(self, *_a, **_kw):
            return Anything()

        def __enter__(self):
            return self

        def __exit__(self, *_exc):
            return False

        def __getattr__(self, _name):
            return Anything()

    st.cache_data = cache_data
    st.__getattr__ = lambda _name: Anything()   # set_page_config, markdown, columns, ...
    sys.modules["streamlit"] = st


PAGE = ('<meta charset="utf-8"><title>Library covers</title><style>'
        'body{background:#f6f5f0;font-family:system-ui;margin:26px}'
        'h1{font-family:Georgia,serif;border-left:6px solid #FFD100;padding-left:10px;color:#12312A}'
        '.g{display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:22px}'
        'figure{margin:0}'
        '.bk{aspect-ratio:2/3;background-size:cover;border-radius:4px 10px 10px 4px;'
        'box-shadow:3px 4px 10px rgba(0,0,0,.28);position:relative;color:#fff;'
        'padding:12px 12px 12px 20px;display:flex;flex-direction:column;justify-content:space-between}'
        '.bk:before{content:"";position:absolute;left:0;top:0;bottom:0;width:9px;background:rgba(0,0,0,.3)}'
        '.em{font-size:1.7rem}'
        '.st{position:absolute;left:0;right:0;top:44%;transform:translateY(-50%) rotate(-4deg);'
        'text-align:center;font-family:Georgia,serif;font-weight:700;letter-spacing:.30em;'
        'text-indent:.30em;color:#FFD100;text-shadow:0 2px 6px rgba(0,0,0,.65)}'
        '.st:before,.st:after{content:"";display:block;height:2px;background:#FFD100;'
        'opacity:.85;margin:0 20px 6px}'
        '.st:after{margin:6px 20px 0}'
        '.tt{font-family:Georgia,serif;font-weight:700;font-size:.94rem;'
        'text-shadow:0 1px 3px rgba(0,0,0,.6)}'
        'figcaption{font-size:.72rem;color:#4a4a44;margin-top:7px}'
        '</style><h1>Library covers — one drawing per app</h1><div class="g">')


def main():
    here = pathlib.Path(__file__).parent
    _stub_streamlit()
    sys.path.insert(0, str(here / "app"))
    import library                                    # noqa: E402

    covers = here / "covers"
    covers.mkdir(exist_ok=True)
    for stale in covers.glob("*.svg"):
        stale.unlink()

    figures, n_books = [], 0
    for app in library.APPS:
        uri = library.cover_uri(app["code"], app["chart"], app["hue"])
        svg = library.base64.b64decode(uri.split(",", 1)[1]).decode("utf-8")
        (covers / f'{app["code"]}.svg').write_text(svg, encoding="utf-8")

        shelves = app.get("books", ("dash", "repo"))
        for sh in library.SHELVES:
            if sh["key"] not in shelves:
                continue
            n_books += 1
            title = app["title"] if sh["key"] == "dash" else f'{app["title"]} — source'
            figures.append(
                f'<figure><div class="bk" style="background-image:url({uri})">'
                f'<div class="em">{app["emoji"]}</div>'
                f'<div class="st">{sh["stamp"]}</div>'
                f'<div class="tt">{html.escape(title)}</div></div>'
                f'<figcaption>{html.escape(app["cover_note"])}</figcaption></figure>')

    (covers / "preview.html").write_text(PAGE + "".join(figures) + "</div>",
                                         encoding="utf-8")
    print(f'{len(library.APPS)} jackets, {n_books} books -> {covers}')


if __name__ == "__main__":
    main()
