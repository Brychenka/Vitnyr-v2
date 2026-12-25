"""/notes/angry/: Igor's LinkedIn post and four-page carousel "Angry on???"
(13 August 2026, read from LinkedIn analytics on 2026-11-29; the text and
the slides are in reference/linkedin-posts/BACKLOG.md #33, the slides
renamed into page order on 2026-12-01). The Russian standfirst is his
post, lightly cleaned; the English is a translation. The slides are in
English, so the Russian for their lines is new. Everything written for the
note is a DRAFT for Igor (SITE-PLAN.md NQ32).

Planned before building (reference/linkedin-posts/REVIEW.md): hear's
ladder hero (you mean / you say / say), page 3's six sentences plus page
4's test sentence in the table, page 2's НА = ON in the why, page 1's and
page 4's sentences in the ear test.
"""
from lib import both, ear_test, head2, hit, ladder, pull, register, section, tg

D = lambda w: f'<del class="mark--specimen">{w}</del>'
I = lambda w: f'<ins class="mark--target">{w}</ins>'
RU = lambda s: f'<span lang="ru">{s}</span>'
CUT = lambda w: f'<span class="ear__cut">{w}</span>'
H = lambda w: hit(w, w)

# Page 3's six sentences, page 4's team question, and one more (DRAFT). The
# Russian for each is new.
PHRASES = [
    (RU(f"Ты {H('на меня')} злишься?"), f"Are you angry {I('with')} me?"),
    (RU(f"Она злилась {H('на')} своего менеджера."), f"She was angry {I('with')} her manager."),
    (RU(f"Не злись {H('на')} него."), f"Don’t be angry {I('with')} him."),
    (RU(f"Я злюсь {H('на')} себя."), f"I’m angry {I('with')} myself."),
    (RU(f"Он злится {H('на')} задержку рейса."), f"He’s angry {I('about')} the flight delay."),
    (RU(f"Они злятся {H('на')} это решение."), f"They’re angry {I('at')} the decision."),
    (RU(f"Я злюсь {H('на')} то, что случилось."), f"I’m angry {I('about')} what happened."),
    (RU(f"Команда злится {H('на')} новые правила?"), f"Is the team angry {I('about')} the new policy?"),
]

# Which would a native speaker say? Five wrong, three right. Page 1's and
# page 4's sentences, page 3's right ones, two more (DRAFT).
TEST = [
    (f"Are you angry {CUT('on')} me?", False, "«злишься на меня»", "«злишься на меня»",
     f"Are you angry {I('with')} me?"),
    ("My sister is still angry with me for forgetting her birthday.", True, "", "", ""),
    (f"Is the team angry {CUT('on')} the new policy?", False, "«злится на новые правила»", "«злится на новые правила»",
     f"Is the team angry {I('about')} the new policy?"),
    (f"She’s still angry {CUT('on')} her manager.", False, "«злится на менеджера»", "«злится на менеджера»",
     f"She’s still angry {I('with')} her manager."),
    ("Everyone was angry about the price increase.", True, "", "", ""),
    (f"Please don’t be angry {CUT('on')} me!", False, "«не злись на меня»", "«не злись на меня»",
     f"Please don’t be angry {I('with')} me!"),
    (f"I was angry {CUT('on')} myself for missing the deadline.", False, "«злился на себя»", "«злился на себя»",
     f"I was angry {I('with')} myself for missing the deadline."),
    ("Are you angry with us?", True, "", "", ""),
]

FIGURE = ladder([
    ("Ты на меня злишься?", "ru", "you mean", "вы имеете в виду"),
    (f"Are you angry {D('on')} me?", "en", "you say", "вы говорите"),
    (f"Are you angry {I('with')} me?", "en", "say", "скажите"),
], "Fig. 1. Russian злиться на, word for word, gives angry on. English says angry with a person.",
   "Рис. 1. «Злиться на» дословно даёт angry on. По-английски на человека злятся with.", "fig-angry")

MSG_EN = "Hi! I took the test in your note about “angry”: {n}/{t}. I’d like a free trial English lesson."
MSG_RU = "Здравствуйте! Мой результат в тесте из заметки про «angry»: {n}/{t}. Хочу записаться на бесплатное пробное занятие по английскому."


def body(note):
    words = section("words", "\n".join([
        # Page 3, "How to use Angry correctly every time", and not its memory trick (you
        # share feelings with people): it doesn't explain with, and angry at a
        # person is right too.
        head2("With people, about or at things.", "With — люди, about или at — ситуации.",
              "Angry {{with}} a person; angry {{about}} or {{at}} a situation or a thing. [[For a situation, both are fine.]]",
              "На человека злятся {{with}}, на ситуацию или вещь — {{about}} или {{at}}. [[О ситуации можно сказать и так, и так.]]"),
        register("Eight phrases with злиться на, and what English says", "Восемь фраз со «злиться на» и как сказать по-английски",
                 [("In Russian", "По-русски"), ("In English", "По-английски")],
                 [[ru, ("register__w", en)] for ru, en in PHRASES], cls=" register--pairs"),
        # DRAFT for Igor (NQ32): not on the slides.
        '  <p class="note-cite note-cite--but reveal"><span data-l="en">Angry at a person is common too, especially in American English (Are you angry at me?), where mad at is the everyday word. '
        'On never introduces who or what you’re angry with: angry on someone’s behalf means angry for them.</span>'
        '<span data-l="ru">Angry at о человеке тоже встречается, особенно в американском английском (Are you angry at me?), где в разговоре говорят mad at. '
        'А с on никогда не называют того, на кого злятся: angry on someone’s behalf — «злиться за кого-то, переживая за него».</span></p>',
    ]))
    why = section("why", "\n".join([
        # Page 2, "Why your brain defaults to ON", and the post's advice.
        head2("НА isn’t ON.", "НА — не ON.",
              "In Russian, anger lands on its target: {{злюсь на тебя}}. Word for word that’s {{angry on you}}. Prepositions rarely translate one to one. [[With most of them, switch off intuition until you’ve seen enough English, or the brain falls back on Russian.]] The same на hides behind other words:",
              "По-русски злость направлена на цель: {{злюсь на тебя}}. Дословно это {{angry on you}}. Предлоги редко переводятся один в один. [[С большинством из них лучше отключить интуицию, пока не наслушаетесь и не начитаетесь английского, иначе мозг подставит русский.]] То же «на» прячется и в других словах:"),
        pull([
            ("жаловаться на что-то", "complain about something", both("about: a thing", "about — повод")),
            ("кричать на кого-то", "shout at someone", both("at: a target", "at — цель")),
            ("обижаться на кого-то", "be upset with someone", both("with: a person again", "with — снова человек")),
        ]),
    ]))
    test = section("practice", "\n".join([
        head2("Which would a native speaker say?", "Какие фразы сказал бы носитель?",
              "Pick every sentence that sounds right to you, then check. [[Some are fine, most are not]].",
              "Отметьте все фразы, которые звучат правильно, и проверьте. [[Какие-то в порядке, большинство — нет]]."),
        "  <!-- DRAFT for Igor (SITE-PLAN.md NQ32): the test sentences beyond the slides. -->",
        ear_test(TEST, MSG_EN, MSG_RU, tg(note["tg_en"])),
    ]), cls=" sec--ear")
    return "\n\n".join([words, why, test])


NOTE = dict(
    slug="angry",
    iso="2026-08-13",
    date_short_en="Aug 2026", date_short_ru="август 2026",
    date_long_en="13 August 2026", date_long_ru="13 августа 2026",
    linkedin="https://www.linkedin.com/feed/update/urn:li:activity:7493697806046703616/",
    from_linkedin=True,
    kind_en="Grammar", kind_ru="Грамматика",
    count_en="angry with · 8 phrases · a test", count_ru="angry with · 8 фраз · тест",
    title_en="Angry with you, not on you.", title_ru="Злюсь на тебя — angry with you.",
    short_en="Angry with you, not on you", short_ru="Злюсь на тебя — angry with you",
    ledger_spec=f'angry {D("on")} me <span class="ledger__to" aria-hidden="true">→</span> angry {I("with")} me',
    wall=f'angry {D("on")} {I("with")} me',
    card_en="Angry with you, <em>not on you.</em>", card_ru="Злюсь на тебя — <em>angry with you.</em>",
    card_spec='angry <span class="x">on</span> me<span class="to">→</span>angry <span class="ok">with</span> me',
    # DRAFT in both languages.
    h1_en=["Angry with you,", "not on you."], h1_ru=["Злюсь на тебя —", "angry with you."],
    # The post's opening, cleaned, then page 3's rule. The English is a DRAFT.
    stand_en="The preposition after {{angry}} trips up Russian speakers all the time. On feels right because of Russian, and the mistake turns up even at B2. [[Angry with a person, about or at a thing.]]",
    stand_ru="Ошибка в предлоге после {{angry}} — убер-частая. On кажется самым естественным из-за русского, и ошибка всплывает даже на B2. [[Angry with — на человека, about или at — на ситуацию.]]",
    figure=FIGURE,
    comment="/notes/angry/: Igor's LinkedIn post and carousel on angry with, set as a note. The Russian standfirst is his post, lightly cleaned; the rest is a draft for Igor to confirm.",
    title="“Angry on me”? Angry with, at or about — Igor Shatsev",
    title_ru_head="Злиться на кого-то по-английски: angry with, at или about? — Игорь Шацев",
    desc_en="Злюсь на тебя is angry with you, not angry on you. Angry with a person, about or at a situation: eight phrases from Russian and a quick test.",
    desc_ru="«Angry on me» — частая ошибка: на человека злятся with, на ситуацию — about или at. Восемь фраз и короткий тест.",
    og_title="Angry with you, not on you — Igor Shatsev",
    og_desc="Angry with a person, about or at a situation. Eight phrases and a test.",
    og_alt="Angry with you, not on you. A note by Igor Shatsev on the preposition after angry.",
    ld_headline="Angry with you, not on you: the preposition after angry",
    contact_lede_en="Mistakes like this are easier to hear from the outside. In the trial lesson I’ll tell you which ones you make. [[It’s 30 minutes, and it’s free]]. If we’re a good fit, we agree on a plan, online or in Yerevan.",
    contact_lede_ru="Такие ошибки проще услышать со стороны. На пробном занятии скажу, какие из них есть у вас. [[Это 30 минут, бесплатно, без обязательств]]. Если подойдём друг другу, составим план, онлайн или в Ереване.",
    tg_en="Hi! I came from your note about “angry”. I’d like to book a free trial English lesson.",
    tg_ru="Здравствуйте! Я с вашей заметки про «angry». Хочу записаться на бесплатное занятие по английскому.",
    body=body,
)
