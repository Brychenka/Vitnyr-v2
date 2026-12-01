"""/notes/recipe/: Igor's LinkedIn post on recipe and receipt (12 August
2026, text only, read from LinkedIn analytics on 2026-11-29; the text is in
reference/linkedin-posts/BACKLOG.md #34). The Russian standfirst is his
story, lightly cleaned; the English is a translation. The table, the why,
the pull rows and the test in both languages are new. All of it is a DRAFT
for Igor (SITE-PLAN.md NQ31).

Planned before building (reference/linkedin-posts/REVIEW.md): serial's
ladder hero (you say / they hear / say), variant's eight-phrase table, the
why as pull rows with the sound, and the ear test.
"""
from lib import both, ear_test, ipa, head2, hit, ladder, pull, register, section, tg

D = lambda w: f'<del class="mark--specimen">{w}</del>'
I = lambda w: f'<ins class="mark--target">{w}</ins>'
RU = lambda s: f'<span lang="ru">{s}</span>'
CUT = lambda w: f'<span class="ear__cut">{w}</span>'
H = lambda w: hit(w, w)

# DRAFT for Igor: the phrases are the note's.
PHRASES = [
    (RU(f"{H('Рецепт')} борща"), f"a {I('recipe')} for borscht"),
    (RU(f"{H('Рецепт')} успеха"), f"a {I('recipe')} for success"),
    (RU(f"{H('Рецепт')} от врача"), f"a {I('prescription')}"),
    (RU(f"Можно {H('чек')}?"), f"Can I have a {I('receipt')}?"),
    (RU(f"Сохраните {H('чек')}."), f"Keep the {I('receipt')}."),
    (RU(f"{H('Квитанция')} об оплате"), f"a payment {I('receipt')}"),
    (RU(f"{H('Чек')}, пожалуйста (в ресторане)"), f"The {I('bill')}, please. (US: the {I('check')})"),
    (RU(f"Подтвердите {H('получение')} письма."), f"Please confirm {I('receipt')} of this email."),
]

# Which would a native speaker say? Five wrong, three right, all DRAFT. The
# first is the post's own mix-up; one goes the other way (receipt for recipe).
TEST = [
    (f"I paid for the coffee. Can I have the {CUT('recipe')}, please?", False, "«Можно чек?»", "«Можно чек?»",
     f"I paid for the coffee. Can I have the {I('receipt')}, please?"),
    ("My grandmother never wrote down her borscht recipe.", True, "", "", ""),
    (f"Keep the {CUT('recipe')} in case the shoes don’t fit.", False, "«сохраните чек»", "«сохраните чек»",
     f"Keep the {I('receipt')} in case the shoes don’t fit."),
    (f"The doctor gave me a {CUT('recipe')} for antibiotics.", False, "«рецепт от врача»", "«рецепт от врача»",
     f"The doctor gave me a {I('prescription')} for antibiotics."),
    ("Please keep your receipt.", True, "", "", ""),
    (f"Could you send me the {CUT('receipt')} for your banana bread? I want to bake it.", False, "«рецепт банановой выпечки»", "«рецепт банановой выпечки»",
     f"Could you send me the {I('recipe')} for your banana bread? I want to bake it."),
    ("Please confirm receipt of this email.", True, "", "", ""),
    (f"Send me the taxi {CUT('recipe')} so I can expense it.", False, "«чек за такси»", "«чек за такси»",
     f"Send me the taxi {I('receipt')} so I can expense it."),
]

FIGURE = ladder([
    (f"Can I have the {D('recipe')}?", "en", "you say", "вы говорите"),
    ("Можно <em>рецепт</em>?", "ru", "they hear", "носитель слышит"),
    (f"Can I have the {I('receipt')}?", "en", "say", "скажите"),
], f"Fig. 1. A {{{{recipe}}}} {ipa('/ˈresəpi/')} is for cooking. A {{{{receipt}}}} {ipa('/rɪˈsiːt/')} is what the till prints, and its p is silent.",
   "Рис. 1. {{recipe}} [рЭсипи] — рецепт блюда. {{receipt}} [рисИт] — чек, и p в нём не читается.", "fig-recipe")

MSG_EN = "Hi! I took the test in your note about “recipe”: {n}/{t}. I’d like a free trial English lesson."
MSG_RU = "Здравствуйте! Мой результат в тесте из заметки про «recipe»: {n}/{t}. Хочу записаться на бесплатное пробное занятие по английскому."


def body(note):
    words = section("words", "\n".join([
        head2("Recipe in the kitchen, receipt at the till.", "Recipe — на кухне, receipt — на кассе.",
              "A {{recipe}} tells you how to cook something. A {{receipt}} proves you paid. [[And рецепт from a doctor is a prescription.]]",
              "По {{recipe}} готовят блюдо. {{receipt}} подтверждает, что вы заплатили. [[А рецепт от врача — prescription.]]"),
        register("Eight Russian phrases and what English says", "Восемь фраз по-русски и как сказать по-английски",
                 [("In Russian", "По-русски"), ("In English", "По-английски")],
                 [[ru, ("register__w", en)] for ru, en in PHRASES], cls=" register--pairs"),
    ]))
    why = section("why", "\n".join([
        # DRAFT for Igor: the Latin root and the three rows.
        head2("Рецепт sounds like receipt.", "«Рецепт» звучит как receipt.",
              "Recipe, receipt and рецепт all come from the Latin recipere, to receive. Рецепт means recipe but is spelled almost like receipt, so the two swap places. [[Learn them by sound]]:",
              "Recipe, receipt и «рецепт» — все от латинского recipere, «получать». «Рецепт» по смыслу recipe, а пишется почти как receipt, вот они и меняются местами. [[Запоминайте их на слух]]:"),
        pull([
            ("рецепт блюда", "recipe", f'{ipa("/ˈresəpi/")} {both("three syllables", "три слога")}'),
            ("чек", "receipt", f'{ipa("/rɪˈsiːt/")} {both("the p is silent", "p не читается")}'),
            ("рецепт от врача", "prescription", f'{ipa("/prɪˈskrɪpʃn/")} {both("stress on -scrip-", "ударение на -scrip-")}'),
        ]),
    ]))
    test = section("practice", "\n".join([
        head2("Which would a native speaker say?", "Какие фразы сказал бы носитель?",
              "Pick every sentence that sounds right to you, then check. [[Some are fine, most are not]].",
              "Отметьте все фразы, которые звучат правильно, и проверьте. [[Какие-то в порядке, большинство — нет]]."),
        "  <!-- DRAFT for Igor (SITE-PLAN.md NQ31): the test sentences. -->",
        ear_test(TEST, MSG_EN, MSG_RU, tg(note["tg_en"])),
    ]), cls=" sec--ear")
    return "\n\n".join([words, why, test])


NOTE = dict(
    slug="recipe",
    iso="2026-08-12",
    date_short_en="Aug 2026", date_short_ru="август 2026",
    date_long_en="12 August 2026", date_long_ru="12 августа 2026",
    linkedin="https://www.linkedin.com/feed/update/urn:li:activity:7493377298679812096/",
    from_linkedin=True,
    kind_en="Vocabulary", kind_ru="Лексика",
    count_en="recipe · 8 phrases · a test", count_ru="recipe · 8 фраз · тест",
    title_en="A recipe is for cooking.", title_ru="Recipe — это про кухню.",
    short_en="A recipe is for cooking", short_ru="Recipe — это про кухню",
    ledger_spec=f'the {D("recipe")}, please <span class="ledger__to" aria-hidden="true">→</span> the {I("receipt")}',
    card_en="A recipe <em>is for cooking.</em>", card_ru="Recipe — <em>это про кухню.</em>",
    card_spec='the <span class="x">recipe</span>, please<span class="to">→</span>the <span class="ok">receipt</span>',
    # DRAFT in both languages.
    h1_en=["A recipe", "is for cooking."], h1_ru=["Recipe —", "это про кухню."],
    # His story, cleaned; the English is a DRAFT.
    stand_en="At my hostel, the owner’s son was checking a guest in and kept repeating “{{recipe, recipe, recipe}}” while she looked puzzled. Later he told me he’d always thought чек was recipe. [[In English, чек is a receipt.]]",
    stand_ru="В хостеле, где я остановился, сын владельца заселял гостью и повторял: «{{recipe, recipe, recipe}}», а она смотрела на него с недоумением. Потом он признался мне, что всю жизнь думал: чек — это recipe. [[Чек по-английски — receipt.]]",
    figure=FIGURE,
    comment="/notes/recipe/: Igor's LinkedIn post on recipe and receipt, set as a note. The Russian standfirst is his story, lightly cleaned; the rest is a draft for Igor to confirm.",
    title="“Can I have the recipe?” Recipe vs receipt — Igor Shatsev",
    title_ru_head="Чек по-английски: recipe или receipt? — Igor Shatsev",
    desc_en="An easy mix-up: a recipe is for cooking, and чек is a receipt, with a silent p. Eight phrases with рецепт and чек (recipe, receipt, prescription, bill), and a quick test.",
    desc_ru="Легко перепутать: чек по-английски receipt, а recipe — рецепт блюда. Восемь фраз (recipe, receipt, prescription, bill) и короткий тест.",
    og_title="A recipe is for cooking: recipe vs receipt — Igor Shatsev",
    og_desc="A recipe tells you how to cook. A receipt proves you paid, and its p is silent. Eight phrases and a test.",
    og_alt="A recipe is for cooking. A note by Igor Shatsev on recipe and receipt.",
    ld_headline="A recipe is for cooking: recipe vs receipt",
    contact_lede_en="Words like recipe and receipt look close enough that people rarely stop to check them. In the trial lesson I’ll catch them as you talk. [[It’s 30 minutes, free, no strings attached]]. If we’re a good fit, we agree on a plan, online or in Yerevan.",
    contact_lede_ru="Recipe и receipt так похожи, что их редко проверяют. На пробном занятии я буду замечать такие слова прямо по ходу разговора. [[Это 30 минут, бесплатно, без обязательств]]. Если подойдём друг другу, составим план, онлайн или в Ереване.",
    tg_en="Hi! I came from your note about “recipe”. I’d like to book a free trial English lesson.",
    tg_ru="Здравствуйте! Я с вашей заметки про «recipe». Хочу записаться на бесплатное занятие по английскому.",
    body=body,
)
