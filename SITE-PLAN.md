# Site plan: what's left

**Updated:** 2026-11-21. The full plan (2026-11-20, commit `6ea7a0a`) merged
the finishing-touches list with a council review; every step that was done is
recorded in `BUILD-NOTES.md` and has been cut from here, along with the
finished work orders (Jury Pass II, Design Pass III, the Trifecta orders,
the discipline-pages and notes plans). They are all in git history.

**What this is:** the open steps, each with why, where and what to do, and
the questions only Igor can answer. Follow a step literally; if it doesn't
match what you find in the code, stop and ask instead of improvising.

---

## Part 0: Rules for every step (read before you start)

### 0.1 Protect what already works

These are the things people notice and like. No step in this plan may
change them, unless the step says so in words.

| What | Rule |
|---|---|
| **Colours** | Two theme colours (cream/charcoal) and two inks: amber (`--ink-specimen`, the mistake) and green (`--ink-target`, the correct form). No third colour. Accent ink is never used for text under 24px. |
| **Shapes** | No shadows, no gradients, no rounded corners (the cursor dot is the only exception). Rules are 1px hairlines in `--rule`. |
| **Type** | Lora for headings and quotes, Inter for body, JetBrains Mono for labels and specimens, Marck Script only for the handwritten notes ("message me", "Choose your discipline"). No new fonts. |
| **Drawings** | The engraved plates (chain, chess clock, fork, crux, table and chairs, rune stone, empty chair) and the wordmark are hand-placed SVG. Never redraw, regenerate or "clean up" their paths. |
| **Motion** | One easing curve (`--e` in CSS, `'brand'` in GSAP). One reveal (`.reveal`: 24px rise and fade, 0.9s, 0.08s stagger). Layout never uses `transform`. With JavaScript off or reduced motion on, every word must still be readable. |
| **Languages** | Every visible string exists in English and Russian: short strings as `data-en` / `data-ru` attributes, long blocks as twin elements with `data-l="en"` / `data-l="ru"`. Don't invent a third way. Russian copy is written for Russian readers, not machine-translated; mark any Russian draft as a draft for Igor. |
| **Content** | Real material only: no invented clients, results, reviews or numbers. If something real is missing, the step waits. |
| **Settled decisions** | All three disciplines stay in the home headline. English leads. Contact order is Telegram, the page's own (LinkedIn on home and English, Lichess on chess, Instagram on climbing), email. One price, "from $20", only in each discipline page's facts row and contact text; none on home. The name is "Igor Shatsev" in English and "Игорь Шацев" in Russian (2026-12-21). |
| **Signature pieces** | The "Your move." footer and its turning glyphs, the Y-mark discipline chooser, the hero portrait, the Yerevan clock, the specimen plates, the magnetic pull (only on `.tool, .origin__mark` and the masthead "message me"). |

### 0.2 The four-page rule

The pages share no template. Anything in the masthead, footer or contact
section is changed **four times**: `index.html`, `english/index.html`,
`chess/index.html`, `climbing/index.html`. Tick all four in the commit
message. The `?v=` cache keys need no bumping: the build names CSS and JS by
their content (`tools/build/site.py`).

### 0.3 The routine for every step

1. **Branch.** One branch per stage, off an up-to-date `main`:
   `git checkout main && git pull && git checkout -b feature/<stage-name>`.
   One commit per step, so any step can be undone on its own.
2. **Run the tests before you change anything:**
   `/Users/igor/Downloads/Vitnyr/site-v2/tests/.venv/bin/pytest tests -q`
   (about 7–12 minutes; the venv lives in the main checkout, so use the full
   path when working in a worktree). Expect all green plus one known xfail
   (`specimen-register-please`). Note anything else that fails *before* your
   change, so you don't blame yourself for it later.
3. **Make the change.**
4. **Look at it.** Both themes (cream, charcoal), both languages (EN, RU),
   at 375px and 1280px wide, with and without reduced motion. No console
   errors, no sideways scroll. Use headless Playwright screenshots if the
   preview pane is hidden (it throttles animations and lies about timing).
   For phone widths, use `has_touch=True` and compare against
   `innerWidth`; `scrollWidth` misses the masthead clip.
5. **Run the tests again.** If a test fails, read why. Change a test only
   when the step deliberately changes what that test protects, and say so in
   the commit message. Never loosen a test just to make it pass.
6. **The beauty check.** Before you call it done, answer three questions:
   - Did I add a colour, a shape, a shadow, a font or a new kind of motion?
   - Is the page longer without being clearer?
   - Would this look out of place next to the engravings?

   If any answer is yes, stop and show Igor before going further.
7. **Commit, then ask Igor before merging.** Merge to `main` and push only
   when Igor says so. After any visible merge, republish the live artifact
   to the same URL: `python3 tools/artifact/build.py <repo> <out-dir>` builds
   all four pages from committed files; read the artifact before publishing
   (the tool insists).

### 0.4 Size labels

**S** = under an hour. **M** = a session. **L** = several sessions.
**Waits** = needs something only Igor can give; don't start it until the
answer is in this file.

---

## Open steps

### D3. About block [FT2.1] · M · waits (Q4)

Three true sentences from Igor (why these three disciplines; whether rehab
is part of his own story). The portrait is already in the hero, so the About
block has no second photo. It sits right after the discipline chooser. The
Vitnyr name story stays at the end of the page, where Igor moved it on
2027-01-02. Until Q4 is answered,
nothing moves.

### E4. Reviews you can check [new] · S · waits (Igor's yes + links)

1. Each reviewer's name links to their LinkedIn profile (their
   recommendation is already public there). Igor supplies the URLs and
   confirms it's fine.
2. ~~Mark the outcome phrase.~~ Done 2026-12-24: two quotes, Artem's and
   Shokhrukh's, have the "before" underlined in amber and the "after" in
   green (`.voice__was`, `.voice__now`). The rest say no clear "before", so
   they stay unmarked.

Home and English pages.

**Held (2026-11-20):** needs Igor's URLs.

### E5. Proof for the other numbers [new] · S · waits (Igor's material)

- **IELTS 9:** a photo of the certificate with personal details blurred,
  shown small next to "C2 · IELTS 9" on the English page.
- **7C Kilter:** a short send video or a logbook screenshot on the climbing
  page.

Only real files from Igor. Grayscale like the other photos.

### E6. FAQ per discipline [FT3.5] · M · waits (Q7)

4–5 questions each from Igor's answers, as native `<details>` rows in the
page's hairline style, plus `FAQPage` JSON-LD. Both languages.

### E7. Handles [FT3.6] · S · waits (Q6, answered "not yet")

Only if Igor moves Telegram/Instagram to `vitnyrcoach`. Then: everywhere,
JSON-LD, tests.

### E8. Check the level test against real students · S · waits (Igor's students)

The test is open and linked since 2026-12-20 (`BUILD-NOTES.md`), but its
question difficulties are estimates. Igor compares the results of about five
students with the levels he'd give them; if they run high or low, adjust the
`b` values in `english/test/test.js`.

Since 2026-12-22 the result may show two levels ("B1–B2"), so count it right if
the student's level is one of them. Also look over the eight tone questions
re-levelled that day (`Re-levelled 2026-12-22` in `test.js`).

### F3. Chess positions you can step through [FT4.1] · L · waits (Q8)

Each of the three chess mistakes gets a real board from Igor's games:
the position, then "what was played" (amber), then "what to play" (green),
one step per click or key. SVG in the engraved style, no chess library.
Static fallback without JS, reduced-motion support. Sits beside the current
sentence; doesn't replace the specimen until Igor sees both.

### G5. Lighthouse pass [FT5.1] · M · done 2026-12-08

Done on `feature/lighthouse`: WebP photos through `<picture>`
(`tools/images/webp.py`), `sizes` matched to the layout, scripts `defer`,
the language button's name. Numbers and what was left alone are in
`BUILD-NOTES.md`. It never flagged HTML size, so the shared-engraving idea
stays unbuilt. Rerun it against the live site after big changes.

### H1. Business profiles on maps [new] · Igor, off the site

Google Business Profile and Yandex Business for English, chess and
climbing coaching in Yerevan, linking to the matching page. Free, shows up
in map searches, and collects real reviews where people look for a coach.
This is the biggest single lever for "chess coach Yerevan" and "English
tutor Yerevan" (2026-11-30 audit, `feature/seo-search-words`): set it up
as a service-area business (address hidden, area Yerevan), main category
for English tutoring, chess and climbing instruction as extra categories,
website `vitnyrcoach.com`, the free trial as the first post. Then ask real
past clients for a Google review (see H2).

**Done 2026-12-01:** the profile is live as "Igor Shatsev · Vitnyr"
(Tutor; Chess instructor; Rock climbing instructor), with services, the
description, the website, LinkedIn and Instagram, and a first post. Its
Knowledge Graph id `/g/11p374td56` is in the home page's Person `sameAs`
(`feature/seo-business-profile`). Left for Igor: the cover photo, the
gallery, the public phone and hours, and asking clients for reviews.

### H5. Search engines and listings [new] · Igor, off the site

The site's own side was done on `feature/seo-search-words` (2026-11-30):
the words people search for are in the titles, descriptions, the eyebrow
line and the schema. What's left needs Igor's accounts:

1. **Google Search Console**: add the domain `vitnyrcoach.com` (verify
   with the DNS TXT record, in Cloudflare → DNS), submit
   `https://vitnyrcoach.com/sitemap.xml`, then URL Inspection → "Request
   indexing" on `/english/`, `/chess/`, `/climbing/` and `/notes/`. After
   two weeks, Performance shows which searches the pages already appear
   for and at what position; bring that back to a chat.
2. **Bing Webmaster Tools**: "Import from Google Search Console" (feeds
   Bing, DuckDuckGo and ChatGPT search).
3. **Yandex Webmaster**: add the site (DNS verification), submit the
   sitemap. Many Russian speakers search with Yandex.
   **Done 2026-12-02:** verified (already by DNS on 2026-10-25 from the
   `brychenka` account; now also by the `yandex-verification` meta tag on
   the home page, from a second account). The ten main URLs (four pages
   and /notes/, both languages) are queued for reindexing. The Sitemap
   tool was read-only that day; robots.txt names the sitemap, so Yandex
   finds it anyway. Add it by hand once the tool works again. Yandex
   Business listing ("Igor Shatsev · Vitnyr", Teryan 3A) submitted the
   same day and in moderation (H1).
4. **Profiles that already rank for these searches**, each with the
   matching page as the website: a Lichess coach profile
   (lichess.org/coach, the account is `yngvibrychenka`), a Chess.com coach
   profile, a Preply or italki tutor profile, Spyur.am and a List.am
   listing for lessons. Fill the website field on LinkedIn, Instagram and
   the Telegram channel. Ask the climbing gym to mention or link the
   climbing page.
5. **Reviews**: every real review on Google lifts the map listing (H2).

### H2. Ask for chess and climbing reviews [Q9] · Igor, off the site

Ask the 30 chess students (or their parents) and the 13 climbers for one
honest sentence each, on LinkedIn or Google. When real ones come in, the
chess and climbing pages get their own review strip and the home strip
loses the "English students" label.

### H6. Turn on the tap counter [new] · S · Igor, in Cloudflare

The site can count taps on the message links and finished level tests
(`BUILD-NOTES.md`, "Counting taps"), but it needs a database to keep the totals
in. Until this is done it counts nothing; everything else works.

1. In the Cloudflare dashboard open **D1 SQL database** (the search at the top
   finds it) → **Create Database**. Name: `vitnyr-taps`. Leave the rest as it is
   → **Create**.
2. Open **Workers & Pages** → `vitnyr-v2` → **Settings** → **Bindings** →
   **Add** → **D1 database**. Variable name: `TAPS`, in capitals. Database:
   `vitnyr-taps`. Save.
3. Do step 2 for both environments, **Production** and **Preview** (the choice
   is on the same Settings page).
4. It starts with the next deploy. To have it at once: **Deployments** → the
   newest one → **Retry deployment**.

To check: tap a message button on the site, then open D1 SQL database →
`vitnyr-taps` → **Tables** → `taps`. The table appears with the first tap.

**Reading it.** Each row is a day, a page, a language, what was tapped, and how
many times. For a summary paste one of these into the database's **Console**:

```sql
SELECT what, SUM(total) AS total FROM taps WHERE day > date('now', '-30 days') GROUP BY what ORDER BY total DESC;
SELECT language, what, SUM(total) AS total FROM taps WHERE day > date('now', '-30 days') GROUP BY language, what ORDER BY language, total DESC;
```

The first is the last 30 days by link, the second the same split by language.
Set them beside the messages that came: if the Russian pages have many taps and
few messages, Telegram isn't opening for people. These are taps, not people, and
your own count too. `taps_preview` holds the taps made on previews.

### H3. English club schedule [new] · S · waits (Igor)

If the English club runs on a fixed day, add one line to the English page's
contact text: day, time, place, open to anyone. It's the
lowest-commitment way in, and it shows people actually come.

### H4. A library of mistakes [new] · L, ongoing · waits (Igor's texts; after G1)

**Why:** everything else converts people who already found the site. This
brings new ones: Russian speakers search for exactly these questions ("I am
agree или I agree").

**Do, once Igor approves the idea and the first text:** one short page per
mistake at `/notes/<slug>/` (e.g. `/notes/i-am-agree/`), in both languages
like the rest of the site: the mistake, why Russian speakers make it, how to
retrain it, three practice sentences, the trial offer. Same masthead and
footer as the other pages (G1's test covers them), added to `sitemap.xml`,
linked from its specimen. Igor's LinkedIn posts about English are the raw
material; nothing is published without his approval. Start with the three
specimens on the English page.

**Status (2026-12-02):** twenty-nine notes. The newest, "I am agree"
(`feature/note-agree`), was parked since 2026-11-20 and is published on
Igor's word (NQ9 closed); the English page's first specimen links to it
again. Before it, will be (grammar, post of 10 August). Before that,
word order (grammar, post and
slides of 16 September). Before that, the third-person -s
(grammar, post of 5 August). Before that, drink / drank / drunk (grammar,
post of 22 August). Before that, cook / cooker (vocabulary, post and
slide of 9 September). Before that, angry with (grammar,
post and carousel of 13 August). Before that, recipe / receipt
(vocabulary, post of 12 August). Before that, redact / edit (vocabulary, post of
7 October). Before that, upper / higher (vocabulary, post
and carousel of 18 August). Before that, percent / percentage (vocabulary, post and carousel of 26 August). Before
that, fun / funny (vocabulary, post and carousel of 28 August, "Fossilized
mistakes"). Before that, theme / topic (vocabulary, post and carousel of 3 September).
Before that, used to
(pronunciation, post of 17 September). Before that,
hear (grammar, post and carousel of 11 September). Before that,
normal (vocabulary, post of 2 September). Before that, chief / chef (vocabulary, post and
carousel of 31 August). Before that, variant (vocabulary,
post of 15 September), the first of the 37 older posts found on
2026-11-28. Before that, café (pronunciation, post of 5 October). Before that, dev / deaf (pronunciation, from his
post of 24 November and the slides he made for it), and before that, manage (vocabulary: manage to, not could). The posts not yet built
are in `reference/linkedin-posts/BACKLOG.md`. Before it: API key (pronunciation), serial
and actual (vocabulary). The eight LinkedIn posts read on 2026-11-28 are in
`reference/linkedin-posts/` with `REVIEW.md`; of those left, install is
thin (fold into a stress note), dev/deaf needs Igor's word list, redact is
thin. The open questions are NQ below.

### I1. Accessibility and Safari [FT5.2] · M

Keyboard path through every new piece (footer links, photo strip, test,
boards), screen-reader names in both languages, an iOS Safari
check of the masthead, the curtain footer and the new blocks.

### I2. Jury pass [FT5.3] · S

Full-page screenshots of all four pages in both themes, both languages and
both widths. One short list of last nits, fixed in the same pass.

#### Adding the next note (checklist)

The notes are generated; never edit `notes/**/index.html` by hand.

1. Copy a note module in `tools/notes/` (`au.py` for a word list,
   `noun_verb_stress.py` for pairs) to `tools/notes/<name>.py` and fill in
   its `NOTE` (both languages) and `body()`.
2. Add `<name>` at the front of `ORDER` in `tools/notes/build.py`. Its
   `kind_en` puts it in a chapter on the index (`CHAPTERS` in the same file:
   Grammar; Words for Vocabulary and Register; Sound for Pronunciation and
   Stress). A new kind stops the build until a chapter claims it.
3. `python3 tools/notes/build.py`. This writes the page, the ledger row and
   JSON-LD, every pager, the sitemap entries, the share card's text, and
   the notes strip on the home, chess and climbing pages (the newest as
   cards, and the count) and the count on the English page's wall, so a new
   note is a visible change to those pages: republish the artifact. The
   wall's own mistakes are a list set by hand (`WALL` in the same file); a
   new note doesn't join it, and swapping a phrase means fitting the lines
   again.
4. `tests/.venv/bin/python tools/notes/export_cards.py` writes the two
   share-card PNGs.
5. Run `tests/test_notes.py`, then the full suite.
6. On LinkedIn: link the note in the first comment, with `?lang=ru` for a
   Russian post.

If `english/index.html`'s masthead, contact section or footer change,
re-run step 3; `test_the_notes_are_up_to_date_with_their_generator` fails
until you do.

---

## Questions for Igor

| # | Question | For |
|---|---|---|
| **First** | After the line edit of 2026-12-25 only these need you: McVittie's elbow numbers (NQ40), the Epstein story in redact (NQ30), whether you read the studies and which Aagaard book (NQ39), the Russian fun / funny headline (NQ27), real student sentences for look forward to (NQ44). The other NQ rows are a record: every note has been edited in both languages. | H4 |
| N7 | Link each reviewer to their LinkedIn? Send the URLs. | E4 |
| N8 | Photo of the IELTS certificate (details blurred)? Kilter send video or logbook? | E5 |
| N10 | Does the English club run on a fixed day? | H3 |
| Q4 | Your story: three true sentences, or skip. | D3 |
| Q7 | FAQ answers per discipline. The ones a reader can't find on the site (2027-01-01): how to pay, from Russia too; what language the lessons run in; do you take beginners; is there homework; what if I have to cancel; how soon does a difference show. | E6 |
| Q8 | Two or three chess positions (PGN or Lichess link). | F3 |
| Q9 | Real chess reviews, whenever they come (climbing has seven, 2026-12-30). | H2 |
| Q10 | A voice message of yours, 30 to 60 seconds, in English: nothing on the site lets a reader hear you. It would stand beside "Send me a 60-second voice message". | contact text |
| NQ46 | New words on `feature/easier-to-message`, all drafts: the three labels in the contact text (Trial lesson / «Пробное занятие», After that / «Дальше», What to write / «Что написать»); the line for whoever comes back from Telegram ("Sent? I usually reply within a day. Didn’t open? Try the app or email me." / «Написали? Обычно отвечаю в течение дня. Не открылось? Вот приложение и почта.»); "In their words" / «Их словами» under 100+ and 50+; the phone bar’s "In your message: 2" / «В сообщении: 2». | contact, hero |
| NQ48 | New words on `feature/catch-it-yourself`, all drafts: the first method card's line and example on each page, and the four steps with their heading. The English page's Russian follows your slides; chess and climbing are my wording. Is it true there too that you wait while they find it? | `.steps` |
| NQ1 | The original carousel files (PDF or PNG), including the two slides hidden behind "+2"? Until then the "по-русски" column is left out. | H4 |
| NQ3 | Approve or replace the practice sentences written for the notes (au i–vi, feel ii–vi, could-you ii–vi; rewritten 2026-11-27 to lean less on IT, marked draft in `tools/notes/*.py`). | H4 |
| NQ11 | The plain hint for /ɔː/ on the au note, added 2026-12-24 with both anchors: "the same as in law and saw … a long Russian о, held steady to the end" / «как в law и saw. Похоже на долгое «о», только без «у» на конце». English words alone aren't safe, since many learners say law as «лоу». Keep both, or pick one? | H4 |
| NQ4 | Approve the English translations of the two posts (marked draft in the source). | H4 |
| NQ5 | Links to the posts themselves? Until then "First on LinkedIn" links to your activity page (`tools/notes/lib.py`). | H4 |
| NQ6 | The exact date of the stress post (LinkedIn said "2w" on 2026-11-20)? Shown as "November 2026". | H4 |
| NQ7 | `conSOLE` as a verb means "to comfort". Keep it, or swap in a pair IT people use (`REcord / reCORD`, `UPdate / upDATE`)? | H4 |
| NQ8 | Recordings of the words and sentences (what to record: `tools/notes/RECORDINGS.md`). | H4 |
| NQ13 | The actual note (`tools/notes/actual.py`): approve the English translation of the post, the four table rows after the carousel's four (meeting still on, offer still valid, a hot topic, the current exchange rate), the "why" lede (German *aktuell*, French *actuel*), and two test sentences (the offer, *Actually, I meant Tuesday*). All marked DRAFT. | H4 |
| NQ14 | The overgrip note (`tools/notes/overgrip.py`): the climbing shelf's Russian name «Заметки с тренировок» and its one-line intro (DRAFT in `tools/notes/build.py`). Its own share card is still the climbing page's. | H4 |
| NQ39 | The chess shelf and the calculation note (`tools/notes/calculation.py`, `feature/notes-chess`): approve what isn't yours (the shelf's title «Заметки за доской» and intro, Fig. 1's question and answer, the captions, the notes in the drawings, the contact line); confirm you read a few of the studies and that the three rules come from Aagaard and other coaches; which Aagaard book (the two studies are cited, DOIs checked). The shelf uses the chess page's share card; the note has its own. | H4 |
| NQ40 | The rest note, `/notes/rest-alone/` (`tools/notes/rest_alone.py`): approve what isn't yours (the captions, the notes in the drawings, Fig. 4's "these muscles close / open the hand", the contact line, the line under the title on the shelf); confirm the two sources that couldn't be opened: MacLeod's timeline in the video, and McVittie's elbow numbers (3–4 out of 10, 48 hours, about 12 weeks; a search summary of his article gave 8–12 weeks). | H4 |
| NQ41 | The talon-grip note, `/notes/talon-grip/` (`tools/notes/talon_grip.py`, `feature/note-talon-grip`): approve what isn't yours (the captions and the notes in the drawings; the contact line; the steep-boards line and Daniel Woods, both from Hamish's video); how much weight you had to take off, if you want that number in the opening; Saeterbakken 2024 was dropped from the sources because the text never uses it. | H4 |
| NQ42 | The passive note (`tools/notes/passive.py`, `feature/note-passive`): the post's link and exact date (the page says 21 December 2026 and links to your LinkedIn activity until then). Approve what isn't in your post: the English; the two questions (can you say somebody ___ it; do you mean that it happened, or that somebody did it?) and when to ask them; the headline from your «сам себя не допишет»; the sentences other than yours; the footnote on born, located and was started; the eight test sentences. All marked DRAFT. | H4 |
| NQ43 | The analysis note, `/notes/analysis/` (`tools/notes/analysis.py`, `feature/note-play-study`): approve what isn't yours (the captions, the notes in the drawings, «ферзь даром!», the answer's two titles, the contact line, the share card's question). Settled 2026-12-23: 0.9 for an hour of games, and "March 2024" and "rapid" stay as written. | H4 |
| NQ44 | The look-forward-to note (`tools/notes/look_forward_to.py`, `feature/note-look-forward`): all of it is a draft, since there is no post behind it. Approve the headline ("English has two to’s." / «В английском два to.»), the "put it after to" check, the six phrases and the eight test sentences; swap in real ones from your lessons where you have them. | H4 |
| NQ45 | The perspective note (`tools/notes/perspective.py`): the post's link and exact date. The page says 26 December 2026 and links to your LinkedIn activity until then. You approved the English and edited the Russian on 2026-12-26. | H4 |
| NQ14 | The serial note (`tools/notes/serial.py`): approve the English translation of the post, the table rows not in the post (my favourite show, a new series on Netflix, the second season), the "why" wording, and the test sentences around the post's own phrases. All marked DRAFT. | H4 |
| NQ15 | The API key note (`tools/notes/api_key.py`): approve the English translation of the two posts, the RAM/PIN footnote, the "why" (Latin letter names from maths class; key read like hey), the stress tip (эй-пи-АЙ) and the six practice sentences. All marked DRAFT. | H4 |
| NQ16 | The weigh note (`tools/notes/weigh.py`): the post is in English, so approve the Russian translation; also the table rows beyond the post's two, the weighted-average row and footnote, the "why" (weight comes from weigh; the email/text rows) and the test sentences. All marked DRAFT. | H4 |
| NQ17 | The notes copy pass (2026-11-28, `reference/notes-copy-review.md`): approve the rewritten Russian lines (feel, could-you, api-key, weigh, stress), the new footnotes (serial in British English, feel myself, weight as a verb, au exceptions), conSOLE swapped for REcord/reCORD (closes Q7), and the eight new contact openers. The five shared footer/byline lines (section E) were fixed on `feature/shared-copy-fixes`. | H4 |
| NQ18 | The manage note (`tools/notes/manage.py`, `feature/note-manage`): approve the English translation of the post; the specimen (the post names the gap, the note names *could* as what fills it); the four table rows not in the post (еле успел, как вы справляетесь, сможете в пятницу, не удалось дозвониться); the why (мог is could, смог is managed to) and, since 2026-12-23, its exception (I could hear, see, understand); and the five test sentences beyond your slide 2. Slide 2 promised answers in the first comment that were never posted; the test now carries them. All marked DRAFT. | H4 |
| NQ19 | The dev / deaf note (`tools/notes/dev_deaf.py`, `feature/note-dev-deaf`): it uses three of the ten slides you made for the post and didn't publish (`~/Downloads/dev-deaf-10-images/`: the pairs, the vowel-length rule, дуб [дуп]); is that fine? Also approve the English translation, "I'm a dev" with the article, the code / coat pair, the баг / лог / блог rows, the Russian h1 «Dev, а не deaf.», the twelve practice sentences, and the 01 lede, which rewords your slide 03 («Секрет не в последней букве» → «Дело не только в последнем звуке», because in leave, prize and code the last letter is a silent e). All marked DRAFT. | H4 |
| NQ20 | The café note (`tools/notes/cafe.py`, `feature/note-cafe`): approve the English translation and headline ("What’s wrong / with your café?", which a native may first read as a remark on someone's coffee shop; keep it or use "What’s wrong / with how you say café?"); the Russian standfirst, trimmed to fit a phone screen («ученики чаще всего произносят неправильно», your line on how much French you know cut on 2026-12-24, and your English words "mispronounced" and "origin" put into Russian); the stress footnote (Russian кафе́, British first syllable, American usually the end) and the cafe spelling; the 02 "why" (French é is a closed [e], and no English word ends in a short э, so é is /eɪ/); the table of six French words (café, résumé, cliché, purée, soufflé, canapé, British IPA) with the résumé footnote; the six practice sentences. All marked DRAFT. | H4 |
| NQ23 | The normal note (`tools/notes/normal.py`, `feature/note-normal`): approve the English translation and the headline "Normal / is for lab results." / «Normal — / это про анализы.» (from your first line and the slide); the standfirst's scope: your post says normal is "медицинский регистр", the note says it sounds medical as an answer to "How did it go?", since normal is everyday English for "usual" (a normal day, back to normal); the six table phrases (your four answers plus okay and decent); the why past your first sentence and its three examples; the eight test sentences; your native-speaker paragraph as the contact text; fine in your list of answers, which can sound lukewarm ("It was fine"). All marked DRAFT. | H4 |
| NQ24 | The hear note (`tools/notes/hear.py`, `feature/note-hear`): approve the English translation and the headline "Neither continuous / nor simple." / «Ни continuous, / ни simple.» (your post's line); "Half my lessons start with this mistake" for «каждое второе занятие»; your rule "Hear lives only in simple" became "Hear rarely takes -ing." / «Hear почти не ставят в continuous.» on 2026-12-23 (can hear is a modal, and natives do say "I've been hearing a lot about…"); Yes, I can hear you put before your "I hear you" as the answer to a mic check, plus a line that I hear you usually means "I get your point"; "Do you hear me?" described as stern; the Russian for the table and its two extra rows (I can't hear you, Sorry, I didn't hear that); your "two anchors" heading became "Two forces pull in opposite directions." / «Две силы тянут в разные стороны.» on 2026-12-23 (your post's own "силы"; an anchor holds, it doesn't pull); see, understand and know as verbs that also resist -ing; the eight test sentences (hear, see, know, understand, remember; "Are you agree?" left out for the parked I am agree note); the contact text. All marked DRAFT. | H4 |
| NQ25 | The used to note (`tools/notes/used_to.py`, `feature/note-used-to`): approve the English translation and the headline "Listen / for the s." / «Слушайте / звук s.» (from your «слушайте s»); "both meanings" read as used to (раньше) and be used to (привык); the figure's first row, /ˈjuːzd tə/ said by the spelling, struck through (the notes' figure always shows a mistake); the six table pairs and their glosses; the why past your post: the d of used merging into the t, Russian's own assimilation (сказка said [скаска]), and the s being fixed in used to now; the footnote on the passive trap (The key was used to open the safe keeps /juːzd/); the twelve practice sentences; the contact text. «Шипит» became «свистит» on 2026-12-25: s is a свистящий. All marked DRAFT. | H4 |
| NQ26 | The theme / topic note (`tools/notes/theme_topic.py`, `feature/note-theme-topic`): approve the English translation and the headline "Change the subject, / not the theme." / «Тема разговора — / не theme.» (from your post's question and page 04); the standfirst's "everyday meeting" (a conference or an offsite can have a theme); 01's lede, which adds theme as a style (a party's theme) so the test's right answer is taught, and "dark theme (or dark mode)", since dark mode is the usual name for the setting; the Russian for the eight table rows; the why's lede and its three rows (the third, theme as a look, is mine); the footnote on saying theme /θiːm/ (your post mentions pronunciation, the slides don't say how); five test sentences of mine (an email with no subject line, change the subject, going off topic, a 1920s party theme, an expert on this topic) beside your three; your "Sorry, wrong subject" sentence replaced on 2026-12-23 by "Your last email had no subject line" (a wrong thread isn't a wrong subject line); the contact text. Also: the figure's «В чём художественный замысел встречи?» may overstate what a native hears ("slightly odd"); kept as yours. All marked DRAFT. | H4 |
| NQ27 | The fun / funny note (`tools/notes/fun_funny.py`, `feature/note-fun-funny`): approve the English translation and the headline, "Fun isn’t / funny." since 2026-12-24 (it was "Train the pair, / not the correction.", which nobody says in English) / your page-05 line «Тренируйте пару, / а не поправку.», unchanged but cryptic on its own (suggested 2026-12-25: «Fun — / это не funny.»); funny glossed as "amusing, or odd" (in British English "it was a laugh" means it was fun) and no longer always "something went wrong"; the table's five minimal pairs after your trip row (party, she's, that sounds, a day, the video); the why's order (your page-05 brain line first, then page 04's three reasons); the practice lede, which follows page 06 but says "come back tomorrow, and again in a week" (page 07) where page 06 says three times; one more sentence for each word beside your four (a hackathon; "That's funny. The file was here a minute ago."); page 08 as the contact text, where "a choice made twenty times" became "the right choice again and again" on 2026-12-23 (twenty has no source). All marked DRAFT. | H4 |
| NQ28 | The percent / percentage note (`tools/notes/percent.py`, `feature/note-percent`): approve the English translation of your post (its "yesterday" is now "recently" / «недавно», since the note is read months later) and the headline, your rule, "Percent always / takes a number." / «Percent — / всегда с числом.»; your "always" is a little strong (Merriam-Webster accepts "a large percent", and "what percent" is common American usage), so a footnote says so, adds percentage points and British "per cent"; the table's four pairs after your two; your portion trick, which breaks on "high" ("a high portion" isn't said), so since 2026-12-23 the word to swap in is proportion, which works with all of them; page 01's five sentences as the test (sentence 3 kept right as "what percentage") plus three more (a large percentage of the files; nearly 60 percentage of respondents; a 3 percent conversion rate); the contact text. All marked DRAFT. | H4 |
| NQ38 | The "I am agree" note (`tools/notes/agree.py`), published 2026-12-02 after you said to: approve its draft wording, the six forms, the look-alikes (sure, ready, right), the footnote that agreed does follow be (We're agreed, It was agreed that…), and the six practice lines. | H4 |
| NQ37 | The will be note (`tools/notes/will_be.py`, `feature/note-will-be`): approve the English translation of your post and the headline "After will, one verb. / Be is a verb too." / «После will — один глагол. / Be — тоже глагол.»; the rule as worded (an action takes its own verb, a place, state or time takes be); the eight sentences with будет; the footnote that will be + -ing is another tense; your explanation of both examples as worded; the eight test sentences. Your post's stock picture isn't used. All marked DRAFT. | H4 |
| NQ36 | The word-order note (`tools/notes/word_order.py`, `feature/note-word-order`): approve the English translation of your post and the headline "Hurt people / hurt people." / «Hurt people hurt people — / и это не опечатка.» (your slide's heading); "The task solves the team" as the hero; the Russian for your four sentences and the table's other four; the footnote that fronting for emphasis exists but sounds marked; your "that's why people ask you to repeat" without the comparison to accent and vocabulary since 2026-12-23 (no source for which is commoner); the adverbs line added the same day, because the test asks for it; the eight test sentences. All marked DRAFT. | H4 |
| NQ35 | The third-person -s note (`tools/notes/third_s.py`, `feature/note-third-s`): approve the English translation of your post and the headline from your "final boss", "The final boss / is one letter." / «Финальный босс — / одна буква.»; the table of eight sentences (my brother, the app, everyone; -es, -ies, has); the footnote on does and doesn’t; your three reasons as worded in the why; the spelling rows; the eight test sentences. Your photo isn't used. All marked DRAFT. | H4 |
| NQ34 | The drink / drank / drunk note (`tools/notes/drunk.py`, `feature/note-drunk`): approve the English translation of your post and the headline "I drank. / I’ve drunk." / «Выпил — drank. / Drunk — после have.»; the table of eight sentences (drank, did … drink, have drunk, drunk as пьяный); the footnote on did and didn’t; your two reasons, Fix A and Fix B as worded in the why, with the infographic's 15–25° figure left out; the eight test sentences. All marked DRAFT. | H4 |
| NQ33 | The cook / cooker note (`tools/notes/cook.py`, `feature/note-cook`): approve the English translation of your post and the headline "A cooker / is a stove." / «Cooker — / это плита.»; «Я плита.» as what they hear; the table (cook, a gas / rice / pressure cooker, your builder, dancer, singer); the footnote that cooker for the stove is British (US stove or range); where each of your slide's appliances lives (kitchen, office, anywhere), since a printer and a timer aren't kitchen appliances; your "thousand small things" line moved to the end of the why; the eight test sentences. All marked DRAFT. | H4 |
| NQ32 | The angry with note (`tools/notes/angry.py`, `feature/note-angry`): approve the English translation of your post and the headline "Angry with you, / not on you." / «Злюсь на тебя — / angry with you.»; «убер-частая» kept as yours; the Russian for your slide sentences (all with на, so the table shows на → with / about / at); "I'm angry with myself" added; the footnote scoping your "Never use ON" (angry at a person is common too, especially in American English, mad at is American, and angry on someone's behalf means for them); the why's three на rows (complain about, shout at, be upset with); the test, your slide sentences plus four of mine. All marked DRAFT. | H4 |
| NQ31 | The recipe / receipt note (`tools/notes/recipe.py`, `feature/note-recipe`): approve the English translation of your hostel story (no "from Asia"; "puzzled", as you wrote it) and the headline "A recipe / is for cooking." / «Recipe — / это про кухню.»; the hero, «Можно рецепт?» as what they hear; the eight table phrases (prescription for рецепт от врача, the bill / US check, "confirm receipt of this email"); the Latin root (recipere) in the why; your [рЭсипи] / [рисИт] in the caption beside the IPA; the eight test sentences, one the other way round (the receipt for your banana bread). All marked DRAFT. | H4 |
| NQ30 | The redact / edit note (`tools/notes/redact.py`, `feature/note-redact`): approve the English translation of your post and the headline, your opening joke, "Say redact, / get black bars." / «Скажете redact — / получите чёрные полосы.»; the scoping "in everyday English, redact does one job" (dictionaries still list an old "edit" sense); the eight table phrases (Telegram, edit profile, code editor, editor-in-chief, the magazine's editors, новая редакция договора → the revised version); the Latin root (redigere) in the why; your Epstein files story, softened to "were all over the news" and "many of them heavily blacked out", and whether to keep it at all (a reviewer flagged tying a coaching page to that case, and "I first saw redact" next to C2 · IELTS 9); the three right uses (names, a redacted version, secrets in logs); since 2026-12-23 the dictionary figure says «замазать, скрыть часть текста» where your post says «цензурировать», because redacting passwords or names isn't censorship; the eight test sentences. All marked DRAFT. | H4 |
| NQ29 | The upper / higher note (`tools/notes/upper_higher.py`, `feature/note-upper-higher`): approve the English translation of your post and the headline, from your hidden lower half, "Every upper / has a lower." / «У каждого upper / есть lower.»; «Хочу верхнюю зарплату.» as what they hear; your "always" softened to "usually" (the upper hand, a stiff upper lip and the upper reaches of a river have no lower), and a footnote on higher education and the upper hand; your opening question about gamers cut on 2026-12-24; the table, page 06's four rows (the salary and management pair in plainer words since 2026-12-24) plus page 04's jaw, your floor and aim higher / upper class (three of the slide fragments made into sentences); section 02's question, "Can you add than?", plus "upper only goes before a noun" (the first draft's "is there a lower one?" failed, since lower is also the comparative of low: lower prices, a lower level); the test, your two sentences and page 05's lip plus five more; page 07's line in the contact text; two small changes to your Russian stand-first («Постоянно слышу…», and «хотя оба указывают вверх» for «хотя оба описывают предмет в более высоком положении», which explained the words with "higher"). All marked DRAFT. | H4 |
| NQ22 | The chief / chef note (`tools/notes/chief_chef.py`, `feature/note-chief`): approve the English translation and the Russian headline «Мой шеф — / не повар.» (your carousel title, "My boss is not a cook.", in Russian); the table rows beyond your slides (CEO and CTO spelled out, and the Russian for each title); the etymology dates in the why (chief borrowed in the Middle Ages, chef in the 1800s, which is why English has two words); the footnote that chief rhymes with beef and chef with Jeff; slide 3's "Meet our new ___ of Engineering" left out of the test (the usual title is head of engineering); the standfirst's «Chief, не chef» reworded to «Chief и chef отличаются одной буквой» (house style keeps X-not-Y to titles). All marked DRAFT. | H4 |
| NQ21 | The variant note (`tools/notes/variant.py`, `feature/note-variant`): approve the English translation and headline ("Variant / isn’t an option.", your pun «Variant — не вариант.» carried over); the gloss, softened from your «что-то отклоняющееся от нормы» to «разновидность, форма с отличиями от основной» / "a different form of the same thing" (a reviewer read «отклонение от нормы» as abnormal, and IT readers meet neutral variants daily: Figma, product sizes, build variants); «носители языка» for «нейтивы»; the eight phrases in the table; the A/B-test row in the why (variant B vs the control, a right use); the eight test sentences. All marked DRAFT. | H4 |
---

## Not doing (the council threw these out)

- **An AI chat assistant.** The product is Igor; a bot in his place
  undercuts it.
- **A booking calendar.** It adds a step; this audience would rather just
  message.
- **A general blog.** Only the mistake library (H4), tied to real mistakes.
- **An Armenian version.** Igor coaches in English and Russian; it would
  bring leads he can't serve.
- **Video backgrounds or more motion.** They fight the quiet, engraved look.
- **A climbing self-quiz.** Self-reported answers say little; a clip (E3)
  says more.
- **Replacing the specimens' "Show the common mistake" toggle.** The test
  (F1) sits beside it instead.
- **Invented chess or climbing reviews.** Never.

## Decided later (not part of this plan)

- **A template build** (pages assembled from shared parts). It would end
  the four-page rule, but it changes how the site is previewed and tested
  and how the artifact is built. It needs its own plan and Igor's yes. G1's
  drift test covers the risk until then.
- **Real `/ru/` URLs** instead of `?lang=ru`. Better for Yandex, but it
  touches the edge rewrite, hreflang, the sitemap and every test. After the
  template build, if ever.
- **Prices, a third colour, splitting the brand:** settled with Igor; not
  reopened.
