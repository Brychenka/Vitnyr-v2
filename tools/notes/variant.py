"""/notes/variant/: Igor's LinkedIn post and two slides on variant
(15 September 2026, read from LinkedIn analytics on 2026-11-28; the text and
the slides are in reference/linkedin-posts/BACKLOG.md #22). The Russian is
his post, lightly cleaned (ты → вы); the English is a translation, a DRAFT
for Igor. What was written for the note is marked DRAFT below (SITE-PLAN.md
NQ21).

Planned before building (reference/linkedin-posts/REVIEW.md): the same
shape as actual and manage. The hero is slide 1 as a dictionary entry; the
table answers eight phrases with slide 1's three words; "why" is the post's
two reasons and the post's two uses of variant; practice is the test.
"""
from lib import both, ear_test, head2, hit, ipa, pull, register, section, strong, tg

D = lambda w: f'<del class="mark--specimen">{w}</del>'
I = lambda w: f'<ins class="mark--target">{w}</ins>'
RU = lambda s: f'<span lang="ru">{s}</span>'
CUT = lambda w: f'<span class="ear__cut">{w}</span>'

# DRAFT for Igor: the phrases are the note's; the three words are slide 1's,
# in its order (a choice, a version of a document, someone's idea).
PHRASES = [
    (RU(f"Есть два {hit('варианта', 'варианта')}: понедельник или вторник."), f"There are two {I('options')}: Monday or Tuesday."),
    (RU(f"Какой {hit('вариант', 'вариант')} выбираем?"), f"Which {I('option')} are we going with?"),
    (RU(f"Это не {hit('вариант', 'вариант')}."), f"That’s not an {I('option')}."),
    (RU(f"Последний {hit('вариант', 'вариант')} договора"), f"the latest {I('version')} of the contract"),
    (RU(f"Английский {hit('вариант', 'вариант')} сайта"), f"the English {I('version')} of the site"),
    (RU(f"Пришлите финальный {hit('вариант', 'вариант')}."), f"Send me the final {I('version')}."),
    (RU(f"Есть {hit('вариант', 'вариант')}: перенести созвон."), f"Here’s an {I('idea')}: let’s move the call."),
    (RU(f"Хороший {hit('вариант', 'вариант')}!"), f"Good {I('idea')}!"),
]

# Which would a native speaker say? Five wrong, three right, all DRAFT. The
# right ones are the post's two uses (virus, spelling) and the A/B test; the
# wrong ones cover all three of slide 1's words, version twice (cold review).
TEST = [
    (f"We have two {CUT('variants')}: Monday or Tuesday.", False, "«два варианта»", "«два варианта»",
     f"We have two {I('options')}: Monday or Tuesday."),
    ("A new variant of the virus is spreading.", True, "", "", ""),
    (f"Please send me the final {CUT('variant')} of the contract.", False, "«финальный вариант»", "«финальный вариант»",
     f"Please send me the final {I('version')} of the contract."),
    (f"Good {CUT('variant')}! Let’s do that.", False, "«хороший вариант»", "«хороший вариант»",
     f"Good {I('idea')}! Let’s do that."),
    ("In the A/B test, variant B got more sign-ups.", True, "", "", ""),
    (f"Working on Saturday is not a {CUT('variant')}.", False, "«не вариант»", "«не вариант»",
     f"Working on Saturday is not an {I('option')}."),
    ("Gray is a variant spelling of grey.", True, "", "", ""),
    (f"Here’s the English {CUT('variant')} of the website.", False, "«английский вариант»", "«английский вариант»",
     f"Here’s the English {I('version')} of the website."),
]


def role(en, ru):
    return f'<span class="weights__role" data-en="{en}" data-ru="{ru}">{en}</span>'


FIGURE = f"""    <figure class="note-fig entry reveal" aria-labelledby="fig-variant">
      <p class="entry__head" lang="en"><span class="entry__w">variant</span>{ipa("/ˈveəriənt/")}</p>
      <div class="ladder">
        <div class="ladder__row"><span class="ladder__s" lang="ru">{D("вариант")}</span>{role("looks like", "похоже на")}</div>
        <div class="ladder__row"><span class="ladder__s" lang="ru">разновидность, форма, отличная от основной</span>{role("means", "значит")}</div>
        <div class="ladder__row"><span class="ladder__s" lang="en">{I("option")}, {I("version")}, {I("idea")}</span>{role("say instead", "говорите так")}</div>
      </div>
      <figcaption id="fig-variant"><span data-l="en">{strong("Fig. 1. A {{variant}} is a different form of the same thing. Russian вариант is an option, a version or an idea.")}</span><span data-l="ru">{strong("Рис. 1. Английское {{variant}} — разновидность, другая форма того же самого. Русский «вариант» — это option, version или idea.")}</span></figcaption>
    </figure>"""

MSG_EN = "Hi! I took the test in your note about “variant”: {n}/{t}. I’d like a free trial English lesson."
MSG_RU = "Здравствуйте! Мой результат в тесте из заметки про «variant»: {n}/{t}. Хочу записаться на бесплатное пробное занятие по английскому."


def body(note):
    words = section("words", "\n".join([
        head2("Option, version or idea.", "Option, version или idea.",
              "Pick the word by what your вариант means: [[option when you’re choosing, version for a document, idea for a suggestion]].",
              "Выбирайте слово по смыслу: [[option — когда выбираете, version — когда это версия документа, idea — когда это чья-то мысль или предложение]]."),
        register("Eight phrases with вариант, and what English says", "Восемь фраз со словом «вариант» и как сказать по-английски",
                 [("In Russian", "По-русски"), ("In English", "По-английски")],
                 [[ru, ("register__w", en)] for ru, en in PHRASES], cls=" register--pairs"),
    ]))
    why = section("why", "\n".join([
        # The Russian heading is slide 2's kicker, the English one its line
        # «Слово звучит знакомо — и мозг перестаёт проверять»; the lede is the post's "why" and
        # its two uses. DRAFT for Igor: the A/B test row.
        head2("Sounds familiar, means something else.", "Звучит знакомо, значит другое.",
              "The brain grabs the familiar word and stops checking. And вариант is so useful, and so common in Russian, that we reach for its look-alike in English. But {{variant}} is a narrow word: [[a form of something that differs from the standard one]]. Here’s where you’ll meet it, the few places where вариант really is variant:",
              "Главный виновник — созвучие: мозг сразу хватается за родное слово и перестаёт проверять. Второй — то, что «вариант» в русском повсюду: слово настолько полезное и частое, что мы сами тянемся к похожему в английском. А у английского {{variant}} значение нишевое: [[форма чего-то, которая отличается от основной]]. Вот где оно встречается — в этих немногих случаях «вариант» и правда variant:"),
        pull([
            ("штамм, разновидность", "variant", "a new variant of the virus"),
            ("вариант написания", "variant spelling", "grey / gray, colour / color"),
            ("вариант в A/B-тесте", "variant", both("variant B vs the control", "variant B против контрольной версии")),
        ]),
    ]))
    test = section("practice", "\n".join([
        head2("Which would a native speaker say?", "Какие фразы сказал бы носитель?",
              "Pick every sentence that sounds right to you, then check. [[Some are fine, most are not]].",
              "Отметьте все фразы, которые звучат правильно, и проверьте. [[Какие-то в порядке, большинство — нет]]."),
        "  <!-- DRAFT for Igor (SITE-PLAN.md NQ21): the test sentences. -->",
        ear_test(TEST, MSG_EN, MSG_RU, tg(note["tg_en"])),
    ]), cls=" sec--ear")
    return "\n\n".join([words, why, test])


NOTE = dict(
    slug="variant",
    iso="2026-09-15",
    date_short_en="Sep 2026", date_short_ru="сентябрь 2026",
    date_long_en="15 September 2026", date_long_ru="15 сентября 2026",
    linkedin="https://www.linkedin.com/feed/update/urn:li:activity:7505585019411742720/",
    from_linkedin=True,
    kind_en="Vocabulary", kind_ru="Лексика",
    count_en="variant · 8 phrases · a test", count_ru="variant · 8 фраз · тест",
    title_en="Variant isn’t an option.", title_ru="Variant — не вариант.",
    short_en="Variant isn’t an option", short_ru="Variant — не вариант",
    ledger_spec=f'two {D("variants")} <span class="ledger__to" aria-hidden="true">→</span> two {I("options")}',
    card_en="Variant <em>isn’t an option.</em>", card_ru="Variant — <em>не вариант.</em>",
    card_spec='two <span class="x">variants</span><span class="to">→</span>two <span class="ok">options</span>',
    # The post's pun; the English is a DRAFT with the same joke.
    h1_en=["Variant", "isn’t an option."], h1_ru=["Variant —", "не вариант."],
    # The post's opening, cleaned, then slide 1's answer. The English is a DRAFT.
    stand_en="Say {{variant}}, and a native speaker may well think of a mutation or a strain of a virus. Here’s why variant can’t stand in for вариант. [[For вариант, English says option, version or idea.]]",
    stand_ru="Услышав от вас {{variant}}, носитель скорее представит мутацию или штамм вируса. Разберём, почему variant — не вариант. [[Там, где мы говорим «вариант», по-английски говорят option, version или idea.]]",
    figure=FIGURE,
    comment="/notes/variant/: Igor's LinkedIn post and slides on variant, set as a note. The Russian is his post, lightly cleaned; the English is a translation, a draft for Igor to confirm.",
    title="“We have two variants”? Variant vs option — Igor Shatsev",
    title_ru_head="Вариант по-английски: variant или option? — Игорь Шацев",
    desc_en="Russian speakers say “we have two variants”, but to a native speaker a variant is a different form of something, like a strain of a virus. Eight phrases with вариант and what English says (option, version, idea), and a quick test.",
    desc_ru="«We have two variants» — частая ошибка: variant значит «разновидность». Как сказать «вариант» по-английски: восемь фраз (option, version, idea) и короткий тест.",
    og_title="Variant isn’t an option: variant vs вариант — Igor Shatsev",
    og_desc="A variant is a different form of the same thing. For вариант, English says option, version or idea. Eight phrases and a test.",
    og_alt="Variant isn’t an option. A note by Igor Shatsev on the word variant.",
    ld_headline="Variant isn’t an option: variant is not вариант",
    contact_lede_en="Mistakes like this are easier to hear from the outside. In the trial lesson I’ll tell you which ones you make. [[It’s 30 minutes, and it’s free]]. If we’re a good fit, we agree on a plan, online or in Yerevan.",
    contact_lede_ru="Такие ошибки проще услышать со стороны. На пробном занятии скажу, какие из них есть у вас. [[Это 30 минут, бесплатно, без обязательств]]. Если подойдём друг другу, составим план, онлайн или в Ереване.",
    tg_en="Hi! I came from your note about “variant”. I'd like to book a free trial English lesson.",
    tg_ru="Здравствуйте! Я с вашей заметки про «variant». Хочу записаться на бесплатное занятие по английскому.",
    body=body,
)
