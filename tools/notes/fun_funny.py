"""/notes/fun-funny/: Igor's LinkedIn post and carousel "Fossilized
mistakes" on fun and funny (28 August 2026, read from LinkedIn analytics on
2026-11-28; the text and seven of the eight pages are in
reference/linkedin-posts/BACKLOG.md #29, the files in page order, page 02
never uploaded). The Russian is his post and slides, lightly cleaned; the
English is a translation, a DRAFT for Igor. What was written for the note
is marked DRAFT below (SITE-PLAN.md NQ27).

Planned before building (reference/linkedin-posts/REVIEW.md): the hero is
the post's first line as serial's ladder; 01 is page 03 as six pairs; 02 is
pages 04 and 05, why a correction doesn't stick; practice is page 06's
method itself, three sentences for each word, said out loud.
"""
from lib import both, head2, ladder, practice_pair, pull, register, section

D = lambda w: f'<del class="mark--specimen">{w}</del>'
I = lambda w: f'<ins class="mark--target">{w}</ins>'

# Row 1 is page 03, with its glosses; the rest are DRAFT for Igor (NQ27).
# Minimal pairs, the same frame on both sides (cold review).
PAIRS = [
    ("The trip was <b>fun</b>.", "вам понравилось", "The trip was <b>funny</b>.", "было смешно: может, что-то пошло не так"),
    ("The party was <b>fun</b>.", "было классно", "The party was <b>funny</b>.", "было смешно или странно"),
    ("She’s <b>fun</b>.", "с ней весело", "She’s <b>funny</b>.", "она смешно шутит"),
    ("That sounds <b>fun</b>.", "звучит здорово", "That sounds <b>funny</b>.", "звучит смешно или странно"),
    ("a <b>fun</b> day", "классный день", "a <b>funny</b> day", "странный день"),
    ("The video was <b>fun</b>.", "смотреть было приятно", "The video was <b>funny</b>.", "смешное видео"),
]

# Page 07's four sentences, then one more for each word, so each has three,
# as page 06 asks. The third of each is DRAFT; funny's is the "odd" sense.
FUN = [
    "My weekend in Tbilisi was <b>fun</b>.",
    "The dinner with my team was <b>fun</b>.",
    "The hackathon was more <b>fun</b> than I expected.",
]
FUNNY = [
    "Our taxi driver was <b>funny</b>.",
    "My friend’s story was <b>funny</b>.",
    "That’s <b>funny</b>. The file was here a minute ago.",
]

FIGURE = ladder([
    (f"My vacation was {D('funny')}.", "en", "you say", "вы говорите"),
    # Page 03's funny: «смешной, странный».
    ("Отпуск был <em>смешной</em>. Или <em>странный</em>.", "ru", "they hear", "собеседник слышит"),
    (f"My vacation was {I('fun')}.", "en", "say", "скажите"),
], "Fig. 1. You meant a good time. They heard something amusing, or odd.",
   "Рис. 1. Вы имели в виду «было классно», а собеседник услышал «смешно» или «странно».", "fig-fun-funny")


def cell(phrase, ru):
    """A phrase over its meaning in Russian, as on used to."""
    return f'{phrase}<br><span class="pull__ipa" lang="ru">{ru}</span>'


def body(note):
    words = section("words", "\n".join([
        # Page 03, «Что услышал носитель».
        head2("Fun is a good time. Funny is amusing, or odd.", "Fun — классно. Funny — смешно или странно.",
              "If the trip was {{fun}}, you liked it and had a good time. If it was {{funny}}, either it made you laugh (maybe something went wrong) or it was a bit odd. [[Learners at every level mix them up.]] The words sound alike, and funny looks like the adjective from fun, the way sunny comes from sun.",
              "Если поездка была {{fun}}, вам понравилось и вы хорошо провели время. Если {{funny}}, было смешно (может, что-то пошло не так) или странно. [[Их путают на любом уровне.]] Слова похоже звучат, а funny ещё и выглядит как прилагательное от fun: есть же sun и sunny."),
        register("Six pairs: fun and funny", "Шесть пар: fun и funny",
                 [("Fun: a good time", "Fun: классно, приятно"), ("Funny: amusing, or odd", "Funny: смешно или странно")],
                 [[cell(a, b), ("register__w", cell(c, d))] for a, b, c, d in PAIRS], cls=" register--pairs"),
    ]))
    why = section("why", "\n".join([
        # Page 04's heading and three reasons; page 05's lines as the lede.
        head2("Why a correction doesn’t stick.", "Почему это не лечится поправкой.",
              "I corrected this mistake with clients several times over, and it kept coming back. The brain doesn’t delete the wrong link: it learns to choose between the two. [[So the thing to train is the choice itself.]] Here’s why a correction alone doesn’t work, and how a mistake survives all the way to C1:",
              "Я исправлял эту ошибку у клиентов по несколько раз, и она возвращалась. Мозг не удаляет неправильную связь: он учится выбирать между двумя. [[Значит, тренировать нужно сам выбор.]] Вот почему одной поправки мало и как ошибка доживает до C1:"),
        pull([
            ("знание", "knowledge", both("You’ve heard the rule. It’s there.", "Правило вы уже слышали. Оно есть.")),
            ("привычка", "habit", both("When you speak fast, your brain grabs the old word.", "На скорости мозг берёт старый вариант.")),
            ("цена ошибки", "the cost of the mistake", both("People understand you, so fixing it never feels urgent.", "Вас поняли. Значит, чинить не срочно.")),
        ]),
    ]))
    say = section("practice", "\n".join([
        # Page 06's three steps.
        head2("Say it out loud.", "Скажите вслух.",
              "Don’t write down the right word on its own: write both, side by side. Say three sentences for each, about your own life, out loud. Come back to them tomorrow, and again in a week. [[These are mine; say yours.]]",
              "Не выписывайте правильный вариант отдельно: запишите оба рядом. Скажите вслух по три предложения на каждое, про свою жизнь. Вернитесь к ним завтра и ещё раз через неделю. [[Это мои примеры, а вам нужны свои.]]"),
        "  <!-- DRAFT for Igor (SITE-PLAN.md NQ27): the third sentence in each column. -->",
        practice_pair(("Fun", "Fun", "a good time", "классно, приятно", FUN),
                      ("Funny", "Funny", "amusing, or odd", "смешно или странно", FUNNY)),
    ]))
    return "\n\n".join([words, why, say])


NOTE = dict(
    slug="fun-funny",
    iso="2026-08-28",
    date_short_en="Aug 2026", date_short_ru="август 2026",
    date_long_en="28 August 2026", date_long_ru="28 августа 2026",
    linkedin="https://www.linkedin.com/feed/update/urn:li:activity:7498997990557114369/",
    from_linkedin=True,
    kind_en="Vocabulary", kind_ru="Лексика",
    count_en="fun · funny · 6 pairs", count_ru="fun · funny · 6 пар",
    title_en="Fun isn’t funny.", title_ru="Тренируйте пару, а не поправку.",
    short_en="Fun isn’t funny", short_ru="Тренируйте пару, а не поправку",
    ledger_spec=f'my vacation was {D("funny")} <span class="ledger__to" aria-hidden="true">→</span> was {I("fun")}',
    wall=f'my vacation was {D("funny")} {I("fun")}',
    card_v=2,  # the first card said "Train the pair, not the correction."
    card_en="Fun <em>isn’t funny.</em>", card_ru="Тренируйте пару, <em>а не поправку.</em>",
    card_spec='was <span class="x">funny</span><span class="to">→</span>was <span class="ok">fun</span>',
    # The Russian is page 05's line; the English is a DRAFT.
    h1_en=["Fun isn’t", "funny."], h1_ru=["Тренируйте пару,", "а не поправку."],
    # The post's first lines. The English is a DRAFT.
    stand_en="“My vacation was funny.” I heard it a couple of times this summer, from people at B2 and C1. They didn’t mean it was amusing, and certainly not that it was odd. [[The word they were looking for was fun.]]",
    stand_ru="«My vacation was funny». Слышал это пару раз за лето, от людей с B2 и C1. Они не имели в виду «смешной». И уж точно не «странный». [[Они искали слово fun: «приятный, классный».]]",
    figure=FIGURE,
    comment="/notes/fun-funny/: Igor's LinkedIn post and carousel on fun and funny, set as a note. The Russian is his post and slides, lightly cleaned; the English is a translation, a draft for Igor to confirm.",
    title="“My vacation was funny”? Fun vs funny — Igor Shatsev",
    title_ru_head="Fun или funny: как сказать «было классно» по-английски — Игорь Шацев",
    desc_en="“My vacation was funny” sounds like your trip was amusing, or odd. You meant fun: a good time. Six pairs, why the mistake survives correction, and how to train it out.",
    desc_ru="«My vacation was funny» — значит, отпуск был смешной или странный. Fun — «классно», funny — «смешно» или «странно». Шесть пар, почему ошибка не уходит после поправки и как её убрать.",
    og_title="Fun isn’t funny: fun vs funny — Igor Shatsev",
    og_desc="Fun is a good time; funny is amusing, or odd. Six pairs, and a way to make the right one stick.",
    og_alt="Fun isn’t funny. A note by Igor Shatsev on fun and funny.",
    ld_headline="Fun isn’t funny: the difference between fun and funny",
    # Page 08.
    contact_lede_en="One correction doesn’t remove a mistake. Making the right choice again and again does. Which mistake has stayed with you for years, even though you’ve long known the right form? In the trial lesson we’ll find it. [[It’s 30 minutes, and it’s free]]. If we’re a good fit, we agree on a plan, online or in Yerevan.",
    contact_lede_ru="Одна поправка не убирает ошибку. Её убирает правильный выбор, сделанный много раз. Какая ошибка живёт у вас годами, хотя вы давно знаете, как правильно? На пробном занятии мы её найдём. [[Это 30 минут, бесплатно, без обязательств]]. Если подойдём друг другу, составим план, онлайн или в Ереване.",
    tg_en="Hi! I came from your note about “fun” and “funny”. I'd like to book a free trial English lesson.",
    tg_ru="Здравствуйте! Я с вашей заметки про «fun» и «funny». Хочу записаться на бесплатное пробное занятие по английскому.",
    body=body,
)
