"""The largest type is Lora 400, and a discipline page's last line, the grey
one that turns the sentence, is as easy to notice in Russian (2027-01-02)."""
import pytest

DISCIPLINES = ["english/", "chess/", "climbing/"]


@pytest.mark.parametrize("path", ["", *DISCIPLINES, "notes/"])
@pytest.mark.parametrize("lang", ["en", "ru"])
def test_the_page_title_is_drawn_light(open_site, path, lang):
    """The italic has its own 400 files; without them it stays at 500 and
    looks heavier than the words above it."""
    page, _ = open_site(path=path, lang=lang, reduced_motion=True)
    page.evaluate("() => document.fonts.ready.then(() => true)")
    title = page.locator("h1.hero__title")
    assert title.evaluate("el => getComputedStyle(el).fontVariationSettings") == '"wght" 400'
    last = title.locator("em:visible").first
    assert last.evaluate("el => getComputedStyle(el).fontFamily").startswith('"Lora Light"')
    assert page.evaluate("""() => [...document.fonts].some(f =>
        f.family.replace(/["']/g, '') === 'Lora Light' && f.status === 'loaded')""")


@pytest.mark.parametrize("path", DISCIPLINES)
def test_the_russian_last_line_has_the_english_proportion(open_site, path):
    share = {}
    for lang in ("en", "ru"):
        page, _ = open_site(path=path, lang=lang, reduced_motion=True)
        share[lang] = page.locator(".hero__title em:visible").first.evaluate(
            "el => parseFloat(getComputedStyle(el).fontSize) / parseFloat(getComputedStyle(el.closest('.hero__title')).fontSize)")
    assert share["ru"] == pytest.approx(share["en"], abs=0.01), share


@pytest.mark.parametrize("path", DISCIPLINES)
@pytest.mark.parametrize("width", [320, 360, 390, 430, 680, 681, 768])
def test_the_russian_last_line_keeps_to_one_row(open_site, path, width):
    """Each line rises in a mask one row tall, so a second row would be cut."""
    page, _ = open_site(path=path, lang="ru", viewport={"width": width, "height": 844},
                        has_touch=True, reduced_motion=True)
    page.evaluate("() => document.fonts.ready.then(() => true)")
    rows = page.locator(".hero__title em:visible").first.evaluate("""el => {
        const r = document.createRange(); r.selectNodeContents(el);
        return r.getBoundingClientRect().height / parseFloat(getComputedStyle(el).fontSize); }""")
    assert rows < 1.9, f"{path} wraps at {width}px ({rows:.2f})"


ROWS = """() => { const t = document.querySelector('h1.hero__title'), rows = [];
    const w = document.createTreeWalker(t, NodeFilter.SHOW_TEXT);
    for (let n; (n = w.nextNode());) for (const m of n.data.matchAll(/\\S+/g)) {
        const r = document.createRange(); r.setStart(n, m.index); r.setEnd(n, m.index + m[0].length);
        const b = r.getBoundingClientRect(); if (!b.width) continue;
        const last = rows[rows.length - 1];
        if (last && Math.abs(last.y - b.bottom) < b.height * .45) last.t += ' ' + m[0];
        else rows.push({y: b.bottom, t: m[0]});
        rows.right = Math.max(rows.right || 0, b.right); }
    return {rows: rows.map(r => r.t), fits: rows.right <= innerWidth}; }"""


@pytest.mark.parametrize("path,lang", [
    *((p, l) for p in DISCIPLINES for l in ("en", "ru")),
    ("notes/calculation/", "ru"), ("notes/agree/", "ru"), ("notes/hear/", "en"), ("notes/theme-topic/", "en")])
def test_a_small_phone_breaks_the_title_where_a_normal_one_does(open_site, path, lang):
    """At a fixed 40px a 360px phone left "Вы" alone on the first row."""
    got = {}
    for width in (390, 375, 360, 344, 320):
        page, _ = open_site(path=path, lang=lang, viewport={"width": width, "height": 800},
                            has_touch=True, reduced_motion=True)
        page.evaluate("() => document.fonts.ready.then(() => true)")
        got[width] = page.evaluate(ROWS)
        assert got[width]["fits"], f"{width}px: {got[width]}"
        assert got[width]["rows"] == got[390]["rows"], f"{width}px: {got[width]}"
