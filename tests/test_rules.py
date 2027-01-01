"""One hairline per boundary: no two rules stacked with nothing between them.

A section owns the rule at its top and a ruled list draws its rules between
its items, so where a list ends its section the two used to meet: two rules
88-158px apart with only whitespace between, in eleven places (found
2026-12-04, fixed in style.css under `.sec`). This scans the rendered page
for every horizontal rule wider than 300px (borders, and 1-2px
pseudo-elements) and fails on any two consecutive ones with no text and no
picture between them.

Left out on purpose: a photo's 1px frame (`.collage__slot`), which is a
picture's edge rather than a rule, the long arrow inside the notes'
"pull" figure (`.pull__arrow`), which is a drawing, a button's outline, and
whatever sits inside a closed <details>. The footer is outside
<main> and isn't scanned: it sits under the page, so its page position says
nothing about what a reader sees next to it.
"""

import pytest

PAGES = [
    "index.html", "english/", "chess/", "climbing/", "notes/",
    # one note per kind of ruled block: a pull list, a table, a practice pair
    "notes/agree/", "notes/actual/", "notes/dev-deaf/",
    "english/test/", "english/interviews/",
]
WIDTHS = [1440, 390]

FIND_DOUBLE_RULES = r"""
() => {
  // a control's outline frames a button, it isn't a rule; and what a closed
  // <details> holds is laid out but not on screen (2026-12-21, the chess rows)
  const skip = el => el.closest('.collage__slot, .pull__arrow, button')
    || el.closest('details:not([open]) > :not(summary)');
  const name = el => el.tagName.toLowerCase() + '.' + [...el.classList].join('.');
  const rules = [];
  for (const el of document.querySelectorAll('main *')) {
    if (skip(el)) continue;
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden') continue;
    const r = el.getBoundingClientRect();
    if (r.width < 300) continue;
    const y = r.top + scrollY;
    const drawn = side => parseFloat(cs[`border${side}Width`]) > 0 && cs[`border${side}Style`] !== 'none'
      && cs[`border${side}Color`] !== 'rgba(0, 0, 0, 0)';
    if (drawn('Top')) rules.push({y, el: name(el) + ' top'});
    if (drawn('Bottom')) rules.push({y: y + r.height, el: name(el) + ' bottom'});
    for (const pe of ['::before', '::after']) {
      const ps = getComputedStyle(el, pe);
      if (ps.content === 'none' || ps.display === 'none') continue;
      const h = parseFloat(ps.height), w = parseFloat(ps.width);
      if (h > 0 && h <= 2 && w > 300) rules.push({y, el: name(el) + ' ' + pe});
    }
  }
  rules.sort((a, b) => a.y - b.y);

  const text = [];
  const walk = document.createTreeWalker(document.querySelector('main'), NodeFilter.SHOW_TEXT);
  for (let n; (n = walk.nextNode());) {
    if (!n.textContent.trim()) continue;
    const range = document.createRange(); range.selectNodeContents(n);
    const b = range.getBoundingClientRect();
    if (b.height) text.push(b.top + scrollY);
  }
  const media = [...document.querySelectorAll('main img, main svg, main figure')]
    .map(e => { const b = e.getBoundingClientRect(); return [b.top + scrollY, b.bottom + scrollY]; })
    .filter(([t, b]) => b - t > 20);

  const doubles = [];
  for (let i = 0; i + 1 < rules.length; i++) {
    const a = rules[i], b = rules[i + 1], gap = b.y - a.y;
    if (gap < 4 || gap > 260) continue;   // the same line twice, or a real stretch of page
    if (text.some(t => t > a.y + 2 && t < b.y - 2)) continue;
    if (media.some(([t, bt]) => bt > a.y + 2 && t < b.y - 2)) continue;
    doubles.push(`${a.el} -> ${b.el} (${Math.round(gap)}px apart)`);
  }
  return doubles;
}
"""


@pytest.mark.parametrize("width", WIDTHS)
@pytest.mark.parametrize("path", PAGES)
def test_no_two_rules_with_nothing_between(open_site, path, width):
    # reduced motion: every reveal is shown at once, so the layout is final
    page, _ = open_site(path=path, reduced_motion=True,
                        viewport={"width": width, "height": 900})
    page.wait_for_load_state("networkidle")
    doubles = page.evaluate(FIND_DOUBLE_RULES)
    assert not doubles, f"{path} at {width}px: two rules with nothing between: {doubles}"
