"""/notes/cook/: Igor's LinkedIn post and slide on cook and cooker
(9 September 2026, read from LinkedIn analytics on 2026-11-29; the text
and the slide are in reference/linkedin-posts/BACKLOG.md #21). The Russian
standfirst is his post, lightly cleaned; the English is a translation. The
slide's word list and its line "They are all appliances, not professions"
are his. Everything else written for the note is a DRAFT for Igor
(SITE-PLAN.md NQ33).

Planned before building (reference/linkedin-posts/REVIEW.md): serial's
ladder hero (you say / they hear / say), eight phrases in the table, the
slide's appliances in the why, the ear test.
"""
from lib import both, ear_test, head2, hit, ladder, pull, register, section, tg

D = lambda w: f'<del class="mark--specimen">{w}</del>'
I = lambda w: f'<ins class="mark--target">{w}</ins>'
RU = lambda s: f'<span lang="ru">{s}</span>'
CUT = lambda w: f'<span class="ear__cut">{w}</span>'
H = lambda w: hit(w, w)

# DRAFT for Igor: the post's builder, dancer, singer; the rest is the note's.
PHRASES = [
    (RU(f"Я {H('повар')}."), f"I’m a {I('cook')}."),
    (RU(f"Он отлично {H('готовит')}."), f"He’s a great {I('cook')}."),
    (RU(f"Газовая {H('плита')}"), f"a gas {I('cooker')} (US: a gas {I('stove')})"),
    (RU(f"{H('Рисоварка')}"), f"a rice {I('cooker')}"),
    (RU(f"{H('Скороварка')}"), f"a pressure {I('cooker')}"),
    (RU(f"{H('Строитель')}"), f"a {I('builder')}"),
    (RU(f"{H('Танцор')}"), f"a {I('dancer')}"),
    (RU(f"{H('Певица')}"), f"a {I('singer')}"),
]

# Which would a native speaker say? Five wrong, three right, all DRAFT. Two
# wrong ones go the other way (cook for the stove).
TEST = [
    (f"I worked as a {CUT('cooker')} in a café for two years.", False, "«работал поваром»", "«работал поваром»",
     f"I worked as a {I('cook')} in a café for two years."),
    ("He’s a better cook than anyone in his family.", True, "", "", ""),
    (f"My dad is a great {CUT('cooker')}. His borscht is the best.", False, "«отлично готовит»", "«отлично готовит»",
     f"My dad is a great {I('cook')}. His borscht is the best."),
    (f"Our new flat has a gas {CUT('cook')}.", False, "«cook вместо cooker»", "«cook вместо cooker»",
     f"Our new flat has a gas {I('cooker')}."),
    ("Turn off the cooker before you leave.", True, "", "", ""),
    (f"The restaurant is hiring two more {CUT('cookers')}.", False, "«нанимает поваров»", "«нанимает поваров»",
     f"The restaurant is hiring two more {I('cooks')}."),
    ("She bought a slow cooker for winter stews.", True, "", "", ""),
    (f"My sister is a professional {CUT('cooker')}.", False, "«профессиональный повар»", "«профессиональный повар»",
     f"My sister is a professional {I('cook')}."),
]

FIGURE = ladder([
    (f"I’m a {D('cooker')}.", "en", "you say", "вы говорите"),
    ("Я <em>плита</em>.", "ru", "they hear", "носитель слышит"),
    (f"I’m a {I('cook')}.", "en", "say", "скажите"),
], "Fig. 1. -er often names a person, but a {{cooker}} is a stove.",
   "Рис. 1. -er часто обозначает человека, но {{cooker}} — это плита.", "fig-cook")

MSG_EN = "Hi! I took the test in your note about “cook”: {n}/{t}. I’d like a free trial English lesson."
MSG_RU = "Здравствуйте! Мой результат в тесте из заметки про «cook»: {n}/{t}. Хочу записаться на бесплатное пробное занятие по английскому."


def body(note):
    words = section("words", "\n".join([
        head2("The person is a cook.", "Повар — это cook.",
              "Cook is both the verb and the person. A {{cooker}} is the stove, and it ends a few appliance names too: rice cooker, pressure cooker. [[Builder, dancer and singer are people; cooker is not.]]",
              "Cook — это и «готовить», и «повар». {{cooker}} — это плита, а ещё вторая часть названий некоторых приборов: rice cooker, pressure cooker. [[Builder, dancer и singer — люди, а cooker — нет.]]"),
        register("Eight phrases: a person or a thing?", "Восемь фраз: человек или вещь?",
                 [("In Russian", "По-русски"), ("In English", "По-английски")],
                 [[ru, ("register__w", en)] for ru, en in PHRASES], cls=" register--pairs"),
        # DRAFT for Igor (NQ33): not in the post.
        '  <p class="note-cite reveal"><span data-l="en">Cooker for the stove is British. Americans say stove or range, but rice cooker, pressure cooker and slow cooker are used everywhere.</span>'
        '<span data-l="ru">Cooker в значении «плита» — британское слово. Американцы говорят stove или range, а rice cooker, pressure cooker и slow cooker так называют везде.</span></p>',
    ]))
    why = section("why", "\n".join([
        # The post's "why" and the slide's line as the heading.
        head2("Appliances, not professions.", "Приборы, а не профессии.",
              "Russian speakers tend to read -er as a job, and they’re often right: {{builder}}, {{dancer}}, {{singer}}. But English also uses -er for machines, and cooker is one of them. A few more like it:",
              "У носителей русского есть привычка связывать -er с профессией, и во многом они правы: {{builder}}, {{dancer}}, {{singer}}. Но в английском -er бывает и у приборов, и cooker — из их числа. Ещё несколько таких:"),
        pull([
            ("тостер", "toaster", both("in the kitchen", "на кухне")),
            ("принтер", "printer", both("in the office", "в офисе")),
            ("блендер", "blender", both("in the kitchen", "на кухне")),
            ("таймер", "timer", both("anywhere", "где угодно")),
        ]),
        '  <p class="note-cite reveal"><span data-l="en">Fluency is built from a thousand small things like this.</span>'
        '<span data-l="ru">Из тысячи таких мелочей и строится fluency.</span></p>',
    ]))
    test = section("practice", "\n".join([
        head2("Which would a native speaker say?", "Какие фразы сказал бы носитель?",
              "Pick every sentence that sounds right to you, then check. [[Some are fine, most are not]].",
              "Отметьте все фразы, которые звучат правильно, и проверьте. [[Какие-то в порядке, большинство — нет]]."),
        "  <!-- DRAFT for Igor (SITE-PLAN.md NQ33): the test sentences. -->",
        ear_test(TEST, MSG_EN, MSG_RU, tg(note["tg_en"])),
    ]), cls=" sec--ear")
    return "\n\n".join([words, why, test])


NOTE = dict(
    slug="cook",
    iso="2026-09-09",
    date_short_en="Sep 2026", date_short_ru="сентябрь 2026",
    date_long_en="9 September 2026", date_long_ru="9 сентября 2026",
    linkedin="https://www.linkedin.com/feed/update/urn:li:activity:7503406957270106112/",
    from_linkedin=True,
    kind_en="Vocabulary", kind_ru="Лексика",
    count_en="cook · 8 phrases · a test", count_ru="cook · 8 фраз · тест",
    title_en="A cooker is a stove.", title_ru="Cooker — это плита.",
    short_en="A cooker is a stove", short_ru="Cooker — это плита",
    ledger_spec=f'I’m a {D("cooker")} <span class="ledger__to" aria-hidden="true">→</span> I’m a {I("cook")}',
    card_en="A cooker <em>is a stove.</em>", card_ru="Cooker — <em>это плита.</em>",
    card_spec='I’m a <span class="x">cooker</span><span class="to">→</span>I’m a <span class="ok">cook</span>',
    # DRAFT in both languages.
    h1_en=["A cooker", "is a stove."], h1_ru=["Cooker —", "это плита."],
    # The post, cleaned. The English is a DRAFT.
    stand_en="A mistake that will make the person you’re talking to laugh. In small talk I’ve more than once seen a native speaker smile when someone said “I’m a {{cooker}}.” [[In English, повар is a cook.]]",
    stand_ru="Ошибка, которая рассмешит собеседника. Во время small talk я не раз видел улыбку носителей языка, когда кто-то говорил «I’m a {{cooker}}». [[Повар по-английски — cook.]]",
    figure=FIGURE,
    comment="/notes/cook/: Igor's LinkedIn post and slide on cook and cooker, set as a note. The Russian standfirst is his post, lightly cleaned; the rest is a draft for Igor to confirm.",
    title="“I’m a cooker”? Cook vs cooker — Igor Shatsev",
    title_ru_head="Повар по-английски: cook или cooker? — Igor Shatsev",
    desc_en="A cooker is a stove, so “I’m a cooker” makes native speakers smile. The person is a cook. Eight words with and without -er, and a quick test.",
    desc_ru="«I’m a cooker» — это «я плита»: повар по-английски cook. Восемь слов с -er и без и короткий тест.",
    og_title="A cooker is a stove: cook vs cooker — Igor Shatsev",
    og_desc="The person who cooks is a cook. A cooker is the stove. Eight words and a test.",
    og_alt="A cooker is a stove. A note by Igor Shatsev on cook and cooker.",
    ld_headline="A cooker is a stove: cook vs cooker",
    contact_lede_en="Words like cooker look as if they follow a pattern that usually works, so people rarely stop to check them. In the trial lesson I’ll catch them as you talk. [[It’s 30 minutes, free, no strings attached]]. If we’re a good fit, we agree on a plan, online or in Yerevan.",
    contact_lede_ru="Слова вроде cooker выглядят так, будто подчиняются привычному правилу, поэтому их редко проверяют. На пробном занятии я буду замечать такие слова прямо по ходу разговора. [[Это 30 минут, бесплатно, без обязательств]]. Если подойдём друг другу, составим план, онлайн или в Ереване.",
    tg_en="Hi! I came from your note about “cook”. I’d like to book a free trial English lesson.",
    tg_ru="Здравствуйте! Я с вашей заметки про «cook». Хочу записаться на бесплатное занятие по английскому.",
    body=body,
)
