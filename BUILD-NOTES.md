# Vitnyr v2 — "One Signature Move" build

Built against `onesignaturemove.pdf`. Phase mapping below, then what still
needs you. v1 (four static pages) is untouched in `../site/`.

    index.html   style.css   theme.js   main.js   assets/   favicon.ico

Run it: `python3 -m http.server` in this folder, then open localhost:8000.

## Guide phases

| Phase | Guide asks for | Built |
|---|---|---|
| 0 | Static HTML/CSS/JS, GSAP + ScrollTrigger + Lenis via CDN | done, versions pinned — ScrollTrigger since dropped, see deviation 2 |
| 1 | Real content before design | reused the voice-checked v1 copy, RU + EN |
| 2 | Two typefaces, type scale, judged at rest | Lora display / Inter body / JetBrains Mono for labels and specimens |
| 3 | Smooth scroll + one reveal rhythm | Lenis; 24px rise + fade, 0.9s, 0.08s stagger, once, at 20% into view |
| 4 | Pick ONE signature move | custom cursor + magnetic targets — the guide's own recommendation for limited content |
| 5 | Polish pass | hover / focus-visible / active on every control, scaleX underlines, one curve everywhere |
| 6 | Respect the reader | prefers-reduced-motion path, no layout shift (18 collage images added Stage 3, all `loading="lazy"` + ratio-boxed) |
| 7 | Ship | not deployed — see below |

`cubic-bezier(.16, 1, .3, 1)` is the only easing on the page, as `--e` in CSS
and a matching GSAP CustomEase in JS, so the two never drift apart.

## Three deliberate deviations from the guide

1. **No `mix-blend-mode: difference` on the cursor.** A difference blend over
   charcoal invents colours the brand doesn't own, and the brand forbids a third
   colour. The cursor is a flat dot that eases its fill to the accent ink over
   interactive elements instead (green, or amber inside `#specimen`) — colour
   only, no size change (reworked at C14; was a green ring). The active ink is
   `--cursor-active-ink`: target green on charcoal, specimen amber on cream
   (C15); `.is-specimen` inside `#specimen` stays amber in both.
2. **ScrollTrigger is not loaded at all.** Reveals were always on an
   IntersectionObserver — a scroll-position tween sits at opacity 0 if its rAF
   loop never runs, and an observer is the right shape for "has this entered
   view once". That left ScrollTrigger driving three counters and nothing else,
   so the counters moved onto the same observer and the plugin came out: 40KB
   less, one scroll mechanism instead of two. Lenis still drives the scroll.
3. **Two accents kept off small text.** The section numbers and the eyebrow
   separators started amber/green and were moved to neutral: amber is 3.07:1 on
   cream and green 3.58:1 on charcoal, both below the 4.5:1 floor at 12px.
   Accent colour lives in ink — rules, glyphs, the display numerals. (One
   narrow, later exception: see "Accent-as-text exception" below.)

## What still needs you

- **Contact handles.** Telegram, LinkedIn, Instagram are `@TELEGRAM_HANDLE`-style
  placeholders with a "fill in" chip. Replace the `href` and the visible text
  together; delete the `.ch__todo` span.
- **Domain + share card.** `og:url` and `og:image` are marked PLACEHOLDER in the head.
- **A portrait, if you want one.** The build is typography-led because the brand
  bans stock photography and no real photo was supplied.
- **Client stories.** None invented. Nothing in the page claims anything beyond
  8 years, 100+ clients, a 2100 chess rating (stated without FIDE, as you asked),
  and 7c — redpoint indoor, and a 7C Kilter boulder.
- **Positioning.** Still Framing B. The hero and the "who this is for" block are
  marked `SWAPPABLE BLOCK`; Framing A is a copy edit, not a rebuild.
- **The `#origin` ("Name & mark") section's etymology needs your sign-off.**
  `reference/vitnyr-brand-identity.md` defines the mark's geometry and colours
  but never states what "Vitnyr" means or where it comes from. The section
  currently reads it as Old Norse `vit` (sense, understanding) + `nýr` (new) —
  a proposed compound, not a sourced one. Confirm, correct, or replace before
  this ships; "real material only" applies to etymology the same as to client
  claims. The mark's "V and Y fused" reading stays the *official* one per the
  brand file; the "three strokes = three disciplines" reading is Igor's own
  addition on top of it, not a replacement, per his 2026-09-05 direction.
## The five specialist passes

**Colour.** Accent is semantic, not decorative: **amber marks the specimen** —
the thing being examined — and **green marks the target**: an interaction, a
progression, an outcome reached. Nothing else gets colour. Five shipping
contrast failures were found and fixed by moving accent out of text and into
ink. Cream was judged not too bright: the hex is right, the hairlines were
under-weighted. At `.16` the cream rules read ~7% weaker than charcoal's `.14`;
`.20` matches on both contrast (1.482 vs 1.466) and lightness step (ΔL* 14.36
vs 14.45).

**Logo.** The lockup is `clamp(176px, 13vw, 208px)`, and the masthead's height
is derived from it rather than guessed. The mark's ink is only **67% of its SVG
box** — the remaining 33% *is* the brand's required quarter-height clear space,
so the box must never be trimmed to the ink. Conversion, if you need it:
mark ink height = 0.18416 x lockup CSS width.

**Copy.** Run through the humanizer pass: less pitch, fewer stock constructions,
no claim the page can't stand behind. The hero headline is the one rewrite
rejected — the trifecta stays, by your call.

**Type.** Inter / Lora / JetBrains Mono confirmed as the right three, but the
roles were tightened: the eight 12px labels moved from mono to sans (mono at
label size was texture, not meaning), and mono now means one thing only —
**quoted linguistic material**. `font-synthesis: none` so no weight or slope is
ever faked. The wordmark is held at opacity 0 until `document.fonts.load` says
Lora is real, because it is live SVG text sitting at Lora's own advances and
would otherwise paint a redrawn wordmark in a fallback face.

**Motion.** Audited and rebuilt where it was wrong:

- The hero `<h1>` could stay invisible forever on a background-tab load. Every
  timed thing now waits behind a first-frame gate, and a re-armed guard shows
  the headline outright if it is ever still masked 2.5s after a play.
- `playHero()` ran twice on a cold load, the second call snapping mid-flight
  lines back. Guarded on language, and the initial language stamp is no longer
  treated as a change.
- Reveals were observed **per section**, so items up to 1059px below the fold
  had already finished animating before they were scrolled to. Now observed per
  element, ordered by screen position, with the stagger chain capped at 4 beats.
- `has-cursor` was applied before a cursor existed, hiding the native pointer
  with nothing in its place. It now goes on with the first real pointer move.
- Magnetic pull was a hard snap: `.channels a` sat pinned at maximum across
  97.3% of its width with a 24px sign flip across the centre, while
  `.langswitch` barely moved, and a diagonal reached 17px on a 12px setting.
  The field is now normalised to each element's own size and the **vector** is
  scaled rather than each axis clamped, so 12px is a real ceiling. Measured
  after: pinned across 24.9% instead of 97.3%, no sign flip, `.langswitch` moves
  7.9px, nothing exceeds 12px, and displacement returns to 0 continuously at the
  field edge instead of dropping off a cliff.
- `getBoundingClientRect()` ran on every mousemove, forcing a reflow and feeding
  the element's own displacement back into its next reading. Measured once on
  enter, with the current translate subtracted.
- The reset `gsap.to` fought the live `quickTo`. It is now the same tween,
  retargeted to zero.
- The skip link scrolled but never moved focus, which is the entire point of a
  skip link. Fixed for every in-page link.
- The cursor's `quickTo` double-smoothed an already-lerped value; it is a
  `quickSetter` now. Its rAF loop parks itself when the dot has caught up
  instead of running forever.
- `will-change` was permanent on 12 elements, including under reduced motion.
  Asked for on hover, and on the hero lines only while they are moving.
- Five duration tiers, and nothing between them.
- One genuine easing exception, marked in the stylesheet: the scroll cue's
  `nudge` loop. `--e` is an ease-out, and an ease-out on a keyframe loop that
  returns to its start snaps at the midpoint. A symmetric hint needs a
  symmetric curve, so that one is `ease-in-out`.

One bug surfaced that predates the audit: `gsap.set('.line__inner', {y:'110%'})`
was hitting the hidden-language twins, and a percentage of a zero-height box
leaves `NaN` in GSAP's transform cache — after which every later tween on those
elements renders nothing. The Russian headline would have stayed masked after a
language switch. Only the lines actually on screen are tweened now.

## Copy/colour re-audit (2026-09-05)

The copy and colour passes above predate the collage view (built 2026-09-04/05),
so its text had never been through either. Re-ran both against the whole page
as a check, not a rebuild:

- **Colour.** Clean. Every accent use still traces to the specimen/target rule:
  the four `.facts .n` numerals and the wordmark are the only places colour
  sits directly on text, and both clear the WCAG large-text 3:1 floor at their
  30px/56px sizes. Everywhere else — the `.mark` phrases, the wrong/right rows
  — colour stays in non-text ink (underline, border, glyph), per the 24px rule
  already documented above. No new colour was introduced.
- **Copy.** The collage lede (`#collage .view__lede`, EN+RU) had a run-on: "What
  goes here is how Igor Shatsev actually works: ... — and the two places the
  same method gets tested" mixes a manner-clause with a place-list off one
  "and", which the rest of the page's shorter sentences don't do. Tightened to
  "What's here is Igor Shatsev at work: ... — the two places the same method
  gets tested" in both languages. Also added the view's first `.mark`
  (`a rating and gravity` / `рейтингом и гравитацией`) so it echoes the same
  motif the Disciplines section states ("two things that don't negotiate: a
  rating, and gravity") — six marks on the page now, still exactly one
  coloured. See the `.mark` comment in `style.css`. No other section needed a
  copy change; the original humanizer pass already holds up.

## Accent-as-text exception (2026-09-05)

The line above ("still exactly one coloured [mark]") no longer holds — this
same day, later, added a second, narrower exception to deviation 3 above
("Two accents kept off small text"). Recorded here rather than editing that
entry, so the reasoning survives instead of just the outcome.

**What changed.** Two places now put accent colour directly on text under
24px, where it had never been used as text before:

- The Method section's one target phrase (`.mark--target`) lost its
  underline and is now green text outright.
- Inside each Specimens wrong/right pair, the exact word responsible for
  the error is amber, and the exact word that fixes it is green
  (`.mark--specimen` / `.mark--target` on a bare `<span>`, no `.mark`).

**Why these and nothing else.** An earlier draft the same day coloured
several more "key" words — the hero's "grammar drills", a list/sentence
contrast in Feedback Loops — and both were cut. Neither is a specimen under
examination or a target reached; colouring them was decoration borrowing
the specimen/target costume without the meaning, and it diluted the two
places where colour is actually load-bearing. The bar that survived: colour
only the word that *is* the specimen or *is* the target, never a word that
merely feels important.

**Contrast, done properly.** Deviation 3's numbers are correct but
incomplete — they only checked the ink hex reused as-is, which fails 4.5:1
in exactly one theme per colour (green 3.58:1 on charcoal, amber 3.07:1 on
cream). The fix isn't picking a theme to leave broken: `--amber-text` /
`--green-text` (top of `style.css`, one definition per theme) are the same
hue tuned to clear 4.5:1 specifically in the theme where the ink hex
doesn't — amber darkened for light, green lightened for dark — while the
ink hex itself keeps carrying every non-text use (rules, glyphs, the
wordmark) completely unchanged. Verified: 7.41:1 (amber/dark), 4.50:1
(amber/light, tuned), 4.50:1 (green/dark, tuned), 5.62:1 (green/light).

**Honest argument against.** The blanket rule was simpler and already
verified once; this trades it for two more custom hex values a future
palette change has to remember to re-tune, and for a naming split
(`.mark--target` now means two different things depending on whether it's
paired with `.mark`). Worth it here because the specimen/target section is
the page's actual teaching mechanism and scans measurably faster in colour
— but this is not a licence to colour more words elsewhere on the same
reasoning; re-read the "why these and nothing else" note above first.

**Superseded the same day.** The tuned `--amber-text` numbers above assumed
amber still swapped per theme (`#D99B3F` dark / `#B07C24` light). The
"single darker amber" fix later that day (see below) fixed `--amber` at
`#B07C24` everywhere, which changes what `--amber-text: var(--amber)`
resolves to in the dark pair — it now resolves to `#B07C24` there too,
still clearing 4.5:1 (4.9:1, down from 7.41:1, still comfortably over the
floor) so no further change was needed, but the "7.41:1 (amber/dark)"
figure above is stale. `--green-text` is untouched by that fix.

## Collage nav icons (2026-09-05)

Design handoff (chess checkerboard-corner / screw-lock carabiner / open book,
final set chosen in that file's turn 4) copied into
`reference/design_handoff_collage_nav_icons/` — it lived only in `~/Downloads`
as a loose zip first, same failure mode `reference/`'s other two files were
copied in to avoid. Implemented the "looks" half only, per Igor's request:
SVG paths pasted verbatim into `nav.tools`, `.tool` class and its existing
underline/hover reused as specified, no new colour values.

Testing this at 375px surfaced a real bug, not a hypothetical one: flexbox
was shrinking the wordmark `.lockup` below its brand-mandated 176px floor to
make room for the new icons, rather than letting `.tools` overflow. Fixed
with `flex: none` on `.lockup` (`style.css`) — the mark holds its width now,
`.tools` gives way instead. Once protected, Cream/RU plus three icons at the
handoff's own coarse-pointer touch-target padding (44px targets) don't fit
in one row below ~600px no matter how tight the gaps get, so below that width
`.tools` wraps onto its own right-aligned line and `--head` grows to match
(same media query, `style.css`). Verified no horizontal overflow at 320 /
375 / 600 / 601 / 1280px, both themes.

**Behaviour half (2026-09-05).** The "behaviour" section of the handoff is
now done — Igor: *"take the nav bar icons and attach them to the respective
place on the collage … make transition smooth."* Each button gained
`data-collage-jump="chess|climb|en"`; `main.js` `initCollageView()` wires
them to open `#collage` (via the same `pushState` + `sync(false)` the
`data-collage-open` link uses) and then `view.scrollTo({ top, behavior })`
to that group — `behavior: 'smooth'` normally, `'auto'` under
`prefers-reduced-motion`. The scroll runs synchronously in the click
handler, not inside a `requestAnimationFrame`: `applyOpen` has already
flipped `.collage-open` (visibility/opacity only, so geometry is live) and a
deferred frame can be suspended in a background tab. The scroll target is the
group's **`.label`** (not the group's edge) minus the sticky `.view__bar`
height minus a 16px gap, clamped at 0 — the label carries the clicked glyph,
so it's what should arrive at the top; anchoring to the group edge instead
parks the label below its 44–88px `padding-top`, which only reads right when
you scroll in. Focus then moves to the group's `<h3>`, which gained
`tabindex="-1"` and the same `:focus` / `:focus-visible` outline pair as
`#collage-title`. The click handler also `focus()`es the button before
opening, so `applyOpen` captures it as `returnFocus` and Back returns to the
icon in every browser (a plain mouse click doesn't focus a `<button>` in
Safari). Each group's `.label` gained the matching glyph (`.label--glyph`
wrapper + `.label__mark`, path data echoing the masthead but not locked to
it — the label copy is the smaller, quieter instance — sized `1.15em` off
the 12px label, inked `--fg2`). The buttons' `aria-label` / `title` stay
English-only, matching the doc's other structural labels (`nav aria-label
="Site"`, the lockup) — `theme.js` localises visible text, not `aria-label`.
Verified: jump + focus for all three from cold and warm state, both themes,
EN/RU (glyphs persist across the language switch), 375 / 1280, deep-link
still lands focus on `#collage-title`, Back / Esc / browser-back unaffected,
no horizontal overflow.

`test_collage_nav_icons.py` updated in the same change: the accessible-name
list now expects the action phrasings ("Jump to the chess photographs" …),
and `test_icon_buttons_have_no_click_wiring_yet` is replaced by
`test_icon_buttons_jump_to_their_collage_group` (parametrized per domain)
plus `test_icons_do_not_open_the_view_on_load`. (The `…_17px` size test was
renamed to `…_19px` on `main` in a separate commit before this landed.)

## Collage → three domain groups (2026-09-05)

Igor asked the collage view to stop being one mixed grid and become three
labelled sections — **English, then chess, then climbing** (the site's order:
English is the offer, the other two prove the method transfers). Each group
carries ~6 placeholder figures, so the view goes from 6 reserved boxes to 18.

- **Composition retired.** Stage 2's asymmetric 12-column grid with one
  deliberate overlap is gone. Each group is now a plain repeating grid —
  1 column, then 2 at ~600px, then 3 at ~900px — no offsets, no negative
  margins, nothing in the transform channel. `--collage-drop-a/b/d` and
  `--collage-overlap` deleted; `--collage-gap-x/y` added. Base
  `.collage__fig / __slot / __wait / figcaption` and the three ratio
  modifiers were reused unchanged.
- **Structure.** Three `<section class="view__group">` inside `.view__body`,
  each with an unnumbered `.label` domain word, an `<h3>` (`id` =
  `collage-en / -chess / -climb`, `aria-labelledby` target), a one-line
  `.view__group-lede`, and a `.collage.collage--group` grid. The router's
  focus target (`#collage-title`, the `<h2>`) is untouched, so `main.js`
  needed no change.
- **No `.reveal` added.** The collage view has never used the reveal system
  (it is display-toggled, not scrolled into); all motion stays Stage 4. This
  keeps `test_a11y`'s "no hidden reveals" invariant clean.
- **Copy.** The `.view__lede` was reworded from "two places" to "the three
  places the same method gets tested: an English lesson, a rated game, a
  graded climb" (its one `.mark`). New h3s + per-group ledes carry the
  confirmed facts in their own words — 2100 rating without "FIDE", "7c
  redpoint" and "7C Kilter" kept distinct. Every RU string is a model draft,
  flagged for Igor in `collage-shotlist.md`.
- **Shot list rewritten** to v2: `reference/collage-shotlist.md` now lists 6
  shots per domain at a fixed 2×`4:5` / 2×`3:2` / 2×`1:1` mix, new filenames
  (`en-* / chess-* / climb-*`), and a revised weight budget (≤90 KB per `@2x`
  WebP, ≤1.6 MB total). `collage-plan.md` gained a Stage-2-reopened note.
- Tests: no changes needed. `test_collage.py` is behavioural (routing, focus,
  inert, no-JS fallback); `test_i18n`'s parity sweep and `test_layout`'s
  collage-overflow check cover the new nodes automatically.

## Collage Stage 3 — placeholder images (2026-09-06)

Igor: real photos are weeks out, *"use stock photos and move on with the
stages … we'll replace them later."* So Stage 3 shipped against **temporary
stand-ins, not photographs of Igor** — a documented, bounded exception to the
"real photographs of Igor Shatsev only" rule in `collage-shotlist.md` and
`CLAUDE.md`'s real-material rule. The exception is scoped:

- **Repo + local preview only.** The live "Vitnyr Signature" artifact is
  **not** republished off this — a link other people open must not show
  stand-in people under Igor's first-person captions. Artifact republish
  waits for the real shoot (`collage-plan.md` Stage 6 already says so).
- Sources: `en-02`–`en-05` from Openverse (CC0 1.0); the other 13 from
  `loremflickr.com` (Flickr-CC proxy) after Openverse rate-limited the batch.
  Full provenance + the swap contract in `assets/collage/PLACEHOLDERS.md`.
- Every `<img alt>` is empty and no `<figcaption>` names the stand-in — the
  captions describe the *intended* shot and come true when the real files land.

What actually changed in the build (this part is real and stays):

- 18 `.collage__wait` hairline boxes → `<img>` with `srcset` (`450w`/`900w`),
  `sizes`, explicit `width`/`height` per ratio, `loading="lazy"`,
  `decoding="async"`. The `<picture>`/WebP half of the Stage 3 spec is deferred
  to the real-photo swap (no WebP encoder on the build box; JPEG-only stand-ins
  aren't worth a `<source>` that gets rewritten anyway).
- `en-01` stand-in retired: the figure goes back to the shot list's `--32`
  and the slug becomes `en-01-call`, restoring English to the 2/2/2 ratio mix.
- Ratio classes untouched, so the box is reserved before decode — **zero CLS
  holds**: measured 238×159 / 238×238 / 238×298 boxes identical before and
  after the images loaded.
- Grayscale is the existing per-theme `--collage-filter` token; `.collage
  __slot:has(img)` drops the chip padding. Both already in CSS from Stage 2 —
  no CSS change this stage.
- Weight: 1.52 MB across the 18 `@2x` JPEGs (budget ≤1.6 MB). Four detailed
  `1:1`/`4:5` tiles sit at 100–137 KB, over the ≤90 KB per-image line — fine
  for throwaways, to be met by real optimised WebP at swap time.
- Verified: `#collage` open, all 18 resolve (200 from the static server; the
  preview pane doesn't fire `loading="lazy"` without compositing, so they were
  force-loaded for the check), no console errors, no horizontal overflow at
  375 / 1280, grayscale filter live in both themes, RU captions render.
- Tests: still behavioural, no change. `test_layout`'s collage-overflow check
  and `test_i18n` parity cover the new `<img>` nodes.

**Note for the swap:** the view's own intro still reads *"Ни стоков, ни
постановки"* / "No stock, no staging" — true again only once the real photos
are in. Don't republish the artifact before then.

## Collage Stage 4 — motion (2026-09-06)

The 18 tiles now run the page's one reveal rhythm — 24px rise + fade, 0.9s,
the `brand` curve, 0.08s stagger, capped at 4 beats, fired once — off the
**collage view's own `overflow:auto` root**, not the document viewport.

Why a second observer instead of just adding `.reveal`: `#collage` is
`position: fixed; visibility: hidden` until it opens, so the page's
viewport-rooted observer would report all 18 as "in view" at load and burn
the whole entrance while nobody is looking (this is the exact reason Stage 2
recorded *not* adding `.reveal`). So:

- `buildReveals()` now excludes `#collage` (`!el.closest('#collage')`), and
  the batch→stagger step is factored into a shared `fireReveals()` so both
  observers run the identical rhythm.
- `armCollageReveals(view)` — called once from `applyOpen()` on first open —
  strips the shipped `.is-in`, then observes the tiles with an observer whose
  `root` is the view (`rootMargin: '0px 0px -10% 0px'`). It also calls
  `armFailsafe()` so a missed tile is still force-shown.
- Tiles **ship `class="… reveal is-in"`** in the markup: visible with JS
  absent, under `prefers-reduced-motion` (the existing `@media reduce`
  neutraliser already covers `.reveal`), and while the view is closed — so
  they never count as a "stuck" reveal in `test_a11y` / `test_motion`.
  `armCollageReveals` early-returns under reduced motion, leaving `.is-in` on.
- `applyClose()` puts `.is-in` back on every tile, so a reopen lands on a
  settled view rather than a half-run stagger; tiles the observer hasn't
  reached yet stay observed and still catch up on scroll.

No parallax (Stage 4's optional half): nothing here needs it, and it would be
the first thing on the page to put layout in the transform channel of a
grid. No CSS change — `.collage__fig` takes the existing `.reveal` rules as
is; `transform: translateY(24px)` on a grid item is paint-only, so **zero CLS
still holds**. GSAP/ScrollTrigger untouched (ScrollTrigger stays out).

Tests: four added to `test_collage.py` — tiles visible before open + excluded
from the page set, reveal-on-scroll inside the view, inert under reduced
motion, settled on reopen. Full suite green.

## Collage Stage 5 — signature move / polish: nothing added to the tiles

Stage 5's brief was to decide *whether* the tiles join the signature move
(custom cursor + magnetic targets), recommend before wiring, and accept "we
added nothing" as an outcome. They get nothing, on purpose:

- **The tiles aren't interactive.** They're supporting imagery in a captioned
  `<figure>` — no link, no click target, `alt=""` with the `<figcaption>`
  carrying the words. A hover or magnetic affordance would advertise a
  behaviour that isn't there.
- **`data-magnetic` on an image tile reads as a bug**, not an affordance —
  the plan's own caution. The magnetic vector is normalised to element size
  and capped at 12px; on a ~460px tile that is a small, unexplained drift.
- **No focusability.** Adding `tabindex` would plant empty keyboard stops
  with nothing to do at them.
- **No grayscale→colour on hover.** The obvious portfolio move, but colour is
  a governed resource here (`--collage-filter` is the deliberate constraint,
  amber/green carry meaning) — reversing it on hover breaks that on the
  page's largest elements.

The signature move is already present in the view where it belongs: the
custom cursor renders above it (`z-index 90` vs the view's `60`), and
`.view__back` + the view-bar `.themeswitch` already carry `data-magnetic`.
No code change this stage; nothing to re-verify beyond the coarse-pointer
floor the suite already holds (`has-cursor` never applies, native pointer
never hidden at 375px).

## Collage Stage 6 — verify + document (2026-09-06)

Ran CLAUDE.md's step-3 checklist over Stages 3–5:

- Playwright suite **90 passed** (4 new collage-reveal specs; 10 pre-existing
  `.themeswitch` strict-mode failures on `main`, from the collage-view theme
  switch, fixed in the same series).
- Both themes: grayscale `--collage-filter` resolves in Cream and Charcoal.
- Both languages: RU captions + ledes render; `test_i18n` parity green.
- 375 and 1280: no horizontal overflow (`scrollWidth === clientWidth` on the
  view and the document at both); grid collapses 3→1 column cleanly.
- `prefers-reduced-motion`: tiles sit at rest, `armCollageReveals` early-
  returns (`test_collage_reveals_are_inert_under_reduced_motion`).
- No console errors. Zero CLS (ratio boxes measured identical before/after
  decode).
- Diff audit (`0604b8c..HEAD`, code files): no new hex, gradient, shadow, or
  `border-radius`. `style.css` untouched since Stage 2.

**Not done, on purpose:** the live "Vitnyr Signature" artifact is **not**
republished — it stays on the pre-placeholder version until real photos of
Igor land. Merge of `feature/photo-collage` to `main` + push is left for
Igor's go-ahead (the branch also carries `584a167`, the `Claude outputs/`
edit intermediates he asked to keep on a branch).

**Cosmetic, placeholder-only:** a few LoremFlickr stand-ins carry a small
baked-in `cc` badge / attribution strip in the corner. Gone when the real
files replace them; not worth re-fetching a throwaway over.

## Collage view theme switch (2026-09-06)

Igor: *"Make a collage page also have a cream/charcoal switch."* The open
collage view is `position: fixed; z-index: 60`; the masthead (which carries
the only Cream/Charcoal control) is `z-index: 40`, so once the view was open
the theme couldn't be changed. Fix: a second `.themeswitch` button in the
`.view__bar`, grouped with Back inside a new `.view__tools` flex cluster
(`gap: clamp(16px, 3vw, 30px)`) that mirrors the masthead's `.tools` row —
footmark holds the left, tools sit at the right. Reuses the `.tool` class
(same 12px uppercase, `--fg2`, green `::after` underline) and `data-magnetic`,
so it's the masthead button in a second place, not a new style.

`theme.js` changed from `querySelector('.themeswitch')` to `querySelectorAll`
in both `labelTheme()` and the DOMContentLoaded click wiring, so every
`.themeswitch` is labelled and wired and the two stay in lockstep. No new
storage, no new state — both buttons call the same `save(THEME_KEY, …)` +
`applyTheme()`. The RU label path (`Крем` / `Уголь`) already came from
`labelTheme()`, so the collage button localises for free. `langswitch`
stays masthead-only (out of scope; Igor asked for theme only).

Verified: switch from inside the open view flips both button labels and the
`data-theme` attribute, persists across navigation (localStorage), both
languages, 375 / 1280, no console errors, bar doesn't overflow at 375px.
Live artifact "Vitnyr Signature" rebuilt from current repo files and
republished to the same URL.

## Awwwards-jury review, Stage 2 — reveal + payload fixes (2026-09-06)

A jury-style pass over the finished build ("Vitnyr Jury Sheet", 33 findings)
was turned into a staged plan ("Vitnyr Work Order"), both published as
artifacts outside this repo. Stage 1 (pull the placeholder photos, restore
the shot list's own documented empty-box state) is **deliberately skipped for
now** — the work is a draft nobody has asked to publish yet, so there is no
artifact hold to lift. Stage 2 is the two blockers that don't touch the
collage photos at all:

**B3 — the scroll cue was invisible until you'd already started scrolling.**
`.hero` is `min-height: 100svh`, so `.hero__foot` (the `.stand` paragraph and
`.scrollcue` link) sits near the bottom of the viewport at rest. `buildReveals()`
ran every `.reveal` off one `IntersectionObserver` with `rootMargin: '0px 0px
-20% 0px'` — correct for content below the fold the reader hasn't reached,
but it cuts a dead zone across the bottom 20% of the viewport, and the hero
foot sat inside it. Proved at 800/900/1080px viewport heights before touching
code: `.scrollcue` measured `opacity: 0` at rest at all three. Fix: the hero's
`.reveal` elements (`el.closest('.hero')`) are handed to a second observer
with `rootMargin: '0px'` — the true viewport — while everything else keeps
the `-20%` margin. `main.js`'s `fireReveals()` is unchanged and shared by
both observers, so the stagger rhythm is identical either way.

**B4 — the 18 collage figures downloaded on every visit, never displayed.**
The `#collage` view is `opacity: 0; visibility: hidden`, not `display: none`
(needed so the fade-in transition has something to animate), and the
browser's native `loading="lazy"` schedules by distance from the viewport —
a `position: fixed; inset: 0` panel over the same viewport reads as "close
enough," so all 18 images fetched on ordinary page load regardless of the
`lazy` hint. Measured: 1,231 KB of images on a visit that never opens the
collage. Fix: the figures ship as `data-src`/`data-srcset` (inert to the
browser's own loader) with a `<noscript>` sibling carrying the real
attributes for the no-JS path; `main.js`'s `applyOpen()` now calls
`promoteCollageImages(view)` on first open, copying `data-src`/`data-srcset`
onto `src`/`srcset` so the fetch only happens once someone actually looks.
Built now rather than deferred to the real-photo swap — the same bug returns
the moment the placeholders are replaced with heavier real photographs, and
the `<img>` markup shape (data-src, noscript twin) doesn't change either way.

Both bugs were reproduced as failing tests against pre-fix `main` before the
fix landed (`git stash` the two source files, run the new specs, confirm red,
restore, confirm green) rather than asserted from reading the code:
- `test_motion.py::test_hero_foot_is_visible_at_rest_without_scrolling` (800 /
  900 / 1080) — failed at 800 and 900 pre-fix (`.scrollcue` opacity 0), passed
  at all three post-fix.
- `test_collage.py::test_collage_images_are_not_fetched_before_the_view_opens`,
  `test_collage_images_promote_and_fetch_on_first_open`,
  `test_collage_images_have_noscript_fallback_in_markup` — 15 of 18 images
  fetched on load pre-fix (LoremFlickr URLs vary, so the exact count isn't
  stable — the `0` assertion is what matters), 0 noscript fallbacks in the
  markup; 0 on load / 18 on open / 18 fallbacks post-fix.

Full suite: **96 passed** (90 + 6 new). No `<picture>`/WebP/AVIF work here —
that's still the real-photo swap's job (`collage-shotlist.md`), and nothing
in this stage's markup shape needs to change when it happens.

**Not done:** the live "Vitnyr Signature" artifact is not republished — the
placeholder-photo hold from Collage Stage 3 stands regardless of Stage 2's
own changes, and this stage's work is a draft, not something Igor has asked
to ship yet.

## Awwwards-jury review, Stage 3 — accessibility pass (2026-09-06)

Seven findings (C1–C4, C7, P5, P11), branch `feature/a11y-pass`. Same hold as
Stage 2: not republished, draft only.

- **C1 — language switch missing from the collage bar.** The open view sits
  above the masthead (z-index), so its `.themeswitch` copy (added earlier)
  was the only Cream/Charcoal control reachable while it's open — but there
  was no `.langswitch` there at all, so a Russian-reading visitor stuck in
  English inside the view had no way back without leaving it. Added a second
  `.langswitch` to `.view__tools`; `theme.js`'s `applyLang()` and its click
  wiring changed from `querySelector('.langswitch')` to a `querySelectorAll`
  loop, the same pattern `labelTheme()` already used for `.themeswitch`, so
  every copy stays labelled and wired. Six existing tests drove the single
  masthead button with a bare `.langswitch` selector, which now matches two
  elements and throws in Playwright's strict mode — rescoped to
  `.masthead .langswitch`; added a test that actually clicks the in-view
  copy and confirms the language, the masthead's own copy, and the group
  heading underneath all follow.
- **C2 — text touch targets under the 24px WCAG 2.2 minimum.** Measured
  `.themeswitch`/`.langswitch` at 76×23 / 19×23 and `.view__back` at 70×31
  on a coarse pointer, beside icons calculated to exactly 44×44. Extended
  the icons' existing `@media (pointer: coarse)` block: `padding-block` for
  height (keeps the flex row's baseline from moving — no `height` property
  involved) plus a small `padding-inline` on `.tool`, since two letters at
  12px can't reach 24px width through vertical padding alone. Order in the
  stylesheet matters — `.tool--icon`'s own coarse rule has to come after
  `.tool`'s or its uniform 12.5px would be overwritten. New tests hold both
  axes to ≥24px for all three controls on a `has_touch` context.
- **C3 — heading levels skip and duplicate.** `#collage-title` was an `h2`
  and its three group headings were `h3`s, both one level under where they'd
  sit if `#collage` were a real page — which the routing already treats it
  as (CLAUDE.md's "behaves like its own page" note). Promoted title to `h1`,
  groups to `h2`, and wrapped `.view__body` in `<main id="collage-main">`
  (the site's own `<main id="main">` keeps its id — the two are never both
  exposed, since `#app` goes `inert` while the view is open and the view
  itself is `visibility:hidden` while closed). `test_single_h1_and_main_landmark`
  asserted a raw DOM count of 1, which the new architecture makes 2 by
  design; rewrote it to check what's actually reachable (no `inert`
  ancestor, not `visibility:hidden`) rather than raw count, and added the
  mirror case for the view open.
- **C4 — §05 "Who this is for" skips straight to four `h3` rows with
  nothing governing them.** Every other section pairs its `.label` with a
  `.sec__head` `h2`; this one didn't, leaving four answers with no question
  a heading-level screen-reader pass would land on first. Added
  "Which of these is you?" / "Какой из этих случаев — про вас?" as a new
  `h2`, following the section's existing dual-`data-l` pattern. New copy,
  not yet Igor-reviewed — flagged the same way the shot list flags its own
  draft copy.
- **C7 — the origin mark's focus ring was suppressed outright.** The three
  `.origin__hit` buttons are invisible, oversized rectangles laid over the
  glyph so touch and keyboard both have a real target; a ring drawn on one
  of them wouldn't trace anything visible, so `:focus-visible { outline:
  none }` was the whole answer, relying on the dim/active glyph contrast
  alone to mark focus — which isn't a focus indicator. Moved the ring to
  `.origin__mark` (the `<figure>` a reader can see) via
  `:has(.origin__hit:focus-visible)`, already an established pattern in this
  file (`.collage__slot:has(img)`). New test confirms the ring appears on
  the figure and stays off the hit rectangle itself.
- **P5 — the register specimen's hidden labels overstated the claim.** The
  third specimen ("Register, not grammar") is grammatically fine on its
  "wrong" line — the fault is pragmatic, not a grammar error like the other
  two — so labelling it "Incorrect:" alongside them was inaccurate. Gave it
  its own visually-hidden pair, "Reads as:" / "Better as:"; the other two
  specimens keep "Incorrect:"/"Correct:" since those are real grammar
  errors. Updated `test_specimen_rows_have_text_equivalent_for_correctness`
  to expect both pairs and to check the register specimen specifically.
- **P11 — alt text was deferred wholesale to the real-photo swap.** Wrote a
  bilingual draft (EN/RU) for all 18 frames directly into
  `collage-shotlist.md`, beside each shot's brief, so alt text lands with
  the file instead of being drafted after the fact under time pressure. Flagged
  alongside the shot briefs as a model's first pass — Igor's to confirm, not
  yet wired into `index.html` (there's nothing to wire it to until the real
  files replace the placeholders).

The findings with real logic behind them (the h1/main landmark split, the
origin-mark focus ring, the specimen labels, the touch-target sizes) were
confirmed failing against pre-fix `main` before the fix landed, not just
asserted from reading the code. Full suite: **101 passed** (96 at the end of
Stage 2 + 5 new).

## Awwwards-jury review, Stage 4 — commit to the three ideas (2026-09-06)

The one stage that changes the ceiling rather than the floor: C10, C11, C5,
C6, C13, branch `feature/signature-moments`. Two decisions were put to Igor
before building — the specimen redesign's size (there wasn't really a
choice on the table, more a go/no-go on the largest single visual change in
the plan) and the cursor fix's shape (two real alternatives) — both
confirmed before writing any code.

- **C10 — the specimens, the page's own "showpiece," ran at 14px mono in a
  cramped third of a 1320px page.** Rebuilt `.specs` as full-width rows —
  same shape as `.rows` in section 05 (hairline stack, one column of
  content beside another rather than stacked) — with the wrong/right
  sentence pair in its own `.spec__lines` wrapper at `clamp(17px, 1.7vw,
  20px)` and the explanation beside it instead of below. The ✕/✓ glyph
  moved to `em` sizing so it scales with the pair instead of sitting
  fixed-small next to now-larger text. New tests hold the pair to ≥17px and
  check the two columns actually sit side by side at ≥900px, stacked at
  375px.
- **C11 — the specimen's wrong/right lines had no gap between them.**
  `.wrong` and `.right` are adjacent `.line-spec` boxes with padding but no
  margin, so a 2px amber rule ran straight into a 2px green one with zero
  space between — one stroke changing colour halfway down, right where the
  error/fix distinction is the entire point of the device. Fixed with
  `.line-spec + .line-spec { margin-top: 12px }` — margin between the two
  boxes, not padding inside either. New test measures the gap.

  **Correction, caught before shipping this note:** the first pass of this
  stage misread C11 as being about the origin mark instead — its amber V and
  green stem *do* meet at a shared vertex and read as one two-tone shape
  where overlapping fills touch, but that's a different defect this sheet
  never separately numbered. The keyline described below was built and
  tested under the wrong label; it stays, because it's real and the tests
  for it are real, but it's C5's fix extended, not C11. This entry and the
  code comments were relabelled once the mistake surfaced.
- **C5 — two defects in the same mechanism, plus one extra fix alongside
  them.** Dimming was `opacity: .32`, which blends with whatever renders
  behind a shape — including the *other* glyph part it overlaps at the
  mark's shared vertex. Replaced with explicit solid
  `--amber-dim`/`--green-dim` tokens per theme (full opacity, a real colour
  that can't bleed into a neighbour), landing close to the old opacity look
  by design. Separately, the stem carried a `scale(1.1)` on activation that
  the two arms structurally can't get (they're clipped halves of one shared
  path; scaling would tear the clip from the mark underneath) — dropped
  instead of extended, so colour is the one feedback channel all three hit
  regions share. Alongside both: a thin `--bg`-coloured `stroke: 1.25px` on
  every `.glyph__part`, painted last in DOM order (the stem sits after both
  arms), cuts a clean edge at that same overlapping vertex without moving a
  single path coordinate — the "never redraw this mark" rule holds, since
  it's the interactive `.origin__mark` instance carrying the class, not the
  wordmark. New tests check the dimmed fill is solid (`opacity: 1`, an exact
  token colour), that the stem's `transform` no longer changes on
  activation, and that the keyline's `stroke` resolves to `--bg`.
- **C6 — the mark's resting state was neutral, not a choice.** `clearPaint()`
  stripped every class, so before any hover/focus (and permanently, under
  reduced motion, where the idle hint never runs) the glyph sat at equal
  weight and the stat panel was blank. English is the offer; chess and
  climbing are proof it transfers, not equal-weight alternatives.
  `clearPaint()` now calls `paint('english')`, and is itself called once at
  `initOrigin()` init so the default is established from the first frame,
  not just after the idle hint's own cycle ends. New test checks the state
  immediately at load, before any scroll or interaction, so it can't pass by
  coincidence with the hint's own preview (which also opens on English, but
  only once the mark is scrolled into view).
- **C13 — `cursor: none` applied to every element, so hovering plain body
  copy showed no cursor at all: no native I-beam, no signal that text is
  selectable.** Two options were put to Igor: scope the suppression to
  interactive surfaces, or keep it universal and give the dot a text state.
  Chose the former (recommended): `cursor: none` now applies only to
  `html.has-cursor a, button, [data-magnetic]` — the same `HOT` selector
  `initMagnetic()`/`initCursor()` already used for the ring effect — so the
  native cursor, I-beam included, returns everywhere else. The dot's own
  visibility moved from a JS-tweened opacity gated on any mouse movement to
  a CSS rule gated on `cursor-active` (`html.has-cursor.cursor-active
  .cursor { opacity: 1 }`), so it now only ever appears near a real control
  instead of trailing the pointer for the whole session. Two new tests:
  plain text keeps a real cursor, and the dot's opacity follows hot/not-hot
  hover state precisely.

All ten new tests with real logic behind them were confirmed failing against
pre-fix `main` before landing the fix — including the real C11 gap, re-run
against the version of `main` this stage had already merged, to confirm the
mislabelling had actually left it unfixed. Full suite: **111 passed**
(101 + 10 new).

**Not republished:** same hold as Stages 2 and 3 — the placeholder-photo
freeze from Collage Stage 3 is unrelated to this stage's changes but still
stands, and this remains a draft.

## Awwwards-jury review, Stage 5 — composition & rhythm (2026-09-06)

Nine places where a grid meets uneven content and loses, or a rule and a
weight don't say what they mean: C8, C9, C12, P9, P10, P12, P13, P14, P15,
branch `feature/composition-pass`. Re-read the actual work-order text for
every item before touching code, not just the paraphrase from earlier in
this project — the C11 mislabelling in Stage 4 was exactly the failure mode
of trusting a reconstruction over the source.

- **C8 — nothing to do.** The one-ratio-per-group decision (Collage Stage 1)
  already gives `.collage--group` a plain repeating grid that aligns evenly
  at one/two/three-up with six identical crops per group. Kept on the sheet
  as a pointer, not a task.
- **C9 — the contact handle was the smallest, furthest thing in its own
  row.** "Telegram" sat at 44px Lora against the left margin; "@yngvil" sat
  13px mono up to ~950px away at the right — three rows that read as a
  table missing its middle column, with the one piece a reader actually
  needs both the faintest and the most distant. Rebuilt `.channels a` from
  a two-column grid to a flex row: the handle (`.ch__v`, bumped to
  `clamp(14px, 1.5vw, 17px)`) now sits directly behind the platform name in
  one `.ch__text` unit, and the right edge it gave up carries `.ch__arrow`
  — the same two-copy travelling-arrow device `.proof__arrow` already uses,
  reused rather than reinvented. New tests check the gap between name and
  handle, and that the arrow sits at the row's right edge.
- **C12 — two rule widths with no stated relationship.** `.sec`'s own
  top border spans its full 1320px box; `.mechanisms`/`.specs`/`.domains`/
  `.rows`/`.channels`/`.proof` sit inside that box's own `--gut` padding, so
  their dividers drew `--gut` narrower on each side — not a deliberate
  second tier, just where `.sec`'s padding happened to land. Bled all six
  back out with `margin-inline: calc(var(--gut) * -1)` and re-added the
  same amount as `padding-inline`, so the text inside still lines up with
  the `.sec__head` heading above it, but every horizontal rule on the page
  is now exactly one width. New tests check the six containers are flush
  with their own section's box, and that the content inset didn't move.
- **P14 — the mechanisms grid gave every row the same fixed heading
  column** (`minmax(0, 1fr)`, sized against the row's *paragraph*, not its
  own heading), so "Load management" got the same ~470px as the longest
  heading on the page and sat in a pool of empty track before its
  paragraph started. `min(max-content, 260px)` looked like the fix but
  Chromium rejects `max-content` inside a `min()`/`max()` math function in
  track-sizing position — the whole declaration drops silently and the
  column falls back to one implicit full-width track. Caught by the
  regression test itself (it failed with the "fixed" CSS in place, not
  just against pre-fix `main`). `fit-content(260px)` is the actual
  built-in for this — sizes to the row's own content, capped so a long
  heading wraps instead of pushing the paragraph column aside. New test
  checks the three rows now get three different column widths, each within
  a small gap of its own paragraph.
- **P13 — the mobile header was quietly spending ~32% of a 390×844
  viewport before the first line of real copy.** The header itself (mark's
  clear-space floor + a genuine two-line, 44px-touch-target row) already
  can't give anything back. What could: `.hero`'s own
  `justify-content: center` was splitting the *remaining* vertical slack
  top-and-bottom on a short viewport, so the header's own height got
  doubled before real content appeared. A `max-width: 600px` override
  anchors `.hero` to `flex-start` and trims its own breathing room from
  `clamp(32px, 7vh, 90px)` to `clamp(20px, 3vh, 40px)` — first line moved
  from y≈305–326px up to y≈226px in testing, with the desktop rule
  untouched (placed *after* the base `.hero` rule on purpose: same
  specificity, so source order is what makes the override win — it was
  written before the base rule at first and silently lost every time).
- **P12 — the hairline measured ~1.47:1 (charcoal) / ~1.48:1 (cream)
  against `--bg`.** "Structure is whitespace and hairline rules" only
  holds if the hairline survives a real screen; the old alpha only did on
  a good display in a dark room. `--rule`'s alpha moved from `.14`/`.20` to
  `.235`/`.33` (tuned separately per pair — they don't share one alpha
  that lands the same ratio on both bases), landing both at ~2:1. Not
  verified on Igor's own laptop, per the sheet's own instruction to do so
  before committing to a number — flagged for him. New helper in
  `conftest.py` (`rule_contrast`) flattens `--rule` over `--bg` from actual
  computed styles (normalised through a probe element's `color`, since the
  two tokens are authored in different formats — hex vs `rgba()` — across
  the stylesheet) and checks both pairs land in 1.85–2.3:1.
- **P10 — the three masthead photo-jump icons had no *visible* label.**
  `aria-label` and a `title` tooltip, neither of which a touch reader ever
  sees, pointing at a view the reader hasn't been told exists yet.
  Considered gating the icons behind scroll position (hidden until the
  reader passes "See the work") and rejected it — that would be a second
  reveal mechanism the existing `.reveal`/`IntersectionObserver` system
  doesn't need a competitor for. One shared `.tools__label` caption
  ("Photos"/"Фото") instead, in the exact type `.tools` already uses.
  Adding it to the row broke two *existing* tests (`.tools` overflowed its
  335px mobile budget by a few px, and flexbox proportionally shrank every
  child — including the 44px icons Stage 3 had just fixed — down to
  ~36–43px). Fixed with `flex-shrink: 0` on `.tool`, `.tool--icon` and
  `.tools__rule`: a touch target is a floor, not something flexbox gets to
  negotiate down when a new sibling arrives.
- **P9 — "See the work" rested at `--fg2` with its underline drawn in only
  on hover** — the most recessive large element on the page guarding the
  one visible door into the collage view. `.proof__text` now sits at full
  `--fg`, and `.proof__link::after` starts at `scaleX(1)` in a quiet
  `--rule`-coloured hairline, brightening to `--ink-target` green on
  hover/focus — findable at rest, with hover still adding emphasis rather
  than being the only thing that reveals the link exists.
- **P15 — the footer was the mark and one 12px line**, a dead stop after
  ~7,500px of scroll with no way back up. Added `.foot__top`, an `<a
  href="#top">` that reuses `.tool` wholesale (no new control style) routed
  through the same in-page Lenis link wiring every other `#`-href on the
  page already uses, plus a year appended to the existing identity line
  (`· © 2026`). Left the three contact channels unrepeated on purpose —
  they're in the section directly above with nothing between, so
  duplicating them here would be the redundant kind of ending, not the
  conclusive kind.

Thirteen new test functions (eighteen collected cases — one is parametrized
across the six C12 containers) were confirmed failing against pre-fix
`main` before landing each fix. Two caught real mistakes mid-stage rather
than just proving the fix afterward: P14's first CSS draft (`min(max-content,
260px)`) failed its own new test, which is what surfaced that Chromium
silently drops that declaration in track-sizing position; and P10's new
`.tools__label` broke two *existing* tests by pushing the icon row's
content past its available width, which is what caught flexbox
proportionally shrinking the 44px touch targets Stage 3 had fixed. Full
suite: **129 passed** (111 + 18 new).

**Not republished:** same hold as Stages 2–4 — the placeholder-photo freeze
from Collage Stage 3 still stands, and this remains a draft.

## Awwwards-jury review, Stage 6 — ship readiness (2026-09-06)

Six items that only matter once a domain exists, plus three loose copy ends:
P1, P2, P3, P4/P7, P6, P8, branch `feature/ship-readiness`. Two of these
(P6, P8) were real decisions, not implementation calls, and were put to
Igor before any code changed rather than assumed from the work-order text
alone.

- **P1 — the share card was still the documented placeholder,** so every
  link shared a blank grey box, on Telegram (the first contact channel,
  and the one that renders previews most aggressively) above all. Built
  the actual 1200×630 asset — `assets/share/share-card.html` is the source
  (every color, the mark's path data and the wordmark's per-letter colors
  copied verbatim from `index.html`/`style.css`, never its own palette),
  rendered once via the test venv's own Playwright at exactly 1200×630
  device pixels and exported to `assets/share/og-share.png` (48KB). `og:url`
  / `og:image` (plus width/height/alt, and `twitter:card`) now point at
  `https://vitnyr.example/` — the IANA-reserved placeholder TLD (RFC 2606),
  not a guessed real-looking domain — as the one thing left to swap once a
  real domain exists.
- **P2 — the language lived only in `localStorage`.** `theme.js` read
  `?lang=` on load and never wrote it back, so a reader who switched to
  Russian and sent the URL handed everyone else an English page. Added
  `syncLangUrl()`, called only from the switch handler (not from the
  initial `applyLang()` call, so an ordinary first visit never rewrites a
  clean address bar on its own) — wrapped in `try/catch` like every other
  storage/history call here, because the live artifact runs this page
  inside a cross-origin iframe where `history.replaceState` can throw.
- **P3 — no canonical, no `hreflang`, no `robots.txt`/`sitemap.xml`, no
  structured data**, for a bilingual single page selling a named person's
  services in a named city — the cheapest search work available, and none
  of it existed. Added a `Person` JSON-LD block (`sameAs` is exactly the
  three settled channels, in the settled order; every field is one of the
  site's own confirmed facts, nothing invented for search's sake), a
  canonical link, `en`/`ru`/`x-default` `hreflang` alternates pointing at
  the `?lang=` URLs P2 now actually writes, and `robots.txt` + `sitemap.xml`
  at the site root. All four share the one `vitnyr.example` placeholder, so
  the eventual domain purchase is a single find-and-replace.
- **P8 — a positioning call, put to Igor rather than assumed:** the free
  intro call is the page's actual conversion goal, but nothing on the page
  read as "press this." Decision: add a real door now, as a Telegram deep
  link (Igor's choice over Calendly or a placeholder href), reusing the
  existing `@yngvil` handle. "Message me." — the page's single biggest
  line of text — is now `<a class="contact__cta">`, pre-filled with a
  message about the free call and localized via a new
  `data-href-en`/`data-href-ru` pair (the same generic-attribute-copy idea
  `applyLang()` already used for text, extended to `href`). Styled with the
  same drawn-underline / travelling-arrow language as `.proof__link` and
  `.channels a`, scaled up, rather than introducing a filled-button style
  the rest of the page doesn't use anywhere.
- **P6 — the etymology sign-off, resolved rather than deferred again.**
  The `vit` + `nýr` Old Norse reading had an HTML comment above `#origin`
  flagging it as unconfirmed. Checked both roots against the
  Cleasby–Vigfusson Old Norse dictionary before touching anything: `vit` =
  "consciousness, sense" / "wit, understanding, reason"; `nýr` = "new,
  fresh, recent" — both match the copy as written. Confirmed; the
  flag comment is gone, replaced with a note of what was checked and
  against what.
- **P4/P7 — two copy ends that disagreed with themselves.** The four-across
  facts row said only "redpoint, indoor" for the climbing fact, dropping
  the harder 7C Kilter number from the row most likely to actually be
  read, while the domain card and the origin mark's panel both carry both
  grades — `.k`'s label now reads "redpoint, indoor · 7C Kilter" to match.
  And the collage's English group heading carried a colon in `data-en` but
  an em dash in the markup's own text and in the Russian version — every
  visit that ever ran `applyLang()` silently overwrote the em dash with a
  colon. Matched to the em dash both other copies already used.

Regression-proved the two behavioural changes (P2's URL mirroring, P8's
localized CTA link) the same way as prior stages: `git stash` the source
files, confirm all five new tests fail against pre-fix `main`, pop, confirm
all five pass. The rest (P1/P3/P4/P7/P6) are static content and metadata
checked directly against the new tests with no separate proof needed. Nine
new test functions: three in `test_i18n.py` (URL mirroring), two in
`test_layout.py` (the CTA link), three in `test_content.py` (canonical/
hreflang, the JSON-LD block, the share-card asset actually resolving — plus
one existing test updated for `og:url`/`og:image` and one for the facts
row), one in `test_smoke.py` (`robots.txt`/`sitemap.xml`). Full suite:
**138 passed** (129 + 9 new).

**Not republished:** same hold as Stages 2–5 — the placeholder-photo freeze
from Collage Stage 3 still stands, and this remains a draft. This closes
the work order's six planned stages; the one item left on the sheet
(the photo shoot itself) is parked on the shoot, not on any of this work.

## Spark Order, Stage 0 — decisions (2026-09-06)

Seven questions put to Igor before any of the Spark Order's code stages
start, so a later chat never has to guess and never re-litigates these.
The order itself lives at
`https://claude.ai/code/artifact/240b79ff-9a8f-4098-8667-825ac1355fe5`
("Vitnyr Spark Order"); its reasoning is in the companion Crit Sheet at
`https://claude.ai/code/artifact/d4ce3a94-907e-40e4-b16a-473a50e65dfa`.

**Decided (Igor, 6 Sep):**

1. **Move 01 — the transform bend: approved, with a guard.** The performed
   correction may use a transient FLIP, which borrows the transform channel
   for the length of one tween. It is only acceptable because it clears
   itself: S6 must ship `test_correction_leaves_no_residual_transform`,
   asserting no animated node holds a non-identity transform once the tween
   settles. That test is the condition of the bend and must never be
   deleted. The standing rule in CLAUDE.md is otherwise unchanged: layout
   still never rides the transform channel.

2. **Move 07 — the hero: deferred, not cancelled.** S8 does not start until
   S6 has landed and been looked at. The reasoning is that the performed
   correction may already give the page the spark the hero rework was meant
   to supply — and `playHero()` is the most fragile code in the repo, so it
   should only be touched if something is still missing afterwards. Revisit
   after S6; do not treat the deferral as a no.

3. **Move 11 — Russian register: yes, but Igor writes it.** The RU specimens
   may diverge in voice from the EN ones (blunter, funnier about
   «чувствовать себя»), without diverging in substance. A chat marks the
   three or four places where the copy could loosen and states what each
   needs to do; **Igor supplies the actual wording.** Do not draft Russian
   voice on his behalf — the loanword-keeping register already on the page
   is his, and it should stay his.

4. **Move 15 — voice: yes, starting with one specimen.** Igor records the
   register specimen only to begin with: "Send me the report today, please."
   against "Could you send me the report today?" — two takes, ~15 seconds.
   That is the specimen that genuinely cannot be read, only heard, so it
   carries the most proof for the least effort. If it lands, the other two
   specimens follow. **His real voice, never TTS, never a stand-in** — if
   the recording doesn't happen, S9C is struck rather than synthesised.

5. **Move 09 — specimen count: finite, no figure.** Each specimen gets its
   own anchor and share entry point, but the page does not claim a number.
   The existing copy already says truthfully that the list is finite ("Your
   errors are a finite list"); that stands, and no count is asserted that
   Igor would have to stand behind. This is the "real material only" rule
   applied to a number that would have been easy to invent.

6. **Move 10 — the free call: 30 minutes.** Now a real, publishable fact
   rather than a gap.

7. **Move 10 — what the reader leaves with: at least one named error.**
   Igor hears them speak and names something specific they do wrong, in the
   call. This is the method performed on the reader rather than described
   to them, which is why it belongs on the page: it makes section 06 the
   payoff of section 02 instead of an unrelated ask.

**Consequences for the order:** S6 is unblocked. S8 is parked behind S6's
result. S9A's move 09 shrinks to anchors and share entries only. S9A's
move 10 has its material. S9C narrows to a single specimen. S1–S5 and S7
were never gated on any of this and remain free to start.

## Spark Order, Stage 1 — subtraction (2026-09-06)

Branch `feature/stop-the-counters`. Moves 17 and 16 — the first is a net
deletion, the second is a line in this file. Picked first in the order
because it removes a rhythm every later stage would otherwise have had to
compose against, and it proves the pipeline end to end with almost nothing
that can break.

- **Move 17 — the count-up is gone.** The facts row's four numbers (8 years,
  100+ clients, a 2100 chess rating, a 7c grade) used to run up from zero on
  an IntersectionObserver, sharing one 1.6s tween. They are four readings off
  four unrelated instruments and a shared count animation made them read as
  one instrument — so the animation went, not the numbers. Deleted `countUp()`
  from `main.js` whole, both call sites (`countUp(true)` in the reduced-motion
  early return, `countUp(false)` in the go block), and `count: 1.6` from the
  `D` duration table. The comment above `D` enumerated five durations by name
  and now describes four. In `index.html` the three `.facts .n` spans that
  carried `data-count` / `data-suffix` lost those attributes; their text
  already read `8`, `100+`, `2100` and is untouched. The fourth fact (`7c`)
  never had a counter. All four `.facts li` keep `.reveal`, so the row still
  arrives on the ordinary rhythm with everything else.
  - **Did not** take the optional `--d` stagger offset on `.k`. The stage is
    meant to be a clean subtraction; adding a CSS beat back in the same pass
    works against that, and the labels landing with their numerals is fine.
- **Move 16 — no interaction sound, ever.** Recording the decision so a
  future chat does not add a tasteful hover tick and call it an improvement:
  audio on this site means "this is Igor speaking" and nothing else. No hover
  ticks, no ambient bed, no UI sounds, no click feedback — not now and not
  later. The only sound the site will ever carry is Igor's recorded voice on
  a specimen line (Spark Order S9C), and that is the whole of it.

**Tests.** The count-up had three tests across two files; each was ported,
not dropped, because a counter test that now passes vacuously is worse than
none:

- `test_content.py::test_no_unapproved_animated_statistics` →
  **`test_no_unapproved_statistics_in_the_facts_row`**. Its job was to stop a
  fabricated statistic being added to the row, and that job outlives the
  count-up. Rewritten to read the text of every `.facts .n` and assert
  exactly `["8", "100+", "2100", "7c"]`; a fifth number added to the row
  fails it.
- `test_motion.py::test_counters_count_up_to_exact_values` and
  `test_counter_starts_below_its_target` → one new
  **`test_numbers_do_not_animate`**: scroll the facts row into view, sample
  `.facts .n` immediately and again 600ms later (the window the old tween
  lived in), assert both reads are the final four values and identical. The
  second old test asserted the value was *below* target mid-count — the exact
  opposite of the new behaviour — and referenced a `[data-count]` selector
  that no longer resolves, so it went.
- `test_a11y.py::test_reduced_motion_counters_show_final_value_without_animating`
  → **`test_reduced_motion_facts_row_shows_every_value`**: same assertion,
  renamed and re-commented so it reads as a guard on the reduced-motion
  early-return path rather than implying a counter still exists.
- `tests/README.md`'s one-line summary of `test_motion.py` updated.

Regression-proved `test_numbers_do_not_animate` per the standing protocol:
`git stash push -- main.js index.html`, ran the new test against pre-change
source — it failed with the numbers caught mid-count (`['7', '92+', '1924',
'7c']`) — popped, ran again, passed.

`grep -rn "data-count\|countUp\|D.count" index.html main.js` returns nothing.
Full suite: **137 passed** (was 138). The count drops by one on purpose:
three counter tests were replaced by two — `test_counters_count_up_to_exact_values`
and `test_counter_starts_below_its_target` both folded into the single
`test_numbers_do_not_animate`, since with no animation there is no separate
"starts below target" state to assert. The other two counter tests were
ported 1:1. No test was deleted without its guard being carried forward.

**Not republished:** the Collage Stage 3 placeholder-photo hold still stands
and this remains a draft. Landing on `main` only.

## Spark Order, Stage 2 — reading the numbers (2026-09-06)

Branch `feature/facts-units`. Move 18 only. The facts row's four figures —
`8` years, `100+` clients, a `2100` chess position, `7c` — sat in one
identical treatment as if they were four readings of the same instrument.
They are readings off four unrelated instruments, and the mismatch is the
argument (three incommensurable domains, one method), so it is now visible
rather than flattened. **Typographic treatment only** — no colour beyond the
ink tokens already in use, no new component, and not one approved fact string
changed.

- **Each `.facts li` gains a unit-type modifier.** `fact--count` (`8`, `100+`),
  `fact--scale` (`2100`), `fact--grade` (`7c`), on a `fact` base class. New
  `test_facts_row_names_each_unit_type` asserts the four in order, so a later
  change that flattens them back to one style fails.
- **count — the label drops the caption voice.** `.fact--count .k` is set in
  `--mono`, `text-transform: none`, 13px, so `8 · years coaching` reads as a
  number and its unit rather than a number and a heading. The strings
  (`years coaching`, `one-on-one clients`) are untouched — only their type
  changed. This was Igor's call on move 18's "unit as a mono suffix": restyle
  the label, do not split or reorder the approved string.
- **scale — a position on a continuum.** `.fact--scale .n` restates
  `font-variant-numeric: tabular-nums` (already the row default) as intent and
  gets a short 1px tick beneath the numeral — a gauge mark, drawn in `--rule`,
  the sanctioned hairline ink, so it stays a rule and not a third colour.
- **grade — two readings, not one.** `7c redpoint, indoor · 7C Kilter` read as
  a single fact to anyone who does not climb — two scales joined by a middle
  dot. It is now two stacked, separately-labelled `.fact__reading` elements
  under the one `7c` numeral. Both strings survive verbatim, **including the
  `7c` / `7C` case difference**, which is a real grade distinction and is not
  normalised. In `index.html` the old combined `.k` (which carried
  `data-en`/`data-ru`) becomes a wrapper holding one translated
  `.fact__reading` (`redpoint, indoor` / `редпоинт, зал`) and one static one
  (`7C Kilter`); `theme.js`'s `applyLang()` walks `[data-en][data-ru]` nodes,
  so moving the attributes onto the child just works.

**Tests.** Two existing, one new:

- `test_content.py::test_the_three_measured_facts_are_exactly_these` — updated
  for the split: the grade row's unit is now read as a list of `.fact__reading`
  texts. Every asserted string is preserved (`8`, `years coaching`, `100+`,
  `one-on-one clients`, `2100`, `chess rating`, `7c`, `redpoint, indoor`,
  `7C Kilter`).
- `test_content.py::test_climbing_grades_are_kept_distinct` — extended per the
  order: still asserts both grades appear in body text (via the domain card),
  now also asserts the facts row holds them in **separate elements**
  (`['redpoint, indoor', '7C Kilter']`), not one text node.
- `test_content.py::test_facts_row_names_each_unit_type` — **new.** The
  unit-type modifiers are present and in order.

`test_no_unapproved_statistics_in_the_facts_row` (the "real material only"
guard) still reads `.facts .n` as `["8", "100+", "2100", "7c"]` and still
fails if a fifth number is added — untouched. `test_a11y.py`'s and
`test_motion.py`'s facts-row checks read `.facts .n` too and are unaffected.

Regression-proved per the standing protocol: `git stash push -- index.html
style.css`, ran the two changed tests plus the new one against reverted
source — all three failed (`.fact__reading` absent, unit still the run-on
string, no `fact--` modifiers) — popped, ran again, all passed.

Verified headless (Trap 2: the preview pane reported `clientWidth: 0`, so a
real Playwright pass through `tests/.venv/bin/python` did the looking): facts
row at 375 and 1280, EN and RU, both themes — no horizontal overflow
(`scrollWidth - clientWidth == 0` in every case), no console or page errors,
numerals top-aligned across the row, the `2100` tick visible on both grounds.
Full suite: **138 passed** (was 137) — the one added test is
`test_facts_row_names_each_unit_type`; the two edited tests kept their count.

## Spark Order, Stage 3 — pace and progress (2026-09-06)

Branch `feature/pace-and-progress`. Moves 08 and 20. Two additions that give
the long scroll a beat and a sense of position, both on the existing rhythm —
no new easing, no new reveal timing, no second scroll listener.

**Move 08 — the breath.** A new full-width block between `#specimen` and
`#disciplines` carrying one sentence, `<div class="breath reveal">` with a
`data-l="en"`/`data-l="ru"` pair (the longer-block i18n pattern the hero
already uses). The line is not new: it closed mechanism 02 of section 01 —
*"Once an error has a name it stops being 'my English is bad' and becomes one
specific thing you can train."* Igor's call was **move, not echo**, so
mechanism 02 now ends on its previous sentence (*"...and every one of them has
a name."*) in both languages, and the sentence appears once on the page.

- It is **not a section**: no `.label`, no `01–06` numeral, class `breath` not
  `sec`. `test_section_numbering_is_sequential` still counts exactly six, and
  `test_breath_block_takes_no_section_number` guards the absence.
- Sized by **content + padding**, never `100vh`: `padding-block: clamp(100px,
  18vh, 210px)` on the block, `font-size: clamp(28px, 5.2vw, 60px)` on the
  line (larger than the 17px body, smaller than the hero at every width).
  Measured heights: 447px (375/EN), 513px (375/RU), 608px (1280/EN), 679px
  (1280/RU) — all well inside the viewport. `test_breath_block_is_not_viewport_height`
  asserts `< 780` at 375×780 in both languages.
- Same `.reveal` rhythm as everything else; `border-top: 1px var(--rule)` so it
  divides `#specimen` from `#disciplines` the way every section divides.

**Move 20 — the progress hairline.** A 1px `aria-hidden` rule on the
masthead's bottom edge: `<div class="progress">` with two stacked
`.progress__fill` spans, `left/right: 0` so it is exactly as wide as the
masthead border-bottom it sits on (one hairline width — C12).

- **Driven from the one existing scroll source.** `main.js`'s `setStuck`
  wiring (`lenis.on('scroll')`, or the `window` listener when Lenis is off)
  now calls `onScroll(y)` → `setStuck(y)` + `trackProgress(y)`. No second
  listener. `trackProgress` sets `--progress` (0–1, document depth) on
  `.progress`; both fills are `transform: scaleX(var(--progress))`,
  `transform-origin: left` — animation using the transform channel
  legitimately, on an element that carries no layout (Trap 4 clear).
- **The colour switches, it does not blend.** `.progress__fill--specimen`
  (`--ink-specimen`) sits underneath; `.progress__fill--target`
  (`--ink-target`) is `opacity: 0` and fades to `1` over `--t` when
  `html.past-origin` is set. Two fills each keeping their own token — never an
  amber→green interpolation across hues, which would be a third colour by the
  back door. `past-origin` flips when the reader's viewport-midpoint passes
  `#origin` (its page offset measured once, re-measured on resize and
  `vitnyr:langchange`, not read per frame).
- **Reduced motion:** the block runs before `main.js`'s reduced-motion return,
  so the bar still tracks position; the `@media (prefers-reduced-motion)`
  rule collapses the crossfade to an instant switch. Verified: `past-origin`
  and target opacity still resolve correctly with `reduced_motion` on.
- With JS off, `--progress` is unset, `scaleX(0)` — the bar is invisible and
  carries nothing a reader needs.

**Tests.** Three names, six cases, all new:

- `test_motion.py::test_progress_rule_tracks_scroll` — `scaleX` sampled at
  top / mid / end of the document: `< 0.05`, strictly increasing, `> 0.95`.
- `test_motion.py::test_progress_rule_switches_ink_at_origin` (×dark, ×light)
  — each fill's `background-color` equals its resolved token; above `#origin`
  the target fill is `opacity ~0` and `html` lacks `past-origin`; scrolled to
  `#origin` both flip.
- `test_layout.py::test_breath_block_is_not_viewport_height` (×en, ×ru) —
  `120 < height < 780` at 375×780.
- `test_layout.py::test_breath_block_takes_no_section_number` — no `.label` /
  `.num` inside `.breath`; section numbering still `01…06`.

Regression-proved per the standing protocol: `git stash push -- index.html
main.js style.css`, ran all six new cases against reverted source — every one
failed (`.breath` / `.progress__fill--specimen` absent) — popped, ran again,
all six passed.

Verified headless (Trap 2: the preview pane reported `clientWidth: 0`): the
full matrix — 375 and 1280, EN and RU, both themes, plus reduced-motion — no
horizontal overflow (`scrollWidth - clientWidth == 0` in every case), no
console or page errors, `.progress` bounds equal `.masthead` bounds at 375 /
1280 / 1600, `scaleX` 0→1 across the scroll, `past-origin` off at the top and
on at `#origin`.

Full suite: **144 passed** (was 138, +6 new cases). Nothing edited in the
existing tests; the earlier `test_scroll_position_restored_on_return` blip was
a contaminated background run (Trap 1), green on a clean pass.

## Spark Order, Stage 4 — switch and pointer (2026-09-06)

Branch `feature/switch-and-pointer`. Moves 05 and 20's sibling 02 — the
language swap gets a transition, and the custom dot borrows the page's two
accents. `theme.js` stays render-blocking and works alone.

**Move 05 — the language crossfade.** `theme.js`'s `.langswitch` handler now
builds the swap (`applyLang` + `syncLangUrl`) as a callback and, *if*
`window.__vitnyrLangFade` is a function, hands it over; otherwise it calls it
straight, exactly as before. `main.js` installs `__vitnyrLangFade` past its
reduced-motion return, so it exists only under GSAP + motion-allowed. It runs
the swap, then `gsap.fromTo`s `#app` from `opacity: 0` back to `1` over
`D.state` on the brand ease — a page-wide fade rather than a hard text swap.
`#app` only: `.masthead` is its sibling, so the switch the reader just pressed
stays solid and visibly answers.

- **Deviation from the sheet's literal "fade out over `D.micro`, invoke the
  callback, then fade back in":** the callback is *not* deferred to the bottom
  of a fade-out, and there is no explicit out phase. Two reasons. (1) There is
  no second, old-language layer to fade out — holding one needs S6's
  clone/FLIP machinery, which isn't built. (2) Deferring the swap by ~`D.micro`
  desyncs every existing i18n test that asserts on the same tick as the click
  (`data-lang`, the `?lang=` mirror, `data-l` visibility), and S4 requires
  those green. Running the swap synchronously satisfies both, and the "callback
  must always run, even if a second click interrupts" guard becomes trivial:
  it always runs, first thing, on every call.
- **Double-click safety.** Each call re-runs its own swap and `kill()`s the
  running opacity tween before starting a fresh `fromTo`. The last call's tween
  is never killed by anyone, so `#app` always lands at `opacity: 1` on the
  final language — three fast clicks end fully visible on RU, never dark on the
  first.
- **Degradation.** With `main.js` blocked (no GSAP) `__vitnyrLangFade` is never
  installed and `theme.js` swaps instantly, `js` class dropped, page fully
  readable — `test_language_swap_degrades_to_instant_without_gsap` blocks the
  `gsap|lenis|customease` requests and proves it. Reduced motion: same instant
  path, `#app` untouched at `opacity: 1`.

**Move 02 — the dot learns the two accents.** `initCursor()`'s delegated
`mouseover`/`mouseout` pair now also toggles `.is-specimen` / `.is-target` on
`.cursor`: `is-specimen` when the hot target is inside `#specimen`,
`is-target` when it is (or is inside) `.contact__cta`. The fill comes from CSS
— `--ink-specimen` / `--ink-target`, the same tokens every other accent uses;
no hex entered `main.js`. The dot is a shape, so the sub-24px accent-on-text
rule doesn't apply. `#specimen` has no interactive control yet (S6 adds them),
so that branch is wired ahead and tested against an injected `[data-magnetic]`
probe. Coarse pointers still return early from `initCursor()` — the dot never
appears on touch (`test_cursor_absent_on_touch_devices`).

**Comment.** `main.js`'s header and the cursor section no longer call the
cursor "the signature move" — from S6's correction on, the performed edit is
the page's one move; the cursor is pointer feedback. Guide-phase-4 reference
kept. `style.css` still says "phase 4" (a build-guide phase label, accurate).

**Tests.** Seven new cases, four files' worth of behaviour in two:
- `test_i18n.py`: `test_language_swap_fades_app_but_not_the_masthead`,
  `test_rapid_repeated_clicks_never_strand_the_app_faded`,
  `test_language_swap_is_instant_under_reduced_motion`,
  `test_language_swap_degrades_to_instant_without_gsap`.
- `test_motion.py`: `test_cursor_takes_target_ink_over_the_contact_cta`,
  `test_cursor_takes_specimen_ink_over_a_control_inside_specimen`,
  `test_cursor_absent_on_touch_devices`.

Regression-proved per the standing protocol: `git stash push -- main.js
theme.js style.css`, ran the new cases against reverted source — the three
that assert the *new* behaviour failed (`__vitnyrLangFade` undefined, no
`is-target`/`is-specimen` class); the four degradation/guard cases pass either
way by design (they assert the fallback path, which already worked). Popped,
all seven green. Every pre-existing i18n test passed untouched — the
synchronous-swap decision is what keeps that true.

Verified headless (Trap 2: the preview pane reports `clientWidth: 0`): 375 and
1280, EN and RU, both themes — clicking `.langswitch` dips `#app` below 0.9
and restores it above 0.98 while `.masthead` holds at 1, the swap lands
synchronously, no horizontal overflow in either language, no console or page
errors. Cursor: target-green fill over the CTA, specimen-amber over an
injected `#specimen` control, both clearing on mouse-out. Reduced motion: no
hook, instant swap, `#app` at 1.

Full suite: **151 passed** (was 144, +7 new cases). No existing test edited
for behaviour; the two specimen/target cursor cases gained a 700ms settle wait
because `.cursor__dot`'s `background` is a `--t` transition.

## Spark Order, Stage 5 — answer the question (2026-09-06)

Branch `feature/answer-the-question`. Move 19 — section 05 asked "which of
these is you?" and gave no way to say. The four self-recognition rows and the
section 06 Telegram deep link were two halves of one feature; this joins them.

- **Each `.rows > li` is selectable** via an invisible overlay `<button
  class="row__pick">` that `initWhoRows()` builds at runtime — so a no-JS
  reader still sees four plain rows and the CTA keeps its static `href`
  (`test_who_rows_are_plain_and_cta_static_without_js`). The button follows the
  origin mark's hit-region precedent exactly: a real `<button>` (native
  keyboard + touch), named by a visually-hidden `<span class="vh">` that
  carries the heading's own `data-en`/`data-ru` so `applyLang()` localises it
  for free. Not `aria-labelledby` — the existing
  `test_every_link_and_button_has_an_accessible_name` reads `textContent` /
  `aria-label` only, and the `.vh` span is the house answer anyway.
- **Single-choice, toggleable.** Clicking the picked row clears it. State is
  `aria-pressed` on the button plus `.is-picked` on the `li`; the visual mark
  is the page's hairline vocabulary — a 2px `--ink-target` rule down the row's
  leading edge, drawn as a detached `::before` at `left: -14px` (in the
  gutter, `opacity` crossfaded over `--t`) so selecting a row never nudges its
  grid. No fill, no card. `test_picking_a_second_row_replaces_the_first`.
- **One writer for the href.** `updateCta()` reads the current language *and*
  the current selection every call — from the row handler and from a
  `vitnyr:langchange` listener — so the two compose and the href is never
  built in two places. No selection: it hands the CTA back to `applyLang()`'s
  plain per-language default. A selection:
  `BASE + encodeURIComponent(decodedBase(l) + " — " + clause)`, where `BASE`
  and `decodedBase` are both derived from the CTA's own `data-href-en`/`-ru`
  (one source for the handle and the base message). Reuses Stage 6's
  `data-href-*` mechanism, now per-answer as well as per-language.
- **Copy.** Each row gets `data-prefill-en` / `data-prefill-ru` in
  `index.html` — a short first-person clause restating that row's own approved
  heading. A model's first pass, flagged in an HTML comment for Igor to
  confirm, the same way `reference/collage-shotlist.md` and the §05 `h2` (C4)
  flag their draft copy. No approved string changed; FIDE still appears
  nowhere; `test_contact_heading_is_a_real_telegram_link` and
  `test_contact_cta_prefill_text_is_localized` pass untouched.
- Wired before `main.js`'s reduced-motion return (it is interaction, not
  decoration) — verified selectable under `prefers-reduced-motion`.

**Tests.** Six new cases: five in `test_layout.py`
(`test_selecting_a_row_rewrites_the_cta_prefill`,
`test_deselecting_restores_the_default_prefill`,
`test_picking_a_second_row_replaces_the_first`, `test_rows_are_keyboard_operable`,
`test_who_rows_are_plain_and_cta_static_without_js`), one in `test_i18n.py`
(`test_row_selection_and_language_compose`). Regression-proved per the standing
protocol: `git stash push -- index.html main.js style.css`, the five that need
`.row__pick` failed against reverted source, the no-JS guard passed either way;
popped, all six green.

An early cut used `aria-labelledby` on the pick button; the full suite caught
`test_every_link_and_button_has_an_accessible_name` (which resolves
`textContent`/`aria-label`, not `aria-labelledby`) and the button switched to
the `.vh`-span pattern — the house precedent — rather than the test being
widened. No existing test was edited.

Verified headless (Trap 2): 375 and 1280, both themes — pick composes the
prefill onto the base message, the picked hairline shows at `opacity 1`, a
second pick replaces the first, toggling off restores the default `href`, a
language switch recomposes the clause in Russian (`созвон`, not `intro call`),
Enter/Space toggle, no-JS gives plain rows + static CTA, no horizontal overflow
in either language with the `-14px` rule visible, no console or page errors.

Full suite: **157 passed** (was 151, +6 new cases). No existing test edited.

## Spark Order, Stage 6 — the correction (2026-09-06)

Branch `feature/perform-the-correction`. Moves 06 + 01 — the centrepiece:
the page's one *performed* edit. A specimen sentence corrects itself in front
of the reader; the deleted word lifts out and the surviving text reflows
closed over the gap. Joined because both moves rebuild `.spec`'s markup.

- **Move 06 — proofreader's notation.** The ✕/✓ glyph pair in `.line-spec .sig`
  is replaced by real marks drawn in the same 1.6-stroke `currentColor` style:
  the **dele loop** on a deletion, the **caret** on the insertion, the
  **transpose hook** on specimen three (the register example, which is *not* a
  grammar error — a ✕ overstated it). Ink stays ink: amber on the deletion,
  green on the insertion, both as strokes.
- **Semantic diff.** The faulty token is now `<del class="mark--specimen">`
  and the corrected token `<ins class="mark--target">`, replacing the
  colour-only `<span>`s. Real HTML meaning, and machine-readable anchors for
  the performance. `.line-spec del, .line-spec ins { text-decoration: none }`
  keeps the sighted appearance identical to before (the ink is the signal).
- **Move 01 — the FLIP.** `initCorrections()` (past the reduced-motion return)
  runs only for `data-op="delete"` specimens. On the page's existing reveal
  observer — same `rootMargin: '0px 0px -20% 0px'`, no ScrollTrigger — it
  builds one `aria-hidden="true"` `.spec__perform` clone of the wrong line,
  drops the static pair to `opacity: 0` (**never** `display:none` — assistive
  tech and every layout test keep the real paragraphs and their boxes), and
  overlays the clone absolutely. The beat: the `<del>` lifts and fades
  (`yPercent`, `D.correct * 0.42`), then a FLIP — measure the surviving
  `.spec__tail`'s left edge, set `display:none` on the `<del>`, measure again,
  `gsap.set({x: before - after})` then tween `x: 0` on the brand ease at a new
  named `D.correct` (0.8), `clearProps: 'transform'` on complete. The clone
  fades (`D.micro`) and the untouched static pair comes back. Fires once per
  specimen.
- **The S0 bend, and why it's allowed.** The FLIP puts layout in the transform
  channel — the one thing `CLAUDE.md` forbids — but only on a throwaway node
  that clears every transform and is removed on completion. Nothing static is
  ever transformed. `test_correction_leaves_no_residual_transform` is the
  guard and must never be deleted.
- **Restructure ships static.** Specimen three (`data-op="restructure"`,
  "Send me the report today, please." → "Could you send me the report
  today?") is a word reorder, not a deletion; a convincing FLIP for it was
  out of reach, so it renders as the static `<del>`/`<ins>` pair with the
  transpose hook. Two performed corrections beat three where one is awkward
  (spec, move 01).
- **Language switch.** The specimen sentences carry no `data-l` twin — they
  are English error examples, identical in both languages — so there is
  nothing to rebuild (Trap 3 is moot: no zero-height twin to measure). The
  `vitnyr:langchange` handler only has to not strand a beat behind `#app`'s
  S4 crossfade: it kills any running timeline, removes the clone, and hands
  the static pair back. A specimen not yet scrolled to stays armed.
- **Degrades to today's page.** No JS, no GSAP, or reduced motion: the
  static `<del>`/`<ins>` pair with the new marks, nothing hidden, no clone
  built. `build()` is wrapped in try/catch — a throw leaves the static pair
  visible, never an empty box.

**Tests.** Six new cases: four in `test_a11y.py`
(`test_specimen_static_pair_survives_without_js`,
`test_specimen_static_pair_survives_reduced_motion`,
`test_correction_performance_is_hidden_from_assistive_tech`,
`test_specimen_marks_are_proofreading_notation`), two in `test_motion.py`
(`test_correction_leaves_no_residual_transform`,
`test_correction_replays_after_language_switch`). Regression-proved per the
standing protocol: `git stash push -- index.html main.js style.css`; the four
behaviour tests failed against reverted source, the two degradation guards
passed either way; popped, all six green. The existing specimen layout tests
(`test_specimen_pair_sits_beside_its_explanation_at_desktop_width`,
`test_wrong_and_right_lines_have_a_visible_gap`, …) were re-examined and pass
**untouched**: they measure boxes, and `opacity: 0` leaves the box — the
performance layer shares no class with `.line-spec` / `.wrong` / `.right` /
`.vh`, so the static DOM stays the sole match for their selectors.

Verified headless (Trap 2): 375 and 1280, both themes, both languages, motion
and reduced — the clone appears `aria-hidden`, the word lifts, the tail FLIPs
and clears, the static pair returns at `opacity 1`, no residual transform, no
`NaN` geometry, no horizontal overflow, no console or page errors. Screenshots
of the mid-beat, the settled pair and the reduced-motion reference in the
Stage 6 chat.

Full suite: **163 passed** (was 157, +6 new cases). No existing test edited.

## Reversal — ticking numbers restored, as separate instruments (2026-09-06)

Branch `feature/restore-ticking-numbers`. Igor asked to undo Spark Order move
17 (the facts-row count-up removal) — "I like ticking numbers." Move 16 (the
"no interaction sound, ever" note) is untouched; it was never about the
numbers.

Move 17's objection was real, so this is not a straight `git revert` (S2–S6
rebuilt that row anyway). The count-up comes back **without** the thing that
got it cut: three numbers sweeping up on one shared 1.6s duration read as a
single gauge. Now each counts on its **own** length.

- **`countUp()` back in `main.js`**, past the same IntersectionObserver the
  reveals use (`rootMargin: '0px 0px -12% 0px'`). Two call sites restored:
  `countUp(true)` in the reduced-motion early return (settles every number to
  its final text, no tween), `countUp(false)` in the go block.
- **Per-number duration.** `D.count` is back in the table as the *reference*
  length (1.2s), and each number's actual tween is
  `D.count * (0.6 + log10(value + 1) / 4)` — counting rate is roughly fixed,
  so a bigger number takes longer to arrive, log-compressed so 2100 isn't
  ~260× slower than 8. Measured: 8 lands ≈1.0s, 100+ ≈1.4s, 2100 ≈1.9s. Each
  also starts `i * STAGGER` (0.08s) after the previous. The `D` comment now
  names six durations; `count`'s line says "scaled per number so each reads
  as its own instrument".
- **No flash of the final value.** The observer zeroes a number
  (`textContent = '0' + suffix`) the instant it's committed to counting, so
  the literal markup value never shows for a frame before the first tween
  update. `onComplete` calls the same `settle()` the reduced-motion path uses,
  so a cut tween still lands exact.
- **`index.html`:** `data-count` / `data-suffix` restored on the three `.n`
  spans (`8`, `100` + `+`, `2100`). `7c` is not a number, has no `data-count`,
  and never counts — same as before move 17. Literal text in every span is
  unchanged, so no-JS still reads `8 / 100+ / 2100 / 7c`. S2's `fact--count`
  / `fact--scale` / `fact--grade` treatments and the `2100` gauge tick are
  untouched; `tabular-nums` (already on `.facts .n`) keeps digit width steady
  through the count.

**Tests.** Net +1 (163 → 164).
- `test_motion.py::test_numbers_do_not_animate` → **`test_numbers_count_up_to_their_values`**
  (end state exact, `7c` never touched) + **`test_numbers_finish_at_different_times`**
  (polls each number to completion, ignoring the pre-tween literal match;
  asserts the last number lands >250ms after the first — fails against the old
  shared-duration countUp, where all three finished within a frame). Module
  docstring updated.
- `test_content.py::test_no_unapproved_statistics_in_the_facts_row` — now
  reads `.n[data-count]` again (the real-material guard: a fifth `data-count`
  = a fabricated statistic) plus the rendered-label set. `test_the_three_measured_facts_are_exactly_these`
  reads the three numbers from `data-count` so it's stable mid-count.
- `test_a11y.py::test_reduced_motion_facts_row_shows_every_value` — assertion
  unchanged; comment corrected (the branch calls `countUp(true)` again).
- `tests/README.md` line for `test_motion.py` updated.

Regression-proved per protocol: `git stash push -- index.html main.js`, ran
the new cases against reverted source — `test_numbers_finish_at_different_times`
and `test_no_unapproved_statistics_in_the_facts_row` both fail (no
`.n[data-count]`); popped, both green.

Verified headless (Trap 2): 375 and 1280, both themes, both languages — the
numbers zero on scroll-in and count up in a visible cascade (8 first, 2100
last, spread ~0.9s), settle exact at `8 / 100+ / 2100 / 7c`, no horizontal
overflow, no console or page errors. Reduced motion: final values immediately,
no count. No-JS: literal values. Language switch mid-page leaves settled
numbers alone. Mid-cascade and settled screenshots in this chat.

Full suite: **164 passed** (was 163; −1 test removed, +2 added).

## Spark Order, Stage 7 — the mark and the door (2026-09-06)

Branch `feature/mark-and-door`. Moves 03 and 04 — the wordmark draws its
three strokes on first reveal, and leaving the collage view cross-fades.

**Move 03 — the mark assembles from three strokes.** Section 04's copy says
*"It's still three strokes: two for the V, one for the stem."* On the mark's
`.is-in` (the same reveal observer everything else uses) each stroke now
draws in, in that order: left arm top→vertex, right arm vertex→tip, then the
stem down from the vertex.

- **Geometry untouched.** `#glyphV` and the stem `d=` are never animated or
  redrawn (CLAUDE.md forbids it, and the path is shared verbatim with
  `.lockup` / `.footmark`). The draw grows each part's **clip rect**:
  `#glyphClipLeft` / `#glyphClipRight` (already there for the half-clip) get
  their `height` — and the right one its `y` — animated from zero; a new
  `#glyphClipStem` clips the stem the same way. Pure CSS, keyframed on the
  one `--e` curve, `.45s` per stroke, `.22s` apart, each offset by the
  figure's own `var(--d)` so it starts with the reveal fade rather than
  ahead of it. The brand ease is very front-loaded, so it reads as a brisk
  assemble (~0.6s visually) inside the 0.9s fade.
- **Additive.** No `html.js` (no JS / GSAP failed) → the base collapse rule
  never applies and the rects sit at their full-size attributes → finished
  mark. Reduced motion → an explicit-px reset in the existing
  `@media (prefers-reduced-motion: reduce)` block (a clip rect's
  `height: auto` computes to **0** here, which would clip the stroke away —
  so the reset is `100px` / `44px`, not `auto`), plus the block's global
  `.01ms` rule. `test_origin_mark_is_complete_under_reduced_motion` guards it.
- **Sequenced against the idle hint.** `initOrigin()`'s idle preview
  (`threshold: 0.4`, previews all three disciplines) now starts on a 1.0s
  `delay` so the draw finishes before the hint drives the same strokes.
  `is-active` / `is-dim` are fill changes, orthogonal to the clip geometry,
  and `test_origin_mark_holds_still_for_the_hover_states` confirms a focus
  after the draw doesn't disturb the rects.

**Move 04 — View Transition on the collage route, close direction only.**
`location.hash` stays the single source of truth. `routeAfterHashChange()`
wraps the same `sync()` the router already calls in
`document.startViewTransition()` — but only when the hash resolves to a
**close**, and only when the API exists, motion is allowed, and the tab is
visible; otherwise it's the direct call, unchanged.

- **Why close only.** `startViewTransition` defers its update callback ~1
  frame (measured). `applyOpen` and the masthead jump focus a heading
  synchronously and `test_opener_routes_into_the_view` /
  `test_deep_link_opens_the_view_directly` assert that with no wait — a
  deferred focus there would strand it (this view shipped that bug once).
  So the open paths (opener click, glyph jumps, deep-link init) stay direct;
  closing returns focus to the opener button and every close test settles
  first, so it takes the transition. The optional glyph→label morph
  (`view-transition-name`) is on the jump path, which stays synchronous, so
  it's not taken.
- **Reduced motion** skips `startViewTransition` via the explicit `!reduce`
  gate rather than relying on the API's own PRM handling.
- Back, forward, Escape, the bar's back button, deep links and all three
  glyph jumps behave exactly as before; every test in `test_collage.py`
  passes **unchanged**.

**Tests.** +5 (164 → 169).
- `test_motion.py`: `test_origin_mark_draws_its_three_strokes_once` (real
  draw — a partial state is seen; arms fill before the stem; one-shot, still
  full ~1s later) and `test_origin_mark_holds_still_for_the_hover_states`.
  Both read the clip rects via `getBBox().height` (`getComputedStyle` reports
  `auto` for a zero/`auto` CSS height).
- `test_a11y.py`: `test_origin_mark_is_complete_under_reduced_motion`.
- `test_collage.py`: `test_view_transition_does_not_delay_focus` (open focus
  is synchronous, not behind the transition callback; close still restores
  focus to the opener) and `test_view_transition_falls_back_cleanly_under_reduced_motion`
  (`startViewTransition` is never called under reduced motion). Both are
  guards on the direct/fallback path and pass either way, like the S4/S6
  degradation guards.

Regression-proved per protocol: `git stash push -- index.html style.css
main.js`; the three origin-mark cases fail against reverted source
(`#glyphClipStem` absent); popped, all green.

Verified headless (Trap 2): 375 and 1280, both themes, both languages — the
three strokes draw in order (left arm before the stem in every config), a
partial state is caught mid-draw, the mark holds full afterward, no
horizontal overflow, no console or page errors. Reduced motion: the mark is
whole from the first frame, no draw. No-JS: whole. Collage close cross-fades
via `startViewTransition`; open, deep-link and glyph-jump stay synchronous
with focus intact; reduced motion takes neither transition. Mid-draw,
settled and reduced-motion screenshots in this chat.

Full suite: **169 passed** (was 164, +5 new cases). No existing test edited.

## Spark Order, Stage 8 — subsumed into S6, not built (2026-09-06)

S8 ("The hero — three beats, carried by the rules", move 07) was parked at S0
pending S6's result, with an explicit note: *"the correction may already
supply what this was for. Ask again once S6 has been seen; do not start on
your own judgement."* Asked. Igor's call: **do not build it — mark it
subsumed.**

The reasoning, recorded so a later chat doesn't reopen it:

- **The payoff now overlaps the centrepiece.** S8 was written to *pre-state*
  section 04's argument in a form the reader only understands later. S6 now
  *enacts* that argument — it corrects `vit → nýr`, a broken pattern replaced
  by one that holds, as motion. Foreshadowing an effect 200px above the place
  you then fully deliver it is a weaker page, not a richer one.
- **Risk/reward is upside-down.** The hero is the only thing above the fold,
  `playHero()` is the most fragile code in the repo, and it has already
  shipped a `NaN`-cache bug that silently killed every later tween. The
  reward for re-entering that code was three 1px resting hairlines under
  three words — an accent most visitors never consciously register.
- **The ink mapping was imposed, not real.** "amber, amber, green = left arm,
  right arm, stem" requires climbing to be the *correct outcome* of English
  and chess. It isn't. A colour pass would read that as a back-door third
  meaning for the two accents.
- **Composition budget.** The first viewport already carries the masked-line
  entrance, the wordmark font-gate, the progress hairline and the restored
  counters. A fourth timed system is where a page like this stops feeling
  composed.

No code changed for this decision. `feature/hero-trifecta` was never cut.
The Spark Order tracking artifact marks S8 subsumed; the Crit Sheet's move 07
is closed the same way. If the hero is ever revisited, it starts from a fresh
brief, not this one.

## Spark Order, Stage 9A — specimen permalinks (move 09) (2026-09-06)

Branch `feature/specimen-series`. Files: `index.html`, `style.css`,
`main.js`, `tests/test_content.py`, `tests/test_a11y.py`. Suite 169 → 174
(five new cases; one existing a11y test had its `.vh` selector tightened,
no assertion changed).

Move 09's brief was two lines: *give each specimen an anchor id and a share
entry point; assert no count.*

**Addressable.** The three `<article class="spec">` now carry stable,
language-neutral ids — `specimen-reflexive`, `specimen-copula`,
`specimen-register`. Each specimen's label became a permalink to its own id:
a quiet mono `#` (theme ink `--fg2`, never accent), the label text, and a
`.vh` suffix — *", link to this specimen" / ", ссылка на этот разбор"* — so
the link's accessible name says why a section label is a link. The label
underlines only on hover/focus; the shared `:focus-visible` rule is the ring.

**Share entry point.** `initSpecimenPermalinks()` (wired before the
reduced-motion return — navigation, not motion) intercepts the click:
`history.pushState` writes the permalink to the address bar (so it can be
copied and shared, and Back still works), the target scrolls in on the one
shared easing, focus lands *inside* the specimen, and `navigator.clipboard`
gets the full URL. On a successful copy a `role="status"` line shows *"Link
copied" / "Ссылка скопирована"* for 1.8s — its two languages are DOM
`data-l` spans, no strings in `main.js`. Everything degrades: with the file
absent the label is still `<a href="#specimen-…">`, the browser jumps, and
the status line stays `hidden`. The confirmation's visible-state CSS is
scoped `:not([hidden])` so a bare `display` can't out-specify the UA
`[hidden]` rule and leak the text on load (caught in regression-proving).

**`pushState` not `location.hash`** on purpose: a raw hash assignment fires
`hashchange`, and the collage router's `routeAfterHashChange()` would then
wrap a no-op `sync()` in `startViewTransition` for a hash that has nothing
to do with the collage. That handler also gained an `applied &&` guard — the
close transition only makes sense when the view is actually open — so Back
out of a specimen permalink (which *does* fire `hashchange`) and the
existing `#top` / `#method` anchors no longer trigger an invisible
page-wide cross-fade either. The S7 collage View-Transition tests pass
unchanged.

**Assert no count.** `test_no_invented_count_beside_the_finite_list_claim`
reads the whole specimen section's prose — heading, lede, every label, every
"why", both languages — and fails on any digit. S0 decided *"Your errors are
a finite list"* is the entire claim and no figure gets invented to sit
beside it; section 02 is the one place on the page built to tempt a
fabricated statistic. This is a standing guard (it passes against reverted
source too), same category as the S4/S6/S7 degradation guards.

Regression-proved per protocol: `git stash push -- index.html style.css
main.js`; the four behavioural cases fail against reverted source
(`.spec__permalink` absent), the no-count guard passes; popped, all five
green. Verified headless (Trap 2) across 16 configs — both themes, both
languages, 375 and 1280, motion and reduced — plus no-JS: the address bar
updates, focus lands in the specimen, no View Transition fires for a
specimen hash, no horizontal overflow (RU confirmation wraps as a unit,
never mid-phrase), clean console. Light/EN and dark/RU screenshots in this
chat.

Full suite: **174 passed** (was 169, +5). One existing test's selector
tightened (`.vh` → `.line-spec .vh`, its own earlier scope), no assertion
touched.

## C14 — the dot is the pointer; magnetic pull retired (2026-09-07)

Branch `feature/cursor-colour-signal`. Files: `main.js`, `style.css`,
`index.html` (one comment), `tests/test_a11y.py`, plus this note and
`CLAUDE.md`. Igor: *"i don't like the way cursor gets when u move it to
letters."* Over a link the old behaviour did three things at once on top of
the words — killed the native cursor, ballooned the dot 3×, and (on every
`data-magnetic` element, which is most links) dragged the text itself up to
12px toward the pointer. He chose: **the dot everywhere, one size, colour as
the only signal.**

- **Present always.** `.cursor` is `opacity: 1` under `html.has-cursor` (armed
  on the first `mousemove`), not gated on `cursor-active` any more. It fades
  out only while the pointer is off the window — `main.js` sets `.cursor-out`
  on `mouseleave` of the root, clears it on `mouseenter` and the next
  `mousemove`.
- **`cursor: none` is page-wide now** (`html.has-cursor, html.has-cursor *`),
  reversing C13's scoping — the dot *is* the pointer, so there is no native
  cursor to fall back to over body copy. Cost, accepted: no I-beam over text.
  Text stays selectable; only the visual cue is gone. A dot text-state was
  offered as a later refinement if it's missed.
- **Colour is the whole effect.** No `scale` tween — the `gsap.quickTo` for it
  is deleted. Over a `HOT` target (`a, button, [data-magnetic]`) the dot's
  fill crossfades `--fg` → `--ink-target` green over `--t` on the brand curve;
  over a control inside `#specimen` it goes `--ink-specimen` amber; over the
  contact CTA, target green. Same `.is-specimen` / `.is-target` classes and
  the same S4/move-02 meaning, just no ring/transparent-bg styling wrapped
  around it. `.cursor__dot` lost its `border` (the ring lived there); it is a
  solid 14px fill at rest and active.
- **`initMagnetic()` is gone** — function and call both removed, along with the
  `[data-magnetic]:hover { will-change: transform }` rule and the attribute
  from the reduced-motion `will-change` reset. The `data-magnetic` attributes
  stay in the markup as the interactive-hint hook the dot's `HOT` selector
  reads; only the movement is retired. If a pull ever returns it belongs on
  the icon buttons / switches, never on running copy.

Tests: the two C13 a11y cases encoded the old rule and were rewritten to the
new spec — `test_dot_is_the_pointer_page_wide` (dot visible over plain text,
native cursor suppressed page-wide) and
`test_dot_stays_one_size_and_only_recolours_over_hot_targets` (rendered size
unchanged over a link; `cursor-active` toggles; fill settles to `--ink-target`).
The two `test_motion.py` specimen/target ink cases pass unchanged (treatment
keeps `.cursor__dot`'s background as the assertion target).

Deviation 1 in this file ("flat dot that opens into a green ring") updated to
"eases its fill to the accent ink."

**Live artifact not republished** — still on hold behind the collage
placeholder photos (`assets/collage/PLACEHOLDERS.md`). This change folds into
the inline rebuild whenever that hold lifts.

## C15 — the dot's active ink goes amber on cream (2026-09-07)

Branch `feature/cursor-cream-amber`. Files: `style.css`, `tests/test_motion.py`,
plus this note. Igor: *"can we make cursor on cream theme to be ember not green
when it hovers over clickable stuff."* Green (`--ink-target`, `#3D6543` on the
light pair) sat muddy against the warm cream ground; amber has more presence
there.

- New token **`--cursor-active-ink`**, defined once in `:root` as
  `var(--ink-target)` and pair-swapped to `var(--ink-specimen)` in both light
  blocks (the `prefers-color-scheme: light` one and `:root[data-theme="light"]`),
  exactly like every other themed token. `--amber` is fixed, so cream resolves
  to `#B07C24`; charcoal is unchanged green.
- Both cursor rules that used to read `--ink-target` — the generic
  `.cursor-active .cursor__dot` and `.is-target` (the contact CTA) — now read
  `--cursor-active-ink`. So on cream the dot is amber over *every* control,
  contact CTA included; the specimen/target split still holds on charcoal.
- `.is-specimen` (a control inside `#specimen`) stays wired straight to
  `--ink-specimen` — amber in both pairs. "The error under examination" is not
  a per-theme idea.
- No JS change. `main.js` still only toggles `.is-specimen` / `.is-target`.
- Test: `test_cursor_active_ink_follows_the_theme` (parametrised dark/light) —
  the generic hover and the contact CTA both settle to `--cursor-active-ink`,
  and on light that value is `--ink-specimen` and *not* `--ink-target`. The
  three existing cursor cases run on the charcoal default and are unaffected.

**Live artifact not republished** — same collage hold as C14.

## P17 — masthead tools grouped: toggles | collage-nav (2026-09-07)

Branch `feature/nav-photo-cluster`. Files: `index.html`, `style.css`, this
note. Igor, looking at the header: *"the words photo and 3 icons next to it
are not exactly connected… theme language are separate buttons and photo
should stand separately with icons to show that they are together."* Right
read — `.tools` was one flex row at a single `clamp(14–26px)` gap, so the
theme switch, the language switch, the "Photos" caption and the three
collage-jump icons all sat the same distance apart. Nothing said the caption
+ icons are one group, or that they differ in kind from the two toggles (jump
into `#collage` vs. mutate the page you're on).

- **Two clusters, divider at the seam.** `.tools` now holds
  `.tools__group--util` (theme + language) then `.tools__rule` then
  `.tools__group--nav` (caption + icons). The rule moved *out* from between
  the caption and its own icons — where it had been splitting the group it
  should bind — to the real boundary between the two kinds of control.
- **Proximity does the grouping.** Within-cluster gap `10px`; between-cluster
  gap `clamp(18px, 2.6vw, 30px)`, ~2–3× looser by width. No box, no fill, no
  bracket — just the ratio.
- **A hairline binds the caption to its glyphs.** `.tools__group--nav::after`,
  a resting 1px rule the full width of the cluster in `--rule`, lifting to
  `--ink-target` on `:hover` / `:focus-within`. Same 1px-hairline vocabulary
  as `.tool::after`, and deliberately the same ink as it — C15 sent the
  *cursor dot* amber on cream but left `.tool::after` green, so the cluster
  hairline matches the sibling rule, not the dot. Pseudo-element only, so no
  layout rides the transform channel (the `.line__inner` lesson). Checked in
  both pairs: rest = each theme's `--rule`, active = each theme's target ink.
- **Order is util-first, on purpose.** Nav-first (icons nearest the wordmark)
  was tried and reverted: S16/`switch-no-shift` left `.themeswitch`
  width-unpinned, and its "Charcoal"/"Уголь" ~30px swing only cancels for
  controls *downstream* of it in the right-anchored row. Nav-first put the
  icons upstream — they rode the full 30px on every language toggle, the jump
  switch-no-shift had just killed for RU/EN. Util-first keeps them downstream;
  measured drift back to 0, both directions. The `.tools__label::before`
  width-pin from that stage now sits inside `.tools__group--nav` and still
  holds the caption at a constant 57px.
- **Wrap.** `.tools` gained `flex-wrap: wrap` so the two clusters drop as
  whole units in the ~600–900px band instead of the row clipping; re-joined
  to one line under 600px (`flex-wrap: nowrap` in that query), where the
  header already goes two-row and `--head` already budgets for it.

Verified in-browser: structure/order, gap ratio, hairline in both themes,
language-toggle drift = 0 on the icons and on RU/EN both directions, label
pinned 57px EN/RU, no console errors, no horizontal overflow at 1280 or 375,
mobile one-line header below the lockup with 44px icon targets, and
`data-collage-jump` still routes into `#collage`.

**Live artifact not republished** — same collage-placeholder hold. Folds into
the inline rebuild when that lifts.

## C16 — magnetic pull back, controls only (2026-09-07)

Branch `feature/magnetic-controls`. Files: `main.js`, `style.css`, this note,
`CLAUDE.md`, `tests/test_motion.py`. Igor: *"it used to be that when i hover
over interactable things they would slightly move… why u removed it?"* — then
*"can we bring this movement back?"*, and chose **controls only** when asked
the scope (the option C14's own note had pre-approved: *"belongs on non-text
controls only… never on running copy"*).

- **`initMagnetic()` restored verbatim** from `1a94b4c^` — same field maths
  (60px halo, `PULL` 12, per-axis normalise against the element's half-size,
  vector scaled not axis-clamped so a diagonal can't exceed `PULL`, peaks
  halfway out, zero at the rim), same `gsap.quickTo` on `x`/`y` over `D.state`
  retargeted on leave so one tween never fights itself, same measure-once-on-
  enter with the element's own translate subtracted. Called after `initCursor()`
  in the go block — **past the reduced-motion return**, so a `reduce` reader
  never gets it.
- **Scope is the only change from the retired version.** It now queries
  `.tool, .view__back` — the Cream/RU switches (masthead + collage bar), the
  three collage icon-nav buttons, the footer "Back to top", the collage
  "Back" — **not** `[data-magnetic]`. That attribute stays exactly as C14 left
  it: the broad interactive hint the dot's `HOT` colour selector reads, still
  on the text links (`.scrollcue`, `.proof__link`, contact CTA, footer
  handles, `.origin__mark`) which get colour but no movement.
- **`will-change`** is granted only on `:hover` of those controls
  (`.tool:hover, .view__back:hover { will-change: transform }`), same
  standing-layer discipline as the hero lines. The reduced-motion block drops
  that hint and pins `.tool, .view__back` to `transform: none !important` as
  belt-and-braces (the JS already never runs there). `.tool::after`'s hover
  hairline is a pseudo-element and untouched.
- **Transform channel is clear on these elements** — none are `.reveal`
  targets, nothing else tweens them, theme.js only rewrites their text. So the
  pull owns the channel with nothing to compose against (the hazard CLAUDE.md's
  motion section flags).
- Test: `test_magnetic_pull_moves_a_control_but_not_a_text_link` in
  `test_motion.py` — hovering the masthead `.langswitch` shifts its computed
  `transform` off `none` toward the pointer and it eases back to `none` on
  leave; hovering the `.scrollcue` text link (also `data-magnetic`) never
  moves it. Runs on the fine-pointer default; skipped shape matches the other
  cursor cases.

Verified in-browser: pull on all four control types in both themes and both
languages, drift back to exactly `none` on leave (both axes), nothing on the
text links, `data-collage-jump` still routes, no console errors, no horizontal
overflow at 1280 or 375, and `prefers-reduced-motion: reduce` leaves every
control flat.

**Live artifact not republished** — same collage-placeholder hold. Folds into
the inline rebuild when that lifts.

## C17 — magnetic pull reaches the §04 origin mark (2026-09-07)

Branch `feature/magnetic-origin-mark`. Files: `main.js`, `style.css`, this
note, `CLAUDE.md`, `tests/test_motion.py`. Straight after C16 Igor pointed at
the "What Vitnyr stands for" section — *"the history block with 3 lines
showing what they stand for, can u bring it back too?"* — and, asked to pick
how, said: *"i want you to just make it magnetic. don't change the way lines
light up or anything like that."* So this is C16's pull extended to one more
target and **nothing else** — `initOrigin()` (stroke lighting, the panel
reveal, the idle hint) is untouched.

- **`.origin__mark` added to the pull selector** — now
  `.tool, .view__back, .origin__mark`. The mark is a fair target by C14's own
  rule: it is an interactive control (three real `<button>` hit-regions,
  focusable, already answers hover), not running copy. It already carried
  `data-magnetic` for the dot's colour cue; now it moves too.
- **It is also a `.reveal` target — the one real complication.** `.reveal`
  uses the transform channel for its 24px rise (`transition: … transform .9s`
  under `.is-in`). Left alone, every magnetic nudge would be double-eased
  (GSAP `D.state` 0.6s + that CSS 0.9s). CLAUDE.md's motion note allows a
  *transient* transform to hand the channel back once it's done: the rise is
  one-shot and settles at `none`, and §04 is deep enough that the first hover
  is always long after it. So `initMagnetic`'s `capture()` does, once, on the
  first `mouseenter` of a `.reveal` target: `el.style.transitionProperty =
  'opacity'`. The rise still plays for the normal first view; from then on
  GSAP owns the channel unopposed. No DOM change, no second reveal timing.
- **`will-change`** hint extended to `.origin__mark:hover`; the
  reduced-motion block adds it to the `will-change: auto` reset (the existing
  `html.js .reveal { transform: none !important }` already pins the mark flat
  there, and `initMagnetic` never runs under `reduce` anyway).
- Test: `test_magnetic_pull_reaches_the_origin_mark` in `test_motion.py` —
  the mark sits at rest `(0,0)` after its reveal, eases toward the pointer on
  hover (`tx > 1.5`), its `transitionProperty` is `opacity` after the
  handoff, hovering the chess stroke still lights that panel line, and it
  returns to rest on leave.

Verified: pull on the mark in both themes, reveal rise still plays on first
scroll-in, stroke lighting + panel reveal unchanged, settles to exactly
`(0,0)` on leave, `prefers-reduced-motion: reduce` leaves it flat, no console
errors, no overflow at 1280 or 375.

**Live artifact not republished** — same collage-placeholder hold.

## F1 — the footer mark turns once on hover (2026-09-07)

Branches `feature/footer-mark-spin`, `-slower`, `-stable`,
`feature/collage-mark-spin`. Files: `index.html`, `style.css`,
`tests/test_motion.py`, this note. Igor: *"there is vitnyr logo
[in the footer] … rotate it 360 degrees when u hover over it. rotate just
once."* — then *"slow it down 30–50%"*, then *"if i hover on the edge … it
start rotating like crazy … hover once without repeating until i move the
cursor away far."*

- **CSS only, no `main.js`.** The spin is pure decoration, so it degrades to a
  static mark with JS or GSAP absent — nothing in `main.js` knows about it.
- **The hover target is a fixed wrapper, not the rotating `<svg>`.** First cut
  put `:hover` on `.foot .footmark` itself — but a rotating element's own box
  sweeps out from under a pointer parked near its edge, so `:hover` toggled on
  every frame and the turn restarted continuously ("spinning like crazy", Igor).
  Fix: `index.html` wraps the mark in `<span class="footmark-spin">`, a 48px
  box that never transforms; `.footmark-spin:hover .footmark` drives the turn,
  and `.foot .footmark` is `pointer-events: none` so the `<svg>`'s sweeping
  corners can't retrigger it either. Hover now holds steady the whole time the
  pointer is anywhere in that box, and only re-arms once it leaves the box.
- **Both Vitnyr marks spin — footer and `#collage` view bar.** The wrapper
  started footer-only; a follow-up (branch `feature/collage-mark-spin`, Igor:
  *"collage page there is a logo i want u to make it rotate like the logo on
  footer"*) added the same `<span class="footmark-spin">` around the
  `.view__bar` `<svg>`. The base/hover rules are keyed off the wrapper now
  (`.footmark-spin .footmark { transform: rotate(0deg); pointer-events: none }`,
  not `.foot .footmark`), so the one rule set drives both. `.view .footmark`
  stays 34px, `.foot .footmark` 48px — the wrapper is `inline-flex` and
  shrink-wraps whichever. Test locators for the footer mark are scoped
  `.foot .footmark-spin` now that the class matches two elements.
- **base gets `transform: rotate(0deg)`; the hover state gets
  `rotate(360deg)` + `transition: transform var(--t-turn) var(--e)`.** A full
  turn lands the mark back on its own geometry exactly, so it is never left
  off-register — the reason a full 360 and not, say, a wobble.
- **`--t-turn: 1.2s`**, new token beside `--t`. Started at .8s (`D.correct`);
  Igor asked for it 30–50% slower so the whole rotation reads — bumped to
  `D.count`'s 1.2s, the "measured, counting" register, a turn you watch finish.
- **`--e` is allowed here.** The scrollcue note bans the ease-out on a loop
  that returns to its start value (it snaps mid-way). This doesn't loop: 0 ->
  360 once, accelerate out of rest, settle soft into the finish.
- **"Just once" = `transition` on `:hover` only.** Pointer-leave has no
  transition, so the mark jumps 360 -> 0 with no visible motion (360deg ==
  0deg) and no reverse spin. Each new hover re-arms one clean turn. Cost:
  leaving mid-spin cuts straight back to rest — accepted for a flourish.
- **No `:focus-visible` / no tab stop.** The mark is `role="img"`, not a
  control; making it focusable would plant a keyboard stop on decoration.
- **`will-change: transform`** on the hover state only; reduced-motion block
  resets it to `auto` and adds `.footmark-spin:hover .footmark { transform:
  none !important }` — without that, the global `transition-duration: .01ms`
  override just turns the hover into an instant flip.

Verified (real Chromium, `tests/test_motion.py`): one clockwise turn per
hover, settles back on its own geometry, instant silent reset on leave, no
restart when the pointer moves around inside the mark (incl. hard into a
corner), no reverse spin, `prefers-reduced-motion: reduce` leaves it flat, no
horizontal overflow at any angle at 1280 + 375. Colours are on the SVG paths,
untouched by the transform, so both themes and EN/RU are unaffected. The
`#collage` bar mark was verified the same way (added test
`test_collage_bar_mark_turns_once_on_hover`, plus a live check at 1280 and
375 on charcoal — one turn on hover, settles on its geometry, no bar-layout
shift, no overflow).

**Live artifact not republished** — same collage-placeholder hold.

## P18 — masthead nav cluster lifted for legibility (2026-09-07)

Branch `feature/masthead-nav-legibility`. Files: `style.css`, this note. Igor
on the header: the "Photos" text and the three icons are too small to read
clearly. Measured on desktop: the caption and both toggles were 12px caps in
`--fg2`, the icons 19px glyphs at 1.8px stroke — a stroke-only icon (the
carabiner, the book) came out as filigree, not an object, and the caption sat
in the same dim ink as the theme/language toggles despite the nav cluster
being the masthead's one jump into content.

- **Hierarchy by ink, not size.** `.tools__label` + `.tool--icon` now rest at
  `--fg`; `.themeswitch` / `.langswitch` stay `--fg2`. The contrast step,
  plus the `.tools__group--nav::after` hairline from P17, marks the nav
  cluster as primary without enlarging the row toward the wordmark's clear
  space. One size across the whole row — a 1px split between adjacent clusters
  would have read as a mistake.
- **Type 12 → 13px** on `.tool` and `.tools__label` (an existing rung —
  `.channels`, the mechanism numbers), tracking `.1em → .09em` since what
  opened the caps at 12 over-spaced them at 13. `.foot__top` reuses `.tool`
  and rides along; checked, reads fine.
- **Icons 19 → 22px**, `stroke-width: 2` set in CSS on `.tool--icon svg` —
  overrides the `1.8` baked into each `<svg>` as a presentation attribute (CSS
  wins), so no path was touched. The chess glyph's `<rect>` fills are
  unaffected.
- **Touch target held at 44px.** Coarse-pointer `.tool--icon` padding
  `12.5 → 11` so `22 + 11 + 11` still lands exactly 44 — the glyph grew
  *inside* a fixed target, so the phone row's width and `--head`'s two-line
  calc are unchanged from P17.
- **Fine-pointer target fixed.** New `@media (pointer: fine) { .tool {
  padding-block: 6px } }` — `CHARCOAL` / `RU` measured ~23px tall on a mouse
  (only the coarse path had been padded to 44); now 27.5px, clearing the
  WCAG 2.2 24px minimum on both pointer types.

Wordmark untouched. Verified in an isolated `git worktree` (a concurrent
chat held the shared checkout): both themes, EN + RU (`Фото` still centres in
the `Photos`-width pin), 1280 + 375, coarse-pointer icon targets exactly 44px
and the one-line mobile header still fits inside the gutter, no console
errors, no horizontal overflow at either width. No motion added — the change
rides the existing `transition: color`, inert under reduced-motion.

**Live artifact not republished** — same collage-placeholder hold.

## S6 follow-up — the correction survives interruption and stops racing the reveal (2026-09-07)

Branch `feature/correction-persists-and-recovers`. `initCorrections()` only —
no markup change, one scoped CSS rule. Three faults in the S6 beat:

- **It could strand the section.** `build()` drops both static lines to
  `opacity: 0` and mounts the clone *before* the GSAP timeline exists, and
  only `build()` was wrapped. Anything between there and the timeline's
  `onComplete` — a throw, or the tab backgrounding so GSAP's rAF ticker never
  advances again — left the two real lines invisible for good, showing only
  the amber error clone. `failsafe()` couldn't see it: it sweeps `.reveal`
  elements, and the hidden state here is inline opacity on their children.
- **It raced the card's own 0.9s reveal.** Both observers fire on the same
  `-20%` line, so `play()` ran while the `.spec` was still fading/sliding in;
  on a quick scroll the whole ~1.8s beat finished before the card was legible
  and the reader saw only the settled pair.
- **The hand-back was a hard snap.** The clone faded, then `revealStatic()`
  slammed both lines back to `opacity: 1` — flashing the struck word back
  into the top line the instant the correction had removed it.

Fixes:

- **One exit, `settle(i)`.** Idempotent. Every path — `onComplete`, a
  `catch` around both `build()` and `gsap.timeline()`, a new 4s per-spec
  guard `setTimeout`, the `vitnyr:langchange` handler, and `failsafe()` via a
  module-level `recoverCorrections` hook — routes through it. It kills the
  timeline, `clearProps` the (throwaway) transforms, removes the clone, and
  restores **both** static lines. `test_correction_leaves_no_residual_transform`
  already pinned "both lines end > 0.98 opacity"; that stays the contract.
- **`schedule(i)` dwells ~500ms** after the intersection, then `whenRendering`
  (so a backgrounded tab defers the start rather than stranding it), then
  `play()`. The card is well into its reveal by the time the word lifts.
- **Crossfade, not snap.** New timeline tail: hold on the fixed sentence,
  then fade the static pair up (`.spec__perform ~ .line-spec { transition:
  opacity .3s }`, scoped to while the clone is mounted) while the clone
  drops into the "Correct:" row and fades. FLIP step also measures that drop.

**Tests.** +1 in `test_motion.py`
(`test_correction_strand_recovers_the_static_pair`): trigger the beat, strand
it mid-clone with a language switch, assert the clone is gone, both lines are
opaque, and nothing holds a transform. All six existing S6 cases
(`test_a11y.py` ×4, `test_motion.py` ×2) pass untouched. Full suite: **185
passed**; the 3 failures in `test_collage_nav_icons.py` predate this branch
(icon size/ink, P17/P18 collage-nav churn) and are untouched here.

Not verified by eye — the preview pane repaints only on demand this session,
so the beat was checked through the test suite's real Chromium (clone mounts,
tears down, lines settle, recovery + replay) rather than watched. Worth a
scroll-through on a real browser.

**Live artifact not republished** — same collage-placeholder hold.

## The specimen error goes behind a reveal (2026-09-07)

Branch `feature/specimen-hover-reveal`. Igor: *"make it that the mistake only
shows when we hover over it, but make it obvious it should be hovered."* This
**retires the S6 performed correction** (`initCorrections`, `.spec__perform`,
the FLIP, the two follow-up fixes above) — a self-correcting animation and a
hidden-until-hover error are mutually exclusive. Answered questions settled the
shape: the *"Correct:"* line shows at rest; the error sits behind a **labelled
prompt**; touch/keyboard get a **tap/Enter toggle**.

- **`initSpecimenReveal()`** (wired before the reduced-motion return, next to
  `initSpecimenPermalinks` — it's an affordance, not motion). Per specimen it
  builds `.spec__reveal > button.spec__prompt` and sets `hidden` on the real
  `.line-spec.wrong`. The button mirrors `.line-spec`'s mono / size / amber
  left-rule and carries `[+] Show the common mistake` with an underline; its
  content **swaps in place** to the cloned error sentence (`.sig` glyph + the
  `<del>` word in amber) with the marker flipping to `−`. `aria-expanded`
  tracks state; the pointer dot already goes specimen-amber over it (HOT
  includes `<button>`). All three specimens, register one included.
- **Interaction.** `open = hover || lock`. `mouseenter`/`mouseleave` preview;
  `click` (tap / Enter / Space) toggles `lock` and clears `hover` so a tap
  owns the state. No focus-preview — a mouse click that leaves the button
  focused can't wedge it open; keyboard is Tab-then-Enter. Opening shifts
  nothing below it (measured 0px on the "Correct:" line and the explanation).
- **`.line-spec[hidden] { display: none }`** — `.line-spec` sets `display:
  flex`, which out-specifies the UA `[hidden]` rule (the same trap the file
  already notes for `.spec__permalink-status`); `.spec__prompt-mistake` uses
  `:not([hidden])` for the same reason.
- **Degrades to today's page.** No JS → no button, the untouched static
  `<del>`/`<ins>` pair. Reduced motion → the button still works (no
  transition to drop; nothing was ever animated). The real `.wrong` line
  stays in the DOM for the no-JS render and is reachable through the button
  (a disclosure) for assistive tech.

**Tests.** `test_motion.py`: the three S6 beat tests removed (mechanism gone),
replaced by `test_specimen_reveal_holds_no_transform`; the injected-probe
cursor test now hovers the real `.spec__prompt`. `test_a11y.py`: the
performed-correction / reduced-motion-static-pair cases replaced by
`test_specimen_reveal_is_an_accessible_disclosure`,
`test_specimen_reveal_works_under_reduced_motion`,
`test_specimen_mistake_is_hidden_until_hover_or_tap`;
`test_specimen_rows_have_text_equivalent_for_correctness` reads
`text_content` now (the `.wrong` label renders nothing while `[hidden]`).
`test_layout.py`: the wrong/right gap check runs without JS (both lines only
coexist there now). Full suite **185 passed**; the 3 failures
(`test_collage_nav_icons.py` ×2, `test_i18n.py` langswitch-shift) are the
concurrent P19/P20 masthead/collage-nav work and fail without this branch too.

Not verified by eye — the preview pane doesn't paint on demand this session;
structure, styling, the hover/lock state machine, i18n of the label and
zero layout-shift were checked through the DOM and the test suite's real
Chromium. Worth a scroll-through on a real browser.

**Live artifact not republished** — same collage-placeholder hold.

## P22 — the masthead mark draws itself in (2026-09-07)

Branch `feature/lockmark-draw`. Files: `index.html`, `style.css`, `main.js`,
this note. Igor asked for the navbar logo to "appear line by line … as if
drawn by paint or pencil", repeating on every hover. Design/animation review
narrowed it: **the V/Y glyph only, never the Lora wordmark** (filled serif
letters can only be traced, not written, and the mark is a "never redraw"
asset); and **a single considered entrance**, not a logo that re-performs on
every pass-over — a wordmark is a fixed point on the page. Then several tuning
passes: speed ("slow it down 50%", "another 30%", "decrease it by 50%" again,
then "+40%" back), start delay ("half a second, not two"), strokes made
sequential ("after the first line is drawn the second starts immediately"),
easing (`--e` felt staccato → `linear` for a slick constant-speed trace), and
finally **replay removed** — a hover repeat was built and then cut ("we agreed
it should show once and then stop"). Landed on a slow, deliberate,
one-line-at-a-time draw that plays exactly once, well clear of §04's tempo.

- **Reuses §04's S7 draw wholesale.** The masthead mark and the origin mark
  are geometrically identical (same `#glyphV` d=, same stem d=, just scaled
  `1.9403`). So `index.html` moves the amber V's d= verbatim into `<defs>` as
  `#lockV`, references it twice via `<use>` clipped at x=50, and adds three
  clipPaths (`#lockClipLeft/Right/Stem`, own ids — one document) matching
  §04's. No path coordinate is touched; paint order stays stem→V so the
  resting mark is pixel-identical to before. (The animation itself — easing,
  keyframes, clip bounds — then diverged from §04; see the next bullet.)
- **Draw order = the natural V gesture.** Left arm top→vertex, right arm
  vertex→tip, then the stem drops — the same "two for the V, one for the
  stem" the §04 copy describes.
- **Timing, easing and clip bounds all diverge from §04 on purpose.** §04's
  `.45s / .22s` overlapping strokes on `--e`, each clipped to a 100-unit
  half-box, are a one-shot under a scroll-reveal fade. At this mark's
  deliberate speed two things about that read wrong and Igor kept feeling it
  ("too fast" ×3, then "same or worse … make it slick and smooth"):
  - **`--e` is the wrong curve for a trace.** A hard ease-out fires each
    stroke ~80% in a blink then crawls the tail — pop / hang / pop, velocity
    collapsing to near-zero exactly at the vertex where the next stroke
    starts. Switched to **`linear`**: constant pen speed, left+right arms one
    even sweep through the vertex. Not a second character curve beside `--e` —
    the absence of one; `.scrollcue` already runs `ease-in-out` for its own
    reason.
  - **The half-box clips are way bigger than the ink.** The V arms only ink
    y≈15..57 of the 100-unit box, so ~half of each run revealed empty space —
    the stroke "appeared then finished" in a burst partway through its
    timeline, which is exactly the stop-start Igor was describing. New
    `@keyframes lockmark-arm-l/-r` grow a 42-unit band (y15..57), so the run
    maps 1:1 to visible stroke progress. Stem's §04 box was already close to
    its ink; it keeps `glyph-draw-stem`. Clip rects in `index.html` carry the
    tight bounds full-size (no-JS shows the whole mark); `style.css` collapses
    them under `html.js` and the reduced-motion block forces them back.
  **Fully sequential**: `animation-delay` `0 / 1s / 2s`, each the previous
  plus a whole run, so a stroke starts exactly as the prior ends — no overlap,
  no gap. Per-stroke run `1s` (settled after one more "+40% speed" pass once
  the delay and easing were right). Total ~3s. Bespoke tempo for the
  mark-draw, not a second reveal rhythm — the reveal system is untouched.
- **`initLockmark()` in `main.js`**, wired past the reduced-motion return next
  to `initOrigin` — pure decoration. It is now four lines: `setTimeout` adds
  `.is-drawing` to `.lockup` once, `LOCKMARK_INTRO = 150ms` after init (a beat
  so it reads as deliberate, not a frame-1 glitch), and never removes it. The
  three clip rects sit at `forwards`, so the finished mark just holds. An
  earlier version replayed on `mouseenter` and carried a `drawing` flag +
  reflow-restart + `animationend` backstop to keep a mid-draw re-enter from
  restarting it ("spinning like crazy", à la F1); all of that came out with
  the replay.
- **Degrades.** Hidden start state is `html.js`-only, so no-JS / no-GSAP shows
  the finished mark. `@media (prefers-reduced-motion: reduce)` forces the clip
  rects to their ink bounds (`height: 42px` arms / `44px` stem, `y: 15px`
  right, `animation: none`) — needed because `initLockmark` never runs under
  reduce, so nothing else would open them. `failsafe()` gained a guarded line
  that arms the draw if `initLockmark` never ran at all; it no-ops on the
  normal path (class already on by 150ms).
- **No transform channel used** — it's a clip-rect wipe, so it can't collide
  with the magnetic pull that also targets `.tool` / `.origin__mark`.

**Verified** against a hand-started `localhost:8010` (the pane can't run the
repo's server — sandbox denies `os.getcwd`): no console errors; resting mark
intact in Charcoal + Cream, EN + RU, 1280px + 375px; no horizontal overflow
(`scrollWidth == clientWidth` at both widths); `.lockup` holds its 176px floor
on mobile. The clip animation was proven by pausing each `getAnimations()[0]`
and scrubbing `currentTime` — easing reads `linear`, delays are `0 / 1s / 2s`,
and with the tight clip bounds `getComputedStyle(rect).height` tracks 1:1 with
time (50% run → 21px of 42; before the retighten, 50% run was already ~100%).
A paused mid-draw screenshot shows one stroke at a time, partially drawn, the
rest absent; the vertex handoff is continuous (left hits it at 1s, right
leaves it at 1s). The free-running clock in the preview pane doesn't advance
in a bare await loop, so the real-speed run is worth a look on a real browser.
Reduced-motion path checked by CSS-rule inspection + the fact that
`initLockmark` sits after the `if (reduce) return`.

**Live artifact not republished** — same collage-placeholder hold.

## Cream is the default pair; charcoal is opt-in only (2026-09-07)

Branch `feature/lockmark-draw` (continued). Files: `style.css`, `theme.js`,
`index.html`, this note. Igor: "make cream the default one, only moving to
dark one if the choosers chose to." Previously the page followed the OS
`prefers-color-scheme` when the reader had made no choice — dark OS opened on
charcoal. Now cream opens in every case and charcoal appears only after the
theme control is used.

- **`style.css` cascade inverted.** The base `:root` block used to hold the
  charcoal values with the cream pair layered on top via
  `@media (prefers-color-scheme: light)` and `:root[data-theme="light"]`.
  Base `:root` now carries the **cream** values, and a single new
  `:root[data-theme="dark"]` block carries the charcoal counterparts —
  `--bg --green --fg --fg2 --rule --amber-text --green-text --amber-dim
  --green-dim --collage-filter --cursor-active-ink`. No
  `prefers-color-scheme` branch anywhere now. `--amber` stays fixed (not
  theme-swapped) as before. Same ten pair values, same tuned contrast
  shades — only which selector owns which set changed. No component rule
  referenced `[data-theme="light"]`, so nothing else moved.
- **`theme.js`.** `effectiveTheme()` falls back to `'light'` instead of the
  OS query. The `prefersLight` matchMedia var and its `change` listener are
  gone (nothing to react to). `applyTheme()` unchanged: no stored choice →
  no `data-theme` attribute → base `:root` → cream; `'dark'` stored →
  `data-theme="dark"`; `'light'` stored → attribute set but resolves to the
  same base cream. The switch handler and `localStorage` key
  (`vitnyr-theme`) are untouched, so an existing reader who had picked
  charcoal keeps it.
- **`index.html`.** Static `<meta name="theme-color">` flipped to `#EFEBE3`
  so a no-JS load's browser chrome matches the cream default too.

**Verified** against a hand-started `localhost:8010`. With
`vitnyr-theme` cleared and the tab's `prefers-color-scheme` emulated **dark**:
`data-theme` is absent, `--bg` resolves `#EFEBE3`, `meta[theme-color]` is
`#EFEBE3` — OS dark no longer forces charcoal. Clicking `.themeswitch` →
`data-theme="dark"`, `--bg` `#14181A`, `localStorage.vitnyr-theme` `"dark"`,
button relabels to Cream/Крем; survives reload. Emulated **light** with no
stored choice → cream as well. No console errors; `scrollWidth <=
innerWidth`. Both palettes screenshotted on the hero (charcoal and cream) via
a direct attribute set after load — the preview pane's on-demand repaint
means the below-hero reveals were confirmed by reading the DOM (sections at
`opacity: 1`, `.reveal` elements `is-in`) rather than by eye; worth a
scroll-through on a real browser.

**Live artifact not republished** — same collage-placeholder hold.

## Collage — first real photos (2026-09-07)

Igor supplied the first real photographs of himself for the `#collage` view.
Three landed the same day, all in the climbing group:

### `climb-01-board` — seated at the foot of the wall

A front-on frame of him seated on the pad at the foot of an indoor bouldering
wall, blue volumes behind. It replaces the `climb-01-board` stand-in — the
first climbing 4:5 slot.

- **Source** `~/Downloads/PXL_20260625_140608117.PORTRAIT.jpg`, 3072×4080.
- **Edit** crop-to-4:5 only (kept full width, trimmed height to 3840 with an
  180px top bias so the wall reads above the head and the pad edge stays at
  the bottom), then a gentle `ImageOps.autocontrast(cutoff=0.5)`. No colour
  work — the tile renders through `--collage-filter` grayscale anyway.
  High-res edited master kept at
  `Claude outputs/climb-01-board_v2_edited_highres.jpg` (3072×3840).
- **Derived** `assets/collage/climb-01-board.jpg` 450×563 and
  `climb-01-board@2x.jpg` 900×1125, JPEG q82 — same dimensions and `--45`
  class as the stand-in, so no layout shift and the ratio contract holds.
- **Content vs. intent** the shot list wanted `climb-01` as a mid-move board
  shot; this is a between-attempts seated frame. The slot, its ratio and its
  reading order are unchanged; only the frame's subject differs. `figcaption`
  is now *"At the foot of the wall, between attempts." / "У подножия стены,
  между попытками."* and the `<img alt>` carries a real claim-free
  description (English only — there is no alt i18n mechanism and `CLAUDE.md`
  forbids inventing a third one).
- Provenance note updated in `assets/collage/PLACEHOLDERS.md`.

### `climb-06-wide` — mid-move on the overhang, from the floor

A low-angle action frame: Igor tensioned on a steep overhanging spray wall,
one hand on a hold, body running the diagonal. Replaces the `climb-06-wide`
stand-in — the second climbing 3:2 slot. Its shot-list intent ("the board
from the floor") and its existing caption *"The board, from the floor." /
"Доска — снизу, от пола."* both fit as-is; only the `<img alt>` was filled in.

- **Source** `~/Downloads/Climbing Photos/IMG_8681.CR2` — Canon RAW,
  5472×3648 (native 3:2). Decoded to JPEG with `sips` (no dcraw/ImageMagick
  on this machine), then edited in Pillow.
- **Edit** the first pass sat too wide — Igor small, dead gym wall filling the
  right half. Re-cropped tight to a 4050×2700 window (still exactly 3:2) on
  the figure, cutting the empty right-side wall and some ceiling.
  `autocontrast(cutoff=0.5)` then `Brightness ×1.06`, `Contrast ×1.03` — the
  gym frame was underexposed and needed a lift the seated shot did not. No
  colour work. Master at
  `Claude outputs/climb-06-wide_v4_edited_highres.jpg` (4050×2700).
- **Derived** `climb-06-wide.jpg` 450×300 and `climb-06-wide@2x.jpg` 900×600,
  JPEG q82 — same dimensions and `--32` class as the stand-in.

Provenance note updated in `assets/collage/PLACEHOLDERS.md`.

### `climb-05-rest` — at the crag, between climbs

Igor at the foot of an **outdoor crag**, mid-gesture and laughing, a belayer
and a second partner beside him (both backs to camera, not identifiable).
Replaces the `climb-05-rest` stand-in — a climbing 1:1 slot.

- **Source** `~/Downloads/climbingl.jpg` — a low-res phone photo, 960×1280.
  Softer than the two DSLR frames; acceptable only because the tile renders
  small and grayscale.
- **Edit** 1:1 crop (720×720 window at 240,360) tight on Igor, keeping him
  whole with the two partners as edge context; `autocontrast(cutoff=0.4)` +
  `Brightness ×1.05`, `Contrast ×1.04`; no colour. Upscaled 720→900 for the
  `@2x`. Master at `Claude outputs/climb-05-rest_v1_edited_highres.jpg`.
- **Derived** `climb-05-rest.jpg` 450×450 and `climb-05-rest@2x.jpg` 900×900,
  q82 — same dimensions and `--11` class as the stand-in.
- **Caption** changed from *"Resting on the wall between goes."* to *"At the
  crag, between climbs." / "У скалы, между попытками."*; real claim-free
  `<img alt>`.
- **Lede softened.** This is the first crag frame, and the climbing group's
  lede used to read *"trained on an adjustable board rather than a crag. The
  point is deliberate practice, not adventure."* — which the photo
  contradicts. Igor's call (2026-09-07): keep the photo, reword the lede.
  Now: EN *"A 7c redpoint indoors and a 7C Kilter boulder, built on an
  adjustable training board. The point is deliberate practice."*; RU *"7c с
  пробитием на скалодроме и болдер 7C на Kilter — наработано на регулируемой
  тренировочной доске. Смысл в осознанной практике."* The two confirmed
  grade facts are still worded exactly; only the anti-crag / anti-adventure
  clauses are gone.

Provenance note updated in `assets/collage/PLACEHOLDERS.md`.

**Live artifact not republished.** The other collage frames are still
stand-ins, so the Collage Stage 3 hold stands until the rest of the shoot
lands. (Superseded same day — see below.)

## Collage — two more real photos (2026-09-07)

Igor supplied two more real photos and asked for them in the vacant climbing
slots. The climbing group is now **5 real / 1 placeholder** (`climb-03-feet`
alone).

### `climb-04-crimp` — on rock, mid-route

Igor on an outdoor rock face, on a top rope, reaching for a hold. Replaces
the `climb-04-crimp` stand-in — a climbing 4:5 slot. This is the slot the
shot list earmarked for a chalked-hand crimp close-up (paired with the chess
"hands" tile); that pairing is dropped. Slug keeps `-crimp` so the four
`data-src` / `srcset` / `noscript` references and the BUILD-NOTES trail don't
have to churn — same reasoning as `climb-01-board` keeping `-board`.

- **Source** `~/Downloads/l.jpg`, 1280×960, delivered rotated 90° CW (phone
  export, Display P3, no EXIF orientation). Rotated upright in PIL
  (`rotate(-90, expand=True)`).
- **Edit** crop-to-4:5 on the figure (`yoff=0.25`, keeps the reaching hand
  and head in the upper third, feet and a margin of rock below);
  `autocontrast(cutoff=0.5)`; no colour. Master at
  `Claude outputs/climb-04-crimp_v1_edited_highres.jpg`.
- **Derived** `climb-04-crimp.jpg` 450×563 (q62) and `climb-04-crimp@2x.jpg`
  900×1125 (q54) — same dimensions and `--45` class as the stand-in. Dense
  lichen-rock texture does not compress small; 246 KB `@2x` is roughly parity
  with `climb-05-rest`'s 231 KB and only matters once the artifact hold lifts.
- **Caption** changed from *"A hand set on a crimp." / "Рука на мизере."* to
  *"On rock, mid-route." / "На скале, посреди маршрута."*; real claim-free
  `<img alt>`.

### `climb-02-chalk` — at the belay loop, before setting off

A hand pinching the harness belay loop, feeding the rope through, before a
climb — outdoors, grass behind. Replaces the `climb-02-chalk` stand-in — a
climbing 1:1 slot. Shot-list intent was chalking up from a chalk bag; that is
dropped, slug keeps `-chalk`.

- **Source** `~/Downloads/climbing.jpg`, 720×1280 phone photo, underexposed.
- **Edit** 1:1 crop (`yoff=0.60`, centres the hand + belay loop);
  `Brightness ×1.20`, `Contrast ×1.08`, then `autocontrast(cutoff=0.4)`; no
  colour. Master at `Claude outputs/climb-02-chalk_v1_edited_highres.jpg`.
- **Derived** `climb-02-chalk.jpg` 450×450 and `climb-02-chalk@2x.jpg`
  900×900, q78 (143 KB `@2x`) — same dimensions and `--11` class as the
  stand-in.
- **Caption** changed from *"Chalking up between attempts." / "Магнезия между
  попытками."* to *"At the belay loop, before setting off." / "У страховочной
  петли, перед стартом."*; real claim-free `<img alt>`.

**Still Igor's to confirm:** the two new EN/RU captions and alt strings, and
that `climb-04-crimp` is in fact him (helmet + angle hide the face).

**Live artifact still not republished** — `climb-03-feet`, all `en-*`, all
`chess-*` remain stand-ins, so the Collage Stage 3 hold stands.

> Superseded a few hours later: `climb-04-crimp` is no longer cropped and is
> now the group's span-2 hero; `climb-06-wide` was re-cropped 3:2 → 4:5;
> `climb-03-feet` was dropped. See the next section.

## Collage — rock-route hero (2026-09-07)

Same day, Igor: don't crop the rock-route photo, colour-correct it only, and
give it "more real estate" next to `climb-06-wide`; and crop `climb-06-wide`
"even further so it's seen more vertically". Net effect: the climbing group
loses its last stand-in and its bottom row becomes a large vertical of Igor
on real rock beside a taller crop of the overhang board.

### `climb-04-crimp` — uncropped, span-2 hero

- **Re-processed from `~/Downloads/l.jpg`**: `rotate(-90, expand=True)` to
  upright, `autocontrast(cutoff=0.5)`, **no crop** — the full 960×1280 (3:4)
  frame. Master `Claude outputs/climb-04-crimp_v2_edited_highres.jpg`.
- **Derived** `climb-04-crimp.jpg` 450×600 (q66) and `@2x` 900×1200 (q58,
  278 KB — rock texture, comparable to `climb-05-rest`; matters only once the
  hold lifts).
- **Figure** class `--45` → **`--34`** (new ratio, `aspect-ratio: 3/4`) plus
  **`--span2`** (`grid-column: span 2` at ≥900px only). It moves to DOM
  position 5 so it sits directly left of `climb-06-wide`; group order is now
  `01, 02, 05, 04, 06` (NN slugs stop tracking reading order — the reorder is
  block moves, no file renames).
- Caption unchanged from the earlier pass ("On rock, mid-route.").

### `climb-06-wide` — re-cropped to 4:5

- From the existing master `Claude outputs/climb-06-wide_v4_edited_highres.jpg`
  (4050×2700): vertical crop to **4:5**, x-offset 0.70 (right-biased) so the
  whole diagonal figure and the floor mats stay in; no other grade change.
  New master `…_v5_edited_highres.jpg`.
- **Derived** `climb-06-wide.jpg` 450×563 and `@2x` 900×1125 (q72, 89 KB).
- **Figure** class `--32` → `--45`. `--32` is now unused in the climbing
  group. Caption unchanged ("The board, from the floor." — still shot from
  the floor).

### `climb-03-feet` — dropped

The last climbing stand-in (a LoremFlickr swing-set frame). Removed the
`<figure>` and both JPEGs. `collage-shotlist.md` allows a group of five, and
this makes the **whole climbing group real**. Its 3:2 slot is not
backfilled — the group is `01(4:5) 02(1:1) 05(1:1)` over
`04(3:4, span-2) 06(4:5)`.

### CSS

One new invariant break, noted in `style.css`: the ≥900px rule now has
`.collage__fig--span2 { grid-column: span 2 }`. Grid placement, not a
transform, so the reveal channel is untouched (`CLAUDE.md` motion rule holds).

### Verified (localhost:8010, pane hidden → DOM-measured)

- 1280px: row 1 = three tiles at y-equal; row 2 = span-2 hero (759×1047)
  at x64 with `climb-06-wide` (365×492) at x851 immediately right. No
  horizontal overflow (`scrollWidth == clientWidth == 1280`).
- 375px and 768px: no overflow; `--span2` inactive below 900px, hero renders
  as a single full-width 3:4 tile.
- `climb-04-crimp@2x` and `climb-06-wide@2x` render correct (direct GET +
  grayscale sim); `climb-03-feet` now 404s.
- No new animation; `prefers-reduced-motion` path unaffected.

**Still Igor's to confirm:** same as above (captions/alt, and that the
rock-route climber is him). **Artifact still on hold** — `en-*` and `chess-*`
are all stand-ins.

### `climb-02-chalk` — also uncropped (2026-09-07, later)

Igor again: the belay-loop frame is "still cropped" — use the full frame.
Re-processed from `~/Downloads/climbing.jpg` (720×1280) with **no crop**:
`Brightness ×1.20`, `Contrast ×1.08`, `autocontrast(cutoff=0.4)`, no colour.
Master `Claude outputs/climb-02-chalk_v2_edited_highres.jpg`.

- **Derived** `climb-02-chalk.jpg` 450×800 and `@2x` 900×1600 (q75, 223 KB —
  parity with `climb-05-rest`; only matters once the hold lifts). Source is
  720 wide, so the `@2x` is a mild 1.25× upscale — same call as
  `climb-05-rest`.
- **Figure** class `--11` → **`--916`** (new ratio, `aspect-ratio: 9/16`).
  It stays at DOM position 2, so row 1 is now `01 (4:5)`, `02 (9:16, tall)`,
  `05 (1:1)` — ragged, `align-items: start` handles it. Caption/alt
  unchanged.
- No layout-shift risk: the box is ratio-locked before the image loads, same
  as every other tile.

## Collage — paired flow-over bottom row (2026-09-07, later still)

Igor: the two climbing photos should take the bottom row completely, "full
sized", and hovering one should make it flow over the other and become full
sized — asked for a plan first. Plan reviewed; his calls: **crop both to
3:2**, hover **fills the row width** (not the whole uncropped frame, not a
lightbox), rock-route used **as-is** (soft). Built as `.collage__pair`.

**Supersedes** the `--span2` hero + `--34` (`climb-04-crimp`) and the 4:5
re-crop (`climb-06-wide`) from earlier the same day. Row 1 is unchanged.

### Layout

- `.collage__pair` is one grid item, `grid-column: 1 / -1`, replacing the two
  separate figures. Inside: `.collage__pair__band` holding two
  `.collage__pair__fig` (`--l` = `climb-04-crimp`, rock route; `--r` =
  `climb-06-wide`, overhang), each with a `.collage__slot > img` and a
  `<figcaption>`.
- **Base / fallback** (this is the default, not the media-query branch): the
  band is `display:block`, the two figures are static, each a full 3:2
  bordered tile with its caption, stacked with `--collage-gap-y` between.
  Nothing hidden, no interaction needed.
- **Enhanced**, gated to `@media (min-width:900px) and (hover:hover) and
  (prefers-reduced-motion:no-preference)`: the band is
  `position:relative; aspect-ratio:3/2`, the figures are `position:absolute;
  inset:0`. `--l` slot `clip-path: inset(0 40% 0 0)` (left 60% shown), `--r`
  slot `inset(0 0 0 40%)` (right 60%), ~20% overlap in the middle with `--r`
  (z 2) over `--l` (z 1). Captions are `position:absolute; top:100%`, one
  per side, always visible (band has `margin-bottom: 2.6em` for them).

### The animation

`.collage__pair__fig:hover, :focus-within` → that figure `z-index: 3` and its
slot `clip-path: inset(0 0 0 0)` — opens to the full band width, flowing over
the neighbour, which stays put underneath. Transition is **`clip-path`
only**, new token `--pair-flow: .5s`, easing `--e`. No `transform`, no
`width`, no layout: the band is aspect-locked so the row never changes
height, and the reveal's transform channel is never touched (the CLAUDE.md
motion rule). Reverting on mouse-out / blur clips back to 60/60.

Keyboard: each `<figure>` has `tabindex="0"`, so `:focus-within` gives the
same reveal; `:focus-visible` draws a ring, `:focus` (mouse) does not.

`.collage__pair` keeps `.reveal is-in` — same one-time entrance
(opacity + translateY) as every tile, handled by `armCollageReveals`.
`clip-path` and `transform` are independent properties, so the entrance and
the hover don't fight.

### Cropping

- `climb-04-crimp` (left): `l.jpg` → `rotate(-90)` → drop the left 300px so
  the climber moves toward the outer edge → 3:2 → `autocontrast(0.5)`.
  1200×800 (q60, upscaled from ~660 wide → soft, accepted) + 600×400.
  Master `Claude outputs/climb-04-crimp_v3_edited_highres.jpg`.
- `climb-06-wide` (right): from `climb-06-wide_v2` master (5496×3664) → drop
  the right 1400px so the climber moves toward the outer edge → 3:2, no
  re-grade. 1200×800 (q74, crisp) + 600×400. Master `…_v6_edited_highres.jpg`.
- Slugs unchanged (`-crimp` / `-wide`), `srcset` descriptors now `600w` /
  `1200w`.

### CSS invariant touched

`style.css` line ~1057 still says the groups are "plain repeating grids …
no overlap". That holds for the three grids themselves; `.collage__pair` is
a single grid item that overlaps *its own two children* on hover. Recorded
in the `.collage__pair` comment block; no third colour, shadow or radius,
one easing, one added duration token.

### Verified (localhost:8010, pane hidden — DOM/geometry + forced-instant clip)

- 1280px enhanced: `.collage__pair` `grid-column: 1 / -1`; band relative, 3:2,
  1152×768; both figs `position:absolute` filling it; `--l` clip
  `inset(0 40% 0 0)` z1, `--r` `inset(0 0 0 40%)` z2. Focus `--l` → its slot
  `inset(0px)`, z3, image covers `--r` (screenshot); focus `--r` → mirror.
  Blur → back to 60/60. Captions both visible below. No horizontal overflow
  (`scrollWidth == clientWidth == 1280`).
- 375px fallback: band static / `aspect-ratio:auto`; figs static, clip
  `none`, slots `aspect-ratio:3/2`; the two figures stacked (different `y`),
  335px wide, captions between. No overflow.
- Reduced-motion / touch: same fallback (the enhanced rules are behind
  `hover:hover` + `no-preference`, so they simply don't apply).
- Grayscale `--collage-filter` resolves on the pair imgs (checked light).
- Image files served: `climb-04-crimp@2x.jpg` and `climb-06-wide@2x.jpg` both
  1200×800 3:2 (direct GET + tab title), right climbers, right framing.

**Artifact still on hold** — `en-*` and `chess-*` are all stand-ins.

### Reverted to a plain 50/50 split (2026-09-07, later still)

Igor: the flow-over "doesn't really work well" — go back to the two photos
just splitting the bottom row into two equal zones, cropped to fit.
`.collage__pair` is now a plain two-column grid (`1fr 1fr` at ≥600px, one
column below) inside the full-width grid item — no band, no `clip-path`, no
hover/focus behaviour, no `tabindex`, `--pair-flow` token removed. Each
figure is a normal 3:2 `.collage__slot` and its own `.reveal` (staggers like
every other tile). Both photos re-cropped to a **centred** 3:2 (the
outer-edge bias only mattered for the clip); `climb-04-crimp` from `l.jpg`
rotated upright (`yoff 0.25`), `climb-06-wide` near-native from the v2
master. Masters `climb-04-crimp_v4` / `climb-06-wide_v7`. Verified 1280
(two equal 562-wide 3:2 zones, same row) and 375 (stacked), no overflow.

## Collage — first real chess frame (2026-09-08)

`chess-01-board` is now a real photograph of Igor — mid-move at an outdoor
tournament, shirt-sleeve reach across the board, eyes down on the position.
Source `IMG_7689.JPG` (1280×853, native 3:2), supplied by Igor. It's the
first real frame in the chess group; the other five `chess-*` slots plus all
`en-*` stay stand-ins, so the **artifact hold still stands**.

First pass was a tight 4:5 portrait crop on Igor (to keep the other players
at the table out of frame, as he'd asked). Igor's call on seeing it: too
tight, "there is no chess seen — don't crop." So:

- **Edit** the **full frame, uncropped**. Native 1280×853 ≈ 3:2; gentle
  `ImageOps.autocontrast(cutoff=0.5)`, no colour (the per-theme
  `--collage-filter` greys it at display). Resized to 900×600 / 450×300 with
  a light unsharp mask — a straight downscale from the source, so it's sharp.
  `@2x` 80 KB (≤90 KB budget). The other players at the table are visible;
  that's the accepted trade for showing the board and clocks.
- **Slot** changed `--45` → `--32` (`index.html`), and the `<img>` /
  `<noscript>` `width`/`height` from `900`/`1125` to `900`/`600` — so the
  reserved box matches the frame and CLS stays zero. Caption "Over the board,
  mid-game." / «За доской, посреди партии.» still fits, unchanged.
- Chess group's desktop row 1 is now `--32` / `--11` / `--32` (chess-01,
  chess-02-clock, chess-03-study). Ragged bottom — the 1:1 clock tile is
  tallest, the two 3:2 align to the top of the row, which the
  `align-items: start` grid already does (see the `.collage--group` comment).
- **Verified** (localhost:8013, pane mostly hidden — DOM/geometry): at
  1280px the chess group is a clean 3×365px grid, `scrollWidth == innerWidth`
  (no overflow); chess-01 slot resolves `aspect-ratio: 3 / 2`,
  `object-fit: cover`, `--collage-filter` applied. File served and decodes at
  900×600 via a direct `Image()` load (the pane's own cache holds stale
  low-res entries for every collage URL without a query string — a dev
  artifact only). Grayscale treatment simulated for the cream theme. Not
  re-checked by eye in the routed view.

## Collage — two more real chess frames (2026-09-08)

Igor sent two more of his own chess photos, "another 2 for chess section,"
with a clear instruction after the earlier back-and-forth: **don't crop them
down — either crop so the idea of the photo survives, or not at all.** So
both landed in slots whose ratio the photo already had; no ratio classes
changed, no `width`/`height` changed, captions rewritten to match.

- **`chess-04-reset`** (the `--45` slot, was "Pieces back to the starting
  rank.") — Igor mid-move, fingers on a pawn, glasses, clock in frame,
  stone-wall venue. Source was a 1102×1422 phone frame (≈4:5 already).
  Trimmed **44 px of out-of-focus wall off the top** to make it an exact
  4:5 — the only cut. `autocontrast(cutoff=0.5)`, no colour, 900×1125 /
  450×563. Caption → "Mid-move, on the clock." / «Ход — под часами.» Slug
  unchanged (content diverged from "reset", same call as `climb-04-crimp`).
- **`chess-05-pieces`** (the `--11` slot, was "Captured pieces, off to the
  side.") — a hand-carved figurative set mid-position on a carved table.
  Source `camphoto_684387517.jpg` 3024×4032; the bottom third was a
  serving-cart drawer with a white knob and a saucer — not the subject.
  **Square crop on the board** drops exactly that and nothing else: whole
  board, all pieces, carved frame on all four sides. `autocontrast`, no
  colour, 900×900 / 450×450. `@2x` ≈ 155 KB — the carved-wood detail
  resists JPEG; still well under the shipped climbing frames (~220 KB), and
  the weight budget has been aspirational since those landed. Caption → "A
  hand-carved set, mid-game." / «Резной комплект, партия в разгаре.»

Chess group is now three real frames (01 `--32`, 04 `--45`, 05 `--11`) and
three stand-ins (02 `--11`, 03 `--32`, 06 `--32`). Desktop rows:
`--32`/`--11`/`--32` then `--45`/`--11`/`--32` — one tall tile (04), the
rest short/medium, top-aligned by the existing `align-items: start`.

**Verified** (localhost, pane hidden — DOM/geometry + fresh `Image()`
decode): both files decode at their stated sizes; chess-04 slot resolves
`aspect-ratio: 4 / 5`, chess-05 `1 / 1`, both `object-fit: cover` +
`--collage-filter`; `scrollWidth == innerWidth` at 1280 (no overflow);
`width`/`height` attrs match the delivered pixels so CLS stays zero.
Grayscale treatment simulated for the cream theme — both read as intended.
Not re-checked by eye in the routed view. **Artifact hold still stands** —
`en-*`, `chess-02`, `chess-03`, `chess-06` are still stand-ins.

## Collage — a real park-chess frame (2026-09-08, later)

Igor: "another one add to the collage," with a life-size outdoor chess photo
of his own — a paved board in a park, a game in progress, spectators at the
left, trees behind. Different register from the three tournament frames: the
casual, public side of the same discipline.

Landed in the last square chess slot, replacing the `chess-02-clock`
stand-in. Source `2026-09-08 16.00.54.jpg` (960×1280 phone portrait).
**Centred 1:1 crop lifted 80 px** (centred would cut 160 px each side; the
lift trades empty foreground paving for the pieces and onlookers) — whole
board, every standing piece, the spectators and the park all kept. This is
the "crop so the idea survives" case from the earlier chess rounds, not a
crop-down. `autocontrast(cutoff=0.5)`, no colour; straight downscale with a
light unsharp mask to 900×900 / 450×450. `@2x` ≈ 222 KB — the tiled board
and foliage are high-frequency and resist JPEG, in line with the real
climbing frames (~220 KB); the weight budget has been aspirational since
those.

- Slot **unchanged**: `--11`, `width`/`height` already `900`/`900`, so CLS
  stays zero and no CSS moved.
- Slug **keeps `-clock`** though the frame has no clock — same call as
  `chess-04-reset` / `climb-04-crimp`, to avoid churning filenames/srcset.
- Caption rewritten "The clock, between moves." →
  **"A life-size board, out in the park."** / «Доска в полный рост, в
  парке.» — grade-neutral, claim-free, `<img alt>` stays empty.

Chess group is now four real frames (01 `--32`, 02 `--11`, 04 `--45`,
05 `--11`) and two stand-ins (03 `--32`, 06 `--32`). Desktop rows
`--32`/`--11`/`--32` then `--45`/`--11`/`--32` — unchanged.

**Verified** (localhost:8010, pane hidden — DOM/geometry + fresh `Image()`
decode): file decodes at 900×900; `chess-02` slot resolves
`aspect-ratio: 1 / 1`, `object-fit: cover`, `--collage-filter` applied;
`scrollWidth == innerWidth` at 1280 and 375 (no overflow); RU caption
renders. Grayscale simulated for the cream theme — reads as intended. Not
re-checked by eye in the routed view. **Artifact hold still stands** —
`en-*`, `chess-03`, `chess-06` are still stand-ins.

## Collage — chess group drops to four real frames (2026-09-08, later still)

Igor: "remove picture 3 and 6 for now in collage, they are not mine. leave 4
of mine. make sure they get enough space and everything nicely aligned."
`chess-03-study` and `chess-06-notation` were the last two chess stand-ins
(LoremFlickr, never Igor); the other four (`chess-01` `--32`, `chess-02`
`--11`, `chess-04` `--45`, `chess-05` `--11`) are his own photos.

- **Markup:** both stand-in `<figure>`s deleted from `index.html`. The
  four real figures keep their ratio classes and captions untouched. The
  `.jpg`/`@2x.jpg` files for 03 and 06 are left on disk (Igor said "for
  now" — reversible; provenance still recorded in `PLACEHOLDERS.md`).
- **Layout:** a fourth stand-in used to fill the third desktop column, so
  the group was a 3-wide grid twice over. Four frames in a 3-wide grid
  leaves a one-tile orphan row. New modifier `.collage--group--pairs` on
  the chess `.collage` div overrides the `@media (min-width: 900px)`
  `repeat(3, 1fr)` to `repeat(2, 1fr)` — a 2×2 of equal columns, each
  ~562px at 1280 (roughly half the group width, vs ~365px at 3-up). The
  600–900px rule was already 2-up, so only the ≥900 case changed. The
  English group (still six stand-ins) and the climbing group (its own
  `:has(.collage__pair)` 64/45/80fr rule) are untouched.
- `sizes` on the four chess `<img>`/`<noscript>` pairs went
  `(min-width: 900px) 33vw, (min-width: 600px) 50vw, 100vw` →
  `(min-width: 600px) 50vw, 100vw` to match the new column width.
- Still a plain grid: no span, no margin, no transform — the
  layout-off-the-transform-channel invariant holds. `align-items: start`
  (inherited from the 600px rule) keeps the ragged bottoms the rest of
  the collage already has; no stretching to a shared row height.

**Verified** (localhost:8010, pane hidden — DOM/geometry): chess group
`grid-template-columns` resolves to two equal columns at 1280
(`561.9px 561.9px`), one column at 375 (`335px`), two at 760
(`333.6px`); English stays `365px ×3`, climbing stays `371/261/464px`.
Four `.collage__fig`, zero `.collage__pair` in the chess group. All four
`<img>` decode (`naturalWidth > 0`), `opacity: 1`, `transform: none`.
`scrollWidth == clientWidth` at 375 / 760 / 1280 — no overflow. Rows sit
at local top 90 and 739 with a ~52px gap off the taller row-1 tile — no
overlap. Not re-checked by eye in the routed view (pane was hidden the
whole session). **Artifact hold still stands** — the six `en-*` frames
are still stand-ins.

## Collage — title and lede rewrite (2026-09-08, later still)

Igor's copy, verbatim: heading → **"The process, photographed: a call, a
chess match, a climbing wall."** (was "The work, photographed: a call, a
chessboard, a climbing wall."), lede → **"It's me at work, in three places
the method gets tested."** (one sentence, replacing the whole "No stock, no
staging: the brand rules both out. What's here is Igor Shatsev at work …
an English lesson, a rated game, a graded climb." paragraph).

- "chessmatch" in the brief rendered as **"a chess match"** (two words).
- RU kept in step: «Процесс в кадре: созвон, шахматная партия, скалодром.»
  / «Это я за работой — в трёх местах, где проверяется метод.»
- The `<strong class="mark">` triple in both lede languages is gone — the
  new lede has no emphasised span. `.mark` is unused here now; still used
  in the main-page lede.
- **This drops the only visible "Igor Shatsev" in the routed collage view**
  (the `<img alt>` text and the masthead/footer on the main page still
  carry it). Igor asked for the first-person wording directly, so the
  "Igor Shatsev everywhere" note in `CLAUDE.md` is knowingly relaxed for
  this one line — flagged with him at the time.
- No brand claim lost that isn't restated elsewhere: "no stock, no
  staging" is still in `PLACEHOLDERS.md` and the collage intro comment;
  the on-page promise now lives only in the real photos themselves.

**Verified** (localhost:8010): heading and lede resolve to the new strings
in both `data-lang` states; language switch re-applies the heading
(`applyLang` copies `data-ru`/`data-en` into `textContent`); EN lede hidden
/ RU shown by the `[data-l]` CSS; `scrollWidth == clientWidth` at 375 and
1280 in both languages; zero `.view__lede .mark`. Screenshotted in the
routed view at desktop, EN. Artifact hold still stands (`en-*` stand-ins).

## Verified

- No horizontal overflow at 1440px or 375px (`scrollWidth` equals `innerWidth`
  in both; the only element outside the viewport is the parked skip link).
- Every hex in the build is one of the ten pair values. No gradients, shadows,
  or rounded cards (the one `border-radius` is the cursor circle).
- Contrast in both pairs: all body text >= 5.45:1, all accent ink >= 3.07:1.
- Fonts resolve to Lora / Inter / JetBrains Mono, Cyrillic included.
- The dot disables itself on coarse pointers — confirmed at 375px: `has-cursor`
  never goes on, so the native pointer is never hidden. The magnetic pull
  (`initMagnetic`, back at C16 on controls only) is behind the same
  `finePointer` gate, so it is off there too.
- Hero plays and completes in both languages, both themes, both widths, and
  releases its compositor layer when it lands.
- Counters animate from 0 through the observer with ScrollTrigger absent —
  each on its own duration so the four figures don't read as one gauge.
- Reveals: nothing fires off-screen, and the stagger reads top-to-bottom.
- Skip link moves focus to `#main`, not just the scroll position.
- No console errors.

Not verified by eye: everything below the hero. The preview pane repaints only
on demand, so those sections were checked by measuring the DOM rather than
looking at them. Worth a scroll-through on a real browser.

## The phone masthead was clipping its own nav (2026-09-10)

Branch `fix/masthead-tools-row`. Files: `style.css`, `tests/`, this note.
Found by running the QA suite rather than by eye — though the suite did not
catch the main bug either; it surfaced two smaller ones whose diagnosis led
here.

**The real bug: the collage jumps were off-screen on phones.** P20 took the
icons to 24px, and on a **coarse pointer** each also carries 11px of touch
padding — so the true phone row is ~36px wider than the same width measured
with a mouse, which is how it went unnoticed. Past that budget the row has
nowhere to go: `flex-wrap: nowrap` below the breakpoint by design, and
`.masthead` is overflow-clipped. So it simply ran off the right edge, taking
the collage nav with it. Measured, coarse pointer, English:

| width | last icon vs. right edge | icons clipped |
|---|---|---|
| 320px | +90px | 2 of 3 |
| 360px | +50px | 1 |
| 375px | +35px | 1 |
| 390px | +20px | 1 |
| 414px | −3px | 0 |

Russian is ~32px narrower ("УГОЛЬ" vs "CHARCOAL") and clipped one icon from
375 down. **`documentElement.scrollWidth` stayed clean at every one of these**
— the clip hides it — which is exactly why the existing horizontal-overflow
guard, the 44px touch-target tests and the wrap test all passed while the book
icon sat outside the viewport.

- **The caption yields first** (`display: none` at `max-width: 400px`), for the
  reason the P20 note already gives: the phone row is a utility strip, not
  where "Photos" needs to lead. Frees ~70px (label + its group gap). Each icon
  keeps its own `aria-label`, so the group is still named once the visible word
  goes.
- **At 320px the divider goes too** and the gap tightens to 12px — three 44px
  targets plus English labels genuinely do not fit otherwise. That width now
  clears the edge by ~2px rather than the ~20px the wider phones keep. That is
  the honest floor while the targets stay 44px; it is still the difference
  between a reachable control and one that is not on screen. Noted rather than
  hidden.
- **Touch targets held at 44px** everywhere — verified, not assumed.

**Two smaller fixes in the same row.**

- **The nav cluster slid 3.3px on EN→RU at 375px.** The between-cluster gap's
  18px floor was the last 3px keeping the English row from fitting, so
  `.tools__group--nav` (`flex-shrink: 1`) absorbed the difference and the whole
  cluster moved on the swap. The `::before` reserve on `.langswitch` was doing
  its job — the compression was one level up, on the group. Floor drops to 16
  and climbs back to 18 by ~419px.
- **The masthead broke into two lines at 601–602px**, a two-pixel window with a
  dangling divider hairline and the caption orphaned below. P20's bigger icons
  pushed the true fit threshold to 603 while the breakpoint stayed at ~600, so
  the stacked layout handed off two pixels too early. Breakpoint 600 → 602, in
  both the masthead block and the hero-padding block that reads `--head` from
  it — those two have to move on the same tick.

**New guard.** `test_nav_icons_stay_inside_the_viewport_on_a_phone` measures
each icon against `window.innerWidth` on a **coarse pointer**, 7 widths × both
languages, and asserts the 44px target survives whatever tightening got it to
fit. Measuring against the viewport rather than `scrollWidth` is the point:
the old guards could not see this class of bug at all.

**Verified**: full suite 202 pass / 0 fail (was 166/22). Masthead screenshotted
at 320, 375 (touch, both pairs), 601 and 1280. Desktop row unchanged.

**Live artifact not republished** — the collage placeholder hold still stands
(`assets/collage/PLACEHOLDERS.md`); the English and chess groups are still
stand-ins.

## Collage Stage 1 — a reveal that belongs to photographs (2026-09-11)

Branch `feature/collage-reveal-wipe`. First move of the multi-stage collage
plan agreed this session (`BUILD-NOTES.md`'s Stage 5 "nothing added to the
tiles" ruling is being revisited across that series — this stage doesn't
touch it, later ones do). Files: `style.css`, `tests/test_collage.py`.

All 18 collage tiles ran the page's body-copy reveal (24px rise + fade). The
hero already treats a bespoke entrance as legitimate when the material
differs (its line-mask); this gives photographs the same standing.

- **`.collage__slot` now wipes in** instead of rising: `clip-path: inset(100%
  0 0 0)` → `inset(0)` on `.is-in`, scoped to `html.js .collage .reveal`, at
  the *same* `.9s` / `var(--e)` / `var(--d)` stagger the rest of the page
  uses — no new rhythm entered the system, only the distance channel changed
  from `translateY` to `clip-path`. Direction is upward from the bottom edge,
  echoing the page's existing 24px rise.
- `transform` is pinned to `none` in both reveal states for collage tiles
  only (overriding the generic `.reveal` rule), leaving the transform channel
  free for Stage 4's hover scale later — the wipe never touches it.
- The wipe clips `.collage__slot`'s 1px hairline along with the photo, so the
  frame draws in with the image. No new ink.
- **`overflow: hidden` landed on `.collage__slot` in this stage, not
  Stage 4**, on purpose: reduced motion sets `clip-path: none`, so the wipe's
  clipping can't be what contains a later hover scale. Setting it now keeps
  the two stages independent of each other.
- Reduced-motion neutraliser gained `clip-path: none !important` for
  `.collage .reveal .collage__slot`, alongside the existing opacity/transform
  reset.
- No JS changed — `armCollageReveals()`, the shared `fireReveals()` stagger
  and `armFailsafe()` all still work unmodified; they only ever touch classes
  and `--d`, never `clip-path` directly.

**New tests** (`tests/test_collage.py`): wipe present (`inset(100% 0px 0px)`)
before a tile scrolls into view; settles to `inset(0px)` once `.is-in` lands;
`clip-path: none` under `prefers-reduced-motion: reduce`; still settled after
a close/reopen cycle (extends `test_collage_reopen_lands_on_a_settled_view`'s
forced-settle behaviour — needed a longer wait than that test since the
forced tiles now run a real `.9s` clip-path transition, not just opacity);
and the ratio box's `bounding_box()` is pixel-identical hidden vs. revealed,
so the wipe is confirmed to clip in place rather than ride on a layout shift.

**Verified**: full suite 207 pass / 0 fail (was 202; 5 new). Driven frames in
the browser pane at 1280 and 375, both themes, confirmed the wipe visually
(slowed transition to 8s to catch it mid-flight — top portion of a tile
revealed, bottom still clipped, hairline drawing in with the image). No
console errors, no horizontal overflow at 375.

**Live artifact not republished** — this is a code-only motion change; the
collage placeholder hold (`assets/collage/PLACEHOLDERS.md`) still applies
regardless, and won't lift until the Stage 6 photo pass.

## Collage Stage 2 — the door: shared-element morph into the view (2026-09-11)

Branch `feature/collage-door-morph`. Files: `main.js` (`initCollageView`),
`style.css`, `tests/test_collage.py`.

**The route now takes a View Transition on both directions, not just close.**
S7 move 04 had wrapped only the close path in `document.startViewTransition`,
because `applyOpen()` focuses the heading synchronously and the API defers
its update callback ~1 frame — a deferred focus is a focus that might never
land, a bug this view had already shipped once. Stage 2's fix isn't to keep
avoiding the callback, it's to keep living inside it: the class flip and the
focus move are two adjacent lines inside `applyOpen()` and both still run
synchronously *within* whichever call fires them, VT callback or not. The one
thing that changes is which frame that pair lands on.

- New `canTransition()` gate (no API, `reduce`, or a hidden tab all fall
  through) and a shared `withTransition(mutate)` helper used by every
  VT-eligible route. Its failsafe: a 100ms timer calls `mutate` directly if
  `updateCallbackDone` hasn't settled by then. `mutate` is always one of
  `sync()`'s two halves, and `applyOpen`/`applyClose` both already guard on
  `applied`, so a call that lands twice (the failsafe *and* the real callback,
  both eventually) is a no-op the second time.
- `routeAfterHashChange()` generalised from "close only" to "either direction
  actually flips open<->closed" — covers browser back/forward and any
  hash-driven open, not just the opener.

**The door itself**: `openWithDoorMorph()` gives "See the work" a named
shared-element morph into the view's own "Photographs" label — the one
destination that's always in the viewport at capture time, unlike the
masthead glyph icons (rejected for the same reason Stage 2's plan called
out: their destinations sit off-screen until a *smooth* scroll that hasn't
run yet at capture time, so morphing them would mean giving up that smooth
scroll — not this stage's call to make). `view-transition-name` is set on the
source before the transition starts, moved to the destination inside the
callback, and cleared from both once `t.finished` settles, so neither element
carries a stale name into some later, unrelated transition. The masthead jump
icons are untouched — still a direct `sync(false)`, no VT, same smooth scroll
as before.

**CSS**: added `::view-transition-group(root), ::view-transition-group
(collage-door) { animation-duration: var(--t); animation-timing-function:
var(--e); }`. Before this the close-direction crossfade (already shipped)
was quietly running on the *browser's own default* timing — a second
duration and a second curve that had gone unnoticed because nothing compared
it against the token. Confirmed via `getComputedStyle(document
.documentElement, '::view-transition-group(root)')` mid-transition that both
pseudo-elements now genuinely resolve to `8s` when `--t` is overridden for a
driven-frame check, `.6s` otherwise.

**The bug this stage actually found**: a warm door-open's own click already
puts `#collage` in the URL, and the browser's native scroll-to-fragment for
it turns out not to be pushState-exempt after all — it still runs, just on a
delayed task. Invisible before Stage 2, because every warm open ran
`applyOpen()` in the same tick as the click, before that delayed task ever
got a turn; captured `savedScroll` (1200, say) before anything could move it.
Wrapping the open in a View Transition gives that delayed task a real gap to
land in — `applyOpen()` now sometimes runs a frame or more later, by which
point the page has already jumped to the native fragment target (near the
very bottom, `#collage` being the last element in the DOM) and `savedScroll`
captures *that* instead. Fix: `captureOpenState()` runs synchronously at the
moment a route decides to open — before `withTransition()` ever schedules the
deferred half — and `applyOpen()` consumes the pre-captured value instead of
recomputing it. Cold opens and the masthead jump icons (always synchronous,
never VT-wrapped) are unaffected; they keep capturing inline as before. Found
by `test_scroll_position_restored_on_return`, which failed deterministically
(not a flake) until this landed.

**Tests reworked**: `test_view_transition_does_not_delay_focus` (zero-wait
assertion) became `test_view_transition_focuses_once_the_update_has_run` —
waits for focus via `wait_for_function` instead of asserting it on the same
tick, since a real View Transition now defers that tick. `test_opener_routes
_into_the_view` needed the same wait for the same reason. **New tests**:
open is still synchronous with no API present, in a hidden tab, and — the
sharpest one — when `startViewTransition` is mocked to never invoke its
callback and never settle `updateCallbackDone` at all (not merely slow), the
100ms failsafe still lands the open; the door's `view-transition-name` is
confirmed cleared off both ends after opening. Left
`test_view_transition_falls_back_cleanly_under_reduced_motion` as originally
shipped rather than adding a zero-wait open-focus assertion to it — that
assertion fails identically against the pre-Stage-2 `main.js`, confirmed by
checking out `761e870`'s version and re-running it; a real, pre-existing
timing quirk, out of this stage's scope, not something to paper over inside
an unrelated test.

**Verified**: full suite 211 pass / 0 fail (was 207; 5 new, 1 reworked/
renamed), `test_collage.py` re-run 3x standalone with no flakes. Driven the
actual door morph in the browser pane (slowed `--t` to 8s) — the class flip,
DOM content swap and focus land correctly; confirmed via computed style on
the live pseudo-elements (not just visual inspection) that both `root` and
`collage-door` groups pick up the slowed duration and `--e`. Checked open/
close/Escape round-trip, no console errors, no horizontal overflow, and the
same cycle again at 375px in Charcoal/RU. Reduced-motion open/close covered
by the pytest suite (context-level `prefers-reduced-motion: reduce`, more
reliable here than trying to toggle it live in the browser pane).

**Live artifact not republished** — code-only; the collage placeholder hold
still applies.

## Collage Stage 3 — the lightbox (2026-09-11)

Branch `feature/collage-lightbox`. Files: `main.js` (new `initCollageLightbox`,
called from `applyOpen`; the router's Escape handler in `initCollageView`),
`style.css`, new `tests/test_collage_lightbox.py`.

**Reverses Stage 5's "add nothing to the tiles" ruling on purpose** — the
plan's own point in raising the collage's ceiling: a tile becomes a real
control (click-to-enlarge), so a hover scale or a focus ring (Stage 4) stop
being false affordances and start being earned ones. Everything is built at
runtime, the same way `initSpecimenReveal()` builds its "+ Show the common
mistake" control: with this file absent, the no-JS document keeps 15 plain
`<figure>`s and ships zero dead buttons — `.collage__trigger` and `.lightbox`
never exist without JS.

**Routing stays outside `location.hash` on purpose**, per the plan: making
`#collage/en-01` a nested route would put 21 existing tests and the
render-blocking pre-paint gate (`index.html`) at risk for a deep-linkable-
photo nicety nobody asked for. So the lightbox is a layer on top of the view,
tracked by a plain `lightboxOpen` flag: Escape closes just the lightbox and
returns focus to the tile that opened it; browser Back still closes the
whole `#collage` view underneath it, untouched. The router's own Escape
handler checks `lightboxOpen` and no-ops while it's set, rather than fighting
the lightbox's own handler over event phase/propagation — one layer closes
at a time.

**Focus trap reuses the view's own `inert` idea** instead of a hand-rolled
one: `.view__bar` and `.view__body` go `inert` while the lightbox is open
(the same mechanism `initCollageView` already uses on `#app`/`.masthead`),
so Tab can only reach the lightbox's own controls. A side effect, confirmed
by a new test: neither language switch is reachable while a photo is
enlarged — the masthead's copy is already inert from the view being open,
and the view bar's copy joins it. Switching language has to happen before
opening a photo; `render()` still picks up whichever language was active at
that point.

**Tiles**: `initCollageLightbox` enumerates `view.querySelectorAll('.collage
figure')` — one flat, document-order list that already includes the climbing
group's `.collage__pair__fig` pair (a plain `<figure>`, just a different
class), so prev/next crosses it for free with no special-casing. Each
figure's existing `.collage__slot` is wrapped in a real `<button
class="collage__trigger">` (`style.css`'s reset strips only button chrome —
background/border/padding/font — so the slot's own border/ratio/grayscale
styling is untouched). Enter/Space open it for free (native `<button>`
behaviour); no extra key handling needed for that half.

**Accessible name comes straight off the existing `<figcaption>`** — each
trigger's `aria-labelledby` points at the figure's own caption (given a
stable id on first build). The lightbox's own caption element carries the
same `data-en`/`data-ru` pair copied fresh on every `render()`, which means
theme.js's existing `applyLang()` loop (`[data-en][data-ru]` →
`textContent`) keeps it in sync on every future language switch for free —
deliberately *not* the bespoke `vitnyr:langchange` handler the plan
sketched, since the generic mechanism already does the job and CLAUDE.md's
"don't invent a third i18n mechanism" applies just as much to runtime-built
markup as to markup in `index.html`.

**Icon-only controls** (close / prev / next) get a plain English `aria-label`
— matching the masthead's own icon-nav (`data-collage-jump`, also
English-only), not a new bilingual pattern.

**Visual**: no third colour, no gradient, no shadow, no radius. The overlay
is full-bleed solid `--bg` — the same "own full-screen takeover" language
`#collage` itself already uses — rather than inventing a translucent
backdrop the brand's flat-colour rule has no colour for. `z-index: 70`, above
the view (60) and below the pointer dot (90). Grayscale (`--collage-filter`)
stays on the enlarged photo too — Stage 5's grayscale->colour rejection holds
at every size, plan's explicit call-out. `width/height: auto` + `max-width/
max-height: 100%` on `.lightbox__img` caps display at the source's own native
pixel size rather than upscaling a 900w/1200w file to fill the screen —
`PLACEHOLDERS.md` already flags `climb-04-crimp` as soft at grid size, and a
naive fill-the-viewport lightbox would only make that worse; Stage 6 is the
real fix once high-res sources land. No entrance/exit animation was added
(none was asked for) — `hidden` toggles instantly, which is also why
"opens with no animation under reduced motion" is true by construction
rather than needing its own CSS branch.

**#collage's own scroll gets the same lock `body` already has** —
`html.js.lightbox-open .view { overflow: hidden; }` — because `#collage` is
itself the `overflow: auto` scroll container, not the document; without this
a background scroll gesture over the enlarged photo would scroll the view
behind it.

**New tests** (`tests/test_collage_lightbox.py`, 16 new): no-JS document
ships zero lightbox controls; tile count matches the real figure count;
opens on click and on Enter/Space; the lightbox shows the tile that opened
it (caption + a real "n / total" count, not asserted); content behind goes
`inert`; Escape closes one layer and returns focus to the originating tile
(the view itself stays open); prev/next move and wrap via both the on-screen
arrows and `ArrowLeft`/`ArrowRight`; the paired climbing row's two figures
are in the sequence; grayscale still applies inside the lightbox; opens
immediately under reduced motion; the caption reflects whichever language
was active when it opened; both language switches are confirmed unreachable
(`inert`) while it's open; no console errors across an open/next/Escape
cycle; no horizontal overflow at 375px.

One timing note worth recording: a test that clicks a tile immediately after
opening `#collage` can hit Stage 2's door-morph View Transition's own
top-layer overlay instead of the tile underneath — Playwright reports the
miss as `<html>` intercepting the click, since the transition's pseudo-
element isn't part of the normal DOM tree and gets attributed to the
document root. The transition genuinely holds that overlay for the full
`var(--t)` (.6s) even though focus lands earlier, inside the deferred VT
callback (Stage 2). `_open_collage()` now waits out that window once, so no
individual test has to know about it.

**Verified**: `test_collage_lightbox.py` green standalone. Driven in the
browser pane at 1280 and 375, both themes, both languages — opened a tile,
paged through the sequence with the arrow buttons and the keyboard, closed
with Escape and with the close button, confirmed focus returns to the
correct tile each time and the view itself never closes along with it. No
console errors, no horizontal overflow. Full suite re-run twice clean:
227 items collected (up from 226 pre-stage), all passed.

**A bug the first pass missed**: manual QA at 375px found `.lightbox__prev`
silently unclickable — a tap landed on the photo underneath it instead.
`.lightbox__media` is a grid item (`grid-row: 1`), and in-flow grid/flex
items paint in the same layer as absolutely-positioned descendants with
`z-index: auto`, ordered by DOM position rather than by which element is
"positioned". The buttons' DOM order is close, prev, media, next, so
`.lightbox__prev` — coming before media — painted underneath any photo wide
enough to reach the left edge (routine at phone widths, since the
native-resolution cap barely shrinks these small sources), while
`.lightbox__next` — coming after media — stayed on top by accident of
markup order alone. Playwright's suite never caught it because its default
viewport is wide enough that the images never reach the edge buttons.
Fixed with an explicit `z-index: 1` on all three lightbox buttons, which
takes them out of the DOM-order tie-break for good; confirmed with
`document.elementFromPoint()` hit-testing (cosmetic inspection alone can
miss this class of bug) at 375px, both themes, both languages. New
regression test `test_prev_button_is_not_covered_by_the_photo_at_375`
confirmed failing against the pre-fix CSS before the fix landed, per this
series' testing convention.

**Live artifact not republished** — code-only; the collage placeholder hold
still applies.

## Collage Stage 4 — the affordances, now earned (2026-09-11)

Branch `feature/collage-earned-affordances`. Files: `style.css`,
`tests/test_collage_lightbox.py`. No JS change — Stage 3 already made every
tile a real `<button class="collage__trigger">`, so this stage is CSS-only.

**Reverses Stage 5's "add nothing to the tiles" ruling, on schedule** — Stage
3's entry above already named this as the reason it existed. With the tiles
real controls, a hover cue and a keyboard focus ring stop being affordances
for behaviour that isn't there and start describing behaviour that is.

**Hover scale lives on the `<img>`, never on `.collage__slot` or the grid
item** — `.collage__trigger:hover img, .collage__trigger:focus-visible img {
transform: scale(1.04); }` — so layout keeps the transform channel the
`.reveal` wipe (Stage 1) and any future parallax would need. `.collage__slot`'s
`overflow: hidden` — set in Stage 1 for exactly this, per that stage's own
comment — is what clips the scaled image back to the frame; the 1px hairline
belongs to `.collage__slot`, not the image, so it never moves. `.6s var(--e)`
tracks `D.state` (`main.js`) by hand, the same way `var(--e)` itself is kept
in sync between this file and the GSAP `'brand'` `CustomEase` — there's no
mechanism that enforces it, just the convention of naming the source of truth
in a comment.

**Paired with `:focus-visible`, not hover-only** — matching this page's
existing convention (`.proof__link`, `.contact__cta`, `.channels a` all pair
`:hover` and `:focus-visible` for the same visual cue) — so a keyboard user
gets the same "this one's about to open" signal a mouse user does, not just
the ring.

**The focus ring itself needed no new CSS.** The page-wide `:focus-visible`
rule (`style.css:204`) already applies to any element with no local override,
and nothing scopes one onto `.collage__trigger` — so the ring showed up the
moment Stage 3 turned the tiles into real `<button>`s. This stage's ring work
was confirming that, not building it.

**No `data-magnetic`.** The pointer dot needs no work either — its `HOT`
selector (`main.js`) is already `'a, button, [data-magnetic]'`, so a
`<button>` tile lights it up for free. Stage 5's own note that a 12px
magnetic pull on a ~460px tile would read as unexplained drift still holds;
this stage doesn't reopen that.

**Reduced motion drops the hover scale outright, not just the transition.**
`style.css`'s existing reduced-motion block already does this for the
magnetic pull (`.tool, .view__back { transform: none !important; }`) — same
treatment here: `.collage__trigger:hover img, .collage__trigger:focus-visible
img { transform: none !important; }` inside `@media (prefers-reduced-motion:
reduce)`, rather than relying only on that block's blanket `* {
transition-duration: .01ms !important; }` to make it instant. A hover-
triggered transform is either present or it isn't under reduced motion on
this page; "instant" was never the house style for it.

**No grayscale→colour at any size, confirmed rather than assumed** — a new
test hovers a tile and asserts `--collage-filter`'s computed value is
unchanged. The colour system's ban on a third colour was never about the
lightbox specifically; it governs hover too.

**New tests** (`tests/test_collage_lightbox.py`, 5 new): the tile image
scales on hover; it also scales on keyboard focus (deep-links straight into
`#collage` rather than going through `_open_collage()`'s click on the
opener — Chromium's `:focus-visible` modality is page-wide, so an earlier
real mouse click would make a later programmatic `.focus()` resolve as
not-visible, exactly as it would for an actual user); the hover scale is
dropped, not just sped up, under reduced motion (uses the `.collage-open`
class signal rather than the title-focus wait, for the same pre-existing
reduced-motion timing quirk `test_lightbox_opens_immediately_under_reduced_
motion` already documents above); the tile shows the page-wide green
`:focus-visible` ring; grayscale is unchanged on hover. Confirmed failing
pre-fix: reverted the two new CSS rules and re-ran the hover/keyboard-scale
tests standalone — both failed as expected (`'none' != 'none'`), restored,
re-ran green, per this series' testing convention.

**Verified**: full suite green, 232 items collected (up from 227 pre-stage) —
`tests/.venv/bin/pytest` from the repo root, 232 passed. Driven live in the
browser pane on a hand-started `localhost:8020` (a fresh port, not 8010 —
mid-session the previous port's tab had cached a stale pre-fix `main.js`
across full-page reloads and even a hard reload, which briefly looked like
the lightbox itself had broken; a new port sidesteps the browser's shared
disk cache for an unversioned script URL entirely — worth remembering for
the next stage's manual QA rather than trusting a reload alone). With that
resolved: hovering a tile scales its image to `matrix(1.04, 0, 0, 1.04, 0,
0)`, clipped to the frame, grayscale unchanged; keyboard `.focus()` on a
tile shows the green ring immediately and settles to the same scale once the
`.6s` transition completes; both themes (explicit switch, not just the
system default — this sandbox's own default happened to be Charcoal/RU from
its locale, which was then switched explicitly to confirm the other pair
too), both languages, 375px with no horizontal overflow, no console errors.
The lightbox itself (open / next / close) still worked unchanged, confirming
Stage 3 wasn't disturbed.

**Live artifact not republished** — code-only; the collage placeholder hold
still applies. Plan's Stage 5 (bar wayfinding) stays deferred per its own
recommendation; Stage 6 (real photos) is next and is what lifts the hold.

## Collage Stage 6, partial — two climbing frames get sharper sources (2026-09-12)

Branch `feature/collage-climb-highres-reedit`. Files: `assets/collage/
climb-01-board.jpg`/`@2x`, `climb-06-wide.jpg`/`@2x`, `index.html`,
`assets/collage/PLACEHOLDERS.md`.

**Not the full Stage 6** — the plan's Stage 6 swaps in the real EN shoot and
lifts the artifact hold; that material hasn't landed. This is the one piece
of Stage 6 that was ready independent of it: two higher-resolution re-edits
of already-real climbing photos (`Claude outputs/climb-01-board_edited_
highres.jpg`, `climb-06-wide_v2_edited_highres.jpg`) were sitting untracked
in the repo. **The artifact hold is unaffected** — EN is still stock, so the
live "Vitnyr Signature" link stays stale regardless of this pass.

**climb-06-wide**: a straightforward upgrade. The new source
(5496×3664) is the same shot — mid-move on a steep overhang, from the
floor — just sharper; centre-cropped to exact 3:2 (the source was already
0.1% off target, negligible), `autocontrast(cutoff=0.5)`, no colour,
delivered at the same 1200×800 / 600×400 the slot already used. No caption
or alt change — the new frame still matches "The board, from the floor."

**climb-01-board: the source photo changed, not just its resolution.** The
new file isn't a sharper version of the old seated/between-attempts frame —
it's a different moment entirely, a dynamic reach mid-route on the same
indoor wall. Caught before landing it silently: the old caption ("At the
foot of the wall, between attempts.") and alt text would have flatly
misdescribed the new photo, which the real-material rule doesn't allow to
slide by unnoticed. Confirmed with Igor which way to take it — land the new
photo and write it a caption that matches, rather than keep the old frame or
guess at new copy unprompted. New copy: "Reaching for the next hold." /
«Тянется к следующей зацепке.» (alt: "Igor Shatsev mid-move on an indoor
bouldering wall, reaching for the next hold."). Processed the same way as
climb-06: source (3670×4587, already near-exact 4:5) centre-cropped to exact
4:5, `autocontrast(cutoff=0.5)`, no colour, delivered at the slot's existing
900×1125 / 450×563 — the `--45` ratio class and the slot's box didn't need
to change, only the pixels and the words describing them.

**Sizes land in line with the existing real-photo pattern**, not the plan's
future WebP budget: `climb-01-board@2x` came out to 194 KB, `climb-06-wide
@2x` to 154 KB — both larger than the plan's eventual ≤120 KB/`@2x` target,
but that target is explicitly for the `<picture>`+WebP delivery half of
Stage 6 (still outstanding), not today's plain JPEGs. Every other real
climbing `@2x` already runs 220–236 KB, so these two are actually smaller
than their siblings.

**Raw sources stay untracked, matching every prior real-photo landing** —
only the processed `assets/collage/*.jpg` derivatives are committed; the
6–8.5 MB originals in `Claude outputs/` are left exactly where they were,
neither added to git nor deleted.

**Verified**: `tests/test_collage.py`, `test_content.py`, `test_a11y.py`
green (69 tests; no test hardcoded the old climb-01 caption). Full suite
green after. Driven live in the browser pane on a hand-started fresh port
(the port-caching gotcha from Stage 4's entry above recurred once here too —
same fix, a new port) — both themes, both languages, 375px with no
horizontal overflow, no console errors; both new photos read correctly
against their (one changed, one unchanged) captions.

**Live artifact not republished** — the hold is about the EN group, still
stock; this pass didn't touch it.

## Jury Pass II — the work order, no code (2026-09-12)

Branch `docs/jury-pass-ii`. A second Awwwards-jury-style review of the main
page, six days after the first one (the C/P numbering in "Awwwards-jury
review, Stages 1–6"). Reviewed in a real Chromium driven from
`tests/.venv` — both themes, 1280 and 375, full scroll-through, measured
contrast and console — not by reading source. **No source file changed in
this branch**; the output is `JURY-PASS-II.md` plus this note and a pointer
in `CLAUDE.md`.

Ten findings, J1–J10, staged J0–J6, one stage per chat per the house
workflow. The order and the standing orders live in `JURY-PASS-II.md`; it is
a repo file rather than an artifact **on purpose** — the Spark Order lived
only as an artifact and drifted several stages behind `main` because chats
forgot to republish it.

**Baseline recorded with the order**: `main` at `9ebfab8`, full suite **232
passed / 0 failed** (~5 min). The three `test_collage_nav_icons.py` failures
that older entries above describe as pre-existing are **fixed** — there are
no known-failing tests, and a stage that doesn't open 232-green should stop
and find out why. Body contrast measured 5.45:1 cream / 7.71:1 charcoal.

**Four of the ten collide with decisions already made, and that is the most
important thing in the order**, because a jury reading and a settled decision
look identical from inside the code:

- **J6 (§02 hides the mistake behind a reveal)** is Igor's own request of
  2026-09-07, verbatim in the entry above. Default is that it stands. What
  the review did surface as new: the explanation column beside each specimen
  already quotes the error, so the reveal hides something the page has
  already said. That spoiler is fixable as copy with no reversal, and is the
  recommended option at J0.
- **J7 (the mark rests two-thirds dimmed)** is C6, a first-pass fix that
  replaced an *accidental* neutral rest state with a chosen one. Not offered
  as a reversal; offered as a dim-floor token change that keeps C6's argument.
- **J8 (the three §01 mechanism rows start at three different left edges)**
  is **withdrawn** — that is P14's deliberate outcome, test-asserted, and
  "fixing" it re-introduces the pool-of-empty-track defect P14 removed. Left
  on the sheet as a pointer so a later chat doesn't rediscover it.
- **J3 (facts-row label case)** is S2 move 18's tally/scale/grade
  distinction. Sound reasoning, poor legibility; put to Igor rather than
  overruled.

Genuinely new and uncontested: **J1** (91 straight apostrophes in the EN copy
against properly-set « » and em dashes in the RU — the English typography is
measurably the weaker of the two), **J2** (`text-transform: uppercase` on
`.domain__meta` renders `7c redpoint · 7C Kilter` as `7C REDPOINT · 7C
KILTER`, merging the two grades `CLAUDE.md` says must stay distinct — and
`test_content.py:39–44` lowercases the DOM before asserting, so the guard
passes while the reader sees the wrong thing), **J4** (S5 built §05's
selected state and no resting state, so the feature is undiscoverable),
**J5** (the one conversion link doesn't name the free call and shares its
face, size and travelling arrow with the three channel rows under it), and
**J9** (phone: 42px hero against 110px desktop, and a 127.6px sticky masthead
eating 16% of a 780px viewport, with P10's collage-icon caption absent at
phone widths).

**J10 (the photographs are the least-surfaced asset on the page) is parked,
not rejected** — 15 of 18 collage frames are still stand-ins, and surfacing
them harder while they are stock makes the placeholder problem worse. It
starts with the real shoot, alongside the deferred `<picture>`/WebP work.

**Not verified by eye**: nothing — this pass was looking, not building.
**Suite not re-run after this branch**: it touches only Markdown.
**Live artifact not republished** — collage-placeholder hold, unchanged.

## Section 05 rewritten for the full trifecta, and the CTA finally names the offer (2026-09-12)

Branch `feature/who-rows-and-cta-copy`. Not a Jury Pass II stage — direct
content from Igor, supplying two things the work order had been waiting on.

**§05's four rows.** All four "which of these is you?" rows were English-
specific pain points (comprehension vs. speech, written vs. spoken,
register/junior perception). Igor rewrote all four to span the site's full
trifecta instead — plateau, performance-under-stress, one skill carrying
the rest, backing off when it's hard — each now naming English, chess and
climbing examples side by side ("the crux, the speech, the move"). EN is
his own final copy; RU is a model's first-pass translation of it, flagged
in an HTML comment per Standing Order 9's convention (same pattern Jury
Pass II has used throughout). `data-prefill-en/ru` on each row rewritten to
match, restating the new heading in the first person for the section 06
Telegram composition (Spark Order S5 / move 19) — still a first pass,
flagged the same way.

The old fourth row carried `.it-row`, the promotable IT-professional pain
point CLAUDE.md's SWAPPABLE BLOCK note describes as part of a possible
Framing A pivot. None of the four new rows are IT-specific, so `.it-row` is
dropped rather than left on unrelated content. **Flagging this for Igor
explicitly**: if a future Framing A pivot still wants a dedicated IT row,
that needs a fresh decision — this change doesn't relocate the old marker,
it removes it.

**§06's CTA.** "Message me." never named the actual offer — the exact
finding Jury Pass II's J5 raised (hierarchy fixed in Stage J3, wording
always pending Igor's own words). It's now "Message me for a free
screening and trial lesson.", his wording. The Telegram deep-link's
pre-filled base text (`data-href-en/ru`) is updated to match — "Hi! I'd
like to book the free screening and trial lesson." — so what the reader
arrives saying mirrors what the button promised, rather than the button
promising one thing and the message saying another. RU is a first-pass
translation (`скрининг` is a loanword; flagged for Igor to confirm it
reads naturally).

**Not changed, and worth Igor's eye**: `.sec__lede` directly under the CTA
still reads "We start with a call: it's free, and you owe me nothing after
it" / Russian "Начнём с созвона…" — "a call" no longer matches "a screening
and trial lesson." Left alone because only the CTA was in scope here, but
it now visibly disagrees with the button above it. Worth a follow-up pass
once Igor confirms whether the lede should say "screening and trial
lesson" too, or whether "call" was intentionally kept general.

**Tests.** Three existing literals updated to the new offer text, disclosed
rather than silently widened: `test_contact_cta_prefill_text_is_localized`
and `test_selecting_a_row_rewrites_the_cta_prefill`
(`tests/test_layout.py`), `test_row_selection_and_language_compose`
(`tests/test_i18n.py`). Each guards a mechanism (localization, composition)
that is unchanged; only the token literal each asserts moved. Regression-
proven the same way Jury Pass II's stages have: reverted to the old copy,
confirmed all three fail, restored, confirmed they pass.

**Verified**: both themes, both languages, 1280 and 375, no-JS (rows and
CTA both degrade to plain content, no JS needed for the copy itself), a
row pick through to the composed Telegram message (confirmed by decoding
the actual `href`, not just reading the DOM). No layout or mechanism
changes — copy only, same elements, same classes minus `.it-row`.

**Suite: 258 passed, 0 failed** (unchanged from the J5 baseline — no new
tests added, three existing literals updated as noted above).

**Live artifact not republished** — collage-placeholder hold from Jury Pass
II's standing orders still applies; this change is unrelated to the
photographs but the hold covers the artifact generally, not just photo-
related edits.

## Jury Pass II — Stage J5, the spoiler and the dim floor (2026-09-12)

Two independent, unrelated fixes bundled per the work order because both are
small copy/token edits with no shared code path.

**J6(b) — the specimen explanations spoiled their own reveal.** Each of
§02's three specimens hides its "wrong" sentence behind a "Show the common
mistake" button (Igor's own explicit request, 2026-09-07 — the reveal
itself is not up for debate, see J6's write-up in this file). But the
`.spec__why` paragraph beside it sits outside that reveal, always visible,
and named the exact word or reconstructed the wrong sentence outright:
specimen one said "the **myself** comes along for the ride… **feel
myself** now means something else entirely" right next to a button whose
whole point was to hide that. All three rewritten to describe the shape of
the error instead: what's structurally different between Russian and
English, and why the mistake survives, without quoting or naming the
specific word. EN ships final; RU is a model's first pass, flagged in an
HTML comment per Standing Order 9, the same way §05's `h2` (C4) and this
stage's own predecessor (J2's `.sec__lede`) flag theirs. The reveal
mechanism itself is untouched — same button, same `[hidden]` wrong line,
same four accessibility tests (`test_a11y.py`) unmodified, since only the
prose beside it changed.

**J7 — the origin mark's two unlit strokes read as washed out.** §04's mark
rests with English lit and chess/climbing at `--amber-dim`/`--green-dim`,
a deliberate choice (C6, first jury pass): the rest state used to be
neutral and was changed on purpose, because "English is the offer; chess
and climbing are proof it transfers, not equal-weight alternatives." The
new jury's read: at a ~32%-toward-`--bg` blend, the two dim strokes sat
faint enough that the same mark rendering at full ink in the header 400px
above looked like two different logos, or a loading state. Igor's answer
at J0 was the middle option — keep English lit, raise the floor — so the
two dim tokens move to a ~50% blend in both theme pairs: cream
`--amber-dim` `#D9C6A3`→`#D0B484`, `--green-dim` `#B8C2B2`→`#96A893`;
charcoal `--amber-dim` `#4A3B21`→`#624A1F`, `--green-dim`
`#293D28`→`#304936`. Token-only: C5's "solid fill, never opacity" rule is
untouched, and C6's rest-state test still describes the exact same state
(English lit, the other two dim), just re-tuned values. Contrast checked
against each pair's `--bg` rather than assumed: 1.68:1 / 2.12:1 (cream),
2.14:1 / 1.81:1 (charcoal) — comfortably under both 4.5:1 and the full
ink's own contrast (3.07:1 amber, 5.62:1 green), so the dim strokes still
read as accent, not as text pretending to be readable.

**Tests.** `test_content.py`: `test_specimen_why_no_longer_names_the_
hidden_word` (parametrized per specimen — asserts the specific word each
paragraph used to give away, "myself" / "agree" / "please", no longer
appears in the visible `.spec__why`) and `test_specimen_why_paragraphs_
are_not_empty_in_either_language` (the RU draft is still real prose, not a
blank left by the edit). `test_motion.py`: `test_origin_mark_dim_strokes_
use_the_raised_floor`, parametrized over both themes, reading the rest-state
computed `fill` on `.glyph__part--right`/`--stem` directly against the new
hex values. All new tests regression-proven: fail against unmodified
`main`, pass with the fix.

**One existing test's literal updated, not its assertion — disclosed per
Standing Order 4.** `test_glyph_dim_state_is_a_solid_fill_not_partial_
opacity` (C5) hardcoded the old charcoal `--amber-dim` as `rgb(74, 59,
33)`; updated to the new `rgb(98, 74, 31)`. What it actually guards
(`opacity === 1`, a solid fill rather than a blended one) is unchanged —
only the token's own value moved, which is the point of this stage.

**Verified**: both themes, both languages, specimens open and closed, no-JS
(static wrong/right pair, new prose), `prefers-reduced-motion: reduce` (mark
shows its finished state instantly, still English-lit with the raised dim
floor on the other two), 1280 and 375. Screenshots confirm the rewritten
explanations read naturally without giving away the click, and the mark's
two dim strokes are visibly more present next to the lit English arm in
both themes, without approaching it in weight.

**Suite: 258 passed, 0 failed** (252 baseline + 6 new tests; the one
existing test whose literal changed is disclosed above, not counted as
new).

**Live artifact not republished** — collage-placeholder hold from Jury Pass
II's standing orders still applies.

## Jury Pass II — Stage J4, the phone (2026-09-12)

**J9 — measured at 375×780**: the hero headline clamped to a 42px floor
(110px at 1280 — "a modest blog header" next to desktop's "statement"); the
sticky phone masthead held a permanent 127.6px (16% of a 780px viewport) for
theme/language/collage-jump controls, "none of which is why anyone came";
and the Photos/Фото caption the 2026-09-10 fix dropped below 400px left the
three collage-jump icons with no visible label at all on the phone widths
most readers actually carry (aria-label and title never reach a touch
reader). Three parts, in the order of confidence the work order gave them.

**1. The caption is back.** Measured first, precisely, rather than guessed:
at every width from 320 to 390, EN, restoring the caption to the existing
single dense nowrap row overflows by 20–65px — there is no slack left to
reclaim without shrinking a 44px touch target, which stays off the table.
So `.tools__group--util` (Cream/RU) and `.tools__group--nav` (Photos +
icons) each get a full-width row of their own below 400px — plenty of room
for the caption at any width this breakpoint covers — but only **before the
reader has scrolled** (`html:not(.is-scrolled)`). This is a first-glance
"here's what these icons are" hint, not something worth a permanent second
row during actual reading; past ~4px of scroll it collapses straight back
to the exact single dense row the 2026-09-10 fix shipped — same nowrap,
same overflow-clip, caption included — so that fix survives untouched in
the state it actually has to hold in. No JS means no `is-scrolled`
tracking, so a no-JS reader keeps the roomier, always-labelled layout:
degrading toward showing more, not less.

**2. The sticky masthead is shorter once scrolled.** Restoring the caption
made the *unscrolled* header taller, which is the right trade at the top of
the page (it overlays the transparent hero, nothing below it is competing
for space yet) and the wrong one to carry into reading. So the reduction
lands specifically in the scrolled/sticky state: `html.is-scrolled
.masthead` tightens `padding-block` and `row-gap` below anything this
breakpoint has ever used. The saving comes only from the masthead's own
frame — `.tool`/`.tool--icon`'s own padding, which is what holds the 44px
touch-target floor, is untouched. Measured at 375, touch: **139.6px →
119.6px scrolled**, a real ~14% cut versus the pre-J4 baseline, not a wash
against the taller unscrolled state.

**3. Hero type floor raised 42px → 52px.** Only the floor: the clamp's
8.6vw middle and 124px cap are unchanged, so nothing above ~605px width
(where 8.6vw first clears 52px on its own) moves at all. Checked the
longest line in both languages at 320–390 for actual overflow (not just
`documentElement.scrollWidth`, which a `.line{overflow:hidden}` mask can
hide): none clips or newly wraps — the one line that already wrapped inside
its own mask (`English, chess, climbing.` / the RU equivalent, in `em` at
`.78em`) wraps the same number of sub-lines it did at 42px, confirmed
against unmodified `main`.

**A `--head` miscalibration caught by an existing test, not by eye.** The
602px breakpoint's own `+54px` constant (clearing one extra masthead row)
turned out to already be calibrated to the COARSE-pointer row height, with
fine-pointer silently riding a few px short of its own real height — small
enough (~11px) that nothing had ever caught it. Doubling that same constant
for the second row this stage adds doubled the shortfall too, and pushed
fine-pointer's hero line down to y=279.9 at 390×844 — failing the existing
`test_mobile_hero_copy_starts_well_above_a_third_of_the_viewport` (`top <
260`). Fixed by measuring each pointer type's real masthead height
separately and keying `--head`'s constant to it via `@media (pointer:
coarse)`, the same way `.tool`'s own touch padding already is, rather than
one flat number doing double duty for both.

**Tests.** `test_collage_nav_icons.py`: `test_collage_icon_caption_is_
back_before_scrolling_on_phone` (320/375/400 × EN/RU — caption visible,
non-empty, no icon clipped), `test_collage_icon_caption_hides_again_once_
scrolled_on_phone` (same widths, scrolled — caption hidden, no overflow),
`test_collage_icon_caption_never_hides_without_js`, `test_phone_masthead_
is_shorter_once_scrolled` (scrolled height < unscrolled, and < 130px).
`test_layout.py`: `test_hero_title_floor_is_raised_on_phone` (computed
52px at 375) and `test_hero_title_clamp_curve_is_unchanged_above_its_floor`
(900px width still matches the untouched 8.6vw formula). All new tests
regression-proven: fail against unmodified `main`, pass with the fix.

**One existing test edited, not widened — disclosed per Standing Order 4.**
`test_tools_row_wraps_below_600px_single_row_above` asserted Cream/RU and
the icons always share one line below 600px; below 400px that's no longer
true at rest, by design (point 1 above). Scrolled first for its two
affected cases (375, 320) before measuring, so it now asserts the original
invariant in the state it actually has to hold in — sticky and compact,
which is what the 2026-09-10 fix it guards was written for — rather than
asserting something this stage deliberately changes.

**Verified**: both themes, both languages, 320/375/390 touch and non-touch,
1280, `prefers-reduced-motion: reduce`, no JS. Screenshots confirm the
3-row unscrolled phone masthead (lockup / Cream+RU / Photos+icons) in both
themes and languages, the collapse to the single dense row within ~50px of
scroll, and the larger hero type at 320/375/390 wrapping the same as before
with zero horizontal overflow. Desktop (≥602px) masthead and hero
untouched — confirmed by screenshot and by `test_hero_title_clamp_curve_
is_unchanged_above_its_floor`.

**Suite: 252 passed, 0 failed** (239 baseline + 13 new tests; the one
existing test edited is disclosed above, not counted as new).

**Live artifact not republished** — collage-placeholder hold from Jury Pass
II's standing orders still applies.

## Jury Pass II — Stage J3, one loudest thing (hierarchy half) (2026-09-12)

**J5 — the CTA didn't name the offer and looked like the three rows below
it.** Two separable changes; only the hierarchy half is unblocked (the copy
half — putting the actual offer in the big type — waits on Igor's exact
EN/RU wording, per Stage J0). This stage does the hierarchy half only.

`.contact__cta`, `.channels a` and `.proof__link` all shared the same
travelling-arrow device. Stacked directly under the page's one conversion
goal, the three social channels speaking the identical device read as peers
of it rather than a lesser tier below it. Fix, using only the tools the
stage allows (space, rule weight, type scale — no new colour, no button
chrome, no rounded corners):

- Removed the arrow (`.ch__arrow` + its two SVGs) from all three `.channels`
  rows in `index.html`/`style.css`. Only `.contact__cta` and `.proof__link`
  keep the device now.
- Dimmed `.channels .ch__k` (the platform name) from full `--fg` to `--fg2`
  — the same tone its own handle (`.ch__v`) already used, so the row reads
  as one quiet unit instead of a bold label plus a muted value.
- Doubled `.channels`'s top border from 1px to 2px and increased the gap
  above it (`clamp(48px,6vw,80px)` → `clamp(56px,7vw,96px)`), so the rule
  separating the CTA block from the channels list reads as a tier boundary,
  not just another row divider at the same weight as the 1px lines between
  individual channels.

The channel rows keep an affordance — the existing underline-draw-in on
`.ch__k` still fires on hover/focus — they just don't restate the CTA's own
device.

**Tests** (`test_layout.py`): the old C9 test
`test_contact_row_carries_the_proof_style_arrow_at_its_right_edge` encoded
exactly the behavior this stage reverses, so it's removed, not widened — the
reason is in a comment above where it stood. Three new tests added:
`test_channels_no_longer_carry_the_cta_style_arrow` (channels have zero
`.ch__arrow` elements; the CTA and `.proof__link` still have exactly one
each), `test_channels_read_quieter_than_the_cta` (the platform name's
computed color equals its own handle's, and differs from the CTA's),
`test_channels_top_rule_is_heavier_than_its_own_row_dividers` (2px vs 1px).
All three regression-proven: fail against unmodified source (the arrow-count
test failed 3≠0, the color test failed comparing full-`--fg` against
`--fg2`, the rule-weight test failed 1px≠2px), pass with the fix.

**Verified**: both themes, both languages, 375 and 1280, `prefers-reduced-
motion: reduce`, no JS. Screenshots confirm the CTA reads as the one loud
element with its arrow intact in every combination, the three channel rows
render as a visibly quieter list with no arrow, and the separation holds
identically without JS (the whole change is CSS/HTML, nothing JS-gated).

**Not done in this stage**: the copy half of J5 (naming the offer in the big
type) — still waiting on Igor's exact wording, per the J0 decision.

**Suite: 239 passed, 0 failed** (237 baseline + 3 new tests, 1 old test
removed as obsolete — see above; no remaining test was edited to make this
pass).

**Live artifact not republished** — collage-placeholder hold from Jury Pass
II's standing orders still applies.

## Jury Pass II — Stage J2, make the answer visible (2026-09-12)

**J4 — §05's selectable rows had no resting affordance.** Spark Order S5
made each "which of these is you?" row clickable, but the only visible state
was *picked* (a 2px `--ink-target` rule at `left: -14px`). At rest a row
looked exactly like inert body copy — no marker, no hint, nothing telling a
reader the rows do anything.

Reused the existing `.rows > li::before` rule rather than adding a second
device: it now also renders at rest, in `--rule`'s hairline weight — the
same translucent tone the row's own top/bottom borders already use — then
brightens to full `--ink-target` on pick. Same element, same gutter, no
card, no fill, no hover lift. Gated behind `html.js`: the overlay `<button>`
that makes a row clickable is JS-only (`main.js`'s `initWhoRows()`), so the
resting mark has to disappear with it — a no-JS reader must not see a mark
promising an interaction that isn't there. `html.js .rows > li::before`
sets the rest color and opacity; `html.js .rows > li.is-picked::before`
needed the same `html.js` prefix to out-specificity the rest rule, or the
picked color never actually applied (caught by the new test below, not by
eye — the picked-row screenshot looked identical to rest at first).

Added one line under the §05 `h2`, in the section's existing `.sec__lede`
pattern (already used by every other section): "Pick the one that's you. It
writes the first line of your message below." EN ships as final; RU is a
model's first pass, flagged in an HTML comment for Igor per Standing Order
9, the same way `reference/collage-shotlist.md` and the §05 `h2` itself (C4)
flag their draft copy.

**Tests** (`test_layout.py`): `test_who_rows_show_a_quiet_resting_mark_that_brightens_when_picked`
reads `getComputedStyle(row, '::before')` before and after picking and
asserts the background actually changes (this is the test that caught the
specificity bug above); `test_who_rows_resting_mark_is_absent_without_js`
asserts the same pseudo-element's opacity is `0` with JS disabled;
`test_who_section_explains_what_picking_a_row_does` checks the new
`.sec__lede` line renders, non-empty, in both languages. All three
regression-proven: fail against unmodified `main` (two of three — the
no-JS guard test necessarily passes both ways, since it's asserting the
*absence* the old code already had), pass with the fix.

**Verified**: both themes, both languages, 375 and 1280, `prefers-reduced-
motion: reduce`, no JS. Screenshots confirm the quiet rest mark is visible
at every combination, brightens correctly on pick (checked in both themes),
disappears entirely without JS, and shows its final (non-transitioning)
state instantly under reduced motion. No layout shift — the mark is the
same detached `::before` S5 already built off the transform channel; only
its resting opacity/color changed, not its position.

**Suite: 237 passed, 0 failed** (234 baseline + 3 new tests; no existing
test was edited to make this pass).

**Live artifact not republished** — collage-placeholder hold from Jury Pass
II's standing orders still applies.

## Jury Pass II — Stage J1, the typographic pass (2026-09-12)

**J1 — straight quotes.** Swept all visible English copy in `index.html` for
typewriter punctuation: `'` → `’` (35 of the 91 straight apostrophes the
work order counted — the other 56 sit in HTML comments, the JSON-LD block,
the `location.hash` JS literal, and `data-prefill-*` attributes, all
correctly out of scope) and the two straight-quoted phrases —
`"my English is bad"` in §02's breath block and `"I blundered"` in the chess
domain card — to `“…”`. Left untouched, per the work order: `href`s
and `data-href-*` deep links, `data-prefill-*` values (they feed those same
percent-encoded URLs via `main.js`'s `initWhoRows()` clause-copy), the
`location.hash` JS literal, HTML comments, the JSON-LD block, and the mono
specimen "wrong"/"right" lines (changing their punctuation wasn't needed —
none carried a straight mark). Russian copy already used « » and em dashes
and was checked, not touched. `main.js`'s two JS-authored visible strings
(`'Show the common mistake'` and its RU twin, the permalink status text)
carried no apostrophes to begin with.

First pass over the double-quote lines curly-converted every `"` on the
line, including the `class="..."` / `data-l="..."` attribute delimiters
sitting on the same line — caught by reading the diff, not by the suite
(none of the 232 baseline tests parse quote characters inside attribute
syntax). Fixed by hand on both affected lines before committing.

Added `test_no_straight_apostrophes_in_visible_english_copy` to
`test_content.py`: asserts `document.body.innerText` (rendered, so it
already excludes hidden Russian and any JS/attribute-only string) contains
no `'`, checked on both the main page and the `#collage` view. Regression-
proven: fails against unmodified `main` (surfaces the straight marks),
passes with the fix.

**J2 — the 7c / 7C distinction.** `.domain__meta`'s `text-transform:
uppercase` was inherited by its `.domain__stat` child, flattening `7c
redpoint · 7C Kilter` to `7C REDPOINT · 7C KILTER` on screen. Fixed with one
declaration — `.domain__stat { text-transform: none; }` — so the
ENGLISH / CHESS / CLIMBING label keeps its caps (nothing overrides it) while
the stat renders in its authored case. No markup change, no third colour, no
transform-channel involvement.

Replaced the `test_content.py:39–44` workaround (it lowercased
`document.body.textContent` — source, not rendered — before asserting, so
the uppercase bug could never fail it) with an assertion on
`.domain__stat.inner_text()` for the climbing row, checked verbatim against
`"7c redpoint · 7C Kilter"`. Added a second test,
`test_domain_labels_stay_uppercase_while_stats_keep_their_case`, so the caps
half of the same rule has its own guard rather than riding along
unverified. Both regression-proven the same way as J1's test.

**Verified**: both themes, both languages, 375 and 1280, `prefers-reduced-
motion: reduce` — zero console errors, zero horizontal overflow at any
combination (measured, not eyeballed). Screenshots taken of the hero, the
§03 domains block in both themes and both widths, and the §02 breath block,
confirming the curly quotes and the corrected grade casing render as
intended. RU copy checked for regressions: guillemets and em dashes intact,
no stray curly artifacts introduced.

**Suite: 234 passed, 0 failed** (232 baseline + 2 new tests; no existing
test was edited to make this pass).

**Not done in this stage**: J3 (facts-row label case) — it's an "ask first"
item gated on J0, which hasn't run yet, so it wasn't folded in per the work
order's own instruction.

**Live artifact not republished** — collage-placeholder hold from Jury Pass
II's standing orders still applies; this stage didn't touch a photo either
way.

## Jury Pass II — Stage J0, decisions (2026-09-12)

No code. Put the four questions Stage J0 specified to Igor and recorded the
answers in `JURY-PASS-II.md` (each finding's own write-up plus the stage map
and findings table):

- **J6 (§02 specimens hiding the mistake at rest):** keep the hover reveal —
  it's Igor's own 7 Sep request and stays. But fix the spoiler: the
  `.spec__why` paragraphs beside each specimen already give the error away
  in words, so they get rewritten to describe the *shape* of the mistake
  without quoting the wrong sentence. Copy-only, the four hover-reveal tests
  in `test_a11y.py` are untouched. Lands in the new Stage J5.
- **J5 (CTA copy):** the big §06 line will name the offer instead of reading
  "Message me." — direction confirmed, **exact English and Russian wording
  still outstanding from Igor**. The hierarchy half (separating the CTA
  visually from the three channel rows below it) doesn't wait on the copy
  and proceeds in Stage J3 either way.
- **J7 (the origin mark resting two-thirds dimmed):** raise the
  `--amber-dim`/`--green-dim` floor so the two unlit strokes read as quiet
  rather than washed out. C6 (the mark's English-lit rest state) stands —
  no return to the neutral rest state that C6 fixed. Token change only,
  lands in Stage J5.
- **J3 (facts-row label case, tally vs. grade):** keep the current mixed
  lowercase/uppercase styling. The distinction was deliberate (Spark Order
  S2 move 18) and Igor confirmed it should stay. No code change; closed.

Stage J5 ("the spoiler and the dim floor," items J6(b) + J7) replaces the
former placeholder "contingent" stage now that both are confirmed. Stage J3
("one loudest thing") is unblocked to start on its hierarchy half; its copy
half is blocked on Igor's wording.

**Not verified by eye**: nothing — no source file changed.
**Suite not re-run**: unchanged from Stage J1's 234 passed, 0 failed.
**Live artifact not republished** — collage-placeholder hold, unchanged.

## Three trifecta work orders, no code (2026-09-13)

Igor's brief: chess and climbing don't get enough attention on the main page;
overview the sections and propose how to showcase all three disciplines as
separate offerings, in detail. Brainstorm only — nothing implemented.

### What the review measured

At 1280px (page 8,649px tall): §03's chess card is **227px / 42 words**, the
climbing card **227px / 45 words**, against roughly 4,000px of dedicated
English argument across the hero, §01 and §02. Above the fold, chess and
climbing are two words of a 45-word hero. Two further gaps that are not about
space at all:

- §06 still reads *"Tell me what you need **English** for"*, so the one
  conversion step accepts one discipline, even after §05 was broadened to the
  full trifecta on 2026-09-12.
- The JSON-LD (`"jobTitle": "English coach"`), the meta description, the
  `og:` copy and `<title>` all assert a single service.

Also measured: §02 is the page's most rigorous device — name the error, show
the wrong line, show the fix — and it exists once, for one discipline.

### The orders

Seven ideas came out of the review; Igor picked three to write up as
executable orders. Each is a repo file, for the reason `JURY-PASS-II.md`
states about itself: the Spark Order lived only as an artifact and drifted
several stages behind `main`.

- **`TRIFECTA-A-SPECIMENS.md`** — the §02 format, three times. Stages A0
  (material + four decisions), A1 (generalise the machinery — runnable today,
  needs no decisions), A2 (the group frame), A3/A4 (chess, climbing), A5 (the
  section frame).
- **`TRIFECTA-B-DOSSIERS.md`** — three full discipline sections on one
  five-slot template, retiring the domain cards. Stages B0–B5.
- **`TRIFECTA-C-MARK-NAV.md`** — §04's mark becomes navigation, plus a
  scroll indicator. Stages C0–C2.

Not written up, recorded here so they aren't lost: the three-feedback-loops
comparison block; a contents index once the page passes ~12,000px;
per-discipline photographs (that last one is **J10**, parked behind the
shoot).

### What the orders flag rather than decide

- **B collides with a settled decision.** `CLAUDE.md` records chess and
  climbing as proof-of-method, *not services on offer*, and the trifecta
  persuades because they are disinterested evidence. Igor's brief converts
  proof into product. B0.1 puts that to him as a weighted-vs-equal choice and
  recommends weighted; it is not assumed.
- **There is no material for chess or climbing coaching.** 8 years and 100+
  clients are English figures; 2100 and 7c/7C are Igor's own results, not
  coaching results. Under Standing Order 8 every stage that needs a session
  format, a student, or a named error is blocked on him, and the orders say
  so per stage rather than leaving a chat to improvise.
- **Idea 4's scroll-lighting half was wrong as pitched** and is corrected in
  the order: §04 sits at depth ~6,100px, below everything it would indicate,
  so the indicator has to live in the masthead — and it must *not* be the
  logo's own three strokes, because dimming those is J7's "faded logo"
  reading applied to the header. C2 proposes segmenting the existing
  `.progress` hairline instead.

### Machinery the orders pin down so a later chat doesn't rediscover it

- `initSpecimenReveal()` (`main.js:1262`) and the pointer dot's specimen ink
  (`main.js:759`) both hard-code `#specimen`; any specimen living elsewhere
  is silently skipped. Order A Stage A1 re-points both at `.specs`.
- `test_no_invented_count_beside_the_finite_list_claim` forbids **any digit**
  in §02's headings, ledes, specimen labels and why-paragraphs. Chess
  notation lives in `.line-spec`, which the test doesn't read, so the rule
  holds — but a label mentioning a rating or a grade fails it, and the copy
  changes, never the test.
- `specimen-*` ids are a public contract (S9A permalinks) and survive every
  restructure.
- `measureOrigin()` / `.past-origin` keys the progress rule's ink switch to
  `#origin`'s page offset; moving that section moves the switch point.
- `.proof` is the collage door and carries the shared-element View
  Transition, which is close-only because `startViewTransition` defers its
  callback. Relocating it is not the same as re-engineering it.
- `.facts` runs `countUp()` with per-number durations — Igor reversed a
  simplification here once; it does not go back to one shared sweep.
- `.domain__stat`'s exemption from `text-transform: uppercase` (J2) is what
  keeps 7c and 7C distinct on screen; any new stat element needs the same
  exemption and a rendered-text assertion.

### Not done

No source file touched — `index.html`, `style.css`, `main.js` and `theme.js`
are unchanged, so the suite is untouched at its 232 baseline and was not
re-run for this entry. The live artifact was **not republished**: it is on
hold under Jury Pass II Standing Order 2 until real photographs of Igor
replace the 15 remaining stand-ins, and nothing visible changed here anyway.
`CLAUDE.md` gained a pointer to the three orders so the next chat finds them
from `main`.

## Stale --bg literals in two tests, corrected (2026-09-13)

Standing Order 4 requires saying so, with the reason, whenever an existing
test is edited to make a change pass rather than widened or added to — this
is that note, though the edit here follows a source change, not a new one.

`802aaff` ("Explore a warm near-black background for dark theme"), merged to
`main` via `a012b4a` on 2026-09-12, changed `style.css:153`'s charcoal
`--bg` from `#14181A` to `#171310` and kept it (the sibling emerald-accent
experiment in the same branch was reverted; this one wasn't). Two tests
still asserted the old computed color, so they were passing against a
`--bg` value the source no longer had:

- `test_theme.py::test_background_actually_changes_between_pairs` asserted
  `dark_bg == "rgb(20, 24, 26)"` (`#14181A`).
- `test_motion.py::test_glyph_parts_carry_a_bg_coloured_keyline` asserted
  `stroke == "rgb(20, 24, 26)"` for `.glyph__part--stem`'s `--bg` keyline.

Both now assert `rgb(23, 19, 16)` (`#171310`), matching current `--bg`. No
source file touched — `index.html`, `style.css`, `main.js` and `theme.js`
are unchanged. Full suite: **258 passed, 0 failed**
(`tests/.venv/bin/python -m pytest -q`). The live artifact was not
republished: nothing visible changed, and it remains on hold under Jury
Pass II Standing Order 2 pending real photographs of Igor.

## Trifecta Orders A and C retired, B trimmed to Stage B0 (2026-09-15)

Igor decided none of the three 2026-09-13 trifecta build plans (see "The
orders" above) are going to be built. `TRIFECTA-A-SPECIMENS.md` and
`TRIFECTA-C-MARK-NAV.md` are deleted outright — nothing in either had been
approved past the decision stage. `TRIFECTA-B-DOSSIERS.md` is kept but
trimmed to Stage B0 only: the positioning question (**Weighted**, already
answered and recorded in `CLAUDE.md`) and Stage B0.2, the still-open
material-gap question (no repo-recorded fact exists about chess or climbing
*coaching*, as opposed to Igor's own 2100 rating / 7c-7C results). B0.2
outlasts this order — any future feature describing a chess or climbing
session hits the same gap. B0.3 (a 01–07 dossier-numbering scheme) and B0.4
(what happens to the facts row and collage door) are not carried forward:
both only made sense under B's now-dropped plan to retire `#disciplines`
into three full sections.

A fourth idea from the same brainstorm family — the mark on §04 becoming the
page's clickable index, `TRIFECTA-D-NAVIGATOR.md` — was drafted 2026-09-15
on branch `feature/navigator-order` in a separate worktree, noted at the time
as parked and unmerged. It did not stay parked: `feature/mark-commits` (a
different worktree/chat) built the whole plan — Stages D1 through D5 plus a
§03 discipline-scoping follow-up — and this entry's own merge into `main`
is what lands it. See the stage-by-stage entries immediately below for what
shipped.

No source file touched by *this* entry — `index.html`, `style.css`,
`main.js` and `theme.js` are unchanged by the retirement itself, so the
suite was untouched at its 258 baseline and was not re-run for this entry
alone. `CLAUDE.md` was updated to match (its pointer to the three orders now
points at one trimmed file). The live artifact was **not republished** by
this entry: nothing visible changed here, and it remains on hold under Jury
Pass II Standing Order 2 pending real photographs of Igor.

## Trifecta Order D, Stage D1 — the mark moves to the top (2026-09-15)

`feature/mark-to-top`, off `main` at `2d0879e`. Pure relocation per
`TRIFECTA-D-NAVIGATOR.md`'s Stage D1: no new behaviour, no new copy, no
readout — that's D3. **Draft only**, per Igor's standing instruction: not
merged to `main`, not pushed.

1. **`#origin` moved from position 4 to position 1**, directly after the
   hero and before `#method` — the mark becomes the second thing a reader
   meets, so it can act as the page's navigator in a later stage. Its
   preceding comment block (the mark's provenance note) moved with it, not
   left orphaned. Nothing inside the section's own markup changed.
2. **`.num` spans relabelled**: origin `04`→`01`, method `01`→`02`, specimen
   `02`→`03`, disciplines `03`→`04`. `#who` and `#contact` keep `05`/`06`.
   `.breath` did not move — it stays between `#specimen` and `#disciplines`,
   unnumbered, only the numbers either side changed.
3. **Hero's scroll cue re-pointed.** `<a class="scrollcue">` used to jump to
   `#method`, labelled "The method" / «Метод» — now that it would skip past
   the page's new opening section, it points at `#origin` instead, relabelled
   "Name & mark" / «Имя и знак» to match §01's own label.
4. **The ink-switch gauge re-anchored (D0.5).** `measureOrigin()` in
   `main.js` read `#origin`'s page offset so `trackProgress()` could flip
   `.past-origin` once the reader reached it, crossfading the masthead
   hairline from specimen-amber to target-green. `#origin` only ever sat at
   that offset because it happened to be 4-of-6 down the page; moved to
   position 1, the flip would fire on arrival and the signal would be lost
   entirely. Re-anchored to `#disciplines`, which inherits `#origin`'s old
   page depth (timing barely moves) and reads better: the gauge now turns
   from *examining errors* to *showing results* exactly where §03 ends and
   §04 begins. Renamed `measureOrigin()` → `measureInkSwitch()`, hoisted the
   id lookup to a named `INK_SWITCH_EL` constant with a comment explaining
   why `#disciplines` and not `#origin`. The `.past-origin` CSS class name
   itself is unchanged — the order only asked for the anchor and the
   function name, and renaming the class would touch `style.css` and tests
   for no behavioural gain.

**Standing Order 4 — tests edited, and why:**

- `test_progress_rule_switches_ink_at_origin` (`tests/test_motion.py`)
  scrolled to `#origin`'s computed offset to assert `.past-origin` flips
  there. Since the gauge now anchors to `#disciplines` (point 4 above), the
  test scrolls to `#disciplines` instead. The assertions themselves (ink
  tokens, crossfade behaviour) are unchanged — only the scroll target moved,
  matching the source.
- `test_dot_stays_one_size_and_only_recolours_over_hot_targets`
  (`tests/test_a11y.py`) located the scrollcue via `a[href="#method"]`. That
  selector went stale the moment the scrollcue was re-pointed (point 3
  above) and the test timed out waiting for an element that no longer
  exists. Updated to `a[href="#origin"]`; the test's actual assertions (dot
  colour over a hot target) are unchanged.

**New test:** `test_origin_is_the_first_section_and_carries_01`
(`tests/test_content.py`) — the mark's section is the first `.sec` in the
document and carries `01`. Cheap, and it's the thing a later stage could
silently undo.

**The aesthetic risk flagged in the order** — a two-thirds-dimmed mark now
sitting directly under the full-ink masthead lockup, at the same viewport,
which is J7's original "reads as a bug or a loading state" complaint with a
screen less separation — was **not judged in this stage**, per the order:
D1 ships behind D2, because the readout (D2) is what licenses the move. The
mark currently rests dim-and-static at position 1 with no readout beside it
yet. **Judged after D2 landed — see that stage's entry below for the
verdict.**

Full suite: `258 passed, 1 failed` on the first run — the one failure was
the stale `#method` scrollcue selector above, in a test unrelated to this
stage's own new test. Fixed, then confirmed with a full rerun:
**259 passed, 0 failed** (`tests/.venv/bin/python -m pytest tests/ -q`).

Not republished: the live artifact stays on hold under Jury Pass II
Standing Order 2 (collage still on non-Igor stock) — unrelated to this
change, but the rule is absolute regardless. Not merged, not pushed — draft
only, per Igor's 2026-09-15 standing instruction in
`TRIFECTA-D-NAVIGATOR.md`.

## Trifecta Order D, Stage D2 — wire the dial to the readout (2026-09-15)

`feature/mark-commits`, off `feature/mark-to-top` (D1 isn't on `main` yet, so
this branches from where D1 actually lives). Before starting, pulled the
canonical `TRIFECTA-D-NAVIGATOR.md` from `feature/navigator-order` — the copy
this worktree had for D1 was a draft; the real plan had since been rewritten
("the mark becomes the instrument") on that branch. Diffed the two: D1's own
scope was unchanged, so nothing already built needed redoing. **Draft only**,
same as D1: not merged to `main`, not pushed.

Per Igor's brief, split "hover" from "click" into two feedback levels:

1. **Removed the `html.js` overlay** that used to stack the three
   `.origin__panel-item` rows absolutely and cross-fade all but the active
   one (`style.css`). That overlay was hiding the better design underneath —
   three permanently-visible, hairline-ruled rows — and removing it means the
   no-JS floor and the JS state finally agree instead of one being a JS-only
   illusion.
2. **The three panel rows became real `<button>`s**, `data-discipline` and
   all, matching `.origin__hit`'s own pattern — the readout is now as
   clickable as the glyph, with a far larger target for touch. `.origin__hit`
   and `.origin__panel-item` now share one `wire()`/`preview()`/`commit()` set
   in `initOrigin()` (`main.js`) instead of the old single-purpose
   `setActive()`.
3. **Hover and keyboard focus are now PREVIEW, not commit.** They light the
   stroke and the row's name (full `--fg`, not an accent ink — this text
   sits under the 24px floor the colour system reserves for non-text use)
   and revert to whichever discipline is *committed* the moment the pointer
   leaves or focus moves on — never to a neutral state.
4. **Click, Enter, Space, or tap COMMITS.** `aria-pressed` now means
   *committed*, and only a commit writes it (on both the glyph hit and its
   row). A commit also slides the new `.origin__marker` — a 1px
   `--ink-target` rule, its own element with its own transform channel, never
   `.origin__mark`'s — to sit against the committed row. `positionMarker()`
   measures the row's real `offsetTop`/`offsetHeight` rather than assuming a
   fixed height, and re-measures (without animating) on resize and on
   `vitnyr:langchange`, since that height differs across EN/RU and across the
   phone/desktop breakpoint below.
5. **Phone fallback, applied.** The existing centred-column layout (the
   pattern every other `.sec__head` block below 900px uses) put the mark
   above the three-row readout instead of beside it; measured at 375×667 the
   readout ran well off the bottom of the viewport before a reader saw a
   single reading. Below 900px, `.origin__body` is now the same row layout
   the ≥900px rule already used — mark on the left (`clamp(96px, 26vw,
   170px)` instead of the desktop `clamp(180px, 22vw, 280px)`), readout
   beside it — plus tighter row padding (`8px` instead of `10px`
   block-padding). Not a smaller type scale, per the plan's own instruction.
   Measured after: **English fits at 375×667** (block bottom ~612px, ~55px
   to spare). **Russian does not** — it overflows the same benchmark by
   ~41px. Traced this to the page's existing RU/EN length asymmetry (the RU
   hero heading and lede already run longer than English, well outside this
   stage's scope) compounded by climbing's reading being the longest string
   in either language; it is not something the two-column band introduced,
   and shrinking it further starts costing the fit this stage did win for
   English. Flagging for Igor rather than guessing further: worth a
   follow-up if pixel parity across languages at that specific historic
   viewport size matters, but 667px is an old (iPhone SE-era) benchmark and
   most phones in use today have meaningfully more vertical room.
6. Hit targets re-checked at the new mobile mark size: all three regions
   stay comfortably above the 44px minimum (measured ~57–68px on a side at
   375px width).

**Standing Order 4 — tests edited, and why:**

- `test_origin_mark_keyboard_focus_reveals_its_panel`
  (`tests/test_motion.py`) encoded the old model where focus alone counted
  as a selection (`aria-pressed` true, panel opacity/`aria-hidden` flipped).
  Replaced with `test_origin_mark_keyboard_focus_previews_without_committing`
  (focus lights the stroke/row but leaves `aria-pressed` false) plus a new
  `test_origin_mark_enter_commits_and_slides_the_marker` (Enter commits:
  `aria-pressed` moves, `.origin__marker` slides to the row — checked by
  reading its own inline `transform`/`height` against the row's measured
  `offsetTop`/`offsetHeight`).
- `test_origin_mark_hover_switches_between_disciplines`
  (`tests/test_motion.py`) only ever asserted the glyph's `is-active`/`is-dim`
  classes, never `aria-pressed` or panel visibility — so its assertions
  didn't need to change, only what to call what they guard. Renamed to
  `test_origin_mark_hover_previews_between_disciplines` with a docstring
  saying so, rather than left to imply "switches" now means something it
  doesn't.
- `test_origin_mark_still_interactive_under_reduced_motion`
  (`tests/test_a11y.py`) also encoded the old focus-commits model. Updated to
  check focus previews (glyph `is-active`, `aria-pressed` still false) and
  then that Enter commits (`aria-pressed` true on both the hit and its row) —
  confirming reduced motion removes the marker's slide animation and the
  idle hint, not the interaction itself.

Full suite: **259 passed, 1 failed** (`tests/.venv/bin/python -m pytest
tests/ -q`). The one failure —
`test_collage_icon_caption_is_back_before_scrolling_on_phone[chromium-ru-320]`
in `tests/test_collage_nav_icons.py` — is the `#collage` view's header nav
caption overflowing at 320px/RU, nothing to do with `#origin`: confirmed by
diffing this branch against `feature/mark-to-top` (zero overlap with
`test_collage_nav_icons.py` or any collage file) and by reproducing the same
failure in isolation. Pre-existing, out of this stage's scope; not fixed
here. Every origin/a11y/content/layout test, including all origin-tagged
ones, passes on its own
(`tests/.venv/bin/python -m pytest tests/test_motion.py tests/test_a11y.py
tests/test_content.py tests/test_layout.py -q` → all green).

Not republished: the live artifact stays on hold under Jury Pass II Standing
Order 2 (collage still on non-Igor stock) — unrelated to this change, but
the rule is absolute regardless. Not merged, not pushed — draft only, per
Igor's 2026-09-15 standing instruction in `TRIFECTA-D-NAVIGATOR.md`.

**D1's deferred verdict, judged now that D2 licenses it.** Real frames, not
a single screenshot: both themes, 1280 and 375, at scroll position 0 and
scrolled to mid-block (the section in view together with the sticky
masthead — the actual risk scenario, since J7 was specifically about the
mark's small full-ink copy in the header sitting near its own large,
mostly-dim self).

**Verdict: reads as a choice, not as broken.** At scroll 0 the question
doesn't arise — the mark isn't on screen yet. Scrolled to mid-block, in
both Cream and Charcoal at both widths, the two dim strokes sit beside a
three-row readout with one row plainly marked (the `--ink-target` rule
against its leading edge): English named and lit, Chess and Climbing named
and dim. That adjacency is what J7 didn't have — a bare dim/lit glyph with
nothing beside it to explain the split — and it's enough on its own to read
as "one of three, currently English" rather than "failed to load," even at
375px with the small full-ink masthead mark directly above it. The scale
and company difference the order also named (C0.3(b): a wordmark lockup
above vs. a standalone dial-with-readout below) does the rest of the work.
No change made on the strength of this — the mark's dim floor (J7) and the
masthead lockup (C0.3(c)) are both untouched, per the order.

---

## Trifecta Order D, Stage D2.5 — sequence the opening (2026-09-15)

Branch `feature/mark-opening-sequence`'s work, built directly on top of D2 on
`feature/mark-commits` (kept as one running branch through this order rather
than opened separately, matching how D1/D2 were already staged together).

**The problem.** At position 1 (post-D1), the §04 mark sits right under the
hero. Previously the mark's reveal (`.origin__mark.is-in`, the S7 move 03
draw) and its idle hint fired off their own scroll-visibility observer, same
as any other `.reveal` element — which for a section immediately below a
100svh hero means "almost the instant the reader scrolls a little, or
instantly if the hero itself is short enough." That raced the hero's own
line-mask entrance instead of sequencing after it: exactly the "four timed
systems in one viewport" concern the order names.

**The fix — three behaviours in a row, not a race:**

1. `playHero()`'s tween `onComplete` and `showHeroNow()`'s instant-show path
   (the stuck-tween guard and the failsafe's `!heroStarted` backstop) now
   both dispatch a `vitnyr:heroin` event on `document` right after they set
   `hero-done` — a plain completion signal, nothing coupled. Per the order's
   explicit instruction, `initOrigin()` never reaches into `playHero()`
   itself; it only listens.
2. `buildReveals()` no longer queues `.origin__mark` into either of its own
   observers (it stays in the plain `items` array, so a no-`IntersectionObserver`
   browser's fallback still force-shows it) — ownership of *when* to add its
   `.is-in` moves to `initOrigin()`, which is the only place now touching it.
3. `initOrigin()`'s existing visibility observer (unchanged threshold) now
   gates a `drawThenHint()` step behind the hero: if `hero-done` is already
   set when the mark becomes visible, it runs immediately; otherwise it
   waits on the `vitnyr:heroin` event **or** a fixed 1800ms fallback,
   whichever comes first, so a hero that never fires for any reason can't
   strand the mark undrawn. `drawThenHint()` adds `.is-in` (starts the CSS
   draw) and only then arms the existing `DRAW_HOLD`-delayed idle-hint
   timeline — the 1.0s gap between draw and hint is unchanged, just now
   measured from a later, sequenced start rather than from load.

**A real bug this introduced, and its fix.** Gating the mark's `.is-in`
behind the hero opened a window (up to ~1.8s) where a reader could Tab or
click into the `.origin__hit`/`.origin__panel-item` controls before the
sequence had run — and the old code path only ever added `.is-in` from
`drawThenHint()`, which bails out once `engaged` is true. Without a fix, an
early keyboard interaction would light the correct stroke/row internally but
leave the whole `.origin__mark` figure sitting at `opacity:0` (its plain
`.reveal` hidden state) — a focused control with no visible feedback at all,
recoverable only ~4s later by the page-wide `failsafe()` sweep. Fixed by
having `preview()` and `commit()` add `.is-in` themselves, unconditionally,
the moment a real engagement happens — the additive rule applied to the new
gate, not just to no-JS/reduced-motion.

**Standing Order 4 — tests edited, and why.** Two existing tests assumed the
old timing (draw essentially complete within ~1.2–1.8s of scrolling the mark
into view, because nothing gated it) and both failed once the draw was
correctly delayed behind the hero:
- `test_magnetic_pull_reaches_the_origin_mark` (`tests/test_motion.py`)
  measured the reveal's settled `transform: none` after a flat 1200ms wait;
  with the draw now sequenced, that wait could still land before the hero
  had completed. Added a `wait_for_function` on `hero-done` (the same idiom
  the hero tests already use) before the existing 1200ms settle wait.
- `test_origin_mark_holds_still_for_the_hover_states` (`tests/test_motion.py`)
  asserted the clip rects were already at full height after a flat 1800ms
  wait, for the same reason. Same fix: wait for `hero-done` first.

Neither test's actual assertions changed — only what they wait for before
making them, which is the correct fix given the behaviour change is
deliberate and plan-mandated, not a bug in the tests' original logic.

**Judged on real frames, per the order's own gate.** Scrolled straight to
`#origin` immediately on load (the fast-scroll case the order is about,
since the hero itself is off-screen above by then) at both 1280px and
375px: the readout panel is present and correct from the first frame (it
was never gated), the mark itself stays blank for roughly a second, then
draws its three strokes, then visibly walks English → chess → climbing
before settling back on English. No overlap, no dead-feeling gap — the
panel already being there and readable while the mark catches up is what
keeps it from reading as a stall. Verdict: **reads as composed, not slow.**
Not cut.

Full suite: **259 passed, 1 failed** — the same
`test_collage_icon_caption_is_back_before_scrolling_on_phone[chromium-ru-320]`
failure already present and documented as pre-existing/out-of-scope in the
D2 entry above; unaffected by this stage's changes (no overlap with
`test_collage_nav_icons.py` or any collage file).

Not republished (Standing Order 2, collage still on non-Igor stock). Not
merged, not pushed — draft only, per Igor's 2026-09-15 standing instruction.

## Trifecta Order D, Stage D3 — the reading, built once, on English (2026-09-15)

**Branch note:** committed on `feature/mark-commits`, continuing D1/D2/D2.5's
own deviation from "one stage, one branch" (documented in the D2 entry
above), not a new `feature/reading-english` branch.

**What this stage is.** `.origin__panel`'s three rows (English/Chess/Climbing,
wired in D2) are the *selector* — always all three visible, one committed.
D3 gives the readout an actual *body*: a `.reading` block of four
hairline-ruled rows — Measured, Coaching since, Achieved, Common mistakes —
whose **labels are permanent and values switch**, per the plan's explicit
"not three panels that swap" instruction. Built and proved on English only;
"nothing about chess or climbing is written here" (the plan's own words) —
that is Stage D4.

**Where it sits, and why the apparent overlap with `.origin__panel-stat` is
not a duplicate.** `.reading` was added *inside* `.origin__panel`, directly
after the three existing selector buttons — it is the panel's body, not a
replacement for its header. `.origin__panel-item`'s own one-line stat
(`8 / 100+`, `2100`, `7c redpoint · 7C Kilter`) was left untouched rather
than risking D2's already-passing, already-verified selector to avoid a
narrow row-1/Measured-row overlap for English. This is the same kind of
interim duplication D0.7 already tolerates between `.facts` and the readout
(resolved later, at D6) — not a new unresolved question this stage owes an
answer to.

**Structure, exactly per the plan's skeleton:**
```
.reading
  .reading__row (×4, --i:0..3 for the stagger)
    .reading__label            ← never changes, no transition property at all
    .reading__values
      .reading__value[data-discipline="english"]   ← only one exists yet
```
CSS owns the switch, JS only picks the side (`updateReading()` in
`initOrigin()`, `main.js`) — same division of labour D2 already used for the
dial. Base rules put every `.reading__value` in normal flow with a `·`
separator between siblings, so a no-JS reader gets every discipline's value
read out on one line (better than the JS state, not a fallback of it —
D3's own reasoning, though with only English present today there is nothing
yet to compare it against). Only under `html.js` does `.reading__values`
become a stacked grid cell with the inactive value(s) faded
(`opacity`/`visibility`, plus `aria-hidden`/`inert`) and the stagger
(`transition-delay: calc(var(--i) * .06s)`) applied.

**The commit-only rule, extended.** D2 split hover (preview, ink only) from
click (commit, "moves the marker + readout swaps"). `updateReading()` is
called from `commit()` only, never from `paint()` (which both `preview()`
and `commit()` share) — hovering or Tab-focusing chess lights its stroke and
its selector row exactly as before, but `.reading` stays on whatever is
committed. Guarded by `test_reading_only_swaps_on_commit_not_preview`
(`tests/test_motion.py`).

**The interim state between D3 and D4, made deliberate rather than left to
chance.** Since only `.reading__value[data-discipline="english"]` exists per
row, `updateReading(name)` first checks whether *any* row has a value for
the newly-committed discipline before touching anything; if none do (true
for chess and climbing until D4), every row is left exactly as it was. A
reader who commits chess today keeps seeing English's reading sheet — not a
blank one — while the selector above it, the mark, and the marker all still
move correctly to chess. Guarded by
`test_committing_chess_leaves_the_reading_on_english_until_d4`.

**Content — adapted from material the page already owns, not invented (no
placeholders needed; D0.6 governs D4's chess/climbing rows, not this one):**
- **Measured** — `8 years · 100+`, the same two confirmed figures as
  `.origin__panel-stat`'s English row and the `.facts` row, reformatted to
  the plan's own quoted wording.
- **Coaching since** — `8 years`, the same confirmed figure reframed as a
  duration rather than a combined reading (English is the one discipline
  where "years coaching" and "Measured" share a number — chess and
  climbing will not, which is exactly why D0.6 flags those two rows as
  placeholders in D4).
- **Achieved** — `Standups · reviews · interviews · client calls`, adapted
  from the domains section's English paragraph
  ("standups, one-to-ones, performance reviews, written updates, technical
  interviews, client calls"), shortened to the readout's data register
  (D0.7) rather than quoted as prose.
- **Common mistakes** — the three existing §03 specimen names verbatim
  (`Reflexive carried across`, `Adjective where English has a verb`,
  `Register, not grammar`) — real material already on the page, not new
  copy.
- RU values are direct translations/adaptations of the same source material,
  written by this stage rather than left to Igor (Standing Order 9 is about
  *new* copy Igor hasn't seen the English of yet; here the RU is a
  same-session adaptation of already-approved RU text elsewhere on the page,
  same as how `.origin__panel-stat`'s RU was handled in D2).

**The uppercase-exemption regression the plan flagged in advance.**
`.reading__value` was given `text-transform: none` even though nothing in
`.reading__row`'s current structure would otherwise apply uppercase to it
(unlike `.domain__meta`/`.domain__stat`'s ancestor relationship, `.reading__label`
and `.reading__values` are siblings) — cheap insurance now, called out
explicitly in `TRIFECTA-D-NAVIGATOR.md` as "the single easiest regression in
the order" ahead of D4's `7c`/`7C` climbing row. Guarded by
`test_reading_value_keeps_its_case_not_forced_uppercase`, reading rendered
text (`inner_text()`) rather than source, matching J2's existing
`.domain__stat` test.

**Standing Order 4 — no existing test was edited.** All four new/behaviour
guards this stage needed are new tests, added to `tests/test_content.py`,
`tests/test_a11y.py`, and `tests/test_motion.py`. Nothing already in the
suite had to change.

**No new colour, no new curve, no new rhythm, no new label pattern.**
`.reading__label` reuses `.origin__panel-item > span:first-child`'s exact
type treatment; `.reading__value` reuses `.origin__panel-stat`'s; the
stagger reuses `var(--t)`/`var(--e)`; the C12 hairline-bleed list
(`style.css:694`) was left untouched — `.reading` sits inside the
360px-capped `.origin__panel`, never at the section's own edge, same as the
selector rows above it.

**Verified:** both themes, both languages (EN/RU), 375px and 1280px, no
console errors, no horizontal overflow at 375px (`scrollWidth - innerWidth`
measured `0`). Real-frame check in the Browser pane: committing English,
then chess, confirms the selector/marker/mark move correctly while
`.reading` stays on English exactly as designed; RU labels and values render
correctly (`Измерено`, `Стаж`, `Сделано`, `Частые ошибки`); no-JS floor shows
all four rows with every value at full opacity.

Targeted run (`-k "origin or reading"`): **25 passed**. Full suite:
**266 passed, 1 failed** — the pre-existing, unrelated
`test_collage_icon_caption_is_back_before_scrolling_on_phone[chromium-ru-320]`
failure documented in every prior stage's entry; nothing D3 touches.

Not republished (Standing Order 2, collage still on non-Igor stock). Not
merged, not pushed — draft only, per Igor's 2026-09-15 standing instruction.

## Trifecta Order D, Stage D4 — chess and climbing (2026-09-15)

Branch note: continuing on `feature/mark-commits`, same deviation from
strict one-stage-one-branch as D1–D3 in this lineage, so the whole feature
stays reviewable as one line of commits until Igor says otherwise.

**What shipped.** Chess and climbing get their own `.reading__value`
siblings in all four existing rows — no markup restructure, exactly as D3's
own comment anticipated ("chess and climbing add their own .reading__value
siblings in the same row in Stage D4, with no markup change needed here").
Committing chess or climbing now switches `.reading` to that discipline's
values instead of D3's interim "stay on English" behaviour.

**Content, split by D0.6's real-vs-placeholder line:**
- **Measured (real, both):** chess `2100` (no "FIDE", D0.6.1); climbing
  `7c redpoint indoor · 7C Kilter boulder` (both grades kept distinct, case
  preserved). These are the same two confirmed figures already on the page
  (`.origin__panel-stat`, `.domain__stat`, `.facts`), reformatted to the
  readout's own row.
- **Coaching since / Achieved / Common mistakes (placeholder, both
  disciplines — 6 lines total):** D0.6.4 is explicit that "years coaching
  chess/climbing" is invented until Igor says otherwise — 2100 and 7c/7C are
  **Igor's own results**, not coaching outcomes, so there is no repo-recorded
  fact for any of these three rows for a chess or climbing *student*.
  Every one of the six lines carries its own `<!-- PLACEHOLDER (D0.6...) -->`
  comment in `index.html` naming what Igor replaces (D0.6.2), matching
  `CLAUDE.md`'s "search for PLACEHOLDER" convention exactly (D0.6.5 — this
  paragraph is that count: 6). EN is drafted plainly ("Ask Igor" /
  "Student results — coming soon" / "Named errors — coming soon"); RU is a
  same-session machine first pass, flagged in the same comments per Standing
  Order 9 (`Уточняется` / `Результаты учеников — скоро` /
  `Разбор ошибок — скоро`) — none of it is settled RU voice.
- No metadata touched (D0.6.3) — `<title>`, `og:`, and the JSON-LD `Person`
  block are unchanged; `test_person_json_ld_carries_only_confirmed_facts`
  still passes unmodified.

**Standing Order 4 — one existing test edited, with reason.**
`test_committing_chess_leaves_the_reading_on_english_until_d4`
(`tests/test_motion.py`) encoded D3's own interim safety net — its whole
premise (no chess `.reading__value` exists yet) is what this stage removes.
Renamed to `test_committing_chess_switches_the_reading_to_chess` and rewritten
to assert the opposite: committing chess now activates chess's value and
deactivates English's. A symmetric new test,
`test_committing_climbing_switches_the_reading_to_climbing`, covers climbing
the same way, since D4 ships both together by design ("splitting them buys
nothing" — `TRIFECTA-D-NAVIGATOR.md`).

**Two items in D4's own text, deliberately not built this stage — flagged
rather than guessed:**
1. **The checkerboard/carabiner glyphs.** The plan calls for these
   (`TRIFECTA-D-NAVIGATOR.md` Stage D4: "checkerboard and carabiner glyphs,
   `data-discipline="chess"` and `"climbing"`") but doesn't specify where they
   attach or how — the existing glyph set only appears today as masthead
   nav-icon-to-label echoes (`index.html:155–190`, `.label--glyph`), a
   different kind of pairing than anything currently in `.origin__panel`.
   Any of the placements I considered (icons on the three selector buttons,
   a single swapping icon beside `.reading`) is a real visual decision on a
   page whose author has been exacting about these exact icons (P20/P21's
   checkerboard rework) — not one I judged safe to guess silently on a
   draft that's otherwise ready to show. Left out entirely rather than
   shipped wrong; the four-row content above does not depend on it.
2. **The closing offer line.** D4's text: "must feed the existing CTA
   machinery, not a second one" — `initWhoRows()`/`updateCta()`
   (`main.js:1307`), which today only reads `.rows > li`'s
   `data-prefill-en/-ru`. Wiring a second, per-discipline picker into that
   single-selection state raises real interaction questions the plan doesn't
   answer (does picking an origin offer line clear a `.rows` pick and vice
   versa; what happens to a picked-but-now-uncommitted discipline's
   selection): unlike D3's placement call, this touches the live
   `.contact__cta` conversion path, not a self-contained display element.
   Left out this stage; flagged for Igor/a follow-up rather than shipped as
   an untested guess against the one real conversion control on the page.
3. **The §06 lede.** Flagging per D4's own instruction, not fixing it here:
   *"Tell me what you need **English** for and where it breaks now"*
   (`#contact`) is now wrong the moment chess/climbing read as bookable
   offers with readings of their own. D4 itself calls this "a copy edit
   (Order B's B4.2); the RU is Igor's" — out of scope for this stage.

**No new colour, curve, rhythm, or label pattern** beyond what D3 already
established — chess/climbing values reuse `.reading__value` verbatim, same
uppercase exemption, same stagger, same commit-only switch.

**Verified:** both themes, both languages (EN/RU — RU screenshotted with
climbing committed, renders correctly), 1280px and 375px (no horizontal
overflow, `scrollWidth - innerWidth` measured `0`; climbing's longer
Measured value wraps to two lines cleanly at phone width), no console
errors. Real-frame check in the Browser pane: committing chess then
climbing swaps every row correctly, marker and mark track the selection,
English remains the default on load in both languages.

Targeted run (`-k "reading or origin"`): **28 passed** — the four new/edited
tests confirmed to fail against the pre-D4 code first (`git stash push -u`,
run, `git stash apply` + `git stash drop`), per Standing Order 5.
Full suite: **1 failed, 269 passed** —
`test_collage_icon_caption_is_back_before_scrolling_on_phone[chromium-ru-320]`,
the same pre-existing, unrelated failure documented in every prior stage's
entry; nothing D4 touches.

Not republished (Standing Order 2, collage still on non-Igor stock). Not
merged, not pushed — draft only, per Igor's 2026-09-15 standing instruction.

---

## Trifecta Order D, Stage D5 — deep links, keyboard, and the no-JS floor (2026-09-15)

Branch note: continuing on `feature/mark-commits`, same deviation as
D1–D4 in this lineage.

**What shipped.** All the routing logic lives inside `initOrigin()`
(`main.js`), the function already called before the reduced-motion return in
both branches (line 141 under `reduce`, line 1486 otherwise) — no new call
site needed, so "wire it before the reduced-motion return" is satisfied for
free.

- `#english`, `#chess`, `#climbing` — the ids Order B reserved for its
  future dossier sections — now select that discipline on cold load,
  *before* the resting default ever paints English, so there is no visible
  drift from English to the deep-linked discipline. With no dossier
  sections built yet (that's Order B, still open), these hashes act as a
  plain selector rather than a scroll target with an element of its own.
- A cold-load match scrolls to `#origin` (lenis when present, native
  `scrollIntoView` under reduced motion/no-Lenis, matching
  `initSpecimenPermalinks()`'s own fallback) and moves focus into
  `.origin__panel` — `tabindex="-1"` added if absent, `focus({
  preventScroll: true })` so it doesn't fight the scroll already under way.
  Scroll alone is not navigation (the skip-link bug this project already
  hit once, per CLAUDE.md's motion section).
- Every commit (`origin__hit` click/Enter, `origin__panel-item` click) now
  also calls `syncHash()`, which writes the discipline to the address bar
  with `history.replaceState` — never `pushState`, and never a raw
  `location.hash` assignment (that would fire `hashchange` and wake the
  collage router's `routeAfterHashChange()` on every commit, per D5's own
  warning). `replaceState` is a deliberate correction to
  `TRIFECTA-C-MARK-NAV.md`'s C1 recommendation: C1 describes a *jump*
  (`#collage`), where Back undoing the travel is correct; this is a
  *selector*, and pushing an entry per commit would mean a reader who tried
  all three disciplines needed three Backs to leave the page — the classic
  tab-history bug. No second history listener was added; `nameFromHash()`
  is read once, synchronously, at `initOrigin()`'s own start.
- None of this is gated behind `reduce` — commit() already ran unconditionally
  before D5, and `syncHash()`/`nameFromHash()` add no motion of their own, so
  reduced motion still switches the hash and the reading exactly as before.

**Standing Order 4 — no existing test edited.** D5 only adds behaviour
(commit now also writes a hash; a matching cold-load hash now pre-selects a
discipline); nothing it does contradicts an assertion an existing test was
making, so none needed rewriting.

**New tests in `tests/test_motion.py`:**
`test_deep_link_selects_the_discipline_on_cold_load` (parametrized chess/
climbing), `test_deep_link_focuses_the_readout_not_merely_scrolls_to_it`,
`test_committing_a_discipline_writes_the_hash_via_replacestate`,
`test_committing_a_discipline_never_fires_hashchange`,
`test_committing_updates_the_hash_under_reduced_motion_too`,
`test_browser_back_leaves_the_page_rather_than_cycling_disciplines` — the
last confirms `history.length` is unchanged after two commits and that a
single `go_back()` leaves `index.html` entirely (there is only ever the one
navigation entry from `open_site`'s own `page.goto`, since neither commit
pushed one).

Regression-proved per Standing Order 5: `git stash push -u
-m "d5-navigator-wip-2026-09-15"`, checked out only the new test file on top
of the stashed-away main.js — 6 of the 7 new tests failed against the
pre-D5 code (the 7th, the never-fires-hashchange test, trivially passed
since nothing wrote a hash at all yet); `git stash apply` restored the real
change, all 7 passed, then `git stash drop` (worktree caveat observed: no
bare `git stash pop`, this worktree's stash stack is shared).

Targeted run (`-k "origin or reading or collage"`, 127 tests): **126
passed, 1 failed** — the same pre-existing
`test_collage_icon_caption_is_back_before_scrolling_on_phone[chromium-ru-320]`
overflow documented in every prior stage's entry; nothing D5 touches.
Full suite: **1 failed, 276 passed** — the same failure, same test; nothing
else regressed.

**Deliberately not built this stage:** nothing — D5's scope (deep links,
`replaceState`, focus-into-readout, reduced-motion parity) is fully
self-contained and none of it was underspecified the way D4's three
deferred items were.

Not republished (Standing Order 2, collage still on non-Igor stock). Not
merged, not pushed — draft only, per Igor's 2026-09-15 standing instruction.

## Trifecta Order D follow-up — §03 becomes discipline-scoped (2026-09-15)

Branch note: continuing on `feature/mark-commits`, per Igor's own direction
("we are working on trifecta d... continue in this branch") rather than
spinning this up as a separate piece of work, even though its content
overlaps `TRIFECTA-A-SPECIMENS.md`'s still-open proposal.

**Igor's brief:** §03 (Specimens) becomes part of the English discipline
specifically — its three named specimens disappear when chess or climbing is
selected — and chess/climbing get their own specimen sets rather than
sharing English's. This closes a gap D4 had already flagged in the readout's
row 4 ("no named chess specimens exist yet (§03 is English-only)",
`main.js` `.reading__value[data-discipline="chess"]`).

**What shipped.** §03 is now three `.specimens-group` blocks
(`data-discipline-group="english"/"chess"/"climbing"`), each holding its own
`.sec__head` (h2 + lede); English's also keeps the existing `.specs` with its
three named wrong/right specimens untouched. A new `updateSpecimens(name)` in
`initOrigin()` (`main.js`) toggles `.is-active` on whichever group matches
`committed`, called from the same two places `updateReading()` already is:
`commit()` and the boot default block (so a cold-load deep link to
`#chess`/`#climbing` shows that discipline's group immediately, no visible
drift). CSS (`style.css`): `.specimens-group { display: none; }
.specimens-group.is-active { display: block; }` — English's group carries
`.is-active` hardcoded in the markup, not gated behind `html.js`, so the
no-JS/pre-init default is a real, fully-readable English section rather than
nothing (same reasoning as `.reading__value`'s own default: the discipline
selector needs JS to exist at all, so a static fallback has to pick one
discipline rather than show all three groups at once).

**Real material only — chess/climbing content is a "coming soon" placeholder,
not invented specimens.** Per CLAUDE.md's real-material rule, specific
chess/climbing mistakes aren't fabricated here; each new group's h2/lede says
named specimens are coming "in the same wrong → right format as English
above," mirroring the exact wording the readout's row 4 already shipped at
D4. Two `<!-- PLACEHOLDER (2026-09-15, Trifecta D follow-up): ... -->`
comments (one per discipline) name what Igor replaces, findable by
CLAUDE.md's "search for PLACEHOLDER" convention — counted directly by a new
test (see below). RU is a machine first pass, same D0.6/Standing Order 9
discipline as every other placeholder this order shipped.

**Standing Order 4 — no existing test edited.** Only new tests were added;
nothing this change does contradicts an existing assertion (the section still
carries exactly one `.label`/`.num` at 03, `.specs .spec` count is still
3 since chess/climbing's placeholder groups don't add a `.specs` of their
own, and the digit-free-prose test already walks the whole `#specimen`
subtree regardless of which group is visible).

**New tests in `tests/test_content.py`:**
`test_english_specimens_are_the_default_before_any_commit`,
`test_committing_a_discipline_swaps_the_specimens_group` (parametrized
chess/climbing), `test_committing_back_to_english_restores_its_specimens_group`,
`test_chess_and_climbing_specimen_placeholders_are_flagged`.

Regression-proved per Standing Order 5: `git stash push -u
-m "d-follow-up-specimen-groups-wip-2026-09-15"`, checked out only the new
test-file changes on top of the stashed-away implementation — all 5 new
tests failed against pre-change code; `git stash apply` restored the real
change, all 5 passed, then `git stash drop` (worktree caveat observed again:
no bare `git stash pop`; the unrelated stash entry parked by another
session/chat, tagged "parked by nav-photo-cluster chat", was left untouched).

Targeted run (`-k "specimen or origin or reading or content"`, 73 tests):
**73 passed, 0 failed.** Full suite: **1 failed, 281 passed** — the same
pre-existing `test_collage_icon_caption_is_back_before_scrolling_on_phone[chromium-ru-320]`
overflow documented in every prior stage's entry; nothing this change
touches.

**Deliberately not built:** real chess/climbing specimen content (needs
Igor's own named errors, same as the readout's row 4 gap it mirrors); the
existing specimen permalink mechanism (`initSpecimenPermalinks()`) is
unchanged and works identically for whichever group is visible, but a cold
load of a chess/climbing specimen's own permalink (once real ones exist)
won't auto-select that discipline the way `#chess`/`#climbing` do — same
`nameFromHash()` gap that already exists for English's specimen permalinks
today, not a new regression, and out of scope here.

Not republished (Standing Order 2, collage still on non-Igor stock). Not
merged, not pushed — draft only, per Igor's 2026-09-15 standing instruction
*at the time this entry was written* — see the merge entry immediately
below, which lifts that hold for all of Trifecta Order D.

## Trifecta Order D (all stages) merged to main (2026-09-15)

Igor's instruction: `feature/mark-commits` — Stages D1 through D5 plus the
§03 discipline-scoping follow-up above — merges to `main` and pushes, per
CLAUDE.md's own "one chat per feature" workflow (branch, verify, commit,
merge to `main`, push). This lifts every "draft only, not merged, not
pushed" line in the Stage D1–D5 and follow-up entries above; they're left
unedited as a record of each stage's state at the time it was written.

`main` had moved on since this branch was cut (merge-base `2d0879e`): the
"Trifecta Orders A and C retired, B trimmed to Stage B0" entry above landed
on `main` from a separate chat/worktree (`feature/navigator-order`) after
this branch was already deep into building the exact plan that entry
describes as "parked, unmerged, not part of the plan." Flagged to Igor
before merging; his answer was to merge and push anyway — that entry above
is edited in place to reflect the outcome, not deleted, since it's still an
accurate record of the A/C retirement and B trim themselves.

Merge: `git merge origin/main` into `feature/mark-commits` hit exactly one
conflict, in this file (both sides had appended entries at the same point).
Resolved by keeping both — the "Trifecta Orders A and C retired" entry above
(updated in place as described) followed by all of Trifecta D's own entries,
unchanged. `CLAUDE.md`, `TRIFECTA-A-SPECIMENS.md` (deleted),
`TRIFECTA-B-DOSSIERS.md` (trimmed) and `TRIFECTA-C-MARK-NAV.md` (deleted)
merged cleanly with no conflict — Trifecta D never touched any of them.
Pushed with `git push origin feature/mark-commits:main` (this worktree has
`feature/mark-commits` checked out, not `main`, so the merge commit was
built here and pushed directly to the remote `main` ref rather than via a
local `main` checkout).

Not republished: the collage view is still on non-Igor placeholder stock
(Standing Order 2 / Jury Pass II), unaffected by anything in Trifecta D.

## §01 readout QA pass, post-Trifecta-D (2026-09-16)

A design critique done from a screenshot alone flagged the mark/readout as
inconsistent (dual selection states, panel not matching the "selected" row,
mark not reacting). Reading `initOrigin()` and the D2/D3 CSS showed all three
were the documented preview/commit split working exactly as built — the
screenshot had simply caught a hover-preview frame (Climbing lit) over the
committed row (English). No code issue; retracted rather than "fixed."

Branch: `feature/origin-readout-qa`, off `main` at `980c974` (current
`feature/origin-hint-reposition` has an unrelated, still-unmerged commit —
left alone rather than folded in here).

Verifying interaction and content for real (not from another screenshot),
per this file's own standing instruction, surfaced two real bugs Trifecta D's
own verification passes hadn't hit:

1. **`.reading__values { text-align: right }` (style.css:1266).** Fine for
   the single-line rows (Measured, Coaching since), but Achieved and Common
   mistakes wrap to 2-3 lines even in English, more in RU, and right-aligning
   a wrapped block staggers every line's start — hard to scan. Changed to
   `text-align: left`. Single-line values are shrink-to-fit boxes already
   flush against the row's right edge, so they render pixel-identical;
   confirmed via `Range.getClientRects()` that wrapped lines now share one
   left edge instead of one right edge, in both languages.
2. **`.origin__body { align-items: center }` (style.css:1049), below 900px.**
   The comment above it (a deliberate deviation from
   `TRIFECTA-D-NAVIGATOR.md`'s Stage D2 "Phone" section — row layout instead
   of the spec'd stacked column, because column ran the readout off-screen at
   375×667) never accounted for what centering does once the readout — a
   fixed ~97-170px mark next to a column that can run 700-800px tall once
   Achieved/Common mistakes wrap — outgrows the mark by 6-8x: centering drags
   the mark down to the row's vertical midpoint, landing it next to
   "Coaching since" or "Achieved" instead of the discipline picker it
   selects. Confirmed at 375px in both languages (worse in RU, but present in
   English too — not a translation-length problem, a structural one). Fixed
   with `align-items: flex-start` below 900px, keeping `center` in the
   `≥900px` override where the readout is short enough that it doesn't
   matter. Re-verified: mark now sits level with the picker's top row at
   375px in both languages; ≥900px (1280px checked) unchanged.

Both are pure layout fixes — no JS, no new color, no new easing, no test
edited. Full suite run: 281 passed, 1 failed
(`test_collage_icon_caption_is_back_before_scrolling_on_phone[chromium-ru-320]`,
in `#collage`'s nav icons — confirmed failing identically on unmodified
`main` via `git stash`, unrelated to this branch, not investigated further
here).

Keyboard commit (Enter/Space on a focused `.origin__hit`/`.origin__panel-item`)
wasn't independently exercised end-to-end in this pass — the browser
automation used here couldn't reliably deliver a synthetic Enter as a
trusted key event to a remote tab, so the click-to-commit path was verified
directly instead. The mechanism itself (`wire()`, `main.js:798`) is a plain
`click` listener on a real `<button>`, which gets Enter/Space activation from
the browser for free per the HTML spec — nothing about it changed here, and
`tests/test_motion.py` covers it under Playwright's own keyboard input.

Not merged, not pushed until this entry is written; see the commit right
after it for the outcome.

## §04 facts row dropped (2026-09-18)

A content review (repeatedness/inconsistency pass, not a design critique)
flagged that the same core numbers — 10 years, 100+ clients, 2100 rating,
7c/7C — were stated three times on the page: §01's interactive origin panel,
each domain card's `.domain__stat` badge, and the `<ul class="facts">` strip
directly under the domain cards in §04. The facts strip was the least
contextual of the three (a bare number-plus-label, no explanation) and sat
right after the domain cards already carry the same figure in-context, so it
was the one cut. Igor confirmed; branch `feature/drop-facts-strip` off `main`.

Removed: the `.facts` markup (index.html), `countUp()` and both its call
sites plus the now-unused `D.count` entry (main.js), and the `.facts`/
`.fact--*` CSS block (style.css) — the count-up animation ([[ticking-numbers-reversal]]
in memory: Igor had asked for it back on 2026-09-06, as per-number durations,
not a shared sweep) goes with it, since there's nothing left for it to
animate. Two stale comments that referenced `.facts`/`D.count` in passing
(the phone-fallback pattern list, `--t-turn`'s duration justification) were
trimmed to stop pointing at removed things.

Kept as-is: `.domain__stat` (in-context, stays) and §01's full interactive
panel (the only place the numbers get explained, not just stated).

**Test suite note:** running the suite before this change surfaced 26
pre-existing failures unrelated to this edit (`tests/`, not mentioned
anywhere in CLAUDE.md — it documents a real pytest/Playwright suite under
`tests/.venv`, contradicting CLAUDE.md's "no test suite" line). Several
`test_content.py`/`test_motion.py` tests already expected stale content —
"8" years coaching instead of the current "10", a 3-row reading-panel
("Coaching since"/"Achieved"/"Common mistakes") instead of the current
4-row one, duplicate-selector strict-mode violations from the §03 specimen
switch's mini mark. None of that is from this change; only the tests that
existed solely to guard the now-removed facts strip
(`test_the_three_measured_facts_are_exactly_these`,
`test_facts_row_names_each_unit_type`, `test_no_unapproved_statistics_in_the_facts_row`,
`test_reduced_motion_facts_row_shows_every_value`, `test_numbers_count_up_to_their_values`,
`test_numbers_finish_at_different_times`, plus the facts-row assertion inside
`test_climbing_grades_are_kept_distinct`) were removed here. The other 26
failures are a pre-existing, separate problem — flagged, not fixed, in this
pass.

## §04 "Three domains" folded into §03 Specimens (2026-09-18)

The board review that opened this session flagged the page's overall length
as the main risk; Igor's own read was that §04 was the section most safely
cut, since §01's origin mark and §03's specimens already establish English,
chess and climbing as three separate, real disciplines — a fourth section
re-arguing the same point was surplus length, not new information.

Checked what §04 actually carried that nothing else on the page did before
cutting it outright: English's card was fully redundant with the hero's
`.stand` paragraph, but chess's and climbing's cards each carried three
things unique to them — the eligibility bar ("for players under 1800," "for
climbers under 7a"), the session format, and the "coaching runs now, online
or in Yerevan" availability line (the direct answer to
`TRIFECTA-B-DOSSIERS.md`'s still-open B0.2 material-gap question). So this
was a merge, not a straight delete: chess and climbing's eligibility/
format/availability paragraph moved verbatim (same EN/RU sentences, no new
copy invented) into their own `.specimens-group` in §03, English's card was
dropped as redundant, the `.proof` "See the work" link moved to the end of
§03, and `#disciplines` — heading, lede, and all three `.domain` cards — was
deleted. `#who` renumbered 05→04, `#contact` 06→05; six sections became
five. The `.past-origin` ink-switch in `main.js` re-anchored a second time
(see the Trifecta Order D / Stage D1 comment above it) from `#disciplines`
to `#who`, the next section boundary now that §03 absorbs the old §04's
depth. Dead `.domains`/`.domain*` CSS removed; a stale collage-view caption
that pointed readers at "the domain card" for climbing grades was reworded
to point at the origin readout instead, since that's where the figure
actually still lives.

**Test suite:** updated alongside the markup rather than left to rot —
`test_content.py` dropped `test_domain_labels_stay_uppercase_while_stats_keep_their_case`
(no `.domain__meta` left to guard) and re-pointed
`test_climbing_grades_are_kept_distinct` at the origin readout's climbing
row (committing the discipline first, since only the active one is
visible); `test_section_numbering_is_sequential` now expects five. Fixing
these two also surfaced that `test_chess_rating_is_stated_without_fide` had
been passing only because §04's chess card kept "2100" visible by default —
with that card gone the test now commits the chess discipline first, same
fix. `test_layout.py`'s row-divider parametrize list dropped
`#disciplines .domains`/`#disciplines .proof` and added `#specimen .proof`;
its duplicate section-count assertion and section-05/06 comments were
updated to match. `test_motion.py`'s `test_progress_rule_switches_ink_at_origin`
now scrolls to `#who` instead of `#disciplines`. Ran the full suite before
and after: the 22 pre-existing failures from the previous entry above are
now 20 — `test_chess_rating_is_stated_without_fide` and
`test_climbing_grades_are_kept_distinct` both turned out to depend on §04's
now-removed cards keeping "2100"/"7c redpoint · 7C Kilter" visible without
committing a discipline first, so cutting §04 broke them too; fixed here
alongside the rest rather than left as new pre-existing failures. The
remaining 20 are unrelated to this change (still flagged, not fixed).

## Collage lightbox — colour reveal (2026-09-22)

Branch `feature/lightbox-colour-reveal`. Files: `style.css`, `main.js`,
`tests/test_collage_lightbox.py`.

**Deliberately reverses Stage 5's "no grayscale→colour on hover" rejection**
([BUILD-NOTES.md](#collage-stage-5--signature-move--polish-nothing-added-to-the-tiles),
"Collage Stage 5"), a rule that was reaffirmed rather than reopened when the
lightbox itself was built ("Grayscale stays on at every size... Stage 5's
rejection holds at any zoom level," Collage Stage 3 entry above) and again
when the tiles earned their hover/focus affordances (Collage Stage 4 entry
above). Igor's call, prompted by his own idea: colour on hover on desktop,
colour on tap on phone — asked for explicitly, not a default we chose.

**Scope is deliberately narrow — the lightbox only, not the grid.** The
original objection ("colour is a governed resource... reversing it on hover
breaks that on the page's largest elements") is a page-wide claim, so
scoping this to the lightbox doesn't make the objection disappear outright —
but the lightbox is a different visual register from the grid: a full-
screen, one-photo-at-a-time mode where nothing else on screen carries the
amber/green semantic accents while it's open (the view bar and masthead go
`inert` and are covered by the solid `--bg` overlay), unlike the 15 grid
tiles sitting on the page next to the rest of the UI. The grid keeps the
original ban exactly as it was — `test_tile_still_grayscale_on_hover` is
untouched and still asserts hovering a grid tile never touches
`--collage-filter`.

**Desktop: pure CSS, no JS.** `.lightbox__img` already carried
`filter: var(--collage-filter)`; added `transition: filter .6s var(--e)`
(tracks `D.state` in `main.js` by hand, same convention Stage 4's hover-
scale already uses for its own transition) and, gated the same way every
other fine-pointer-only affordance on this page is gated
(`@media (hover: hover) and (pointer: fine)`, matching `style.css`'s
existing `@media (pointer: fine)`/`(pointer: coarse)` pairs elsewhere):
`.lightbox__img:hover { filter: none; }`.

**No `:focus-visible` pairing, on purpose — a departure from this page's
usual hover/keyboard convention.** Every other earned hover cue on this page
(`.proof__link`, `.collage__trigger`'s own hover-scale) pairs `:hover` with
`:focus-visible` so keyboard users get the same cue. This one doesn't,
because there's no natural focusable target to hang it on without adding a
`tabindex` to a purely decorative image with no action behind it — exactly
the "empty keyboard stop" Stage 5 already named and rejected once for the
grid tiles before Stage 3 turned them into real buttons. Colour conveys no
information here (same photo either way, fully legible in grayscale), so a
keyboard user losing the bonus isn't a parity regression the way losing
content or a control would be.

**Touch has no hover, so `main.js` fires the reveal itself, once, as the
photo opens** — `initCollageLightbox`'s `open()` adds `.is-colour` to the
`.lightbox` element when `!finePointer` (the same fine-pointer flag every
other pointer-gated flourish in this file already checks, `main.js:18`);
`close()` removes it, so the reveal replays every time a photo is opened
rather than only once per page load. `style.css` pairs this with
`@media (pointer: coarse) { .lightbox.is-colour .lightbox__img { filter:
none; } }` — belt-and-braces scoping so the class is inert on any device
`finePointer`'s own check didn't intend it for. The reveal fires at the same
moment as the existing open() scale-in tween, so on touch the photo scales
up and gains its colour as one arrival gesture, rather than silently
skipping the grayscale state — the "reveal" is still the point on mobile,
not just a cheaper fallback.

**Reduced motion needed no new CSS.** `filter` isn't a transform, so it
doesn't get the "drop the effect outright" treatment Stage 4's hover-scale
gets in the reduced-motion block (`.collage__trigger:hover img { transform:
none !important; }`) — it just falls through to that block's existing
blanket `* { transition-duration: .01ms !important }`, same as every other
non-transform property change on the page. Colour still reveals under
reduced motion; it's just instant rather than eased.

**Stock placeholders:** the English group is still stock photography
(`assets/collage/PLACEHOLDERS.md`) — this ships on top of that as-is, per
Igor (stock photos will be replaced later; not a reason to hold this back).

**New tests** (`tests/test_collage_lightbox.py`): hover reveals colour on
the lightbox photo; colour reverts on unhover; a touch context
(`has_touch=True`) opens straight into colour with no hover; the reveal
still fires under `reduced_motion=True`. The stale Stage 4 section comment
("Still no grayscale-to-colour reveal at any size") was corrected to say
"on the GRID" — it was accurate when written, not after this stage.

**Verified**: full suite green (pre-existing unrelated failures aside, see
prior entries), driven manually in the browser at 1280 and 375px, both
themes and both languages — confirmed the lightbox photo is genuinely
rendering in colour on hover via canvas pixel sampling (R≠G≠B), not just a
visual impression, since some source photos' tones read similarly at a
glance in grayscale vs colour on a small screenshot. No console errors, no
regressions to the grid's own still-grayscale-on-hover behaviour.

## Collage view: intro trimmed, in-view domain switcher added (2026-09-22)

Started from a design question: the `#collage` intro (label/h1/lede before
the first domain group) reads as a lot of empty canvas. But the masthead's
three `data-collage-jump` icons don't scroll a reader past that intro on the
way in — `jumpToGroup()` opens the view and lands straight on the target
group's label, skipping the intro entirely — and only the `.proof__link`
door CTA actually shows it. So the intro isn't "lackluster," it's a vestibule
roughly half of entrants never see, and worth trimming rather than
decorating. The bigger problem sits one level down: once inside via either
path, the masthead — those same three icons included — goes `inert`
(`setBehindInert`, `main.js`), so there was no way to move between
English/chess/climbing except manual scrolling. That's the thing actually
worth fixing.

**Intro trimmed.** `.view__body`'s top padding (`clamp(44px,7vw,100px)` ->
`clamp(32px,5vw,72px)`) and `.view__lede`'s bottom margin
(`clamp(48px,7vw,96px)` -> `clamp(32px,5vw,64px)`) pulled down; the clamp
pattern is unchanged, just tighter numbers. `h1#collage-title` and its
focus-on-open behaviour are untouched — it's the view's one required page-
level landmark, not the part that read as empty.

**In-view domain switcher.** Three buttons in `.view__bar`'s `.view__tools`,
before the theme/lang/back cluster, separated by a `.tools__rule` divider —
mirroring the masthead's own P17 nav/util split rather than inventing a new
grouping convention. Wrapped in a `.tools__group` div (that class was
already generic — `display:flex; gap:10px` — so no new CSS was needed for
the cluster itself). Each button carries `data-collage-jump="en"/"chess"
/"climb"` and the masthead's exact glyph SVGs (byte-identical path data).
**No JS changes**: `main.js`'s `jumpers` selector already queries the whole
document for `[data-collage-jump]`, and the click handler's
`location.hash !== '#collage'` branch is simply skipped when a button like
this is clicked from inside the already-open view, so it falls straight
through to `jumpToGroup(key)` — exactly the wanted behaviour, for free.

Small drive-by fix while touching this: the `#collage-chess` group's own
`.label--glyph` icon (the "echo" copy next to "Chess" inside the chess
`.view__group`) predated the masthead's P21 chess-glyph rework and still
used the old 6.25-unit rects — updated to match the masthead's current
7.5-unit geometry so the switcher and the group label read as the same
glyph.

**Mobile crowding — a real bug, not just a squeeze.** `.tools__group` (the
wrapper div) has no `flex-shrink` override, unlike `.tool` itself
(`flex-shrink:0` — "a touch target is a floor," see the comment on `.tool`).
Once `.view__tools` ran out of room, flexbox shrank the *group's own box*
below its content's width while its `flex-shrink:0` children held their
size — at 375px this wasn't a cosmetic squeeze, the climbing icon's box
measurably overlapped the theme toggle's box by ~39px (confirmed via
`getBoundingClientRect()`, not just a screenshot). Clean down to ~430-500px;
broken by 375px. Rather than force a fit (shrinking a 44px touch target
below the WCAG floor was never on the table, same reasoning `.tool`'s own
comment already gives), the switcher and its divider are hidden below
400px — reusing the exact breakpoint the masthead nav already hit for the
same reason, not a new magic number:

```css
@media (max-width: 400px) {
  .view__bar .tools__group,
  .view__bar .tools__rule { display: none; }
}
```

Below 400px a reader still reaches every group by scrolling, same as
before this stage — nothing regresses, the enhancement just isn't there yet
at that width.

**Inert/lightbox interaction**: no change needed. `.view__bar` already goes
`inert` wholesale when the lightbox opens (existing behaviour, asserted in
`test_collage_lightbox.py`); the new buttons inherit that as ordinary
children of the same element — verified directly rather than assumed.

**Scope guard**: no scroll-spy / active-group highlighting. This is a jump
affordance only, matching what the masthead icons already do — adding an
IntersectionObserver for a "currently viewing" state wasn't asked for and
wasn't added.

**New tests** (`tests/test_collage_view_switcher.py`): structure and order
inside `.view__bar` (jump-group, divider, theme, lang, back); accessible
names; the chess-glyph regression guard (switcher and group-label rects both
now 7.5-unit); each button jumps to its group's heading from inside the
already-open view (the actual fix, parametrized over all three); the bar
stays `inert` with the lightbox open; the switcher is hidden below 400px
and, at every width from 320-600px, no two bar controls overlap and the
page never overflows horizontally.

**Verified**: `tests/.venv/bin/pytest tests -q` — 2 pre-existing failures in
`test_motion.py`'s specimen-permalink cold-load test unrelated to this
change (confirmed by reproducing them against an unmodified `main` via `git
stash`; flagged separately, not fixed here), otherwise green including the
12 new tests above. Driven manually in the browser (Cream/Charcoal,
EN/RU, 375-1280px): the switcher jumps correctly between all three groups
from inside the view, disappears cleanly below 400px with no overlap or
overflow, and the lightbox still makes the whole bar inert. No console
errors.

## §02 loop mark — the pointer magnet (2026-09-22)

Igor asked for the Vitnyr mark in §02 "The method", with its three strokes
held apart and "some sort of circle in the centre magnetising them" — the
method being the same one across English, chess and climbing. §02 made that
argument entirely in prose until now (head, lede, five foldable mechanisms)
and had no visual saying "three disciplines, one mechanism."

What shipped is the pointer half of that idea and only that half: a fourth,
**mute** instance of the mark, centred between the lede and
`<ol class="mechanisms">`. It rests as the exact locked logo; on a fine
pointer each of the three strokes leans toward the cursor dot and returns.
**The dot is the magnet — no circle is drawn.** The only circle on the page
is `.cursor__dot`, which CLAUDE.md already flags as a deliberate exception
rather than a precedent, so drawing a second one to play the magnet would
have spent that exception twice.

**Two decisions taken with Igor before building:**

- **Translation only, never rotation.** The first prototype rotated the
  strokes as they scattered. `reference/vitnyr-brand-identity.md` lists "no
  stretching, skewing, or rotating the mark or wordmark" as a hard rule, so
  the lean became a straight-line offset with a 7px ceiling and the rest
  state is always the locked geometry. `test_loopmark_never_rotates_the_strokes`
  guards it: a/b/c/d stay identity at rest and under the pull alike.
- **Mute, not clickable.** §01's `.origin__mark` is the page's index — three
  real `<button>` hit regions that commit a discipline. A second
  interactive-looking mark two sections later would compete with it, so this
  one is `aria-hidden`, holds no focusable descendant, and deliberately
  carries **no `data-magnetic`**: `initCursor`'s `HOT = 'a, button,
  [data-magnetic]'` is what turns the pointer dot to accent ink, and that
  colour change is the page's "this is a control" signal. Lighting it would
  promise a click that doesn't exist.

**Where it sits.** `#method .sec__head` is a centred single column —
`style.css` deliberately overrides the shared two-up split for this section —
so there is no right-hand column to hang a mark in. Centred between lede and
mechanisms also makes it the hinge between "everything below is that loop"
and the five parts of the loop. Radial symmetry for a radial interaction.
Sized `clamp(84px, 12vw, 124px)`, deliberately under §01's
`clamp(180px, 22vw, 280px)`: a footnote to the argument, not a second index.

**Four collisions in existing code — the whole reason it gets fresh class
names (`.loopmark` / `.loopmark__stroke`) instead of reusing `.origin__mark`:**

1. `initOrigin()` queries `.glyph__part` and `.origin__sigil` **document-wide**,
   deliberately, so §01 and §03 stay in sync on the committed discipline —
   two strokes dimmed, one lit. Correct there; wrong here, where the point is
   that all three read equal. Hence a new stroke class, no sigils, all three
   at full `--amber`/`--green` always.
2. `initMagnetic()` already pulls `.origin__mark` as a whole figure. Reusing
   the class would have moved the figure *and* its strokes.
3. The S7 draw-in clips are scoped `html.js .origin__mark #glyphClip* rect
   { height: 0 }`. A shared class — or shared clip ids — would have collapsed
   this mark until it scrolled into view. Hence `glyphClipLeftLoop` /
   `glyphClipRightLoop`, and no stem clip at all (§01 only clips the stem to
   animate the draw-in, which this mark doesn't do).
4. The transform-channel rule: each stroke's `<g>` carries the pull and
   nothing else — no static placement transform shares the node, the same
   discipline §01's sigils already follow (outer `<g>` places, inner `<g>`
   animates).

`#glyphV` is referenced from §01's existing `<defs>`, not copied; the stem
path is copied verbatim exactly as §03's mini already copies it. No geometry
was regenerated.

**`initLoopmark()`** (`main.js`, called beside `initCursor`/`initMagnetic`):
one `mousemove` on the figure, `{ passive: true }`, box measured on enter
rather than per move (same reason as `initMagnetic`'s `capture()` — no forced
layout on every frame). `gsap.quickTo` per stroke on x/y with the existing
`EASE` and `D.state`; no new curve, no new duration, no new reveal rhythm, no
ScrollTrigger. Each stroke leans from its **own** notional centre in the
viewBox (left arm `34,36`; right arm `66,36`; stem `50,64` — read off the
shared geometry, because `getBBox` on a `<use>` of a clipped path reports the
whole source path and would put both arms at the same point), so they
separate instead of sliding as one logo. Linear falloff to zero at the rim so
the field is continuous where it ends; the vector is scaled whole, never
per-axis, so a diagonal can't exceed `PULL`. Gated on `finePointer` and wired
past the reduced-motion return: a reduce reader, a touch screen or a coarse
pointer gets the locked mark and no listener is ever attached, and the sheet
pins `.loopmark__stroke { transform: none }` under reduce as belt-and-braces.
Nothing in `initOrigin` or `initMagnetic` changed.

**One thing the a11y sweep caught**: `test_decorative_svgs_are_hidden_from_a11y_tree`
asks every `<svg>` on the page to be either `role="img"` with a label or
explicitly `aria-hidden` — an inherited hidden state from the `<figure>`
doesn't answer it. `aria-hidden` now sits on both, the same as §01's mark.

**New tests**: three in `test_motion.py` (the three strokes rest at zero,
lean independently toward the pointer under a 7px ceiling and settle back;
no rotation at any pointer position; inert and fully visible under reduced
motion) and one in `test_a11y.py` (aria-hidden, no `data-magnetic`, nothing
focusable, and no borrowed `.glyph__part`/`.origin__sigil`/`.origin__hit`).

**Verified**: `tests/.venv/bin/pytest tests -q` — 295 passed, 1 xfail
(`specimen-register`, known), plus one pre-existing flake in the
specimen-permalink cold-load test, reproduced against unmodified `main` in a
clean worktree (it fails on chess or on climbing depending on the run, on
`main` as well as here). Driven manually in the browser at `localhost:8010`
with real pointer frames, not a single screenshot: the strokes lean and
settle in both themes, the mark rests as the locked logo, 84px wide and
centred at 375px with no horizontal overflow, no listeners on a coarse
pointer, no console errors.

## Trust and SEO fixes: share card, per-language head, confirmed claims (2026-09-23)

From an audit's "fix first" list. Three of its five items landed here; the
other two are Igor's (the domain) or deferred by him (the English collage
stand-ins, Q9).

**Share card.** `og-share.png` still said "8 yrs coaching", sat on the
retired cool charcoal `#14181A`, used a headline no longer on the page and a
mono face the site never loads. `share-card.html` now uses the warm charcoal
pair, the hero's own headline and Inter for the facts line, and renders in
both languages (`?lang=ru`) — exported at 1200×630, DPR 1, via Playwright,
as `og-share.png` and `og-share-ru.png`. Only the English file is wired into
`og:image`: crawlers don't run JS, so a Russian preview for `?lang=ru` needs
the real host (an edge rewrite) once a domain exists.

**Canonical vs hreflang.** The static `<link rel="canonical" href="/">` told
Google `?lang=ru` was a duplicate of `/` while hreflang named it the Russian
version, so the Russian URL would be dropped; the Russian load also kept
`lang="en"` and the English title/description until DOMContentLoaded (lang)
or forever (title/description). Now: no static canonical; `theme.js`'s
`applyHead()` runs before first paint and again on every switch, writing a
self-referencing canonical off the x-default href (`/` or `/?lang=ru`),
`html[lang]`, and the Russian title/description from `data-head-ru` twins —
deliberately not `data-ru`, which would put them in `applyLang()`'s
textContent loop and fail `test_i18n`'s both-languages rule. The en
alternate is now `/` (the canonical, not the `?lang=en` duplicate);
`sitemap.xml` lists `?lang=ru` as its own `<url>`. The meta and og
descriptions also lost "for people who know English far better than they
speak it", which the page no longer says.

**theme-color.** Also still `#14181A` on charcoal; now `#171310`, the
current `--bg`.

**Claims.** Igor confirmed IELTS 9, "13 climbers reached 7a in a year",
5,000+ analysed games and 30 students to 1800+. Added to CLAUDE.md's
confirmed facts; the §01 readout comment that still called climbing's
Achieved row unconfirmed is corrected.

**New tests**: `test_russian_url_is_its_own_canonical_with_russian_head`;
the canonical/hreflang test now expects the en alternate at `/`; the
share-card test also fetches `og-share-ru.png`.

## Pre-hosting SEO pass: titles, JSON-LD @graph, chess alt text (2026-09-23)

What could land before a real domain exists, from the SEO review:

- **Titles lead with the query.** EN `English Coach in Yerevan & Online — Igor Shatsev | Vitnyr`,
  RU `Коуч по английскому в Ереване и онлайн — Igor Shatsev | Vitnyr`.
- **"репетитор" is search-only.** Igor wants it off the visible page, so it
  lives in the RU meta description (the Google snippet) and the JSON-LD only.
  Not as hidden on-page text: that is cloaking under Google's spam policies.
  `test_repetitor_is_search_only_never_visible_copy` guards both halves.
- Added `og:site_name`, `twitter:title`, `twitter:description` (`og:locale`
  plus its alternate were already there).
- **JSON-LD is now a `@graph`:** `WebSite` + `Person` (still Person, not
  LocalBusiness), with `knowsAbout`, `areaServed` (Yerevan + "Online") and a
  `makesOffer` for the free screening + trial lesson and for English, chess
  and climbing coaching. Offer descriptions are taken from the page's own copy.
- The 4 real chess photos have alt text now. The 6 English stock stand-ins
  keep `alt=""` on purpose, because they aren't photos of Igor.

**Waiting on hosting:** a real `/ru/` page (a deploy script that writes
`index.html` + `ru/index.html` + the inlined artifact), and the
`vitnyr.example` → real-domain swap. `?lang=ru` plus theme.js's
self-canonical stays in place until then.
`test_specimen_permalink_cold_load_commits_its_discipline_and_lands_on_it`
already failed on `main` before this pass. It isn't caused by these changes.

## Real domain + all three disciplines in search metadata (2026-09-23)

- **Domain.** Igor registered `vitnyrcoach.com` (no hosting yet). Every
  `https://vitnyr.example/` in `index.html` (og:url, og:image,
  twitter:image, hreflang, JSON-LD `@id`/`url`/`image`), `sitemap.xml`,
  `robots.txt` and the tests now reads `https://vitnyrcoach.com/`. The
  URLs won't resolve until the site is deployed there; nothing else about
  the head has to change at deploy time. Still waiting on hosting: the
  static `/ru/` page (and serving `og-share-ru.png` to it).
- **Trifecta in search.** Igor asked to be findable through chess and
  climbing, not only English. This is an explicit decision that supersedes
  the "Weighted doesn't change metadata" note in CLAUDE.md for the head:
  - Titles: EN `English, Chess & Climbing Coach in Yerevan — Igor Shatsev |
    Vitnyr`; RU `Английский, шахматы и скалолазание в Ереване — коуч Igor
    Shatsev | Vitnyr`. English stays first in both.
  - Descriptions (EN + RU) open with all three, then one confirmed fact set
    per discipline (10 years / 100+ clients; 2100 / 30 students to 1800+;
    7c / 7C). "репетитор" stays in the RU description only.
  - og/twitter descriptions name all three.
  - JSON-LD `jobTitle` is now `["English coach", "Chess coach", "Climbing
    coach"]`; `knowsAbout` adds "Chess coaching" and "Climbing coaching".
    The three Service offers were already there.
  - Visible copy untouched — the hero headline already carries the
    trifecta, which is what makes the metadata honest.
- New test `test_head_names_all_three_disciplines_english_first` checks
  both languages' title and description name all three, in order.

## Conversion & UX pass (2026-09-24, `feature/conversion-ux`, not merged)

Eight items from the 2026-09-23 site review, built in Igor's order, each
checked against its spec by a design-review pass before and after
building. Held on the branch for Igor to look at; not merged, artifact not
republished.

- **§01 idle hint no longer contradicts the readout.** It used to light the
  readout rows (Chess lit) while the values stayed English's. It now walks
  only the §01 figure's strokes, with each stroke's sigil naming it, once
  (chess → climbing → the committed one), and never touches rows, values,
  marker, aria, or §03's mini-mark (`paintGlyph()` / `endIdle()` in
  `initOrigin()`).
- **Phone contact bar (`.dock`).** Below 900px (and above 480px tall), a
  fixed bottom bar in the scrolled masthead's own vocabulary: "Free trial
  lesson" + "Message me →" (RU «Бесплатное занятие» / «Написать», first
  pass). Shown once the hero is past; hidden while #contact or the footer
  is on screen, and under the collage view. Hidden with no JS. Its href is
  written by the same `updateCta()` as the CTA, so §04 picks carry over.
  "Free trial lesson" is the one offer both CTAs share while DP0-Q4 is open.
- **"Opens Telegram · @yngvil"** under the §05 CTA (`.contact__via`,
  `.ch__hint` tier, `aria-describedby` on the CTA). Igor's headline untouched.
- **§04 pick feedback.** A picked row now (a) shows "Added to your message ↓"
  under the rows (aria-live, links to #contact; says nothing at rest, so
  it isn't the instruction line 63792e0 removed), and (b) previews the
  composed Telegram message under the §05 CTA (`.contact__draft`, the
  picked row's own 2px target rule). Both clear on unpick and recompose on
  a language switch.
- **§03 text switch.** "English · Chess · Climbing" buttons beside the
  mini-mark (§01's labels), on `initOrigin()`'s one committed state. They
  replace the "Switch discipline" label; its glow moved onto the unpressed
  buttons, each in its own stroke's ink. Phone: the mark sits beside the
  "03" label, the buttons get their own line (no separators; RU wraps at
  320 only).
- **Phone masthead hides on scroll-down** (≤602px, past 120px), returns on
  any scroll-up, on focus inside it, and during in-page jumps (`navLock`
  in `jumpTo()`, which the generic #-link handler now shares). Its own
  transform; no visibility change, so it stays Tab-reachable.
- **DP0-Q3:** §01 leads with the invitation: label/scroll cue/masthead 01
  "Three disciplines"; h2 "One mark, three strokes."; the lede names the
  three disciplines. The etymology moved verbatim to `.origin__note`. RU is
  a first pass, flagged.
- **DP0-Q5:** mechanism 01 ships open; the other four stay folded.
- **DP0-Q6:** at ≥900px `.origin__body` is on the page's 1.05fr | 1fr grid,
  so the readout sits under the lede column (524px at 1280, never narrower
  than the old 360px cap). The chooser labels and a two-column spec table
  (164px label column) all share one left edge 16px in. The mark is pinned
  beside the chooser.

Already failing on `main` before this branch: the specimen-permalink
tests (`test_each_specimen_is_addressable_by_its_own_permalink`,
`test_specimen_permalink_updates_the_url_and_moves_focus`, and the two
chess/climbing cold-load cases in test_motion).
On this branch the suite ends 299 passed, 2 failed, 1 xfailed; the two
failures are the chess/climbing permalink cold-load cases above, unchanged.
The two test_content permalink tests passed here but failed on main, so
they look flaky rather than fixed.

## Portrait, variant D: §05, the photo alone (2026-09-24, `feature/portrait-d-contact-plain`, not merged)

One of four portrait variants built in parallel for Igor to compare. This is
the control: the real photo beside the §05 CTA, no line drawing, nothing
animated but the normal `.reveal`.

- **Where.** `.contact__head` wraps the CTA block (h2, "Opens Telegram",
  draft preview, lede) and a `figure.contact__portrait`. At >=900px it's a
  grid: text column | `clamp(220px, 22.5vw, 320px)` portrait column held to
  the right content edge, `.sec__head`'s gap. The photo's top edge drops
  `.177em` of the CTA's size so it meets the capitals' ink top, not the line
  box (measured from Lora's metrics); at 1280 EN its bottom edge meets the
  lede's last line. The CTA's arrow now points at the photo. Below 900px it's
  plain flow after the lede at `min(216px, 62%)`, so the CTA stays first on
  screen. The figure is last in source order so a screen reader reaches the
  ask before the picture.
- **Image.** `reference/portrait-source.jpg` re-cut offline (opencv): 4:5
  crop keeping the glasses on the zip in frame; red-weighted mono mix (skin
  and the camel sweater lift, the hedge sinks); shadows lifted with a gamma
  curve; a GrabCut mask (hand-seeded) so only the street behind is blurred and
  flattened to one mid-grey (car, "BERLIN CITY" shopfront, window lights gone).
  Igor himself is not retouched. `assets/portrait/igor.jpg` 480w (~25KB) and
  `igor@2x.jpg` 960w (~79KB), `srcset`/`sizes`, lazy, explicit size.
  `--collage-filter` on top, so it shares one black-and-white with the
  collage in both themes. No frame: the mid-grey ground separates it from
  both backgrounds, and a hairline would make it a card.
- **Caption.** "Igor Shatsev · Yerevan" / "Igor Shatsev · Ереван" in
  `.contact__via`'s mono/fg2 tier. It names who the reader is about to
  message. No accent ink.
- **Alt, both languages.** Two `<img>`s using the `data-l` pattern (applyLang
  has no alt twin; both share one URL, so no second download). **RU alt is a
  first pass, flagged:** "Igor Shatsev, тренер по английскому, шахматам и
  скалолазанию, в Ереване". The brief proposed «Игорь Шацев». I kept the
  Latin name, following CLAUDE.md's "Igor Shatsev everywhere" rule.
- **Cost.** In the narrower column the CTA takes one more line: EN goes from
  2 lines to 3 at 1280, RU wraps to 3 (4 at 1024).
- **Verified** with Playwright real frames: Cream/Charcoal, EN/RU (plus a
  live switch), 1280/1024/375/320 (touch at phone widths), reduced motion,
  no JS, and GSAP/Lenis blocked. No console errors and no horizontal
  overflow in any of them. Suite: 299 passed, 2 failed, 1 xfailed. The 2
  failures are the chess/climbing permalink cold-load cases that already
  fail on `feature/conversion-ux`.

## Portrait → colour grade "A" (2026-09-24)

Igor's reaction to the black-and-white portrait: it read like a memorial
card ("does it look like I'm dead and raising money for a funeral"). The
reasons were layout as much as tone: a lone B&W head-and-shoulders, a dark
flattened ground, a "name · place" line underneath, beside "free" and
"you owe me nothing". He sent a better-exposed, colour-edited version of the
same frame and picked grade **A, "Editorial colour"** from five mock-ups
(the others: green-tinted street, paper backdrop, flat green block, toned
print; riso and line-engraving treatments were tried and dropped as
filter-cheap).

- **Colour, off `--collage-filter`.** The portrait no longer shares the
  collage's black-and-white. This is Igor's call and a deliberate exception
  to the two-colours-plus-two-inks rule, limited to his own photo, and
  kept in the file's grade rather than in CSS (no new token): black point
  `--fg`, white point Cream `--bg`, so the photo is never darker than the
  type or brighter than the page; hedge and leaves hue-pulled toward
  `--green` and muted; the camel knit nudged toward `--amber`; 12% off the
  overall saturation, a soft S-curve, fine grain. One file serves both
  themes; on Charcoal it sits as a mid-tone rectangle, no frame needed.
- **Retouch.** The street is defocused further and flattened; the parked car
  and the "BERLIN CITY" shopfront are painted out (inpaint, then blur).
  Igor himself is not retouched, only colour-graded.
- **Matte.** GrabCut seeded from the earlier variant-D mask, refined with a
  colour-guided filter (clean hair and ear edge), plus colour
  decontamination of the soft edge. Kept at `reference/portrait-grade/`
  (`matte.png`, and the two scripts that turn it and the source into the
  assets; their paths point at a session scratchpad, so edit before re-use).
- **Caption removed.** "Igor Shatsev · Yerevan" under a portrait is the
  memorial layout; the name is already in the masthead line and the alt.
- **Files.** `reference/portrait-source.jpg` replaced by the new edit;
  `igor.jpg` 480w ~39KB, `igor@2x.jpg` 960w ~109KB.

## §05 CTA arrow removed (2026-09-24)

Igor: the travelling arrow after "Message me for a free screening and trial
lesson." wasn't doing its job, so it's gone (markup, its CSS, and the
`.contact__cta` inline-flex/gap that only existed to seat it). For now the
headline's only link cues are the cursor dot's target ink and the "Opens
Telegram · @yngvil" line under it. A stronger cue is still to be picked — four
were mocked up and none chosen yet: a green underline (recommended), green words
+ underline, a flat green "Message me on Telegram" button under the headline,
or a handwritten note in the masthead hint's voice. `.proof__link` keeps its
arrow. `test_channels_no_longer_carry_the_cta_style_arrow` now expects 0 CTA
arrows. Suite: 300 passed, 1 xfailed, 1 failed — the known flaky
`test_specimen_permalink_cold_load…[climbing-grip]`, pre-existing.

## DP0-Q4 answered: the offer is a free trial lesson (2026-09-24, `feature/cta-trial-only`)

Igor: "remove the screening part and just leave trial." The EN CTA was
"Message me for a free screening and trial lesson." and promised more than the
RU («Пишите сюда для бесплатного занятия.»). Now: EN CTA "Message me for a free
trial lesson.", EN Telegram prefill "Hi! I'd like to book a free trial lesson."
(the CTA and the phone `.dock`, whose "Free trial lesson" label now matches the
answer rather than standing in for it), and both JSON-LD names on the offer
"Free trial lesson". RU copy and prefill unchanged — they already offered a free
lesson. The §05 lede's "We start with a call" is left as is (the call is how the
trial starts, not a separate offer) — flag to Igor if he reads it otherwise.
Tests: the two prefill assertions in `test_layout.py` updated to the new text.

## Collage — first real English frame: the English club (2026-09-24, `feature/collage-english-club`)

Igor supplied a phone photo of himself leading his English conversation club
(café, night, pink neon) and asked for the man on the right to be blurred or
cropped out. Both were made and compared; **crop won** — the blurred face
beside sharp ones read as a smudge, and the crop also loses the neon sign.
`en-03-club` replaces the `en-03-desk` stand-in in the same 4:5 slot (first
row, third tile), greyed at rest by `--collage-filter` like every tile, colour
in the lightbox. Caption "Running the English club." / «Веду английский клуб.»
(RU first pass), real EN `alt`. Details in `assets/collage/PLACEHOLDERS.md`.
Five English stand-ins remain, so DESIGN-PASS-III Q9 (the "It's me at work"
page copy) is narrower but still open.

## Collage — two chess frames and a climbing coaching frame (2026-09-24, same branch)

Chess goes 4 → 6 (still two-up): `chess-07-floor` (a travel-set game on stone)
and `chess-08-2100` (the blitz result that crossed 2100, cropped to the game
card). Climbing goes 5 → 6: `climb-07-coaching` leads the last row, which
becomes three equal 3:2 zones at ≥900px; at 600–899 it takes its own full-width
line so the other two stay paired (`:first-child:nth-last-child(3)`), stacked
below 600. The pair row's `sizes` gains a `(min-width: 900px) 33vw` step.
`COLLAGE_IMAGES` 15 → 18 and the pair-row trigger count 2 → 3 in the tests.
Provenance and crops in `assets/collage/PLACEHOLDERS.md`. RU captions are first
passes.

## Collage — chess in two proportional rows of three (2026-09-24, same branch)

Igor: "3 photos in 2 rows … proportional". At ≥900px the chess group is two
`.collage__row` flex lines; each figure's `flex-grow` is its slot ratio (3:2 →
1.5, 1:1 → 1, 4:5 → .8) on a zero basis, so the three in a row resolve to one
height with nothing cropped (measured at 1280: row 1 all 332px, row 2 all
313px). Row 1: board mid-game (3:2) · mid-move on the clock (4:5) · park board
(1:1). Row 2: floor game (1:1) · the 2100 result (3:2) · carved set (1:1).
Below 900 the rows are `display: contents`, so tablet/phone keep the ordinary
two-up / one-up grid. `.collage--group--pairs` is gone (chess was its only
user). Figures stay flat descendants of `.collage`, so the lightbox order is
unchanged.

## §02 loop mark removed (2026-09-24)

Igor asked for the mark in the method section to go. The `.loopmark` figure
(the mute V/Y between the §02 lede and the mechanisms list), its CSS (including
the reduced-motion pins), `initLoopmark()` in `main.js` and its four tests
(`test_loopmark_*` in `test_motion.py` / `test_a11y.py`) are all removed; the
"§02 loop mark — the pointer magnet" entry above is now history. §01's
`.origin__mark` and §03's mini mark are untouched. Without the figure's own
margins the lede runs into "01 Feedback loops" on the section's normal
spacing — checked at 1280 and 375, no overflow, no console errors.

## Collage — second real English frame, the article prep (2026-09-24)

Igor supplied a photo of himself at a laptop reading an article he's breaking
down for a lesson. It replaces the `en-06-window` stand-in in the English
group's last 4:5 slot (bottom-anchored 4:5 crop, 76px of ceiling dropped).
Caption "Breaking down the article for the lesson." / «Разбираю статью для
урока.» (RU first pass), real EN `alt`. The `en-06-window` files are deleted;
provenance kept in `assets/collage/PLACEHOLDERS.md`. Four English stand-ins
remain (en-01, en-02, en-04, en-05), so DESIGN-PASS-III Q9 is narrower again
but still open.

## Collage — caption pass on the real photos (2026-09-24)

Igor asked for the captions on his own photos (not the four English stock
stand-ins) to be checked, and the Russian rewritten as a native writer would.
EN changes: "Breaking down an article for a lesson." (was "the article for
the lesson"), and "Checking the harness before setting off." (was "At the
belay loop…", which you can't stand at). RU, all first passes replaced:
«Веду разговорный клуб по английскому» («английский клуб» read as a club in
the English style), «Разбираю статью к уроку», «За доской, в середине
партии», «Делаю ход, часы идут» (was «Ход — под часами»), «Уличные шахматы в
парке» («в полный рост» is said of people), «Дорожные шахматы, прямо на
камнях», «Резные фигуры, партия в разгаре», «Тянусь к следующему зацепу»
(first person like the rest; «зацеп» is the climbers' word), «Проверяю
обвязку перед стартом», «На скале, в середине маршрута», «Борд, вид снизу»
(«доска» was ambiguous next to the chess group). Unchanged: the 2100 game,
«У скалы, между попытками», «Тренировка у стены: читаем трассу».

## Collage — third real English frame, teaching from a bench (2026-09-24)

Igor's photo of himself on a bench in a Yerevan square, waving at an online
lesson on his laptop, replaces the `en-01-call` stand-in (first 3:2 slot of
the English group). Caption is Igor's: "I can teach anywhere." / «Могу вести
урок где угодно.»; real EN `alt`. Three English stand-ins remain (en-02,
en-04, en-05).

## Collage — all stock photos removed (2026-09-24)

Igor: "remove all the stock photos". The English group's last three stand-ins
(`en-02-yerevan-table`, `en-04-correction`, `en-05-markup`) are removed from
the page and their files deleted, along with the long-unused `chess-03-study`
/ `chess-06-notation` files. Every collage image is now a real photo of Igor
(15 in all: English 3, chess 6, climbing 6), which answers DESIGN-PASS-III Q9
— "It's me at work" is now true as written. The three English frames (3:2,
4:5, 4:5) sit in one proportional `.collage__row` at ≥900px, the same
construct as chess, so they share one height with no crop. The group lede no
longer promises "a table, a text being pulled apart": it now reads "a call, a
club, an article taken apart" / «созвон, разговорный клуб, статья, разобранная
по косточкам». `COLLAGE_IMAGES` 18 → 15.

## Footer — "Your move" (2026-09-26, `feature/footer-your-move`)

Igor: "does footer have to be that boring?", then "build your idea on a
branch". P15 had turned the footer from a dead stop into a small close (mark,
one 12px line, "Back to top"). This makes it the page's last word.

- **One line, three readings.** "Your move." in Lora 500 at `clamp(44px,
  16vw, 212px)`, bigger than the hero title. It means whose turn it is in
  chess, your turn to speak in English, and the next move on the route in
  climbing. Three annotations under it make that explicit, set like the notes
  under a chess diagram, English first (Weighted): *Your turn to speak.* /
  *1… The board is waiting.* / *The next grade.* (Igor's change from "The
  next hold"). RU: «Ваш ход» (ход also works for a climbing move),
  «Теперь говорите вы.» / «Доска ждёт.» / «Следующая категория.» — a model's first pass, **flagged for Igor per Standing
  Order 9**.
- **The line is a link to Telegram,** with the same offer as the §05 CTA.
  `updateCta()` writes its href too, so a §04 pick carries through. This is a
  deliberate, narrow qualification of P15's "don't repeat the channels": it's
  one line, not a second contact list.
- **The mark set into the words** (Igor's second revision; the first draft
  put the mark at the end as the full stop, the second coloured Lora's own Y
  and v). In EN, the Y *is* the Vitnyr mark and the v is its amber chevron:
  inline SVGs whose viewBoxes are cropped to the ink (16→84; the arms' round
  caps reach 16.5, and a 17.5 crop clipped them) and sized to Lora's cap
  height (.7em) and x-height (.4em). RU «Ваш ход» has neither letter, so it
  keeps the mark at the end, as in the first draft. Hovering the line turns
  every glyph once with F1's rule: the transition is on the hover state only,
  so leaving snaps back, and the non-transforming link is the hover target.
  The styled line is `aria-hidden` and the link's name comes from a `.vh`
  span, because the glyph-as-letter version read as "Y our" (caught by a
  test). The RU closing mark uses the same ink crop at .7em, so it scales
  with the letters (Igor: the old `max(48px, .46em)` full-box mark read too
  small on a wide screen). The hairline's descender clearance sits on
  `.foot__line`, not the link: an em on `.foot__move` is the 17px body size,
  so the first ".3em" was about 5px, and the line cut through «д».
  F1's three footer tests became three `.fglyph` tests (turn, reduced
  motion, accessible name in both languages). "Back to top" stays.
- **Curtain.** `html.js main` gets `position: relative; z-index: 1` and its
  own `--bg`. The footer is `position: sticky; bottom: 0; z-index: 0`
  underneath it, so the end of the page lifts off and uncovers it. It's plain
  scroll with no transform and nothing for reduced motion to switch off.
  Not z-index −1: that sinks it under `#app`'s box for hit-testing and
  nothing in it can be clicked (found on the first pass). `main` holds no
  fixed or sticky descendants, so its new stacking context traps nothing.
  Screens ≤560px tall fall back to an in-flow footer. With no JS it's a plain
  footer, because `#collage` follows it in flow there.
- **Theme flip.** The footer grounds in the other pair: charcoal under cream,
  cream under charcoal. The two pairs' own values are re-declared on `.foot`,
  and `--ink-target` / `--cursor-active-ink` are re-declared too, because a
  var() alias resolves where it's declared. The pointer dot flips with it
  (`.cursor.on-foot`, set in `main.js`) and takes amber over footer controls.
- **Yerevan clock.** The small print reads "Yerevan · 21:55 local time"
  (`Intl`, `Asia/Yerevan`, re-armed on each minute boundary). It stays hidden
  until JS fills it. On phones the place and clock take their own line, so
  nothing strands a "· © 2026".
- **Two side effects handled.** The pinned footer is always geometrically in
  the viewport. (1) `initDock()` now watches the zero-height `.foot-edge`
  marker at the footer's flow position, not `.foot`, or the phone bar would
  never show. (2) Tabbing into a still-covered footer link wouldn't scroll, so
  `initFoot()` jumps to the end on `focusin`.

Tests: the four footer tests used `scroll_into_view_if_needed()`, which is a
no-op on a pinned element. They now scroll to the end (`_uncover_footer`),
as a reader does, and rest the pointer off the new line. The first draft's
64px floor overflowed at 320px, caught by `test_collage_nav_icons`'s overflow
checks, hence the 16vw sizing. Two new tests cover the curtain's hit-testing
and the keyboard fix. Verified in both themes, both languages, at 375 and
1280, with and without reduced motion, with no console errors and no overflow.
**Follow-up 2026-09-27 (`feature/footer-glyph-hover`):** Igor found the
glyphs started turning too early, because hovering anywhere on the line set
them off. Each glyph now turns only on its own hover: a non-transforming
`.fspin` wrapper is the target and the SVG inside is `pointer-events:none`,
F1's pattern. Keyboard focus on the link still turns them all. The spacing
moved onto the wrappers, because a negative margin on a flex item shrank the
Y by 12px. Glyph positions measured identical to before.

**Merged to `main` 2026-09-27; not republished** (Igor: "don't republish"), so the live artifact still shows the old footer.

## Collage: Cascade photo replaces the 2100 screenshot (2026-09-30)

Igor asked for it (`feature/collage-cascade`). In the chess group's second
row, `chess-08-2100`, the blitz-result screenshot and the only frame in the
view that wasn't a photograph, is now `chess-09-cascade`: Igor on a bench at
the Cascade in Yerevan with a hand-lettered "Let's Play Chess" sign. It's cut
to 4:5 from a 3:4 source, taking 40px off the top so his hair isn't clipped.
The row is now 1:1 / 4:5 / 1:1, so the two squares' `sizes` hints went from
28vw to 36vw. The caption is "Blitz at the Cascade — anyone can sit down." /
«Блиц у Каскада — сесть может любой.» (the RU is a first pass). The old files
were removed and are still in git history. Provenance is in
`assets/collage/PLACEHOLDERS.md`. The 2100 fact is still on the page in its
usual places.

Checked at 1280 (all three frames in the row are 391px tall, no overflow) and
at 375 in RU, with no console errors. `pytest -k "collage or content"`:
148 passed and 1 known xfail. `test_lightbox_photo_reverts_to_grayscale_on_unhover`
failed once, catching the filter mid-transition, then passed 3/3 on its own.
It's a flake on the first (English) photo. **Not republished**, because the
footer hold from 2026-09-27 is still in place.

## Climbing — the engraved plate (2026-10-29, `feature/climb-engraving`)

Igor wanted "a bit more style": a drawn background, in the hand of the old
Lord of the Rings book illustrations, for climbing first (English and chess
to get their own later, one section at a time). Explored in this order, all
kept on branches for comparison, none merged:

- `feature/climb-ararat`, `-topo`, `-ridge`: Ararat from Yerevan as a pen
  drawing / a contour map / a single ridgeline. **Ararat was dropped by Igor:
  he coaches climbing, not mountaineering** — don't propose a mountain again.
- `feature/climb-cliff`: a pen-hatched crag in profile with a climber.
- A Claude Design canvas ("Vitnyr Climbing Illustrations",
  https://claude.ai/artifact/1bQcfzSB4HTSkcV6AsUQs8) with that crag plus five
  directions: guidebook topo, sumi-e brush, Victorian engraving,
  Fontainebleau stipple, training board. **Igor picked the engraving (#3).**

What shipped on this branch:

- **Placement.** A `<figure class="climb-art reveal" aria-hidden="true">`
  between the climbing `.specimens-group`'s `.sec__head` and its `.specs`, in
  a band of its own (never under copy), bled to the section edge like
  `.specs` (C12). Only the climbing group has it; English and chess are
  untouched.
- **The plate.** Ruled horizontal sky (the engraver's sky), a great roof
  from the right in diagonal engraving, a receding wall, a few valley lines,
  and a climber hanging off the lip at full stretch with a `--bg` halo so the
  figure reads cleanly over the ruling. Rope in `--ink-target`; one
  annotation, *crux* / *ключ*, in `--hand` / `--fg2` with a `--bg`
  `paint-order: stroke` halo. Two inks only, no gradients — shade is line
  weight and density.
- **Size.** `tools/engraving/engrave.py` (plus its `ink.py` helpers)
  generates the SVG; every weight class is one `<path>` of integer
  coordinates, so the plate is ~27 KB inline. The canvas version was ~300 KB
  of separate nodes. Regenerate rather than hand-edit the paths.
- **Motion.** Rides the existing reveal (no new JS): on `.is-in` the `<svg>`
  is wiped left-to-right with `clip-path: inset()` over `--t-draw` (2.2s, new
  token in `:root`) on `--e`, then the climber/rope and the label fade in.
  A per-line dashoffset draw was rejected: ~1,500 subpaths transitioning on a
  phone. `clip-path` is not the transform channel the reveal uses. Hidden
  state only under `html.js` + `prefers-reduced-motion: no-preference`; no-JS
  and reduce get the finished plate, and the failsafe sweep reaches it
  through `.reveal`.
- **Phone.** `preserveAspectRatio="xMidYMax slice"` crops to the lip and the
  climber; under 602px the odd sky lines (`.eng--alt`) drop out, because at
  ~0.55x the ruling closed into a grey wash, and the label is set larger in
  user units.
- `--hand`'s comment now names this second use.

Verified: Cream/Charcoal, EN/RU, 1280 and 390 (touch), reduced motion,
mid-wipe frames driven headlessly, no console errors, no horizontal overflow.

**Merged to `main` 2026-10-29; not republished** (Igor: "don't republish the artifact yet"), so the live artifact still lacks the plate.

## Chess — the Staunton plate (2026-10-29, `feature/chess-engraving`)

The climbing plate's sibling. Ten directions were drawn on a Claude Design
canvas ("Vitnyr Chess Illustrations",
https://claude.ai/artifact/1w1xnm7NBi8RnijoGDcBsG): Staunton engraving,
problem-book diagrams, Kotov's tree of analysis, Euler's knight's tour,
Hartwig's Bauhaus set, a Swiss poster, an Uccello perspective study, a
square-control stipple, Morphy's Opera Game scoresheet, a chess clock.
**Igor picked the Staunton engraving (#1).**

- **Placement.** Same as climbing: `<figure class="plate reveal">` between the
  chess group's `.sec__head` and `.specs`.
- **One set of rules.** `.climb-art` was renamed `.plate` (`plate__svg`,
  `plate__ink`, `plate__figure`, `plate__labels`, …) so both plates share the
  same CSS, wipe and phone rules; chess adds `.plate__move` (the knight's two
  jumps, `--ink-target`), `.plate__paper` (`--bg` fill under each piece so the
  ruled ground stops at its edge) and `.plate__dot` (the knight's eye).
- **The plate.** Queen, knight, king on a ruled ground, turned pieces engraved
  with meridians crowding to the shadow side and collar rings, cast shadows
  hatched to the left; the knight forks the other two. One label, *the fork* /
  *вилка*. Generated by `tools/engraving/staunton.py` (~32 KB inline).
- **Phone.** Pieces sit 170 units apart around the plate's centre so the
  `xMidYMax slice` crop at 360–390px keeps all three and the label.
- Asset URLs bumped to `?v=20261029b` (style.css changed again today).
- Verified: 1280 / 390 / 375 / 360, Cream and Charcoal, EN and RU, reduced
  motion, a mid-wipe frame, no-CSS fallback, the climbing plate after the
  rename, no console errors or overflow; full test suite.

## English — the lesson plate (2026-10-29, `feature/english-lesson`)

The third plate, so all three specimen groups now open on one. Ten directions
were drawn first on a Claude Design canvas ("Vitnyr English Illustrations",
https://claude.ai/artifact/EDa6CsPiqaQNhmgfoqwbHH): an engraved taproot,
tracing paper, a galley proof, a composing stick, a sentence diagram, a stuck
record, a geological fault, a desire path, a card index, a copybook. Igor
asked instead for **two people at a table, one writing while the other
explains or asks**, added as #11 on that canvas and built here.

- **Placement.** Same as the others: `<figure class="plate reveal">` between
  the English group's `.sec__head` and `.specs`.
- **The plate.** A side view of a lesson: ruled wall, window, books on the
  floor, two chairs, a table with a notebook and a cup. The student bends over
  the page writing *I am agree*, the *am* struck in `--ink-specimen`
  (`.plate__strike`); the coach, hand open, asks *a state or an action?* /
  *состояние или действие?* (the copula specimen's own explanation), a
  `--ink-target` arrow (`.plate__move`) running from the hand to the struck
  word. Generated by `tools/engraving/lesson.py` (~11 KB inline). The
  specimen line stays English in RU on purpose — it is the error itself.
- **One figure.** The two people are the climber's stroke figure, so the
  climber's classes were renamed `.climber*` → `.person*` (`person--torso`,
  `--thick`, `--leg`, `--thin`, `person__head`); climbing is unchanged.
- **Phone.** `.lab` grows 27 → 40 units under 602px, which would pull the
  words off their strike, so the written line is its own group
  (`.plate__note`): its `.lab--note` text holds 30 units and the group is
  scaled 1.4× about its own origin (an SVG-internal transform; the figure's
  reveal is opacity only). The question is centred at x=650 so the RU text
  fits the 360px crop.
- Asset URLs bumped to `?v=20261029c`.
- Verified: 1280 / 390 / 375 / 360, Cream and Charcoal, EN and RU, reduced
  motion, a mid-wipe frame, no-CSS fallback, the climbing plate after the
  rename, no console errors or overflow; full test suite.

## Climbing plate — the rope is clipped (2026-10-30, `feature/climb-rope`)

Igor: the rope trailed from the harness into empty air — either clip it to
bolts or make it a free solo. Clipped it: the page's grade is a 7c *redpoint*
(a roped lead), and a coach's plate shouldn't show a ropeless roof.

- **The line.** Harness → slack sag to the last draw on the roof (he's
  climbed past it) → two more draws back along the roof → one on the wall
  face → down off the plate to the belayer. Still `--ink-target`.
- **The draws.** Plain ink, being hardware: a dogbone (`.plate__draw`, with a
  thin `.plate__halo--draw` behind it against the hatching) and a carabiner
  ellipse (`.plate__biner`, `--bg` fill) the rope passes through. Bolts sit 3
  units above the interpolated `roof_lip`.
- Generated by `tools/engraving/engrave.py`; the rope is still the last rng
  call, so the rest of the plate is byte-identical. Asset URLs bumped to
  `?v=20261030a`.
- Verified: 1024 Cream, 375 Charcoal (the crop keeps the climber and the
  first draw, rope running off right), no console errors or overflow; full
  test suite (299 passed, the known xfail).

**Merged to `main` 2026-10-30; not republished** (Igor: "don't republish"),
so the live artifact still shows the old rope.

## The vignettes — six small engravings outside §03 (2026-10-30, `feature/vignettes`)

Igor wanted "here and there some nice small features" in the plates' style
for the rest of the page — engraving, not handwriting (his correction), about
six, drawing in once. Proposed on a private page first
(https://claude.ai/artifact/TmnvwkpU63fstB1gfyJPbu); Igor: build all six,
then he'll say what to remove.

- **The six.** Hero: a still life — books (biggest, English first), a
  Staunton knight on them, a coil of rope (`--ink-target`) and a chalk bag.
  §01: a runestone cut with the mark, beside the note on the name. §02: a
  chain under "pointed at the weakest link", one link worn and cracked in
  `--ink-specimen`. §04: a figure before a cheval glass, above "Which of these
  is you?". §05: the lesson plate's table with the coach seated and the
  chair opposite pulled out, under the free-trial lede. Footer: a chess
  clock at the end of the notes row — the reader's button up, their dial
  keeping Yerevan time (`initFootClock()` in main.js, same Intl zone as the
  small print), Igor's dial stopped with its hands baked into the SVG.
- **Left alone on purpose:** §03 (has the plates), the testimonials (real
  people's words), the photo view, and mountains (Ararat was dropped).
- **Generator.** `tools/engraving/vignettes.py NAME` — the plates' helpers
  and weight classes, no labels. ~130 KB inline for all six (the chain is
  the heaviest at ~40 KB; thin it first if weight matters).
- **CSS.** The plates' engraving-weight and `.person` rules now also match
  `.vig`; `.vig` block after the plates. Sized by height, the SVG's aspect
  gives the width; every placement is grid/flex/margin. Hero: a third
  column in `.hero__foot` ≥900px. §01: the two notes and the stone are
  wrapped in `.origin__coda` (same 1.05fr/1fr split as `.origin__body`).
  Chain: `preserveAspectRatio="xMidYMid slice"`, weak link centred so phones
  crop to it. Footer: `.foot__row` wraps `.foot__notes` + the clock; the
  first try put the clock above the line and made the footer taller than
  the viewport, which breaks the curtain — the notes row costs ~35px and
  still fits at 1280×800.
- **Motion.** Five are `.reveal`s with the plates' clip-path wipe. The clock
  is not: the pinned footer is geometrically on screen from load, so a wipe
  would fire unseen — the curtain is its reveal. Reduced motion: finished
  drawings, second hand hidden, dial steps once a minute. No JS: all six
  drawn, the running dial at 12:00.
- Asset URLs bumped to `?v=20261030b`.
- Verified: 1280 Cream EN and 375 (touch) Charcoal RU, every vignette after
  its reveal with real frames, the footer fitting the viewport at both,
  reduced motion and no-JS headless, no console errors, no overflow.

**Merged to `main` 2026-10-30; not republished**, so the live artifact still
lacks the vignettes (and the clipped rope before them).

## Hero still life — climbing shoes for the chalk bag (2026-10-30, `feature/vignette-shoes`)

Igor couldn't tell what the chalk bag was: with its drawstring hidden it read
as a can or a box. It is now a pair of downturned climbing shoes, toe to the
rope: dense-hatched rubber rand, toe cap and heel cup, and each velcro strap
in the specimen ink, at Igor's request for "a tiny bit of amber". The far
shoe is clipped by the near one's silhouette (hatch and outline both), since
the plate layers can't occlude each other. To make room the canvas is 600
wide instead of 560, and the coil is smaller, moved left, with no tail.
Asset URLs bumped to `?v=20261030c`. Verified at 1280 (Cream EN, Charcoal
RU) and 375 touch (both), reduced motion, no console errors or overflow;
299 passed + the known xfail.

**Merged to `main` 2026-10-30; not republished.**

## Discipline pages — home plus `/english/`, `/chess/`, `/climbing/` (2026-10-31, `feature/discipline-pages`)

Igor's brief: the home page is the hero, then the method, then the mark,
centred, sending people to a page per discipline; the copy re-cut in both
languages so each page carries the weight the single page did. The work
order, with an "as built" note per stage and the questions still open, is
`DISCIPLINE-PAGES-PLAN.md`. In short:

- **Stage 1, home.** Hero → method → the mark with three doors. The method's
  examples are sorted under a label per discipline that links to that page's
  `#method`. The mark's strokes and the doors are links; nothing is committed
  on home any more, so the mark rests with all three strokes lit.
- **Stages 2–4, the pages.** One skeleton: hero (own H1, credentials, a free
  trial CTA, a photo) → specimens → method (core sentence + that discipline's
  line) → who-rows (re-cut per discipline, own Telegram prefills) → sessions
  → bridge (the one line naming the other two) → contact. Only `/english/`
  has testimonials; chess and climbing carry a `PLACEHOLDER` comment until
  real quotes exist. RU fixes made on the way are listed per stage in the plan.
- **Stage 5, Google and old links.** Sitemap of eight URLs; per-page share
  cards (`share-card.html?page=`); the edge function's canonical, og:url and
  RU card follow the request path; the home page's `<head>` redirects old
  `#chess` / `#specimen-chess-tilt`-style links to their page before first
  paint, and a cold-loaded specimen permalink on a discipline page now lands
  on the specimen and focuses it (`initSpecimenPermalinks`).
- **Stage 6.** The "See me at work" door into the photos view is back on
  home, under the doors (Stage 1 had dropped it with §03, which left the view
  reachable only from the masthead icons and broke 45 tests). Tests: the
  `open_site` fixture takes `path=`; specimen and who-row tests moved to the
  pages; the commit/readout tests became door and redirect tests;
  `tests/test_pages.py` covers each page's head, share card, JSON-LD,
  sitemap, masthead, bridge and "the rule". Cross-document View Transitions
  (see below). CLAUDE.md updated (four pages, live hosting, the superseded
  one-file rule).

The pages are generated once from the home page's markup by a scratch
script and then committed as plain HTML; from here on each `index.html` is
its own source, and a shared-shell change (masthead, footer, contact) has to
be copied to all four by hand.

Verified: all four pages at 1280 (Cream EN, Charcoal RU) and 375 touch
(Charcoal EN, Cream RU) under reduced motion, no overflow, no hidden reveals,
no console errors; specimen landing measured with motion on and off at both
widths; `build.sh` produces `dist/` with the three folders. Suite: 331 passed
+ the known xfail (`specimen-register`), in about 7½ minutes.

**Not merged, not pushed, artifact not republished** (Igor decides on the
artifact; see the plan's Stage 6).

## SITE-PLAN stages 1–5 (2026-11-20, merged the same day)

Igor asked to build the whole of `SITE-PLAN.md` without merging, saw the
result as a separate preview artifact, and approved it all ("i love
everything for now"). Built on stacked branches, one commit per step; each
commit message says what changed, which pages, which cache keys, and which
tests changed deliberately and why.

- **Stage 1 `feature/s1-clean-up`:** hero portrait merged in (C1); chess hero
  loses "procrastination device" (B1); English specimens open with the one
  the plate draws (B2); footer readings link to their pages (B3); LinkedIn
  note on chess/climbing (B4); five-photo strip in "See me at work" (C2);
  theme follows the OS until the reader picks (C7, applied from the main
  checkout's uncommitted `feature/theme-follows-system` work; 404 too);
  sport-specific "who" card titles + prefills (B5); English shows six
  reviews (C6). 353 passed.
- **Stage 2 `feature/s2-frame`:** session photos fill the width (C3); the
  three icons are discipline links on every page, "Photos" a text link,
  `data-collage-link` openers cross-fade while the band stays the morphing
  door (C4); the phone masthead is two rows on a grid + subgrid, 194 → 140px
  at 375, caption always visible, 44px targets kept (C5); "what happens
  next" strip (E1); "not ready for a lesson?" lines with discipline-naming
  prefills (E3). 374 passed.
- **Stage 3 `feature/s3-first-impression`:** headline option A (D1); home
  reordered as a doorway, method cut to its five names (D2); discipline hero
  photos frameless and larger on tall screens only (D4, measured against the
  fold at 11 viewport sizes). The gallery-prefetch test now allows the
  strip's five images. 374 passed.
- **Stage 4 `feature/s4-signature`:** "Test your ear" (F1); Lichess rating
  check, tests via `page.route` only (F2); Russian source under each English
  mistake (F4). 398 passed.
- **Stage 5 `feature/s5-speed`:** footer/masthead drift tests (G1); `build.sh`
  minifies the `dist/` CSS/JS (G2: 190→68 KB CSS, 127→45 KB JS); GSAP/Lenis
  self-hosted (G3); fonts self-hosted, Latin + Cyrillic woff2 with Google's
  own unicode-range (G4). Every G step was compared pixel by pixel against
  the previous state (4 pages × EN/RU × 375/1280 + charcoal, fixed clock,
  reduced motion): identical within the ≤20px noise two identical runs show.
  408 passed (one first run had two timing flakes in
  `test_collage_view_switcher`; green on rerun).

Held for Igor: E2 (Lichess blitz shows 1998 today, peak 2105, so linking the
"2100" would raise a question), E4 (needs URLs; `.mark` is invisible inside
the quotes). Caveat: F2's data source, Lichess `rating-history`, answered
`[]` for every user from the build machine on 2026-11-20. Open: G5
Lighthouse, I1 accessibility/Safari, I2 jury pass.

Deployed 2026-11-20 (main 1c56b70): the live pages load the new build
(minified style.css, self-hosted fonts and scripts, no console errors).
Cloudflare Web Analytics' beacon (static.cloudflareinsights.com) is on every
page, so SITE-PLAN A1 is on: visitor numbers start from 2026-11-20. It is
added at the edge, not in the repo, so the local "no third parties" test
doesn't see it.

## Notes — Igor's LinkedIn posts as `/notes/` (2026-11-20, `feature/notes`)

Igor asked for a page that keeps his LinkedIn posts on the site to bring in
more readers. This is SITE-PLAN.md's **H4, the library of mistakes** (its
open question N11 answered by the request), built off `main` in its own
worktree so `feature/s1-clean-up` and the uncommitted
`feature/theme-follows-system` were never touched. `NOTES-PLAN.md` holds
the brainstorm, the ambitious v1, the cold-eyes table that cut it down
(no cards, no carousel images, no text-to-speech, no feed embed, no
filters, no masthead item yet), the v2 that was built, the checklist for
adding the next note, and the questions only Igor can answer.

- **`/notes/`** — a ledger of corrected proofs: one hairline row per note,
  each carrying its own correction in mono (amber mistake, green fix, the
  sanctioned `.mark--specimen` / `.mark--target` exception), then a
  "follow on LinkedIn" line and the English contact section.
- **`/notes/au/`** ("Two letters, one sound") and
  **`/notes/noun-verb-stress/`** ("The weight of stress"): hero with a
  typeset figure in the photo slot (hairline Scrabble tiles where the green
  `ɔː` spans the two amber letters' columns; the stressed syllable set
  large so the type's weight is the stress), the correction as a
  `.line-spec` pair outside `#specimen` (so the specimen reveal leaves it
  showing), the word list as a real `<table>`, why Russian pulls it there,
  practice sentences, a pager, contact. Lists align to `.sec__head`'s own
  two columns at ≥900px (Russian/noun under the heading, English/verb under
  the lede); the table's last column is 45.5%, which is that split's share
  from 900px to `--maxw`.
- **Shell:** masthead, contact and footer are the English page's own blocks
  (generated once by a scratch script, then committed as plain HTML, the
  same way the discipline pages were). No discipline is `aria-current`;
  each page has its own section links.
- **CSS:** one block appended to `style.css`; only the notes pages load the
  new key (`?v=20261120n`). The four existing pages use none of the new
  selectors, so their heads (and cache keys) are unchanged. The English
  page's link into the notes reuses `.bridge__link`, so it needs no new CSS.
- **Head / sharing:** own title, `data-head-ru`, description, hreflang trio,
  og/twitter, JSON-LD (`CollectionPage` + `ItemList`; `Article` with
  `author → #igor`). Six share cards (`share-card.html?page=notes|note-au|
  note-noun-verb-stress`, EN and RU — the edge middleware swaps `.png` for
  `-ru.png`); a note's card carries its correction. The `english` selector
  in `share-card.html` became `~=` so its facts line can be shared; the
  English card re-exports identically.
- **Deploy:** `build.sh` copies `notes/`; `sitemap.xml` lists the three
  pages in both languages.
- **Content:** the Russian is Igor's posts, lightly cleaned (из-за, и т. д.,
  всё); the English is a translation marked as a draft. The `au` practice
  sentences are drafts (not in his post); one stress action sentence was
  hidden on the screenshot and is a stand-in. Kelly & Bock (1988) checked:
  *Stress in time*, JEP: HPP 14(3), 389–403. The "по-русски" column of his
  register slide was unreadable and is left out. The posts' own URLs and
  the stress post's exact date are pending (the source line links to his
  LinkedIn activity page and says "November 2026").
- **Tests:** `tests/test_notes.py` discovers note folders on disk and fails
  if one is missing from the ledger, the JSON-LD list, the sitemap, the
  build or the share cards, or lacks its own head in both languages; also
  masthead/footer drift against `/english/`, section-link targets, Telegram
  prefills naming English, the correction showing both lines, phone width
  in RU dark, and no-JS reading. `test_pages.py`'s sitemap test was renamed
  `test_sitemap_lists_every_page_in_two_languages` and now expects the notes
  — a deliberate change to what it protects.

Verified: all three pages at 1280 (Cream EN, Charcoal RU) and at 375 and
320 touch (Charcoal RU, Cream EN), reduced motion, JS off; no console
errors, no overflow, no hidden reveals; in the browser, the language switch
(title, canonical, Telegram prefill, hero replay), section jumps with the
active underline, and the dock. Suite: 357 passed + the known xfail;
`test_hero_foot_is_visible_at_rest_without_scrolling` failed at 800/1080
in the full run (opacity 0.93 vs 0.95, read 400ms after load while the
reveal fades over 0.9s). It passes on this branch alone and fails the same
way on untouched `main`, so it is a pre-existing timing flake on the home
page, not this change.

A dry-run merge into `feature/s1-clean-up`'s committed state is clean. When
that branch's masthead/footer changes land, copy them into the three notes
pages too; the drift test fails until they match.

**Not merged, not pushed, artifact not republished** — waiting on Igor
(NOTES-PLAN.md §8).

## Notes, stage N1: the new shell, a generator, the Notes link (2026-11-20, `feature/notes-v2`)

`main` moved to SITE-PLAN stages 1–5 while the notes were being built, and
the three notes pages fell a version behind (CDN fonts and scripts, no
"Photos", no "What happens next"). `NOTES-COUNCIL.md` is the review that
followed; this is its stage N1 plus K8, after Igor's answers.

- **Branch.** `feature/notes-v2` is cut from `main` `de3bfd6`, with the four
  `feature/notes` commits replayed on top (only BUILD-NOTES conflicted; both
  entries kept). The first `feature/notes` is left as it was.
- **K2, the generator.** `tools/notes/`: `build.py` (pages, ledger, pagers,
  sitemap block with `<lastmod>`, the share card's notes block),
  `lib.py` (frame and pieces), one module per note (`au.py`,
  `noun_verb_stress.py`), `export_cards.py` (PNGs, its own local server).
  The masthead, contact section, footer, dock, stylesheet and scripts are
  cut from `english/index.html` on every run, so the notes can't drift; a
  new test re-runs the generator on a copy and fails if any output is stale.
  The pager is now one link, to the next note down the ledger (the oldest
  wraps to the newest).
- **K1** comes free with K2: self-hosted fonts and scripts, current cache
  keys, "Photos", "What happens next". The contact block keeps no
  voice-message step on a note (Igor said no to K5).
- **K3:** "mispronounce au" (not "the au cluster"); an accent footnote under
  the au table (British /ɔː/, many Americans /ɑː/; a draft); "CONflict and
  conFLICT" instead of a bare reference to an earlier post; "trial lesson"
  no longer twice in a row.
- **K4:** a by-line under each note's standfirst: "Igor Shatsev, English
  coach · C2 · IELTS 9 · 10 years · 100+ one-on-one clients" (`.note-byline`).
- **K8:** "Notes" in every footer (after "Photos") and in the masthead
  (after "Photos") from 1240px: measured, a discipline page's masthead wraps
  to a second row with it up to 1220px. On a notes page it carries
  `aria-current="page"`. `style.css` key bumped to `20261121n` on all pages.
- **Share card:** which blocks show is now decided by its script
  (`note-*` matches every note), so a new note needs no CSS there. The
  re-exported PNGs differed from the committed ones only by anti-aliasing
  (mean 0.01/255), so the committed PNGs were kept.
- `tools/notes/RECORDINGS.md` lists what Igor records for K6.

Merged to main and pushed 2026-12-04; artifact republished.

## Notes, K7 preview: the three English specimens as notes (2026-11-20, `feature/notes-specimens`)

Igor on NOTES-COUNCIL C5: "show me how it looks and then we'll decide". So
this is a preview branch on top of `feature/notes-v2`, not for merging until
he says so.

- Three notes, generated like the others (`tools/notes/agree.py`,
  `feel.py`, `could_you.py`), first in the ledger, the same order as the
  English page: `/notes/agree/` "A state or an action?", `/notes/feel/`
  "Nothing to add.", `/notes/could-you/` "Please isn't enough."
- Each standfirst reuses its specimen's approved explanation; the forms,
  look-alikes, practice lines and Russian are drafts for Igor. Each has a
  new hero figure, `.ladder`: one sentence per row, from the Russian through
  the habit to the English, with the culprit and the fix in the same inks
  as `.note-spec`.
- The slugs leave out the word each specimen hides until asked ("am",
  "myself", "please"; W1, J6(b)), because each specimen on `/english/` now
  links to its note ("The full note", reusing `.bridge__link`).
- Not all notes started on LinkedIn any more, so the index's "Each one
  starts as a post on LinkedIn" now appears only while that is true (the
  generator checks), and these notes show a date without a LinkedIn link.
- Found while writing `feel`: the English page explains "I feel myself" as a
  Russian "reflexive ending built into the verb". чувствую себя uses a
  separate reflexive word (себя), not an ending (that would be -ся). The note
  says "reflexive word"; the English page's sentence is Igor's approved copy
  and is left for him.

Merged to main and pushed 2026-12-04; artifact republished.

## Notes merged: two specimen notes in, "I am agree" parked (2026-11-20)

After the preview Igor said: "for now let's put i'm agree back to where it
was. i'll decide later. after the reverse. merge the rest of the changes".

- `/notes/agree/` is out: `tools/notes/agree.py`, its page, its share cards
  and `/english/`'s "The full note" link under "I am agree" are removed, so
  that specimen is back to how it was before K7. The whole note is kept on
  `feature/notes-agree` (`c4e6e17`); bringing it back is a revert of this
  removal commit.
- The rest went to `main`: stage N1 (generator in `tools/notes/`, shell
  re-synced), K8 (Notes link in the footers and the desktop masthead from
  1240px), and `/notes/feel/` and `/notes/could-you/` with their links on
  `/english/`. The ledger now lists four notes.
- Still open for Igor: the notes' practice lines and Russian (not yet
  line-edited), the post URLs (Q5), the stress post's date (Q6), conSOLE
  (Q7), "95%" (Q2), the recordings (K6), and the English page's "reflexive
  ending" wording.

## 2100 as a peak, and a clean-up (2026-11-21, `feature/peak-and-cleanup`)

Igor: "let's make it 2100 rating peak. to not confuse people. even if i go
1950-2100. clean up everything we don't need including comments and
whatever is necessary."

**The rating (E2).** Lichess showed blitz 1998, peak 2105, so a bare "2100"
linked to the profile would have raised a question. Now:
- Home's chess door: "Peak rating 2100 · 30 students to 1800+" / "Пик
  рейтинга 2100 · 30 учеников до 1800+", with non-breaking spaces inside
  each fact so a phone breaks only at the dot (Russian at 375 takes two
  lines, like the climbing door already did).
- The chess hero's credential is a link to `lichess.org/@/yngvibrychenka`
  (new tab): "2100 / peak rating" ("пик рейтинга"), the number underlined
  in `--rule` like `.lede__link`, "on Lichess" for screen readers only.
  "peak rating on Lichess" as the visible label wrapped the credentials row
  at 1280 and pushed the trial button down, so it stays short; measured,
  the row and the CTA sit exactly where they did at 900-1440 in both
  languages.
- Both pages' meta descriptions, the chess share cards (re-exported) and
  the chess page's Person `sameAs`.
- CLAUDE.md's confirmed-facts line now says "2100 peak rating".

**Dead code.** The home mark's script still carried the retired readout
panel (commit, marker, reading values, the specimen switch, the spark):
`initOrigin()` is now only what runs (hover/focus preview of a stroke and
its door, the sigils, the one-time idle hint). 82 CSS rules that could
match nothing went with it (the readout `.reading*`/`.origin__panel*`, the
old specimen switch, `.mech__case*`, `.collage__wait`, `.footmark-top`,
`.vig--mirror`, `.vig__coil`, the spark and glow keyframes), plus two
unused `D` durations (`follow`, `correct`). Found by scanning every class
in `style.css` against the class attributes and JS strings of all pages.

**Comments.** About 60% of `style.css`'s comments and half of `main.js`'s
were change history (dates, stage codes, what used to be there). Every
comment block was read and either cut, or kept and shortened to the why;
guard rails (the transform channel, the wordmark, `[hidden]`, the Chrome
clip-rect quirk, the Lenis wheel fix) stay. style.css 211 KB -> 131 KB,
main.js 126 KB -> 88 KB; HTML comments likewise (they ship to visitors).

**Files.** Removed, all in git history: the finished work orders
(`JURY-PASS-II.md`, `DESIGN-PASS-III.md`, `TRIFECTA-B-DOSSIERS.md`,
`TRIFECTA-D-NAVIGATOR.md`, `DISCIPLINE-PAGES-PLAN.md`,
`FINISHING-TOUCHES.md`, `NOTES-PLAN.md`, `NOTES-COUNCIL.md`),
`Claude outputs/` (intermediate photo edits) and
`assets/collage/PLACEHOLDERS.md` (provenance of stand-ins long gone).
`SITE-PLAN.md` is cut to what's open, with the notes' open questions folded
in (NQ1-NQ10) and the notes checklist under H4. CLAUDE.md rewritten to
describe the site as it is, every decision kept.

**Checked.** Full-page screenshots of all four pages and two notes (EN/RU,
375/1280, cream and charcoal at 1280) against `main` before the change,
with a fixed clock: the only differences are the rating lines, plus Russian
phones: the chess door's facts now take two lines. A second run of the old
`main` against itself shows the same 28px flicker at the bottom of
`english-en-1280-light`, so that one is noise.

## Footer: the three readings out (2026-11-21, `feature/footer-clean`)

Igor, with a screenshot of the readings row: "can we remove this and adjust
the website and the footer so it looks clean and pretty."

- **Removed:** the `<dl class="foot__notes">` under "Your move." (*Your turn
  to speak.* / *1… The board is waiting.* / *The next grade.*, and the RU
  first pass that was never confirmed), on all four pages and the notes, with
  its CSS (`.foot__notes`, `.foot__note`, `.foot__nota`, `.foot__link`,
  `.foot__text`) and B3's test that each reading links to its page. The
  masthead's three icons remain the way into each discipline from anywhere.
- **What's left:** "Your move." at the top; at the bottom, `.foot__end`: the
  engraved chess clock right-aligned, standing on one full-width `--rule`
  that is now the colophon's `border-top`, then the colophon. The clock is
  slightly smaller (72-96px on phones, 96-124px wide) now that it stands
  alone. The reader's dial still keeps Yerevan time.
- **Phones:** the curtain was `min(86svh, 780px)` everywhere; with only the
  line and the colophon in it, a phone showed ~360px of empty ground. Below
  720px it is `min(64svh, 540px)`; desktop keeps its height.
- **Test:** `test_footer_clock_stands_on_the_colophon_rule` (four pages, 375
  and 1280): no readings, clock bottom on the rule, right edges aligned, no
  overflow.

## Masthead: the section numerals out (2026-11-21, `feature/masthead-numerals-out`)

Igor, with a screenshot of "01 02 03 ↶ напишите мне": since the site grew
into separate pages, is the 1-5 navigation needed, or is it redundant and
taking space? Then: "figure out how to remove them keeping everything neat
and tidy and beautiful."

- **Why they went:** they were built on 2026-09-19 as the one-page site's
  table of contents. Since the split (2026-11-20) the masthead's job is
  moving between pages, and the numerals were a second menu in the same
  bar: bare numbers whose names only a screen reader heard, never shown on
  phones, their "you are here" already done by the progress hairline, and
  their one useful jump (to `#contact`) already "message me".
- **Removed:** the numerals and their rule on all four pages and every
  note (`tools/notes` no longer takes a `nav` list; a note's contact
  number now counts the body's own section labels), `initSectionNav()`,
  `.tool.is-active`, and the hint's two placements (above the row below
  1100px, fading on scroll; beside the last numeral above). The section
  labels in the pages (01-05) stay: they number the content.
- **"message me" now:** the last item in the row after its own rule, in
  line, always visible from 900px (hidden below with its rule, as before).
  The arrow went with the numeral it pointed at. The tilt now turns on the
  note's centre, so it sits on the row's centre line, and it is set flush
  right inside a box reserving the Russian width, so the language switch
  moves nothing and either language ends on the margin.
- **Room given back:** the row is the same on every page now. Photos joins
  at 980px (was 1140) and Notes at 1080px (was 1240), each where the row
  still leaves the mark ~55px of air; on main the discipline pages had
  27-33px at those steps.
- **Tests:** `test_desktop_row_is_one_line_with_air_before_the_mark` (900,
  980, 1080, both languages) and `test_message_me_closes_the_row_on_the_margin`
  are new; the DP7 jump test now drives "message me" and the scroll cue;
  the seam test no longer strips a per-page numerals block. The cursor
  test's `a[href="#origin"]`.first had been hovering the 01 numeral, not
  the scroll cue its comment named (the cue is still rising at that
  moment, so a hover aimed at it misses); it now hovers "message me".

## Masthead: "Coaching" becomes a heading over the icons (2026-11-23, `feature/coaching-caption`)

Igor: the caption "hangs there but it's not clickable"; make it clear it
leads to the three symbols. Two reasons it read as a link: it was set
exactly like "Photos" and "Notes" (same size, ink and capitals, in one
line), and it shared their group at one spacing, so it seemed to caption
them too. Tried and dropped: a hairline box round the icons (a segmented
control; too heavy for this bar), a dash from the caption into the icons
(too timid), and the name swap alone inline (no help at rest).

- **From 603px** the caption is a small heading (11px, tracked) above the
  three icons, on a hairline bracket exactly their width. It is absolutely
  placed in the nav group, so the icons keep the row's centre line and the
  masthead's height is unchanged (the heading sits in its top padding; on a
  coarse pointer it tucks into the icons' 10px padding). Width comes from
  `--icon` (32px fine, 44px coarse).
- **Pointing at or tabbing to an icon** closes the bracket onto it (its
  margins move, never a transform) and the heading crossfades to that
  icon's name; leaving brings back "Coaching". Pure CSS on `:has()`;
  without it the heading just stays "Coaching". Pointing at the heading
  lifts all three icons. The swapped names are `aria-hidden` (each icon
  keeps its `.vh` name); the icons' `title` tooltips went, since the
  heading now names them. Reduced motion: no fades.
- **Phones (≤602px)** keep the caption inline in row 2 as before; the
  swapped names are `display: none` there.
- **Room:** the row is ~120px narrower, so Photos now joins at 900px with
  "message me" (was 980) and Notes at 940px (was 1080). Photos stands off
  the icons by the cluster gap, not their 10px.
- **Tests:** caption tests read `.tools__name.is-rest`; the title assertion
  became "no title"; breakpoint tests moved to 900/940; new tests cover the
  heading's placement over exactly the three icons (603/900/1280, both
  languages), the hover swap and bracket, keyboard focus, aria-hidden, and
  the phone keeping its inline caption.

### 2027-01-01: on a phone each icon has its name (`feature/header-names`)

The heading names an icon only under a pointer or the Tab key. A finger has
neither, so on a phone the book, the board and the carabiner went unnamed.
Up to 680px the heading gives its room to the names: "English", "Chess" and
"Climbing" under the icons, "Notes" on the same line. From 681px nothing changes.

- CSS only: the names are the icons' own `.vh` spans, brought into sight.
- The bar keeps its height (120px), so `--head` is the same number.
- The columns are the Russian words' widths in `em`, 12px (11 under 360px), so
  a switch of language in place moves no icon.
- An absolute line placed with `grid-column: 1` runs to the container's edge:
  for such a child the missing end means the padding edge. It has to be `1 / 2`.

## Discipline pages: the closing "bridge" removed (2026-11-23, `feature/bridge-out`)

Igor: the bridge ("I coach chess and climbing the same way…" plus two
links) was redundant with the masthead's icons, which are always on screen,
and with the home page, which already presents all three. It also sat
between the reviews/photos and "How to start", sending readers away just
before the ask. Removed from all three pages; each now ends last section →
hairline → contact, the same seam as every other section break.

- `.bridge` and `.bridge__line` deleted. The link style it shared with the
  English page's notes links ("The full note", "More mistakes…") lives on as
  `.more-link` / `.more-links`; `.bridge__link--climbing` (only the bridge
  used the green variant) is gone.
- Tests: the "only the bridge names the other disciplines" rule now has no
  exception besides the contact channels; a new test checks each page's
  contact follows a section with no cross-discipline link in `main`.
- CLAUDE.md's positioning rule updated to match.

## Chess page: "Is your rating actually stuck?" removed (2026-11-23, `feature/rating-out`)

Igor asked to remove the Lichess rating check (F2) and leave the page clean.
The chess page now runs mistakes (#specimen) → hairline → "02 How I coach
chess", the same seam as every section break.

- Gone: the section in `chess/index.html`, its CSS block, `initRatingCheck()`
  and the `draw` entry in main.js's `D` table (only the rating line used it),
  the F2 tests in `tests/test_signature.py`, SITE-PLAN's "F2 follow-up"
  item and the rating check in I1, and the mention in CLAUDE.md.
- The hero's "Your rating has stalled." and the who-row about a flat rating
  stay: they are copy, not the tool.
- Per Igor: the test suite was not run for this change, and the live
  artifact was not republished.

## Specimens: mistake and fix both shown, no reveal (2026-11-23, `feature/specimens-open`)

Igor reversed his own 2026-09-07 request (J6): the "Show the common mistake"
button is gone on all three pages. Each card now shows the mistake (amber,
first), then on the English page its Russian source, then the fix (green),
at rest, with or without JS. Reasons: the mistake is what the reader
recognises themselves in; the label and the explanation beside each card
already named it, so the click revealed nothing; and a "guess the fix"
quiz would be empty without a board or position.

- Gone: `initSpecimenReveal()` and its CSS (`.spec__prompt*`,
  `.line-spec[hidden]`, the `html.js` source indent). The markup was
  already mistake-first, so nothing in the pages had to move.
- The J6(b) "spoiler" guard and its known xfail (`specimen-register` naming
  "please") are gone: with the mistake on screen there is nothing to spoil.
- Tests updated to the open layout (both lines visible, mistake before fix,
  the Russian source always shown); per Igor they were not run, and the
  live artifact was not republished.

## Discipline pages: "How sessions run" removed (2026-11-23, `feature/sessions-out`)

Igor asked whether the contact section already said enough to make a whole
"How sessions run" section redundant. It did: the trial ("30 minutes, free,
no strings attached") was on each page five times, and "online or in
Yerevan" twice. Removed on English, Chess and Climbing; what was only there
moved:

- Format and place go into the contact text, which now says them once
  (chess: 60 minutes, one-on-one or in a group, Lichess or Chess.com plus a
  call, or in Yerevan).
- Who it's for ("under 1800", "under 7a", "mistakes that became habits")
  is the lede under "Which of these is you?".
- The concrete line becomes the method's last paragraph: chess's two or
  three games against 5,000+ patterns, climbing's tendon line, English's
  "built around your goals".
- The two photos close the method section.

Contact is now §04, so a discipline page runs 01-04. The `.facts` CSS went
with the section. Tests edited (numbering 5 -> 4) but not run, and the
artifact not republished, both on Igor's instruction.

## Photos view: lag and overlapping text on open (2026-11-23, `feature/polish-phone-hero`)

Igor: clicking Photos lagged, with text overlapping for about two seconds.
Two causes, both in the route's View Transition:

- **A fade inside a fade.** The open runs inside a View Transition, and the
  view's own `opacity` transition (0.6s) ran inside it. The transition's
  "new" picture is live, so for most of the open it showed a half-transparent
  view with the home page's hero, portrait and masthead showing through.
  Fix: main.js sets `html.vt-route` for the transition's length, and
  `html.js.vt-route .view { transition: none; }`. Without a transition (old
  browsers, reduced motion) the view still fades itself.
- **The browser's crossfade.** The default root animation shows old and new
  at once (plus-lighter), so two full screens of text share the middle
  frames; page-to-page moves had it too. Now a fade-through over `--bg`:
  old out over the first 35% of `--t`, new in over the rest, one curve.

Also: the photos (which ship as `data-src` so a page load doesn't fetch
them) are promoted on hover, focus or touch of any way into the view, so
they are downloading before the click. Measuring tip: the preview pane
throttles requestAnimationFrame when it isn't being captured, so frame gaps
there are not real; the overlap shows in a screenshot taken right after the
click. The "Page already revealed" console errors after a cross-page click
come from the pane too (seen on main before this change; no site code
touches page-reveal).

Same branch, earlier: the home intro line no longer promises "how sessions
run"; the method's five rows lost their 01-05 numbers (the section label
carries the page's numbering); on phones the home hero puts the pitch and
"Choose a discipline" before the portrait, and the contact bar shows
whenever the hero's own CTA is off screen (home has none, so from the
start). Tests not run, artifact not republished (Igor's instruction).

## Discipline pages: the method as a row of cards (2026-11-23, `feature/method-swipe`)

Igor found the method section the heaviest part of a discipline page (about
3 screens) and asked for it smaller, sideways and swipeable. The five
explanations were word for word the same on all three pages; only the
one-line example under each differed. So each step is now a card: its name,
the principle in a sentence (the first sentence of the old explanation;
load management keeps both halves, interleaving its second sentence, worded
"decide what applies" since "which one" lost its antecedent), and the
page's own example. The fold, its JS (`initMechanismFold`) and its CSS are
gone. The lede's "I combine neuroscience…" paragraph went too: home says it.

- From 1100px the five cards sit side by side; below that the row scrolls
  sideways with native scroll and scroll-snap, the next card peeking in.
  Nothing on the transform channel; the reveal is on the whole row, because
  per-card reveals would never fire for cards clipped off to the side.
- `initMethodCards()` gives the row `tabindex="0"` only while it actually
  overflows, so a wide screen has no dead tab stop. The row is labelled by
  the section label's span (`#method-label`), which already switches
  language.
- Section height at 1280x800 went from 3.1 to 2.8 screens and on a phone
  from 3.1 to 2.25; what is left is mostly the photo pair at the end
  (729px on desktop), which Igor has not decided on yet.

Tests: the accordion layout test is replaced by two card-row tests; not run
(Igor's instruction), artifact not republished.

## Discipline pages: the method's intro text removed (2026-11-24, `feature/method-lede-out`)

Igor: keep the "Deliberate practice…" headline and the chain, drop the text
under it, to make the pages shorter. The method now runs label, headline,
chain, the five cards, the photos. Gone with it (his call, both languages):
the "Exposure / More games / Mileage doesn't build skill" loop paragraph and
each page's closing line (English "Every course is built around your
goals…", chess "In a session we go through two or three of your recent
games…", climbing's overtraining/tendon line). The 5,000+ pattern bank still
shows in the chess hero's credentials. No CSS or JS change. Tests not run,
artifact not republished.

## Who section tidied; the English quiz loses "ear" and its two note sentences (2026-11-24, `feature/who-tidy`)

- "Which of these is you?" on all three pages: the line under the headline
  is plain weight (it was the site's only bold grey body text), and every
  row's hairline now runs the section's full width like the top rule. The
  resting vertical bar at each row's left is gone; it shows, green, only on
  the picked row (`left: calc(var(--gut) - 14px)`).
- The English quiz: label "Test yourself" / "Проверьте себя", button
  "Check my answers", result and Telegram text without "ear". "I am agree"
  and "I feel myself good today" repeated the page's specimens and Igor's
  notes, so they became "Can you tell me where is the station?" (question
  word order inside a statement) and "I'll call you when I will arrive."
  (future after "when"). Both are my picks of common Russian-speaker
  errors; Igor to confirm he hears them. Class names (`.ear*`) unchanged.

Tests: wording in test_signature comments updated; not run (Igor's
instruction). Artifact not republished.

## Full test run after the no-tests stretch (2026-11-24, `fix/tests-catch-up`)

First full run since d8e73f7: 451 passed, 7 failed. Fixed:
- Notes were stale after the main.js cache-key bump (regenerated; the bump
  must always be followed by `tools/notes/build.py`).
- Three tests still asserted decisions Igor has since reversed: the phone
  portrait on the first screen (now after the pitch, dce5005), the who
  rows' resting mark (now only on pick), and "no lede under Which of these
  is you?" (aecf188 added the who-it's-for line; now plain weight).
- `test_switcher_hides_below_400px_rather_than_crowd` was a real focus
  race, not just a flaky test: on a cold `/#collage` the browser's
  scroll-to-fragment sometimes focuses the view after main.js has already
  re-asserted the heading (1 in 5 widths on f02d78c, 3 in 5 on main). The
  view now hands its own focus back to the heading for its first 3 s.
Then 458 passed.

## Contact: the "What happens next" strip cut (2026-11-24, `feature/contact-steps-out`)

Igor: the First / Then / After strip under every contact section was
redundant. It said a third time what the lede and the contact text already
said (message me, free 30-minute trial, nothing owed). Cut it on all four
pages, along with its `.steps` CSS. The one step it alone carried, "a plan",
now sits in the contact text right after the trial sentence ("If it fits, we
agree on a plan." / «Если подходит — составляем план.»), so the CLAUDE.md
rule that every contact section says what happens next still holds, in one
place. `test_contact_says_what_happens_next` now reads the contact text
instead of the strip. Notes regenerated; `style.css` key 20261124b.

## Notes redesign (2026-11-27, `feature/notes-redesign`)

From a design review of `/notes/` that Igor approved, minus the recordings
(NQ8, still waiting on him), and a second pass that corrected the plan
before anything was built.

**Index.**
- The library is the page. Out: "Book a free trial lesson", "Read the notes ↓",
  and the "One mistake at a time." heading and its paragraph, which said the
  hero's paragraph again. The "01 Notes" label stays, so the contact section
  is still "02" like on every other page. The note pages never had a booking
  ask at the top, and on phones the fixed message bar is always there anyway.
- Hero padding-bottom and the list's top padding were tightened
  (`.hero--notes`, `.sec--ledger`).
- First row on the first screen: at 1280×800 it starts at 562px (was 980),
  and the second row's mistake shows too. On a phone the first row's mistake
  sits fully above the message bar in both languages (was 1076px in Russian).
- Rows lead with the reader's own mistake: `ledger__spec`, mono as every
  specimen on the site, at 18–25px in full ink. The note's title follows
  under it in Lora italic as the punchline. Screen readers hear
  "Incorrect: … Correct: …" (the specimens' `.vh` labels), and the arrow
  stays hidden.
- On a narrow screen the line breaks at the arrow, never inside a side
  (`.ledger__spec > [lang]` nowrap).
- The date column is gone: every row said "Nov 2026". Each note shows its
  own date, and the JSON-LD still carries `datePublished`.
- The arrow stays, because a list on a phone needs the cue. It sits on the
  category line on phones.
- The LinkedIn line was false: "New notes go up on LinkedIn first", but
  feel and could-you were written for the site. It now says "I also write
  about English on LinkedIn." / «Об английском я пишу и в LinkedIn.»

**IPA.**
- None of the font files carry the IPA glyphs. Google Fonts' JetBrains Mono
  and Lora don't either: subsets fetched with `text=` held only ə and θ, so
  they were not added.
- Before: the browser swapped faces glyph by glyph inside one word (Menlo
  for 5 of `/lɔːntʃ/`'s glyphs), and the au tile's ɔː came out in Times with
  a stray length mark.
- Now every transcription is one `.ipa` span set in `--ipa`, a system mono
  stack that has the glyphs (Menlo, Consolas, DejaVu/Noto Sans Mono). The
  tile's ɔː is tightened with letter-spacing (the padding gives it back, so
  it stays centred).
- The share card got the same rule; `og-note-au(-ru).png` re-exported.

**Note pages.**
- Practice sentences are in Lora at 19–23px, like the Fig. 1 ladders.
  Sentences to say aloud read as code in mono. Mono stays for words under
  examination, the IPA, the word tables and the specimens.
- Quoted words: every word, letter or sound under examination in prose is
  `{{…}}` → `<span class="w">`, mono and without quotation marks. That covers
  standfirsts, section ledes and figure captions, in both languages.
  Guillemets came off those words in the Russian. Whole quoted sentences
  keep their quotes, and headings are left alone.
- `.w` shares `.spec__why em`'s face but keeps the paragraph's ink: the au
  standfirst quotes 15 words, and in full ink it read as a checkerboard.
- The Russian title's second line: `html[data-lang=ru] .hero__title em` is
  .5em for the home page's long line, so the notes' «мало.», «нечего.» and
  «с занятий.» came out half the size of the English. The notes now use
  .78em.

**Copy** (Igor, 2026-11-27: soften NQ2, not IT-first).
- "95% of my IT clients" → "Almost all my students" / «Почти все мои
  ученики».
- "my IT clients" → "my students" / «мои ученики».
- "six/nine IT words" → "six/nine words" in the descriptions and og text.
- My draft sentences no longer lean on IT. au: the reports, the delay, not
  your fault, the app asks you to authenticate, the house went to auction.
  could-you: my draft, the folder, the plan. feel: the new job.
- Igor's carousel lines in the stress note are untouched.

**Load jumps (CLS).** Measured on a slow phone (4× CPU, 1.6 Mbps, median
of 3, local server). Before:

| Page | CLS |
|---|---|
| au | 0.074 |
| au, Russian | 0.109 |
| feel | 0.044 |
| stress | 0.044 |
| home | 0.142 (left for G5) |

- With the quoted words, the au standfirst got worse: 0.14.
- The cause, found by blocking the web fonts (CLS 0 with them blocked): the
  Inter swap rewraps the standfirst and moves everything below it.
- Fix:
  - a `JetBrains Mono Fallback` face (Courier New, the same .6em advance in
    Latin and Cyrillic) in `--mono`;
  - `<link rel=preload>` of Inter latin and cyrillic on the four note pages
    (generator `preload=True`).
- After: CLS 0.002–0.003 on every note page.
- First text (LCP) on the note pages moved by −0.1s to +0.3s.
- Tried and left out:
  - An Inter stand-in (Arial with size-adjust 107%). It matched body text
    within 1% but ran ~5% wide in the uppercase labels, so the phone
    breadcrumb wrapped while loading. That jump was 0.26 on Russian au.
  - Preloading on the index. It never jumped, and main.js holds the hero
    for `document.fonts.ready` (up to 1.5s), so a preload there pushed its
    first text from 2.3s to 3.4s.

**Not done:**
- The sound hint for /ɔː/ waits on Igor's pick of an anchor (a Russian
  sound fits this audience better than English words).
- Lining up section-intro baselines, and the home page's 0.142 load jump,
  are site-wide: G5.

Tests: +13 in `test_notes.py`:
- the first row on the first screen (EN/RU, phone/desktop);
- no ask above the list;
- row order and labels;
- one face per transcription;
- the RU title size;
- preloads on the notes but not the index.

471 passed. `style.css` key 20261127a on all four pages. Notes regenerated.
The artifact (four pages) is unchanged until merge: only the cache key and
the mono stand-in reach those pages.

## Inside a note (2026-11-27, `feature/notes-inside`)

A design review of the note pages found that the ending outweighed the
lesson (an 82px ask under a 77px title, and about 40% of the page), the au
opening gave the whole note away, labels repeated their headings, and on a
phone the figure started under the message bar. Built from a reviewed plan.

**The ending** (`note_contact()` in `tools/notes/lib.py`, `.sec--contact-note`):
- Built from the English page's contact section, then cut down:
  - **unnumbered**, because it is not chapter 04 of the note;
  - **no empty-chair engraving**;
  - the CTA at the **section-heading size** (46px at 1280);
  - a **smaller portrait**, still in colour; under 900px it sits beside the
    CTA, using `display: contents` on `.contact__text`;
  - the three channels as **one row from 1100px**. Narrower, they stack:
    at 800px "LinkedIn /in/vitnyrcoach" broke inside a third.
- Each cut goes through `must_sub()`, so the build **stops** if the English
  page loses what it cuts. Before, it would have quietly shipped the full
  section. Tested.
- At 1280 the ending went from 1452px to 672px. A note went from about 7
  screens to about 6. The footer is unchanged.
- **Every ending now names the plan:** "If it fits, we agree on a plan,
  online or in Yerevan." The notes' own ledes stopped at the trial, against
  the rule that every contact section says what happens next.
- **The index's "I also write about English on LinkedIn" line is gone.** The
  channels row right under it says the same.

**The hero:**
- DOM order is now standfirst → figure → `.note-meta` (by-line, source), so
  on a phone the figure starts on the first screen: 522–606px against the
  bar at 756.
- From 900px a grid with areas `"text fig" "meta fig"`, aligned to the top.
  The bottom alignment left a hole under "Please isn't enough."
- The by-line stays whole. It was decision K4 from the notes review, so it
  was not split, only moved below the figure.

**Inside the sections:**
- **Labels** come from `PARTS` and are the same on every note: The fix /
  Why it happens / Practice (Как правильно / Почему так / Практика). The
  heading under each carries the claim, as on the main pages, so "SAY IT
  OUT LOUD" no longer sits over "Say it out loud.".
- **`.ipa` is `white-space: nowrap`**, so /ɔː/ no longer breaks into "/" and
  "ɔː/". The au table's gutters narrow under 400px so it still fits 320px.
- **The au table's sound column is in the text ink**, not `--fg2`. The
  green ɔː had read as the same grey in both themes.
- **"Why it happens":** a dotted leader runs from the Russian word to the
  arrow at its column's edge, so the arrow points at the English word.
  Before, it pointed into empty space after a short Russian word. The plan
  also proposed shrinking the Russian words; that was dropped, because
  that section is about the Russian word.
- **The au tiles lose their Scrabble scores.** They teach nothing about the
  sound, and the merged tile had none.

**au, approved by Igor on 2026-11-27 (NQ12, closed):**
- The opening drops the post's two word lists (the six words are the table
  in section 01). It keeps "drop the а, the у and the в", which is the
  post's point, so the monospace count goes from 19 words to 10.
- The ✗/✓ pair uses *automate*, because the tiles already teach *launch*.
- Section 01's line names the underline. The NQ11 hint goes there once
  Igor picks its anchor.
- The practice line says what to listen for instead of repeating section 01.

**Load (median of 3; throttled to 4× CPU, 1.6 Mbps, 150ms; against `main` on :8011):**
- **The new phone order made "Could you" jump.** On a phone its figure now
  sits on the first screen, where it shifted 0.05 while loading:
  - Georgia runs about 6% narrower than Lora;
  - so "Send me the report today, please." held one line before the swap and
    two after.
- **Tried and left out:**
  - Preloading Lora on the notes: no jumps at all, but every note's first
    text came 0.25s later.
  - Preloading Cyrillic Lora only: no help, because the line that rewraps is
    English.
- **Kept:** a stand-in face for the "Could you" figure only, `'Lora Ladder
  Fallback'` (Georgia scaled to 106.5%). Not on `--serif`: the display type
  elsewhere is a site-wide question (G5).
- **After the stand-in:** "Could you" 0.002 on a phone (`main` 0.002) and
  0.009 on desktop (`main` 0.016); in Russian 0.005 and 0.006 (`main` 0.005
  and 0.031). The other notes are unchanged, and first text is within
  ±0.02s of `main`.

Tests: +39 in `test_notes.py`, covering:
- the short ending, its numbering and size, on every notes page;
- the plan sentence (EN/RU);
- LinkedIn once on the index;
- the phone order, with the figure on the first screen (EN/RU);
- the text level with the figure on desktop;
- labels never repeating their headings;
- no broken transcriptions at 320 and 375 (EN/RU, plus no sideways scroll);
- the table's green against the column's ink (both themes);
- no tile scores;
- the generator stopping when the English contact changes shape.

The line-break test was checked to fail with `nowrap` removed.

**Check:** 9 pages × 2 themes × 2 languages × 2 widths × 2 motion settings,
144 combinations: no console errors, no overflow, no stuck reveals.

`style.css` key is 20261127b on all four pages, and the notes are
regenerated. The four main pages look the same; only the cache key and CSS
the notes use reach them, so no artifact republish is needed.

## Hotfix: Telegram handle @yngvil → @vitnyr (2026-11-27, `hotfix/telegram-vitnyr`)

Igor renamed his Telegram account. `t.me/vitnyr` opens his profile, and
`t.me/yngvil` now opens Telegram's empty "Contact @yngvil" page.

- **Where it changed:** every link and visible handle on the four pages, the
  notes generator (`tg()` in `tools/notes/lib.py`), the quiz's send link in
  `main.js`, a CSS comment and the tests.
- **Pre-written messages:** the Telegram prefills keep their text; only the
  handle in the link changed.
- **Version keys:** `main.js` 20261124b → 20261127c and `style.css` →
  20261127c, so cached copies don't keep the old link.
- **Rebuilt:** the notes. 510 passed.
- **Not changed:** the older entries in this log, which still say @yngvil
  because that was the handle at the time.

## Note: actual (2026-11-28, `feature/note-actual`)

The fifth note, from Igor's LinkedIn post and four-slide carousel "Actual?"
(8 October 2026). The eight posts were read from LinkedIn through Chrome
first (`reference/linkedin-posts/`: text with "… more" expanded, the post's
own link, every image at the size LinkedIn serves it) and reviewed as notes
(`REVIEW.md`). actual went first because it is the one post whose every
phrase and fix is Igor's own (the carousel), it has the clearest search
demand («актуальный по-английски»), and it needs the least invented copy.

- **A new kind, Vocabulary, and a new figure, `.entry`:** a dictionary
  entry. The headword in Lora with its IPA, then the ladder's own rows:
  what it looks like (актуальный, struck in specimen ink), what it means
  (настоящий, фактический), what to say instead (current, relevant, in
  target ink). The Russian rows keep body ink here, because they are the
  subject. The headword uses the ladder's Lora stand-in, so the swap
  doesn't shift the rows. Reusable for the other false friends
  (serial, redact).
- **Copy:** h1 "Real, / not current." / «Настоящий, / а не актуальный.»
  The standfirst is the post's opening (ты → вы, as on the rest of the
  site). The register is the carousel's four slides; the note under it is
  slide 2's "Или the latest version". Practice is a pair: the four fixes as
  sentences, and the post's two examples of actual plus two DRAFT lines.
  The "why" and the *актуально → actually* row were written for the note
  (NQ13). Dated 8 October 2026 from the post ID (LinkedIn IDs carry the
  time: `id >> 22` is milliseconds since 1970), linked to the post itself.
- **A bug the new note exposed, fixed for every note:** on a phone the
  `.pull` arrow ran into the English word whenever the Russian word was
  long (feel's «чувствую себя» by 30px at 375 and 55px at 320, could-you's
  first row, actual's). The Russian column is now `minmax(min-content,
  .9fr)`, and under 360px the gaps and the Russian size step down. Every
  arrow keeps 10-16px to its word at 320-414, and no English word overruns
  the gutter.
- **Measured** (4× CPU, 1.6 Mbps, 150 ms, median of 3): CLS 0.007 phone,
  0.009 desktop (Russian 0.010 / 0.006), LCP 2.7 / 2.5s, the same as feel.
- **Version key:** `style.css` 20261127c → 20261128a on the four pages.

**Rebuilt the same day after a cold review** (Igor: will each part be read,
and does it bring people to the site?). The first build said "Is this task
still relevant?" four times (figure, the wrong/right pair, table row 1,
practice line i), its practice repeated the table, and its standfirst said
what actual means but not what to say instead.

- **Standfirst** ends on the answer: "For актуальный, English says
  relevant, current or up to date." Search snippets and skimmers stop there.
- **Cut:** the wrong/right pair (table row 1 said the same) and the
  floating "the latest version" note (now in row 2).
- **Table: 4 rows → 8**, "Eight phrases. Not one actual.": the carousel's
  four, then four that people search for (still on, still valid, a hot
  topic, the current exchange rate; DRAFT, NQ13).
- **Why:** shorter, and its rows now say what the figure doesn't: where
  actual does belong (настоящий, фактический → actual) and the next trap
  (на самом деле → actually, not актуально).
- **Practice is a test**, the English page's own widget (`ear_test()` in
  `lib.py`, `initEarTest` in `main.js`): eight sentences, three natural,
  tap the ones that sound right, check. A miss names the Russian phrase
  behind it, and "Send me your score" opens Telegram with the score and
  the note's name (`data-msg-en/-ru` on `.ear`, new; the English page keeps
  its own message). A vocabulary note is practised by judging sentences;
  "Say it out loud" stays for the pronunciation notes. The section carries
  `.sec--ear`, so it is hidden without JS, as on /english/.
- **Length:** about the same as before (desktop 4715px, phone 5459px), but
  every part now carries something the others don't.
- **Version key:** `main.js` 20261127c → 20261128a on the four pages.

## Note: serial (2026-11-28, `feature/note-serial`)

The sixth note, from Igor's LinkedIn post and slide "I love watching
serials" (23 November 2026). Planned before building, in
`reference/linkedin-posts/REVIEW.md`, then built, then rebuilt after a cold
review, as with actual. No CSS or JS change: every part is an existing
component.

- **Hero figure: the joke as type**, the grammar notes' `ladder()`: you say
  "I love watching *serials*" (specimen ink), they hear "I love watching
  *cereals*", say "I love watching TV *shows*" (target ink). Caption:
  serial and cereal sound the same; a native speaker hears breakfast.
- **h1** "Series, / not cereal." / «Сериалы, / а не хлопья.»; the
  standfirst ends on the answer (сериал → TV series / TV show, серия →
  episode).
- **01 The fix:** a cheat sheet (7 rows, then 6) (сериал, серия, сезон, два сериала,
  серийный). **02 Why:** the sound: серийный → serial and хлопья → cereal
  share /ˈsɪəriəl/, сериал → series is /ˈsɪəriːz/; one series, two series.
  **03 Practice:** the ear test (`ear_test()`), eight sentences, three
  natural. None uses series for a season, which British English does, so
  every wrong line is wrong in both Englishes.
- **Second, full cold review (Igor asked for it):** "the mistake I hear most" was a claim Igor never made (his post: «часто слышу»), now "I often hear"; the "they hear" row is the slide's own Russian line, «Я люблю смотреть хлопья», so the joke lands without the caption; the standfirst tells the joke in one line and ends on the answer, so it stands alone in a search snippet; the two серийный rows are one (6 rows).
- **First cold review, same day:** the standfirst retold the joke the figure
  tells (cut to one line); the figure's Russian "you mean" row added
  nothing (cut, 3 rows); table row 1 repeated the figure's fix (now "my
  favourite show"); "why" repeated two table rows (now the shared
  transcription, which nothing else on the page shows).
- **Checked:** both themes and languages at 375 and 1280, no overflow, no
  console errors; figure top 522px (EN) / 578px (RU) on a phone; the test
  driven in EN and RU (7/8, «смотреть сериалы», the Telegram message names
  the note). Drafts: NQ14.

## Note: API key (2026-11-28, `feature/note-api-key`)

The seventh note joins two of Igor's posts, key (30 October) and
abbreviations (25 November), because «апи кей» carries both mistakes in two
words. Planned in `reference/linkedin-posts/REVIEW.md`, built, reviewed cold,
rebuilt. No CSS or JS change.

- **Pronunciation**, so practice is "Say it out loud", as on au and stress.
- **Hero: the au note's tiles.** Written A, P, I and one wide "key" over
  said эй, пи, ай, ки in target ink: three letters spelled, one word said
  whole. The caption carries the pair (~~апи кей~~ → эй-пи-ай ки).
- **01:** the posts' eight words (CEO, API, MR, PR, key, hotkey, keyboard,
  keynote) as written / said, in Igor's own Russian spellings of the
  sounds. A transcription column made the table 16px wider than a phone,
  so it went. A footnote (DRAFT) keeps "2-3 letters: spell it" honest:
  RAM and PIN are read as words.
- **02 Why (DRAFT):** the maths-class names of Latin letters (а плюс бэ)
  come back in English; key is read like hey, and кей is the name of K.
- **Cold review fixes:** "you learned the letters in school" was wrong
  (English class teaches эй, би, си; the habit is maths), and a pull row
  blamed кей on the letter's name instead of the spelling; the practice
  lede's "letter by letter" didn't fit hotkey, keyboard, keynote; the
  contact lede's "every stand-up and every call" overclaimed.
- **Checked by eye only** (Igor: no tests): both themes and languages at
  375 and 1280, no overflow, no console errors, figure top 522px (EN) /
  550px (RU) on a phone. Drafts: NQ15.

## Note: weigh (2026-11-28, `feature/note-weigh`)

The eighth note, from Igor's post on weight and weigh (22 October), his one
post in English, so the Russian is the translation this time (DRAFT,
NQ16). Planned in `REVIEW.md`, built, reviewed cold, rebuilt. No CSS or JS
change.

- **Grammar**, practised with the ear test. The headline is the slide's
  line: "Doing it? / Drop the t."
- **Hero: the au tiles.** W E I G H T with the T in specimen ink, over
  W E I G H in target ink, the sixth cell left empty.
- **01:** seven Russian phrases and the English (вешу, весил, весит,
  сколько весите, взвесить, мой вес), and an honest last row, a weighted
  average, with a footnote: weighted is a real word for "given extra
  weight", never "measured". The test includes it as a right sentence.
- **02 Why:** the post's reason (nouns work as verbs: email, text), with
  the turn that weight comes from weigh.
- **Cold review fixes:** the why heading said this noun doesn't work as a
  verb, but to weight is a verb (the footnote said so); "the verb is
  older" became "weight comes from weigh"; the rule (thing / action / drop
  the t) was said three times, so the caption shows the post's own pair and
  the table lede gives the verb's forms and sound; the two pull asides were
  identical (now = an email, = a text, ≠ a weight); the bold answers began
  with a lowercase word.
- **Checked by eye only** (Igor: no tests): both themes and languages at
  375 and 1280, no overflow, no console errors, figure top 494px (EN) /
  522px (RU) on a phone; the test driven in EN and RU (7/8, «я весил»,
  the Telegram message names the note).

## Notes copy pass (2026-11-28, `feature/notes-copy-pass`)

Two independent reviews of all eight notes in English and Russian (an
outside bilingual editor, and the humanizer checklist plus a Russian one),
merged in `reference/notes-copy-review.md`. Igor approved sections A-D.

- **A, must:** «Фиг. 1» → «Рис. 1» in every figure; the API key note's
  Russian h1 «Три буквы» (read as «послать на три буквы») → «Эй-пи-ай, / а
  не апи.»; the stress note's «тебя» → «вас» and its «когнитивное трение»
  line; serial's «путаницу… ваши»; feel's word-for-word Russian («несёт
  ощущение»); could-you's row 6, which turned urgent into no-rush; two
  calques («правило, а не закон», «вы email кому-то»).
- **B, facts:** footnotes for serial in British English, feel myself
  (fine before a participle or in "not feeling myself"), weight as a verb,
  au exceptions (because, laugh, aunt); «не могли бы вы» re-paired with
  "could you possibly", "would you mind" given its own row; conSOLE (a
  different word) swapped for REcord/reCORD, closing Q7; "every day in
  maths" → "in school maths".
- **C:** about twenty stiff or translated lines rewritten.
- **D:** eight new contact openers instead of five "Not sure…? … a good
  place to find out"; "X, not Y" kept only in headlines; "Russian pulls"
  and "one of the three mistakes I hear most often" de-duplicated; "Tap" →
  "Pick" (it's a desktop page too).
- **Left for Igor:** "Doing it? Drop the t." (his slide line; the editor
  flags a second reading) and the shared footer/byline lines (section E),
  which change all four main pages. NQ17.
- **Checked by eye** (no tests, Igor's call): all eight notes and the index
  in both themes, languages and widths, no overflow, no console errors.
- **Then, Igor's call:** the weigh headline "Doing it? Drop the t." became
  "Weighing it? Lose the t." (RU «Взвешиваете? / Уберите t.»), and its two
  share cards were re-exported.

## Shared copy fixes (2026-11-28, `feature/shared-copy-fixes`)

Section E of `reference/notes-copy-review.md`, on all four main pages, the
notes (contact ledes, byline, index) and the share cards:

- RU footer «реабилитация связок и нервов» → «сухожилий и нервов» (tendon
  is сухожилие; связка is a ligament).
- "available 24/7" / «на связи круглосуточно» → "write any time" / «пишите
  в любое время».
- «100+ учеников один на один» → «на индивидуальных занятиях» (English
  page facts, note byline, share card, home intro); the Russian cards for
  the English page and every note re-exported.
- "Tell me where your English breaks now" / «где ваш английский ломается»
  → "lets you down" / «где английский вас подводит» (English page, notes
  index); home: "which skills you struggle with and where they let you down".
- Every contact: "you owe me nothing after it" → "no strings attached",
  «ни к чему не обязывает» → «без обязательств», "If it fits" → "If we're
  a good fit", «Если подходит — составляем план» → «Если подойдём друг
  другу, составим план».

Checked: all four pages and three note pages, both themes, languages and
widths, no overflow, no console errors; `test_seams.py` passes. No CSS or
JS change, so no cache keys moved.

## The notes' portrait, sized to its text (2026-11-28, `feature/note-portrait-size`)

Igor: the photo at the end of a note looked small, with plenty of empty
space beside it. The 27 Nov pass had set its column to 140–176px, so the
photo stopped about 40px short of the text beside it and read as small by
accident rather than small on purpose.

- **One rule, the four pages' rule:** from 900px the photo's top sits on
  the CTA's capitals and its bottom on the lede's last line. EN column
  `clamp(160px, calc(84px + 8.9vw), 204px)`: 173px at 1000, 198 at 1280,
  204 from about 1350. It still stays on the right edge; the empty space
  is the text's reading measure (665px), not the photo's.
- **Russian has its own width,** because its CTA runs three lines, not
  two: `html[data-lang="ru"]`, `clamp(170px, calc(87px + 11.8vw), 244px)`,
  205px at 1000, 238 at 1280.
- **Measured on all eight notes**, 900 to 1600, EN and RU: the bottom edge
  lands within 3px of the lede's last line, except where a note's lede
  wraps one line longer (api-key and could-you in RU, some at 900 and
  1000), where it is one line (about 28px) short. One rule can't fit
  every lede; this fits the common case.
- Phones are unchanged (the photo beside the CTA). `style.css?v=20261128b`
  on all four pages and the notes.
- `test_contact_says_what_happens_next` still looked for «составляем
  план», which the shared copy fixes changed to «составим план» (that
  merge was checked by eye and `test_seams.py` only); the test now matches.
  Full suite: 298 + 243 passed; `test_progress_rule_switches_ink_at_origin`
  failed once mid-crossfade (the machine ran the suite in 35 minutes, not
  6) and passed on its own.

## The notes' portrait at 1.3x (2026-11-28, `feature/note-portrait-1-3x`)

Igor: the text-matched photo still read as smallish. Rendered at 1.3x and
1.5x side by side; he picked 1.3x, one size in both languages.

- `clamp(208px, calc(109px + 11.6vw), 265px)`: 213px at 900, 225 at 1000,
  257 at 1280, 265 from about 1350. The Russian-only rule is gone: it
  existed only to meet the three-line Russian CTA, and the photo no
  longer ends on the lede's last line.
- Its top still sits on the CTA's capitals; it now runs past the lede, by
  about 75px in English at 1280 and about 25px in Russian. It stays on the
  right edge. 1.5x (297px, the four pages' size) was left out: beside a
  46px CTA it outweighed the lesson.
- Checked: both themes, both languages, 375 to 1600, no overflow, no
  console errors. Phones unchanged. `style.css?v=20261128c`.

## Note: manage (2026-11-28, `feature/note-manage`)

The ninth note, from Igor's post of 1 October on manage to, with its two
slides (the post is in `reference/linkedin-posts/BACKLOG.md`). The Russian
is his post, lightly cleaned; the English is a translation (DRAFT, NQ18).
Planned in `REVIEW.md`, built, reviewed cold, rebuilt. No CSS or JS change.

- **Vocabulary**, practised with the test. Headline: "Not just / for
  managers." The post names a gap (manage known only as управлять); the
  note names what fills it, could for one success, as the specimen.
- **Hero: actual's dictionary entry.** manage /ˈmænɪdʒ/: управлять (you
  know), справиться, суметь (it also means), I ~~could~~ managed to fix it.
- **01:** six phrases, the post's two first. **02:** мог is could, смог is
  managed to (or was able to); couldn't is fine for a failure.
  **03:** eight sentences, slide 2's three among them; "We couldn't agree
  on a price" is right on purpose.
- **Cold review fixes:** "I could deploy it by Friday" is a fine offer out
  of context, so every wrong could is anchored in the past, the ledger row
  too (I could fix it yesterday); the practice lede said "could on purpose"
  when the one on purpose is couldn't; the standfirst claimed "used far more
  often" (not in the post) and dropped "when I ask my students"; four of
  five wrong sentences were could, so one now drops the to (managed solve);
  "agree with the client" became "reach an agreement"; the 01 lede repeated
  table row 1 and now gives the plain-verb rule; the 02 lede's last line
  repeated the pull rows; "was able to" is named as equally right.
- **Then the copy pass** the other notes got (humanizer checklist for
  English, the Russian checklist), recorded in `reference/notes-copy-review.md`:
  a plain 01 heading, a new caption (the old one repeated the standfirst),
  the Russian why without its three dashes, row 06's «до неё».
- **Checked:** both themes and languages at 375 and 1280, no overflow, no
  console errors; the test driven in EN and RU (7/8, «мне удалось», the
  Telegram message names the note); `tests/test_notes.py` 178 passed. The
  full suite was not run.

## Note: dev / deaf (2026-11-28, `feature/note-dev-deaf`)

The tenth note, from Igor's post of 24 November. The post is short; the
rest comes from ten slides he made for it and didn't post
(`~/Downloads/dev-deaf-10-images/`): the pairs list, the vowel-length rule
and Russian devoicing (дуб [дуп]). Their use is NQ19. Planned in
`REVIEW.md`, built, cold-reviewed, rebuilt, then the humanizer and Russian
checklist pass. No CSS or JS change.

- **Pronunciation.** Headline "I'm a dev, / not deaf." / «Dev, / а не
  deaf.» Hero: serial's ladder (you say I'm a de~~f~~, they hear «Я
  глухой», say I'm a dev); caption from slide 08 («Один звук — и совсем
  другой созвон»).
- **01:** "The vowel gives it away", the slide's six pairs plus code /
  coat, with Russian meanings as on the slide; neither word of a pair takes
  the mistake's ink, since both are real words. **02:** Russian devoicing,
  then loans from English that carry it in: баг / bug ≠ buck, лог / log ≠
  lock, блог / blog ≠ block. **03:** two columns to say out loud
  (`practice_pair`).
- **Cold review fixes:** "mutes the last sound" was wrong (Russian
  devoices a final voiced consonant) and said five times; «глушит конец»
  invited a smirk; the RU h1 «Разработчик, а не глухой» lost the pun and
  read as a remark on deafness; "let the last sound buzz" invites a schwa
  ("bag-uh"); код and приз came from French, so the pull rows are now
  English loans; the standfirst kept the post's «на встрече» and
  «дружелюбные ребята»; "He's deaf" became "She's deaf in one ear"; the
  RU contact lede was ungrammatical; the vowel rule was said five times.
- **Checked:** both themes and languages at 375 and 1280, no overflow, no
  console errors; `tests/test_notes.py` 194 passed. Full suite not run.

## Note: café (2026-11-28, `feature/note-cafe`)

The eleventh note, from Igor's post of 5 October. The post gives the
mistake (everyone says кафэ) and both fixes (/æ/, "between а and э"; the
end /eɪ/, "as in day or okay"; in all, [кæфэй]). His only slide is the
cover, «Что не так с «кафэ» по-английски?», now the Russian headline.
Everything past the post is NQ20. Planned in `REVIEW.md`, built,
cold-reviewed, rebuilt, then the humanizer and Russian checklist pass and a
final read. No CSS or JS change.

- **Pronunciation.** Headline "What’s wrong / with your café?" / «Что не
  так / с «кафэ»?». Hero: the au tiles, C A F É over C æ F eɪ; caption
  кафэ → кæфэй (Igor's transcription), which is also the ledger and card.
- **01:** the post's two sounds as `.pull` rows, then a footnote on stress
  and the cafe spelling. **02:** the mark says French; French é is a
  closed [e] and no English word ends in a short э, so é is /eɪ/; a
  three-column `register` of six French words both languages share,
  British IPA with the /eɪ/ in the target ink; a footnote on résumé's short
  first é. **03:** six sentences to say out loud (`practice`).
- **Phone hero test:** the first Russian standfirst pushed the figure 30px
  under the message bar (`test_a_notes_figure_starts_on_the_first_phone_screen`);
  the standfirst was tightened rather than the layout changed.
- **Cold review fixes:** "six more French words" in the descriptions (café
  is one of the six); the practice lede told every word to open the mouth
  for an a that only café and canapé have; the why gave only the English
  gap, not French é's closed [e]; Americans "usually", not "often", stress
  the end, and Russian's own end stress is now named; résumé's first é is
  short; "the mark over the é" was redundant; the English standfirst began
  lowercase; the soufflé-with-coffee sentence was odd and purée had no
  practice line; the table now says its IPA is British.
- **Checked:** both themes and languages at 375 and 1280, no overflow, no
  console errors; `tests/test_notes.py` 210 passed. Full suite not run.

## Note: variant (2026-11-29, `feature/note-variant`)

The twelfth note, from Igor's post of 15 September (`BACKLOG.md` #22, one
of the 37 older posts the activity feed never loaded) and his two slides.
The post gives the mistake, the three meanings of вариант (option, version,
idea, slide 1's "say instead"), what variant does mean (the virus, variant
spelling) and why (the sound-alike, and how common вариант is). Everything
past the post is NQ21. Planned in `REVIEW.md`, built, cold-reviewed,
rebuilt, the humanizer and Russian checklist pass, then a final read. No
CSS or JS change.

- **Vocabulary,** actual's shape: the `.entry` hero (variant /ˈveəriənt/,
  looks like вариант, means разновидность, say option, version, idea), an
  eight-row `register` of phrases with вариант answered by slide 1's three
  words, the why as `.pull` rows (virus, variant spelling, the A/B-test
  variant), the ear test, five wrong and three right.
- **Headline:** the post's pun, «Variant — / не вариант.»; English
  "Variant / isn’t an option." (DRAFT), which row 03 of the table echoes.
- **Cold review fixes:** the gloss "departs from the norm" / «отклонение
  от нормы» read as abnormal («отклонения от нормы» is the doctor's word),
  contradicted the note's own grey/gray and A/B examples, and would lose
  IT readers who use variants daily; now "a different form of the same
  thing" / «разновидность, другая форма того же самого». «Второй
  виновник» had no first (now «Главный виновник — созвучие»); «носители»
  beside «штамм вируса» read as virus carriers (now «носители языка»);
  "a draft is a version" (draft is itself a right answer) → slide 1's
  "version for a document"; "It isn’t the dictionary" → "The dictionary
  isn’t the problem."; the contact lede started on a lowercase variant;
  the test swapped a second idea item for "the English variant of the
  website" and dropped "Three of them…", which gave the count away.
- **Checked:** both themes and languages at 375 and 1280, no overflow, no
  console errors; `tests/test_notes.py` 226 passed. Full suite not run.

## Note: chief / chef (2026-11-29, `feature/note-chief`)

The thirteenth note, from Igor's post and five-page carousel of 31 August
("My boss is not a cook."; `BACKLOG.md` #28). The carousel holds the hook
(«Ты сказал chef. Собеседник услышал повара.»), the etymology (one root,
two words, шеф doing both), two exercises and the rule, so the test is all
his sentences. Everything else past his material is NQ22. Planned in
`REVIEW.md`, built, cold-reviewed, rebuilt, the humanizer and Russian
checklist pass, then a final read. No CSS or JS change.

- **Vocabulary,** slug `chief-chef`. Hero: serial's ladder, slide 1 as
  type (My chef told me… / «Мой повар велел…» / My manager told me…).
  01: slide 5's rule over an eight-row `register` of titles. 02: slide 2
  as `.pull` rows with British IPA, and a rhyme footnote. 03: the ear test,
  slides 3 and 4, five wrong and three right.
- **The carousel's images were saved out of order** (ceo-1 was page 5);
  renamed so ceo-1…5 are pages 1…5.
- **Cold review fixes:** the pull row glossed chief as «начальник», the
  very mapping the note warns against (now «главный, глава»); "nobody says
  my chief" was absolute where slide 5 limits it to work (police chiefs,
  "Cheers, chief"), now "At work, nobody calls them my chief"; the
  standfirst's X-not-Y and "what CEO means" → "stands for"; two test items
  shared the habit «мой шеф» and «шеф команды» isn't Russian (now «шеф
  велел», «шеф позвал», «шеф нашего отдела», «шеф нашей команды»); the
  etymology said English "took it twice and split it", and modern French
  chef doesn't mean голова, so it is now Old French and two borrowings
  centuries apart; deaf as the rhyme for chef is itself a trap (many say
  /diːf/), now Jeff; «Глава аппарата» → «Руководитель аппарата»; "rank" →
  "title" throughout.
- **Checked:** both themes and languages at 375 and 1280, no overflow, no
  console errors; `tests/test_notes.py` 242 passed. Full suite not run.

## Note: normal (2026-11-29, `feature/note-normal`)

The fourteenth note, from Igor's post of 2 September (`BACKLOG.md` #23)
and its one slide, a lab report for a call ("how did the demo go?", result
NORMAL, reference values fine · good · went well · all good). Everything
past the post is NQ23. Planned in `REVIEW.md`, built, cold-reviewed,
rebuilt, the humanizer and Russian checklist pass, then a final read. No
CSS or JS change.

- **Vocabulary.** Hero: the ladder in four rows (they ask / you say Normal /
  they hear «Без патологий.» / say It went well). 01: the slide's four
  answers as the heading, six phrases with нормально. 02: "A result, not a
  grade." (the slide's last line); нормально is a grade, normal means
  usual; three `.pull` rows where normal is right. 03: the ear test. The
  contact lede is the post's own last paragraph (a native catches it but
  can't explain it: "sounds a bit off", «Честно и бесполезно»).
- **Cold review fixes:** the standfirst said normal sounds medical
  everywhere, which 02 and the test contradicted; now scoped to the answer
  to "How did it go?". "A normal salary" is good English (an average one),
  so the test uses "How's the coffee here?" "Normal." instead; two right
  test items repeated the why's examples (now a build time and blood
  pressure); the standfirst, 01 and 02 said the same things (01 now explains
  okay and decent, 02 opens on нормально as a grade); «лид слышит» read as
  a team lead (now «собеседник»); "Honest, and no help" → "Honest, and
  useless", nearer to «Честно и бесполезно»; the house test lede "Some are
  fine" punned on fine, so this note says "A few are right".
- **Checked:** both themes and languages at 375 and 1280, no overflow, no
  console errors; `tests/test_notes.py` 258 passed. Full suite not run.

## Russian share titles (2026-11-29, `feature/ru-og-title`)

A proofreader of the notes found that a Russian link (`?lang=ru`) previewed
in Telegram or LinkedIn with the English title. `functions/_middleware.js`
already swapped the description, locale, `og:url` and the share card for
crawlers, but never `og:title` or `twitter:title`. Both now take the
page's Russian `<title data-head-ru>`, the same way `og:description` takes
the Russian meta description. Every page (the four, the notes index, every
note) already carries that attribute, so no page or generator changed.

- **Why not a Russian twin of the short English og:title** ("Chess
  coaching — Igor Shatsev"): none exists, and writing one would be new copy
  for Igor to approve. If he wants the short form, add `data-head-ru` to the
  og:title meta (four pages plus `tools/notes/lib.py` `page()`) and have the
  middleware prefer it.
- **Test:** the suite serves static files and can't run the edge function,
  so `tests/test_seams.py` gains a seam guard. It checks that the middleware
  writes `title` into both tags and that every page has a Russian
  `data-head-ru` title and exactly one of each tag. The guard fails against
  the old middleware.
- **Not done:** `og:image:alt` stays English on `?lang=ru` (no Russian twin
  exists either).
- **Decided (Igor, 2026-11-29): the Russian share title stays the page's
  Russian `<title>`.** A follow-up branch, `feature/ru-og-title-short`
  (00f9b66), gave every page a shorter Russian share title mirroring the
  English og:title (e.g. «Мой шеф — не повар: chief или chef»). Igor kept the
  live ones: they read like what a Russian reader searches for («Шеф
  по-английски: chief, chef или boss?»), and home keeps "коуч по
  английскому, шахматам и скалолазанию". Don't propose separate Russian
  share titles again; a new note needs only its `title_ru_head`.

## Note: hear (2026-11-29, `feature/note-hear`)

The fifteenth note, from Igor's post of 11 September (`BACKLOG.md` #24)
and its three-page carousel "Are you hear?" (the page files renamed into
page order: hear-2 is now the two anchors, hear-3 the four answers).
Everything past the post is NQ24. Planned in `REVIEW.md`, built,
cold-reviewed, rebuilt, the humanizer and Russian checklist pass, then a
final read. No CSS or JS change.

- **Grammar.** Hero: the ladder in three rows (you mean «Слышите меня?» /
  you say "Are you hear me?" / say "Can you hear me?"), the caption page
  2's two forces. 01: page 3's rule as the heading, six phrases with
  слышать (page 3's four answers plus two), and a footnote on "I hear you"
  meaning "I get your point". 02: page 2's two anchors, then see,
  understand and know as `.pull` rows. 03: the ear test, all on a call.
- **Cold review fixes:** "Hear lives only in simple" is Igor's slide line,
  but natives do say "I've been hearing…", so the body says "keep hear out
  of continuous"; "I hear you" was the default answer to a mic check (now
  "Yes, I can hear you", then "I hear you"); "Do you hear me?" is stern,
  now said; row 04 gained "now"; "no pattern for hearing" (hearing is a
  common noun) → "are you hearing"; "work the same way" → "also resist
  -ing" (I'm seeing a doctor is fine); half the test recycled the hero and
  the table (now new frames with see, know, understand, remember);
  "Every other lesson of mine" → "Half my lessons"; the meta said "on
  every call".
- **Final read fixes:** "whether it got through" read as the sound (now
  "whether your point landed"); "On a call, keep hear out of continuous"
  implied it was fine elsewhere (the call moved to the mic sentence); the
  contact lede repeated the standfirst's mic check; "Do you understand?" in
  02 is as stern as "Do you hear me?" (now "I understand."). "Are you
  agree?" left the test: «согласен» is a different mistake, parked as its
  own note.
- **Checked:** both themes and languages at 375 and 1280, no overflow, no
  console errors; `tests/test_notes.py` passed. Full suite not run.

## Note: used to (2026-11-29, `feature/note-used-to`)

The sixteenth note, from Igor's post of 17 September (`BACKLOG.md` #25)
and its cover (USED with a raised "to", «как отличить на слух»).
Everything past the post is NQ25. Planned in `REVIEW.md`, built,
cold-reviewed, rebuilt, the humanizer and Russian checklist pass, then a
final read. No CSS or JS change.

- **Pronunciation, dev / deaf's shape.** Hero: a three-row ladder with IPA
  (/ˈjuːzd tə/ by the spelling, struck; /ˈjuːs tə/ hisses; "I used a
  laptop." /juːzd/ buzzes). 01: six pairs, hiss and buzz, each phrase over
  its Russian gloss (a `<br>` in the cell: inline, the gloss read as part of
  the sentence on a phone). 02: the d merging into the t, assimilation with
  сказка, the s now fixed; `.pull` rows раньше / привык / использовал to
  their sounds; a footnote on the passive trap. 03: two columns to say out
  loud.
- **The figure needs a mistake.** `test_note_shows_the_mistake_and_the_fix`
  wants a `del.mark--specimen` in every hero; the post is about hearing,
  not saying, so the first row is the z said as spelt (DRAFT, NQ25).
- **Cold review fixes:** the why said the t devoices the z, which the
  passive trap contradicted (now: assimilation made the s, and it is fixed
  in used to; plain used keeps its z even before to); the d of used was
  missing from the explanation; "no to after used" was too absolute;
  letters were neuter and masculine by turns in the Russian (now
  masculine); «мягкое d» means palatalised (now «лёгкое»); two glosses; the
  passive trap sat unmarked in the drill (now only in the footnote); "Did
  you use it?" needed use /juːz/ in 01; the caption repeated the title.
- **Final read fixes:** the why led with the rule the trap breaks (now "the
  s stuck"); «невнятное tə» clashed with the page's /tə/; "anyway" in the
  standfirst; Russian in the English standfirst ("made use of"); the card
  and ledger spec now match the figure's /ˈjuːzd tə/.
- **Checked:** both themes and languages at 375 and 1280, no overflow, no
  console errors; `tests/test_notes.py` passed.

## Note: theme / topic (2026-11-29, `feature/note-theme-topic`)

The seventeenth note, from Igor's post of 3 September (`BACKLOG.md` #27)
and its eight-page carousel "Theme vs Topic" (the page files renamed into
page order: the cover, then 01 to 06 by their labels, then the close).
Everything past the post is NQ26. Planned in `REVIEW.md`, built,
cold-reviewed, rebuilt, the humanizer and Russian checklist pass, then a
final read. No CSS or JS change.

- **Vocabulary.** Hero: the ladder (you say "What's the theme of today's
  meeting?" / they hear «В чём художественный замысел встречи?», page 01 /
  say "What's the topic…"). 01: page 02's heading, eight phrases with тема
  from pages 02 to 04 and 06. 02: the close's heading ("Theme won't impress
  an interviewer."), page 01's footnote and page 04's calque line; three
  `.pull` rows; a footnote on /θiːm/. 03: the ear test, page 05's four
  sentences plus four; the lede is page 06's last line.
- **Cold review fixes:** page 03's "only one of them isn't theme" pointed
  at three rows on the slide but sat under eight here; 01 said a meeting is
  what you talk about; the conference row needed a line (an event can have
  a theme, each talk a topic); "discuss this theme at the next sync" is
  defensible in IT (Agile and UX research use theme), now "going off
  topic"; the caption repeated the definition a third time; "calque" is
  loose in English ("comes straight from Russian"; «калька» stays, Igor's
  word); «по нему» had no antecedent and «вы на ступеньку ниже» said you,
  not your English; dark mode added beside dark theme.
- **Final read fixes:** the 1920s party theme was right in the test but
  untaught (01 now has theme as a style); "within it" after a list of three;
  the standfirst said every meeting has a topic, against the conference
  row; «красная нить книги» → «красной нитью проходит через».
- **Checked:** both themes and languages at 375 and 1280, no overflow, no
  console errors; `tests/test_notes.py` passed.

## Search words (2026-11-30, `feature/seo-search-words`)

Igor ranked 4th on Google for "climbing coach yerevan" and nowhere for
chess or English. The audit found the technical side sound (every page
200 for Googlebot, titles with the city, sitemap with hreflang, Person and
Service schema, Russian heads rewritten at the edge). Two gaps were left:
there are no local signals (no Business Profile, almost no links in, a
six-week-old domain), and the pages leave out the words people type.
"Tutor", "teacher" and "lessons" never appeared on the English page,
and "chess lessons" never appeared on the chess page. The SERPs for chess
and English are Lichess coach profiles, Preply, italki and Superprof.

What changed, without changing the look:

- **Titles**: English "English Tutor & Coach in Yerevan and Online"
  (RU «Репетитор по английскому в Ереване и онлайн»), chess "Chess Coach &
  Lessons in Yerevan and Online". Climbing already ranks, so its title
  stays.
- **Descriptions** (the search snippet, never shown on the page) open with
  the search phrase: "English tutor and coach for Russian speakers…",
  "Chess lessons for kids and adults…", «Уроки шахмат…».
- **Eyebrow**: the existing small line above each hero now says "English
  lessons / Уроки английского", "Chess lessons / Уроки шахмат", "Climbing
  coaching" (RU stays «Скалолазание»). It uses the same element and style.
  The longer Russian person nouns («Репетитор по английскому», «Тренер по
  шахматам») pushed the eyebrow to three lines at 375px, so they are only
  in the titles. On main, the eyebrow already wraps to two lines on most
  phones. Now it does at 375-414 on every page, and the Russian English page
  takes three lines at 320px.
- **Schema**: each Service's `alternateName` is a list of the search
  phrases in both languages, the Person gets "English tutor" in `jobTitle`
  and the Lichess profile in `sameAs` (`test_content.py` updated).

Off-site work for Igor is in `SITE-PLAN.md` H1 and H5.

## Note: "I am agree" published (2026-12-02, `feature/note-agree`)

Igor: "publish i am agree" (NQ9, parked since 2026-11-20 on
`feature/notes-agree`, c4e6e17). Not a revert of the parking commit: the
generator has changed since, so `tools/notes/agree.py` is the parked
module ported to the current `section()` and fields (no nav, "Рис."
for "Фиг.", dated December 2026), first in `ORDER`. The English page's
first specimen gets its "The full note" link back, in the current
`more-link` style. Cold-reviewed, the copy pass, then a final read. The
full suite's note tests (510) and the page, content and seam tests pass.

- **Cold review fixes:** the caption repeated the standfirst (now "the
  same meaning: Russian uses a word for a state, English a verb"); "every
  tense" when the table shows questions, negatives and the past; "it still
  sounds fine" against the Russian «понятна» (now "you're still
  understood"); «в любое время»; «(официально)»; the Russian table heads;
  "a verb · no am"; "Agree is the verb" said twice. Added before the
  review: a footnote that agreed does follow be (We're agreed, It was
  agreed that…). Not changed: the Russian head title (worded for search)
  and the "state or action" frame, which is the English page's own.

## Note: will be (2026-12-02, `feature/note-will-be`)

The twenty-eighth note, from Igor's post of 10 August (`BACKLOG.md` #35),
text only (its stock picture is gitignored). Everything past the post is
NQ37. Planned in `REVIEW.md`, built, cold-reviewed, rebuilt, the humanizer
and Russian checklist pass, then a final read. No CSS or JS change.

- **Grammar.** Hero: hear's ladder («Это будет происходить каждый
  день.» / "It will be happen every day." / "It will happen every day.").
  01: is there another verb? If so it follows will; a place, state or time
  takes be; eight sentences with будет; a footnote that will be is right
  before -ing and in the passive. 02: his explanation of both examples,
  four `.pull` rows. 03: the ear test, three with a be too many and two
  missing one.
- **Cold review fixes:** "two verbs after will, or none" broke on will be
  + -ing, the passive and will have done (now "will be + a bare verb is
  always wrong"); "is there an action?" failed on stative verbs (will
  have, will cost), now "is there another verb?"; rows 02 and 04 could
  also be continuous, said in the footnote; «появляются лишние»; «чтобы
  „будет" было»; "but" in "It will happen, but I will be there"; "verb …
  action" repeats. Not changed: the Russian head title, worded for search.

## Note: word order (2026-12-02, `feature/note-word-order`)

The twenty-seventh note, from Igor's post "Hurt people hurt people" of 16
September (`BACKLOG.md` #26) and its two slides. Everything past the post
and the slides is NQ36. Planned in `REVIEW.md`, built, cold-reviewed,
rebuilt, the humanizer and Russian checklist pass, then a final read. No
CSS or JS change.

- **Grammar.** Hero: hear's ladder with his "The task solves the team".
  Headline: his phrase; the Russian second line is his slide's heading.
  01: slide 1's check (who, then what, then whom; request the review /
  review the request); eight sentences, his four and four more; a footnote
  that fronting for emphasis exists. 02: endings vs order, slide 2's parse
  as `.pull` rows, his "that's why people ask you to repeat" and the merge
  line. 03: the ear test.
- **Cold review fixes:** the table's last four rows (the review pair, the
  merge, the phrase) had the same order in both languages, so four new
  ones; «и как глагол, и как существительное» (hurt people is adjectival);
  "three words" in a five-word sentence; the repeat-yourself line led into
  the parse; the Russian claim was absolute where the English hedged;
  "This bug found our tester" is grammatical, just absurd, so swapped;
  «дочитали», «делает работу окончаний», «подчёркнуто», "marked",
  «Первая мысль — опечатка» after «не опечатка».
- **Final read fixes:** "for emphasis … sounds emphatic"; the merge
  sentence quoted.

## Note: the third-person -s (2026-12-02, `feature/note-third-s`)

The twenty-sixth note, from Igor's post of 5 August (`BACKLOG.md` #36).
Its photo is not used. Everything past the post is NQ35. Planned in
`REVIEW.md`, built, cold-reviewed, rebuilt, the humanizer and Russian
checklist pass, then a final read. No CSS or JS change.

- **Grammar.** Hero: hear's ladder («Она работает в Ереване.» / "She
  work in Yerevan." / "She works in Yerevan."); headline from his "final
  boss". 01: whatever could be he, she or it takes the -s (my boss, the
  app, everyone); eight sentences; a footnote on does and doesn't. 02: his
  three reasons; the spellings (-es, -ies, has) as `.pull` rows. 03: the
  ear test, two items the other way (does … works, the app don't).
- **Cold review fixes:** "one person or thing" also fits I and you (now
  "could be replaced with he, she or it"); "has, the irregular one" (is is
  too); "watches series"; the spelling tacked on as a fourth reason;
  reason two called the -s a habit; the standfirst lost the post's future
  perfect continuous; "even fluent speakers" three times; «идти» for
  habits; z missing from -es.
- **Final read fixes:** "present simple, and the -s"; a comma splice in
  reason two; «А … А» in the Russian lede.

## Note: drink / drank / drunk (2026-12-02, `feature/note-drunk`)

The twenty-fifth note, from Igor's post "I drunk" of 22 August
(`BACKLOG.md` #31). Its infographic is not used and its 15–25° figure is
left out. Everything past the post is NQ34. Planned in `REVIEW.md`, built,
cold-reviewed, rebuilt, the humanizer and Russian checklist pass, then a
final read. No CSS or JS change.

- **Grammar.** Hero: hear's ladder («Вчера я выпил кофе.» / "Yesterday I
  drunk coffee." / "Yesterday I drank coffee."). 01: the three forms,
  eight sentences (drank, did … drink, have drunk, drunk as пьяный), a
  footnote on did and didn't. 02: the post's two reasons and Fix A (the
  jaw) as the lede, Fix B's i → a → u chain as `.pull` rows and the drill
  as the closing line. 03: the ear test, two items the other way (have
  drank, did … drank).
- **Cold review fixes:** "easier to say" overclaimed the post's
  «привычнее»; the second reason lost "it comes to mind first"; "he's
  drunk" right after "I've drunk" read as has; had was missing; the
  contact lede's "so people rarely notice them" didn't follow; «формы
  сбиваются»; the table caption. Not applied: the shared test heading and
  section labels.
- **Final read fixes:** the past-tense rule three times on the first
  screen; пьяный twice in one lede; a «привычнее … привычнее» repeat.

## Note: cook / cooker (2026-12-01, `feature/note-cook`)

The twenty-fourth note, from Igor's post of 9 September (`BACKLOG.md`
#21) and its slide. Everything past the post and the slide is NQ33.
Planned in `REVIEW.md`, built, cold-reviewed, rebuilt, the humanizer and
Russian checklist pass, then a final read. No CSS or JS change.

- **Vocabulary.** Hero: serial's ladder ("I'm a cooker." / «Я плита.» /
  "I'm a cook."). 01: eight phrases, a person or a thing (cook, cooker
  for the stove and in rice / pressure cooker, the post's builder, dancer,
  singer); a footnote that cooker for the stove is British. 02: the
  post's -er habit, the slide's line as the heading, its appliances as
  `.pull` rows, the post's "thousand small things" as the closing line.
  03: the ear test.
- **Cold review fixes:** "one more cooker in the kitchen" was right (an
  extra stove); the contact lede said cooker follows the pattern; "the end
  of a few kitchen appliances"; the table said "words" over sentences;
  "an appliance" five times (a printer and a timer aren't kitchen
  appliances: now where each lives); "a rice cook" swapped for a forward
  error; "The printer is out of ink" tested nothing; «носителей языка»;
  «Cook — и глагол, и человек».
- **Final read fixes:** "the person who cooks is a cook" three times on
  the first screen; "a few more like it" listed cooker itself.

## Note: angry with (2026-12-01, `feature/note-angry`)

The twenty-third note, from Igor's post of 13 August (`BACKLOG.md` #33)
and the four pages of his carousel "Angry on???" (renamed into page
order). Everything past the post and the slides is NQ32. Planned in
`REVIEW.md`, built, cold-reviewed, rebuilt, the humanizer and Russian
checklist pass, then a final read. No CSS or JS change.

- **Grammar.** Hero: hear's ladder («Ты на меня злишься?» / "Are you
  angry on me?" / "Are you angry with me?"). 01: page 3's rule and memory
  trick; page 3's six sentences, page 4's team question and "angry with
  myself"; a footnote scoping page 3's "never use ON". 02: page 2's НА =
  ON and the post's advice; `.pull` rows with other на verbs. 03: the ear
  test, pages 1 and 4.
- **Cold review fixes:** the table said "злиться на" but three rows used
  из-за (now all на, which makes the lesson); «Чувства делят» (calque);
  the RU standfirst called the preposition the mistake; the footnote's
  "on appears only in on someone's behalf" (angry on the phone) and
  "mad at" (American only); the why's first row repeated the topic (now
  complain about); "upset with" without be; B2 said twice; two right test
  items copied the table; «злы на».
- **Final read fixes:** RU heading, lede and standfirst named the
  non-person case three ways; the EN caption opened on lowercase Russian.

## Note: recipe / receipt (2026-12-01, `feature/note-recipe`)

The twenty-second note, from Igor's text-only post of 12 August
(`BACKLOG.md` #34): the hostel owner's son who thought чек was recipe.
Everything past the post is NQ31. Planned in `REVIEW.md`, built,
cold-reviewed, rebuilt, the humanizer and Russian checklist pass, then a
final read. No CSS or JS change.

- **Vocabulary.** Hero: serial's ladder ("Can I have the recipe?" /
  «Можно рецепт?» / "Can I have the receipt?"). 01: eight Russian phrases
  (recipe, prescription, receipt, the bill / US check, "confirm
  receipt"). 02: the shared Latin recipere, рецепт meaning recipe but
  spelled like receipt; `.pull` rows with each word's sound, IPA in
  `ipa()` (the mono face has no IPA glyphs; the first build fell back).
  03: the ear test, one item the other way round.
- **Cold review fixes:** "the receipt for that cake" was a right
  sentence (proof of purchase), now banana bread "I want to bake it";
  the standfirst added "more and more puzzled" and dropped the third
  "recipe"; the table caption said every row had рецепт or чек; the
  descriptions claimed a frequency; the why's "sounds like each of them";
  [рЭсэпи] → his [рЭсипи]; "a recipe for success"; «говорит, как
  приготовить» (calque); "in case you want to return it" had no
  antecedent.
- **Final read fix:** the silent p was said three times on the first
  screen; the standfirst now just names чек → receipt.

## Note: redact / edit (2026-12-01, `feature/note-redact`)

The twenty-first note, from Igor's post of 7 October (`BACKLOG.md` #3).
The post's picture is a press photo, not his, so the note uses none of it.
Everything past the post is NQ30. Planned in `REVIEW.md`, built,
cold-reviewed, rebuilt, the humanizer and Russian checklist pass, then a
final read. No CSS or JS change.

- **Vocabulary, variant's shape.** Hero: the entry figure (redact
  /rɪˈdækt/; looks like редактировать; means his цензурировать; say
  edit). 01: eight everyday phrases with редакт-, the root marked. 02: the
  sound-alike, the Latin root, his story of the blacked-out files; `.pull`
  rows where redact is right (names, a redacted version, secrets in
  logs). 03: the ear test, five wrong, three right.
- **Cold review fixes:** "redact is for one job only" (dictionaries still
  give an old "edit" sense; now "in everyday English"); "whatever you'd
  say with редакция" contradicted row 8 (новая редакция = revised
  version); "the logs redact passwords" (logs don't act); «Сказали
  redact» read as past tense; the root line's "so" made the shared root
  the cause; the files "came out" (the post says they were all over the
  news), "most of them blacked out" softened; «вымаранными»,
  «маскировать»; "to improve a text is to edit it".
- **Final read fix:** «получите» twice in a row (headline, standfirst).

## Note: upper / higher (2026-11-30, `feature/note-upper-higher`)

The twentieth note, from Igor's post of 18 August (`BACKLOG.md` #32) and
the seven pages of his carousel "Higher vs Upper" (the files renamed into
page order). Everything past the post and the slides is NQ29. Planned in
`REVIEW.md`, built, cold-reviewed, rebuilt, the humanizer and Russian
checklist pass, then a final read. No CSS or JS change.

- **Vocabulary, with the ear test.** Hero: the ladder (you say "I want an
  upper salary." / they hear «Хочу верхнюю зарплату.» / say "a higher
  salary"). 01: the post's two definitions and six pairs, higher | upper
  (page 06, page 04's jaw, the post's floor, aim higher / upper class),
  then a footnote on fixed phrases. 02: one question, "Can you add than?",
  and upper only before a noun; `.pull` rows from Russian, page 05's lip
  first. 03: the post's two wrong sentences, page 05's lip, five more.
  Contact: page 07's line.
- **The first draft's test was wrong.** "Is there a lower one?" breaks
  because lower is also the comparative of low: lower prices and a lower
  security level exist, so the test pointed readers to upper on three of
  the test's wrong items. The question is now whether you can add than.
- **Cold review fixes:** that test; "always" a hidden lower (the upper
  hand, a stiff upper lip; now "usually"); "fixed top half" (the upper
  atmosphere isn't a half); "a salary can only be more"; «сравнительная
  степень»; the stand-first's "…play games, used to mean" misparsed as
  habitual used to; "Prices got higher" changed two things at once; three
  table cells were fragments.
- **Final read fixes:** "a cavity in her upper jaw" (cavities are in
  teeth; now surgery on the jaw); "hidden" lower part → implied; "the
  upper hand" means having the advantage; the post's "both describe
  something placed higher up" was circular ("both point upward");
  «частая… часто» side by side; "more than it was" didn't fit position.

## Note: percent / percentage (2026-11-30, `feature/note-percent`)

The nineteenth note, from Igor's post of 26 August (`BACKLOG.md` #30) and
the two pages of his carousel "Percent vs Percentage". Everything past the
post and the slides is NQ28. Planned in `REVIEW.md`, built, cold-reviewed,
rebuilt, the humanizer and Russian checklist pass, then a final read. No
CSS or JS change.

- **Vocabulary, with the ear test.** Hero: the ladder ("A high percent of
  clients asked for a refund." / "A high percentage…" / "Only 15 percent…",
  with a number). 01: the post's rule and six pairs in one frame (the
  post's pair, page 01's budget, four more), then a footnote on what the
  rule leaves out (American "a high percent" / "what percent", percentage
  points, British "per cent"). 02: page 02's portion trick, with three
  `.pull` rows from Russian. 03: page 01's five sentences plus three.
- **The ear test's habit line isn't de-duplicated** (`main.js` joins every
  miss's `data-habit-*`), so each wrong item needs its own label: shared
  "percent with no number" labels would read out twice. Each now names its
  Russian phrase, as the other notes do.
- **`both()` writes attributes,** so markup inside it (an `<em>`) shows up
  as literal text; the pull asides use quotation marks.
- **Cold review fixes:** the portion trick breaks on "high" ("a high
  portion" isn't said; the lede adds proportion); the pull asides read as
  sentences ("users works"); "with a number, or the % sign" was muddled;
  "always" needed the American hedge; two test items repeated table rows;
  "or 40 percent" implied the same thing as two points; calques ("put an
  equals sign", "good ground for a post", «покрывает оба слова»); "yesterday"
  on a note read months later; the contact text said the question came in a
  lesson, which the post doesn't.
- **Final read fixes:** "casual American speech" and "most usage guides"
  overstated it; two of page 01's sentences lightly reworded ("employees in
  your company work remotely", "The company's revenue… last quarter"); the
  settings pair's article; «в относительном выражении»; «подставьте portion
  на место этого слова».

## Note: fun / funny (2026-11-29, `feature/note-fun-funny`)

The eighteenth note, from Igor's post of 28 August (`BACKLOG.md` #29) and
seven of the eight pages of his carousel "Fossilized mistakes" (page 02
was never uploaded; the files renamed into page order). Everything past
the post is NQ27. Planned in `REVIEW.md`, built, cold-reviewed, rebuilt,
the humanizer and Russian checklist pass, then a final read. No CSS or JS
change.

- **Vocabulary, with the post's own method as practice.** Hero: the ladder
  (you say "My vacation was funny." / they hear «Отпуск был смешной. Или
  странный.» / say "My vacation was fun."). 01: page 03, six minimal pairs
  (the same frame on both sides, glosses under each phrase as on used to).
  02: page 05's brain line, then page 04's three reasons as `.pull` rows
  with Igor's Russian. 03: page 06's steps as the lede and two columns to
  say out loud, three sentences a word as page 06 asks (page 07's four
  plus one each). Contact: page 08.
- **Cold review fixes:** "a laugh" means fun in British English (funny is
  now "amusing, or odd"); funny didn't always mean something went wrong;
  five of six pairs had different subjects (now minimal pairs); "three
  things keep the old choice alive" made knowledge a cause (now "why a
  correction alone doesn't work"); "Start with these" contradicted page
  06's «про свою жизнь» (now "These are mine; say yours"); the writing step
  was lost; "today" was added to the schedule (dropped); the Russian gloss
  for fun changed four times.
- **Final read fixes:** the English headline's "not the fix" against the
  section label "The fix" (now "not the correction"); «она смешная» can
  read as ridiculous («смешно шутит»); a dangling "Speaking fast, your
  brain…"; page 06's real point, don't write the right word on its own,
  was missing; the schedule now page 07's "tomorrow, and again in a week";
  the video pair now matches.
- **Checked:** both themes and languages at 375 and 1280, no overflow, no
  console errors; `tests/test_notes.py` passed.

## Phone fixes from the mobile review (2026-11-30, `feature/mobile-touch-fixes`)

A review of the phone version as an Apple designer would see it, then a
second pass that re-checked every suggestion against the code, these notes
and fresh measurements. Measuring at the full 852px screen height was the
first pass's mistake: Safari leaves about 660px visible on an iPhone 15, and
that alone retired the "portrait cut off on the first screen" point. Four
held; the rest were dropped or left to Igor (the two-row masthead, which is
C5's decision; the dock wrapping at 320px in English only).

- **Contact hints at 4.5:1.** `.ch__hint` and `.contact__via` were `--fg2`
  at `opacity: .75`: 3.26:1 on cream at 12.5px. Light needs about .93 to
  clear 4.5:1, so the opacity is gone in both themes (5.45:1 cream, 7.97:1
  charcoal). The tier still reads quieter by face, size and its own line.
- **No hover left behind by a tap.** A touch browser keeps `:hover` on the
  last thing tapped. After a tap the theme switch kept `.tool`'s green
  underline, which reads as the masthead's "you are here" mark, and an
  unticked "Test yourself" box kept a darker edge than its neighbours.
  `.tool:hover` and the `.ear__box` hover now sit under `@media (hover:
  hover)`. The other ungated hovers were left: they are on links that leave
  the page, or (the scroll cue) scroll themselves off screen.
- **"RU" is a 44x44 target on touch.** It was 28x38; a tap 6px off either
  side hit nothing. `padding: 14px 12px` with `margin: -3px -8px` on a
  coarse pointer: the target grows, the layout box doesn't. The masthead is
  pixel-identical to main at 320, 375 and 1280 in both languages.
- **The figures keep two left edges on a phone.** `.creds` free-wrapped, so
  chess put its second column at 137px in the first row and 169px in the
  second, and climbing ran 2+1+1. Below 720px it is a two-column grid; a
  lone last figure spans the row; `align-content: start` keeps each label
  under its own number when a neighbour's label wraps; labels at
  `line-height: 1.4` there, since half a phone's width wraps the longer ones.
  Desktop untouched. Still open: between 720 and ~1000px the flex row can
  wrap 3+1 (climbing EN at 768); not a phone width, left alone.
- **Tests.** `tests/test_touch.py`: hint contrast on four pages and both
  themes, no underline after tapping the theme switch, the 44px RU target at
  320/375/393 in both languages (not reaching the theme switch), and the
  figures' two left edges with labels under their numbers. Run against main,
  13 of its 21 fail, each on the fault it guards.
- **Checked:** whole-page diffs against main at 375 and 1280, both themes,
  reduced motion: only the hints, the figures (phone) changed; the rest of
  the diff was photos and the fitted handwriting caught mid-load on one
  side. No console errors, no horizontal overflow.

## Notes in the phone masthead (2026-11-30, `feature/phone-notes-link`)

Notes had grown into a big part of the site but had no place in the phone
masthead: from 940px only, otherwise the footer. Igor: "maybe the Coaching
word is not necessary, or could be reworked to allow for a notes link."

- **Measured first.** "Notes" needs ~66px (EN) / ~86px (RU, «Заметки») with
  its gap and touch target; the phone rows had 20px free at 320 and 75px
  at 375. Squeezing it in failed; the inline caption was what held the room.
- **Two variants mocked on the real page** (drop "Coaching" / keep it as a
  heading over the icons). Dropping it would have undone J9: the three
  icons with no visible name, which touch readers never get from aria-label.
  Igor chose the heading.
- **The caption is a heading over the icons at every width.** The ≥603px
  rules (11px heading on a hairline bracket spanning exactly the three) now
  have no media query; the coarse-pointer tuck into the icons' 10px padding
  is `(pointer: coarse)` at any width. The phone-only 13px inline sizing is
  gone. Desktop and tablet are pixel-identical to main at 603, 768, 900,
  1024 and 1280 (home, chess, notes; EN and RU).
- **Notes closes the phone row** (`.tools__notes` shown ≤602px), 18px from
  the icons, 81x49 on touch via the RU trick (padding 14px, margin -3px,
  phones only so the desktop row's underline doesn't move). Its ::before
  still reserves «Заметки», so EN and RU are the same width. On notes pages
  it carries the existing aria-current underline.
- **Heights.** Touch: 140px at rest, unchanged (`--head` untouched); 128px
  scrolled, up from 120, because the scrolled row gap is 14px, not 6px: the
  heading needs it. The heading clears the wordmark's ink by 5px at rest and
  9px scrolled. With a mouse (a narrow desktop window) the icons carry 4px
  padding, the heading rises 8px higher, so the rows stand 18/22px apart.
- **Tests.** `test_phone_masthead_is_two_rows` now asserts Notes in row 2,
  the heading over the icons and clear of the mark's ink;
  `test_caption_is_a_heading_over_exactly_the_three_icons` runs at 320, 375
  and 602 too, checked against the glyphs (the touch tuck sits inside the
  icons' padding); the old "phone caption stays in the row" test became
  three Notes tests (on screen at 320-602 with a 44px target, same width in
  both languages, current on the notes).
- Not done: Notes in the 603-939px row (tablets), which still has no room;
  the footer link remains the way in there.

## The notes strip (2026-11-30, `feature/notes-strip`)

Option C of the phone review's Notes mockups, after Notes got its place in
the phone masthead: a link only helps a reader who already knows the notes
exist, and on a phone people scroll rather than open the bar. The strip
shows what is inside.

- **Where.** Home, under "See me at work" in #origin; the English page, in
  place of the "More mistakes: notes from the lessons" link at the end of
  the specimens (that wording is now the strip's heading there). Home's
  heading is the notes' own title, "Notes from the lessons" / «Заметки с
  занятий». No new copy beyond the count.
- **Generated.** `tools/notes/build.py` (`build_strips`) writes it between
  `<!-- notes:strip -->` markers, as it already does for the share card: the
  three newest in ORDER, and the count ("20 notes" / «20 заметок», with
  Russian plurals in `ru_count`). A new note therefore changes the home and
  English pages; `SITE-PLAN.md` H4's checklist says so (republish the
  artifact). `test_the_notes_are_up_to_date_with_their_generator` now
  copies and checks both pages.
- **Nothing new to look at.** The heading is the "See me at work" link
  (`.proof__link`, its travelling arrow), with the count under it in mono;
  each card is a ledger row's kind, amber/green mistake line and italic rule
  (`.ledger__kind/__spec/__title`, the screen-reader "Incorrect:/Correct:"
  labels included); the row is the method cards' (sideways scroll and snap
  below 900px, the next card peeking in, hairlines between, the outer two
  on the content edge); three across from 900px. Reveal on the whole block.
- **Bug caught by the suite, not by eye.** The `.vh` labels are absolutely
  placed; with no positioned ancestor inside the scrolling row, the ones in
  off-screen cards escaped it and widened the home page to 574px at 375.
  A full mobile emulation (`is_mobile`) hid it; the suite's has_touch-only
  context showed it. `.nstrip__card { position: relative }` holds them.
- **Tests** (`tests/test_notes.py`): the three newest on both pages and the
  count, the Russian plural on the page and in `ru_count` (1/2/5/11-14/21/
  22/101/111), the phone row scrolls while the page doesn't (320-393, EN/RU)
  with the arrow on the heading's row, three across on desktop, the
  screen-reader labels and del/ins marks.
- **Suite.** Three `test_layout.py` tests found the photo link by bare
  `.proof__link` / `.proof__arrow`, which the strip's heading now shares;
  they are scoped to `.proof` (the photo band), unchanged in what they
  assert. Seen once: `test_masthead_and_footer_match_the_english_page`
  failed on four notes pages because the lockup still carried `is-drawing`
  when read; it passed on the rerun (a timing flake, like
  `test_collage_view_switcher`).

## The chess and climbing tables (2026-11-30, `feature/discipline-scenes`)

The contact section's engraving (§05 on home and English, §04 on the
discipline pages) was the English table on all four pages, coffee cups
included, so the chess and climbing pages showed an English lesson. Igor
asked for a version per discipline in the same style. Three ideas each were
drafted on a private page (https://claude.ai/artifact/4YEGpG6q4MdSmydRQUc5Qv);
**Igor picked chess B and climbing B.**

- **Chess (`chess-table`).** A café table on one pedestal, a game a few
  moves in, the coach leaning over it with his chin on his fist; the chair
  opposite, on the white side, is the reader's. A full starting position was
  tried and dropped: side-on, eight files deep, it blurs into two clumps at
  spot size.
- **Climbing (`training-board`).** A training board side-on, like the
  tables: kicker, the face leaning out forty degrees, holds standing off its
  underside, the two start holds ringed in `--ink-target`. It runs out of
  the top of the picture: a first draft hung it from a post and beam, which
  read as a gallows. The coach sits on the mat looking up at it; beside him
  a second pair of shoes (the still life's, half size, strap in plain ink
  rather than amber) is set out for the reader. Kept at floor level because
  the page's §02 plate is already a climber on a wall.
- **Generator.** Both in `tools/engraving/vignettes.py`, same 640x320 frame
  as `empty-chair`. New there: a `mid` layer on `Plate` (each piece is its
  own paper + ink group, drawn back to front, because the shared layers
  can't occlude one object with another); `piece()`/`board()`; `hold()`;
  the shoe outline hoisted to `shoe_outline()` for reuse. The six existing
  vignettes regenerate byte-identical.
- **Piece colours.** Plain ink would swap the sides in charcoal and give the
  reader black. `.piece--w` / `.piece--b` take their fill from the theme
  pair instead, so white is always the lighter, black the darker; no new
  colour.
- **Markup.** The figures keep the slot's class, `vig--empty-chair` (it sizes
  the slot and the notes' build cuts it by that name on the English page),
  plus `vig--chess-table` / `vig--training-board`. The contact section is
  not under `test_seams.py`, so nothing else had to change. `style.css` key
  20261130d on all four pages; notes regenerated for the key.
- Verified at 1280 and 375 (touch), cream and charcoal, EN and RU, reduced
  motion: the reveal runs and ends at `clip-path: inset(0)`, no console
  errors, no horizontal overflow; white pieces are the light fill in both
  themes.
- **Review pass, same branch.** (1) Under 900px the slot's `16vw` height
  pinned at its 130px floor and drew every contact scene at 260px wide in
  a 335-691px column, smallest where the detail is hardest to see; it now
  takes the column's width up to its desktop 400px (335px at 375, so about
  30% larger). That applies to all four pages, English table included. (2) White had no queen;
  a chess coach's reader shouldn't sit down a queen behind. (3) The
  coach's arms on the mat crossed his shins; they now wrap them, hands
  clasped. (4) The shoes, this scene's empty chair, up from 0.46 to 0.58
  scale. (5) CLAUDE.md's four-page rule said the contact section was a
  copy on all four pages (and that `test_seams.py` checked it; it checks
  only masthead and footer); it now says the scenes differ on purpose.
  `style.css` key 20261130e.

## The contact scene's place (2026-11-30, `feature/contact-placement`)

Igor asked whether the contact engraving sat in the best place. The section
was right (the seat beside the ask); its spot inside it wasn't. At 1280 it
sat alone bottom left under the text while the portrait's column ended
~380px higher, an empty block; on a phone it came after the text and
straight before the portrait, two pictures stacked at the section's end.

- **Markup.** On English, chess and climbing the scene is now the third
  child of `.contact__head` (after the text and the portrait), with
  `.contact__head--scene` on the head. Home keeps its own layout
  (`--chair`); the notes build strips the modifier with the scene
  (`note_contact()`, a `must_sub`, so it stops if the English page changes).
- **Under 900px** the portrait comes up beside the CTA (the notes' ending's
  pattern, `.contact__text { display: contents }`), 96-140px wide, and the
  scene closes the section on its own. Chess at 390: about 270px shorter.
- **900-1279px** unchanged: the scene under the text. The right column
  (220-290px) is too narrow to hold it at a readable size.
- **From 1280px** the scene is in the portrait's column under the photo,
  `justify-self: end` at 400px, reaching left into the column gap. Safe
  because the lede stops at `--measure`: measured 80px or more of clear space
  to the nearest line of text, EN and RU, 1280-1920. `grid-template-rows: auto 1fr`
  keeps the text's height from pushing the photo's row down. The section
  is ~130px shorter at 1280 and both columns end together.
- Placement is grid only (the scene is a `.reveal`). `style.css` key
  20261130f.

## Copy corrections (2026-12-04, `feature/copy-corrections`)

A review on 2026-12-04 read every page's copy against the facts. Igor chose
to start with the four sentences that were wrong or pointed at nothing. Each
is fixed in both languages; the Russian is a draft for Igor.

- **/english/, "Reflexive carried across"** (NQ10, now closed). The why
  called чувствую себя a "reflexive ending built into the verb", but себя is
  a separate word (see the `feel` entry above). Now "a separate reflexive
  word", «отдельным возвратным словом». Like the old sentence, it doesn't
  name the word the reader adds, which the page keeps hidden until asked.
- **/english/, load management.** "It costs you six more months on a
  plateau" put a number on something nobody measured. Now "the plateau just
  gets longer" («и плато затянется»).
- **/climbing/, load management.** "Climbers call it the crux": the crux is a
  route's hardest move, not the right training load. Now "Climbers call it
  projecting: routes just past what you can send" («Скалолазы называют это
  проектом…»).
- **Photo view, climbing.** The lede pointed at a readout that went when the
  home page got its doors (2026-10-31), and at "the photo" of a board, in a
  group that now has six photos. Now it says where the grades get earned: in
  the gym, on rock and on the board.

Checked: EN and RU, light and dark, 375 and 1280, motion on and off. Each new
sentence shows at full opacity, the old ones are gone from the pages, no
console errors, no sideways scroll. Suite: 963 passed before and after.

Merged to main and pushed 2026-12-04; artifact republished.

## Developer fixes (2026-12-04, `feature/developer-fixes`)

The second batch of the 2026-12-04 review: what the site does wrong under
the hood. Measured on the deploy build (`build.sh`, gzip) as a throttled
phone (412px, 150ms latency, 1.6Mbps, 4x CPU), main before and the branch
after. Local numbers run below the live site's (no TLS, no CDN hop), so
compare them with each other, not with the live baseline (2.9s).

| | main text appears | layout shift EN | layout shift RU |
|---|---|---|---|
| home | 1.61s → 0.81s (= first paint) | 0.015 → 0 | 0.047 → 0.003 |
| /english/ | 1.58s → 0.77s | 0.113 → 0 | 0.039 → 0.004 |
| /chess/ | 1.62s → 0.78s | 0.080 → 0 | 0.036 → 0.008 |
| /climbing/ | 1.59s → 0.78s | 0.015 → 0 | 0.089 → 0.005 |

- **Hero text no longer waits for the scripts.** Everything in a hero was a
  `.reveal`, hidden until `main.js` ran, which on a phone is after GSAP and
  Lenis download: the main paragraph appeared ~0.8s after first paint. The
  hero now has no `.reveal` (all four pages, and the notes' heroes through
  `tools/notes/build.py` and `lib.py`; a note's figure keeps its own, since
  its drawing is keyed to it). The headline's line-mask entrance is the
  hero's motion.
- **Back keeps the reader's place.** `theme.js` turns the browser's scroll
  restoration off so a refresh opens at the top. That also sent Back to the
  top whenever the browser reloaded the page instead of using its
  back/forward cache (a phone short of memory drops it). Now a
  `back_forward` navigation gets `scrollRestoration = 'auto'`, and
  `buildReveals()` shows every reveal above the restored place at once (on
  the first scroll event, or at load). Headless Chromium can't use the
  cache, which made it the test bench: 2400 → 2424, 3000 → 3024, 2000 →
  2024 (the browser's own restore, which keeps a 24px anchor offset). The
  home mark is left to draw when it comes into view, as on a cold visit.
- **No Cyrillic font on English pages for hidden words.** Three zero-height
  width reservers in the masthead carried Russian strings («Заметки»,
  «напишите мне», and «Направления», which was already overridden). Hidden
  text still downloads its font, so every English page fetched Inter's
  Cyrillic file (19KB). They now reserve fixed widths measured with the
  fonts loaded (5.5794em, 6.3073em); the row's positions are unchanged to
  the pixel. /english/ and the notes still load it, for the Russian they
  show. The Notes underline is now the width of the word showing (it was
  always as wide as «Заметки»).
- **Stand-in fonts sized to match.** The font swap rewrapped the first
  screen: the hero paragraph gained a line on /english/ and /chess/, and
  the /chess/ headline its second line. New `@font-face` stand-ins in
  `style.css`: Georgia scaled to Lora (105.8% upright, 108.7% at 600,
  100.2% italic), Times New Roman to Lora's Cyrillic (115.3%, 117.1%,
  114.3%), and Arial to Inter (106.5%) on `.stand` only, since in capitals
  scaled Arial runs ~6% wide (why it was dropped from `--sans` on
  2026-11-27). Ratios measured on the site's own headlines and paragraphs;
  the first try, from paragraph text, underestimated the headlines (1.5%
  against a real 4-8%) and left /chess/ at 0.033. Android has neither
  Georgia nor Arial nor Times, so there the faces fail and the stacks run
  as before.
- **Not done: font preloads.** Preloading Inter (and Lora) cost first
  paint 100-150ms and fixed the /english/ shift only when the download won
  the race. The stand-ins fix it every time, so the main pages don't
  preload (the notes keep theirs).
- **The footer clock.** `main.js` unhides "· 16:29 local time" once it
  has the time, which rewrapped the footer row: 0.008 of layout shift on
  every page, though the footer sits under the page. It now holds its place
  invisibly while scripts run ("00:00" stands in).
- **The masthead's ground spans the window.** It was painted on the bar
  itself, which is the 1320px content column, so on a wider screen text
  scrolled past beside the mark. A `::before` now paints it from edge to
  edge, and the reading-progress line runs the same width; the bar's
  content and markup are unchanged (`test_seams.py`).
- **The mark draws once per visit, in 0.9s.** It drew 1s per stroke, back
  to back, on every page. Now `.45s` per stroke on `--e`, `.22s` apart,
  the home mark's own rhythm, and `main.js` sets a `sessionStorage` flag
  that `theme.js` turns into `.mark-drawn` before first paint, so later
  pages in the tab open with it drawn.
- **One rule per boundary.** Lists drew a rule under their last item and
  sections draw one on top, so where a list ended its section two
  hairlines stood 88-158px apart with nothing between: after the
  specimens, the notes strip, the who-rows, the notes ledger, and in the
  notes the pull lists and 13 tables. A list's last item now leaves that
  rule to whatever comes next (`style.css`, under `.sec`).
  `tests/test_rules.py` scans the rendered pages for any two rules with
  nothing between (16 cases; 14 of them fail on main).
- **Not done: moving the engravings out of the HTML.** Inline SVG is
  57-72% of a page raw, but gzip takes the four main pages to 46-59KB. Only
  the drawings repeated across pages would gain from a shared cached file:
  the chain (16KB compressed, four pages) and the footer clock (6KB, all 34).
  That is ~22KB, about 0.1s on a slow phone, saved on the second and later
  pages of a visit, and nothing on first paint. Against it: the engravings
  are styled by the page's stylesheet, which can't reach into a shared file,
  so the generator and the theme switch would need rework. Left for G5 if
  the numbers ever call for it.

Cache keys: `style.css`, `theme.js`, `main.js` → `?v=20261204a`; notes
regenerated.

Checked: home, the three pages, the notes index and a note; EN and RU,
light and dark, 375, 1280 and 1920, motion on and off (108 loads): no
console errors, no sideways scroll, hero text at full opacity on the first
frame, the masthead ground the full window wide. Suite: 963 passed before;
979 after (16 new in `test_rules.py`). One test changed:
`test_hero_foot_is_visible_at_rest_without_scrolling` asserted the cue's
`.is-in`, the old mechanism; it now asserts what the reader gets, the cue
and paragraph at full opacity on the first screen at load, with no reveal.

Merged to main and pushed 2026-12-04 (bb7670f); artifact republished as v74.

## The rest of the copy (2026-12-04, on `main`)

Batch 3 of the 2026-12-04 review, built straight on `main` at Igor's
request. Russian lines are drafts for him to check.

- **One verb for the one action.** The discipline heroes' "Book a free
  trial lesson/session" opened a Telegram chat, and a booking calendar is
  on the not-doing list. Now "Message me for a free trial lesson" (climbing:
  "session"); RU «Написать мне — первое занятие бесплатно». The Telegram
  prefills still say "book": that is the reader's own message.
- **The easiest yes, up.** Each discipline page's smaller first step (the
  voice message, the lost game, the clip) moved out of the end of the lede
  into `.contact__alt`, right under "Opens Telegram". `note_contact()` in
  `tools/notes/lib.py` strips it, so the notes still have no smaller step
  (Igor, 2026-11-20).
- **Home §01 says "pick one" once.** It said it four ways in a screen and a
  half. The paragraph is cut to "English, chess and climbing: one stroke of
  the mark for each. Open yours to see the mistakes I fix and who I coach.";
  the hand-written "Choose your discipline" hint and its CSS are gone; the
  hero cue reads "Three disciplines". The section is ~140px shorter at 1280.
- **Microcopy.** "Tap" → "Pick" (nobody taps on a laptop); "The full note" →
  "Read the full note"; the "I can teach anywhere." caption (a claim among
  descriptions) → "Starting an online lesson from a bench in a Yerevan
  square."; the photo view's lede, which repeated its h1, is cut (the h1
  takes its bottom margin); the channel sublabels in one voice ("Messages,
  any time" / "Posts about English", or "Coaching profile" on chess and
  climbing, which already said that / "Climbing, tendon and nerve rehab");
  the name story from 51 words to 28.
- **House style: British, no Oxford comma.** memorized → memorised (×3),
  afterward → afterwards, Over-gripping → Overgripping (the spec text already
  said that), and the two Oxford commas (home §02, the photo view).
- **Russian.** Climbing door «лезет» → «лазает»; the home hero's
  «не застреваешь» → «не застреваете», the site's «вы».

Cache key: `style.css` → `?v=20261204b`; notes regenerated.

One test changed: `test_origin_mark_holds_still_for_the_hover_states`
scrolled `#origin` into view, which centres the whole section (doors, notes
strip, name story). With §01 shorter that point fell below the mark, the
mark sat above the viewport and never drew. It now scrolls to the mark.

Checked: home, the three pages, a note and the photo view; EN and RU,
light and dark, 375 and 1280 (48 loads): no console errors, no sideways
scroll. Before/after shots at 1280 and 390. Suite: 979 passed.

Committed to main and pushed 2026-12-04 (750db2a); artifact republished as v75.

Follow-up 2026-12-05 (Igor): the RU §01 line «Откройте своё: там ошибки…» → «Под каждым направлением: ошибки…» («там» dropped, it doubled the place).

## Chess and climbing hero lines (2026-12-05, on `main`)

Igor's rewrite, in his own voice ("Привычки пускают корни и помочь
избавиться от них это моя работа"), after the chess hero read as copywriting
(a mirrored headline, a "name it, train it" slogan the English page also
uses).

- **Climbing hero paragraph**, second sentence, EN and RU: "Habits take
  root, and helping you get rid of them is my job." / «Привычки пускают
  корни, и помочь избавиться от них — моя работа.»
- **Chess headline**: "You keep losing / the same game, / just in different
  openings." / «Вы проигрываете / одну и ту же партию, / просто в разных
  дебютах.» («и ту же» held together with non-breaking spaces: at 375 the
  line broke between «ту» and «же».) Paragraph: "When your rating stops
  moving, it's usually a few habits losing you the same games. Finding them
  in your games and training them out is my job." / RU to match. The meta
  description (EN and RU), og/twitter descriptions and the share card
  (`og-chess.png`, `og-chess-ru.png`, re-exported) follow the new headline.

Checked: the chess hero at 1280, 390, 375 and 320 in both languages, no
sideways scroll. Suite: 979 passed. Artifact not republished (Igor).

Follow-up, same day: the batch-3 hero button ("Message me for a free trial
lesson/session") wrapped on phones and, as an inline-flex row, left its
arrow at the far right of a full-width label. `.page-cta` is now
inline-block text with `text-wrap: balance` and an inline arrow, so the
arrow follows the last word (14px after it at 1280, 390 and 320, EN and RU).
`style.css` → `?v=20261205a`; notes regenerated. Suite: 979 passed.

## Copy humanize pass (2026-12-05, `feature/copy-humanize`)

The whole site (four pages, 29 notes, notes index, photo view) went through
the li-human detector, the humanizer patterns and Igor's voice profile, with
each flag re-checked by an "Apple site reviewer" read. No stock AI words
turned up; the tells were templated sentences repeated across pages. Fixed:
the who-rows' shared endings ("what's actually stuck", "when it counts",
"let the rest slide. Time to fix that", "That's a reflex…", EN and RU), the
§01 intros' "which is why" tail, the English hero slogan, the method
headlines built on "the real skill / not X", the chess Retrieval body, the
home method paragraph's staged negatives and closing filler, the photo
view's chess and climbing slogans, RU ты→вы in the chess and climbing
specimens and «мы» in the agree why-line, «лезут»→«лазают», "no strings
attached" (EN only; RU «без обязательств» kept), twelve near-identical note
closings replaced by one fixed line, and the percent/third-s/upper-higher
slips. "I combine neuroscience…" left alone (B6 waits on Q4).

Every before/after is in `reference/copy-drafts-2026-12-05.md`; Igor merged
it unreviewed ("I'll figure it out later"), so treat the new lines as drafts,
especially the chess "In lessons we play those positions out on purpose",
the climbing photo line and the fixed note closing. Suite: 979 passed.
Artifact not republished.

## Design batch: one type scale, one list pattern (2026-12-05, `feature/type-scale`)

Batch 4 of the 4 Dec review, re-judged before building:

- **One type scale: built.** Each page set text at 17-20 sizes (mono alone
  in up to seven: 17, 18, 19, 20, 21 and two meta sizes). `:root` now has
  nine named steps (`--fs-label` 12 for small caps and mono meta,
  `--fs-small` 13 for sans captions, `--fs-aside` 15, `--fs-body` 17,
  `--fs-mono` 17-20 for every sentence set in mono, `--fs-mono-l` 19-25 for
  the notes index only, `--fs-serif-s` 19-22 for row and card headings,
  `--fs-serif-m` 22-28 for quotes, pull lines and next-page links,
  `--fs-title` 27-48 for section titles), and 72 rules use them by name. At
  1280px a discipline page is down from 17-20 sizes to 14, and seven of
  those are display type. Left out on purpose: display type that is sized
  to fit its own space (hero lines, the footer line, the home doors, the
  contact headline, the notes' numerals and tiles), the masthead (a fitted
  strip of controls, 11 and 13px), the handwritten labels, and `.w`, which
  is relative (`.92em`) to the text around it.
  - The contact channel names (Lora 44/600) and the "See me at work" /
    "Notes from the lessons" links (44/600) were a near-duplicate of the
    section title (48/500); they are on `--fs-title` at 500 now.
  - `--fs-serif-s` is set so the method cards keep their exact height
    (Igor asked for that section smaller on 23 Nov): at 1.7vw one card ran
    a line longer. The who-row headings come down from 23 to 20.5px with it.
  - Mono meta stays at 12px (`--fs-label`), not 13: at 13 the home doors'
    facts line wrapped on a phone and the doors stopped fitting one screen,
    and "Opens Telegram · @vitnyr" wrapped beside the contact portrait.
- **One list pattern: built, smaller than proposed.** The double rules the
  review blamed on mismatched lists were fixed on 4 Dec (`test_rules.py`).
  What was left: most lists ran their top rule edge to edge but stopped
  their item rules at the text edge, while the who-rows ran both edge to
  edge. Every list in the shared set (home method names, specimens, contact
  channels, the notes ledger) now bleeds its items the same way, so a block
  has one length of rule; the text doesn't move. (The channels' 2px top
  rule stays: it is the CTA hierarchy from Jury Pass II, and a test holds
  it.) The method cards and the notes
  strip, the site's other list pattern (a sideways row), share one rule set
  for their scrolling instead of two copies. Blocks whose top rule already
  sits on the text edge (the doors, the notes' pull lists and practice
  pairs, the listening test) were already one length and are unchanged.
- **Method cards folded into the who-row layout: dropped.** It answered a
  3 + 2 orphan row that no longer exists (five across from 1100px since
  23 Nov), and it would undo Igor's 23 Nov request to make the section
  smaller and swipeable: five rows run taller than one row of cards.

Found on the way: on a 320px phone the notes index was 13px wider than the
screen (31px with the new mono step), because each side of a specimen was
`nowrap` and "I managed to fix it yesterday" is wider than the screen on
its own. Each side is an inline block now: the line still breaks at the
arrow first, and inside a side only when that side can't fit. The au note's
word table keeps its old 16px under 400px (one local exception to the
scale): at 17px "authenticate /ɔːˈθentɪkeɪt/" no longer fit 320px.

Checked: no horizontal overflow on 7 pages at 320, 375, 768 and 1280px in
both languages, no script errors; before/after shots against `main` in both
themes and languages. Artifact not republished.

## Motion batch: better, not more (2026-12-05, `feature/motion`)

Batch 5 of the 2026-12-04 review. Built without running the suite (Igor's
call); a sweep of 6 pages x 320/375/768/1280 x EN/RU, with and without
reduced motion, found no overflow, no console errors and no stuck hero.

- **The hero is one phrase.** The headline lines and the masthead mark now
  start on the same frame (`playHero` calls `startLockmark`); before, the mark
  ran on its own 150ms timer. `D.hero` 1.05 -> 0.9, stagger 0.09 -> the shared
  `STAGGER`, no 0.15s delay. Measured settle: 1.39s -> 1.06s, mark and lines
  together. A page without a hero (notes) still draws the mark after 150ms.
- **The "you are here" underline carries across pages.** It is now a real
  element, `.tool__now`, in the three icon links and Notes (the hover line is
  still `::after`), named `tool-now` in the page view transition: chess ->
  climbing slides it between icons, home -> a discipline draws it in from the
  left. Bug found on the way: Chrome captures the page being *left* without
  restyling it for `:active-view-transition-type(page)`, so the masthead had
  never actually held still either. `theme.js` now names both by hand on
  `pageswap` and clears them on a bfcache `pageshow`.
- **The testimonials stay a marquee.** A still swipe row with arrow buttons
  was built here, and Igor preferred the marquee as it was, so it was reverted
  to main's version (markup, CSS and `initVoices` all as before). Don't
  re-propose the swipe row.
- **The theme-switch wipe was not added**: the switch stays instant.

## The method's five on home: the loop (2026-12-05, `feature/method-loop`)

Igor found home's §02 list plain (five bare names in body text under one of
the biggest headings, rows that looked like buttons and did nothing, two
thirds of the width empty). Two ideas were built and shown; he chose the loop.

- **Each name has its line.** Every row is now the name in the serif
  (`--fs-serif-m`) and its principle in one sentence, the same line that opens
  its card on all three discipline pages (`.mech__title`, `.mech__line`). On a
  phone they stack; from 900px they are one centred pair under the centred
  head, the rules still edge to edge. The closing "Each discipline page shows
  all five" line is centred from 900px too.
- **From 1024px the five sit around a loop.** A new engraving,
  `vignettes.py loop`: the chain closed into a ring of ten links, the five
  face-on ones at a pentagon's points, joined by five seen edge-on, in
  chain()'s hand and light, no accent. Each name sits beside its face-on link,
  clockwise from the top, so the lede's "each of the five below is one part of
  that loop" is drawn. Placement is `inset` maths off two variables (`--S`,
  the engraving's square; `--cy`, its middle) because each name is a
  `.reveal` and owns the transform channel. The container's height reserves
  room for the lower names (six lines in Russian at 1024px).
- **The straight chain hides beside the loop** (`#method:has(.mech__loop)
  .vig--chain`, from 1024px): two chains back to back repeated the picture.
  So the amber weak link shows below 1024px only.
- Below 1024px the loop is hidden and the rows stand; 900-1023px gets the
  two-column rows. A Russian `&nbsp;—` keeps "Слишком легко — …" from
  starting a line with a dash.
- Tests: the two row checks that measured home's §02 at 1280px now measure
  it on a phone; new checks that the five names never overlap each other, the
  line below or the screen edge at 1024/1280/1600 in both languages, and that
  below 1024px the five are rows with the chain back.
- The full suite also caught two tests left stale by the motion batch (merged
  without the suite): the phone Notes link's "you are here" check still read
  the old `::after`, now `.tool__now`; and the notes masthead comparison read
  live HTML, where `.is-drawing` lands on its own clock per page. Both now
  test the thing itself.

## Four places that sat apart from the rest (2026-12-06, `feature/out-of-place`)

After the method's loop, Igor asked which other zones looked out of place.
A section-by-section pass over every page at 1280 and 375 found four. The
first pitch for three of them would have undone earlier decisions, so each
fix works inside them. No copy changed.

- **Contact channels, every page.** Three stacked rows of 46px grey names
  with two thirds of the width empty. They stay grey and arrowless (J3,
  2026-09-12: the channels are a quieter tier than the CTA, and three tests
  say so); they are now quiet by size too. The notes' ending already had the
  answer, so it is now the one layout: names at `--fs-serif-m`, one ruled row
  of three from 1100px, stacked below that. The notes keep their single 1px
  top rule; the four pages keep the 2px tier rule.
- **The mistake rows (English, chess, climbing §01).** The explanation was a
  small grey block pinned top right; on English "Read the full note" floated
  ~100px below it, under the pair. Now the rows sit on the section head's own
  grid (1.05fr / 1fr), so each explanation starts on the lede's edge above;
  the explanation is body size; the pair spans both grid rows and the link
  sits right under the explanation. Still top-aligned (C10's test).
- **Space after the last row.** The one-rule-per-boundary fix (2026-12-04)
  took the last row's rule but left its padding, so the who rows ended 199px
  above the next rule and the chess and climbing mistake rows 183px, against
  117-135 everywhere else. The last row now gives back its padding with its
  rule (also the notes index's ledger, 158 -> 119). The who list's last row
  keeps no rule even once a pick fills `.rows__status`, and the section
  hands back that line's reserved height. Found on the way: a pick on the
  last row moved the page 13px (the status link's padding outgrew its
  reserve); its padding now takes no height.
- **Home §01's name story.** It closed the section, after the photo and
  notes strips, far from the mark it explains. It now sits right under the
  doors: on a phone the stone, then the lines, centred; from 900px a compact
  centred pair, the stone (160-200px) smaller than the Y above. This is where
  SITE-PLAN D3 puts the About block ("right after the discipline chooser"),
  so Q4's sentences join it there. §01 now ends on the notes strip, whose row
  gives up its bottom rule like the specimen groups' does.

Tests: new checks for the channel row (1100/1280, both languages, all pages
and a note) and its stacking below 1100; the note link under its
explanation; the explanation on the lede's edge; one gap after a last row
(390/1280); a pick that doesn't move the page; the name story under the
doors. The J3 rule test now checks the stacked dividers on a phone and the
row's own bottom rule at 1280. Sweep: 6 pages x 7 widths x 2 themes/languages
x motion on/off, 168 loads, no overflow, no console errors.

## The photo view as chapters (2026-12-06, `feature/photos-view`)

The photo view (`#collage`) was still the September build: label, heading,
line and three photos in a row, three times, then nothing. The rest of the
site had moved on (engravings, the section-head grid, endings with a next
step). The plan and the ideas that were dropped are in
`reference/photos-view-plan-2026-12-06.md`. Igor said yes to retiring the
6 Sep one-shape-per-group decision (mixed shapes stay, in rows of one
height) and to square crops on phones.

- **The opening** carries the hero's old still life (books with a knight, a
  coil of rope, climbing shoes: all three disciplines in one plate). It left
  the hero on 2026-11-20 only to make room for the portrait. Title left,
  plate right from 900px; under the title on a phone. A mono count, "15
  photographs", in the notes strip's "29 notes" style, not in the numbered
  label's slot, which means "section" everywhere else.
- **Chapters.** Each group is `.view__head` (label, heading, intro) and
  `.view__photos` (one 3:2 lead, then `.collage__row`s). From 1024px the head
  takes the left third and stays pinned under the bar while the photos pass
  on the right (unpinned under 640px of height). The leads show coaching
  where a photo of it exists: the bench call, over the board, coaching at
  the wall. The photos are 900px files (the three 3:2 climbing ones 1200px)
  and the originals aren't on disk, so the lead stops at the column's ~730px;
  wider would go soft on a retina screen. Climbing's `.collage__pair` is
  gone: one construct for all three groups.
- **Phone contact sheet.** Under 600px the photos after the lead are two
  across, square (`object-fit: cover`; `--crop` inline moves a crop, used
  once, for the harness frame), and open whole in the lightbox. The lead
  bleeds to the screen edges; a group's odd last photo (`--solo`) spans both
  columns at its own shape. The phone view went from 7,271px to 4,729px with
  nothing hidden and the captions kept.
- **Plate numbers.** Every caption starts with a mono `01`-`15`, the
  lightbox's order. `figcaption` used to carry `data-en`/`data-ru` itself,
  which `applyLang()` would flatten over a number span, so the words now sit
  on an inner span and the lightbox reads `figcaption [data-en]`.
- **The way on.** The view ends on the home page's three doors, word for
  word, as one ruled row (three across from 1100px), linking to the pages.
- **The view's bar** marks the group in view: its jump icon wears the
  masthead's `.tool__now` underline (`aria-current="true"`), set by an
  observer on the view's own scroll; a jump marks its target at once and
  the observer waits out the smooth scroll.
- **Lightbox.** The count sat at the top of the screen, on top of tall
  photos; it is now `02 / 15` in mono at the start of the caption row, and
  the row sits right under the photo instead of at the foot of the screen.
  Touch swipe: sideways for next/previous, down to close (pointer events,
  touch only, pinch ignored, `touch-action: pinch-zoom` so a pan never
  becomes a pointercancel). The photo now grows out of its tile: a
  same-document View Transition with the tile's and the lightbox's `<img>`
  sharing `lightbox-photo`, both snapshots `object-fit: cover` so a square
  crop opens into the whole frame without stretching. On touch the colour
  develops once it has landed (mid-flight it read as a jump). Close stays
  synchronous, as before. Off under reduced motion, without the API and in a
  hidden tab, where the old GSAP entrance runs. Checked in Chromium; WebKit
  isn't installed here, so Safari still needs a look on a real device.

**Bug found on the way:** the view's sticky bar disappeared as soon as the
view scrolled. The footer curtain's `html.js main { position: relative;
z-index: 1 }` (2026-09-26) catches the view's own `<main>` too, so the photos
painted over the bar. The bar now has `z-index: 2`, with a regression test.

Tests: the lightbox tests now wait for the grow-in (the API defers its update
by a frame or two, as the view's own route always has); the count strings
are `01 / 15`; the `.collage__pair` test became "every figure is in the
sequence, in page order"; the fetch test counts photos, not files (the
climbing lead now wants its @2x while the home strip holds the small one).
New, in `test_photos_view.py`: the opening's plate and count, the ending's
three doors in both languages, the lightbox count against the plate numbers,
head and photos side by side at 1024/1280/1600 in both languages, the pinned
head, the stacked heads below 1024, the phone sheet (squares two across, the
lead edge to edge, the solo across), the phone view under 5,000px, no
overflow at 375, the whole photo in the lightbox, the caption row under the
photo, swipe (and a mouse drag that isn't one), the transition names
released, the bar above the photos, the bar's group mark.

## The notes index as chapters (2026-12-06, `feature/notes-chapters`)

`/notes/` was one flat list of 29 notes, 6,700px on desktop and 7,000 on a
phone, with no way in by kind, a half-empty opening and a lone "01 · Notes"
label that repeated the title. The plan, the review that changed it before
building, and what was dropped are in
`reference/notes-index-plan-2026-12-06.md`. Same pattern as the photo view
the same day, so the two libraries read as one family.

All of it is written by `tools/notes/build.py` (`CHAPTERS`, `chapters()`):

- **Three chapters:** Grammar (9), Words (Vocabulary and Register, 14),
  Sound (Pronunciation and Stress, 6), newest first inside each. Grammar
  leads so the newest note is still the first row. A row names its kind
  only where it isn't its chapter's main one (Register, Stress); a kind no
  chapter claims stops the build. The headings are h3s (the hidden h2 "All
  notes" stays), each with its count on the same baseline and a one-line
  lede. The ledes and the Russian names are drafts for Igor.
- **A contents line in the opening**, under the intro: "29 notes: Grammar 9
  · Words 14 · Sound 6", the names linking to the chapters, with 24px+ tap
  targets at label size. It replaced the "01 · Notes" label, and the
  section lost its own top rule and padding: the first chapter's rule is the
  line between the opening and the list.
- **One row shape:** the mistake with the arrow on its line, the title, then
  the count line under it, at every width (the old left meta column is
  gone).
- **From 1024px** a chapter is the photo view's two columns, the head
  pinned under the fixed masthead (`--head`; the masthead only hides below
  603px) while the rows pass. `html.js` and `min-height: 640px` only.
- **The opening's engraving:** a new `notebook` maker in
  `tools/engraving/vignettes.py`. An open exercise book and a pencil; one
  written word struck in the specimen ink, the caret and the correction
  above it in the target ink. From 900px it fills the hero's empty right
  side (the hero becomes a grid there), so it adds no height. Not on a
  phone: there's no room beside the title.

**The first-screen rule decided the layout.** On a 375×780 phone the first
note's mistake line had about 90px to spare. With the contents line where
the label was and a full chapter head before the first row, it ended 56px
under the message bar. Putting the count on the heading's line got 38px
back; moving the contents line into the opening (where the photo view keeps
its count too) and dropping the section's own rule and padding got the
rest: the line now ends 12px above the bar. At 1280×800 the first note sits
30px higher than before.

Sitemap: the notes are listed in the index's order (`test_pages` compares
the two), and the JSON-LD `ItemList` follows the page and no longer claims
"newest first".

Tests: `test_every_note_is_in_the_ledger_newest_first` became "...once"
(the order moved to the new file); the generator test copies
`tools/engraving` too, which the index now needs. New,
`tests/test_notes_chapters.py`: chapter order and newest first inside each,
the contents counts against the rows in both languages, a contents link
landing under the masthead, tap targets, the kind rule, an unknown kind
stopping the build, head beside rows at 1024/1280/1600 in both languages,
the pinned head, nothing pinned without JS, stacked heads at 768 and 375,
no sideways scroll at 320 and 375, the engraving's two inks and its place
beside the title, no engraving on a phone, one rule between chapters.
Baseline on main before the change: 1043 passed.

Not in the artifact: it holds the four main pages only.

## Lighthouse pass: WebP photos, honest sizes, deferred scripts (2026-12-08, `feature/lighthouse`)

G5. Lighthouse 12.8 (mobile: simulated slow 4G, 4x CPU), run on the deploy
build (`build.sh`, minified) served gzipped like Cloudflare, three runs per
page, medians. Main before, branch after:

| page | perf | LCP | page weight | images |
|---|---|---|---|---|
| home | 92 → 93 | 2.9 → 2.7 s | 325 → 303 KB | 38 → 16 KB |
| english | 88 → 91 | 3.3 → 3.0 s | 352 → 310 KB | 80 → 38 KB |
| chess | 90 → 91 | 3.2 → 3.0 s | 339 → 314 KB | 79 → 54 KB |
| climbing | 89 → 91 | 3.3 → 3.0 s | 378 → 319 KB | 115 → 56 KB |
| notes | 95 → 96 | 2.4 → 2.4 s | 229 KB | 0 |

Accessibility, best practices and SEO were 100 on every page before and
after. First paint stays at 2.4 s (2.6 s on /english/): it is the HTML and
the one stylesheet, and the font preloads that might help it were tried
and dropped on 2026-12-04 (above).

- **Photos as WebP.** `tools/images/webp.py` encodes each JPEG in
  `assets/collage/` and `assets/portrait/` at quality 75, in colour (the
  lightbox shows colour), and keeps a WebP only when it is at most 85% of
  the JPEG: 27 of 32 are, on average about half the size. The grainy
  frames (chess-05-pieces, climb-04-crimp, chess-02-clock's small one)
  come out larger as WebP and stay JPEG. The same script wraps every photo
  `<img>` in `<picture>` with a WebP `<source>` (same widths and sizes; a
  width without a WebP keeps its JPEG). `picture { display: contents }`,
  so every rule still sizes the img against its slot. Two code changes:
  the photo view promotes the source's `data-srcset` too, and the lightbox
  takes the WebP widths when the tile is showing a WebP. The home strip's
  "three below 900px" rule counted img siblings, so it now counts the
  strip's children.
- **`sizes` that match the layout.** Measured at twelve widths: the
  discipline hero photo is about 26vw from 900px (it said 40vw, so a 1x
  desktop fetched the 900px file for a 330px slot), the pair photos 44vw
  capped at 560px, and the contact portrait about 27vw up to 140px on a
  phone (it said 216px, so a 3x iPhone fetched the 960px portrait for a
  100px slot).
- **Scripts `defer`.** They already sat at the end of the body, so in a
  browser nothing changes: deferred scripts still run before
  `DOMContentLoaded`, after theme.js's listener. Lighthouse counted them
  as blocking first paint on the short notes index; with `defer`, first
  paint there went 2.4 → 2.1 s in its model.
- **The language button's name starts with its letters**: "RU,
  переключить на русский" / "EN, switch to English" (WCAG 2.5.3, label in
  name), so "click RU" works with speech input.

Flagged and left alone:
- The wordmark link's name "Vitnyr — home" fails label-in-name because the
  visible word is six separate SVG letters. The name does contain Vitnyr,
  and the wordmark is not to be redrawn. (Unscored check.)
- Cache lifetimes: a local-server artefact. Live sends a year on
  `/assets/*`, 5 minutes on pages, 4 hours on the CSS and JS (`_headers`).
- Render-blocking style.css and theme.js: both on purpose (theme.js stamps
  the theme before first paint).
- Unused CSS (~12 KB of the 17 KB stylesheet per page): one stylesheet for
  every page; splitting it isn't worth a second request.
- The home DOM (857 elements): mostly the inline engravings.
- AVIF: no encoder here and WebP already halves the photos.

## Notes by discipline: shelves and the first long-form note (2026-12-13)

`/notes/` is now the English shelf and `/notes/climbing/` the climbing one;
a switcher under each shelf's title (the masthead's own icons, a count per
shelf, an empty shelf hidden) moves between them. Chess gets a shelf when
it has a note. A note belongs to a shelf (`shelf` in its `NOTE`, default
English), and its masthead, contact text and Telegram prefills come from
that discipline's page: `lib.Frame` replaced the module-level frame, and
every English note regenerated byte-identical.

The first climbing note, `overgrip`, is the long-form kind (`longform=True`):
a contents list in the hero, then numbered parts whose label and heading
pin in the left third from 1024px while the prose and plates pass on the
right (the notes index's chapter shape). The plates are bitmaps in
`assets/notes/overgrip/`, one per language, inverted for the dark theme;
below 600px they scroll sideways so their handwriting stays legible.
The inks keep their meaning in the prose: amber (`.mark--specimen`) on the
habit and its cost, green (`.mark--target`) on the fix and on FDP, the
plate's green tendon. The climbing page has its own notes strip.

## The climbing shelf's notebook (2026-12-13, `feature/climbing-notes-plate`)

The climbing shelf now has its own opening engraving in the English
notebook's slot (`vignettes.py route-notebook`, written in by
`tools/notes/build.py`; layout is `.vig--notebook`'s, so it shows from
900px beside the title and not on a phone). Same open book, same grammar:
the right page is a route sketch with one move struck once in amber and the better
line once in green; the left page draws the route from the side, a wall
going up into a roof with a climber hanging under it, in lighter ink
(`.vig__climb*`) so the correction leads. A chalk brush lies on the page
where the pencil lies on the English one. Picked by Igor from five
sketches and three hangboard variations; the side page, the climber's
anatomy (about 7.5 heads, arms straight, knees bent up toward the wall,
both feet on) and a design critique (one focal point, one gesture per ink,
nothing crowding the edge) came in three rounds of review.

## The overgrip note's spot figures (2026-12-13, `feature/overgrip-figures`)

Three inline engravings between the two bitmap plates of `/notes/overgrip/`
(`vignettes.py grip-trace`, `traverse`, `crimp-open`, written in by
`tools/notes/overgrip.py`'s `VIG`): the grip over a minute (the pump), the
same traverse low and high (fear, the Dutch study's setup), and a crimp
beside an open hand on one edge (the cost, before the pulleys plate). No
words inside them, so one drawing serves both languages and both themes
without the plates' invert filter; the caption carries the words. Figures
renumbered: the pulleys plate is now Fig. 5. Igor picked these from five
sketches; the crimp's forearm was straightened to hang under the hold.

## The overgrip figures get notes (2026-12-14, `feature/overgrip-polish`)

From a cold design review of /notes/overgrip/ (Igor picked points 1, 2, 4, 7):

- **Figs. 2–4 carry hand-written notes**, like the forearm and pulley
  plates. `vignettes.label()` writes an EN and a RU `<text>` (Marck
  Script, `.vig__hand`, 20 units) and the page's `[data-l]` rule shows one.
  Each note sits on a `--bg` halo (`paint-order: stroke`), and `label()`
  also cuts the ruled ground out behind it: without that, a rule showed
  between words like an underscore, worst on charcoal. Amber and green
  notes use `--amber-text` / `--green-text` (they are under 24px).
- **Fig. 2** stops the plot at x 395 so the notes stand at the line ends:
  overgrip, a lighter grip, what the hold needs, blood gets back in.
- **Fig. 3** matches its caption now: the low line runs through four solid
  holds, and the four unused ones are drawn faint. The walls are taller
  (frame 300), so "high" reads as height. The wall grain is sparser and
  faint.
- **Fig. 4, redrawn** (the rest of the review, same day): it used to show
  two mirrored hands on two walls, which read as two poles. Now both hands
  face the same way, each on an edge jutting from its own hatched wall
  face. The hands are the approved 2026-12-13 geometry scaled by 1.3 about
  the edge (frame 600x290), the A2 rings are r 15, and the notes stand
  above with leaders down to the rings: "crimp: A2 takes the load" and
  "open hand: less on A2".
- **One right edge**: the spot figures now take the column's full width,
  like the plates (`.essay > :not(.essay__plate):not(.essay__vig)` keeps
  the measure for prose only).
- **§05 order**: the A2 paragraph now sits between Fig. 4 and the pulley
  plate, so two figures no longer stand back to back.
- **Captions**: `text-wrap: pretty` on `.essay figcaption` (Fig. 4 had left
  "sits." alone on a line).
- **Phone**: a spot figure runs edge to edge, not in a sideways scroll like
  the plates. Its notes are at the right end, which a scroll would hide;
  at 375px they come out at about 12.5px.
- Not done: the sticky section label already existed (`.essay__head` from
  1024px). Fig. 1's colours (amber elbow note, green FDP) and its small
  labels are in Igor's bitmap, so they stay until he redraws it; the
  prose's green `FDP` matches the bitmap on purpose.

## The English notes, polished (2026-12-14, `feature/english-notes-polish`)

From a cold design review of /notes/ and the English notes (Igor: build
all six):

1. **The caveat lines are labelled rows.** 20 of 29 notes ended a part
   with a `.note-cite` at 14px grey, often carrying a real rule (third-s's
   "In questions and negatives…", which its own test asks about). Now
   `.note-cite--but` (exceptions: 14 notes) and `.note-cite--also` (sound
   and usage asides: 7) are set at reading size in the text ink, under the
   English column from 900px, with an italic "But" / "Also" ("Но" / "Ещё")
   label drawn by CSS per `data-lang`. On a phone the label stacks above.
   Left as plain `.note-cite`: cook's closing line, word-order's second
   (it continues the why) and the stress note's citation.
2. **Note ledes in the text ink**:
   `.hero--note ~ .sec:not(.sec--contact) .sec__lede`. In a note the lede
   is the explanation, not a gloss. The hero intro, the contact block and
   the discipline pages keep `--fg2`.
3. **Index rows show only the keyword.** `build.keyword()` keeps the count
   line's items before the first number. The counts, "a test" and the kind
   tag (Register, Stress) are gone, and so is the "29 notes:" total (the
   shelf tab already counts them). The note files keep `count_en`
   unchanged. The tests changed with the design:
   `test_a_row_shows_only_its_keyword`, and the contents-line test now
   asserts there is no total.
4. **Tighter rows from 1024px**: about 137px, down from about 175.
5. **"-ies" no longer breaks** at its hyphen: `lib._nbh()` swaps a leading
   suffix hyphen in the pull rules for U+2011.
6. **The hero card on a phone**: every "you mean / you say / say" label
   sits under its sentence (`.ladder__row` as a column below 600px).

## Overgrip Fig. 1 redrawn, and figures open full screen (2026-12-14, `feature/overgrip-fig1`)

Igor: Fig. 1 (the forearm) was hard to read. It was a 1600px PNG with its
notes drawn into the bitmap in Marck Script, shown at about 560-700px, so the
notes came out at about 10-12px, "FDS" read as "JDS", and the notes sat far
from what they named on long leaders.

- **Redrawn as an inline engraving**, `vignettes.py forearm`, in the
  vignettes' vocabulary, same composition as Igor's plate. The notes are real
  `<text>` in both languages (the `[data-l]` rule shows one), so they're sharp
  at any size and follow the theme without the plates' invert filter.
- **Two levels of note**: the plain name large (`.vig__hand--name`, 28 units,
  --fg) and what it does small (`.vig__hand--says`, 22), with FDS/FDP in the
  page's mono (`.vig__abbr`). In the 560px column that's about 17px and 13px.
- **One reading order**, elbow to fingertip, the way the force travels; every
  note sits beside what it names, on short leaders that cross nothing.
- **Colour carries the story**: FDP green from belly to tip (its note green
  too), FDS and its tendons in ink, the inner elbow the one amber mark.
  Tendons run in per-finger pairs through the tunnel, so none cross in the
  palm; FDS forks and stops at the middle joint, FDP ends at the tip.
- The forearm PNGs stay: they're still the note's thumbnail on the shelf and
  the strips.
- **Full screen** (`main.js initFigureZoom`): a click on any figure in a
  long-form note, or its corner button, opens a native modal `<dialog>`
  (Escape, focus trap, focus back to the button). Engravings are cloned as
  vectors, plates as their full bitmaps (Fig. 5 is still a 1560px PNG); the
  caption comes along. On an upright phone the figure is 900px wide and pans
  sideways. Figures sit in an `.essay__scroll` wrapper on phones, so the
  corner button doesn't scroll away; `min-width: 0` on the figures keeps the
  wrapper from widening the page (it did: 640px).
- Cache keys: style.css 20261214c, main.js 20261214c.

## Overgrip Fig. 5 redrawn (2026-12-14, `feature/overgrip-fig5`)

The pulleys plate gets the same treatment as Fig. 1: `vignettes.py pulleys`,
an inline engraving of one finger from the side (fingertip right, palm side
down) with real two-language notes. A1-A5 are named under their rings in
mono, A2 and A4 in amber; C1-C3 are the thin crossed bands between. FDS
(ink) splits at the end of A2 and ends on the middle bone; FDP (green) passes
through and runs on to the last bone. The tendon notes sit at the left end,
where the tendons run clear of the bone, so no leader crosses a bone. Igor's
two notes "FDS splits, FDP passes through" and "FDS ends here" became the
tendon notes' second lines. `note()` now also sets A1-A5 and C1-C3 in mono.
The pulleys PNGs are no longer used on the page (left in assets/).
style.css 20261214d.

Same branch, Fig. 4: Igor found the open hand unrealistic. It bent the
middle joint into a hump with the hand tight to the wall. Redrawn after the
2024 motion-capture study (Bioengineering 11(4):370: PIP flexion about 87°
crimp, 70° half-crimp, 39° open hand): a long, nearly straight finger
reaching up from a hand that hangs back off the wall, PIP about 35°, the
last joint curled just enough to press the pad onto the edge. The crimp is
unchanged.

Same branch, Fig. 3: Igor said the low traverse looked like a strip by the
floor. The left band is now a body height off the mats (mat - 80), and the
same small climber hangs on each wall (`traverse()`'s `climber()`: hands on
two holds, feet on two footholds), so the wall reads as about four people
tall. Their strokes are thinned for the size (`.essay__vig .person--*`).
The notes moved to the empty wall: the left one above the traverse, the
right one under the climber. style.css 20261214e.

## The chess shelf and the calculation note (2026-12-15, `feature/notes-chess`)

`/notes/chess/` is the third shelf, between English and Climbing, and
`/notes/calculation/` its first note, long-form like overgrip. Igor's
article in both languages, after a claims pass he asked for (his edited file
is `calculation-ru-en-v2.txt`; nothing else in the prose was changed).

- **One table per shelf.** Everything a shelf says about itself (title,
  intro, heads, prefills, byline, engraving) is in `build.py` `SHELVES`; it
  used to be climbing's, hard-coded. A fourth shelf is a row there, a frame
  in `lib.FRAMES` and an opening engraving. The chess page has its own notes
  strip.
- **Fig. 1 asks before the text tells.** A position to solve opens part 1;
  the answer is a plain `<details>`, so it needs no script. It is our own
  position, not the study's (the paper's couldn't be read, so the caption
  says "like the one in the study"): `TRAP` in `vignettes.py`.
- **The chess is proved.** `tools/notes/mate.py` is a small rules engine and
  mate search with no dependencies; `tests/test_chess_notes.py` checks that
  the position is legal, has no mate in two and exactly one first move that
  mates in three, that both printed lines are legal and end in mate, and
  that the printed moves are the drawn ones. The search threw out an earlier
  position where 3. Nxd8+ beat the smothered mate: here the black queen on
  b5 guards e8. Run the tests after touching `TRAP`.
- **Boards** (`flat_board`, `flat_piece`) are drawn here, no chess font:
  flat Staunton figures in a 44-unit square. White is the lighter side in
  both themes. The full-screen button sits by a board's caption, because
  every corner of a board is a square.
- **Fig. 3 is to scale**: 180 s over 40 moves against 20 minutes
  (`BLITZ_S`, `HARD_S`).
- **Review pass, same day.** Fig. 2 had three and thirty made-up replies; it
  is now Fig. 1's own position, counted (Qe6+ leaves 2, Nf3 leaves 31:
  `TREE_CHECK`, `TREE_QUIET`, tested). Fig. 3's caption gives the ratio
  (267 blitz moves). The two studies are cited, with DOIs checked at Crossref.
  The answer links to the position on Lichess's analysis board (a plain
  link, nothing loads from there) and its line says "Hide" when open.
- **The note's own share card** is the puzzle: "White to play. Find the
  mate." beside the board. `card_figure` in a long-form NOTE puts its figure
  on the card, `data-shelf` gives it the shelf's facts, and
  `export_cards.py <slug>` exports just that one.
- **Three tabs on a phone**: under 480px the switcher drops its icons and
  counts, or Russian wraps to two rows.
- A note's section id must not be one of the site's (`method`): it picks up
  that section's layout. Part 2 is `#calculate`.

## The December audit's five batches (2026-12-15, `feature/site-audit`)

The audit is `reference/site-audit-2026-12.md`; its F- and L-numbers are
used here. One commit per batch. Suite at the end: 1291 passed.

1. **Fixes.** Notes is in the masthead at every width (F-01: it was missing
   between 603 and 939px); Photos is the one that gives way. The phone
   masthead now runs to 680px. The grades in the heads are "7c redpoint
   indoor" and "7C Kilter", never one "7c" (F-03). Home's share card carries
   the headline (F-02). Found on the way: at 940-979px a touch screen broke
   the masthead onto a second line.
2. **The path to a message.** Home's hero got the offer (F-04) and the photo
   view ended on it (F-06); Igor had both taken out the same day, too many
   "message me"s. The who-rows say what they do and take more
   than one tick (F-05, L-02): the message is composed in page order,
   whatever order they were ticked in. The Russian prefills no longer guess
   the writer's gender (F-08).
3. **Typesetting.** `text-wrap: pretty` on `body` for stranded last words
   (F-10; 148 cases to 14), the Russian home title on its two written lines
   on a phone (F-11), the cue and the counts (F-17, F-18, F-19). The notes
   strip skips a note the page already links to (F-14).
4. **Layout.** A discipline page's photo stands beside its title, 4:5, as
   the portrait does on home (F-13; `.hero--discipline`, `--crop` per
   photo). On tablets home's portrait stands beside the pitch (F-12). The
   tails of the Russian titles ran into the italic line under them on every
   page; the audit had missed it.
5. **Edges.** A 404 made of the site's own parts (F-15), a 44px finger area
   on small links (F-16), a 600px portrait step (F-21).

Worth remembering:

- **A `srcset` step has to sit close to the one below it.** Chrome rounds
  down to the smaller file until the screen's need passes the geometric mean
  of the two, so a 720 beside the 480 was never picked for a 554px need; a
  600 is.
- **`text-wrap: pretty` is a hint, not a promise**, so the test allows a
  short last word that is at least a third of its column.
- **A bounding box can't see a `::before` hit area.** The touch test asks
  `elementFromPoint` instead.
- **404.html copies the masthead's mark, theme and language controls and the
  photo view's doors.** It has no test for drift, only for its cache key.

Not built, waiting on Igor: F-07 (an interview or IELTS row), F-09 (the §01
lede), F-20, F-22, L-01 (Red Pen), L-04, L-05.

## The photo view under the site's own bar (2026-12-15, `feature/photos-bar`)

Igor noticed that the Photos bar differed from every other page's: no
wordmark, no Notes, no "message me", and three icons that scrolled to the
photo groups while the same icons elsewhere open the discipline pages. The
bar is gone rather than patched. `.masthead` already sat outside `#app`, so
it now stays above the view (z-index 61 over 60) and there is no copy to
drift. Suite at the end: 1301 passed.

- **Out:** `.view__bar`, `.view__back`, the spinning `.footmark`, the "you
  are here" marks on the group buttons.
- **In the page instead:** the eyebrow "Igor Shatsev / Photographs", the
  name being the way back, and the notes index's contents line beside the
  count (English 3, Chess 6, Climbing 6).
- **`scroller`** in `main.js` says what the masthead listens to: the view
  while it is open, the document otherwise. The ground, the hairline and the
  phone bar's hiding all follow it (`followScroller`).
- The mark goes to the top of home, and "message me" closes the view onto
  the contact section (`leaveTo`). The name goes back to the reader's place
  if they came from home, or to the top of home if they came from another
  page, where browser history would say "English".

Worth remembering:

- **`#app` is covered, so nothing in it can be measured.** A link out of the
  view has to close it first, then measure where to land.
- **Browser Back with a photo enlarged** closed the view and left the
  lightbox open inside it, and its inert marks with it. `applyClose` now
  closes the lightbox first.
- **`transition: none` is not what reduced motion gets here**; it gets
  .01ms, on every property. That was enough to hold the masthead's old
  z-index for a frame or two, so `.masthead` names the one property it
  transitions.
- **The view has its own scrollbar and the masthead is fixed to the
  window**, so where scrollbars take room the bar stops short of it
  (`--view-sb`). Scrollbars follow the theme now; they were white on
  charcoal.

## The finger note (2026-12-16, `feature/note-finger-injury`)

`/notes/rest-alone/`, the second climbing note, long-form. Igor's article
in both languages, word for word but for the fixes he approved: four Russian
typos, the elbow's pain limit (EN said "below", RU "up to"; now both "up
to"), and the safety line, which names the partial tear the plan covers and
says he is a coach, not a doctor.

- **Fig. 1** (`gap`) is a sketch and its caption says so: no numbers, and
  the way back up is dashed, because nothing promises it. Two small plots on
  one time line beat one plot with crossing lines.
- **Fig. 2** (`two_starts`) is to scale and tested (`EARLY`, `LATE`). The
  medians are 62.5 and 83.0 days from the injury; the text says "about 62".
- **Fig. 3** (`floor_pull`): someone in front at the hero figure's weight
  (`.essay__vig--figure`), the friends on the Kilter thin and faint behind
  (`.vig__far`).
- **Three new pieces of a long-form note**: `.essay__sub` (a subheading
  inside a part), `.essay__gate` (who the plan is for, ruled in --fg, linked
  to part 4), `.essay__spec` (Hooper's two timelines side by side, only
  numbers the prose already gives).
  The gate's weight sits on a `<strong>` inside: on the row itself it changes
  `ch`, and the rules ran past the prose.
- **No hand note in a figure's top right corner**: the full-screen button is
  there, and on a phone it covers about 70 units of the drawing. Tested here.
- **The climbing shelf is a list now**: from two notes on, `build_shelf`
  drops the feature card.
- **Sources.** Read: Hooper's A2 guide, his "bad advice" page, the BJSM blog;
  all match. The NEJM letter's figures were read as quoted in a search
  result. Not readable: the Ehiogu paper's full text, MacLeod's video,
  McVittie's article (SITE-PLAN NQ40).
- **Home's notes row is the newest note of each shelf** (`strip_pick`), not
  the three newest of all: with this note, two climbing notes and a chess one
  had pushed English off the home page. `test_the_strip_marks_wrong_and_right`
  caught it.
- **Revised the same day**, after what the overgrip and chess notes' second
  rounds changed: the closing question cut (Igor), so the note ends on when
  to stop; a close-up of the open hand in Fig. 3 (overgrip Fig. 4's hand,
  mirrored); what matters set large in the drawings; the table.
- **The engravings, checked at full-screen size** (`@fine` in
  `vignettes.py`, this note's figures only, so no other plate's paths move):
  a tenth of a unit instead of whole ones (small circles were octagons), no
  ruling under the hatching, ragged cuts round the notes. Fig. 1's pain line
  stops where the pain does. Fig. 2 has one stroke per day (62 and 83,
  counted). Fig. 3: both arms show, limbs join the body without dark
  overlaps, the lens is tied to the hand by a ring, and no hold is left half
  behind the climber.
- **Fig. 4** (`elbow_sides`, in "Elbows"): Igor's pick of four ideas drawn
  for him in Claude Design. One arm on a bar, palm side and back; the muscles
  as their own fibres (`_fibres`), the pain as dots (`_stipple`,
  `.vig__stipple`). Both sore spots are on the left: turning the arm over
  swaps the thumb's side. In `extra`, paper needs `stroke="none"`, or the
  svg's own stroke outlines it.
- **Renamed the day it went live**: `/notes/finger-injury/` became
  `/notes/rest-alone/` (Igor: the note is about rest, not a finger protocol).
  The old address redirects in `functions/_middleware.js` (`MOVED`), because
  Cloudflare skips `_redirects` for requests a function answers. The search
  title keeps "Finger pulley injury": that is what people look for.
- style.css 20261216a.

## The talon-grip note (2026-12-17, `feature/note-talon-grip`)

`/notes/talon-grip/`, the third climbing note, long-form. Igor's article in
both languages, with the review's fixes: Hooper's first step back in (he says
to start there), part 01 no longer claims a crimp underloads the muscle (the
2006 paper it cites calls the deep flexor the main flexor there), a sore
finger sent to the rest note, the feet on the ground and the flat edge marked
as Igor's own.

- **Two figures**, `two_tips` and `incut`; `talon_card` is the claw alone.
  `_digit` draws a finger as one outline: every part's line, then every
  part's paper over them, so no line crosses a joint (`.vig__digit`, half of
  whose stroke is covered).
- **Section ids can collide with the discipline pages' CSS**: `#who` and
  `#method` centre their heading. The part is `#need`. Tested.
- **The share card has its own copy of the figure styles**: a new `vig__`
  class needs a line in `share-card.html` too.
- style.css 20261217a.
- **Renamed the same day** (Igor): "How to hold on like an angry eagle." became
  "A new grip from one of the best." / «Новый хват от одного из лучших.»; the
  eagle moved to the standfirst. The address stays `/notes/talon-grip/`.

## Teaser drawings on the climbing shelf (2026-12-18)

Each row on `/notes/climbing/` carries its note's drawing on the right:
`tools/notes/covers/<slug>.svg`, inlined by `cover()` in `tools/notes/build.py`
so it takes the theme's colours (`currentColor`, `--bg`, `--ink-target`,
`--ink-specimen`). A note with no file there keeps the plain row. The three
are Igor's picks from the "Climbing engravings" design canvas; the fixed
colours were swapped for the variables and the hammock's frame cropped.
- A share card that changes after it went live needs a new file name
  (`/assets/*` is cached for a year): set or bump `card_v` in the note's dict,
  then run `export_cards.py <slug>`. Talon grip is on `-2` since its rename.

## The pointer dot without the lag (2026-12-18, `feature/cursor-no-lag`)

Everyone Igor showed the site to complained about a slow cursor. The dot
covered 15% of the remaining distance per frame (about a quarter of a second
to get 90% of the way at 60 Hz), and since `cursor: none` is page-wide it was
the only pointer, so the lag read as a slow mouse. It now takes the mouse's
position straight from `mousemove`: no easing, no rAF loop. Colour, size and
the magnetic pull are unchanged. If people still complain, the next step is
the native pointer. main.js 20261218b (the edge
cached the old file under `a`: never request a new key before its deploy is live);
`test_dot_sits_on_the_mouse_without_lag` guards it.

**Reversed 2026-12-19** (`feature/cursor-trail-back`). Igor, after using it:
*"bring back the cursor. i like it more like it was"*. The trailing dot is
back as it was (15% of the distance per frame) and the no-lag test is gone.
main.js 20261219a.

## One language per page (2026-12-19, `feature/one-language-per-page`)

Igor asked why "english coach yerevan" finds him and "english tutor yerevan"
doesn't. Both addresses of every page sent Google the same body with both
languages in it (the English page: 1,228 English words, 515 Russian); only
the `<head>` differed. Google judges a page's language from its text, not
from `lang` or the address, and asks for one language per page
(developers.google.com, "Managing multi-regional and multilingual sites").
Its results offered to translate the English pages, filed all four main ones
under Russian too, and the home snippet read "Where do you want to start?С
чего начнём?". Whether this held the rankings down is not proven.

- **`functions/_middleware.js` sends one language**, chosen by the address
  alone: Russian at `?lang=ru`, English elsewhere, the same for a reader and
  a crawler. It takes out the other `[data-l]` blocks; on a Russian page it
  also writes the `data-ru` strings and Telegram links in, and adds
  `?lang=ru` to links to other pages. `<html data-only>` names the language.
- **The static files still hold both**, so the tests' server and the artifact
  swap in place as before. `theme.js` looks at `data-only`: with it, the
  switch opens the other address (`location.replace`), and a reader whose
  stored or browser language differs from a plain address is sent on before
  paint. An address that names its language is never sent on.
- **The reader's place survives the switch**: `savePlace` (theme.js) and
  `langPlace` (main.js), by section and how far through it. Ticked rows and a
  finished "Test yourself" do not: it is a new page.
- **CSS that matches a link by its address must use `^=`**: the masthead's
  icon labels matched `[href="/chess/"]` and would have died on Russian pages.
- **The rewritten page keeps the static file's ETag** (wrong: it lost it, see
  2026-12-25), so a change to the
  middleware alone needs a `?v=` bump to reach returning readers.
- `tests/test_one_language.py` runs the real function under wrangler; skipped
  without it (`WRANGLER=/path/to/wrangler`).
- **Words**: the English page's eyebrow says "English tutor & coach" (RU
  unchanged), and an English note's by-line links its role to `/english/` as
  "English tutor in Yerevan" / «коуч по английскому в Ереване».
- Considered and dropped: hidden text, a page per synonym, llms.txt, more
  schema, real `/ru/` addresses (still deferred).
- style.css, theme.js, main.js 20261219b.

## The English level test (2026-12-20, `feature/english-test`)

Igor's 12-minute test (level A1 to C2, how fast new words stick, the habit
behind the plateau) as a page of its own, `/english/test/`. It was
hidden for its first hours and opened the same day (last point below).

- **Where, and why.** Its own page rather than a block on `/english/`: twelve
  minutes of questions don't fit between a masthead and a contact bar.
  `/english/` already has the eight-sentence "Test yourself"; the long test is
  its next step. Not in the masthead (chess and climbing readers would get an
  English test) and not on home (no extra offers there).
- **Three files**: `index.html` (frame, and the opening screen in both
  languages), `test.css`, `test.js` (questions, scoring, screens). It loads
  `style.css` and `theme.js`, not `main.js`, like `404.html`: no smooth
  scroll, pointer dot or contact bar. `build.sh` minifies both files.
- **The menu leaves during the questions** (`html.is-testing`); the mark, the
  theme and the language stay. It comes back with the result, where "message
  me" points at the result's own ending.
- **One way to write to Igor**, at the end, with the level and the type in the
  message. The source file's contact form and its second Telegram button were
  left out.
- **Nothing leaves the browser.** Answers sit in `localStorage`
  (`vitnyr-test-v2`, a week), which is also how they survive the language
  switch, a page load on the live site.
- **No `<noscript>` with twins in it**: HTMLRewriter takes its inside as plain
  text, so the edge function left both languages on each address. The line is
  `.nojs`, hidden under `html.js`.
- **The scoring** is a Bayesian estimate over item difficulties on a 1-6
  scale. Simulated students land on their level 87-95% of the time, if those
  difficulties are right; they are estimates, and no real student has checked
  them yet.
- Quotes are typed straight in `test.js` and curled on display (`esc`); what
  a reader typed goes through `raw`.
- `tests/test_level_test.py` sits the test in both languages.
- **Wording pass, same day.** The instructions, results, habit advice and "How
  this test works" were rewritten in both languages to sound like Igor, not a
  translation. Questions, answers and scoring did not change. Russian buttons
  and answers avoid gendered forms («Уже знаю», not «знал(а)»).
- **Up to three goals** (2026-12-20, `feature/test-several-goals`, Igor).
  Goals never touch the score; each one picked adds a line to the plan, in the
  order picked. The one that does more is "Everyday life and travel" for IT
  people: alone (or with "abroad" or "freezing") it still brings in the general
  questions; beside a work goal the IT set stays. It used to swap the list of
  goals under the reader as well, because the list followed the track; now it
  follows the role. A sitting saved with one goal still opens.
  The Telegram message names the goals as well, so Igor can prepare the trial.
- **Opened** (2026-12-20, `feature/open-english-test`, Igor: "add the links to
  tests in necessary places"). The robots line is gone and both addresses are in
  `sitemap.xml`. Ways in: the English hero's second link ("Find your level · 12
  min", which replaced the scroll cue "The mistakes I fix"), a line under "Test
  yourself", and one at the end of every English note (`TEST_DOOR` in
  `tools/notes/build.py`). Not in the contact section, which already has the
  voice message as its smaller step; not on home, chess, climbing or in the
  masthead. The question difficulties are still estimates: Igor opened it before
  trying it with students whose level he knows.
- **A corner card and the phone bar** (2026-12-20, same branch; Igor picked them
  from four mock-ups: a block after the hero, the bar, the card, a pop-up). From
  900px, a card set into the bottom right corner (`.test-card`, `initTestCard()`):
  up once the hero is read past, through the mistakes and the method; away while
  "Test yourself" is on screen and from "Which of these is you?" down (it covered
  the tick boxes, and that half of the page leads to the message). Gone for good
  once closed, followed, or when a sitting is already saved. Below 900px the bar holds two links: "Find your
  level" took the place of the "Free trial lesson" label. Both are on
  `/english/` only: `one_link_bar()` in `tools/notes/lib.py` keeps them out of
  the notes, which have their own line to the test.
  Since 2027-01-01 (`feature/test-card-away`) the card is away while any of the
  reviews stands in the window's last sixth: folded to its title, it still lay
  over a reviewer's name, Pause and the arrows.
- **"Test yourself" ends on the full test** (2026-12-20, `feature/quiz-ending`,
  Igor). The quiz stays: it takes half a minute and shows a reader a mistake of
  their own, which the long test can't do for someone still skimming. But its
  result offered two steps, "Send me your score" and the line to the test, and a
  score out of eight told Igor little. The score link is gone from `/english/`;
  after the check, `.ear__next` says what the full test adds and links to it,
  in place of the quieter line shown before. The notes keep "Send me your
  score": their message names the note it came from.

## English §01 is a ledger (2026-12-20, `feature/quiz-ending`)

The three mistakes took about 810px on a desktop, most of it air, and 1315px on
a phone. Igor picked the ledger from four mock-ups (three columns, pick one,
ledger, the same layout tightened). Each mistake now shares a line with its
correction, and the reason and the note link open under the row: about 340px
and 670px in Russian. English adds the faint Russian source under each mistake.

- A plain `<details class="spec">` per row, so it works without JS. The first is
  open on arrival. Rows don't close each other: a closing row above the pointer
  would pull the page up under it.
- The headings ("Register, not grammar") and their # copy links are gone here.
  The ids stay: a link to one opens its row (`initSpecimenPermalinks`).
- `.specs--ledger` is the English page's only. Chess and climbing keep the
  full-width rows and their labels.
- `summary` counts as a control for the pointer dot, so it takes its colour over
  a row, and over the folded answer in a chess note.

## The line about the logo, cut (2026-12-20, `feature/doors-lede`)

Home §01 opened with "English, chess and climbing: one stroke of the mark for
each." above the three doors. Igor cut it in both languages (audit F-09): the
three names stand right below it, and at that point the reader is choosing a
door, not reading about the logo. "Open yours to see the mistakes I fix and who
I coach." stays, and so does the story of the name under the doors.

## The card stays, and the test page moves like the site (2026-12-20, `feature/test-page-feel`)

Igor on the live card: it comes up and leaves at a certain point; make it stick
from the start. And the test page had neither the site's scroll nor its cursor.

- **The card is up from the first moment** and no longer comes and goes. At the
  first real scroll (80px) it sinks to its title (64px) and stays, because at
  full size it covers what is being read; the pointer, Tab, a tap on the title
  or the top of the page brings it up. Igor asked about rising on every scroll
  up, or leaving sideways; he took this instead, since people scroll up a little
  all the time to reread. Under 1100px wide or 660px tall it starts that way:
  full size it covered the Russian "message me" link. Away only over the footer,
  whose own links are in that corner.
- **The test page loads `main.js`** (with GSAP and Lenis), so it has the smooth
  scroll, the trailing dot, the fixed masthead and its hairline, the magnetic
  controls and the title's rise. Its thin footer of its own is replaced by the
  site's. During the questions the footer and menu stay away, as before.
- What that took: `go()` tells Lenis to jump to the top, or the old scroll ran
  on into the new question; in-page links are one delegated listener, since the
  result writes its own; the dot's colour is set both ways on `mouseover`,
  because a removed button never sends `mouseout`; `test.js` ignores the
  language event theme.js fires on load, which would redraw the title under its
  own animation. If GSAP never arrives `main.js` takes `.js` off, so the Start
  button keys off `.has-test` too.

## Chess and climbing §01: the mistakes, shown (2026-12-21, `feature/mistakes-a`)

The chess and climbing sections told in sentences what happens on a board or in
a body, under a wide engraving that explained none of the three. Igor chose
Chess A and Climbing A from the round-5 mock-ups (Dec 20). The plate is gone;
the list is now about 527px tall on a desktop and 770-790px on a phone for chess
(was about 1110 and 1600), 651px and 800-890px for climbing (was about 985 and
1480), at rest.

- **Chess, three decisions.** An exclusive accordion (`<details name=
  "chess-mistakes">`, plus a toggle handler for browsers without it), the first
  row open. Each row: a question, a board (or, for the third, a sketched graph,
  labelled as one), two answers, then the result with an amber or green rule and
  the existing wrong or right sentence, then the why. No score; the reader can
  switch. Rows 1 and 2 were checked with python-chess and Stockfish 16 (the
  handoff's "What was checked"). Each board is described in a hidden sentence.
- **Climbing, one wall.** One switch, The mistake / The fix, shows every row's
  drawing and sentence for that side; the other sentence stays for screen
  readers. The wall is page layout, carried beside an open row on a desktop; on
  a phone the why opens full width under the row. No rules between the rows, so
  the wall reads as one.
- **In your head / In the body**: a short paragraph and its sources under each
  why. The no-digits rule skips the source labels (they carry years); square
  names are allowed in the chess copy.
- Generated: `python3 tools/engraving/mistakes_pages.py` writes both sections
  between marker comments, from `mistakes_r5.py` (the drawings, a standalone
  port with its own `pieces.json`) and `mistakes_texts.py` (the copy).
- The label links (`#` + name, copy on click) are gone from chess and climbing
  as they went from English on 2026-12-20; no page has one now, so
  `initSpecimenPermalinks`'s click half has nothing to bind. The ids stay, and a
  link to one still opens its row.
- **Waiting on Igor before it ships:** the new wording (the chess rows 2 and 3,
  the switch labels, the drawings' captions, the head/body notes and the
  elbow-bend detail in the legs note), and that the climbing body positions
  look right.

## The test page's ground runs edge to edge (2026-12-21, `feature/test-page-ground`)

Igor, in a fresh incognito window at 1440 wide: cream bands down both sides
of the test's opening screen, in the dark theme. They were the footer. Since
the test page took the site's footer (2026-12-20), its `<main>` is the
curtain over a footer pinned behind it (`html.js main`, style.css), and a
curtain only hides what it covers: `.test` made its column with
`max-width` and auto margins, so wider than `--maxw` (1320px) the footer's
inverted ground showed beside it. His own browser never showed it because a
saved sitting opens mid-test, where the footer is hidden.

`.test` now spans the page and makes the same column with padding:
`max(var(--gut), (100% - var(--col)) / 2 + var(--gut))`, with `--col` the old
`max-width` (`--maxw`, or `760px + 2 * --gut` during the questions). The
text measured at the same x and width as before at 1600, 1440, 1000, 760
and 375. The rule for any page with the shared footer: `<main>`'s box is
full width; narrow the content inside it. New test: the page has no footer
down its sides (fails on the old CSS at 1440).

## Climbing §01: the wall has two faces (2026-12-21, `feature/two-faced-wall`)

Igor: a lot of empty space right of the climbing mistakes on a desktop. The
room was empty because the other half of the content, the fix, sat behind the
switch. From 1100px the wall now stands in the middle of the page: the mistake
climbs its left face in amber, the fix its right face in green, and each pair
of sentences starts on one line. With both showing, the switch hides and two
plain labels name the sides. An open row puts the why on the left and "In the
body" with its sources on the right, the wall running on between them. Below
1100px nothing changed: one side at a time, with the switch.

- No new copy. The right-hand figures are the fix drawings mirrored by the
  generator (`rung(k, True, mirror=True)`): the art flips, the captions only
  move, so they still read. It is an SVG group, not a CSS transform, so the
  reveal's channel stays free.
- All five columns are one grid (`--face`), shared by the labels, the rows, an
  open row's body and the last line, with `display: contents` on the wrappers.
- `.line-spec + .line-spec`'s 12px also pushed the Russian sentence down past
  its hidden English twin, wherever both languages are in the file (not on the
  live site, which sends one). Zeroed for the chess and climbing rows.

## The name in Cyrillic on the Russian site (2026-12-21, `feature/ru-name-cyrillic`)

Igor's decision: the Russian site gives his name as «Игорь Шацев»; English
stays "Igor Shatsev". This replaces the old "Latin in both languages" rule
(CLAUDE.md and SITE-PLAN 0.1 now say so).

- **Changed:** every Russian twin of the name: the `data-head-ru` titles and
  descriptions (so the edge function's Russian `<title>`, og/twitter title
  and description follow), the `data-ru` eyebrow and hero spans, the Russian
  portrait alt, the four pages' and the test page's footer line (it was one
  plain span in both languages, now a `data-en`/`data-ru` pair), the test
  page's eyebrow link, the notes' `title_ru_head`/`title_ru`/`desc_ru` fields
  and shelf by-lines, and the note by-line in `tools/notes/lib.py` (the name
  is now its own span pair). Notes regenerated with `tools/notes/build.py`.
- **Kept Latin:** JSON-LD (`Person.name`, breadcrumbs), the English
  `og:image:alt` (the edge function doesn't rewrite it for Russian), the
  photo view's alt text (English only in both languages, as before).
- **Share cards:** `share-card.html` now has the name as a `data-l` pair,
  but the `-ru` PNGs in `assets/share/` were not re-exported in this branch,
  so they still show the Latin name until they are.
- **Tests:** `test_name_is_still_igor_shatsev_in_russian` protected the old
  spelling; it is now `test_name_is_igor_shatsev_in_cyrillic_in_russian`,
  and the Russian head test expects Игорь Шацев in the title and description.

## The price, "from $20" (2026-12-21, `feature/price-from-20`)

Igor's call: the site names a price after all, one figure, "from $20" a
lesson (a session on climbing; "от 20 $ за урок / за занятие" in Russian,
with a no-break space before the $). It sits in two places on each
discipline page, chosen from four mocked-up spots: a fourth figure in the
hero's facts row (`.creds`, same markup as its neighbours) and a clause in
the contact text, right after the free trial. Home stays price-free.
`test_contact_says_what_happens_next` changed with the decision: it now
asks for that one price on the discipline pages and none on home.

## English §03: the rows as a chain (2026-12-21, `feature/weak-link-ring`)

Igor found the who-section too long and asked for a chain that spins, each link
a problem to tick as the weak one. He chose the ring out of five mock-ups;
English goes first, chess and climbing keep their rows until he has seen it.

- **The rows stay the content.** `<ul class="rows" data-chain>` is still a plain
  list in the HTML. `initChain()` runs after `initWhoRows()`, which keeps owning
  the ticks and the Telegram message; the overlay pick button becomes a visible
  "That's me". Without JS, or without canvas, it is the plain list.
- **Drawn, not generated.** The ring is a canvas: every link interlocks at every
  angle, so it is cut into pieces and painted back to front, and the hatching is
  worked out per frame against a fixed light. A tube seen end-on has no sides,
  so those bends are closed with discs. No motion at rest; the turn is `D.hero`
  on the brand curve, and reduced motion jumps.
- A ticked link is amber (the specimen ink), and so is its tick: it is the
  mistake under examination.
- Four problems became eight, in the order a conversation goes wrong. The new
  four come from what the page already says (listening, translating from Russian,
  rules that fail in speech, forgetting after a week). All the Russian was
  rewritten to sound spoken. **Drafts for Igor to confirm, both languages.**
- The heading's hidden twin is a grid item, so `gap` in `.sec__head` counts
  twice in Russian; this section spaces the lede with a margin instead.
- Tests: `tests/test_chain.py`; the plain-row tests that ran on English now run
  on chess.

## Chess §03: the same chain, with a switch for parents (2026-12-22, `feature/weak-link-chess`)

Igor asked for the ring on the chess page too, built first and shown before
anything else.

- **Ten problems in the order a game goes**: no plan after the opening,
  seen in analysis but not at the board, calculation that stops after a move
  or two, trading down when it gets sharp, time trouble, losing won games,
  openings ahead of endgames, only blitz, worse in tournaments, a stuck
  rating. Three are the old rows reworded; the rest come from the page (the
  lede, the calculation note, the contact text) or are a coach's common
  cases below 1800. None repeats §01 (checking the reply, a familiar
  picture, going passive after a mistake). Drafts for Igor, both languages.
- **A child is no weak link.** The old row "You're looking for a coach for
  your child" is marked `.rows__kid` and becomes a For me / For my child
  switch above the ring. Choosing the child ticks that row through its own
  pick button (so its clause leads the message) and swaps every row for the
  `.row__kid` twin inside it: heading, text and clause
  (`data-kid-prefill-*`). Two problems change outright for a child: time
  trouble becomes moving without thinking, calculation becomes losing the
  line halfway. `initWhoRows` recomposes on `vitnyr:whochange`.
- Without JS the parent row is a plain row and the child twins stay hidden.
- `html.js .chain .rows > li` outranks a two-class rule, so the parent row's
  `display: none` needs `html.js` too, or the invisible row sets the height
  of the stack and leaves a gap above every button.
- Section 03 on chess is about 340px shorter on a desktop and 600-670px on
  a phone. Tests: `tests/test_chain.py` covers both pages; the plain-row tests
  now run on climbing.

## Climbing §03: the same chain, ten problems (2026-12-22, `feature/weak-link-climbing`)

Igor asked for the chain on climbing after chess, with the same checks: Russian
that reads natively, the page's positioning, and more problems if four were too few.

- **Ten problems in the order a session goes**: feet placed without looking,
  overhangs but not slabs, everything static, no rests on the route, the crux
  that won't go on lead, grabbing the draw, boulders but not routes, only what
  goes first try, the same injury again, seasons at the same grade. Four are
  the old rows; "Strong fingers, lazy feet" became foot placement, because §01
  already has climbing on the arms. None repeats §01 (overgripping, the arms,
  improvising the sequence). Drafts for Igor, both languages.
- **Positioning:** the injury problem promises a plan back to load (as the
  rest-alone note says), never a cure: Igor coaches, he isn't a physio. No
  child switch: the climbing page doesn't offer children's coaching.
- Russian lede rewritten without its three «которые»; climbers' own words
  (нижняя, оттяжка, мелочь, на блоке, проект).
- Every Russian problem is five lines at 375px or fewer, so the tick button
  doesn't move. §03 is about 270px shorter on a desktop and 590px on a phone.
- Climbing was the last page with plain rows, and the tick and message tests
  ran on it: they now turn the chain first (`bring_who_row` in conftest). The
  plain rows' hint test went with the last plain list.

## The English notebook, redrawn (2026-12-22, `feature/english-notebook`)

The notes index's opening engraving had squiggles for writing on both pages;
the chess and climbing books beside it each draw their own discipline. Igor
asked for it to be more fun and truer to life, and picked this from sketches
on a design canvas after two rounds.

- **Left page:** the Present Perfect as a teacher draws it: a cross in May, an
  arc to now, "I've been here since May". In lighter ink, as in the other two.
- **Right page:** Monday's error log. "the recipe, please", *recipe* struck in
  amber and *receipt* over it in green (`/notes/recipe/`), then "I agree",
  ticked (`/notes/agree/`). One gesture per ink, as before.
- **The bookmark is a till receipt**, and half a coffee ring is left where the
  cup stood over the edge. A whole ring looked like a circled word.
- The words are real `<text>` in Marck Script, English on the Russian page
  too: it is an English lesson. They have no `--bg` halo (`.vig__hand--page`),
  which would rub out the ruled lines.
- **The figure is shown at about 455px on a desktop and 319px at 900px**, not
  its 600 units, so nothing in it is set under 16 units: 12-15px on a
  desktop, 8.5-10.6px at 900px, where the small words are hard to read.
- **Bug worth remembering:** SVG text drops a trailing space when measured, so
  "the " came out short and the strike missed "recipe". Measure a word inside
  its whole line (`getStartPositionOfChar`), not the pieces.
- Not shown on phones, as before. Tests: `tests/test_notes_chapters.py`; the
  opening's test now looks for the word "receipt" instead of the caret, which
  went, and a new one checks that the strike covers "recipe" and nothing else.

## Copy: the four errors from the native-editor audit (2026-12-22, `feature/copy-must-fixes`)

The audit of every line on the site (`reference/copy-audit-2026-12-22.md`,
checked a second time by a fresh reviewer) found four outright errors;
everything else in it is stiffness or taste and waits on Igor's picks.

- Level test, B2 "next": «не останавливаясь на перевод» was wrong
  government; now «не переводя в уме».
- Calculation note: «форсированные ходы» means forced moves; the term is
  «форсирующие», as the chess card already says.
- Chess §02, load card (EN): "it costs you a losing streak" said you lose
  a losing streak; now "you're in for a losing streak".
- Climbing §02, load card (RU): «заплатите связкой» translated "tendon" as
  ligament (settled as «сухожилие» on 2026-11-28) and clashed with
  «связка» as a move sequence on the same page; now «заплатите пальцами».

`test.js` is `?v=20261222a`.

## The passive note (2026-12-21, `feature/note-passive`)

`/notes/passive/`, from Igor's December post, expanded at his ask. The post
sorts verbs into three groups; the note keeps the groups and adds a check that
covers verbs outside them: somebody ___ it, then does it happen by itself?
Was born and is located don't answer to the check, and the footnote says so.

- Three short tables, a `.practice__h` heading over each, instead of one long
  one; `.register + .practice__h` is the only new CSS.
- The Russian was written from the thought, not from the English, and edited
  in three passes to Igor's editor brief.
- Research on this error (overpassivisation) covers Mandarin, Japanese, Korean,
  Spanish and Turkish speakers, but the papers couldn't be opened, so the page
  makes no research claim; its German, Italian and Spanish are plain grammar.

**Second pass (2026-12-22), read as a teacher.** What changed and why:

- The questions are now "can you say somebody ___ it?" and "did it just happen,
  or did somebody do it?". The old ones were circular in Russian, and "by
  itself" failed on the note's own test (a shop doesn't close by itself).
- The note says when to ask: only when the sentence starts with the thing. With
  the doer first (I finished the report) it's active.
- The why names the clue Russian does give: украли, доделали, открыли, with
  nobody named, usually asks for a passive. -ся gives none.
- Same-subject pairs (film, door) instead of plans and password. Out: have and
  cost, the start button joke, two test sentences that taught something else.

**The why came out (2026-12-22, Igor).** The note is the fix and the practice,
numbered 01 and 02 (`section(..., num="02")`); it is the one note without a
"Why it happens", and `test_section_labels_are_wayfinding...` lists it by name.

## An email address (2026-12-22, `feature/contact-email`)

Igor asked for one on the site. Two places, both in the contact section, so
the four pages and every note have them: a fourth channel after Instagram,
and "or by email" on the "Opens Telegram" line under the CTA, with the
subject filled in per language (`data-href-en/ru`).

- **Not in the masthead, the hero, the phone bar or the footer:** those each
  make one ask, Telegram, and a second one would compete with it.
- **From 1100px the row is four columns**, and every handle sits under its
  name: a quarter is too narrow for "LinkedIn /in/vitnyrcoach" on one line.
- **`igor@vitnyrcoach.com` is a forward,** not a mailbox: Cloudflare Email
  Routing (dashboard, Email Service) sends it on to Igor's own inbox. Its MX,
  SPF and DKIM records on the domain have to stay.
- The Russian lines («или по почте», «Если у вас нет Telegram») are drafts for
  Igor.

## Three coaching claims checked against their sources (2026-12-22, `feature/coaching-claims`)

- **Overgrip note:** "you can't breathe out and clench at full power at the
  same time" is out, in both languages. In a grip test of 30 people (Rodolico
  et al., 2014, abstract only) forced and voiced exhales gave more force than
  passive breathing. The advice to breathe out stays, without a reason.
- **Chess §01, after a mistake:** the line on top players read as part of the
  million-game study; it is from Adhikari et al. Lesche and Hagemann's full
  text says stronger players do nearly as well after an error as after a
  correct move. Its title says "But Not Experts", its abstract "less
  affected", so the page says "nearly as well as usual". "For a while" went
  too: the study measures only the next move. The two papers don't clearly
  disagree: one counts errors of more than two pawns, the other finds the
  effect mostly after small inaccuracies.
- **Climbing §01, arms and legs:** the text is unchanged. The Notre Dame post
  (nothing on bent arms, and an address ending in `__trashed`) gave way to
  Dech and Kittel, 2026, which covers bent arms, hips close to the wall and
  the legs. The line on locked elbows rests on the UKClimbing article, which
  couldn't be opened to check.

## The level test says less than it used to (2026-12-22, `feature/test-less-certain`)

Igor, after the site review: a perfect run said "a solid C2" after 12 minutes
with no speaking or listening. The result is now as rough as the test is.

**What a reader sees**

- **The scale stops at C1, read as "C1 or above".** Each track has two mistakes
  to find at C2 and no phrasing question, so there was nothing to tell C1 from
  C2 with. The C2 texts are gone; the way in says "A1 to C1", the corner card
  ends on "C1+".
- **When two levels are both likely, the big letters show both**: "B1–B2,
  could be either". One level stands alone only when it holds 65% of the weight,
  and then it reads "B2, or close to it". The pin on the scale is gone: a band
  is as finely as the test can point.
- **"How sure is this?"** stands right under the letters at body size, in three
  lines: how far out it can be, what it didn't check, what not to use it for.
  It was one small grey line. The message to Igor and the shared line carry the
  same wording ("about B2", "about B1–B2").
- **No level per skill.** Weaker, about the same or stronger than the reader's
  own whole. Most people have no clear gap (63% in the likely world) and get one
  sentence saying so, not four equal rows. In simulation 16-33% of takers with
  no real difference still showed a gap of half a level, so only 0.7 and over is
  called one (`APART`).
- New words: "Most of them stuck", what happened, not "They stick fast".

**What changed in the scoring**, each checked with simulated takers in three
worlds (the scoring's own assumptions; a likely one, with difficulties off by
half a level, slips and lucky taps; a harsh one):

- A lucky tap counted as 5%. By the share of words that count as right it is
  22% on average and 50% on three questions; now it is set per question.
- The gaps of the corrupted message counted as eight separate questions. They
  share one text, so together they weigh half as much.
- One answer moves the level less (`SLOPE` 1.4, was 1.7), and a slip on an easy
  question is allowed for (`SLIP`).
- The range was meant to hold the truth 70% of the time and held it 53% in the
  likely world. It now aims at 80% and gets 79-80%.
- Eight tone questions were rated up to C1 though their wrong options have B1
  mistakes or are rude. They are at B1-B2 now. **A judgement, for Igor to check.**
- Fair answers that were marked wrong now count: tapping "yesterday" in "I have
  finished the task yesterday" (and five like it), "webpage" for "website".
  "Fluvent" was a real word (a soil), so it's no longer among the fakes.

**What no scoring can fix:** the likeliest single level is right about 72% of
the time in the likely world, before and after, and within one level over 99%.
That is the length of the test, and why the headline had to change: what it
shows now holds the true level about 86% of the time. All of it assumes the
difficulties are roughly right, which only real students can show (SITE-PLAN E8).

**Second look, the same day.** Reread cold, the first version still said more
than it knew:

- "B1–B2, closer to B2", then only B2 described. The likelier of the two is
  right 50-65% of the time, not far from a coin toss. Now neither is favoured, each
  has its list of what people can do there, and the reader is asked which
  sounds more like them.
- The bar on the scale had no label; it has one.
- The doubt promised a listening check in the trial lesson, which nobody had
  agreed. It now says speaking and listening can be at a different level.
- "Some of them stuck" showed for 4 words of 6. From 60% it is "most".
- Taken twice by the same person, the likeliest level is the same 66-67% of the
  time and the headlines share a level 88-89% (likely world). Of those shown "C1
  or above", 4-7% are really B2.
- **A longer test isn't worth it:** 10 mistakes and 6 phrasings in place of 6
  and 4 left all of this where it was, within the noise of the simulation.

**Bug worth remembering:** the new text was first keyed `sure`, which `T`
already had for "Start again?". A repeated key in an object is silent and the
later one wins; only the screenshot showed it.

test.js `?v=20261222c`, test.css `?v=20261222b`.

## The reviews in Russian (2026-12-22, `feature/reviews-in-russian`)

Seven of the nine reviews on the Russian pages were in English, which is the
reader's stated problem. They are now translated there (home and `/english/`),
each marked «Перевод с английского». This replaces the older rule that a review
is never translated: what made that a fabrication was the missing mark. The
English pages are unchanged, and the originals stay one link away, on LinkedIn.

- **The mark** (`.voice__tr`) is the job title's mono, on the quote mark's own
  line at the card's right edge, away from the job title it would blur into.
- **The words** keep to what each review says, cuts ("…") included. They avoid
  forms that give the student's gender, since LinkedIn doesn't state it.
- Vitalii's card never shows in English, so its original is kept in a comment.
- The Russian lines are drafts for Igor.
- **A clash git can't see:** this branch and the email one both took the key
  `?v=20261222g` for different versions of `style.css`, so the merge raised no
  conflict, and readers would have kept the old file under the new page.

`style.css` is `?v=20261222i`.

## 2026-12-22: the hero's offer is a message button (`feature/message-button`)

"Message me for a free trial lesson" was a line of serif text about as loud as
the facts above it. Igor asked for a solid button and chose from three rounds
of mock-ups: five blocks (the ink one with a green arrow square was "too
screaming"), five quieter ones (he took the sage), then eight sage forms
without the arrow. He chose the speech bubble in the medium sage.

- `.page-cta--msg`, on `/english/`, `/chess/` and `/climbing/` only. The quiz,
  the level test and the 404 keep `.page-cta` as a line of text; so does the
  contact headline.
- Sage is `--green` mixed into the ground: 17% on cream (27% under the
  pointer), 30% and 42% on charcoal, where the same share hardly shows. Solid
  tokens, `--sage` and `--sage-on`. `--fg` on them is 9.2:1 or better.
- The shape is a `clip-path` on `::before`, not on the link: clipping the link
  would cut off its focus outline. The touch block also uses `.page-cta::before`
  for its 44px area; the button takes that pseudo-element over, and is 54px tall.
- The tail hangs 11px below the box (14px on hover), so the row gap of
  `.page-hero__actions` went from 18 to 30px: it only shows where the second
  link wraps under the button.

style.css `?v=20261222j`. New test:
`test_layout.py::test_the_hero_offer_is_a_message_button`.

### 2027-01-01: the button is solid green (`feature/solid-button`)

Same bubble, same words, same size; the ground is `--green` itself instead of
sage. Sage stood 1.27:1 from the page on cream and 2:1 on charcoal, too faint
to read as a button at a glance; green stands 5.6:1 and 3.5:1. What Igor turned
down on 2026-12-22 was the near-black one with an arrow square, not this one.

- Three tokens, `--offer`, `--offer-on`, `--offer-ink`. Words 5.6:1 on cream
  and 4.6:1 on charcoal, where the ground is `--green` taken 6% darker (on the
  full one they read 4.3:1); more under the pointer, where it goes darker still.
- The contact headline stays sage, so one thing per page is solid.
- Amber is 1.8:1 on the green and green is 1:1, so the pointer dot takes the
  words' ink there (`.on-offer`, its own state beside `.on-message`).

## Home: a bigger portrait, first on a phone (2026-12-22, `feature/home-portrait`)

From the design pass; Igor picked it from before-and-after pictures. (The
closer crop of the English club photo, shown with it, he turned down.)

- **From 900px** the portrait is 25vw, up to 340px (was 21vw, 277px). It
  stands beside the title and the pitch and ends about level with the pitch;
  "Where to start" moved from under the portrait to under the pitch. The title
  gives up the width: 90px at 1440, was 97.
- **On phones** it sits straight under the title, the full column wide and 5:4,
  so the face is on the first screen. This reverses dce5005 (2026-11-23), which
  put it after the pitch at 220px, where the first screen cut it at the hair.
  The eyebrow moved closer to the title (16px): a phone's browser shows ~180px
  less than the 844 or 740 a mock-up uses, and the dock takes 56 more.
  A phone on its side caps it at 80% of the screen's height.
- **Tablets (681-899px)** are unchanged.
- **A 720px file** (`igor-720`, resized from `igor@2x.jpg`), home only: a
  retina laptop's 340px box needs 680px and Chrome took the 600.

Tests: the phone-order test now asserts the new order, the sharpness test the
new file, and there is one for the pitch beside the portrait.
`style.css?v=20261222m`.

## Interview and exam prep on the English page (2026-12-22, `feature/interview-exam-prep`)

Two reviews mentioned mock interviews and the level test lists interviews and
exams as goals, but the page itself never said either (F-07 in the December
audit). Igor chose three of six spots, none of which adds a block:

- **§03's intro**, a sentence visible without a click: "Got an interview coming
  up, or IELTS or TOEFL? We'll prepare for that."
- **Two more links in the chain**, now ten as on chess and climbing: "You go
  blank in interviews" and "Your exam score won't move". Both are worded as a
  weak link, not as a service, and the way of working is the level test's
  (`GOALLINE` in `test.js`). They come last, after the eight in conversation
  order.
- **The contact text**: "Or what you're preparing for: an interview, IELTS,
  TOEFL."

No score or job is promised anywhere. Left out: a line in the hero (it pushed
the button down 28px and blurred the headline) and a section of its own. The
Russian and English lines are drafts for Igor.

## The method intro says one thing (2026-12-22, `feature/method-intro`)

"I combine neuroscience, rehab principles and the psychology of learning" is
off the home page, the last place it stood. Rehab means nothing to someone who
came for English or chess, and three fields in a row read as a claim nobody can
check. It now says "I use what learning research says about building skills",
with one source linked. This closes B6 without waiting for Q4 (Igor's story).

- **The source:** Ericsson, "Deliberate practice and acquisition of expert
  performance: a general overview", *Acad Emerg Med* 15(11), 2008. It is the
  section's own argument: experience alone is weakly related to performance;
  practice aimed at particular tasks, with immediate feedback and repetition,
  is what counts. It draws on chess, music and sports. Only the
  abstract was read, and it says nothing about retrieval or interleaving, so
  don't cite it for those two.
- **The link goes to PubMed**, not the DOI: the publisher's page is paywalled,
  the abstract is free.
- The Russian line is a draft for Igor.

## The level-test card clears the photo's caption (2026-12-22, `feature/card-clears-caption`)

On load the open card hid the English hero photo's caption: 89% of it in
Russian at 1280x720, 79% at 1366x768 (site review, item 6). The overlap test
missed it because it never looked at the caption.

- **The card starts folded under 820px tall** (was 660), which is most
  laptops. Its title still shows from the first moment, as Igor asked on Dec
  20; the review's own fix, showing it only after the hero, would have undone
  that. Not 800: at that height a wide window left 6px under the caption.
- **Under about 640px tall the folded bar reached the caption too** (a
  1280x720 screen leaves the page about that much, or less). There the photo
  narrows, on this page only: 320px to 257px at 1280x585. Only the figure, not
  its column: `--face-w` also sets the Russian title's size.
- Tried and dropped: keeping the card open and shrinking the photo to clear it
  (258px wide at 1280x720, and the caption, on two lines, was still caught).

## Three failing tests on main (2026-12-22, `feature/fix-failing-tests`)

- **The first note under the phone bar, by 4px.** The passive note took first
  place in Grammar, and its mistake runs to two lines on a phone. The notes
  hero's bottom padding is 20px there now (was 31), the same as under the
  chapter's rule. A first mistake of three lines would fail the test again.
- **The first note was invisible until a scroll, on phones and desktop.** Its
  row is on the first screen but below the line where the entrance fires (the
  bottom 20% of the window), and the tests ran with motion off. On desktop the
  "Grammar" heading was blank too, and on some phones the second climbing
  note. All of `.sec--ledger` now goes with the hero's observer, which fires
  against the whole window, so it still rises but never waits for a scroll.
- **The footer link's 44px check failed on some runs.** The message bar fades
  out over the link for under a second when a reader lands on the footer, and
  the test measured during the fade. It now measures again, for up to three
  seconds, until the bar has gone; the page is unchanged.

## Each page's own channels (2026-12-23, `feature/footer-and-channels`)

- **Each page lists only its own channels.** Lichess on chess, Instagram on
  climbing, neither on home or English, where Instagram was a climbing link in
  front of someone who came for English. Notes follow their shelf through the
  generator's frames. The row is three or four columns by content. Home's
  JSON-LD keeps all the profiles: that list is for search engines.
- **"I usually reply within a day"** replaces "Messages, any time" beside
  Telegram. The Russian line, and "My own games" / «Мои партии» beside Lichess,
  are drafts for Igor.
- **Tried and dropped: the footer in plain letters.** "Your move" with the mark
  after it, like the Russian line, so the text alone wouldn't read "our mo e.".
  Igor compared the two and kept the drawn Y and v (2026-12-23).

## The feel note answers "what does it mean, is it slang" (2026-12-23, `feature/feel-note-meaning`)

- **Readers look the phrase up; the note only corrected it.** The standfirst
  now says it isn't slang or an idiom, what it is copied from, and what to
  say. The search titles and descriptions ask and answer the same.
- **A small table under the six phrases: what "feel myself" does mean.** The
  passive note's grouped-table pattern, no new CSS. It takes in the old
  footnote about "I'm not feeling myself". Checked in Longman ("not feel
  yourself") and Wiktionary ("feel oneself"); no dictionary we could open
  labels the confident sense slang, so the note says "close to slang".
- **Cut: the wrong/right pair in 01.** The figure and the table's first row
  show the same sentence.
- The Russian was written from the meaning, not line by line. Title, card and
  practice sentences are unchanged. New wording is a draft for Igor.

## The analysis note: ten thousand games, same rating (2026-12-23, `feature/note-play-study`)

`/notes/analysis/`, the second chess note, long-form: Igor's own article on
playing against going over your games (`tools/notes/analysis.py`), set word
for word apart from four fixes he agreed to.

- **The article's two tables are drawings.** Fig. 1: ten stopwatches, nine in
  the habit's ink, over the rating points an extra hour came with. Fig. 2: a
  rank of the board per activity, a piece standing at its link to peak
  rating. Fig. 4 is the score sheet five minutes leave behind; Fig. 5 the
  three-hour week to scale. All in `vignettes.py`, both languages inside.
- **The puzzle is seen from Black's side**, since the reader is Black:
  `flat_board(flip=True)`. Both answers, the "one move earlier" claim and
  every printed move are proved in `tests/test_chess_notes.py`.
- **Four engraved scenes** (`tools/engraving/analysis_scenes.py`), picked by
  Igor from eight, a plain and a rule-bending one per place: the impossible
  staircase beside the opening, a king made of books at "the same 0.58", the
  queen on a mousetrap before "free queen!", one lamp and one game at the end.
  They are `.essay__scene`, not `.essay__vig`: no caption, no number, no
  full-screen button. Only the lead can use the left column; from the first
  part on the headings are pinned there. The mousetrap stays below the
  folded answer, or it would give the puzzle away.
- **Numbers checked.** Fig. 2 matches Table 2 of the 2019 paper. In Fig. 1
  games are 0.9 an hour, not the draft's 0.8: two write-ups of the study give
  0.86. Its "March 2024" and "rapid" weren't in anything that would open.
- **The chess shelf has two notes, so it is rows now.** Each row's cover is
  half of its own board (`cover()` in `build.py`), where the climbing rows
  have their teaser drawings.

## The feel note: "feel works like am" (2026-12-23, `feature/feel-note-why`)

- **Part 02 has a new rule.** "-self for actions" was wrong both ways: it
  invites "I relaxed myself" and can't explain "I enjoyed myself". Now: feel
  is followed by how you are, as am is; myself is an object, used where
  someone or something else could stand. Igor asked for the swap and for no
  test run.
- **Read again as a whole (`feature/feel-note-fit`).** "I'm not feeling
  myself" sat right above "neither has room for myself", so its meaning now
  says "same as I'm not myself": feel still works like am. The practice line
  covers all four feel sentences, and the English table heading matches the
  Russian question.

## The feel note: a heading that says what's wrong (2026-12-23, `feature/feel-heading`)

- "Nothing to add." / «Добавлять нечего.» became "Myself is one word too
  many." / «Myself — это лишнее слово.» (the Russian is Igor's wording). The
  old one could have sat on any note. Changed everywhere it showed: the
  heading, the notes list, the pager, the share title and the share card
  (`card_v=2`); the caption under Fig. 1 lost its echo of it. Igor asked for
  no test run.

## Thirteen wrong or misleading lines in the notes (2026-12-23, `feature/notes-grammar-fixes`)

A teacher's read of all 30 English notes; Igor picked the group that taught
something wrong. English and Russian changed together.

- **agree:** "A state or an action?" was wrong, because agree is a state verb.
  Now "An adjective or a verb?" / «Прилагательное или глагол?», in the
  heading, share card (`card_v=2`), the English page's first specimen and the
  label on its engraving (`lesson.py`).
- **upper / higher:** "prices became higher" isn't natural English; now
  "prices are higher" and "went up".
- **recipe:** рецепт looks like receipt; it doesn't sound like it.
- **passive:** question 2 asks what you mean ("that it happened, or that
  somebody did it?"), since somebody did start the meeting. Happen has no
  passive because it never takes an object.
- **could-you:** "I was wondering if…" isn't a question, so the six lines
  "already sound like requests".
- **hear:** "only in simple" clashed with "Can you hear me?"; now "Hear rarely
  takes -ing."
- **third -s:** everyone can't be swapped for he, she or it, so it has its own
  sentence; modals (she can help) are in the footnote.
- **angry:** the "share feelings with people" trick is out: it doesn't explain
  with. The line now says about and at both work for a situation.
- **theme / topic:** test item 6 is an email with no subject line.
- **weigh:** two test sentences keep their t, so the hint says two.
- **normal:** нормально is "It went fine"; "went well" is for better than
  okay. Share card `card_v=2`.
- **cook:** "a professional cook" would be a chef; now a school canteen.

## Explanations that didn't explain (2026-12-23, `feature/notes-explanations`)

The second group from the teacher's read, each point checked again before it
was changed. English and Russian changed together.

- **noun-verb-stress:** the opening named no words and compared them to
  conflict, which is one of them; it now names two pairs. A footnote says
  which words don't move (rePORT, supPORT, conTROL; COMment, ANswer).
- **word-order:** the test asks where always, already and very much go, and
  nothing taught it; now a footnote does. "Request the review / review the
  request" swaps the action and the object, and the text says so. The claim
  that word order gets you misheard more often than accent had no source.
- **percent:** the word to swap in is proportion. Portion needed an exception,
  because nobody says "a high portion".
- **fun-funny:** funny also looks like fun's adjective (sun, sunny). "A choice
  made twenty times" lost its number. "The brain doesn't delete the wrong
  link" stays: it fits what extinction research says about old learning.
- **hear:** "two forces", the word in Igor's post. Anchors hold, they don't pull.
- **manage:** could is right for one moment with see, hear, feel, understand
  and remember.
- **redact:** the figure says «замазать, скрыть» in place of «цензурировать»,
  since the note goes on to redact passwords.
- **will-be:** the two mistakes with будет, one sentence each.

## Two reviews marked like homework (2026-12-24, `feature/marked-reviews`)

- Artem's and Shokhrukh's quotes say where they started and where they got
  to. The first is underlined in amber, the second in green, in both
  languages, on home and `/english/`. Not a word of the quotes changed.
- **Why an underline.** `.mark` can't be seen inside a quote (already `--fg`
  at 500), which is what had held SITE-PLAN E4. 2px, so it isn't taken for a
  link's 1px hairline.
- **Written as longhands on purpose.** Older Safari drops the one-line
  `text-decoration: underline 2px <colour>`, and the marks with it.
- **Only a quote that says both.** Marking one with no clear "before" would be
  reading something into it that the reviewer didn't write.
- **No hidden "before" / "after" for screen readers.** It would be read out as
  part of the quote, and the words already say it; the ink only points.
- `initVoices()` copies the row with its marks, so nothing changed in
  `main.js`. The page's length is the same to the pixel.

## Discipline pages: the method closes on an engraved photo (2026-12-24, `feature/engraved-photos`)

One wide engraving, drawn from a real photo, replaces the photos at the end
of each method section (plan 2 of the twelve): the lesson on English, the
park board on chess, the board on climbing. The captions are the photo
view's own. The photos it replaced are all still in the photo view.

- **`tools/engraving/photo.py`** draws a photo as horizontal lines that swell
  with its darks (cream) or its lights (charcoal). Two drawings, not one
  inverted: swapping the inks of one file turns the photo into a negative.
- **Four files a plate**: wide and phone, in each theme's `--fg`, on a
  transparent ground. Both themes' images are in the page; the hidden one is
  `display: none` and lazy, so it never downloads (a test holds that).
- **The phone crop is its own**, 4:5 and close in. With the wide drawing's
  crop and thicker lines (14px of 1200) the face was lost; at 10px it reads.
- **The climbing crop.** `climb-06-wide` is the landscape photo, but engraved
  the climber disappears among the holds. `climb-01-board`, cropped from the
  hand to the knee, reads at once.
- **The lesson photo is Igor's retouch**, `reference/engraving/article-hand.webp`:
  the hand rests under the chin. The retouch garbled the headline on the
  laptop, which the lines hide but the lightbox would show, so the photo view
  keeps the original.
- **Height**: never more than the screen under the masthead.
- The picture is the section's boundary, so the section gives back its bottom
  padding and the next one its rule.

## Awkward phrasing (2026-12-24, `feature/notes-phrasing`)

The third group from the teacher's read: fifteen lines a native speaker would
trip on. The Russian changed only in weigh, drunk, upper / higher and café,
since the rest was a problem of the translation.

- **Thirteen contact texts:** "from the outside".
- **fun-funny** has a new English title, "Fun isn't funny." "Train the pair, not
  the correction" is Igor's slide put into English word for word, and nobody
  trains a correction. The Russian keeps his line. Share card `card_v=2`.
- **variant:** «Дело не в словаре» answers nothing in English; the heading now
  comes from the same slide, "Sounds familiar, means something else."
- **weigh:** "Here the verb came first", which is what the paragraph under it
  says. Weigh isn't the only verb: to weight exists too.
- **theme / topic:** not "a word for each meaning", since theme has two of them.
- **drunk:** "he's drunk" right after "have, has" read as "he has drunk", so it
  has its own sentence, with is in full.
- **upper / higher:** the opening question about gamers was never answered.
  "Commands a higher salary" is correct, but too advanced for a table of basics.
- **will-be:** "base form" throughout, the term the paragraph starts with.
- **word-order, passive, cook, third -s, café:** one line each.

## Small additions (2026-12-24, `feature/notes-additions`)

The last group from the teacher's read, six points. English and Russian changed
together.

- **could-you:** the strike was on ", please", as if please were the mistake.
  It's on "Send me" now, and please stays in the corrected line. The index row
  and the share card (`card_v=2`) match. `/english/` has its own copy of this
  specimen and strikes the order too since `feature/please-strike`;
  its corrected line leaves please out, or it wraps on a desktop.
- **hear:** the note already said "Do you hear me?" sounds stern; it now offers
  "Did you catch that?" as the polite way to ask.
- **au:** a plain hint for /ɔː/ (NQ11): law and saw, or a long Russian о.
- **api-key:** the R row said /ɑː/ beside «ар». It's /ɑːr/, American, and a
  footnote gives the British one.
- **café:** résumé is American; in Britain it's a CV.
- **serial:** in Britain, series can also mean one season.

## A label stands where its title stands (2026-12-24, `feature/labels-in-line`)

- "The method" and "Who this is for" have centred titles, and their small
  labels sat at the left edge. They are centred now, as the label over the
  home page's three doors already was.
- The reviews' title was centred over a label at the left. The title moved
  left instead: the row of quotes under it reads from the left edge.
- **Russian at 320px.** "Как я тренирую шахматистов" and "…скалолазов" don't
  fit beside their number. They broke in two there, and so did the number's
  dash. `flex-wrap` now drops the words under the number, whole.
- Only layout moved (no `transform`), and only in `style.css`.

## Photos printed on the page's paper (2026-12-24, `feature/photos-on-paper`)

On cream, a black-and-white photo's white is now the page's cream, not a
brighter white beside it (plan 3 of the twelve): the discipline pages' hero
photos, home's strip and the photo view. The files are untouched, and so are
charcoal, the colour portraits and the photo in the lightbox.

- **How**: `--photo-blend: multiply` on cream, `normal` on charcoal, where a
  multiply would turn the photo black. No tint: sepia drifts toward amber.
- **Brightness 0.98 -> 1.04** in cream's `--collage-filter`. The multiply takes
  about 7% of the light; this gives most of it back to the greys. At 1.06 the
  forearm in the chess photo started to lose its detail.
- **Each photo blends into its own frame**, which carries `--bg` and
  `isolation: isolate`, not into the page behind it. A reveal or a View
  Transition cuts an element off from its backdrop while it runs, so a photo
  blended into the page would show raw white and then snap to cream.
- **Opening a photo.** The lightbox has the photo's real white, so it used to
  arrive in one frame. Its snapshot now starts at the paper's lightness
  (`--photo-lift`) and brightens as it grows, on the same curve and time.
- `--lightbox-filter` keeps the lightbox at the old values.

## School students on the English page (2026-12-24, `feature/english-school-exams`)

Igor teaches school students too, and the page only spoke to
adults. Nothing was added to its length: the lines that were there say more.

- **The chess page's For me / For my child switch** now stands over the
  English chain as well. It opens on "For me"; "For my child" turns all ten
  links into a school student's version (one-word answers, behind the class,
  freezing when called on, marks that won't go up), and the message to
  Igor starts with "I'm looking for an English tutor for my child". `main.js`
  needed no change: it is the same `.rows__kid` / `.row__kid` markup.
- **Said without a click**: a sentence in §03's intro and one in the contact
  text. §03's title is now "Where's the weak link?", as on chess, since it may
  be the child's.
- **Search**: the description names adults and school students, and the
  structured data lists the school phrase. The title stays.
- **The hero stays as it was.** It is for people who know English better than
  they speak it, and that is still who the page is for first.
- **ЕГЭ and ОГЭ were in the first draft** and came out at Igor's word: school
  yes, school exams no. IELTS and TOEFL stay, for adults.
- The words, both languages, are drafts for Igor.

## Преподаватель, not коуч (2026-12-24, `feature/ru-prepodavatel`)

Igor's word for himself in Russian. It replaces "коуч" in the by-line of every
English note, the notes page's description, and the home page's Russian title,
description and JSON-LD. The home title now names both roles: "преподаватель
английского, тренер по шахматам и скалолазанию". The English is
unchanged.

"Репетитор" is what people type, about twenty times as often as
"преподаватель" ([Yandex Wordstat](https://wordstat.yandex.ru/), 24 December
2026), and the English page already had it in its Russian title. It now says it
in sight too, once: "Репетитор английского" above the hero, in place of "Уроки
английского". "Репетитор по английскому" would take a third line at 360 and
375px; this wraps as the old words did.

## Look forward to (2026-12-24, `feature/note-look-forward`)

A grammar note on `to` as a preposition, `/notes/look-forward-to/`, at Igor's
request. All draft (NQ44).

- **The library had one example already:** "He's used to working late" in the
  used-to note, with no reason given. That note is about sound, so the grammar
  got its own page, and the two link to each other.
- **The check comes before the reason:** put "it" after to.
- **Agree is the exception** and the note says so: "I agreed to it" passes the
  check, but the verb is "agreed to help".
- **Left out:** committed to, where both forms turn up.

## In the content, amber means a mistake (2026-12-24, `feature/amber-means-mistake`)

Plan 5 of the twelve, with two changes to it. The same amber bar marked "I am
agree" and stood beside good advice in the method cards.

- **Method cards (three discipline pages): the line is gone**, not grey as
  planned. The cards already have a grey rule between them, and a second one
  beside each example read as a table. The serif title and the grey text
  separate the two parts, and the example gets the full width of its card.
  `--page-ink`, meant to give each page its own colour there, was never set,
  so climbing's line was amber too.
- **`.more-link` is underlined in green**: "Find your level" was amber in the
  English hero and green (`.page-cta`) further down the same page.
- **Home's method intro: the phrase is plain bold.** "Right at the edge of what
  you can already do" is no correction, and in green it looked like a link.
- **Still amber on purpose**: the mark, the English and chess doors, the scroll
  line and the pointer dot. They are the brand's ink, not a mark on the text.

## A heading belongs to what follows it (2026-12-24, `feature/closer-headings`)

Plan 11 of the twelve, with three changes to it. Between the rule and the
content, a section's gaps were 117, 51 and 90px at 1280: the heading stood
almost as far from its own content as from the section above. They are 117,
26 and 56 now, the label gap that the who section already had.

- **`--head-gap`** is the space under a heading, one name because the plates
  subtract it: a plate's sky keeps the distance it had.
- **A phone keeps the 48px under the heading.** The plan had 36, too near the
  24 between a heading and its intro to tell the two apart. Only the label
  moves there (28 to 18px).
- **The method's intro on home sits 28px under its heading, not 77.** That gap
  was the two-column heads' gutter, used as a row gap in a stacked head.
- **"Opens Telegram" gets more room, not less** (10 to 18px): the g of
  "English lesson" nearly touched it.
- The space above and below a section is unchanged.

## The contact headline is a speech bubble (2026-12-24, `feature/message-bubble`)

Plan 7 of the twelve was a whole contact section in solid green. Mocked up on
the real pages it had three faults: 1.4 screens of green (1.6 on a phone) ran
straight into "Your move.", so the page ended loudly twice; on charcoal the
footer is cream, so the page went charcoal, green, cream; and the headline
still didn't look like a link. Igor asked for a compromise and saw the section
in sage (small grey text falls to 4.3:1), sage with an underlined headline, a
deeper green (a third colour), and the headline alone in a bubble. The bubble
was built in solid green first, then compared with sage.

- **The shape**: `.contact__cta` is the hero message button grown up, its tail
  towards the portrait's face. Home has no portrait here, so its tail hangs
  down towards the figure at the table.
- **The colour**: `--sage` on cream, where a lighter one faded into the page.
  On charcoal sage is 1.4:1 against the page and the bubble was hardly there,
  so `--message` is a greener mix, 2:1. The words read 8:1 or better.
- **Smaller type under 900px**, and smaller again in Russian: «скалолазанию» has
  to fit beside the photo at 320px. On home's laptop layout it is a little
  smaller too, so the English stays on two lines.
- **The pointer dot is cream over it on charcoal** (`.on-message`): green
  doesn't show there.
- **The notes' ending is unchanged**, so the rules are scoped by
  `.sec--contact:not(.sec--contact-note)`.

## Home: three large photos (2026-12-24, `feature/three-photos`)

Plan 8 of the twelve, without its engravings. "See me at work" had five small
crops of one weight. It has three now, edge to edge, one per discipline and
English first: the club, the bench, the board.

- **Photographs, not engravings.** The row promises to show Igor, and in the
  engraved mockup his face was hard to read. English and climbing already
  close their method on engravings of the same photos.
- **No names under them.** The headline and the three doors say them already.
- **Three across on a phone too**, cropped 2:3 so they gain height. One large
  photo with two below was mocked up: 460px longer, and most of the large one
  was the backs of two heads.
- **Never taller than the screen** under the masthead, as `.engraved`.
- The park board and the coaching photo left the row; both are in the photo
  view. The link, its name and the way into `#collage` are unchanged.
- **The title is one line with its arrow, in Russian on a phone too** (Igor).
  The arrow had dropped onto a line of its own. The title now takes the size
  that fits (24px at 375, 19 at 320), and the notes' title under it matches.

## The wall of mistakes (2026-12-24, `feature/wall-of-mistakes`)

On `/english/`, the three newest-note cards under the specimens are now a wall
(plan 9 of the twelve): thirteen mistakes from the notes, struck and corrected
in one line each, every one a link. Home, chess and climbing keep their cards.

- **Not the plan's version.** Eighteen at nearly the title's size (40px against
  46) competed with the title, ended ragged with one phrase stranded, and on a
  phone became a plain list. Igor liked the look, so the look stayed and the
  setting changed: a small title, thirteen phrases, five full lines.
- **How the lines stay full.** The type is a share of the block's width
  (`100cqw / 29.5`), so the lines break in the same places at every width from
  720px; `text-align-last: justify` opens the gaps between phrases, and each
  phrase is an unbreakable box. The order was searched for so that no gap is
  over 2.2em, in both languages (the last brick is longer in Russian).
- **A new note doesn't join by itself.** The list is `WALL` in
  `tools/notes/build.py`, each phrase the note's own `wall`. Changing one means
  fitting the lines again; the tests say when they no longer fit. The count in
  "all 30 notes" follows by itself; in Russian it stands after a colon («все
  заметки: 31»), because «все» can't take a singular («31 заметка»). The build
  stops if the page's specimens link to a note that is also on the wall.
- **Phones** show the first eight as one paragraph with slashes between.
- **Screen readers** get two sentences ("Incorrect: my chef. Correct: my
  manager"), not the merged line, which would read "my chef manager".
- **Given up:** the notes' titles, which the cards showed.

## The phone review's fixes (2026-12-25, `feature/phone-fixes`)

A design review of the phone pages, twice, against 20 Awwwards sites at phone
size, then every point fixed at once at Igor's word. Sizes are for a 390x664
screen unless said. From 900px nothing moved but the level test's opening
paragraph, which is two paragraphs now.

- **The level test.** "Start the test" stood at 671px (759 in Russian), below
  the first screen; on a phone it now comes before the list of what the test
  tells. The result's one booking link was six screens down; under 900px the
  same link also stands under the level, after the lines on what a 12-minute
  test can't know, because the lesson is the answer to them.
- **The masthead is 120px, was 140, and stands on the two margins.** The
  mark's ink and the bracket over the icons start on the left one, "RU" and
  "Notes" end on the right one. Its height no longer changes on scroll. The
  row gap is 14px because the heading now sits under the mark, not beside it.
- **A phone on its side**: one 70px bar that hides on the way down
  (`phoneMast` in main.js), and a hero photo no taller than the screen (the
  English one was 950px on a 340px screen).
- **iPhone SE** (375x553): 97px of the portrait showed above the message bar,
  now about 200. The title is a step smaller there and only there.
- **Section padding on a phone is 60px, was 90** (`--sec-pad`). Plan 11 had
  left it alone; the review counted 180px of nothing at each rule.
- **The method and who heads stand left on a phone.** Their intros run to
  seven and eight lines, which don't read centred.
- **The small chain is gone from the discipline pages on a phone**, where the
  large one follows a screen later. Home keeps it: it has no other.
- **The wall** says "Tap one to see why it's wrong" where there is no hover
  (`.wall__hint`, written by `tools/notes/build.py`); its last link has its
  own line, with no slash before it.
- **The notes' ending** has a green underline under 900px. The bubble stays
  with the four pages.
- **The photo view**: the lightbox arrows stand under the photo on a phone
  held upright, in full ink; on several photos they couldn't be seen. Photos 09
  and 15 run edge to edge like the leads.
- **Small**: the hero's message button takes the whole column; links inside a
  paragraph answer a 44px finger; the boards' coordinates are 12px, were 10;
  the overgrip figures that scroll say so.

## Faster pages (2026-12-25, `feature/faster-pages`)

Five fixes from a technical audit of the live site. Nothing looks different;
the site arrives sooner. Measured with the CPU slowed 4x on a 1.6 Mbit/s,
150 ms line: see the table at the end.

- **The headline rises from the first paint.** It waited for the fonts, GSAP
  and `main.js`, so on a slow phone the page stood without its headline for
  over a second. Same rise, curve and stagger, now a CSS animation
  (`line-rise`); the masthead mark draws with it the same way. `main.js` only
  reports the landing (`watchHero`: `.hero-done`, `vitnyr:heroin`, which the
  home mark waits for). The guard against a stuck tween went with the tween.
  The level test no longer rewrites its opening screen on load, which would
  start the title twice.
- **Large engravings left the HTML** (`tools/build/`). They were 80% of the
  home page. Each becomes a file named by its content; `engravings.js` puts
  it back into the same `<svg>` about a screen before the reader gets there,
  and fetches the rest once the page has loaded. Drawings in a hero stay in
  the page. The footer clock looks its hands up on each tick, because its
  drawing can now come after `main.js`. Without scripts a reader gets all the
  text but not these drawings (they are `aria-hidden`; their descriptions
  stay).
- **Both languages are written at build time**, `dist/<page>` and
  `dist/_ru/<page>`; no address changed. The edge function used to rewrite
  every page on its way out, and nothing told a returning browser that it had
  the page already, so every visit downloaded it all again. Now it only picks the
  file, and a returning browser gets "304, not modified". `/_ru/...` redirects
  to the public address. All 88 page-and-language pairs were compared, tag by
  tag, with what the old function sent: identical apart from the changes here.
- **CSS and JS are named by their content** and kept for a year. Two rules in
  `_headers` matched the vendor scripts, and Cloudflare joins the values
  instead of choosing one. The `?v=` keys no longer matter to the live site;
  neither does the trap of asking for a new key before its deploy is live.
  Plain `/style.css`, `/theme.js` and `/main.js` still answer, for browsers
  holding an older page.
- **Pages are recognised by the build's time, not their ETag.** The first
  preview sent no ETag on its pages although the local runner did: Cloudflare
  removes it from HTML after the function, strong or weak. So the build writes
  `Last-Modified` into `_headers` and the function answers 304 to it. Check
  this on a preview, not locally.
- **The edge function is tested on every pull request**
  (`.github/workflows/tests.yml`, six parts side by side). Its tests used to
  be skipped wherever wrangler was missing, which was everywhere; on GitHub a
  missing wrangler now fails.

Old build against new, both under Cloudflare's local runner, median of three,
milliseconds (repeatable with any throttled browser; no Safari or real phone
was measured):

| Page | first paint | headline starts | headline is in | scripts ready |
|---|---|---|---|---|
| Home | 1165 → 953 | 2373 → 1008 | 2937 → 1558 | 2280 → 1756 |
| Home, Russian | 1175 → 968 | 2756 → 1023 | 3309 → 1588 | 2660 → 1740 |
| English | 1102 → 959 | 2377 → 1014 | 2927 → 1564 | 1932 → 1794 |
| A long note | 1250 → 1039 | 2348 → 1091 | 2827 → 1575 | 2247 → 1869 |

Ten pages in both languages, themes and widths (375, 1280) were compared
pixel by pixel with the old build: 78 of 80 identical, two differ by one pixel.

## The audit's later list (2026-12-25, `feature/audit-later-list`)

The five smaller items left over from the audit behind "Faster pages".
Nothing looks different.

- **Security headers.** `_headers` has HTTPS-only for a year (no preload, no
  subdomains: both are hard to take back), no framing, and no camera,
  microphone, location, payment or USB. The build adds a
  Content-Security-Policy, because it names each script written into a page
  by its hash (`POLICY`, `inline_scripts` in `tools/build/site.py`). Inline
  styles stay allowed: the drawings and GSAP both use `style=""`. Cloudflare
  adds two things on the real domain only, never on a preview: its email
  script (same address, so allowed) and Web Analytics (named in the policy).
- **Russian pages speak Russian to a screen reader.** Photo descriptions, the
  menu's name, the mark's link and the photo view's buttons were English
  there. `data-alt-ru` and `data-label-ru` are the twins.
- **Each page carries its canonical as sent.** Only Russian pages did;
  English ones got theirs from `theme.js`, which a crawler has to run. The
  404 has none (the Russian one had).
- **The next page is fetched before the click**, when the pointer rests on
  its link or a finger lands on it (speculation rules, `PREFETCH`). Chrome and
  Edge do it; a browser that doesn't know the rule ignores it.
- **Gone:** the first overgrip plates (eight bitmaps, 1.1 MB, replaced by
  drawings long ago) with the code that placed them, the one-note shelf card,
  the mistakes' label links (no page has had one since 2026-12-21) and the
  styles of all three. The old share cards of re-carded notes (`og-note-feel`
  and four others) stay: links already shared may still show them.

A trap: shortening `.essay > :not(.essay__plate):not(.essay__vig)` lowered
its weight, and `.essay > .puzzle { max-width: none }`, which had never
applied, began to. The chess note grew 21px. Only the pixel comparison with
the old build saw it.

## Every note, edited twice (2026-12-25, `feature/notes-line-edit`)

Igor asked for two passes over the 36 notes instead of approving each line:
one as an English editor, one as a Russian editor. About 80 small changes; no
note changed its point, its headline or its share card.

- **English:** lines translated word for word from Russian ("the one to fix",
  "how they sound to a native ear"), a dangling "as a noun, the weight…",
  "Finally I managed to" (which reads as relief) to "In the end". One
  spelling for the whole library, British: analyse, recognise. A bare `)` as a
  smile is Russian; the English has `:)`.
- **Russian:** phrases built on English ones («разная работа», «наслушанный
  паттерн»), the report tone in the calculation note, missing dashes before
  «это», and phonetics words: consonants are feminine throughout, and s is a
  свистящий, so used to «свистит», not «шипит».
- **A number was wrong.** Danion's grip study (PubMed 17879895) gives the
  margin on top of the minimum: 155% for climbers, 148% for others. That is
  about two and a half times the force needed. The Russian said one and a
  half; the English could be read both ways.
- **The overgrip note has its sources**, five studies. Four
  abstracts were read; Fuss 2020 only through a search summary.
  Igor's elbows are back in the Russian: both of his own drafts have them.
- **Aagaard is «Огард» in Russian**, as on his Russian editions.
- Still not readable from here: McVittie's elbow article (NQ40).
- **Read once more on 2027-01-01,** every changed line in full: ten of the edits
  were reworded (two English, eight Russian), at Igor's word.

## The test's start, Russian line breaks, a lighter photo (2026-12-25, `feature/test-start-breaks-photo`)

Four changes Igor picked from the design review, each built in the simplest
of the ways compared.

- **The level test asks one thing about you.** It opened with eight IT jobs
  and "Not in IT", which led to a second list. The job was never used: only
  IT or not picks the questions. Now one list of nine, IT first, students
  second. `S.role` is gone and `S.field` says it all; a sitting saved
  before carries on. "School or university" alone could be a teacher's
  answer, so it says "School or university student" / «Учусь в школе или
  вузе».
- **"Start the test" is on the first screen everywhere.** In a 1280x600
  window its foot was at 719px (Russian 824), now 480 (585). The button
  comes before "At the end you'll know" in the HTML itself, so the phone's
  `order` rules went; from 900px that list stands in the empty right half.
- **Russian lines break well.** A one-letter word doesn't end a line, a dash
  doesn't start one: the build puts a non-breaking space there
  (`no_stranded_words` in `tools/build/site.py`), about 44 bytes a page and
  no script. On 44 pages at 320, 390 and 1440px, 759 bad breaks became 9,
  letters that the notes quote as letters among them. Write ordinary spaces;
  the static files and the artifact don't show it. The test writes its own
  screens, so `glue` in `test.js` repeats the rule.
- **The English photo is printed lighter, and wide on a tablet.** The figure
  takes `--collage-filter-lit`; the same photo elsewhere is unchanged. A tone
  curve saved into the file kept more of the tiles but left the face as grey
  as the wall behind it. Between 681 and 899px the photo is 3:2 like the
  other two pages', so the first screen shows Igor and not the plant.

Two traps. A regular expression with a lookbehind makes Safari before 16.4
refuse the whole script, so `glue` has none (a test checks). And a grid row
left at `auto` grows to a tall photo: the box was 3:2 but showed the photo's
top, until the row was `minmax(0, 1fr)`.

## Fewer words on the discipline pages (2026-12-26, `feature/small-tweaks`)

Igor's small cuts, no layout change.

- **No captions under the photos** on `/english/`, `/chess/` and
  `/climbing/`: neither the hero photo nor the engraving that closes the
  method. The photo view on the home page keeps its own.
- **The contact line doesn't name the discipline:** "Message me for a free
  trial lesson." (climbing: "session") / «Напишите мне — первое занятие
  бесплатно.», on the notes too. The Telegram prefill still names it.

## The reviews can be taken by hand (2026-12-26, `feature/reviews-grab`)

The row on home and `/english/` only answered the page's own scroll, so a
review that had gone by couldn't be brought back. It is the same drifting
marquee (Igor kept it over a still swipe row on 2026-12-05), and now a
sideways trackpad swipe, a drag with the mouse or a finger, and two arrows
beside Pause move it too. It then rests 6 seconds (`REST`) and drifts on the
way it was last sent; under the pointer it holds as before.

- **One `x`.** Drift, swipe, throw and arrow all move the same number in
  `initVoices()`, so the loop has no end either way. A native scroller was
  not used: jumping `scrollLeft` at the seam kills the swipe's own glide.
- **A swipe keeps the axis it began on**, so a slanted one doesn't move the
  page and the row together. Sideways, `preventDefault` stops the browser
  going Back and `stopPropagation` keeps Lenis out.
- **On touch** the row has `touch-action: pan-y pinch-zoom`: up and down is
  still the browser's.
- **The arrows** are the way to do it without dragging (WCAG 2.5.7). They
  bring the next review's words to the page's left edge.
- The words in the row can't be selected any more, since a drag moves it.

A trap: `x` wraps at the loop's end but a running arrow tween doesn't, so a
quick second press started from the wrong side and ran a whole loop. `stepAt`
and `stepTo` keep the unwrapped numbers.

## The climbing teasers, engraved (2026-12-26, `feature/overgrip-gauge`)

Igor saw that the three teasers on `/notes/climbing/` don't speak the
notebook's language: even outlines, no hatching, solid blocks of colour. They
were drawn by hand outside the generator. Same three ideas, redrawn in it; the
gauge is his pick of four sketches.

- **`vignettes.py gauge`, `hammock` and `claw`** write `overgrip.svg`,
  `rest-alone.svg` and `talon-grip.svg` in `tools/notes/covers/`. Shaded on
  one side, ruled behind, the colours as strokes.
- **A finger alone reads as a sausage or a trunk.** In the hammock it has a
  whole nail, creases and a blanket over its base; the claw has a thumb and
  two more fingers.
- **A teaser carries its own line weights** (`TEASER_INK`, `Teaser`), since it
  stands outside `.vig`. At 290 units wide its lines match the notebook's on
  screen. Don't hatch closer than 2.8: at 116px on a phone it turns grey.

## The perspective note, in English (2026-12-26, `feature/note-perspective`)

`/notes/perspective/`, from Igor's post; the post and the brief are in
`reference/linkedin-posts/perspective.md`. The parts are the other word notes'
(ladder, table, pull rows, test), nothing new in the CSS.

- **The fix comes before the explanation**, the other way round from the post:
  a reader arrives with "perspective job" and wants the phrase.
- **English first, then the Russian, written from the post** and not from the
  English page. The lines differ where the languages do: in Russian what the
  native speaker hears is said in Russian, as on the serial and cook notes.
- **The newest note isn't always the index's first row.** It opens its own
  chapter; Grammar stays on top. The chapters test had it the other way, which
  only held while the newest notes were Grammar.

## The climbers on §01's wall get a body (2026-12-27, `feature/climber-anatomy`)

Igor, from his phone: the "quads push, hips in" figure "doesn't look like real
anatomy". It didn't: the knee bent backwards, away from the wall, with the shin
level behind it, and nobody had hands, feet or a neck. The same pose stood in
both overgripping drawings, and "where now?" had the same knee.

- **All six drawings are one person now**, `man()` in `mistakes_r5.py`: an
  outline round each bone, with segment lengths at a real body's share of its
  height. `ik()` places the elbow and the knee, and a pose out of reach stops
  the generator.
- **The muscle is drawn on the limb, where it is** (quads on the front of the
  thigh, biceps, the finger flexors on the wall side of the forearm), not as an
  oval round a stick.
- **The holds moved with the poses.** Long arms and long legs need a taller
  span than bent ones, so each pose names its own two holds.
- **One path per part.** Its paper edge is the same path's stroke under the
  fill (`paint-order`), and the curves are relative: written twice in absolute
  numbers they added 100 KB to the page, this way about 40 KB (7 KB compressed).
- The finger notes and the plates keep their own stroke figures (`.person`).
- **Inked as an engraving, not a silhouette** (`feature/climber-engraved`). Solid
  bodies were the loudest thing in the section, louder than the muscle they
  were there to show. Now a contour with paper inside, a few strokes on the
  shaded side (`shade()`, longest in the middle, 3.3 apart so they stay
  separate at 150px on a phone), the far limbs fainter, the shoulder an open
  line, and the muscle the only solid shape.

## Four small fixes, mostly on charcoal (2026-12-27, `feature/dark-mode-fixes`)

From a designer's look at the two themes side by side; Igor picked all four
from before-and-after pictures.

- **The hero's button takes the contact headline's green on charcoal.** At 30%
  green it stood 1.4:1 from the page, now 2:1. `--sage` is that mix now and
  `--message` just points at it. The pointer dot turns cream over the button,
  as it did over the headline.
- **Black chess pieces have a heavier outline on charcoal** (2.1, was 1.1),
  on the chess page and in the notes: there the outline is all they are.
- **The climbing photo is printed about 12% dimmer on charcoal**
  (`--collage-filter-dim`): its white wall was brighter than the headline.
- **The bench photo that opens the photo view is printed about 40% lighter** in
  both themes (`--collage-filter-dusk`); it was the darkest of the fifteen.
  Enlarged, a photo with a print of its own keeps it.

Looked at and dropped: a lighter green on charcoal (it changes the mark, and as
text the two inks are already close, 4.7:1 and 5.1:1) and a softer white for
headlines (no visible gain). Dimming the English photo hides Igor's face.

## Climbers' reviews (2026-12-30, `feature/climbing-review`)

Seven, from Igor's climbing students, between "Who this is for" and the
contact section, unnumbered, where the page's placeholder was. The same
drifting row as home and English, without the LinkedIn link.

- **Their texts whole**, only spelling tidied. The Russian is a translation,
  put the way climbers talk rather than word for word, and gives no gender. A
  line under the title says so, and so does each card. Grades are marked amber and green in the
  three quotes that have a before and an after.
- **Smaller type on wider cards** (`.voices__band--long`). Whole reviews are two
  or three times as long as the LinkedIn excerpts: at the usual size the row was
  1042px tall in Russian at 1280px, more than a laptop's screen.
- The test that keeps other disciplines off a page skips "Перевод с
  английского": it names a language, not a discipline.
- The home strip stays "English students": all of its reviews are.

## A translated review shows its original (2026-12-30, `feature/review-originals`)

Igor's idea: a way to see the original of every translated review on the Russian
home, English and climbing pages. The mark «Перевод с английского» is now a
switch, "Перевод с английского / Оригинал". The reviews written in Russian have
none, and the English pages need none.

- **First built as an eye button under the text**, "Показать оригинал", then
  redrawn the same day: the mark above and the button below were one idea in two
  corners, the button's words changed on every press, and an eye says "show or
  hide", not "another language". It now looks like the For me / For my child
  switch, its words never change, and it sits above the text, so the reading
  starts under the finger that pressed it.
- **The build used to strip the English.** The original is marked
  `data-original="en"`, and `site.py` keeps such a paragraph on the Russian
  page, hidden. It is the one place where a page carries two languages.
- **The row's second copy was inert**, so half the time the switch on screen
  would have been dead. The copy's buttons work now, stay out of the tab order,
  and a press turns the review in both copies.
- **The row waits** while an original is open. Both texts share one grid cell,
  so nothing on the page moves.
- With the keyboard, each switch brings its review on screen: the browser's own
  scroll to it would have shifted the row off its loop.

## The trial says what's free (2026-12-30, `feature/trial-wording`)

Five wording changes Igor picked from a before-and-after list, then edited once
more in each language.

- **Russian says «пробное занятие бесплатно»**, not «первое занятие»: the free
  part is 30 minutes, and a chess lesson is 60. Buttons, contact headlines, the
  phone bar and the 404 page. «Мне» went from «Напишите мне —»: with it, home's
  headline ran to three lines on a phone.
- **The Russian Telegram messages ask for a «пробное занятие»**, without
  «бесплатное»: nobody writes both, and the page has already said it's free.
- **English says "free, no strings attached"**, where Russian already said «без
  обязательств».
- **Home's top line is "Igor Shatsev / Yerevan & online"**: nothing in the hero
  said lessons are online. "1-on-1 & groups" went, so it stays on one phone line.
- **Chess and climbing offer the small first step after the examples**: "Send me
  … and I'll name one." One, not the whole set, because the contact section
  promises one. The same link and the same message as there.
- The portrait on a discipline page is described by that discipline only.

## LinkedIn off chess and climbing (2026-12-30, `feature/linkedin-off-chess-climbing`)

Igor's call: the profile is about English, so it is no use to someone who came
for chess or climbing. Their contact rows are now Telegram, the page's own
(Lichess, Instagram) and email; the notes on those two shelves follow. Home and
English keep LinkedIn. Every row is three across from 1100px, where these two
had four. The search data (`sameAs`) still names the profile: it says who Igor
is and nobody reads it on the page.

## Climbing's facts row gets a result (2026-12-30, `feature/climbing-fifty`)

"50+ climbers back from injury or up a grade" stands between 7c and the price.
Climbing was the one discipline whose first screen said nothing about its
clients. The number is Igor's, and counts the ones who recovered or improved.

- **The label is a clause, so it has its own layout** (`.creds__long`). On a
  phone it takes the full row under the two short figures: in half a phone the
  Russian ran to five lines. Wider, it is held to 340px (230px from 900 to
  1100px), so the Russian folds and the price stays in the same row.
- The labels' 1.4 leading and their start alignment now hold at every width, not
  only on a phone, or a wrapped label pushes its neighbours off their numbers.

## From reading to writing (2027-01-01, `feature/easier-to-message`)

Igor asked for more messages without losing the look, and for this to stand on
`main` alone, apart from the other open branches. What a reader needs before
writing was already on the pages; the weak places were the steps around the
message itself.

- **The contact text on the discipline pages is three labelled parts**
  (`.terms`): the trial, what comes after it, what to write. It was one grey
  paragraph, 8 to 12 lines on a phone, with the trial and the price in the
  middle. The words are the paragraph's own, and the parts replace it. The two
  blocks cut in November ("How sessions run" and First / Then / After) repeated
  it, so don't add a fourth. Home's short text is as it was. The chess and
  climbing note shelves used to borrow the whole paragraph; they have a short
  text of their own now (`lede_en` in `tools/notes/build.py`), as the English
  shelf did, because a note's ending is short.
- It is a `dl` with no `<div>` inside, because `tools/notes/lib.py` cuts the
  text at the first `</div>`.
- **The phone bar counts what is ticked** under "Which of these is you?": "In your
  message: 2". A tick already joined the message, but once the list had scrolled
  away nothing said so. CSS draws it from an attribute (`data-picked`), since
  `applyLang()` would flatten a child; the bar keeps its height.
- **A line for whoever comes back from Telegram** (`.sent`, `initSent()`). The
  link leaves the page, and the page never learns what came of it. In OONI's open
  data about four in five tests of `t.me` from Russia found it blocked or broken,
  every month from September to December 2026 (in Armenia, Georgia and
  Kazakhstan, 0 to 1%). So on the way back the page says when Igor replies and
  offers the app itself (`tg://`, with the same message) and the page's own
  email link. It is empty until a tap, has a close button, and sends nothing
  anywhere.
- The tap is kept in the tab (`sessionStorage`), and the line listens for
  `pageshow` as well as `visibilitychange`: a browser inside an app can open the
  link in the same tab, and Back then loads the page afresh.
- **The figure for his students leads to their reviews**: "100+" on English and
  "50+" on climbing, with "In their words", the section's own title. The first
  review is about 8 phone screens down on English and 6 on climbing. No count
  beside it: "6 reviews" under "100+" makes the 100 look smaller. Chess has no
  reviews yet, so no link.
- **The Russian line under Email is «Если Telegram не открывается»**, not «Если у
  вас нет Telegram»: the link fails for people who do have it.

## The wall's heading (2027-01-02, `feature/more-mistakes-heading`)

"More mistakes" / «Ещё ошибки», without "notes from the lessons" (Igor). The
text is in `STRIP_PAGES` in `tools/notes/build.py`.

## The line above the three examples (2027-01-02, `feature/three-examples-line`)

On the English page it is now only "Here are three examples." / «Вот три
примера.»; Igor cut the second sentence, about the speaker not hearing them.

## Where he learned his English (2027-01-02, `feature/grew-up-in-belarus`)

One sentence in §03 of the English page, from Igor's own post of 24 July 2026:
"C2 · IELTS 9" reads like a certificate and didn't say he had been through it.
Not in the hero: a line more there pushes the message button to the bottom edge
of a 1280x800 window.

## Proof where people still look (2026-12-30, `feature/proof-near-top`)

Small pieces from the marketing review, at Igor's word; the second round
2027-01-01, before it was merged.

- **One review straight after the English page's opening** (`#said`). The row of
  reviews starts more than seven phone screens down. Shokhrukh's, because the
  headline says "You know English far better than you speak it" and he says the
  same, then the opposite. In the row's own style; in Russian it has the
  translation switch, so `initOriginals()` no longer needs the row.
- **It is moved there, not copied.** The first version cut it at the "…" and
  kept the full one in the row; Igor asked whether the page repeats itself, and
  it did. The row has five reviews in English and eight in Russian.
- **The Google rating, as a link:** one line under the message button, and under
  the reviews on home. It first stood beside the review, a screen later than the
  decision it helps. Button and figure are one flex item (`.page-hero__offer`),
  so the figure stays with the button in Russian, where the level-test link
  wraps. The `cid` address opens the listing itself; Google's share link opens a
  search full of other Igors. Not on chess or climbing: nobody has checked that
  any of those reviews are about them. **It ages:** change both places together
  (`tests/test_said.py` compares them).
- **The contact text says what the trial gives:** "In it, I'll tell you which of
  your mistakes keep coming back." Most of the English notes already promised
  it; the page they lead to didn't.
- **The phone bar says "Free trial lesson"** where it said "Message me": an
  iPhone's first screen stops above the button, so nothing on it said "free".
  «Бесплатный урок» in Russian, because «Пробное бесплатно» pushed "Узнать
  уровень" onto two lines up to 360px; under 360px the Russian gives up the
  arrow. The notes keep their own bar (`one_link_bar` in `tools/notes/lib.py`
  puts "Message me" back, or they would say the offer twice).
- **Home's first try put both links beside the arrows on a phone,** and each
  fell into four lines. There the controls now keep the row under the reviews
  and the links stand below, a line each. Up to 1000px the drag hint gives way.
- **The level test's result offers the voice message** the English page already
  promises, under the trial lesson, with the level in the message. Not at A1: a
  minute of speaking is too much to ask there.
- **Chess says "Kids & adults"** («Детям и взрослым») in the line over the
  headline. From 375px it fits the two lines that were there,
  so nothing moved down (Russian at 320px takes a third).

## One mark, not two (2027-01-02, `feature/one-mark`)

Igor noticed that home's big mark wasn't the masthead's: the green ended in a
different place. Same paths, two differences. The big one painted the stem
last, so its round top sat on the V inside a pale ring, and the `--bg` keyline
from 2026-09-06 (C5's "extra fix") ate into every stroke. Now the stem is painted
first and the V over it, at full width, as in the brand file, the masthead,
the footer, the favicon and the share cards. No path was touched, and the
draw-in keeps its order (the arms, then the stem).

Igor wanted the pale ring kept here, where the strokes are three ways to go.
So it is a shape of its own, `.glyph__gap`: the V's outline in `--bg`, between
the stem and the V. It cuts the stem only, by the same 1.25 units as before,
and no stroke gets thinner. The logo everywhere else has no gap.

With the V on top, a hair of the page showed down its middle on some screens,
where the two halves are clipped to meet at 50. The masthead had it too, very
faintly, on most screens measured. In `style.css` the left half now runs 3
units under the right one, on both marks (half a unit is less than a pixel in
the masthead).

## You start catching it yourself (2027-01-02, `feature/catch-it-yourself`)

From the second marketing review, at Igor's word.

- **The first method card said the opposite of how he teaches.** "A mistake is
  easiest to fix the second you make it" reads as correcting on the spot; his own
  carousel says a good coach doesn't, because people nod and say it wrong again a
  week later. Now: "I catch the mistake. You fix it." The same line stands on
  home and opens the card on all three discipline pages. In Russian the card's
  name lost "Мгновенная" for the same reason.
- **Four steps under the cards** (`.steps`), his slide «Четыре ступени» in each
  page's words. They answer "how will I know it works" without a number nobody
  has. The line over a step is amber while the mistake still gets out (1, 2) and
  green once it doesn't (3, 4).
- **It adds height:** about half a phone screen on a page that is already long.
- Not on home: there the method is five names with a line each.

## Home says it plainly (2027-01-02, `feature/clearer-headline`)

People told Igor that "Каждое плато — это привычка" sounded odd. Outside sport
"плато" is a landform, and a standstill isn't a habit in either language. He
picked the new line after four rounds of mock-ups.

- **Headline:** "Mistakes don’t / fix themselves." / "Ошибки сами / не
  исправятся." The level test's title said the old one too, and now reads
  "Mistakes don’t fix themselves. Find yours."
- **The text under it is one thought and one fact.** It used to list the three
  disciplines again, in the same words as the doors a screen below. It has to
  make sense alone: on a phone the portrait stands between it and the headline.
  "At first I catch them, then you do" is the four steps in one line.
- **The three links show as links.** Their underline appeared only on hover, so
  on a phone never. It was a green line at rest first; Igor didn't like it, and
  he was right: a green line on this site marks the right answer, while most
  text links have a grey hairline. Now each name is in full ink with **its own
  stroke of the mark** beside it, the one it has in the navigation below, and
  pointing at one dims the other two, as the mark does. He chose it on his
  phone, "for now", over small arrows (`feature/try-links-arrows`), the clearest
  sign of a link and the one to try next if people don't tap. Tried and dropped:
  a grey line, arrows in a row (they read as steps in order), icons, boxes,
  tiles, slashes, coloured first letters, the names in amber and green. The
  amber stands beside a word, never under or through it: that is a mistake. The
  commas are still there for a screen reader (`.vh`).
- **On a phone they stand on one row**, with a 44px finger area; on two rows
  they were 26px apart. In Russian that takes the line from 26px to 18px at
  390px wide, and the portrait moves up about 20px (30px in English).
- **The headline's size follows its own longest line** (the divisors in
  `.hero--home .hero__title`). A new headline needs them measured again.
- **After a look at the finished page** (same day, Igor said yes to all five):
  the links' underline is thinner (gone since, see above); the Russian links stand
  clear of the "р" above them; from 1210px the portrait takes the height of the
  title and the pitch, so its foot is level with the last line (it ended
  anywhere from 14px above to 27px below); above a phone's width the second
  sentence moves down whole; the Russian share card has its three names on one
  row.
- **The fact line counts all three** (Igor, same day): "Ten years of teaching,
  200+ clients across all three." / "Десять лет преподаю, больше двухсот
  учеников по всем трём направлениям." It said "coaching English, 100+". The
  words "across all three" are there because the English door a screen below
  still says 100+, its own number. Home's share card says 200+ too.
- **The line over the title says he teaches:** "Coach in Yerevan & online" /
  "Уроки в Ереване и онлайн". It used to give only the place.
- **Share card:** `og-share-2`, with "Игорь Шацев" on the Russian one. The old
  files stay, for links that already point at them. The Russian cards of the
  English page, the notes index and 28 notes (those exported before
  2026-12-22) still show the name in Latin; chess and climbing don't.
- «Упёрлись в плато» became «застряли» on chess and climbing (§03). «Плато»
  still stands in Russian in the climbing headline and its §01 (climbers say
  it), twice on the English page and in the level test's result.

## Faster tests (2027-01-02, `feature/faster-tests`)

Igor asked whether all the tests are needed. Nearly all: the cost was time, and
40% of it was one file. `tests/` only, nothing on the site changed.

- **The level test ignores a tap for 400ms** after each answer, and its tests
  waited that out before every tap, 76 times in a sitting: about 35 seconds.
  `tap()` now moves the page's `Date.now()` on by the same amount, so the page
  still applies its own rule: about 3 seconds. The double-click test waits for
  real, and now also checks that the rule ends.
- **The language fade** is read on the same tick as the click. Read a moment
  later, on a busy machine, it was at 0.9028 where the test wanted under 0.9.
- **Five tests deleted** that only checked something removed long ago was
  still gone: the arrow on the contact links, the portrait in home's contact,
  the mark's scaling stem, home's specimens, the D0.6 placeholders.
- **`tests/README.md`** still said the site ignores the OS theme.

## Lighter headlines (2027-01-02, `feature/lighter-headlines`)

Lora was tried on the site's own pages at 400, 450, 500 and 600, beside
Alegreya, Source Serif 4, Piazzolla and EB Garamond. Igor chose Lora 400.

- **The largest type only:** the page titles (notes too), the contact headline
  on the four pages and the footer's line. Section titles, card titles, quotes
  and buttons keep 500: small letters need the weight.
- **The weight is set on the font's axis** (`font-variation-settings`), because
  the faces are declared 500 and 600. A 400 face would also have thinned every
  small serif line that names no weight.
- **Lora's italic files hold one weight.** The upright ones hold them all, so
  400 costs nothing there; the last line in italics needed its own two files
  (`lora-italic-400-*`, 23 KB Latin, 13 KB Cyrillic), as the family
  `Lora Light`. Without them the italic stood heavier than the words above it.
- **The grey last line stays grey.** Full ink was tried, and so was the page's
  own stroke of the mark beside it: on home that stroke marks a link, and amber
  by "you speak it" reads as a mistake. Igor likes the grey for its mood.
- **In Russian that line is now the English size** on the three discipline
  pages (78% of the title, 66% or less on a phone). It was half, a size made
  for home's three names, and "чем на нём говорите" turns the whole sentence.
- **Lines stand a little further apart:** 1.05 in the titles, where "p" stood
  about 1px over "b" on the climbing page, and 1.07 in the contact headline,
  where "g" nearly met "i". The message button moves down by 10 to 23px at
  1280x800 and stays on the first screen. At 1024x768 the Russian English page
  had only 7px to spare, so on desktop screens under 800px high the gaps
  around a discipline page's title are 4vh, not 5vh.
- **Under 390px a page's title shrinks with the column** (`.hero--page`), so
  every smaller phone breaks it where a 390px one does. It used to stop at 40px:
  at 360px "Вы" stood alone over "проигрываете", and on the narrowest phones
  "Прилагательное" lost its last letters. A written line wider than 8.7em needs
  a new divisor.
- **Measure line breaks on the built pages** (`build.sh`, then `dist/`), not on
  the source: only the build glues a dash and a one-letter word to their
  neighbour, so the source shows breaks no reader sees.
- Source Serif 4 was the other finalist (`feature/try-type-source-serif`).

## The reviews come sooner (2027-01-02, `feature/reviews-higher`)

Igor asked whether the reviews should stand closer to the top. Measured on the
live site, in screens on a phone: home 4.4, climbing 7.5, English 2.2 (one
review under the opening since 2027-01-01), chess has none.

- **Climbing:** Vlad's review stands straight after the opening, whole, at 1.7.
  Of the seven it has the clearest result (6a+ to 7a in eight months), says why
  it worked and is the shortest of those with a grade. Moved, not copied: the
  row keeps the other six and now opens with Nastya's. The block is the English
  page's `#said`; nothing new in the CSS or `main.js`. It was first built on
  `feature/results-first`, with home text that has been replaced since.
- **Home:** the reviews follow the three doors, at 3.4. The photo strip and the
  notes strip, which stood between, moved after them into a section of their own
  (`#work`, unnumbered): both lead away from the page. Not above the doors:
  choosing is home's job, and the reviews there are all from English students.
- **English** stays as it is. **Chess** waits for a real review.

## Home's climbing door has a result (2027-01-02, `feature/climbing-door-results`)

English and chess each gave Igor's own level and his students'; climbing gave
only his 7c. It now adds the climbing page's figure, word for word: "50+ climbers
back from injury or up a grade". It is the longest of the three lines: two rows
on a phone in English, three in Russian. The idea is from `feature/results-first`
(closed unmerged: the rest of it is live or out of date). On a laptop the Russian
door stood 15px right of the mark's stem, as "Скалолазание" is wider than the
door's 32ch; it is centred now.

## Home: a step between the title and the small print (2027-01-02, `feature/home-key-line`)

Igor asked whether the big white title and the small grey words under it are too
far apart. The contrast itself is fine: the title is 16:1 on charcoal and 13.5:1
on cream, the grey 8:1 and 5.5:1. But on home the size and the colour dropped at
the same moment, 90px to 17px and ink to grey, with nothing between. The
discipline pages have a phrase in full ink inside the grey; home had none.

- **The two sentences are in `--fg`, the facts stay in `--fg2`.** From 1210px the
  sentences are 18.8 to 20px and end about level with the three links.
- **Phones and tablets keep 17px**: at 20px the facts slid under the phone bar.
- Tried and left: only "At first I catch them, then you do." in ink, with and
  without weight (a line in two colours, and its "them" has lost its noun); the
  same on a row of its own; both sentences in Lora (a second, smaller title); a
  softer title (it looked faded, and the grey no clearer).

## A stronger grey, and the next step in ink (2027-01-02, `feature/stronger-grey`)

Igor asked whether a grey menu and grey small print are right beside letters this
big and black. The order is right: blurred, the title, the portrait and the three
subjects come first. The grey itself was weak: 5.45:1 on cream, under labels of 11
to 13px. Of ten well-made sites measured the same day, eight have a clearly
darker menu (Anthropic 9.9:1, Apple 12.1:1, Stripe 17.4:1).
Most use a grey like the old one for side notes, but here it also carries the
discipline pages' main paragraph.

- **`--fg2` is `#494E4F` on cream (7.1:1) and `#B8BBB9` on charcoal (9.5:1)**, from
  `#5A5F60` and `#A8ABA9` (5.45 and 8:1). Same hue, every page.
- **`.scrollcue` ("Where to start", and the same link on chess and climbing) is in
  `--fg`**: it is a step to take, and the English page's links of that size
  already were. Its hover keeps the arrow's nudge.
- **The title's italic line keeps the old grey, as `--fg2-large`** (Igor's pick of
  three). The first build darkened it with the rest, and "you speak it." sat too
  close to the black lines above it. The same ink looks darker on a big letter's
  thick strokes than on a small one's, so one grey can't serve both. Home's three
  subjects fade to it too, when one of them is pointed at. Nothing else uses it.
- **Not a black menu:** the title still leads with one, but ink in the masthead
  already marks the page you are on.
- The share cards' pictures keep the old grey: at 30px it reads, and a new
  picture needs a new file name.

## The name closes the page (2027-01-02, `feature/name-at-the-end`)

Igor asked for a better place for the rune stone and the note on the name. They
stood under the three doors since 2026-12-06, where the stone repeated the big
mark above it and kept the reviews about 300px further down.

- **Now they are home's last words:** after the contact links, right above
  "Your move". The note ends on the V and the Y, and the footer's line is drawn
  with both. Nothing a reader needs waits behind it.
- **Tried first: between the notes strip and §02.** It reads as a loose end
  under the notes, much as it did before 2026-12-06, and its last sentence is
  about the mark, not the method.
- **The price:** fewer people scroll that far, and three drawings (the table,
  the stone, the chess clock) now follow one another.
- `.origin__coda` and `.origin__note` are now `.namestory` and
  `.namestory__text`, since the block has left `#origin`. The plate's paths and
  the words are unchanged.

## Three small fixes (2027-01-02, `feature/small-fixes-january`)

- **The author line on chess and climbing notes links to their page**, as the
  English notes' has since 2026-12-19: "chess coach in Yerevan", "climbing coach
  in Yerevan" (`byline()` in `tools/notes/build.py`). Nothing else in a note's
  text led there.
- **The footer has no year.** It said "© 2026" on every page into 2027. A year
  isn't needed, and one written by hand goes stale each January: "© Igor
  Shatsev · Vitnyr".
- **Instagram's line on climbing** says "Climbing, and coming back from injury"
  («Скалолазание и возвращение после травм»). "Tendon and nerve rehab" read
  like medical treatment.

Looked at and left alone: climbing reviews on home (a climber meets Vlad's one
tap later, and the row is English's), and hiding "I teach school students too"
behind the switch (it is how a parent learns the switch is for them).

## The contact section speaks to a parent (2027-01-02, `feature/for-my-child`)

After "For my child" in §03 the contact section went on talking to an adult
student. English swapped only the smaller first step (2026-12-26); "Trial
lesson" still said "your mistakes" and "What to write" asked about work and
calls. Chess swapped nothing: "one game you lost", "where your games go wrong".

- Each part that differs now has a twin, `data-for="me"` / `data-for="child"`,
  in the smaller first step and in `.terms`; the switch in `main.js` looks in
  the whole `.contact__text`. Without JS the reader's own version shows.
- **Chess asks a parent for any game the child lost**, not one "from a winning
  position": a parent who doesn't play can't tell which that is.
- The chess trial keeps its words. What happens in a chess or climbing trial is
  still Igor's to say, so neither page describes it.
- The sentence about children stays in the English page's own version, for the
  parent who never touches the switch.
- Drafts for Igor, both languages. Tests: `tests/test_chain.py`.

## Email carries the message (2026-12-26, `feature/email-carries-message`)

"or by email" opened an empty letter whatever was ticked. `updateCta()` now
writes the composed message into it as `&body=`; unticked, it is the subject
alone again. The level test's result has the same "Opens Telegram · or by email"
line as the four pages, and its footer sends the result (`footMove()` in
`test.js`, which copies the button's link). `theme.js` puts the footer's plain
link back on load and on a switch, so `footMove()` also runs on
`vitnyr:langchange`.

Since 2027-01-02 the subject names the discipline, as the Telegram message does:
"Free trial chess lesson", "Free trial climbing session". A letter with nothing
ticked said only "Free trial lesson". Home names none; the notes follow their
shelf.

## The page rests (2027-01-02, `feature/smoother-pages`)

Igor asked for the site's speed to be checked with different measures. Loading
had been tuned four times; this pass looked at what happens afterwards, on the
deploy build with the CPU slowed 4x.

- **The one real waste: the page never rested.** Lenis and the reviews row each
  had a listener on GSAP's ticker for the whole visit, so every open page woke
  on every frame (60 a second, 120 on a fast screen), and GSAP, which stops its
  ticker when nobody listens, never could. On a phone Lenis had nothing to do at
  all: touch scrolls natively. Now Lenis is ticked only while it eases a scroll,
  and the row only near the screen. Nothing moves differently.
- **A stopped clock has to be reset.** Lenis counts from its last tick, so after
  a rest the first step would be seconds long and the scroll would jump to its
  end: `lenis.time = 0` at every start.
- **Already good, left alone:** first text in 0.7-0.9s (phone, 1.6 Mbit/s,
  150 ms) and 0.2s on a second visit, layout shift 0, hardly a dropped frame in
  a phone's scroll, 24-72 ms from a tap to its answer, and nothing left behind by
  opening and closing the photo view fifteen times.
- **Not done:** home's portrait at a lower quality (16 KB, but it is his face),
  and one italic file in place of two (the headline's last line needs the 400).
- **`tests/test_speed.py`** keeps it: each page rests, the wheel still eases
  after a rest, the row drifts and stops, and a page's weight and layout shift
  stay under a limit.
- **Two traps in measuring.** Playwright's `channel="chromium"` runs headless at
  30 frames a second, on a blank page too; the default headless shell runs at
  60. And its Python `wait_for_function` took a promise for a yes, so the first
  version of the test passed on the old script.
- No Safari and no real phone was measured.

## Counting taps (2027-01-02, `feature/count-message-taps`)

A message says which page it came from, but a tap that never became a message
left no trace, and in Russia `t.me` fails most of the time ("From reading to
writing"). Now each tap on a Telegram or email link, and each finished level
test, adds one to a total for that day, page and language.

- **Three parts.** A link says what it offers in `data-tap` (voice, child, game,
  clip, result, score); without it, it is the free trial, or "Telegram, no
  message" where nothing is written for the reader. `count()` in `main.js` sends
  that word with `sendBeacon`. `functions/tap.js` adds one to the total.
  `tests/test_taps.py` fails if a link with a new kind of message has no
  `data-tap`, because it would be counted as a trial.
- **Nothing about the reader is sent or kept**: the request holds the page, its
  language and that one word. No cookie, address, message text, ticked problem,
  answer or level. `test.js` only announces that a test was finished
  (`vitnyr:finished`), so "your answers stay in this browser" is still true and
  no wording changed. The result kept in the browser isn't counted again on a
  reload.
- **The link never waits for it.** With the counter missing, blocked, broken or
  silent, the link opens the same, and so it does without scripts.
- **Cloudflare's D1, a small database.** Analytics Engine forgets after three
  months and is read through an API. KV can't add one safely: two taps at once
  can count as one. D1 adds in one step, keeps the totals, and shows them as a
  table in the dashboard. Free up to 100,000 rows written a day.
- **The database is set up in the Cloudflare dashboard**, not in the repo:
  `vitnyr-taps`, attached to the project as `TAPS` for Production and Preview
  (2027-01-02). `/tap` answers 204 when it has counted. Without the database it
  answers 202, keeps nothing, and the site works as before. The function makes
  its own table. Not done through a `wrangler.toml`: that file would take over
  the project's other settings too.
- **Checked on a preview with the database** (2027-01-02): six taps on `/english/`,
  `/chess/` (both in Russian) and `/climbing/` (in English) gave the right totals
  in the table. A whole level test sent one count at its end, answered 204.
- **Previews count apart**, in `taps_preview`, so trying one out doesn't touch
  the real totals. The day is Yerevan's.
- **What the numbers are:** taps, not people. Two taps by one reader are two,
  and Igor's own count too. Anyone who finds the address can add to a total, but
  only for a page and a link the site has. The 404 page's link isn't counted (it
  doesn't load `main.js`), nor is "Try the app" in the line for whoever comes
  back from Telegram.

## Email by the button, in Russian (2027-01-02, `feature/email-by-the-button`)

On a Russian discipline page the hero's button and the phone bar both open
Telegram, and about four in five tests of `t.me` from Russia fail ("From reading
to writing"). The first email link was in the contact section, 8 to 13 phone
screens down. Now "или по почте" stands under the button too. Igor asked for the
three Russian pages only: nothing on the English pages moved (27 layouts
measured before and after, 320 to 1920px).

- **It is the contact section's link again**: the same words, type and subject,
  and `updateCta()` writes the ticked lines into both. `.page-hero__mail` is a
  `data-l="ru"` element without an English twin, so the English build drops it.
- **On chess and climbing the button now has the English page's block around
  it** (`.page-hero__offer`), so the link stays with the button where "С чем я
  работаю" wraps. The shared baseline is for Russian there: in English it would
  have moved that link by 2 to 3px.
- **On the English page it shares a row with the Google figure from 480px**, and
  stands above it on a phone. On a row of its own it pushed the figure off a
  laptop's first screen.
- The phone bar still opens Telegram only. Whoever comes back from a link that
  failed gets the line with the app and the email (`initSent()`).
