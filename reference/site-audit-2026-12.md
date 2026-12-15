# Site audit, December 2026 (Brief A: the live site, within the rules)

**Date:** 2026-12-14. **Branch:** `feature/site-audit` off `main` at `b53ca88`.
**What was looked at:** the four pages, the `#collage` photo view, `/notes/`,
six notes (agree, au, dev-deaf, will-be, overgrip, the climbing shelf) and
the 404 page, at eight widths (320 to 1920), both themes, both languages.
**Nothing on the site was changed.** The scripts that produced the evidence
are beside this file in `reference/site-audit-2026-12/` (`sweep.py`,
`sections.py`, `checks.py`, `perf.py`). Re-run them against a server on
`:8010` (perf: the gzipped `dist/` build). The screenshots go to
`reference/site-audit-2026-12/shots/`, which is git-ignored.

---

## 1. Summary

The site is in good technical shape: no console errors, no failed requests,
no sideways scroll, no layout shift, a first paint under a second on a
throttled phone, visible keyboard focus everywhere, and a full read with
JavaScript off. Its weak spot is the path to a message. On the home page at
desktop widths the first in-page "message me" sits 6,389px down (82% of the
page), the photo view has no way to message at all, and the "Which of these
is you?" rows quietly build a personal Telegram message that nothing invites
anyone to use. One real bug: between 604 and 939px wide (iPad portrait, or a
laptop at 150 to 200% zoom) the masthead loses its Notes link, even on the
Notes page itself. **The biggest lever for enquiries is to put the offer the
discipline pages already make ("Message me for a free trial lesson") where
the home page and the photo view currently have none.**

---

## 2. Ideas for more enquiries (hypotheses, not facts)

No analytics, Search Console or click data was available, so each of these
is a hypothesis with a way to check it. The Cloudflare beacon already on the
live site (see the live-site baseline) could show page views per page; it
can't see Telegram clicks.

| # | Change | Why it should help | How Igor can tell |
|---|---|---|---|
| H1 | Home hero gets the discipline pages' own line, "Message me for a free trial lesson →" (F-04) | At 1280 the only offer before 6,389px is the handwritten "message me" in the masthead. Anyone ready to write on arrival (most visitors who came from a Telegram or LinkedIn link already know him) has to scroll past every section. | Count messages that start with the home prefill ("Hi! I'd like to book a free trial lesson.") for a month before and after. The home prefill is distinct from the discipline ones, so the source is visible in Telegram itself. |
| H2 | Say that the who-rows are tappable (F-05) | The rows build a message in the reader's own words ("…I still sound the same"). That's the strongest prefill on the site, but at rest nothing shows the rows do anything. | Messages whose text ends in a row's clause (" — I rehearse every sentence…"). Today there should be close to none; afterwards, some. |
| H3 | Give the photo view a way out to Telegram (F-06) | Photos of real lessons are the most trust-building thing on the site, and the view ends in three doors with no offer. | Same prefill count, using a variant of the base message for the photo view, e.g. "Hi! I saw your photos. I'd like to book a free trial lesson." (draft). |
| H4 | An interview row on the English page (F-07) | Two of the six home reviews name interview prep as the outcome; Igor's own copy never says it. "English for a job interview" is a concrete, urgent reason to write. | Messages using the new row's clause. |
| H5 | Fix the home link preview (F-02) | Every vitnyrcoach.com link shared in Telegram or LinkedIn shows "Skill acquisition, coached.", the September positioning, not the site's headline. | Not directly measurable; it's a first impression for every shared link. |

---

## 3. Findings

Severity: **broken** · **costs enquiries** · **polish** · **nit**. Effort:
S < 1h, M = a session, L = several. Russian copy below is a **draft for
Igor**, as house rule.

### Broken

```
ID          F-01
Title       Notes link disappears from the masthead between 604 and 939px
Where       every page · 604–939px · both themes, both languages · .masthead .tools
Evidence    shots/ev-F01-notes-masthead-820.png (the Notes page itself at 820,
            iPad Air portrait: no Notes, no Photos, no message me);
            width scan: Notes hidden 604–939, Photos hidden below 900
Observed    Below 604 the phone masthead has a second row with NOTES. From 604 to
            939 the one-row masthead shows only theme, language and the three
            icons. NOTES comes back at 940. The current-page marker on /notes/
            is gone in that range too.
Expected    Every width reaches the notes from the masthead (it's the only
            masthead link to them on a tablet; the footer has one, 8,000px down).
Impact      access + enquiries: 768, 810, 820 and 834 are the iPad portrait
            widths; a 1280 laptop at 200% zoom is 640 CSS px. The notes are the
            site's search traffic.
Severity    broken
Confidence  high (measured with touch and with a mouse)
Effort      S–M
Fix         Run the phone's two-row masthead (Coaching row + NOTES) up to 939px,
            or fit NOTES in the one-row layout by dropping the divider and the
            Photos slot there. Re-run test_nav_icons_stay_inside_the_viewport_
            on_a_phone with the new widths (coarse pointer, EN is the tight case).
Rules       fits
```

```
ID          F-03
Title       Share text and meta descriptions blur the two climbing grades
Where       index.html meta description, og:description, twitter:description
            ("7c climber"); climbing/index.html meta description EN ("7c / 7C
            climber") and RU («Тренер (7c, 7C)»)
Evidence    grep of the heads (see report section 5)
Observed    "7c climber" drops "redpoint, indoor"; "7c / 7C climber" merges the
            route grade and the Kilter boulder grade into one label.
Expected    CLAUDE.md: "7c redpoint indoor and a 7C Kilter boulder (two grades,
            never merged into one '7c')". The page copy already does this
            ("7c redpoint · 7C Kilter").
Impact      accuracy of a stated fact, in what Google and link previews show
Severity    broken (a confirmed-facts rule)
Confidence  high
Effort      S
Fix         home: "…2100 peak chess rating, 7c indoor redpoint." (og/twitter the
            same). Climbing EN: "7c redpoint and 7C Kilter climber coaching
            technique…". RU (draft): «Тренер: 7c на трассе в зале, 7C на Kilter.
            Техника, чтение трассы, голова на нижней.»
Rules       fits
```

### Costs enquiries

```
ID          F-04
Title       Home page: no in-page offer until 82% of the way down on desktop
Where       / · ≥ 768px (phones have the dock) · both themes, both languages
Evidence    shots/home-en-1280-light-top.png; measured first in-page Telegram
            link: 6,389px of 7,772 at 1280, 6,495 of 7,900 at 1440. Discipline
            pages: ~750px.
Observed    The hero offers the three doors and "THREE DISCIPLINES ↓". The only
            offer is the masthead's handwritten "message me".
Expected    The discipline pages' pattern: the offer, in words, under the lede.
Impact      enquiries: a returning or referred visitor ready to write has no
            button in the first screen.
Severity    costs enquiries
Confidence  medium (the home page is a chooser by design; most visitors should
            take a door, but the ones who are ready are the cheapest to win)
Effort      S
Fix         Reuse `.page-cta` under `.hero__foot`'s lede on home, with the
            home prefill and the discipline pages' exact words: "Message me
            for a free trial lesson" / «Написать мне — первое занятие
            бесплатно». Keep the scroll cue beside it, as on the discipline
            pages.
Rules       fits (existing component, existing copy)
```

```
ID          F-05
Title       Who-rows build a personal message, but nothing says they can be tapped
Where       /english/, /chess/, /climbing/ #who · all widths
Evidence    shots/sec-english-en-1280-light-06-who.png (rows at rest);
            main.js initWhoRows: status line "silent at rest"
Observed    Each row is an invisible full-row button. Picking one adds the row's
            clause to every Telegram link on the page and shows "Added to your
            message". At rest there is no hint, no hover change on the text, and
            on a phone no cue at all.
Expected    A question ("Which of these is you?") with a visible way to answer.
Impact      enquiries: the best prefill on the site is effectively hidden.
Severity    costs enquiries
Confidence  medium
Effort      S
Fix         One mono line under the lede, in the label style: "Tap the one that's
            you: it goes into your message." RU (draft): «Нажмите на свой
            случай — он попадёт в ваше сообщение.» As `data-en`/`data-ru` on a
            span, shown only under `html.js`. On a fine pointer, underline the
            row's h3 on hover (the site's hairline vocabulary, no fill).
Rules       fits
```

```
ID          F-06
Title       The photo view has no way to message
Where       /#collage · all widths
Evidence    0 Telegram links inside the open view (measured); the phone dock is
            hidden while the view is open; the view ends in three doors
            (index.html .view__end)
Observed    A visitor who browses 15 real photos of lessons has to take a door,
            then find the page's offer.
Expected    The view's ending offers the next step as well as the doors.
Impact      enquiries
Severity    costs enquiries
Confidence  medium
Effort      S
Fix         Under the doors, one line in the contact-heading style: "Or message
            me for a free trial lesson", opening the home prefill. Or keep the
            phone dock visible over the view. Either uses existing parts.
Rules       fits
```

```
ID          F-07
Title       Interview prep is a proven outcome but not an offer; IELTS is a
            credential with no word on preparation
Where       /english/ #who, hero; home reviews
Evidence    Reviews: Shokhrukh Yokubov ("a bunch of mock interviews"), Hanna
            Sycheva ("Need to prepare for a job interview? No problem."). English
            page: "IELTS 9" appears only as "my own English".
Observed    None of the four who-rows covers an interview or an exam.
Expected    The reasons people actually wrote (per the reviews) appear in the
            "Which of these is you?" list.
Impact      enquiries: urgent, specific intent ("interview in English next
            month") has nothing to recognise itself in.
Severity    costs enquiries
Confidence  low–medium (waits on Igor: does he want interview and IELTS
            students?)
Effort      S once Igor answers
Fix         Draft row: "You have an interview in English coming up" / "You know
            the answers in Russian. In English they come out flat, so we rehearse
            the interview until it doesn't." Prefill: "I have a job interview in
            English coming up." RU (draft): «Скоро собеседование на английском» /
            «Ответы вы знаете по-русски, а по-английски они выходят плоскими.
            Мы репетируем собеседование, пока это не пройдёт.» /
            «Скоро собеседование на английском.» IELTS: only if Igor coaches it.
Rules       fits (real material: the reviews say it)
```

```
ID          F-08
Title       Two Russian prefills are in the masculine
Where       /chess/ who-row 1 ("Я сыграл сотни партий…") and the "send a lost
            game" link («…которую я проиграл из выигранной позиции:»)
Observed    A woman, or a parent writing for a child, sends a sentence in the
            wrong gender or has to edit it before sending.
Expected    Prefills that anyone can send as they are (the other eleven are).
Impact      enquiries (friction at the moment of sending) + polish
Severity    costs enquiries
Confidence  high that it's masculine; low on how much it costs
Effort      S
Fix         Drafts: «Сотни сыгранных партий, а рейтинг стоит.»;
            «Здравствуйте! Вот партия, проигранная из выигранной позиции:»
Rules       fits
```

### Polish

```
ID          F-02
Title       Home share card still says "Skill acquisition, coached."
Where       assets/share/og-share.png and og-share-ru.png (source:
            assets/share/share-card.html lines 124–125); last exported 2026-09-23
Evidence    the PNG (headline "Skill acquisition, coached. / English, chess,
            climbing."); RU «Коучинг по навыкам.»
Observed    The link preview for vitnyrcoach.com shows the September positioning.
Expected    The site's own headline: "Every plateau / is a habit." / «Каждое
            плато — / это привычка.» (the discipline cards already use their
            page headlines).
Impact      polish, on every shared link (Telegram, LinkedIn, WhatsApp)
Severity    polish
Confidence  high
Effort      S
Fix         Change the two lines in share-card.html, re-export both PNGs with
            tools/notes/export_cards.py's method at 1200x630.
Rules       fits
```

```
ID          F-09
Title       Home §01 lede talks about the logo at the moment of choice
Where       / #origin lede · EN and RU
Observed    "English, chess and climbing: one stroke of the mark for each." /
            «Английский, шахматы и скалолазание — по штриху знака на каждое.»
            It's the third "English, chess, climbing" in two screens (hero
            subtitle, hero lede, here), and «по штриху знака» reads oddly in
            Russian.
Expected    The sentence before three doors says what's behind them.
Impact      clarity
Severity    polish
Confidence  medium
Effort      S
Fix         Keep only the second sentence: "Open yours to see the mistakes I fix
            and who I coach." (the mark's story stays in the name block below).
Rules       fits (copy, Igor's call)
```

```
ID          F-10
Title       Widows and one-word last lines in ledes and headings
Where       measured across the matrix; the worst:
            contact h2 "…lesson." (english, chess · 320/375 EN), "…session."
            (climbing + its notes · phones), home hero lede "…clients." (375),
            "…Yerevan." / «…Ереване.» ending ledes on home, chess, collage,
            notes (many widths), overgrip section headings at ≥1024
Evidence    shots/checks.json → widows
Observed    A single short word alone on the last line.
Expected    No single-word last lines in display text.
Impact      polish
Severity    polish
Confidence  high
Effort      S
Fix         `text-wrap: pretty` on `.sec__lede p`, `.stand`, `.contact__text p`;
            check why `.contact__big` (an h2, so `balance`) still strands
            "lesson." at 375; a `&nbsp;` before the last word of the contact
            headings is the fallback.
Rules       fits
```

```
ID          F-11
Title       RU home headline at 320–375 strands «это» on its own line
Where       / hero h1 · RU · 320, 375
Evidence    shots/home-ru-375-dark-top.png: «Каждое / плато — / это /
            привычка.»; at 414 it sets as «Каждое / плато — / это привычка.»
Expected    Three lines, as at 414.
Impact      polish (the first thing a Russian phone reader sees)
Severity    polish
Confidence  high
Effort      S
Fix         A `&nbsp;` in «это привычка.» if it fits at 375 at the current size,
            else a slightly smaller RU clamp below 400px (the RU title already has
            its own letter-spacing rule).
Rules       fits
```

```
ID          F-12
Title       Tablet portrait: the hero portrait sits alone under the scroll cue
Where       / hero · 768–899
Evidence    shots/home-en-768-light-top.png
Observed    A 220px portrait, left-aligned, below "THREE DISCIPLINES ↓", the last
            thing in the first screen with empty space to its right.
Expected    The face beside the words, as at desktop, or beside the lede.
Impact      polish
Severity    polish
Confidence  medium
Effort      M
Fix         From 700px use the desktop two-column hero (grid placement, no
            transform), or put the portrait in the right column beside the lede.
Rules       fits
```

```
ID          F-13
Title       Discipline heroes leave the top-right quarter empty at desktop
Where       /english/ (also chess, climbing) hero · ≥ 1024
Evidence    shots/sec-english-en-1280-light-02-hero.png: the photo starts ~480px
            below the top of the hero, beside the lede, nothing beside the h1
Expected    The photo's top aligned with the eyebrow or the h1.
Impact      polish
Severity    polish
Confidence  medium (could be a deliberate step; worth a look side by side)
Effort      S–M
Fix         Let the figure span the hero's rows from the eyebrow down (grid-row),
            keeping the caption under it.
Rules       fits
```

```
ID          F-14
Title       English notes strip repeats the note the specimen right above links to
Where       /english/ #specimen → "More mistakes: notes from the lessons"
Evidence    shots/sec-english-en-1280-light-03-specimen.png: specimen 1 is
            "I am agree → READ THE FULL NOTE"; the strip's first card is
            "I am agree → I agree"
Expected    The strip shows notes the page hasn't already linked.
Impact      polish
Severity    polish
Confidence  high
Effort      S
Fix         tools/notes/build.py: skip notes linked from the page's specimens
            when choosing the English page's three cards (home can keep the
            newest three).
Rules       fits (generated, change the generator)
```

```
ID          F-15
Title       404 page: no masthead, Georgia instead of Lora, one way out
Where       /404.html · all widths
Evidence    shots/SHEET-404-top.png
Observed    "This page doesn't exist. / Такой страницы нет." and a link home.
Expected    The site's type, and the three doors plus the Telegram link, so a
            broken link from LinkedIn still leads somewhere useful.
Impact      polish + a little enquiries
Severity    polish
Confidence  high
Effort      S
Fix         Load style.css and the fonts; three links (English, Chess,
            Climbing) and "Message me" with the home prefill; keep it noindex.
Rules       fits
```

```
ID          F-16
Title       Small tap targets
Where       phones (coarse pointer):
            under 24px tall (WCAG 2.2 AA, 2.5.8): breadcrumb links
            (.eyebrow__home, 20px), "All notes" pager (20px);
            under 44px (the site's own phone standard): notes chapter chips
            (34px), "Check my answers" (35px), scroll cues (24px), RU hero doors
            (33px), footer base links (43px)
Evidence    shots/checks.json → smallTargets
Impact      access
Severity    polish
Confidence  high (measured); the 20px ones may pass AA on spacing, check each
Effort      S
Fix         Vertical padding with a matching negative margin, or a 44px ::after
            hit area, under (pointer: coarse); no visual change.
Rules       fits
```

### Nits

```
F-17  Scroll cue "THREE DISCIPLINES ↓" is immediately followed by the label
      "01 — THREE DISCIPLINES". Same words twice. Fix: cue "WHERE TO START ↓" /
      «С ЧЕГО НАЧАТЬ ↓» (draft). S.
F-18  Collage EN chapter title at 375 breaks "one- / on-one". Fix: non-breaking
      hyphens (U+2011) in "one‑on‑one" in display headings. S.
F-19  Two counts: home says "30 notes", the English page "29 notes" (both right:
      home counts the climbing note). Fix: "29 English notes" on the English
      page. S.
F-20  The contact channels' descriptions are shared: an English note says
      Instagram is "Climbing, tendon and nerve rehab". Accurate, slightly off
      for that reader. Leave, or give Instagram a neutral line. S.
F-21  The portrait renders from the 480w file on 2x screens at 1024–1440 in
      Chrome (it picks 1.67x over 3.3x). Slightly soft on retina laptops. Fix:
      add a 720w step (tools/images). S.
F-22  /notes/ share description says "The English mistakes…", but the notes now
      have a climbing shelf. Fix: mention both, or leave until there's more than
      one climbing note. S.
```

**Test suite:** 1137 passed (6m18s) on this branch before any change.

**Checked and fine** (no finding): console errors and warnings (none on 416
loads), failed requests (none), horizontal overflow (none; the engraving
plates bleed past the edge by design and are clipped), JavaScript off (every
page fully readable, nothing left hidden), keyboard order and focus rings
(home and English walked end to end; every stop has a visible ring or
underline), text contrast (no failures; the only flags were the phone dock
while it's hidden), JSON-LD (all blocks parse), Russian share cards and the
edge head rewrite, prefill text on every page (natural in both languages
apart from F-08), the masthead's "message me" (24px script in the text-safe
green, passes), speed (below).

**Speed** (throttled phone: 412px, 150ms RTT, 1.6 Mbps, 4x CPU, gzipped
`dist/`, medians of 3, local so faster than live):

| Page | First paint | LCP | CLS | Bytes |
|---|---|---|---|---|
| home | 0.78s | 0.78s (hero lede) | 0.000 | 305 KB |
| english | 0.76s | 0.76s | 0.000 | 312 KB |
| chess | 0.79s | 0.79s | 0.000 | 316 KB |
| climbing | 0.79s | 0.79s | 0.000 | 322 KB |
| notes | 0.61s | 0.61s | 0.000 | 231 KB |
| overgrip note | 0.88s | 0.88s (footer line) | 0.000 | 277 KB |

No speed findings. The overgrip note's LCP element is the footer line, a
measurement quirk of the curtain footer, not a slow paint.

---

## 4. Your call (bends a locked decision; these go to the Lab, not into code)

None of the findings above needs a rule bent. Three things came close and are
worth Igor's eye:

1. **A face in the link previews.** The share cards are type only. A small
   real portrait on og-share.png would make every shared link more personal.
   It's within the rules (real photo, no new colour), but it changes the
   cards' design, so it's his call. Recommendation: try it on the home card
   only.
2. **Reviews order on the Russian page.** The Russian page shows mostly
   English-language reviews (the two Russian ones are mixed in). Putting the
   two Russian quotes first on `?lang=ru` keeps every word real; it only
   changes the order. Recommendation: yes.
3. **The decided items that the findings touch:** the photo view's ending
   (doors, decided 2026-12-06) gets one line added in F-06, and the who-rows'
   "silent at rest" status line gets a hint in F-05. Both add to a decision
   rather than reverse it.

### Lab hand-off (step 0)

The Lab report (`~/Downloads/Vitnyr/vitnyr-lab/REPORT.md`, Brief B) landed
while this report was being finished. Its verdict: "put the Red Pen on the
English page". Each of its five tame versions was checked here against
section 4's rules, SITE-PLAN's "Not doing" list and the live code. They're
ideas, not defects, so they carry no evidence screenshot. The Lab's
prototypes are the evidence (its gallery, `localhost:8020`).

```
ID          L-01
Title       "Check your own sentence" on /english/
Where       /english/, under "Test yourself" (#ear)
Observed    The page has a fixed eight-sentence test. A visitor can't try the
            method on their own sentence.
Proposal    A box that marks the visitor's own sentence: amber strike, fix in
            --green-text, a margin note linking the matching note (agree,
            feel, will-be), one tap to send the marked sentence on Telegram.
Impact      enquiries (hypothesis: the visitor's own words, already marked,
            make the best first message on the site)
Severity    costs enquiries (idea)
Confidence  low–medium. The checker is rule-based, so it catches only the
            habits it knows; the copy must say so, or a clean result
            oversells. Not an AI assistant (that's on "Not doing"), but close
            enough in feel that Igor should see it first.
Effort      M (rules, the RU twins, tests)
Rules       fits: two inks, Marck Script already ships, no new motion.
            Needs Igor's yes on the "Not doing: AI chat" line.
```

```
ID          L-02
Title       Who-rows become "tick what's true" (multi-select)
Where       /english/, /chess/, /climbing/ #who
Observed    Rows are single-choice today, and hidden (F-05).
Proposal    Ticks; every ticked row's clause goes into the Telegram message.
Impact      enquiries (pairs with F-05: the hint says what to do, multi-select
            lets a reader say everything that's true)
Severity    costs enquiries (idea)
Confidence  medium
Effort      S (initWhoRows; test_picking_a_second_row_replaces_the_first
            changes on purpose)
Rules       fits. Recommend building it together with F-05.
```

```
ID          L-03
Title       Plateau finder on /climbing/
Proposal    Four questions name the habit to look at first (linking the
            overgrip note), with a prefilled message; "send me a clip" with
            two fields.
Rules       CONFLICTS: SITE-PLAN "Not doing" lists "A climbing self-quiz.
            Self-reported answers say little; a clip (E3) says more." Not to
            be built unless Igor reverses that. The clip half already exists
            as the "Send me a clip of your project" link.
Severity    your call
```

```
ID          L-04
Title       "Is it mate?" drill on /chess/
Proposal    Three positions on an engraved board; "send Igor your score".
Rules       fits the colours and motion rules, but SITE-PLAN F3 already plans
            chess positions you step through, built from Igor's own games
            (waits on Q8). The Lab's three back-rank positions are textbook
            and, as the Lab notes, easy for an 1800 player. Recommend F3 with
            Igor's positions, not these.
Severity    costs enquiries (idea), waits (Q8)
Effort      M–L (tools/engraving board)
```

```
ID          L-05
Title       "Which is right for you?" table on the home page
Where       / under the three doors
Proposal    Per discipline: who it's for, where, format, the free trial, and
            the before-a-lesson offer (voice message / lost game / clip). All
            real, all already on the discipline pages.
Impact      enquiries, low: it answers "online or in person? groups?"
            without a click; it also makes the home page longer.
Severity    polish (idea)
Confidence  low; passes the beauty check only if it replaces something
            (e.g. the doors' fact lines), not if it's added under them.
Effort      S
Rules       fits
```

---

## 5. Proposed batches

**Status, 2026-12-15:** all five are built on `feature/site-audit`, one commit
each; what changed on the way is in `BUILD-NOTES.md`. F-21 shipped as a 600px
step, not 720 (Chrome never picked the 720). F-04 and F-06 were taken out
again on Igor's word: too many "message me"s.

Each is one feature branch, needs nothing from open questions unless marked,
and is listed in recommended order.

| Batch | Contains | Size | Why first |
|---|---|---|---|
| **1. Fixes** | F-01 (Notes on tablets), F-03 (grade wording), F-02 (home share card) | S–M | A real bug, a facts-rule breach, and the first impression of every shared link. |
| **2. The path to a message** | F-04 (home hero offer), F-05 + L-02 (who-row hint, tick what's true), F-06 (photo view offer), F-08 (neutral RU prefills) | S–M | The enquiry hypotheses H1–H3; Russian lines as drafts for Igor. |
| **2b. Red Pen** (the Lab's verdict) | L-01 "Check your own sentence" | M | After batch 2, once Igor has seen the Lab prototype and said yes. |
| **3. Typesetting** | F-10 (widows), F-11 (RU hero), F-17, F-18, F-19 | S | Cheap polish across every page. |
| **4. Layout** | F-12 (tablet hero), F-13 (discipline hero top-right), F-14 (strip dedupe) | M | Needs side-by-side review with Igor. |
| **5. Edges** | F-15 (404), F-16 (tap targets), F-21 (portrait 720w) | S | Access and the rare paths. |
| **Waits** | F-07 (interview / IELTS row): needs Igor's yes on who he wants; F-09 (§01 lede) and F-20/F-22: his copy; L-04 → SITE-PLAN F3 (Q8); L-05 (only as a replacement); L-03 (blocked by "Not doing") | S–M | |

---

## 6. Data that would sharpen this

- **Telegram:** a rough count of first messages per month and which prefill
  they arrived with (the prefills differ per page, so the source is visible
  in the chat). This is the one number every hypothesis above needs.
- **Search Console** (H5 in SITE-PLAN, still open): which searches the pages
  and notes appear for. It would say whether F-07's interview and IELTS rows
  match what people search.
- **Cloudflare Web Analytics** (already on): page views per page and the
  phone/desktop split, to weigh F-04 (desktop) against the phone dock.
- **Ask three recent clients** how they found the site and what made them
  write. One sentence each is enough.

---

## 7. Coverage ledger

✓ checked closely · ◐ contact sheet plus automated checks · ✗ not checked (reason)

| Route | 320 | 375 | 414 | 768 | 1024 | 1280 | 1440 | 1920 | Themes | Langs | Reduced motion | No JS | Keyboard | Throttled |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| home | ◐ | ✓ | ◐ | ✓ | ◐ | ✓ | ◐ | ✓ | both | both | ✓ | ✓ | ✓ | ✓ |
| english | ◐ | ✓ | ◐ | ◐ | ◐ | ✓ | ◐ | ◐ | both | both | ✓ | ✓ | ✓ | ✓ |
| chess | ◐ | ✓ | ◐ | ◐ | ◐ | ✓ | ◐ | ◐ | both | both | ✓ | ✓ | ◐ | ✓ |
| climbing | ◐ | ✓ | ◐ | ◐ | ◐ | ✓ | ◐ | ◐ | both | both | ✓ | ✓ | ◐ | ✓ |
| #collage | ◐ | ✓ | ◐ | ◐ | ◐ | ◐ | ◐ | ◐ | both | both | ✓ | ✓ | ✗ | ✗ |
| notes index | ◐ | ✓ | ◐ | ✓ | ◐ | ◐ | ◐ | ◐ | both | both | ✓ | ✗ | ✗ | ✓ |
| 6 notes | ◐ | ✓ (agree) | ◐ | ◐ | ◐ | ◐ | ◐ | ◐ | both | both | ✓ | ✓ (overgrip) | ✗ | ✓ (overgrip) |
| 404 | ◐ | ◐ | ◐ | ◐ | ◐ | ◐ | ◐ | ◐ | both | both | ✓ | — | ✗ | ✗ |

In-between widths 900, 1100, 1680: the masthead was scanned at every 2px
from 320 to 1100 (F-01). Full pages at 900, 1100 and 1680 were not shot.

**Gaps, and why:**

- **VoiceOver and iOS Safari** (dynamic toolbar, safe areas, the lightbox
  grow-in): no WebKit build or device in this environment. Still open as
  SITE-PLAN I1; it needs a real iPhone.
- **200% zoom** wasn't rendered directly; it's covered by the 640px width
  (F-01 reproduces there).
- **Motion with real frames:** the hero entrance, the language-switch replay
  and the reveal were checked through the suite's motion tests and the
  reduced-motion shots, not frame by frame in this pass.
- **Taste pass:** done from familiarity with Apple's product pages and
  one-person practice sites, not fresh visits. Ideas it fed: the
  offer in the first screen (F-04), the face in the share card (section 4).
- **Collage keyboard path and the lightbox:** covered by the suite
  (`test_collage_lightbox.py`), not walked by hand here.
- **Lab hand-off:** done (section 4, L-01 to L-05). The Lab's prototypes were
  read from its report, not re-tested here.
