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
