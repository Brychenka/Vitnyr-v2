"""Build the notes: python3 tools/notes/build.py

Writes, all committed like hand-written files (no build step at deploy):
  notes/index.html             the ledger, in chapters (CHAPTERS), newest first in each
  notes/<slug>/index.html      one page per note, in ORDER below
  sitemap.xml                  the notes block (both languages, lastmod)
  assets/share/share-card.html the notes block of the card source
  index.html, chess/, climbing/  the "notes strip": the newest notes as cards
  english/index.html           the wall of mistakes in the strip's place (WALL)

Each note is one module next to this file (au.py, noun_verb_stress.py, ...)
that defines NOTE. The masthead, contact section and footer are taken from
english/index.html on every run (lib.py), so change them there, then re-run
this. Share-card PNGs are a separate step: tools/notes/export_cards.py.

To add a note: copy a note module, fill it in, add it to ORDER (newest
first); its kind picks its chapter (CHAPTERS); run this, then export_cards.py, then the tests. The checklist is in SITE-PLAN.md, under H4.
"""
import importlib
import re
import sys

from lib import ROOT as _ROOT
sys.path.insert(0, str(_ROOT / "tools" / "engraving"))
import vignettes  # noqa: E402  (the notebooks in the index's and the climbing shelf's openings)

from lib import (ARROW, PERSON, RIGHT_VH, ROOT, SITE, WRONG_VH, article_ld, breadcrumb, hero, hero_lines,
                 page, pager, strong)

ORDER = ["look_forward_to", "analysis", "talon_grip", "rest_alone", "calculation", "overgrip", "passive", "agree", "will_be", "word_order", "third_s", "drunk", "cook", "angry", "recipe", "redact", "upper_higher", "percent", "fun_funny", "theme_topic", "used_to", "hear", "normal", "chief_chef", "variant", "cafe", "dev_deaf", "manage", "weigh", "api_key", "serial", "actual", "feel", "could_you", "au", "noun_verb_stress"]  # newest first
# agree.py ("I am agree") is parked on feature/notes-agree until Igor decides (2026-11-20).


# The shelves (2026-12-13): one library, a shelf per discipline, each at
# its own URL. A note's "shelf" (default english) picks its shelf, its frame
# (lib.FRAMES: masthead, contact, prefills) and its pager. A shelf with no
# notes isn't shown. English is /notes/
# itself, so no existing link moved.
SRC_EN = (ROOT / "english" / "index.html").read_text(encoding="utf-8")


def icon(href):
    """The masthead's own discipline icon, so the shelves match it."""
    m = re.search(r'<a class="tool tool--icon" href="' + re.escape(href) + r'"[^>]*>\s*(<svg.*?</svg>)', SRC_EN, re.S)
    return re.sub(r"\s+", " ", m.group(1))


SHELVES = [
    {"id": "english", "path": "/notes/", "en": "English", "ru": "Английский", "icon": icon("/english/")},
    {"id": "chess", "path": "/notes/chess/", "en": "Chess", "ru": "Шахматы", "icon": icon("/chess/"),
     "name": "Notes from the board",
     "h1_en": ["Notes", "from the board."], "h1_ru": ["Заметки", "за доской."],
     # DRAFT for Igor: the chess shelf's intro
     "stand_en": "What I see in games, my students’ and my own, taken apart one habit at a time: what loses them, why, and what to do instead.",
     "stand_ru": "То, что я вижу в партиях, своих и учеников, разобрано по одной привычке: из-за чего они проигрываются, откуда это и что делать.",
     "all_en": "All chess notes", "all_ru": "Все заметки о шахматах",
     "title_en": "Chess notes: calculation and the habits that cost games — Igor Shatsev",
     "title_ru": "Заметки о шахматах: расчёт и привычки, из-за которых проигрывают — Игорь Шацев",
     "desc_en": "Notes from a chess coach in Yerevan: the habits that keep a rating where it is, taken apart one at a time. By Igor Shatsev.",
     "desc_ru": "Заметки тренера по шахматам из Еревана: привычки, из-за которых рейтинг стоит на месте, разобранные по одной. Игорь Шацев.",
     "og_desc": "The habits that keep a rating where it is, taken apart one at a time.",
     "og_alt": "Notes from the board. Igor Shatsev, chess coach in Yerevan.",
     "tg_en": "Hi! I came from your chess notes. I’d like to book a free trial chess lesson.",
     "tg_ru": "Здравствуйте! Я с ваших заметок о шахматах. Хочу записаться на бесплатное занятие по шахматам.",
     "plate": ("vig--scorebook", vignettes.scorebook),
     "byline": [("Igor Shatsev, chess coach", "Игорь Шацев, тренер по шахматам"),
                ("2100 peak rating on Lichess", "пик рейтинга 2100 на Lichess"),
                ("30+ students to 1800+", "30+ учеников до 1800+")]},
    {"id": "climbing", "path": "/notes/climbing/", "en": "Climbing", "ru": "Скалолазание", "icon": icon("/climbing/"),
     "name": "Notes from the wall",
     "h1_en": ["Notes", "from the wall."], "h1_ru": ["Заметки", "с тренировок."],
     # DRAFT for Igor: the climbing shelf's intro
     "stand_en": "What I see on the wall, taken apart one habit at a time: what holds you back, why, and what to do instead.",
     "stand_ru": "То, что я вижу на стене, разобрано по одной привычке: что держит на месте, откуда это и что делать.",
     "all_en": "All climbing notes", "all_ru": "Все заметки о скалолазании",
     "title_en": "Climbing notes: technique, grip and fear — Igor Shatsev",
     "title_ru": "Заметки о скалолазании: техника, хват и страх — Игорь Шацев",
     "desc_en": "Notes from a climbing coach in Yerevan: the habits that hold climbers at one grade, taken apart one at a time. By Igor Shatsev.",
     "desc_ru": "Заметки тренера по скалолазанию из Еревана: привычки, которые держат на одной категории, разобранные по одной. Игорь Шацев.",
     "og_desc": "The habits that hold climbers at one grade, taken apart one at a time.",
     "og_alt": "Notes from the wall. Igor Shatsev, climbing coach in Yerevan.",
     "tg_en": "Hi! I came from your climbing notes. I’d like to book a free trial climbing session.",
     "tg_ru": "Здравствуйте! Я с ваших заметок о скалолазании. Хочу записаться на бесплатное занятие по скалолазанию.",
     "plate": ("vig--route", vignettes.route_notebook),
     "byline": [("Igor Shatsev, climbing coach", "Игорь Шацев, тренер по скалолазанию"),
                ("7c redpoint and Kilter", "7c редпоинт и Kilter")]},
]
SHELF = {sh["id"]: sh for sh in SHELVES}


def shelf_notes(notes, sid):
    return [n for n in notes if n["shelf"] == sid]


def shelves_nav(notes, current):
    items = []
    for sh in SHELVES:
        n = len(shelf_notes(notes, sh["id"]))
        if not n:
            continue
        cur = ' aria-current="page"' if sh["id"] == current else ""
        items.append(f'<li><a class="shelf" href="{sh["path"]}"{cur}>{sh["icon"]}'
                     f'<span data-en="{sh["en"]}" data-ru="{sh["ru"]}">{sh["en"]}</span> <span class="shelf__n">{n}</span></a></li>')
    return f"""      <nav class="shelves" aria-labelledby="shelves-title">
        <h2 class="vh" id="shelves-title" data-en="Notes by discipline" data-ru="Заметки по направлениям">Notes by discipline</h2>
        <ul class="shelves__list">{"".join(items)}</ul>
      </nav>"""


def load():
    notes = [importlib.import_module(m).NOTE for m in ORDER]
    for n in notes:
        n.setdefault("shelf", "english")
    slugs = [n["slug"] for n in notes]
    assert len(set(slugs)) == len(slugs), "two notes share a slug"
    return notes


def card_name(note):
    """The share card's file. /assets/* is cached for a year, so a card whose
    picture changes after it went live takes a new name: bump `card_v`."""
    return f"og-note-{note['slug']}" + (f"-{note['card_v']}" if "card_v" in note else "")


# Every English note ends on the way to the level test (2026-12-20); the other
# shelves' notes are long-form (build_longform) and don't get it.
TEST_DOOR = """<div class="test-door test-door--note">
  <p data-l="en">Want to know your level? <a class="lede__link" href="/english/test/">Take my <span class="nobr">12-minute</span> English test</a></p>
  <p data-l="ru">Хотите узнать свой уровень? <a class="lede__link" href="/english/test/">Пройдите мой тест по английскому, 12 минут</a></p>
</div>"""


def build_note(note, nxt, wrapped):
    path = f"/notes/{note['slug']}/"
    card = card_name(note)
    kind = ("Newest note", "Самая новая заметка") if wrapped else ("Earlier note", "Предыдущая заметка")
    body = "\n\n".join([hero(note), note["body"](note), TEST_DOOR, pager(nxt, *kind) if nxt else ""])
    page(path=path, comment=note["comment"],
         title_en=note["title"], title_ru=note["title_ru_head"],
         desc_en=note["desc_en"], desc_ru=note["desc_ru"],
         og_title=note["og_title"], og_desc=note["og_desc"], og_image=card, og_alt=note["og_alt"],
         og_type="article",
         jsonld=article_ld(path, note["ld_headline"], note["og_desc"], note["short_en"], note["iso"], card),
         body=body,
         contact_lede_en=note["contact_lede_en"], contact_lede_ru=note["contact_lede_ru"],
         tg_en=note["tg_en"], tg_ru=note["tg_ru"], preload=True)


def minutes(n):
    return (f"{n['minutes']} min read", f"{n['minutes']} мин чтения")


PLATE_W = {"forearm": 1600, "pulleys": 1560}


def plate_pic(slug, name, sizes="(min-width: 900px) 50vw, 100vw"):
    """A plate in both languages (each has its own lettering); theme.js
    shows the reader's."""
    out = []
    for lang in ("en", "ru"):
        base = f"/assets/notes/{slug}/{name}-{lang}"
        w = PLATE_W[name]
        out.append(f'<picture><source type="image/webp" srcset="{base}.webp {w}w" sizes="{sizes}"><img data-l="{lang}" src="{base}.png" srcset="{base}.png {w}w" sizes="{sizes}" alt="" loading="lazy" decoding="async"></picture>')
    return "".join(out)


def byline(sh):
    """Who writes this shelf's notes: only facts the discipline page states."""
    sep = '\n        <span class="sep" aria-hidden="true">·</span>\n'
    return sep.join(f'        <span>{b}</span>' if isinstance(b, str) else
                    f'        <span data-en="{b[0]}" data-ru="{b[1]}">{b[0]}</span>' for b in sh["byline"])


def build_longform(note, nxt):
    """A long-form note (overgrip.py): the hero with its contents, an
    unlabelled lead, then numbered parts, each a label and a heading over
    prose and plates; the pager stays on the note's shelf."""
    sh = SHELF[note["shelf"]]
    path = f"/notes/{note['slug']}/"
    secs = note["sections"]
    m_en, m_ru = minutes(note)
    toc = "\n".join(f'          <li><a href="#{sid}"><span class="num">{i + 1:02d}</span><span data-en="{h_en}" data-ru="{h_ru}">{h_en}</span></a></li>'
                    for i, (sid, _, _, h_en, h_ru, _) in enumerate(secs))
    lines = lambda ls: "\n".join(f'      <span class="line"><span class="line__inner">{"<em>" + l + "</em>" if i == len(ls) - 1 else l}</span></span>' for i, l in enumerate(ls))
    date = f'<time datetime="{note["iso"]}" data-en="{note["date_long_en"]}" data-ru="{note["date_long_ru"]}">{note["date_long_en"]}</time>'
    hero_html = f"""<section class="hero hero--page hero--note hero--essay" id="hero">
  <p class="eyebrow">
    <a class="eyebrow__home" href="/" data-en="Igor Shatsev" data-ru="Игорь Шацев">Igor Shatsev</a>
    <span class="sep">/</span>
    <a class="eyebrow__home" href="/notes/" data-en="Notes" data-ru="Заметки">Notes</a>
    <span class="sep">/</span>
    <a class="eyebrow__home" href="{sh['path']}" data-en="{sh['en']}" data-ru="{sh['ru']}">{sh['en']}</a>
  </p>
  <h1 class="hero__title">
    <span data-l="en">
{lines(note['h1_en'])}
    </span>
    <span data-l="ru">
{lines(note['h1_ru'])}
    </span>
  </h1>
  <div class="hero__foot page-hero__foot">
    <div class="page-hero__text">
      <p class="stand" data-l="en">{strong(note['stand_en'])}</p>
      <p class="stand" data-l="ru">{strong(note['stand_ru'])}</p>
    </div>
    <nav class="note-fig essay-toc" aria-labelledby="toc-title">
      <h2 class="essay-toc__h" id="toc-title" data-en="Contents" data-ru="Содержание">Contents</h2>
      <ol class="essay-toc__list">
{toc}
      </ol>
    </nav>
    <div class="note-meta">
      <p class="note-byline">
{byline(sh)}
      </p>
      <p class="note-source">{date}<span class="sep" aria-hidden="true">·</span><span data-en="{m_en}" data-ru="{m_ru}">{m_en}</span></p>
    </div>
  </div>
</section>"""
    parts = [f"""<section class="sec sec--essay sec--essay-lead" id="lead">
{note.get('lead_scene', '')}  <div class="essay">
{note['intro']}
  </div>
</section>"""]
    for i, (sid, l_en, l_ru, h_en, h_ru, html) in enumerate(secs):
        parts.append(f"""<section class="sec sec--essay" id="{sid}">
  <div class="essay__head">
    <p class="label reveal"><span class="num">{i + 1:02d}</span><span data-en="{l_en}" data-ru="{l_ru}">{l_en}</span></p>
    <div class="sec__head">
      <h2 class="reveal" data-l="en">{h_en}</h2>
      <h2 class="reveal" data-l="ru">{h_ru}</h2>
    </div>
  </div>
  <div class="essay">
{html}
  </div>
</section>""")
    parts.append(pager(nxt, "Next note", "Следующая заметка", sh["path"], sh["all_en"], sh["all_ru"]))
    # its own card if it has one; else the discipline page's (PLACEHOLDER: overgrip's)
    card = card_name(note) if "card_en" in note else f"og-{sh['id']}"
    page(path=path, comment=note["comment"],
         title_en=note["title"], title_ru=note["title_ru_head"],
         desc_en=note["desc_en"], desc_ru=note["desc_ru"],
         og_title=note["og_title"], og_desc=note["og_desc"], og_image=card, og_alt=note["og_alt"],
         og_type="article",
         jsonld=article_ld(path, note["ld_headline"], note["og_desc"], note["short_en"], note["iso"], card,
                           service=sh["id"], shelf=(sh["en"], sh["path"])),
         body="\n\n".join([hero_html] + parts),
         contact_lede_en=note["contact_lede_en"], contact_lede_ru=note["contact_lede_ru"],
         tg_en=note["tg_en"], tg_ru=note["tg_ru"], preload=True, frame=sh["id"])


INDEX_TG_EN = "Hi! I came from your notes. I'd like to book a free trial English lesson."
INDEX_TG_RU = "Здравствуйте! Я с ваших заметок. Хочу записаться на бесплатное занятие по английскому."


LEDGER_TO = '<span class="ledger__to" aria-hidden="true">→</span>'


def ledger_spec(n):
    """The row's lead: the reader's own mistake, then the fix, labelled for
    screen readers the way the specimens are (the arrow is hidden)."""
    wrong, right = n["ledger_spec"].split(LEDGER_TO)
    return (f'{WRONG_VH}<span lang="en">{wrong.strip()}</span> {LEDGER_TO} '
            f'{RIGHT_VH}<span lang="en">{right.strip()}</span>')


# The index in chapters (2026-12-06, feature/notes-chapters): one chapter
# per family of mistake, in this order. Grammar comes first so the newest
# note stays the page's first row. A note's own kind shows on its row only
# where it isn't its chapter's main (first) kind: Register in Words, Stress
# in Sound. A kind that no chapter claims stops the build.
CHAPTERS = [
    {"id": "grammar", "en": "Grammar", "ru": "Грамматика", "kinds": ["Grammar"],
     "lede_en": "Where Russian grammar shows through the English sentence.",
     "lede_ru": "Где русская грамматика просвечивает сквозь английскую фразу."},
    {"id": "words", "en": "Words", "ru": "Слова", "kinds": ["Vocabulary", "Register"],
     "lede_en": "Words that look right and mean something else.",
     "lede_ru": "Слова, которые кажутся верными, а значат другое."},
    {"id": "sound", "en": "Sound", "ru": "Звук", "kinds": ["Pronunciation", "Stress"],
     "lede_en": "What Russian does to English sounds and stress.",
     "lede_ru": "Что русский делает с английскими звуками и ударением."},
]


def chapters(notes):
    """[(chapter, [notes newest first])], every note in exactly one."""
    claimed = {k: c["id"] for c in CHAPTERS for k in c["kinds"]}
    stray = sorted({n["kind_en"] for n in notes} - set(claimed))
    if stray:
        raise SystemExit(f"notes build: no chapter for kind {stray}; add it to CHAPTERS in build.py")
    return [(c, [n for n in notes if claimed[n["kind_en"]] == c["id"]]) for c in CHAPTERS]


def count_words(total):
    return (f"{total} note" + ("" if total == 1 else "s"),
            ru_count(total, "заметка", "заметки", "заметок"))


def keyword(count):
    """The row's meta is the note's keyword only ("agree", "theme · topic"):
    the count line's items before the first number. The counts and "a test"
    were on nearly every row, so they said nothing (2026-12-14 review)."""
    head = []
    for part in count.split(" · "):
        if any(ch.isdigit() for ch in part):
            break
        head.append(part)
    return " · ".join(head) or count


def ledger_row(n, chapter):
    kw_en, kw_ru = keyword(n["count_en"]), keyword(n["count_ru"])
    return f"""      <li class="ledger__item reveal">
        <a class="ledger__link" href="/notes/{n['slug']}/">
          <span class="ledger__main">
            <span class="ledger__spec">{ledger_spec(n)}</span>
            <span class="ledger__title" data-en="{n['title_en']}" data-ru="{n['title_ru']}">{n['title_en']}</span>
          </span>
          <span class="ledger__meta"><span class="ledger__count" data-en="{kw_en}" data-ru="{kw_ru}">{kw_en}</span></span>
          <span class="ledger__arrow" aria-hidden="true">{ARROW}</span>
        </a>
      </li>"""


def build_index(notes, every):
    """The English shelf, /notes/ itself: notes are this shelf's, every is
    the whole library (for the shelves' counts)."""
    # Mistake first, the note's title under it as the punchline. No date:
    # every note shows its own, and the JSON-LD carries datePublished.
    groups = chapters(notes)
    order = [n for _, ns in groups for n in ns]
    total_en, total_ru = count_words(len(notes))
    toc_items = "".join(
        f'<li><a href="#{c["id"]}"><span data-en="{c["en"]}" data-ru="{c["ru"]}">{c["en"]}</span> <span class="toc__n">{len(ns)}</span></a></li>'
        for c, ns in groups)
    toc = f"""      <nav class="toc" aria-labelledby="toc-title">
        <h2 class="vh" id="toc-title" data-en="Chapters" data-ru="Разделы">Chapters</h2>
        <ul class="toc__list">{toc_items}</ul>
      </nav>"""
    chapter_html = "\n".join(f"""  <section class="ledger-ch" id="{c['id']}" aria-labelledby="ch-{c['id']}">
    <div class="ledger-ch__head">
      <h3 class="reveal" id="ch-{c['id']}"><span data-en="{c['en']}" data-ru="{c['ru']}">{c['en']}</span> <span class="ledger-ch__count" data-en="{count_words(len(ns))[0]}" data-ru="{count_words(len(ns))[1]}">{count_words(len(ns))[0]}</span></h3>
      <p class="ledger-ch__lede reveal" data-en="{c['lede_en']}" data-ru="{c['lede_ru']}">{c['lede_en']}</p>
    </div>
    <ol class="ledger">
{chr(10).join(ledger_row(n, c) for n in ns)}
    </ol>
  </section>""" for c, ns in groups)
    items_ld = ",\n".join(
        f'        {{ "@type": "ListItem", "position": {i + 1}, "url": "{SITE}/notes/{n["slug"]}/", "name": "{n["short_en"]}" }}'
        for i, n in enumerate(order))
    jsonld = f"""{{
  "@context": "https://schema.org",
  "@graph": [
    {{
      "@type": "CollectionPage",
      "@id": "{SITE}/notes/#page",
      "url": "{SITE}/notes/",
      "name": "Notes from the lessons — Igor Shatsev",
      "inLanguage": ["en", "ru"],
      "isPartOf": {{ "@id": "{SITE}/#website" }},
      "about": {{ "@id": "{SITE}/english/#service" }},
      "author": {{ "@id": "{SITE}/#igor" }},
      "mainEntity": {{ "@id": "{SITE}/notes/#list" }},
      "breadcrumb": {{ "@id": "{SITE}/notes/#breadcrumb" }}
    }},
    {{
      "@type": "ItemList",
      "@id": "{SITE}/notes/#list",
      "itemListElement": [
{items_ld}
      ]
    }},
{breadcrumb("/notes/", [("Igor Shatsev", "/"), ("Notes", "/notes/")])},
{PERSON}
  ]
}}"""
    # true only while every note started as a LinkedIn post
    every_post = all(n.get("from_linkedin") for n in notes)
    origin_en = ' <strong class="mark">Each one starts as a post on LinkedIn.</strong>' if every_post else ""
    origin_ru = ' <strong class="mark">Каждая сначала выходит постом в LinkedIn.</strong>' if every_post else ""
    body = f"""<section class="hero hero--page hero--notes" id="hero">
  <p class="eyebrow">
    <a class="eyebrow__home" href="/" data-en="Igor Shatsev" data-ru="Игорь Шацев">Igor Shatsev</a>
    <span class="sep">/</span>
    <span data-en="Notes" data-ru="Заметки">Notes</span>
    <span class="sep">/</span>
    <span data-en="English" data-ru="Английский">English</span>
  </p>
  <h1 class="hero__title">
    <span data-l="en">
      <span class="line"><span class="line__inner">Notes</span></span>
      <span class="line"><span class="line__inner"><em>from the lessons.</em></span></span>
    </span>
    <span data-l="ru">
      <span class="line"><span class="line__inner">Заметки</span></span>
      <span class="line"><span class="line__inner"><em>с занятий.</em></span></span>
    </span>
  </h1>
  <div class="hero__foot page-hero__foot">
    <div class="page-hero__text">
{shelves_nav(every, "english")}
      <p class="stand" data-l="en">The mistakes I hear from Russian-speaking professionals, taken apart one at a time: what goes wrong, why, and what to say instead.{origin_en}</p>
      <p class="stand" data-l="ru">Ошибки, которые я слышу у русскоязычных специалистов. Каждая разобрана отдельно: в чём ошибка, откуда берётся и как правильно.{origin_ru}</p>
{toc}
    </div>
  </div>
  <figure class="vig vig--notebook reveal" aria-hidden="true">{vignettes.notebook()}</figure>
</section>

<!-- The library is the page: no booking ask above it (the masthead, the
     phone bar and the contact section below carry that) and no second
     heading restating the hero. -->
<section class="sec sec--ledger" id="notes" aria-labelledby="notes-title">
  <h2 class="vh" id="notes-title" data-en="All notes" data-ru="Все заметки">All notes</h2>
{chapter_html}
  <!-- No "follow me on LinkedIn" line here (removed 2026-11-27): the
       contact section's channels row, right below, says it ("I write about
       English here"). -->
</section>"""
    page(path="/notes/",
         comment="/notes/: the library of mistakes, one real mistake per note. Not a blog.",
         title_en="Notes on English for Russian speakers — Igor Shatsev",
         title_ru="Заметки об английском для русскоязычных — Игорь Шацев",
         desc_en="The English mistakes Russian speakers make, taken apart one at a time: pronunciation, stress, grammar. Why Russian pulls them in and how it should sound. By Igor Shatsev, English coach.",
         desc_ru="Ошибки русскоязычных в английском, разобранные по одной: произношение, ударение, грамматика. Почему так тянет русский и как должно звучать. Игорь Шацев, преподаватель английского.",
         og_title="Notes from the lessons — Igor Shatsev",
         og_desc="The English mistakes Russian speakers make, taken apart one at a time.",
         og_image="og-notes", og_alt="Notes from the lessons. Igor Shatsev, English coach in Yerevan.",
         og_type="website", jsonld=jsonld,
         body=body,
         contact_lede_en="Tell me where your English lets you down: at work, on calls, in conversation. [[The 30-minute trial lesson is free]]. If we’re a good fit, we agree on a plan, online or in Yerevan.",
         contact_lede_ru="Напишите, где английский вас подводит: на работе, на созвонах, в разговоре. [[Пробное занятие — 30 минут, бесплатно, без обязательств]]. Если подойдём друг другу, составим план, онлайн или в Ереване.",
         tg_en=INDEX_TG_EN, tg_ru=INDEX_TG_RU)


def url_entry(path, lastmod):
    alts = "\n".join(f'    <xhtml:link rel="alternate" hreflang="{h}" href="{SITE}{path}{q}"/>'
                     for h, q in (("en", ""), ("ru", "?lang=ru"), ("x-default", "")))
    return "\n".join(f"""  <url>
    <loc>{SITE}{path}{q}</loc>
    <lastmod>{lastmod}</lastmod>
{alts}
  </url>""" for q in ("", "?lang=ru"))


def build_sitemap(entries):
    """entries: (path, lastmod), in the library's order."""
    p = ROOT / "sitemap.xml"
    xml = p.read_text(encoding="utf-8")
    # drop every notes entry, then write the block again before </urlset>
    xml = re.sub(r"  <url>\s*<loc>https://vitnyrcoach\.com/notes/.*?</url>\n", "", xml, flags=re.S)
    block = "\n".join(url_entry(path, iso) for path, iso in entries)
    xml = xml.replace("</urlset>", block + "\n</urlset>")
    p.write_text(xml, encoding="utf-8")


def build_cards(notes):
    p = ROOT / "assets" / "share" / "share-card.html"
    html = p.read_text(encoding="utf-8")
    start, end = "<!-- notes:cards (tools/notes/build.py) -->", "<!-- /notes:cards -->"
    def longform(n):
        """A long-form note's card: the question and its figure, beside each
        other, with its shelf's facts (data-shelf)."""
        return f"""    <div class="withfig" data-page="note-{n['slug']}" data-shelf="{n['shelf']}">
      <div>
        <p class="headline" data-l="en">{n['card_en']}</p>
        <p class="headline" data-l="ru">{n['card_ru']}</p>
        <p class="spec" data-l="en">{n['card_spec_en']}</p>
        <p class="spec" data-l="ru">{n['card_spec_ru']}</p>
      </div>
      <div class="fig vig">{n['card_figure']()}</div>
    </div>"""
    block = "\n".join(longform(n) if n.get("longform") else f"""    <div data-page="note-{n['slug']}">
      <p class="headline" data-l="en">{n['card_en']}</p>
      <p class="headline" data-l="ru">{n['card_ru']}</p>
      <p class="spec">{n['card_spec']}</p>
    </div>""" for n in notes)
    i, j = html.index(start) + len(start), html.index(end)
    p.write_text(html[:i] + "\n" + block + "\n    " + html[j:], encoding="utf-8")


# The notes strip: the newest notes as a sideways row of cards on the home
# and English pages (2026-11-30), between these markers, so a new note shows
# there on the next run. Each page keeps its own heading. A note the page
# already links to from a specimen is skipped (2026-12-15: the English strip
# opened on "I am agree", straight under the "I am agree" specimen and its
# "Read the full note").
STRIP_START, STRIP_END = "<!-- notes:strip (tools/notes/build.py) -->", "<!-- /notes:strip -->"
STRIP_PAGES = {   # page: (shelf or None for every shelf, the head's link, heading en, ru)
    "index.html": (None, "/notes/", "Notes from the lessons", "Заметки с занятий"),
    "english/index.html": ("english", "/notes/", "More mistakes: notes from the lessons", "Ещё ошибки: заметки с занятий"),
    "chess/index.html": ("chess", "/notes/chess/", "Notes from the board", "Заметки за доской"),
    "climbing/index.html": ("climbing", "/notes/climbing/", "Notes from the wall", "Заметки с тренировок"),
}
STRIP_COUNT = 3

# The English page shows a wall instead of cards (2026-12-24): thirteen
# mistakes from the notes, struck and corrected in one line (each note's
# `wall`), the last brick the way to all of them. The order is set by hand.
# style.css sets the type so that these phrases, in this order, fill five
# full lines (3, 2, 3, 3, 2 and the last brick) at every width from 720px, in
# both languages; a phone shows the first eight. A new note doesn't join by
# itself: change a phrase and the lines have to be fitted again
# (tests/test_notes.py checks them).
WALL = ["angry", "upper-higher", "cook",
        "fun-funny", "manage",
        "drunk", "chief-chef", "hear",
        "theme-topic", "actual", "third-s",
        "percent", "will-be"]
WALL_PAGE = "english/index.html"


def ru_count(n, one, few, many):
    """20 заметок, 21 заметка, 22 заметки."""
    if n % 10 == 1 and n % 100 != 11:
        return f"{n} {one}"
    if 2 <= n % 10 <= 4 and not 12 <= n % 100 <= 14:
        return f"{n} {few}"
    return f"{n} {many}"


def strip_card(n):
    if n.get("longform"):
        m_en, m_ru = minutes(n)
        return f"""    <li>
      <a class="nstrip__card nstrip__card--essay" href="/notes/{n['slug']}/">
        <span class="ledger__kind" data-en="{n['kind_en']}" data-ru="{n['kind_ru']}">{n['kind_en']}</span>
        <span class="nstrip__essay" data-en="{n['title_en']}" data-ru="{n['title_ru']}">{n['title_en']}</span>
        <span class="ledger__title" data-en="{n['sub_en']}" data-ru="{n['sub_ru']}">{n['sub_en']}</span>
        <span class="ledger__count" data-en="{m_en}" data-ru="{m_ru}">{m_en}</span>
      </a>
    </li>"""
    return f"""    <li>
      <a class="nstrip__card" href="/notes/{n['slug']}/">
        <span class="ledger__kind" data-en="{n['kind_en']}" data-ru="{n['kind_ru']}">{n['kind_en']}</span>
        <span class="ledger__spec">{ledger_spec(n)}</span>
        <span class="ledger__title" data-en="{n['title_en']}" data-ru="{n['title_ru']}">{n['title_en']}</span>
      </a>
    </li>"""


def strip_pick(notes, sid):
    """A shelf's strip shows its newest notes. Home's shows the newest of
    each shelf (2026-12-16): three climbing and chess notes in a row had
    pushed English, which leads the site, off the home page."""
    if sid is None:
        heads = {}
        for n in notes:
            heads.setdefault(n["shelf"], n)
        first = [n for n in notes if heads[n["shelf"]] is n]
        rest = [n for n in notes if heads[n["shelf"]] is not n]
        notes = (first + rest)[:STRIP_COUNT]
    return notes[:STRIP_COUNT]


def strip_block(notes, head_en, head_ru, href="/notes/", skip=(), sid=None):
    total = len(notes)
    count_en = f"{total} note" + ("" if total == 1 else "s")
    count_ru = ru_count(total, "заметка", "заметки", "заметок")
    echo = ARROW.replace("<svg ", '<svg class="proof__arrow--echo" ', 1)
    cards = "\n".join(strip_card(n) for n in strip_pick([n for n in notes if n["slug"] not in skip], sid))
    return f"""<div class="nstrip reveal">
  <a class="proof__link nstrip__head" href="{href}">
    <span class="nstrip__text">
      <span class="proof__text" data-en="{head_en}" data-ru="{head_ru}">{head_en}</span>
      <span class="nstrip__count" data-en="{count_en}" data-ru="{count_ru}">{count_en}</span>
    </span>
    <span class="proof__arrow" aria-hidden="true">{ARROW}{echo}</span>
  </a>
  <ol class="nstrip__row">
{cards}
  </ol>
</div>"""


def wall_brick(n):
    """One mistake on the wall. The eye gets one line with both words in it;
    a screen reader gets the two sentences, labelled as on the cards."""
    def said(gone):
        text = re.sub(rf"<{gone}\b.*?</{gone}>", "", n["wall"])
        return re.sub(r"\s+(?=[?.,]|$)", "", re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", text))).strip()
    wrong, right = said("ins"), said("del")
    stop = "" if wrong[-1] in "?.!" else "."
    return (f'<li><a class="wall__brick" href="/notes/{n["slug"]}/">'
            f'<span class="vh"><span data-en="Incorrect: " data-ru="Неверно: ">Incorrect: </span><span lang="en">{wrong}{stop}</span> '
            f'<span data-en="Correct: " data-ru="Верно: ">Correct: </span><span lang="en">{right}</span></span>'
            f'<span lang="en" aria-hidden="true">{n["wall"]}</span></a></li>')


def wall_block(notes, head_en, head_ru, href, linked):
    by_slug = {n["slug"]: n for n in notes}
    shown = [s for s in WALL if s in linked]
    assert not shown, f"on the wall and already linked higher up the page: {shown}"
    total = len(notes)
    # the number after a colon: «все 31 заметка» is wrong, and so is every count ending in 1
    all_en, all_ru = f"all {total} notes", f"все заметки: {total}"
    bricks = "\n".join("    " + wall_brick(by_slug[s]) for s in WALL)
    return f"""<div class="nstrip nstrip--wall reveal">
  <h3 class="wall__title" data-en="{head_en}" data-ru="{head_ru}">{head_en}</h3>
  <p class="wall__hint" data-en="Tap one to see why it’s wrong." data-ru="Нажмите на ошибку — объясню, в чём дело.">Tap one to see why it’s wrong.</p>
  <ul class="wall">
{bricks}
    <li class="wall__all"><a class="wall__brick" href="{href}"><span data-en="{all_en}" data-ru="{all_ru}">{all_en}</span> {ARROW}</a></li>
  </ul>
</div>"""


def build_strips(notes):
    for rel, (sid, href, head_en, head_ru) in STRIP_PAGES.items():
        p = ROOT / rel
        html = p.read_text(encoding="utf-8")
        i, j = html.index(STRIP_START) + len(STRIP_START), html.index(STRIP_END)
        own = notes if sid is None else shelf_notes(notes, sid)
        linked = set(re.findall(r'href="/notes/([a-z0-9-]+)/"', html[:i] + html[j:]))
        # never down to fewer cards than the row holds
        skip = linked if len([n for n in own if n["slug"] not in linked]) >= STRIP_COUNT else ()
        made = (wall_block(own, head_en, head_ru, href, linked) if rel == WALL_PAGE
                else strip_block(own, head_en, head_ru, href, skip, sid))
        block = "\n".join("  " + line if line else line for line in made.split("\n"))
        p.write_text(html[:i] + "\n" + block + "\n  " + html[j:], encoding="utf-8")


def cover(n):
    """The note's teaser drawing, covers/<slug>.svg, inlined so it takes the
    theme's colours. A chess note shows its own position instead, the half of
    the board it draws as `thumb`. A note without either keeps the plain row."""
    f = ROOT / "tools" / "notes" / "covers" / f"{n['slug']}.svg"
    if f.exists():
        return f.read_text(encoding="utf-8").strip()
    return f'<span class="vig ledger__board">{n["thumb"]()}</span>' if n["shelf"] == "chess" else ""


def essay_row(n):
    m_en, m_ru = minutes(n)
    art = cover(n)
    pic = f'\n          <span class="ledger__cover" aria-hidden="true">{art}</span>' if art else ""
    return f"""      <li class="ledger__item reveal">
        <a class="ledger__link{' ledger__link--cover' if art else ''}" href="/notes/{n['slug']}/">
          <span class="ledger__main">
            <span class="nstrip__essay" data-en="{n['title_en']}" data-ru="{n['title_ru']}">{n['title_en']}</span>
            <span class="ledger__title" data-en="{n['sub_en']}" data-ru="{n['sub_ru']}">{n['sub_en']}</span>
          </span>
          <span class="ledger__meta"><span class="ledger__count" data-en="{m_en}" data-ru="{m_ru}">{m_en}</span></span>{pic}
          <span class="ledger__arrow" aria-hidden="true">{ARROW}</span>
        </a>
      </li>"""


def build_shelf(every, sid):
    """A shelf other than English: /notes/<shelf>/. One note shows as a
    feature (the plate, the title, a way in); from two on, the same ruled
    rows as the English shelf, without chapters."""
    sh = SHELF[sid]
    notes = shelf_notes(every, sid)
    if not notes:
        return []
    if len(notes) == 1:
        n = notes[0]
        m_en, m_ru = minutes(n)
        listing = f"""  <a class="feature reveal" href="/notes/{n['slug']}/">
    <span class="feature__plate{'' if isinstance(n['thumb'], str) else ' vig'}">{plate_pic(n['slug'], n['thumb']) if isinstance(n['thumb'], str) else n['thumb']()}</span>
    <span class="feature__text">
      <span class="ledger__count" data-en="{m_en}" data-ru="{m_ru}">{m_en}</span>
      <span class="feature__title" data-en="{n['title_en']}" data-ru="{n['title_ru']}">{n['title_en']}</span>
      <span class="feature__sub" data-en="{n['sub_en']}" data-ru="{n['sub_ru']}">{n['sub_en']}</span>
      <span class="feature__more"><span data-en="Read the note" data-ru="Читать заметку">Read the note</span>{ARROW}</span>
    </span>
  </a>"""
    else:
        listing = '  <ol class="ledger">\n' + "\n".join(essay_row(n) for n in notes) + "\n  </ol>"
    path = sh["path"]
    jsonld = f"""{{
  "@context": "https://schema.org",
  "@graph": [
    {{
      "@type": "CollectionPage",
      "@id": "{SITE}{path}#page",
      "url": "{SITE}{path}",
      "name": "{sh['name']} — Igor Shatsev",
      "inLanguage": ["en", "ru"],
      "isPartOf": {{ "@id": "{SITE}/#website" }},
      "about": {{ "@id": "{SITE}/{sid}/#service" }},
      "author": {{ "@id": "{SITE}/#igor" }},
      "breadcrumb": {{ "@id": "{SITE}{path}#breadcrumb" }}
    }},
{breadcrumb(path, [("Igor Shatsev", "/"), ("Notes", "/notes/"), (sh["en"], path)])},
{PERSON}
  ]
}}"""
    # the shelf's own engraving, in the notebook's slot (its layout is .vig--notebook's)
    plate = (f'  <figure class="vig vig--notebook {sh["plate"][0]} reveal" aria-hidden="true">'
             f'{sh["plate"][1]()}</figure>')
    body = f"""<section class="hero hero--page hero--notes hero--shelf" id="hero">
  <p class="eyebrow">
    <a class="eyebrow__home" href="/" data-en="Igor Shatsev" data-ru="Игорь Шацев">Igor Shatsev</a>
    <span class="sep">/</span>
    <a class="eyebrow__home" href="/notes/" data-en="Notes" data-ru="Заметки">Notes</a>
    <span class="sep">/</span>
    <span data-en="{sh['en']}" data-ru="{sh['ru']}">{sh['en']}</span>
  </p>
  <h1 class="hero__title">
    <span data-l="en">
{hero_lines(sh["h1_en"])}
    </span>
    <span data-l="ru">
{hero_lines(sh["h1_ru"])}
    </span>
  </h1>
  <div class="hero__foot page-hero__foot">
    <div class="page-hero__text">
{shelves_nav(every, sid)}
      <!-- DRAFT for Igor: the shelf's intro -->
      <p class="stand" data-l="en">{sh["stand_en"]}</p>
      <p class="stand" data-l="ru">{sh["stand_ru"]}</p>
    </div>
  </div>
{plate}
</section>

<section class="sec sec--ledger sec--shelf" id="notes" aria-labelledby="notes-title">
  <h2 class="vh" id="notes-title" data-en="{sh["all_en"]}" data-ru="{sh["all_ru"]}">{sh["all_en"]}</h2>
{listing}
</section>"""
    page(path=path,
         comment=f"{path}: the {sid} shelf of the notes library.",
         title_en=sh["title_en"], title_ru=sh["title_ru"],
         desc_en=sh["desc_en"], desc_ru=sh["desc_ru"],
         og_title=f"{sh['name']} — Igor Shatsev", og_desc=sh["og_desc"],
         og_image=f"og-{sid}", og_alt=sh["og_alt"],
         og_type="website", jsonld=jsonld, body=body,
         contact_lede_en=None, contact_lede_ru=None,
         tg_en=sh["tg_en"], tg_ru=sh["tg_ru"], frame=sid)
    return [(path, max(n["iso"] for n in notes))] + [(f"/notes/{n['slug']}/", n["iso"]) for n in notes]


def main():
    notes = load()
    for sh in SHELVES:
        group = shelf_notes(notes, sh["id"])
        for i, note in enumerate(group):
            wrapped = i == len(group) - 1 and len(group) > 1
            nxt = group[(i + 1) % len(group)] if len(group) > 1 else None
            if note.get("longform"):
                build_longform(note, nxt)
            else:
                build_note(note, nxt, wrapped)
    english = shelf_notes(notes, "english")
    build_index(english, notes)
    entries = [("/notes/", max(n["iso"] for n in english))] + [
        (f"/notes/{n['slug']}/", n["iso"]) for _, ns in chapters(english) for n in ns]   # in the index's order
    for sh in SHELVES[1:]:
        entries += build_shelf(notes, sh["id"])
    build_sitemap(entries)
    build_cards([n for n in notes if "card_en" in n])
    build_strips(notes)
    print("built", len(notes), "notes:", ", ".join(n["slug"] for n in notes))


if __name__ == "__main__":
    sys.exit(main())
