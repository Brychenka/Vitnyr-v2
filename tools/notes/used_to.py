"""/notes/used-to/: Igor's LinkedIn post and cover on used to and used
(17 September 2026, read from LinkedIn analytics on 2026-11-28; the text and
the cover are in reference/linkedin-posts/BACKLOG.md #25). The Russian is
his post, lightly cleaned (вы); the English is a translation, a DRAFT for
Igor. What was written for the note is marked DRAFT below (SITE-PLAN.md
NQ25).

Planned before building (reference/linkedin-posts/REVIEW.md): dev / deaf's
shape. The hero is the post's rule as a two-row ladder with IPA; 01 is six
pairs, hiss and buzz; 02 is assimilation, with Russian's own; practice is
two columns to say out loud.
"""
from lib import head2, ipa, ladder, practice_pair, pull, register, section

D = lambda w: f'<del class="mark--specimen">{w}</del>'
I = lambda w: f'<ins class="mark--target">{w}</ins>'

# DRAFT for Igor (NQ25): the pairs. The post gives used a laptop and used
# this method; "both meanings" is read as used to (раньше) and be used to
# (привык).
PAIRS = [
    ("I <b>used to</b> live there.", "раньше жил", "I <b>used</b> the app.", "воспользовался приложением"),
    ("She <b>used to</b> smoke.", "раньше курила", "She <b>used</b> my laptop.", "пользовалась моим ноутбуком"),
    ("It <b>used to</b> be free.", "раньше было бесплатно", "We <b>used</b> the free plan.", "пользовались бесплатным тарифом"),
    ("I’m <b>used to</b> it.", "привык", "It’s <b>used</b> a lot.", "часто используется"),
    ("He’s <b>used to</b> working late.", "привык работать допоздна", "He <b>used</b> a VPN.", "пользовался VPN"),
    ("Did you <b>use to</b> play?", "раньше играли?", "Did you <b>use</b> it?", "вы этим пользовались?"),
]

# DRAFT for Igor (NQ25): not from the post. None repeats the table, and the
# passive trap stays in the footnote, out of the drill (cold review).
HISS = [
    "I <b>used to</b> work in a bank.",
    "We <b>used to</b> meet on Fridays.",
    "I’m <b>used to</b> early calls.",
    "She isn’t <b>used to</b> the new office yet.",
    "Did you <b>use to</b> code in Java?",
    "It <b>used to</b> take an hour.",
]
BUZZ = [
    "I <b>used</b> a template.",
    "We <b>used</b> Zoom yesterday.",
    "Who <b>used</b> my mug?",
    "Have you <b>used</b> Figma before?",
    "She <b>used</b> the old version.",
    "They <b>used</b> my slides.",
]

FIGURE = ladder([
    # DRAFT: the first sentence, and the first row (the z said as spelt,
    # the house figure's mistake). The last sentence is the post's.
    ("I used to work. " + ipa(f"/ˈjuː{D('z')}d tə/"), "en", "by the spelling", "по написанию"),
    ("I used to work. " + ipa(f"/ˈjuː{I('s')} tə/"), "en", "hisses · used to", "шипит · раньше"),
    (f"I used a laptop. {ipa('/juːzd/')}", "en", "buzzes · used", "звенит · использовал"),
], "Fig. 1. A hiss means used to, a buzz means used.",
   # The post's last line.
   "Рис. 1. Шипит — раньше. Звенит — использовал.", "fig-used-to")


def cell(phrase, ru):
    """A phrase and its meaning in Russian, as on dev / deaf."""
    return f'{phrase}<br><span class="pull__ipa" lang="ru">{ru}</span>'


def body(note):
    words = section("words", "\n".join([
        # The post's middle paragraphs.
        head2("A hiss or a buzz.", "Шипит или звенит.",
              "Used to is said with a voiceless s, " + ipa("/ˈjuːs tə/") + ", and so is be used to: [[the used to in I used to and in I’m used to sounds the same]]. Used as an ordinary verb keeps its voiced z: use " + ipa("/juːz/") + ", used " + ipa("/juːzd/") + ".",
              "Used to произносится с глухим s, «юстə», " + ipa("/ˈjuːs tə/") + ", и be used to тоже: [[used to в I used to и в I’m used to звучит одинаково]]. А used как обычный глагол сохраняет звонкий z, «юзд»: use " + ipa("/juːz/") + ", used " + ipa("/juːzd/") + "."),
        register("Six pairs: used to and used", "Шесть пар: used to и used",
                 [("Hisses: s", "Шипит: s"), ("Buzzes: z", "Звенит: z")],
                 [[cell(a, b), ("register__w", cell(c, d))] for a, b, c, d in PAIRS], cls=" register--pairs"),
        # 2026-12-24: why working, and not work, has its own note.
        '  <p class="note-cite note-cite--also reveal"><span data-l="en">Be used to takes working, not work. <a class="note-source__link" href="/notes/look-forward-to/">Here’s why</a>.</span>'
        '<span data-l="ru">После be used to нужно working, а не work. <a class="note-source__link" href="/notes/look-forward-to/">Почему так</a>?</span></p>',
    ]))
    why = section("why", "\n".join([
        # The post's "why". DRAFT for Igor: сказка, and the three rows.
        head2("The t does it.", "Всё дело в t.",
              "In used to, the d of used merges into the t of to, and the z once devoiced before that voiceless t. That’s assimilation, and Russian has it too: in {{сказка}} the з before к is said as с. In used to the s stuck, so it hisses even when the to fades. Where used is just the verb, even with a to after it, the z keeps its voice. [[In fast speech the to can blur or vanish, but the s stays.]]",
              "В used to d из used сливается с t из to, и z когда-то оглушился перед этим глухим t. Это ассимиляция, и в русском она тоже есть: в слове {{сказка}} з перед к звучит как с. В used to глухой s закрепился и остаётся, даже когда to почти не слышно. А где used — просто глагол, даже если за ним идёт to, z остаётся звонким. [[В беглой речи to легко смазывается или пропадает совсем, а s остаётся.]]"),
        pull([
            ("раньше", "used to", ipa("/ˈjuːs tə/")),
            ("привык", "be used to", ipa("/ˈjuːs tə/")),
            ("использовал", "used", ipa("/juːzd/")),
        ]),
        # DRAFT for Igor (NQ25): not in the post.
        '  <p class="note-cite note-cite--but reveal"><span data-l="en">One trap: in the passive, was used to plus a verb means “was used in order to”, and the z stays voiced. The key was used to open the safe, /juːzd/.</span>'
        '<span data-l="ru">Одна ловушка: в пассиве was used to + глагол значит «был использован, чтобы», и z остаётся звонким. The key was used to open the safe — /juːzd/.</span></p>',
    ]))
    say = section("practice", "\n".join([
        head2("Say it out loud.", "Скажите вслух.",
              "Left column: hiss the s and keep the to short and unstressed. Right column: let the z buzz into a light d.",
              "Левая колонка: s пусть шипит, to — коротко, без ударения. Правая: z звенит и переходит в лёгкое d."),
        "  <!-- DRAFT for Igor (SITE-PLAN.md NQ25): these twelve sentences are not from the post. -->",
        practice_pair(("It hisses", "Шипит", "used to, be used to", "раньше, привык", HISS),
                      ("It buzzes", "Звенит", "use, used: the verb", "use, used — глагол", BUZZ)),
    ]))
    return "\n\n".join([words, why, say])


NOTE = dict(
    slug="used-to",
    iso="2026-09-17",
    date_short_en="Sep 2026", date_short_ru="сентябрь 2026",
    date_long_en="17 September 2026", date_long_ru="17 сентября 2026",
    linkedin="https://www.linkedin.com/feed/update/urn:li:activity:7506317340591108096/",
    from_linkedin=True,
    kind_en="Pronunciation", kind_ru="Произношение",
    count_en="used to · 6 pairs", count_ru="used to · 6 пар",
    title_en="Listen for the s.", title_ru="Слушайте звук s.",
    short_en="Listen for the s", short_ru="Слушайте звук s",
    ledger_spec=f'/ˈjuː{D("z")}d tə/ <span class="ledger__to" aria-hidden="true">→</span> /ˈjuː{I("s")} tə/',
    card_en="Listen <em>for the s.</em>", card_ru="Слушайте <em>звук s.</em>",
    card_spec='/ˈjuː<span class="x">z</span>d tə/<span class="to">→</span>/ˈjuː<span class="ok">s</span> tə/',
    # DRAFT, from the post's advice («слушайте s»).
    h1_en=["Listen", "for the s."], h1_ru=["Слушайте", "звук s."],
    # The post's first paragraph, then its cue. The English is a DRAFT.
    stand_en="A student recently asked me how to tell used to (раньше) from used (использовал). Used meaning “made use of” usually has no to after it, but you can’t rely on hearing the to: in fast speech it’s easy to miss. [[Listen for the s instead: in used to it hisses, in used it buzzes.]]",
    stand_ru="Недавно ученик спросил, как отличить used to («раньше») от used («использовал»). После «использовал» to обычно не бывает, но полагаться на to нельзя: в беглой речи его легко не услышать. [[Слушайте s: в used to он шипит, в used звенит.]]",
    figure=FIGURE,
    comment="/notes/used-to/: Igor's LinkedIn post on hearing used to and used, set as a note. The Russian is his post, lightly cleaned; the English is a translation, a draft for Igor to confirm.",
    title="Used to or used? How to hear the difference — Igor Shatsev",
    title_ru_head="Used to и used: как отличить на слух — Игорь Шацев",
    desc_en="In fast speech the to in used to is easy to miss. Listen for the s: used to hisses (/ˈjuːs tə/), the verb used buzzes (/juːzd/). Six pairs, why it happens, and sentences to say out loud.",
    desc_ru="Как на слух отличить used to («раньше») от used («использовал»): в used to s глухой, «юстə», а в used z звонкий, «юзд». Шесть пар, откуда берётся разница, и фразы для тренировки вслух.",
    og_title="Listen for the s: used to vs used — Igor Shatsev",
    og_desc="Used to hisses, used buzzes. Six pairs and sentences to say out loud.",
    og_alt="Listen for the s. A note by Igor Shatsev on used to and used.",
    ld_headline="Listen for the s: how to hear used to and used",
    # DRAFT for Igor.
    contact_lede_en="Cues like this one are what make fast speech easier to follow, and textbooks rarely teach them. In the trial lesson I’ll show you a few more. [[It’s 30 minutes, and it’s free]]. If we’re a good fit, we agree on a plan, online or in Yerevan.",
    contact_lede_ru="Такие подсказки помогают понимать быструю речь, а в учебниках о них почти не пишут. На пробном занятии покажу ещё несколько. [[Это 30 минут, бесплатно, без обязательств]]. Если подойдём друг другу, составим план, онлайн или в Ереване.",
    tg_en="Hi! I came from your note about “used to”. I'd like to book a free trial English lesson.",
    tg_ru="Здравствуйте! Я с вашей заметки про «used to». Хочу записаться на бесплатное пробное занятие по английскому.",
    body=body,
)
