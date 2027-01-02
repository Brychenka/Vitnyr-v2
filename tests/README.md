# QA suite — Vitnyr site-v2

End-to-end tests for what nobody can recheck by hand after each change: both
themes, both languages, phone and desktop widths, reduced motion, the deploy
build and the live addresses, and the facts and wording rules in `../CLAUDE.md`.

Stack: **pytest + Playwright (Python)**. Self-contained in this folder; the
site has no `package.json`. A throwaway `python -m http.server` on a free port
serves the source files. Only `test_build.py`, `test_one_language.py`,
`test_speed.py` and `test_taps.py` run the deploy build (`../build.sh`, in a
folder of its own).

GitHub runs all of it on every pull request and every push to `main`, in six
parts side by side (`.github/workflows/tests.yml`).

## Run

```bash
# one-time: create the venv and download Chromium
python3 -m venv tests/.venv
tests/.venv/bin/pip install -r tests/requirements.txt
tests/.venv/bin/python -m playwright install chromium
npm install --prefix tests --no-save wrangler@4.177.0   # Cloudflare's runner, for the edge-function tests

# every run (from the repo root)
tests/.venv/bin/pytest tests -q
```

Useful flags:

```bash
tests/.venv/bin/pytest tests -q -m "not slow"   # skip animation-timing tests
tests/.venv/bin/pytest tests/test_collage.py -q  # one file
tests/.venv/bin/pytest tests -q --headed --slowmo 250   # watch it drive
for i in 1 2 3 4; do SHARD=$i/4 tests/.venv/bin/pytest tests -q & done; wait   # four parts side by side
```

Without wrangler `test_one_language.py` and part of `test_taps.py` are skipped
here; on GitHub they fail instead, so the edge functions never go untested. On
a busy machine (another chat's run, say) timing tests can fail by a hair: run a
failure alone before believing it.

## Choosing the pair

The site follows the OS until the reader picks a theme, and so do the tests:

- `color_scheme="dark"`: the OS preference, with nothing stored. Charcoal.
- `theme="dark"`: the reader's stored choice, which beats the OS.
- neither: cream.

## Writing one

- **Don't wait for the clock if the page can tell you.** Use
  `wait_for_function`, or move the page's own clock, as `tap()` in
  `test_level_test.py` does.
- **Read something that lasts an instant in the same `evaluate` as the click**
  that starts it; a second call can arrive too late.
- **Compare a fade with a margin** (`> 0.95`), never with exactly `1`.
- **When something is removed from the site, delete its test.** Don't keep one
  that only checks the thing is still gone, unless Igor ruled it out and it
  could come back by mistake ("репетитор" on home, an invented review).

## Files

| file | covers |
|---|---|
| **The live site** | |
| `test_build.py` | the deploy build: both languages, page weight, engravings moved out and put back, content-named CSS and JS, the script policy |
| `test_one_language.py` | the built site under Cloudflare's runner: a language per address, redirects, ETag, cache and security headers |
| `test_smoke.py` | the page loads, its files resolve, nothing on the console |
| **Every page** | |
| `test_i18n.py` | the language switch, persistence, `?lang=`, both translation mechanisms |
| `test_theme.py` | follows the OS, the reader's choice beats it and persists, the button's label, `theme-color` |
| `test_layout.py` | no sideways scroll, the first screen, the contact section, the who-rows and the message they write |
| `test_headlines.py` | the titles' weight and size |
| `test_rules.py` | never two hairlines with nothing between them |
| `test_touch.py` | phones: target sizes, no hover left behind by a tap |
| `test_a11y.py` | one h1, landmarks, skip link, names on controls, focus rings, reduced motion, the pointer dot |
| `test_motion.py` | the hero, the reveal, home's mark, the magnetic pull, the footer, old `#` links (`-m slow`) |
| `test_collage_nav_icons.py` | the masthead: its icons, links and rows at every width |
| `test_seams.py` | the masthead and footer copies are still the same |
| **Words and facts** | |
| `test_content.py` | the name, the confirmed figures, contact channels, head tags, the 404 |
| `test_pages.py` | each discipline page stands alone: its head, share card, sitemap entry, reviews |
| `test_said.py`, `test_climbing_said.py` | the review under the opening, the Google rating |
| `test_reviews.py` | the reviews row: swipe, drag, arrows, the switch to the original |
| **Parts of a page** | |
| `test_chain.py` | §03's ring of rows |
| `test_mistakes.py` | the three mistakes on chess and climbing |
| `test_steps.py` | the four steps under the method cards |
| `test_signature.py` | "Test yourself" on the English page |
| `test_sent.py` | the line after a tap on a Telegram link |
| `test_level_test.py` | `/english/test/`: a whole sitting, its result, and the ways in |
| **Photos** | |
| `test_collage.py`, `test_photos_view.py`, `test_collage_lightbox.py` | the photo view: its address, chapters, enlarged photos |
| `test_images.py`, `test_photos_on_paper.py`, `test_engraved.py` | WebP, photos blended into cream, the engraved plates |
| **Notes** | |
| `test_notes.py`, `test_notes_chapters.py` | every note and the index: complete, linked, built from the generator |
| `test_chess_notes.py`, `test_rest_alone_note.py`, `test_talon_note.py` | the claims of one note: chess positions, training and injury advice |
