"""/notes/percent/: Igor's LinkedIn post and two-page carousel "Percent vs
Percentage" (26 August 2026, read from LinkedIn analytics on 2026-11-28;
the text and both pages are in reference/linkedin-posts/BACKLOG.md #30).
The Russian is his post, lightly cleaned (ты → вы); the slides are in
English. The English of the post is a translation, a DRAFT for Igor. What
was written for the note is marked DRAFT below (SITE-PLAN.md NQ28).

Planned before building (reference/linkedin-posts/REVIEW.md): the hero is
page 01's second sentence as serial's ladder; 01 is the post's rule as six
pairs; 02 is page 02's portion trick; the test starts from page 01's five
gaps.
"""
from lib import both, ear_test, head2, ladder, pull, register, section, strong, tg

D = lambda w: f'<del class="mark--specimen">{w}</del>'
I = lambda w: f'<ins class="mark--target">{w}</ins>'
CUT = lambda w: f'<span class="ear__cut">{w}</span>'

# The same frame on both sides. Row 1 is the post's pair, row 2 page 01's
# budget sentence; the other four are DRAFT for Igor (NQ28).
PAIRS = [
    ("Only 15 <b>percent</b> of the team finished early.", "A small <b>percentage</b> of the team finished early."),
    ("Only 5 <b>percent</b> of the budget was spent on ads.", "A small <b>percentage</b> of the budget was spent on ads."),
    ("About 40 <b>percent</b> of our traffic is mobile.", "What <b>percentage</b> of our traffic is mobile?"),
    ("The fee is 2 <b>percent</b> of the price.", "The fee is a <b>percentage</b> of the price."),
    ("Only 10 <b>percent</b> of users open the settings.", "Only a tiny <b>percentage</b> of users open the settings."),
    ("80% (eighty <b>percent</b>) of the tests pass.", "A high <b>percentage</b> of the tests pass."),
]

# Which would a native speaker say? Items 1-5 are page 01's five sentences
# (3 and 5 lightly reworded after the final read),
# with page 02's answers (3 kept right: "what percent" is American usage
# too, so it can't be the wrong one); 6-8 are DRAFT, none a table row. Four wrong, four right.
TEST = [
    ("Only 15 percent of applicants passed the entrance exam.", True, "", "", ""),
    (f"A high {CUT('percent')} of corporate clients requested a full refund.", False, "«высокий процент»", "«высокий процент»",
     f"A high {I('percentage')} of corporate clients requested a full refund."),
    ("What percentage of employees in your company work remotely?", True, "", "", ""),
    (f"A small {CUT('percent')} of the overall budget was spent on ads.", False, "«небольшой процент»", "«небольшой процент»",
     f"A small {I('percentage')} of the overall budget was spent on ads."),
    (f"The company’s revenue grew by 20 {CUT('percentage')} last quarter.", False, "«на 20 процентов»", "«на 20 процентов»",
     f"The company’s revenue grew by 20 {I('percent')} last quarter."),
    ("A large percentage of the files were corrupted.", True, "", "", ""),
    (f"Nearly 60 {CUT('percentage')} of respondents said yes.", False, "«почти 60 процентов»", "«почти 60 процентов»",
     f"Nearly 60 {I('percent')} of respondents said yes."),
    ("Our conversion rate is 3 percent.", True, "", "", ""),
]

FIGURE = ladder([
    # Page 01's sentence 2, shortened.
    (f"A high {D('percent')} of clients asked for a refund.", "en", "you say", "вы говорите"),
    (f"A high {I('percentage')} of clients asked for a refund.", "en", "say", "скажите"),
    (f"Only 15 {I('percent')} of clients asked for a refund.", "en", "with a number", "с числом"),
], "Fig. 1. No number, percentage. With a number, percent.",
   "Рис. 1. Без числа — percentage, с числом — percent.", "fig-percent")

MSG_EN = "Hi! I took the test in your note about “percent” and “percentage”: {n}/{t}. I’d like a free trial English lesson."
MSG_RU = "Здравствуйте! Мой результат в тесте из заметки про «percent» и «percentage»: {n}/{t}. Хочу записаться на бесплатное пробное занятие по английскому."


def body(note):
    words = section("words", "\n".join([
        # The post's rule and its two examples.
        head2("With a number, percent. Without one, percentage.", "С числом — percent. Без числа — percentage.",
              "{{Percent}} always follows a number: 15 percent, or 15%. {{Percentage}} is the word when no number comes before it: a high percentage, what percentage. [[Look for a number right before the word.]]",
              "{{Percent}} всегда идёт после числа: 15 percent, или 15%. {{Percentage}} — когда числа перед словом нет: a high percentage, what percentage. [[Ищите число прямо перед словом.]]"),
        register("Six pairs: percent and percentage", "Шесть пар: percent и percentage",
                 [("Percent: with a number", "Percent: с числом"), ("Percentage: no number", "Percentage: без числа")],
                 [[a, ("register__w", b)] for a, b in PAIRS], cls=" register--pairs"),
        # DRAFT for Igor (NQ28): what the slides leave out.
        '  <p class="note-cite reveal"><span data-l="en">' + strong(
            "What the rule leaves out. In American English you’ll also hear {{a high percent}} and {{what percent}}; many style guides still treat the first as a mistake, and {{percentage}} is safe everywhere. "
            "Percentage does take a number in {{percentage points}}: from 5% to 7% is a rise of two percentage points (a 40 percent rise in relative terms). "
            "And British writing often spells percent as {{per cent}}.")
        + '</span><span data-l="ru">' + strong(
            "Чего правило не говорит. В американском английском можно услышать и {{a high percent}}, и {{what percent}}; первое многие справочники всё же считают ошибкой, а {{percentage}} подходит везде. "
            "С числом percentage встречается в {{percentage points}}, процентных пунктах: с 5% до 7% — это рост на два процентных пункта (а в относительном выражении — на 40%). "
            "А в британских текстах percent часто пишут раздельно: {{per cent}}.")
        + '</span></p>',
    ]))
    why = section("why", "\n".join([
        # The post's why, then page 02's trick.
        head2("Swap in portion.", "Подставьте portion.",
              "In Russian one word, процент, does both jobs, so we treat percent and percentage as the same word without thinking. The quick check: put {{portion}} where the word goes. [[If portion sounds fine, it’s percentage. If it sounds broken, it’s percent.]] One catch: nobody says a high portion. With high or low, try {{proportion}} instead: a high proportion of users sounds fine.",
              "В русском одно слово, «процент», работает в обоих значениях, и мы не задумываясь ставим знак равенства между percent и percentage. Быстрая проверка: подставьте {{portion}} на место этого слова. [[Звучит нормально — значит, percentage. Звучит криво — значит, percent.]] Одна оговорка: a high portion не говорят. С high или low подставляйте {{proportion}}: a high proportion of users звучит нормально."),
        pull([
            ("большой процент пользователей", "a large percentage of users",
             both("“A large portion of users” sounds fine, so percentage.", "«A large portion of users» звучит нормально — значит, percentage.")),
            ("15 процентов пользователей", "15 percent of users",
             both("“15 portion of users” sounds broken, so percent.", "«15 portion of users» звучит криво — значит, percent.")),
            ("Какой процент пользователей?", "What percentage of users?",
             both("“What portion of users?” sounds fine, so percentage.", "«What portion of users?» звучит нормально — значит, percentage.")),
        ]),
    ]))
    test = section("practice", "\n".join([
        # The post: «Проверь себя в слайдах прежде чем читать дальше».
        head2("Which would a native speaker say?", "Какие фразы сказал бы носитель?",
              "Pick every sentence that sounds right to you, then check. [[Find the number first, then the word]].",
              "Отметьте все фразы, которые звучат правильно, и проверьте. [[Сначала найдите число, потом слово]]."),
        "  <!-- DRAFT for Igor (SITE-PLAN.md NQ28): items 6, 7 and 8. -->",
        ear_test(TEST, MSG_EN, MSG_RU, tg(note["tg_en"])),
    ]), cls=" sec--ear")
    return "\n\n".join([words, why, test])


NOTE = dict(
    slug="percent",
    iso="2026-08-26",
    date_short_en="Aug 2026", date_short_ru="август 2026",
    date_long_en="26 August 2026", date_long_ru="26 августа 2026",
    linkedin="https://www.linkedin.com/feed/update/urn:li:activity:7498242861386313728/",
    from_linkedin=True,
    kind_en="Vocabulary", kind_ru="Лексика",
    count_en="percent · percentage · 6 pairs · a test", count_ru="percent · percentage · 6 пар · тест",
    title_en="Percent always takes a number.", title_ru="Percent — всегда с числом.",
    short_en="Percent always takes a number", short_ru="Percent — всегда с числом",
    ledger_spec=f'a high {D("percent")} <span class="ledger__to" aria-hidden="true">→</span> a high {I("percentage")}',
    card_en="Percent always <em>takes a number.</em>", card_ru="Percent — <em>всегда с числом.</em>",
    card_spec='a high <span class="x">percent</span><span class="to">→</span>a high <span class="ok">percentage</span>',
    # The post's rule. The English is a DRAFT.
    h1_en=["Percent always", "takes a number."], h1_ru=["Percent —", "всегда с числом."],
    # The post's first paragraph. The English is a DRAFT.
    stand_en="Recently a client asked me about the difference between percent and percentage. I’d never thought about it, which is exactly why it made a good post. It turns out to be a common mistake. [[As usual, Russian is to blame: процент covers both.]]",
    stand_ru="Недавно один из клиентов спросил меня о разнице между percent и percentage. Я никогда над ней не задумывался, а значит, это хорошая почва для поста. Ошибка, оказывается, частая. [[Виноват, как обычно, русский: «процент» — это и percent, и percentage.]]",
    figure=FIGURE,
    comment="/notes/percent/: Igor's LinkedIn post and carousel on percent and percentage, set as a note. The Russian is his post, lightly cleaned; the English is a translation, a draft for Igor to confirm.",
    title="“A high percent of”? Percent vs percentage — Igor Shatsev",
    title_ru_head="Percent или percentage: в чём разница — Igor Shatsev",
    desc_en="Percent goes with a number (15 percent); percentage is for when there’s no number (a high percentage). Six pairs, a two-second check with portion, and a quick test.",
    desc_ru="Percent или percentage? Percent — с числом (15 percent), percentage — без числа (a high percentage). Шесть пар, проверка за две секунды и короткий тест.",
    og_title="Percent always takes a number: percent vs percentage — Igor Shatsev",
    og_desc="15 percent, but a high percentage. Six pairs, the portion check and a test.",
    og_alt="Percent always takes a number. A note by Igor Shatsev on percent and percentage.",
    ld_headline="Percent always takes a number: percent and percentage",
    # DRAFT for Igor.
    contact_lede_en="This note started with a client’s question. Bring yours: in the trial lesson we’ll go through the words you’re never quite sure about. [[It’s 30 minutes, free, no strings attached]]. If we’re a good fit, we agree on a plan, online or in Yerevan.",
    contact_lede_ru="Эта заметка выросла из вопроса клиента. Приносите свои: на пробном занятии разберём слова, в которых вы не до конца уверены. [[Это 30 минут, бесплатно, без обязательств]]. Если подойдём друг другу, составим план, онлайн или в Ереване.",
    tg_en="Hi! I came from your note about “percent” and “percentage”. I'd like to book a free trial English lesson.",
    tg_ru="Здравствуйте! Я с вашей заметки про «percent» и «percentage». Хочу записаться на бесплатное занятие по английскому.",
    body=body,
)
