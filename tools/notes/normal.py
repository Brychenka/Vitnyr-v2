"""/notes/normal/: Igor's LinkedIn post and slide on normal (2 September
2026, read from LinkedIn analytics on 2026-11-28; the text and the slide are
in reference/linkedin-posts/BACKLOG.md #23). The Russian is his post,
lightly cleaned (ты → вы); the English is a translation, a DRAFT for Igor.
What was written for the note is marked DRAFT below (SITE-PLAN.md NQ23).

Planned before building (reference/linkedin-posts/REVIEW.md): the hero is
the post's dialogue as serial's ladder; 01 answers six phrases with
нормально; 02 says what normal does mean and where it is right; the test;
and the contact is the post's own last paragraph, on why a native speaker
can't explain this mistake.
"""
from lib import ear_test, head2, hit, ladder, pull, register, section, tg

D = lambda w: f'<del class="mark--specimen">{w}</del>'
I = lambda w: f'<ins class="mark--target">{w}</ins>'
RU = lambda s: f'<span lang="ru">{s}</span>'
CUT = lambda w: f'<span class="ear__cut">{w}</span>'

# The post's four answers are fine, good, went well, all good. DRAFT for
# Igor: the phrases, and okay and decent.
PHRASES = [
    (RU(f"— Как дела? — {hit('Нормально', 'Нормально')}."), f"{I('Fine')}, thanks."),
    (RU(f"— Как прошло демо? — {hit('Нормально', 'Нормально')}."), f"It {I('went fine')}."),
    (RU(f"Всё {hit('нормально', 'нормально')}?"), f"{I('All good')}?"),
    (RU(f"Да, всё {hit('нормально', 'нормально')}."), f"Yeah, {I('all good')}."),
    (RU(f"{hit('Нормально', 'Нормально')}, если я опоздаю минут на пять?"), f"Is it {I('okay')} if I’m five minutes late?"),
    (RU(f"{hit('нормальная', 'нормальная')} зарплата"), f"a {I('decent')} salary"),
]

# Which would a native speaker say? Five wrong, three right, all DRAFT. The
# right ones use normal for what is usual or as expected, and none repeats
# the why's examples (cold review).
TEST = [
    (f"“How did the interview go?” “{CUT('Normal')}.”", False, "«нормально прошло»", "«нормально прошло»",
     f"“How did the interview go?” “It {I('went fine')}.”"),
    ("Is it normal for the build to take twenty minutes?", True, "", "", ""),
    (f"“How are you?” “{CUT('Normal')}, thanks.”", False, "«нормально, спасибо»", "«нормально, спасибо»",
     f"“How are you?” “{I('Fine')}, thanks.”"),
    (f"The meeting was {CUT('normal')}, and we agreed on everything.", False, "«встреча прошла нормально»", "«встреча прошла нормально»",
     f"The meeting {I('went well')}, and we agreed on everything."),
    ("Is this a normal response time for the API?", True, "", "", ""),
    (f"“All good?” “Yeah, {CUT('normal')}.”", False, "«да, нормально»", "«да, нормально»",
     f"“All good?” “Yeah, {I('all good')}.”"),
    (f"“How’s the coffee here?” “{CUT('Normal')}.”", False, "«нормальный кофе»", "«нормальный кофе»",
     f"“How’s the coffee here?” “{I('Not bad')}.”"),
    ("After the outage, everything is back to normal.", True, "", "", ""),
]

FIGURE = ladder([
    ("How did the demo go?", "en", "they ask", "вас спрашивают"),
    (f"{D('Normal')}.", "en", "you say", "вы отвечаете"),
    # The post: «Лид услышал «без патологий».»
    ("Без патологий.", "ru", "they hear", "собеседник слышит"),
    (f"It {I('went fine')}.", "en", "say", "скажите"),
], "Fig. 1. You meant it was okay. They heard a clean bill of health.",
   "Рис. 1. Вы имели в виду «неплохо», а собеседник услышал диагноз.", "fig-normal")

MSG_EN = "Hi! I took the test in your note about “normal”: {n}/{t}. I’d like a free trial English lesson."
MSG_RU = "Здравствуйте! Мой результат в тесте из заметки про «normal»: {n}/{t}. Хочу записаться на бесплатное пробное занятие по английскому."


def body(note):
    words = section("words", "\n".join([
        # The slide's "reference values".
        head2("Fine, good, went well, all good.", "Fine, good, went well, all good.",
              "Those four cover most situations. Fine is the closest to нормально; if it was better than okay, say went well. To ask permission, use okay; for a salary, decent. [[Keep normal for what is usual or as expected.]]",
              "Этих четырёх хватает почти всегда. Ближе всего к «нормально» — fine, а если было лучше, чем просто нормально, говорите went well. Чтобы спросить разрешения, говорят okay, про зарплату — decent. [[А normal оставьте для обычного и ожидаемого.]]"),
        register("Six phrases with нормально, and what English says", "Шесть фраз с «нормально» и как сказать по-английски",
                 [("In Russian", "По-русски"), ("In English", "По-английски")],
                 [[ru, ("register__w", en)] for ru, en in PHRASES], cls=" register--pairs"),
    ]))
    why = section("why", "\n".join([
        # The heading is the slide's last line. DRAFT for Igor: the lede
        # past the post's first sentence, and the three rows.
        head2("A result, not a grade.", "Результат, а не оценка.",
              "Нормально is a grade: it means okay, good enough. Normal isn’t a grade at all: it means usual, as expected, what a doctor says when your tests show nothing wrong. [[So when someone asks how it went, normal says nothing went wrong, and nothing went well either.]] This is where normal is right:",
              "«Нормально» — это оценка: «неплохо», «как надо». А normal вообще не оценка: оно значит «обычный», «как и ожидалось». Так врач говорит об анализах без отклонений. [[Поэтому на вопрос, как всё прошло, normal отвечает: ничего плохого, но и ничего хорошего.]] Вот где normal на месте:"),
        pull([
            ("обычный, как всегда", "normal", "a normal working day"),
            ("в пределах нормы", "normal", "your test results are normal"),
            ("так бывает, это нормально", "normal", "it’s normal to feel nervous"),
        ]),
    ]))
    test = section("practice", "\n".join([
        head2("Which would a native speaker say?", "Какие фразы сказал бы носитель?",
              "Pick every sentence that sounds right to you, then check. [[A few are right, most are not]].",
              "Отметьте все фразы, которые звучат правильно, и проверьте. [[Верных несколько, остальные — нет]]."),
        "  <!-- DRAFT for Igor (SITE-PLAN.md NQ23): the test sentences. -->",
        ear_test(TEST, MSG_EN, MSG_RU, tg(note["tg_en"])),
    ]), cls=" sec--ear")
    return "\n\n".join([words, why, test])


NOTE = dict(
    slug="normal",
    iso="2026-09-02",
    date_short_en="Sep 2026", date_short_ru="сентябрь 2026",
    date_long_en="2 September 2026", date_long_ru="2 сентября 2026",
    linkedin="https://www.linkedin.com/feed/update/urn:li:activity:7500873920661823489/",
    from_linkedin=True,
    kind_en="Vocabulary", kind_ru="Лексика",
    count_en="normal · 6 phrases · a test", count_ru="normal · 6 фраз · тест",
    title_en="Normal is for lab results.", title_ru="Normal — это про анализы.",
    short_en="Normal is for lab results", short_ru="Normal — это про анализы",
    ledger_spec=f'{D("Normal")}. <span class="ledger__to" aria-hidden="true">→</span> It {I("went fine")}.',
    card_en="Normal is <em>for lab results.</em>", card_ru="Normal — <em>это про анализы.</em>",
    card_v=2,  # the first card said "It went well."
    card_spec='<span class="x">Normal</span>.<span class="to">→</span>It <span class="ok">went fine</span>.',
    # DRAFT: from the post's first line and the slide.
    h1_en=["Normal", "is for lab results."], h1_ru=["Normal —", "это про анализы."],
    # The post's first line and its why, then the slide's four answers.
    stand_en="Normal is what a doctor says about your blood tests. In Russian, {{нормально}} is the default positive answer; in English, {{normal}} as an answer to “How did it go?” sounds like a medical report. [[Say fine, good, went well or all good instead.]]",
    stand_ru="Normal — это то, что врач говорит про ваши анализы. В русском «нормально» — дефолтный положительный ответ, а в английском {{normal}} в ответ на «Как прошло?» звучит как медицинское заключение. [[Лучше сказать fine, good, went well или all good.]]",
    figure=FIGURE,
    comment="/notes/normal/: Igor's LinkedIn post and slide on normal, set as a note. The Russian is his post, lightly cleaned; the English is a translation, a draft for Igor to confirm.",
    title="“How did it go?” “Normal.” Normal vs fine — Igor Shatsev",
    title_ru_head="«Нормально» по-английски: normal или fine? — Игорь Шацев",
    desc_en="“How did the demo go?” “Normal.” To a native speaker that sounds like a test result. What to say instead (fine, good, went well, all good), six phrases with нормально, and a quick test.",
    desc_ru="Как сказать «нормально» по-английски: normal звучит как результат анализов. Что говорить вместо него (fine, good, went well, all good), шесть фраз и короткий тест.",
    og_title="Normal is for lab results: normal vs fine — Igor Shatsev",
    og_desc="Answer “How did it go?” with “Normal” and you sound like a lab report. Say fine, good, went well or all good. Six phrases and a test.",
    og_alt="Normal is for lab results. A note by Igor Shatsev on the word normal.",
    ld_headline="Normal is for lab results: what to say instead of normal",
    # The post's last paragraph.
    contact_lede_en="A native speaker will catch this mistake but can’t explain where it comes from: for that, you need to know Russian. They’ll say it “sounds a bit off”. Honest, and useless. In the trial lesson I’ll show you where your mistakes come from. [[It’s 30 minutes, and it’s free]]. If we’re a good fit, we agree on a plan, online or in Yerevan.",
    contact_lede_ru="Носитель эту ошибку заметит, но объяснить, откуда она взялась, не сможет: для этого нужно знать русский. Он скажет «sounds a bit off». Честно и бесполезно. На пробном занятии я покажу, откуда берутся ваши ошибки. [[Это 30 минут, бесплатно, без обязательств]]. Если подойдём друг другу, составим план, онлайн или в Ереване.",
    tg_en="Hi! I came from your note about “normal”. I'd like to book a free trial English lesson.",
    tg_ru="Здравствуйте! Я с вашей заметки про «normal». Хочу записаться на бесплатное пробное занятие по английскому.",
    body=body,
)
