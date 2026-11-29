"""/notes/upper-higher/: Igor's LinkedIn post and seven-page carousel "Higher
vs Upper" (18 August 2026, read from LinkedIn analytics on 2026-11-28; the
text and the pages are in reference/linkedin-posts/BACKLOG.md #32, the
files in page order). The Russian is his post, lightly cleaned; the slides
are in English. The English of the post is a translation, a DRAFT for
Igor. What was written for the note is marked DRAFT below (SITE-PLAN.md
NQ29).

Planned before building (reference/linkedin-posts/REVIEW.md): the hero is
the post's salary sentence as serial's ladder; 01 is the post's two
definitions and page 06's examples as six pairs; 02 is the lower-half test
with page 05's lip; the test starts from the post's two wrong sentences.
"""
from lib import both, ear_test, head2, ladder, pull, register, section, strong, tg

D = lambda w: f'<del class="mark--specimen">{w}</del>'
I = lambda w: f'<ins class="mark--target">{w}</ins>'
CUT = lambda w: f'<span class="ear__cut">{w}</span>'

# Higher | upper. Rows 1-4 are page 06 (row 3's upper is page 04's jaw,
# so the test can use the upper back); rows 5 and 6 are from the post,
# their higher halves DRAFT for Igor (NQ29).
PAIRS = [
    ("Place the artwork <b>higher</b> on the wall.", "Store it in the <b>upper</b> cabinet."),
    ("He commands a <b>higher</b> salary.", "They belong to <b>upper</b> management."),
    ("Her cheekbones sit <b>higher</b> than average.", "She had surgery on her <b>upper</b> jaw."),
    ("Temperatures will be <b>higher</b> tomorrow.", "There’s a disturbance in the <b>upper</b> atmosphere."),
    ("We moved to a <b>higher</b> floor.", "The <b>upper</b> floors are all offices."),
    ("Aim <b>higher</b>.", "He was born into the <b>upper</b> class."),
]

# Which would a native speaker say? Items 1 and 3 are the post's two wrong
# sentences, item 6 page 05's lip; the rest are DRAFT. Five wrong, three
# right.
TEST = [
    (f"I want an {CUT('upper')} salary.", False, "«зарплата повыше»", "«зарплата повыше»",
     f"I want a {I('higher')} salary."),
    ("My upper back hurts after a day at the desk.", True, "", "", ""),
    (f"Prices became {CUT('upper')} this year.", False, "«цены стали выше»", "«цены стали выше»",
     f"Prices became {I('higher')} this year."),
    ("The new laptop has a higher screen resolution.", True, "", "", ""),
    (f"Can you hang the picture a bit {CUT('upper')}?", False, "«повесить повыше»", "«повесить повыше»",
     f"Can you hang the picture a bit {I('higher')}?"),
    (f"He cut his {CUT('higher')} lip shaving.", False, "«верхняя губа»", "«верхняя губа»",
     f"He cut his {I('upper')} lip shaving."),
    ("From the upper deck of the bus you can see the whole street.", True, "", "", ""),
    (f"We need an {CUT('upper')} level of security for this client.", False, "«более высокий уровень»", "«более высокий уровень»",
     f"We need a {I('higher')} level of security for this client."),
]

FIGURE = ladder([
    (f"I want an {D('upper')} salary.", "en", "you say", "вы говорите"),
    # The post: «зарплата не часть пары upper/lower».
    ("Хочу <em>верхнюю</em> зарплату.", "ru", "they hear", "собеседник слышит"),
    (f"I want a {I('higher')} salary.", "en", "say", "скажите"),
], "Fig. 1. Upper is the top of a pair, and a salary has no lower half.",
   "Рис. 1. Upper — верхняя часть пары, а у зарплаты нет нижней половины.", "fig-upper-higher")

MSG_EN = "Hi! I took the test in your note about “upper” and “higher”: {n}/{t}. I’d like a free trial English lesson."
MSG_RU = "Здравствуйте! Мой результат в тесте из заметки про «upper» и «higher»: {n}/{t}. Хочу записаться на бесплатное пробное занятие по английскому."


def body(note):
    words = section("words", "\n".join([
        # Page 02's line as the heading; the post's two definitions.
        head2("Higher compares. Upper names a part.", "Higher сравнивает. Upper называет часть.",
              "{{Higher}} is the real comparative of high: something is above or more than it was, or than something else. A higher salary, a higher price, aim higher. {{Upper}} is the top part of one whole, and that whole usually has an implied lower part: an upper lip and a lower lip, upper and lower floors, upper management, the upper class. [[Without that lower part, upper rarely works.]]",
              "{{Higher}} — настоящая сравнительная степень от high: что-то стало выше или больше, чем было, или чем что-то другое. A higher salary, a higher price, aim higher. {{Upper}} — верхняя часть одного целого, и у этого целого обычно есть подразумеваемая нижняя часть: upper lip (и lower lip), upper и lower floors, upper management, upper class. [[Без этой нижней части upper почти не работает.]]"),
        register("Six pairs: higher and upper", "Шесть пар: higher и upper",
                 [("Higher: a comparison", "Higher: сравнение"), ("Upper: the top part", "Upper: верхняя часть")],
                 [[a, ("register__w", b)] for a, b in PAIRS], cls=" register--pairs"),
        # DRAFT for Igor (NQ29): the fixed phrases (cold review).
        '  <p class="note-cite reveal"><span data-l="en">' + strong(
            "A few fixed phrases are learned whole: {{higher education}} is simply university level, and {{to have the upper hand}} means to have the advantage.")
        + '</span><span data-l="ru">' + strong(
            "Несколько устойчивых выражений учат целиком: {{higher education}} — это просто высшее образование, а {{to have the upper hand}} — «иметь преимущество».")
        + '</span></p>',
    ]))
    why = section("why", "\n".join([
        # DRAFT for Igor (NQ29): the test as one question, after the cold
        # review ("is there a lower one?" broke on lower, the comparative).
        head2("Can you add than?", "Можно добавить than?",
              "Ask whether you’re comparing. If you can add {{than}} (higher than last year, higher than theirs), the word is higher. Upper names the top part of one thing, as against its bottom part: the upper lip, the upper deck, the upper back. [[And upper only goes before a noun: prices can’t become upper, and a picture can’t hang upper.]] Russian draws a similar line: upper is верхний; higher is выше, более высокий.",
              "Спросите себя, сравниваете ли вы. Если можно добавить {{than}} (higher than last year, higher than theirs), нужно higher. Upper называет верхнюю часть чего-то одного в противовес нижней: upper lip, upper deck, upper back. [[И upper ставят только перед существительным: цены не могут стать upper, а картину нельзя повесить upper.]] В русском похожая граница: upper — «верхний», higher — «выше», «более высокий»."),
        pull([
            # Page 05.
            ("верхняя губа", "the upper lip",
             both("The top part of the mouth, with a lower lip below it. “The higher lip” sounds like two lips competing, one moving above the other.",
                  "Верхняя часть рта, под ней — нижняя губа. «The higher lip» звучит так, будто две губы соревнуются и одна забралась выше другой.")),
            ("верхние этажи", "the upper floors", both("The top part of one building.", "Верхняя часть одного здания.")),
            ("зарплата выше", "a higher salary",
             both("Higher than before, or than someone else’s.", "Выше, чем была, или чем у кого-то другого.")),
            ("цены стали выше", "prices became higher",
             both("After be, become or get, upper never works.", "После be, become или get upper не ставят.")),
        ]),
    ]))
    test = section("practice", "\n".join([
        head2("Which would a native speaker say?", "Какие фразы сказал бы носитель?",
              "Pick every sentence that sounds right to you, then check. [[For each one, ask whether you could add than]].",
              "Отметьте все фразы, которые звучат правильно, и проверьте. [[Для каждой фразы спросите себя, можно ли добавить than]]."),
        "  <!-- DRAFT for Igor (SITE-PLAN.md NQ29): items 2, 4, 5, 7 and 8. -->",
        ear_test(TEST, MSG_EN, MSG_RU, tg(note["tg_en"])),
    ]), cls=" sec--ear")
    return "\n\n".join([words, why, test])


NOTE = dict(
    slug="upper-higher",
    iso="2026-08-18",
    date_short_en="Aug 2026", date_short_ru="август 2026",
    date_long_en="18 August 2026", date_long_ru="18 августа 2026",
    linkedin="https://www.linkedin.com/feed/update/urn:li:activity:7495521809195466752/",
    from_linkedin=True,
    kind_en="Vocabulary", kind_ru="Лексика",
    count_en="upper · higher · 6 pairs · a test", count_ru="upper · higher · 6 пар · тест",
    title_en="Every upper has a lower.", title_ru="У каждого upper есть lower.",
    short_en="Every upper has a lower", short_ru="У каждого upper есть lower",
    ledger_spec=f'an {D("upper")} salary <span class="ledger__to" aria-hidden="true">→</span> a {I("higher")} salary',
    card_en="Every upper <em>has a lower.</em>", card_ru="У каждого upper <em>есть lower.</em>",
    card_spec='an <span class="x">upper</span> salary<span class="to">→</span>a <span class="ok">higher</span> salary',
    # DRAFT: from the post's hidden lower half.
    h1_en=["Every upper", "has a lower."], h1_ru=["У каждого upper", "есть lower."],
    # The post's first lines. The English is a DRAFT.
    stand_en="The most common gamer mistake in English? I often hear IT people and gamers use upper to mean “higher”. I think something like this goes on in their heads: up is вверх, so up plus -er must be выше. [[But upper can’t stand in for higher, or the other way round, even though both point upward.]]",
    stand_ru="Самая частая ошибка геймеров в английском? Постоянно слышу upper в значении «выше» от айтишников и геймеров. Думаю, в голове происходит что-то такое: up — вверх, значит, up + er — выше. [[Но upper не может заменить higher, и наоборот, хотя оба указывают вверх.]]",
    figure=FIGURE,
    comment="/notes/upper-higher/: Igor's LinkedIn post and carousel on upper and higher, set as a note. The Russian is his post, lightly cleaned; the English is a translation, a draft for Igor to confirm.",
    title="“I want an upper salary”? Upper vs higher — Igor Shatsev",
    title_ru_head="Upper или higher: как сказать «выше» по-английски — Igor Shatsev",
    desc_en="“I want an upper salary” sounds like the top half of a pair of salaries. Higher compares; upper names the top part of something that also has a lower one. Six pairs, one question to ask and a quiz.",
    desc_ru="Upper или higher? Higher — сравнение («выше»), upper — верхняя часть пары («верхний»). Почему нельзя сказать upper salary, шесть пар и короткий тест.",
    og_title="Every upper has a lower: upper vs higher — Igor Shatsev",
    og_desc="Higher compares; upper is the top part of one whole. Six pairs, one question to ask and a test.",
    og_alt="Every upper has a lower. A note by Igor Shatsev on upper and higher.",
    ld_headline="Every upper has a lower: upper and higher",
    # Page 07's line, then DRAFT for Igor.
    contact_lede_en="Clear communication is all about the details. A word like upper slips past you in your own speech and stands out to everyone else. In the trial lesson I’ll catch words like it as you talk. [[It’s 30 minutes, free, no strings attached]]. If we’re a good fit, we agree on a plan, online or in Yerevan.",
    contact_lede_ru="Ясная речь — это детали. Слово вроде upper трудно заметить в своей речи, а другим оно сразу режет слух. На пробном занятии я буду ловить такие слова прямо по ходу разговора. [[Это 30 минут, бесплатно, без обязательств]]. Если подойдём друг другу, составим план, онлайн или в Ереване.",
    tg_en="Hi! I came from your note about “upper” and “higher”. I'd like to book a free trial English lesson.",
    tg_ru="Здравствуйте! Я с вашей заметки про «upper» и «higher». Хочу записаться на бесплатное занятие по английскому.",
    body=body,
)
