# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

Vitnyr: the site of Igor Shatsev, an English coach in Yerevan who also
coaches chess and climbing as real disciplines in their own right (English
leads; see "Decisions" below). Four pages, home, `/english/`, `/chess/` and
`/climbing/`, plus a notes library at `/notes/`. Static HTML/CSS/JS, no
framework, no package.json. Live at `vitnyrcoach.com` on Cloudflare Pages:
`build.sh` copies the publishable files into `dist/`, minifies the CSS
and JS there and runs `tools/build/site.py`, which writes each page once per
language; `functions/_middleware.js` picks the one to send, Russian at
`?lang=ru` and English elsewhere. The build also writes the
Content-Security-Policy: anything new from another address (a script, an
embed, a font) is blocked on the live site until `POLICY` in `site.py` names
it, and only there, not on the tests' static server.

Repo: https://github.com/Brychenka/Vitnyr-v2 (branch `main`). This
`site-v2/` folder is the repo root. It has disappeared from local disk twice
(not recoverable from Trash either time); GitHub is its only backup.

`reference/` holds the source material: `onesignaturemove.pdf` (the design
guide v2 was built against) and `vitnyr-brand-identity.md` (colours, type,
logo geometry), whose only durable copies are here. The identity file is
stale on two points (it calls the coach "Leon" and frames English as
IT-first); the decisions below supersede it. Also there: the collage shot
list, the nav-icon design handoff and the portrait grade scripts.

The docs: `BUILD-NOTES.md` is the build log (what changed, when and why,
with the bugs worth remembering). `SITE-PLAN.md` is the one open work order:
the steps still to do and the questions only Igor can answer. Finished work
orders were removed on 2026-11-21; they are in git history.

## Working on this project: one chat per feature

Igor runs each feature or content change as its own chat, with this repo as
the shared backbone. A new chat should:

1. Read this file (loaded automatically), then `SITE-PLAN.md`, and
   `BUILD-NOTES.md` for anything it touches.
2. Branch before changing anything: `git checkout -b feature/<name>` off an
   up-to-date `main`. Don't commit straight to `main`.
3. Verify before calling it done: both themes, both languages, ~375px and
   ~1280px, `prefers-reduced-motion: reduce`, no console errors, no
   horizontal overflow, and the test suite. A preview pane often repaints
   only on demand, so don't trust a single screenshot for anything scroll-
   or time-driven; drive it with real frames.
4. Commit on the branch, then merge to `main` and push, so the next chat
   starts from a `main` that has the feature.
5. If the change is visible, republish the live artifact to the same URL,
   so the link Igor has stays correct.

**Live artifact:** `https://claude.ai/code/artifact/f516ba87-7ade-47a6-b65c-c5944147006c`
("Vitnyr Signature"). It holds all four pages: home (`index.html`) plus
`english.html`, `chess.html`, `climbing.html`, `style.css`, `theme.js`,
`main.js` and `assets/`. Build the bundle with
`python3 tools/artifact/build.py <repo> <out-dir>` (it reads committed files
only and rewrites root-absolute links to relative ones), then publish
`index.html` with the rest as `files` to the same URL. Never edit the
artifact's HTML directly. Read the live artifact before publishing (the tool
enforces this) so a concurrent chat's changes aren't clobbered.

## Running it

Serve the folder and open it:

```
python3 -m http.server
```

Then visit `localhost:8000`. The pages use root-absolute paths (`/assets/`,
`/english/`), so `file://` doesn't work. Fonts, GSAP and Lenis are served
from the repo (`assets/fonts/`, `assets/vendor/`); nothing loads from a third
party.

Tests: `tests/` holds Playwright tests (pytest), run with
`tests/.venv/bin/pytest tests -q` (about 6 minutes; it starts its own static
server; `open_site(path="chess/")` opens a discipline page).
`test_collage_view_switcher` is occasionally flaky and passes on a rerun.
Run the suite before and after a change and read every failure rather than
bulk-updating. Tests are no substitute for looking. `SHARD=2/6` runs one
part of six, so parts can run side by side; GitHub does that on every pull
request (`.github/workflows/tests.yml`). The edge-function tests need
Cloudflare's runner: `npm install --prefix tests --no-save wrangler@4.177.0`.

## Architecture

Shared files, each with one job, plus one HTML file per page:

- **`index.html`, `english/index.html`, `chess/index.html`,
  `climbing/index.html`**: each page's content, both languages inline (see
  i18n). Each carries its own head, JSON-LD and share card and loads the
  shared files by absolute path. The build names those by their content, so
  the `?v=` keys in the source no longer need bumping (`/assets/*` is cached
  for a year: vendor and font files carry their version in the name). **The four-page rule:** the
  masthead and footer are copies, so a change to one goes to all four;
  `tests/test_seams.py` fails if they drift. The contact section shares its
  structure but not its words or its engraving: home and English show the
  English table (`empty-chair`), chess and climbing their own
  (`chess-table`, `training-board`), all in the `.vig--empty-chair` slot.
  That difference is deliberate; don't copy one page's scene to another. `main.js`'s
  initialisers return early when their section is missing, which is how one
  script serves every page. `<!-- SWAPPABLE BLOCK -->` marks where a
  positioning change (Framing A vs. the current Framing B) would be a copy
  edit.
- **`notes/`** is generated: `python3 tools/notes/build.py` builds every
  note, the index, the sitemap entries and the share cards' text from
  `tools/notes/*.py` and the frame of `english/index.html`. Never edit
  `notes/**/index.html` by hand; re-run the generator after changing the
  English page's masthead, contact or footer (a test fails until you do).
  Adding a note: the checklist is in `SITE-PLAN.md` under H4.
- **`english/test/`**: the English level test, three files of its own
  (`index.html`, `test.css`, `test.js`) on top of the shared ones. `test.js`
  runs before `main.js` and writes every screen into `#app`, so nothing in
  `main.js` may hold on to an element in there. Its masthead and footer are a
  fifth copy of the shared ones. Linked from `/english/` and from the end of
  every English note, nowhere else.
- **`theme.js`**: loaded synchronously in `<head>`, render-blocking on
  purpose. Stamps `data-theme` (from the OS setting, or the reader's stored
  choice) and `data-lang` on `<html>` before first paint, writes the
  Russian head tags (and the canonical, where the build hasn't), gates the wordmark on Lora
  having loaded, and fires `vitnyr:langchange` on a language switch.
- **`main.js`**: everything else, in one IIFE. Lenis smooth scroll on
  GSAP's ticker, the IntersectionObserver reveal, the pointer dot (one dot that is the cursor on a fine pointer
  and eases its fill to an accent over a control; colour only, never size),
  and a magnetic pull on non-text controls only (`.tool,
  .origin__mark, .tools__hint`), never on text links. Plus the routed
  collage view and its lightbox, the specimen reveal and permalinks, the
  method cards' keyboard reach, "Test yourself" (English), the who-rows' Telegram
  prefills, the phone contact bar and the line for whoever comes back from
  Telegram (`initSent`).
- **`style.css`**: one `:root` token block (colours, fonts, easing,
  spacing) feeding every rule; no other file defines a colour or a
  duration. The headline's rise and the masthead mark's drawing are CSS
  animations here, so they start with the first paint; don't move them
  behind a script.
- **`functions/tap.js`**: the count of taps on the message links and of finished
  level tests, as totals per day, page and language in Cloudflare's D1
  (`SITE-PLAN.md`, H6). It is anonymous and has to stay so: never send or keep
  anything about the reader, their message or their answers. `main.js`'s
  `count()` does the sending, on the built site only. A Telegram link that
  offers something other than the free trial says so in `data-tap`.
- **`tools/build/`**: what turns the source into the live site, in `dist/`
  only: `site.py` writes `dist/<page>` in English and `dist/_ru/<page>` in
  Russian, names CSS and JS by content (a new shared file goes in its
  `SHARED` list), and moves each large decorative engraving below the hero
  into a file that `engravings.js` puts back as the reader nears it. So on
  the live site a drawing can arrive after `main.js` has run: code that
  reaches inside one waits for the `vitnyr:engraved` event.
- **`assets/collage/`**: the photo view's photographs, two widths each,
  grayscaled at display time by `--collage-filter`. On cream they are also
  multiplied into the page (`--photo-blend`), so a photo's white is `--bg`;
  a new place for photos needs its own `--bg` ground and `isolation:
  isolate` on the frame (`tests/test_photos_on_paper.py`). **Every image is a real
  photo of Igor**; never add stock. Each JPEG has a WebP beside it where
  that is clearly smaller, served through a `<picture>`: after adding or
  replacing a photo, run `python3 tools/images/webp.py` (then the notes
  generator), never hand-write the `<source>`.
- **`assets/engraved/`**: the photo that closes the method section on each
  discipline page, drawn as a line engraving from a real photo by
  `tools/engraving/photo.py`, one file per theme and size. The name carries a
  version (`-v1`): a redrawn plate gets a new one.
- **`404.html`**: served at whatever address was wrong, so every path in it
  is root-absolute. It copies the masthead's mark and switches and the photo
  view's doors, and loads `style.css` and `theme.js`, not `main.js`.
- **`assets/share/`**: the share cards, exported from `share-card.html`
  (`?page=`, `?lang=ru`) at 1200x630; a built Russian page names the `-ru`
  twin. A card whose picture changes takes a new number (`og-share-2`), because
  `/assets/*` is cached for a year. **`tools/engraving/`** generates the engraved
  plates and vignettes; regenerate rather than hand-edit their paths.

### i18n: dual-language DOM, not a template system

Every translatable string exists twice in the static files. The live site
sends only one of the two: the build strips the other and marks the
page `<html data-only="en|ru">`, and the switch then opens the other address
instead of swapping in place (2026-12-19, `BUILD-NOTES.md`). Both paths have
to work, because the tests' server and the artifact serve the static files.
Match internal links in CSS or JS by `href^=`, since Russian pages add
`?lang=ru`. In the files:

- Short strings: `<span data-en="..." data-ru="...">`; `theme.js`'s
  `applyLang()` copies the right one into `textContent`. Never put
  `data-en`/`data-ru` on an element that has child markup (it would be
  flattened); put them on a span inside.
- Longer blocks: twin elements marked `data-l="en"` / `data-l="ru"`, the
  inactive one hidden by CSS. The hero title uses this, so a switch in place
  starts the other language's rise by itself.
- Links whose target differs by language carry `data-href-en` /
  `data-href-ru` (the Telegram prefills).
- `alt` and `aria-label` are English in the file, with the Russian beside
  them in `data-alt-ru` / `data-label-ru`. A photo or label without its twin
  fails `tests/test_build.py`. A button made in `main.js` gets its name from
  `hiddenWords(en, ru)`.

Match whichever pattern the surrounding block uses; don't invent a third.

In Russian write ordinary spaces: the build glues one-letter words and dashes to
their neighbours (`no_stranded_words` in `tools/build/site.py`), so the static
files don't show it.

### The reveal/motion system

One easing curve: `cubic-bezier(.16, 1, .3, 1)`, defined once as `--e` in
CSS and once as the GSAP `CustomEase` `'brand'`. One reveal rhythm
(`.reveal`: 24px rise and fade, 0.9s, 0.08s stagger, once, via
IntersectionObserver). Don't add a second curve or reveal timing; extend the
`D` duration table in `main.js` if a new animation needs a duration.

**Layout must not occupy the transform channel.** The reveal is
`transform: translateY(24px)`, so anything offset or nudged for layout uses
grid placement, margins or `inset`, never `translate`. A layout transform
fights every animation on the same element: `gsap.set('.line__inner',
{y:'110%'})` once put `NaN` in GSAP's transform cache and every later tween
rendered nothing (see `BUILD-NOTES.md`). If a composition can only be built
with `transform`, say so and stop.

Everything animated is additive: with JS absent, GSAP missing or reduced
motion, the page renders fully readable. `.reveal`'s hidden state applies
only under `html.js`, and `failsafe()` in `main.js` force-shows anything
left stuck. An author `display` value beats the UA `[hidden]` rule, so
styles on hideable elements use `:not([hidden])`.

### Colour system (do not add a third colour)

Two fixed pairs, swapped wholesale by `data-theme`:

- `--bg`/`--fg`/`--fg2`/`--rule`: the theme pair (cream, or charcoal).
- `--fg2-large` is the softer grey of the title's big italic line (and of home's
  three subjects as they fade), nothing else: the same grey looks darker on
  thick strokes (2027-01-02).
- `--amber` = the specimen (the mistake under examination), `--green` = the
  target (the correct form, interaction, an outcome). Use the semantic
  names `--ink-specimen` / `--ink-target` in component CSS.

**In the content, amber means a mistake and nothing else** (Igor,
2026-12-24): a link's underline is green, and a line that only separates is
`--rule` or isn't there. Amber stays in the brand's own ink: the mark, the
English and chess doors around it that echo its strokes, the two amber strokes
beside "English" and "chess" in home's title (Igor, 2027-01-02, "for now"),
the scroll line that turns
from amber to green, and the pointer dot.

`--cursor-active-ink` (the pointer dot over a control) is amber on cream
and green on charcoal: an alias to the two inks, not a third colour.

Accents are non-text ink only (rules, underlines, glyphs, display numerals),
**never text under 24px**: amber fails 4.5:1 on cream and green on
charcoal. The one exception, `.mark--specimen` / `.mark--target`, uses the
text-safe `--amber-text` / `--green-text`.

`--offer` is `--green` as a solid ground (6% darker on charcoal), in one place: the message button in a
discipline page's hero (`.page-cta--msg`, a square-cornered speech bubble
without an arrow; Igor, 2026-12-22). It was sage until 2027-01-01, 1.3:1 from the
page. Its words are `--offer-ink`. Don't spread it to other blocks: it works
because nothing else is solid.

`--message` is the ground of one other thing: the contact headline on the four
pages, the same speech bubble grown up, its tail towards the portrait (on home,
the figure at the table). It is `--sage`, green thinned into the page, in both
themes, and `--fg` reads on it. Igor saw it in solid green too and took this
one, and had it instead of a whole green contact section (2026-12-24). The
notes' ending keeps its plain headline.

No gradients, no shadows, no rounded corners anywhere except the cursor dot
(`border-radius: 50%` on `.cursor__dot`), a deliberate exception.

### Wordmark SVG

The masthead and footer Vitnyr mark is hand-placed SVG (paths from the brand
pack, `<text>` at Lora's own advances); never regenerate or redraw it. It is
held at `opacity: 0` until `theme.js` confirms Lora has loaded
(`lora-ready`), because the letters assume Lora's exact widths.

## Outstanding and placeholder content

Search for `PLACEHOLDER`: the chess page has no testimonials
yet, and some note fields wait on Igor. `SITE-PLAN.md` lists what is open
and the questions for Igor. There is deliberately **no
canonical in the source files**: the build writes each language's own (`/`
or `/?lang=ru`) off the x-default alternate, and `theme.js` does the same
where a page isn't built; one `/` for both contradicted the `?lang=ru`
alternate.

## Content and positioning decisions (already made, don't re-litigate)

These came from Igor directly, so nothing in the code says them:

- **Real material only.** No invented clients, results, testimonials or
  statistics, ever. Every claim is real or a clearly marked placeholder.
- **The confirmed facts, worded this way:** 10 years coaching, 100+
  one-on-one clients in English and **200+ clients across all three** (Igor,
  2027-01-02; home's hero and its share card, nowhere else), a **2100 peak rating** in chess, never with "FIDE"
  (Igor, 2026-11-21: his live rating moves between about 1950 and 2100, so
  the site says "peak" and the number links to his Lichess profile,
  `lichess.org/@/yngvibrychenka`), **7c redpoint and Kilter**, said as one
  figure (Igor, 2026-12-22; before that two separate grades). Coaching outcomes, as
  the pages word them: **C2 · IELTS 9** (Igor's own English), **30+
  students to 1800+** (chess), **5,000+ analysed games** (the chess pattern bank), **50+
  climbers back from injury or up a grade** (climbing, and its door on home; Igor,
  2026-12-30: it counts those who recovered or improved, not everyone he has
  coached, so never shorten it to "50+ climbers"). Nothing
  beyond these is asserted about outcomes.
- **The person's name: "Igor Shatsev" in English, "Игорь Шацев" in Russian**
  (Igor, 2026-12-21; it was Latin in both before). Every Russian twin
  (`data-ru`, `data-head-ru`, the Russian alt text, the notes' `*_ru`
  fields) says Игорь Шацев. JSON-LD and the English `og:image:alt` keep the
  Latin name. Vitnyr is the umbrella brand, the name is the person; both stay
  visible.
- **The site may say Igor grew up in Belarus** (Igor, 2027-01-02): one line in
  §03 of the English page. Say no more about his past than he has written.
- **In Russian Igor is "преподаватель английского"**, not "коуч" (Igor,
  2026-12-24); chess and climbing stay "тренер". "Репетитор", the word
  people search for, is only on the English page (its title, the line
  above the hero and the parent's row in §03) and in the home page's description. The English keeps
  "coach" and "tutor".
- **Positioning: Framing B (broad), not Framing A (IT-first).**
- **English is for adults first, and for school students too** (Igor,
  2026-12-24): school English, but not ЕГЭ or ОГЭ, which the page doesn't
  mention at his word. The hero and the reviews speak to adults; §03's For me / For my child switch, its intro,
  the contact text and the search description say the rest.
- **Igor holds the right answer back so the student finds it** (Igor,
  2027-01-02), so no page may say he corrects on the spot. The aim is the four
  steps under the method cards (`.steps`, his carousel of 2026-09-07): he
  catches the mistake, you catch it after, you catch it before, it's gone. They
  are his model, not a research finding: never call them science.
- **Chess and climbing are full disciplines, weighted behind English**, not
  proof that the English method transfers. English leads: first door, the
  page with nine testimonials (all real, from Igor's LinkedIn
  recommendations; climbing has seven, sent to Igor directly and shown
  whole, 2026-12-30; the two in Russian show only on the Russian page, and
  the seven in English are translated there, each marked «Перевод с
  английского»: never a translation without the mark, Igor, 2026-12-22).
  The mark is a switch to the original (Igor, 2026-12-30): mark the
  English paragraph `data-original="en"` and the build keeps it.
- **A home page that sends people to a page per discipline** (2026-10-31).
  Home: hero (all three disciplines in the headline: "Mistakes don’t / fix
  themselves." / "Ошибки сами / не исправятся."), §01 the mark with three
  doors (`#origin`), the reviews, the "See me at work" photo strip with the
  notes strip (`#work`; after the reviews since 2027-01-02, Igor), §02 the
  method's five names, §03 contact, which ends on the name story and its rune
  stone (`.namestory`, right above "Your move"; Igor, 2027-01-02). Every
  sentence on a discipline page must make sense to someone who only wants
  that discipline, and the page ends on contact: the closing "bridge" to the other two was removed
  (2026-11-23, Igor: redundant with the masthead and home), and so was
  "How sessions run" (2026-11-23): format and place live in the contact
  text, who it's for under "Which of these is you?", so a discipline page
  runs 01-04. The masthead's three icons always link to the discipline
  pages; "Photos" and "Notes" are text links. New blocks are unnumbered,
  so the counts stand.
- **"Плато" is off the home page** (Igor, 2027-01-02): people told him "Каждое
  плато — это привычка" sounded odd. Chess and climbing say «застряли» in §03
  too. The climbing headline keeps «плато», a climber's word. The English page
  and the level test still have it in a few Russian lines, not decided yet.
- **The photo view is a routed view inside the home page**, not a separate
  page: `#collage`, deep-linkable; Back closes it, focus moves to its
  heading. **It has no bar of its own**: the site's masthead stays on screen
  above it, with "Photos" underlined and the icons opening the discipline
  pages as everywhere (Igor, 2026-12-15). The way back is "Igor Shatsev /"
  above the title; the three group links sit beside the count. Three groups,
  **English, then chess, then climbing**, unnumbered.
- **Contact channels: Telegram, the page's own, then email, in that order**
  (Igor, 2026-12-22; email also stands as "or by email" under the CTA, and in
  Russian under the hero's button on the three discipline pages, because
  Telegram links mostly fail from Russia; Igor, 2027-01-02). The
  page's own is LinkedIn on home and English, Lichess on chess and Instagram
  on climbing; LinkedIn came off those two because the profile is about
  English (Igor, 2026-12-30). Notes follow their shelf. Telegram's line says
  "I usually reply within a day".
  **One price, "from $20"** ("от 20 $"; per session on climbing), in two
  places on each discipline page: a fourth figure in the hero's facts row
  and the second of the contact text's three parts (`.terms`: the trial, after
  that, what to write; 2027-01-01) (Igor, 2026-12-21). No other prices, and
  none on home. Home doesn't repeat the offer: none in its hero or at
  the end of the photo view (Igor, 2026-12-15: too many "message me"s).
  Every contact section says what happens next (message,
  30-minute trial, a plan).
- **The Google rating ("5.0", 15 reviews; read off the listing 2026-12-30)**
  stands on one line under the English page's message button and under the
  reviews on home, linked to the listing. It ages: change both together
  (`tests/test_said.py`). Not on chess or climbing unless some of those reviews
  turn out to be about them.
- **A review stands once on a page** (Igor, 2027-01-01): the English page's
  ninth is under its opening (`#said`), so it isn't in the row. Climbing does
  the same with Vlad's (6a+ to 7a), Igor's pick (2027-01-02).
- **The theme follows the OS** until the reader picks one with the theme
  control.
- **Motion and the pointer:** Igor likes the magnetic pull on controls and
  the ticking numbers, but the facts row they animated was removed and
  the counter code with it; don't propose re-adding it.
- **Five specialist passes** (colour, logo, copy, type, motion) were done
  once (`BUILD-NOTES.md`); reuse the pattern for a change that touches
  several disciplines, not for a narrow one.
- **Not doing** (Igor and the council threw these out): an AI chat
  assistant, a booking calendar, a general blog, an Armenian version, video
  backgrounds or more motion, invented chess or climbing reviews, a third
  colour, splitting the brand. Real `/ru/` URLs and a template build are
  deferred until Igor asks (see `SITE-PLAN.md`).
