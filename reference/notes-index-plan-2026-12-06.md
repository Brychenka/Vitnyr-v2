# The notes index as chapters: plan (2026-12-06)

**Status:** approved 2026-12-06 with the recommended answers to the four
decisions at the end, then reviewed once more before building (see
"Review before building"). Built on `feature/notes-chapters`. Same pattern as the photo view
(`reference/photos-view-plan-2026-12-06.md`, merged 67eb404).

## What's wrong now

Looked at `/notes/` at 1280 and 375, light, English, reduced motion.

1. **One flat list.** 29 notes, newest first, 6,700px on desktop and
   7,000px on a phone. Each row already names its kind (13 vocabulary,
   9 grammar, 5 pronunciation, 1 register, 1 stress), but a reader who wants
   pronunciation has to scroll past all of it. The list grows with every
   note, and this is the page search engines send people to.
2. **The hero is half empty on desktop.** Title and one sentence on the
   left, nothing on the right. Every other page has a picture in its
   opening; this one is the only main page without an engraving.
3. **"01 · Notes" says nothing.** It's the only numbered label on the page
   and it repeats the title right above it.

What already works and stays: the rows themselves (the reader's mistake in
mono, amber to green, the title under it as the punchline, the whole row one
link), the note pages, the contact ending, the notes strip on home and
English.

## Fixed limits (from the tests and from 27 Nov)

- **The newest note's mistake line stays on the first screen**, phone and
  desktop, both languages (`test_the_first_note_is_on_the_first_screen`).
  Room left today: about 90px on a 375×780 phone, about 160px at 1280×800.
  Everything added above the first row has to fit inside that, or replace
  something that's there.
- **Nothing that asks for a booking above the list**, and no `.sec__head`
  restating the hero (`test_the_index_asks_for_nothing_above_the_notes`).
- **The notes strip** on home and English reuses the ledger classes. Every
  new rule is scoped to the index (`.sec--ledger`), so the strip doesn't
  change.
- **Generated page.** All of it is done in `tools/notes/build.py`, never in
  `notes/index.html` by hand.
- **Not in the artifact.** The artifact holds the four main pages only, so
  there's nothing to republish for this.

## The plan

### 1. Branch and baseline · S

`git checkout -b feature/notes-chapters` off `main`. Run the suite and keep
the result to compare against.

### 2. Three chapters, made by the generator · M

In `build.py`, one `CHAPTERS` table: id, English and Russian name, a
one-line lede in both languages, and which kinds belong to it.

| Chapter | Kinds | Notes |
|---|---|---|
| Grammar · Грамматика | Grammar | 9 |
| Words · Слова | Vocabulary, Register | 14 |
| Sound · Звук | Pronunciation, Stress | 6 |

- Order: **Grammar, Words, Sound**. Grammar first keeps the newest note
  ("I am agree") as the first row on the page, so the first-screen rule
  holds without a trick.
- Inside each chapter, newest first, as now (`ORDER`).
- Each chapter is a `<section id="grammar|words|sound">` with a label, an
  `h2` and its lede. Ledes, drafts for Igor:
  - Grammar: "Where Russian grammar shows through the English sentence." /
    «Где русская грамматика просвечивает сквозь английскую фразу.»
  - Words: "Words that look right and mean something else." /
    «Слова, которые кажутся верными, а значат другое.»
  - Sound: "What Russian does to English sounds and stress." /
    «Что русский делает с английскими звуками и ударением.»
- A row shows its own kind only when it differs from its chapter's name
  ("Register" in Words, "Stress" in Sound); otherwise just its count line
  ("agree · 6 forms"). No more GRAMMAR repeated nine times under a Grammar
  heading.
- A note whose kind isn't in `CHAPTERS` stops the build with a message
  (same pattern as `test_the_generator_fails_loudly_when_the_contact_changes_shape`).
  Update the add-a-note checklist in `SITE-PLAN.md` H4.
- JSON-LD: the `ItemList` follows the page order (the test already demands
  that), so it loses its "newest first" claim.

### 3. The contents line replaces "01 · Notes" · S

Where the label sits now, one mono line in the label's size:

> 29 notes: Grammar 9 · Words 14 · Sound 6

Each chapter name is a link to its section (hairline underline, the same
hover as the masthead's text links). Counts and the Russian plural
(`ru_count`) come from the generator. It costs the same height as the
label it replaces, so the first screen keeps its 90px.

No second sticky bar: the masthead is already fixed, and two bars on a
phone is one too many.

### 4. Chapters side by side from 1024px · M

The photo view's layout, so the two libraries read as one family:

- **≥1024px:** each chapter is a two-column grid, `minmax(0,1fr)
  minmax(0,2fr)`. The head (label, h2, lede, count) on the left, pinned
  while its rows pass (`position: sticky`, under `html.js` and
  `min-height: 640px` only, the same offset as the photo view). Rows on the
  right.
- **Rows in the right column:** the left meta column goes; the count line
  moves under the title in mono, the arrow stays on the right. Three text
  columns (head, meta, mistake) would be one too many.
- **Below 1024px:** heads stacked above their rows. On a phone the head is
  the label line plus the h2 at `--fs-serif-m`, the lede under it; nothing
  pinned.
- Rules: one hairline per boundary (`tests/test_rules.py`); a chapter's
  last row gives back its padding with its rule, as elsewhere.
- No new motion: heads and rows use the existing `.reveal`.

### 5. An engraving for the opening · M

A new `notebook` maker in `tools/engraving/vignettes.py`, in the same
hatching as the still life: an open exercise book on a table with a
pencil. On the page, one handwritten line (wavy strokes, no letters) has a
word struck through in amber, with a caret and the correction above it in
green: the mistake and the target, the site's two inks doing their usual
job, as non-text ink.

- **≥900px:** in the empty right half of the hero, bottom-aligned with the
  sentence, height like the photo view's still life
  (`clamp(150px, 15vw, 210px)`). The desktop first screen has 160px to
  spare, and this adds no height: it fills space the hero already has.
- **Phone:** beside the title only if it fits there without adding height;
  otherwise desktop only. The first-screen test decides.
- `aria-hidden`, themed through the ink tokens like every other vignette,
  regenerated rather than hand-edited.
- If it doesn't hold up next to the other engravings, it doesn't ship;
  steps 2–4 stand on their own.

### 6. Tests · S

- Change `test_every_note_is_in_the_ledger_newest_first`: chapters in
  order, newest first within each, every note exactly once, JSON-LD in page
  order. (A deliberate change: the order is what this step changes.)
- New, in `tests/test_notes_chapters.py`:
  - the contents counts match the rows, in both languages;
  - each contents link lands on its chapter;
  - a row shows its kind only when it differs from its chapter;
  - an unknown kind fails the build;
  - side by side at 1024, 1280 and 1600; stacked at 768 and 375;
  - the head is pinned at 1280 and not pinned without JS;
  - no sideways scroll at 375;
  - the engraving is there and hidden from screen readers.
- Existing tests that must stay green unchanged: the first-screen test, the
  strip tests, `test_the_index_asks_for_nothing_above_the_notes`, the
  no-JS test, the generator-is-up-to-date test.

### 7. Look, then show Igor · S

- Both themes, both languages, 375, 768, 1024, 1280, 1600, reduced motion
  on and off, no JS. Screen-by-screen shots, not one full-page capture
  (pinned heads need real scrolling).
- The beauty check from `SITE-PLAN.md` 0.3. Honest answer to "longer
  without being clearer?": the phone page grows by about 250px (three
  heads instead of one label). The trade is a way in by kind.
- `BUILD-NOTES.md` entry, H4 checklist updated. Before/after sheets to
  Igor; merge on his word.

## Review before building (2026-12-06)

A second read against the code changed seven things. Where they conflict
with the steps above, these win.

1. **The Words lede said "sound right"**, which blurs into the Sound
   chapter right below it. Now "look right".
2. **No label on a chapter head.** The label would only repeat the
   heading, and the notes pages already have a test that forbids exactly
   that. A head is the heading, its lede and a mono count ("9 notes").
3. **The headings are h3, under the existing hidden h2 "All notes".** h1
   Notes, h2 All notes, h3 per chapter: no skipped level, and the strip
   and tests that look for `#notes` keep working.
4. **One row shape at every width inside the chapters:** the mistake, the
   title, then the count line under it; the arrow on the mistake's line.
   On a phone the mistake moves up one line, which gives the first screen
   back about 20px for the contents line.
5. **The contents links need real tap targets.** Text at label size is
   about 14px tall; each link gets block padding to at least 24px
   (WCAG 2.2 target size) without making the line taller than the label
   it replaces.
6. **The pinned head sits under the masthead (`--head`).** The masthead
   only hides on scroll below 603px, and nothing pins below 1024px, so
   the offset never leaves a gap.
7. **`reversed` comes off the list** and the JSON-LD `ItemList` drops its
   "newest first" order: the page is grouped now, newest first only within
   a chapter.

## Considered and dropped

- **A filter or toggle by kind.** Hides notes from no-JS readers and
  search engines, adds state, and 29 rows don't need it. Chapters plus the
  contents line do the job with plain links.
- **Numbering the notes like the photo plates.** Notes keep arriving at the
  top, so every number would shift with each new note.
- **"New" badges.** They go stale, and several notes only carry a month,
  not a date. The strip on home and English already shows the three newest.
- **A second sticky bar with a scroll-spy.** The masthead is fixed already;
  on a phone the two would eat the screen. The pinned head on desktop says
  where you are.
- **Search.** Not at 29 notes.

## Decisions for Igor

1. **Three chapters** (Register under Words, Stress under Sound), or one
   per kind, five in all, two of them a single note? Recommended: three.
2. **Order Grammar, Words, Sound**, which keeps the newest note first? Or
   biggest first (Words)?
3. **The chapter names and ledes** above, English and Russian, as drafts.
4. **The engraving:** the open exercise book with a struck word and a
   correction, or no engraving?

Size: about one session. One commit per step.
