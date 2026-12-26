"""/notes/perspective/: Igor's LinkedIn post on perspective (December 2026).
The post and the brief are in reference/linkedin-posts/perspective.md. The
post is in Russian, so all the English is a DRAFT for Igor (SITE-PLAN.md
NQ45). English first, at his word (2026-12-26): every Russian field holds
SOON until he asks for the Russian, and the note isn't merged before that.

His: the five swaps, the three meanings with their examples, "I have some
perspectives", promising as the one word to remember. The note's: a promising
idea, a dead-end job, down the line, prospective, the pro- hint, the test.
"""
from lib import both, ear_test, head2, hit, ladder, pull, register, section, strong, tg

D = lambda w: f'<del class="mark--specimen">{w}</del>'
I = lambda w: f'<ins class="mark--target">{w}</ins>'
CUT = lambda w: f'<span class="ear__cut">{w}</span>'
RU = lambda s: f'<span lang="ru">{s}</span>'

SOON = "По-русски — скоро"   # PLACEHOLDER: the Russian text (NQ45)

PHRASES = [
    (RU(hit("Перспективный разработчик", "Перспективный")), f"a {I('promising')} developer"),
    (RU(hit("Перспективный проект", "Перспективный")), f"a {I('promising')} project"),
    (RU(hit("Перспективная идея", "Перспективная")), f"a {I('promising')} idea"),
    (RU(hit("Перспективная работа", "Перспективная")), f"a job with {I('good prospects')}"),
    (RU(hit("У меня есть перспективы.", "перспективы")), f"I have {I('good prospects')}."),
    (RU(hit("Работа без перспектив", "без перспектив")), f"a {I('dead-end')} job"),
    (RU(hit("В перспективе это окупится.", "В перспективе")), f"It’ll pay off {I('in the long run')}."),
]

# Five wrong, three right, one of the right ones with prospective.
TEST = [
    (f"He’s a {CUT('perspective')} developer.", False, "«перспективный разработчик»", "«перспективный разработчик»",
     f"He’s a {I('promising')} developer."),
    ("From my perspective, it’s a bad idea.", True, "", "", ""),
    (f"I have some {CUT('perspectives')} at this company.", False, "«у меня есть перспективы»", "«у меня есть перспективы»",
     f"I have {I('good prospects')} at this company."),
    (f"{CUT('In perspective')}, it’ll save us money.", False, "«в перспективе»", "«в перспективе»",
     f"{I('In the long run')}, it’ll save us money."),
    ("It’s one failed interview. Keep it in perspective.", True, "", "", ""),
    (f"This job has no {CUT('perspectives')}.", False, "«нет перспектив»", "«нет перспектив»",
     f"This job has no {I('prospects')}."),
    ("I’ve got a call with a prospective client.", True, "", "", ""),
    (f"It’s a really {CUT('perspective')} project.", False, "«перспективный проект»", "«перспективный проект»",
     f"It’s a really {I('promising')} project."),
]

FIGURE = ladder([
    ("Это перспективная работа.", "ru", "in Russian", SOON),
    (f"It’s a {D('perspective')} job.", "en", "you say", SOON),
    ("It’s a point-of-view job.", "en", "they hear", SOON),
    (f"It’s a job with {I('good prospects')}.", "en", "say instead", SOON),
], "Fig. 1. {{Perspective}} is how you see things. {{Prospects}} are what’s ahead.", SOON, "fig-perspective")

MSG_EN = "Hi! I took the test in your note about “perspective”: {n}/{t}. I’d like a free trial English lesson."
MSG_RU = "Здравствуйте! Мой результат в тесте из заметки про «perspective»: {n}/{t}. Хочу записаться на бесплатное пробное занятие по английскому."


def cite(kind, en):
    return strong(f'  <p class="note-cite note-cite--{kind} reveal"><span data-l="en">{en}</span><span data-l="ru">{SOON}</span></p>')


def body(note):
    words = section("words", "\n".join([
        head2("If you learn one word, make it promising.", SOON + ".",
              "{{Promising}} works for people, projects and ideas. [[For a job, or for your own future, talk about {{prospects}}]].",
              SOON),
        register("Seven phrases with перспектива, and what English says", SOON,
                 [("In Russian", "По-русски"), ("In English", "По-английски")],
                 [[ru, ("register__w", en)] for ru, en in PHRASES], cls=" register--pairs"),
        cite("but", "{{In the long run}} is about how things turn out in the end. If в перспективе just means “some day”, say {{down the line}}: {{We’d like to open an office down the line}}."),
        cite("also", "Your spellchecker may offer {{prospective}}. It means “possible, future”: {{a prospective client}} hasn’t signed yet. So {{a prospective job}} is one you might get, and it could still be a bad one."),
    ]))
    why = section("why", "\n".join([
        head2("One word in Russian, two in English.", SOON + ".",
              "Перспектива is the depth in a drawing and also the future ahead of you. English splits them: {{perspective}} for the drawing and for how you see things, {{prospects}} for the future. [[So “I have some perspectives” tells a native speaker you have several points of view]]. Here’s where {{perspective}} is the right word:",
              SOON),
        pull([
            ("точка зрения", "From my perspective, it’s a bad idea.", "how you see it"),
            ("трезвый взгляд", "It’s one failed interview. Keep it in perspective.", "how big it really is"),
            ("в\u00a0рисунке", "The perspective in this drawing is off.", "перспектива in Russian too"),
        ]),
        cite("also", "To keep them apart, look at how the word starts. {{Pro-}} is Latin for “forward”, and the three words here about the future all have it: {{prospects}}, {{promising}}, {{prospective}}."),
    ]))
    test = section("practice", "\n".join([
        head2("Which would a native speaker say?", "Какие фразы сказал бы носитель?",
              "Pick every sentence that sounds right to you, then check. [[Perspective isn’t always wrong here]].",
              SOON),
        "  <!-- DRAFT for Igor (SITE-PLAN.md NQ45): the test sentences. -->",
        ear_test(TEST, MSG_EN, MSG_RU, tg(note["tg_en"])),
    ]), cls=" sec--ear")
    return "\n\n".join([words, why, test])


NOTE = dict(
    slug="perspective",
    iso="2026-12-26",
    date_short_en="Dec 2026", date_short_ru="декабрь 2026",
    date_long_en="26 December 2026", date_long_ru="26 декабря 2026",
    from_linkedin=True,   # the post's own link and date: NQ45
    kind_en="Vocabulary", kind_ru="Лексика",
    count_en="perspective · 7 phrases · a test", count_ru="perspective · 7 фраз · тест",
    title_en="Perspective has no prospects.", title_ru=SOON + ".",
    short_en="Perspective has no prospects", short_ru=SOON,
    ledger_spec=f'a {D("perspective")} project <span class="ledger__to" aria-hidden="true">→</span> a {I("promising")} project',
    card_en="Perspective <em>has no prospects.</em>", card_ru="По-русски <em>скоро.</em>",
    card_spec='a <span class="x">perspective</span> project<span class="to">→</span>a <span class="ok">promising</span> project',
    h1_en=["Perspective", "has no prospects."], h1_ru=["По-русски —", "скоро."],
    stand_en="“It’s a perspective job.” I hear this a lot, and it does look like перспективный. [[But {{perspective}} is about how you see things. When you mean the future, say {{promising}} or {{good prospects}}.]]",
    stand_ru=SOON + ".",
    figure=FIGURE,
    comment="/notes/perspective/: Igor's LinkedIn post on perspective, set as a note. The English is a translation, a draft for Igor to confirm; the Russian isn't written yet.",
    title="“Perspective job”? How to say перспективный in English — Igor Shatsev",
    title_ru_head="Perspective: по-русски — скоро — Игорь Шацев",
    desc_en="“A perspective job” sounds like a job about points of view. For перспективный, English says promising or with good prospects. Seven phrases, the three real meanings of perspective, and a quick test.",
    desc_ru=SOON + ": заметка про perspective, promising и prospects.",
    og_title="Perspective has no prospects: how to say перспективный — Igor Shatsev",
    og_desc="Perspective is a point of view. For перспективный, English says promising or with good prospects. Seven phrases and a test.",
    og_alt="Perspective has no prospects. A note by Igor Shatsev on the word perspective.",
    ld_headline="Perspective has no prospects: how to say перспективный in English",
    contact_lede_en="Words like this sound so right that you never think to look them up. In the trial lesson I’ll tell you which ones you use. [[It’s 30 minutes, and it’s free]]. If we’re a good fit, we agree on a plan, online or in Yerevan.",
    contact_lede_ru=SOON + ". [[Это 30 минут, бесплатно, без обязательств]]. Если подойдём друг другу, составим план, онлайн или в Ереване.",
    tg_en="Hi! I came from your note about “perspective”. I’d like to book a free trial English lesson.",
    tg_ru="Здравствуйте! Я с вашей заметки про «perspective». Хочу записаться на бесплатное занятие по английскому.",
    body=body,
)
