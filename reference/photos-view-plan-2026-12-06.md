# The photo view (`#collage`): review and execution plan

6 December 2026. Built on `feature/photos-view` the same day (Igor: "Build as
planned", yes to decisions 1-3). See BUILD-NOTES "The photo view as
chapters" for what shipped and what changed on the way.

## What I checked

- The view at 375 and 1280px, light and dark, plus the enlarged view.
- The rest of the site as it stands after the last two days: home §01 and its
  doors, "See me at work", the notes strip, the photo pairs on the discipline
  pages, the contact sections.
- The code: `index.html` (#collage), `style.css` (collage, view, lightbox),
  `main.js` (the lightbox and the view's reveal), `tools/engraving/vignettes.py`.
- The photo files themselves, and the 94 tests that cover the view.

Four facts shape everything below:

1. **The photos are small files.** The sharpest copy of each is 900px wide (the
   three 3:2 climbing frames are 1200px), and the originals aren't on this
   Mac. So no full-width hero photos on desktop: anything wider than about
   730px goes soft on a retina screen. The discipline pages already show these
   photos at about 555px, so roughly that size is safe.
2. **There's a finished engraving nobody uses.** The hero's still life (a
   stack of books with a knight on top, a coil of rope in green, a pair of
   climbing shoes) is all three disciplines in one plate. It left the hero on
   20 Nov only to make room for the portrait. Igor never turned it down. It's
   still in the generator (`still-life`).
3. **The reveal is already there.** The photos wipe up into view as you
   scroll (tested), so the view doesn't need new entrance motion.
4. **The open question from 6 Sep.** It was decided to give each group one
   photo shape (English 3:2, chess square, climbing 4:5), but that was never
   built. The rows the view uses now give every photo in a row the same
   height, which fixes the misalignment that decision was meant to solve. This
   plan keeps the mixed shapes, so the 6 Sep decision gets retired. **Igor's
   yes needed.**

## The ideas, reviewed

| # | Idea from the first pass | Verdict | Why |
|---|---|---|---|
| — | Fix the "2 / 15" counter on top of tall photos | **Keep** | A real bug. |
| 1 | An engraving for each group | **Change** | The group labels already carry a discipline glyph, and three more drawings would compete with the photos, which are the point of this page. Engravings belong at the threshold, not between photographs: **one plate, the still life, at the opening.** |
| 2 | Headings like the rest of the site | **Keep, and go further** | The empty right half beside each heading is the problem. Filling it with a photo solves it with content, not decoration (see the chapter layout below). |
| 3 | A proper ending | **Keep** | Every other page ends on a next step. This one ends on blank space. The ending reuses the home page's doors copy word for word, so there are no new claims. |
| 4 | Plate numbers 01–15 | **Keep, small** | Numbered plates are how engraving books work, and the enlarged view already counts "2 / 15". Mono, grey, tiny, so they read as a catalogue and not as decoration. |
| 5 | A lead photo per group | **Keep, reshaped** | Not a full-width hero (fact 1). The lead sits beside the heading, and the heading stays pinned while the group's photos scroll past it. |
| 6 | Swipe rows on phones | **Drop** | Carousels hide most of the photos on a page people opened to see photos, and they fight the vertical scroll. Replaced by a two-column contact sheet that shows everything and roughly halves the length. |
| 7 | A sticky tab bar | **Change** | A second sticky bar eats about 120px of a phone screen. Instead, the jump icons already in the view's bar get a you-are-here underline: the same `.tool__now` mark the masthead uses for the current page. No new UI. On phones the contact sheet makes the page short enough that the icons aren't missed. |
| 8 | Colour on hover in the grid | **Drop** | Colour is the reward for opening a photo, and the enlarged view already handles it (tested on hover and on touch). Turning it on in the grid spends the reward early and makes the view less calm. |
| 9 | The photo grows into the enlarged view | **Keep, last, gated** | The most "Photos app" moment on the list, and the view already uses View Transitions for the door morph. It ships only if it's clean in Chrome and Safari. Otherwise it's dropped. |

**New ideas, from looking again:**

| Idea | Verdict | Why |
|---|---|---|
| **Chapters with a pinned heading** (desktop, ≥1024px): heading, intro and label stay put in the left third while the group's photos scroll up the right two thirds | **Do** | It fills the empty half, gives each group a cover (the lead photo), and keeps the site's left reading edge. It's a familiar Apple product-page pattern and needs no animation. |
| **Contact sheet on phones**: under each group's lead, the photos sit two across as squares, the way the Photos app grid works, and open uncropped | **Do** | The phone page goes from about 7,300px to about 4,500px with nothing hidden. Captions stay. |
| **The lead bleeds to the screen edges on phones** | **Do** | One full-width photo per group gives the phone page a rhythm (cover, then the sheet). |
| **A count under the title**, "15 photographs", like "29 notes" on the home notes strip | **Do** | It uses an existing pattern. Putting "15" in the numbered-label slot instead was considered and rejected: that slot means "section 01" everywhere else. |
| **Swipe in the enlarged view on phones** (left/right for next/previous, down to close) | **Do** | Today a phone can only tap the small arrows, which is the biggest usability gap in the view. |
| **The caption sits right under the enlarged photo on phones** | **Do** | It currently sits at the bottom of the screen, about 180px below the photo. |
| Alternate the lead left and right in each group | Drop | It looks templated and moves the headings off the left edge every group. |
| Words in the group intros link to their photos ("a call, a club, an article") | Drop | Clever but hidden: nobody hovers a sentence expecting a photo, and the words don't match every photo. |
| A new engraving (a camera on a tripod) | Drop | The still life already exists and says "three disciplines" better than a camera does. |

## The design, in one picture per width

**Desktop, 1024px and up**

```
 PHOTOGRAPHS                                     ┌──────────────────────┐
 The process, photographed:                      │  still life engraving │
 a call, a chess match, a climbing wall.         │  books+knight · rope · │
 15 photographs                                  │  shoes                 │
                                                 └──────────────────────┘
 ─────────────────────────────────────────────────────────────────────────
 [book] ENGLISH          │ ┌────────────── lead 3:2 ──────────────┐
 The coaching itself…    │ │  the bench, waving at the call         │
 There's no classroom…   │ └────────────────────────────────────────┘
   (pinned while the     │ 01  Starting an online lesson…
    photos scroll)       │ ┌──── 4:5 ────┐ ┌──── 4:5 ────┐
                         │ │ the club     │ │ the article  │
                         │ 02 Running…      03 Breaking down…
 ─────────────────────────────────────────────────────────────────────────
 [board] CHESS …   (same pattern: lead "over the board", a pair, a trio)
 [hold] CLIMBING … (lead "coaching at the wall", a trio, a pair)
 ─────────────────────────────────────────────────────────────────────────
 Where do you want to start?
 English                 Chess                     Climbing
 For when you…  →        For kids and adults… →    For climbers under 7a… →
```

**Tablet, 600–1023px:** the heading block stacks above its photos, and the
rows run the full width (as now, regrouped).

**Phone, under 600px:**

```
 PHOTOGRAPHS
 The process, photographed…
 15 photographs
      [still life, small]
 ───────────────
 [book] ENGLISH
 The coaching itself…
 There's no classroom…
█████ lead, edge to edge █████
 01 Starting an online lesson…
 ┌──────┐ ┌──────┐
 │ sq.  │ │ sq.  │   ← squares, two across;
 └──────┘ └──────┘     a tap opens the whole photo
 02 Running…  03 Breaking…
 (an odd last photo spans both columns at its own shape)
```

**The groups, regrouped** (the leads are all 3:2 and, where a photo exists,
show coaching):

| Group | Lead | Then |
|---|---|---|
| English | 01 bench, start of an online lesson | pair: 02 club · 03 article |
| Chess | 04 over the board | pair: 05 mid-move · 06 park board; trio: 07 travel set · 08 Cascade · 09 carved set |
| Climbing | 10 coaching at the wall | trio: 11 next hold · 12 harness · 13 at the crag; pair: 14 on rock · 15 the board from the floor |

The numbers follow the order you see the photos in, and the enlarged view
counts in the same order.

## Execution plan

Branch: `feature/photos-view`, off `main` at 1092421. One commit per step, so
any step can be reverted alone. Steps 1–6 are the build. Step 7 is optional.
Steps 8–10 are verification and docs.

### Step 0: baseline
- Branch. Take before shots: 375, 768, 1024, 1280 and 1600px × light/dark × EN/RU, plus the enlarged view.
- Run the four collage test files, and the full suite in the background under `caffeinate -i`. Record the pass count.

### Step 1: the enlarged view (independent of the layout work)
- `main.js` (`initCollageLightbox`): the counter moves out of the top of the
  screen into the caption row, as `02 / 15` in mono before the caption. The
  `.lightbox__count` class stays, so the tests keep finding it. Its absolute
  positioning (and its `translateX`) goes.
- `style.css` `.lightbox`: rows `minmax(0, auto) auto` with
  `align-content: center`, so the caption sits under the photo on every screen.
  Keep the image's max-height maths so tall photos still fit.
- Swipe, with pointer events, touch only: a horizontal move of 40px or more
  that's mostly sideways goes next/previous, and a downward move of 80px or
  more closes. The photo doesn't follow the finger. The change uses the
  existing crossfade, so there's no new motion. Two-finger pinch is ignored.
- Captions: the lightbox reads `data-en`/`data-ru` from the inner caption span
  (see step 2) instead of from `<figcaption>`.

### Step 2: markup (`index.html`, `#collage` only)
- Opening: `.view__open` holds the label, h1 and a new
  `<p class="view__count"><span data-en="15 photographs" data-ru="15 фотографий">`,
  plus `<figure class="vig vig--still-life" aria-hidden="true">` with the SVG.
- Each `.view__group` gets two children: `.view__head` (label, h2, both
  intros) and `.view__photos` (one `.collage__fig--lead`, then the
  `.collage__row`s listed above). Climbing's `.collage__pair` goes, so all
  three groups use one construct.
- **i18n catch:** each `<figcaption>` has `data-en`/`data-ru` on itself
  today, and `applyLang()` would wipe out a number span placed inside it. So
  every caption becomes
  `<figcaption><span class="fig__no">01</span> <span data-en=… data-ru=…>…</span></figcaption>`.
- `sizes` on every image is rewritten for the new widths (the lead is about
  57vw from 1024px, a pair half that, a trio a third). The `noscript` copies
  get the same changes.
- Closing: `<nav class="view__end" aria-labelledby="view-end-title">` with
  the h2 "Where do you want to start?" / "С чего начнём?" and three links to
  `/english/`, `/chess/` and `/climbing/`, each with the name, the door's own
  line (copied word for word from home) and an arrow. It uses a new class, not
  `.door`, so the home doors' scripts and view-transition names stay out of it.

### Step 3: layout CSS
- **≥1024px chapters:** `.view__group` becomes a grid,
  `minmax(0,1fr) minmax(0,2fr)`, with the gap from `.sec__head`
  (`clamp(40px,6vw,90px)`). `.view__head` gets `position: sticky`, sitting
  just below the bar (the bar's height plus 24px), inside the view's own
  scroll container. It's tested there, because the bar already sticks the
  same way. Rows keep their equal-height maths, inside the right column.
- **600–1023px:** the head stacks above the photos and the rows run the full
  width.
- **<600px contact sheet:** `.view__photos` becomes a 2-column grid. Rows get
  `display: contents`. Non-lead slots become `aspect-ratio: 1`, with
  `object-fit: cover` and an `object-position` set per photo where a face or
  hand would be cut (checked one by one in step 9). The last photo in a group
  with an odd count spans both columns at its own shape. The lead takes
  negative margins out to the screen edges, and its caption stays in the
  gutter.
- Captions: the mono `.fig__no` in `--fg2` with a gap of about 0.6em, and
  the caption text unchanged.
- Opening: the `.sec__head` columns (1.05fr/1fr) from 900px, with the still
  life in the right column at about 170–220px tall. On phones it sits under
  the count, centred, at about 110px.
- Closing: the same one-row pattern as the contact channels (three columns
  from 1100px, stacked rows with 1px rules below that, names at
  `--fs-serif-m`). It obeys the one-rule-per-boundary block and ends on one
  gap, like every other section since yesterday.
- All offsets use grid, margins or `inset`, never `transform` (the reveal
  owns it). Remove the dead `.collage__pair` rules.

### Step 4: the engraving
- Generate it fresh: `python3 tools/engraving/vignettes.py still-life`. Never
  hand-edit it. Inline it as the other plates are inlined.
- Bring back its CSS from the 20 Nov hero version (`git show e4f4986`), re-sized.
- Check both themes: the rope is in the target ink and the shoe strap in the
  specimen ink, both decorative only, which the colour rules allow.
- The opening isn't a `.reveal` target that the view's observer would miss.
  Use the view's own reveal hook, or leave it static.

### Step 5: you-are-here in the view's bar
- Add `<span class="tool__now" aria-hidden="true">` to the three jump buttons.
- `main.js`: an IntersectionObserver with the view as its root watches the
  three groups (a band about 40% down the screen). The group in the band gets
  `aria-current="true"` on its button. A jump click sets it at once. It
  changes nothing below 401px, where the icons are already hidden.
- CSS: `.view__bar .tool[aria-current="true"] .tool__now { display: block }`,
  the same mark as the masthead's current page, faded with `--t`.

### Step 6: copy
- New strings: "15 photographs" / "15 фотографий". The closing heading and
  the three lines are reused from home, so nothing new is claimed. Nothing
  else changes.

### Step 7 (optional, gated): the photo grows into the enlarged view
- On open, give the clicked image and the lightbox image the same
  `view-transition-name` inside `document.startViewTransition`, then clear it
  (the same clean-up pattern as `test_door_morph_clears_its_view_transition_name_after_opening`).
  Close runs in reverse.
- Off under reduced motion, without the API, or in a hidden tab, using the
  same fallbacks the view's own transition has.
- **Gate:** smooth in Chromium and WebKit, with no flash of the grey photo
  turning colour mid-flight and focus still landing right. If any of that
  fails, drop the step and say so.

### Step 8: tests
- Update: the `.collage__pair` test becomes "every figure is in the lightbox
  sequence in DOM order". The counter strings become `02 / 15`. The ratio-box
  test is measured at ≥600px, where the photos keep their shapes.
- Add:
  - The plate numbers run 01–15 in DOM order and match the lightbox count.
  - At ≥1024 the heading stays pinned while its photos scroll, and the head
    and photo columns don't overlap at 1024/1280/1600 in EN and RU.
  - At 375 the non-lead tiles are square, two across, the odd last photo
    spans both columns, and the lead touches both screen edges.
  - The enlarged view always shows the whole photo (no crop).
  - The caption sits within 40px of the enlarged photo at 375 and 1280.
  - The counter doesn't overlap the photo.
  - Swipe left/right/down works on a touch context and does nothing on a
    mouse.
  - The bar's current-group mark follows the scroll.
  - The closing links go to the three pages and are named in both languages.
  - The still life is `aria-hidden`.
  - The view has no horizontal overflow at 375 in RU.
  - The view's height at 375 is at most 5,000px.
- Keep green: the 94 existing collage tests (reveal, wipe, lazy load,
  `noscript`, inert, focus, routing).

### Step 9: verification by eye
- The same matrix as step 0, before and after, side by side.
- Crop review: all 15 squares at 375, by eye, adjusting `object-position`
  where needed.
- Pinned column: the longest RU heading (English) at 1024px. Its column has
  to fit on a 768px-tall laptop screen. If it doesn't, the head unpins below
  800px of height (`@media (min-height: 800px)`).
- Reduced motion, keyboard only (Tab through the photos, Enter, arrows,
  Escape), touch emulation for swipe, no console errors.
- The full suite under `caffeinate -i`.

### Step 10: wrap-up
- Bump the cache keys (`style.css`, `main.js`) on all four pages. Add a
  BUILD-NOTES entry. Update the 6 Sep ratio memory note to say retired, if
  Igor agrees.
- Show before and after. Merge and push only on Igor's word. The artifact
  stays at v76 unless he asks.

## Decisions for Igor

1. **Retire the 6 Sep one-shape-per-group decision** and keep mixed shapes in
   equal-height rows? (Recommended: yes.)
2. **Square crops on phones** in the grid, with the whole photo when opened?
   (Recommended: yes. It's what makes the phone page half as long.)
3. **Step 7, the grow-into-view transition:** build it behind the gate, or
   skip it?
4. Optional: if the original photos are on your phone, sending the three lead
   photos at full size would let the leads go bigger and stay sharp. The plan
   works without them.
