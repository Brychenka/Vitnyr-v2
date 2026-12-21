"""/notes/passive/: Igor's LinkedIn post on the passive (December 2026, sent
in chat on 2026-12-21). His: the three groups and their order, What was
happened, the meeting and the report ("сам себя не допишет", the headline),
I born, is called, is located, and Russian hiding the passive. Everything
else is a DRAFT for Igor (SITE-PLAN.md NQ42): the two questions, the other
sentences, the why, the test and the English.

The Russian was written in Russian, not translated from the English, then
edited in three passes (Igor's editor brief, 2026-12-21). His "случить" is
left out: it is a real verb, for mating animals.

Second pass (2026-12-22, at his ask): the questions reworded so they work on
every sentence here, "неважно, кто её начал" (his) as the second one's test,
and the clue in украли / доделали / открыли added to the why.
"""
from lib import both, ear_test, head2, hit, ladder, pull, register, section, tg

D = lambda w: f'<del class="mark--specimen">{w}</del>'
I = lambda w: f'<ins class="mark--target">{w}</ins>'
CUT = lambda w: f'<span class="ear__cut">{w}</span>'


def R(sentence, word):
    return f'<span lang="ru">{sentence.replace(word, hit(word, word), 1)}</span>'


def paras(*ps, lang):
    """A lede of several paragraphs: head2 opens the first <p> and closes the
    last."""
    return f'</p>\n      <p class="reveal" data-l="{lang}">'.join(ps)


# (heading en, ru, rule en, ru, caption en, ru, rows)
GROUPS = [
    ("Never passive", "Пассива не бывает", "question 1 says no", "первый вопрос: нет",
     "Three verbs with no passive", "Три глагола, у которых не бывает пассива", [
         (R("Кнопка исчезла.", "исчезла"), f"The button {I('disappeared')}."),
         (R("Появилась новая ошибка.", "Появилась"), f"A new error {I('appeared')}."),
         (R("Команда состоит из пяти человек.", "состоит"), f"The team {I('consists')} of five people."),
     ]),
    ("Sometimes passive", "Бывает, но не всегда", "question 2 decides", "решает второй вопрос",
     "The same verbs, active and passive", "Одни и те же глаголы в активе и в пассиве", [
         (R("Фильм закончился в десять.", "закончился"), f"The film {I('finished')} at ten."),
         (R("Фильм доделали в 2019-м.", "доделали"), f"The film {I('was finished')} in 2019."),
         (R("Дверь открылась.", "открылась"), f"The door {I('opened')}."),
         (R("Дверь открыли ключом.", "открыли"), f"The door {I('was opened')} with a key."),
     ]),
    ("Passive needed", "Без пассива никак", "easy to forget", "о нём часто забывают",
     "Five sentences that need the passive", "Пять фраз, где нужен пассив", [
         (R("Я родился в 1995 году.", "родился"), f"I {I('was born')} in 1995."),
         (R("Как это называется?", "называется"), f"What {I('is')} it {I('called')}?"),
         (R("Офис находится в центре.", "находится"), f"The office {I('is located')} in the centre."),
         (R("Новую версию ещё тестируют.", "тестируют"), f"The new version {I('is')} still {I('being tested')}."),
         (R("У меня украли телефон.", "украли"), f"My phone {I('was stolen')}."),
     ]),
]


def group(en, ru, rule_en, rule_ru, cap_en, cap_ru, rows):
    return (f'  <h3 class="practice__h reveal"><span data-l="en">{en}</span><span data-l="ru">{ru}</span> '
            f'<span class="practice__rule" data-en="{rule_en}" data-ru="{rule_ru}">{rule_en}</span></h3>\n'
            + register(cap_en, cap_ru, [("In Russian", "По-русски"), ("In English", "По-английски")],
                       [[r, ("register__w", e)] for r, e in rows], cls=" register--pairs"))


# Which would a native speaker say? Five wrong, three right, all DRAFT. Only
# consist comes back from the tables, in a new sentence.
TEST = [
    (f"The train {CUT('was arrived')} late.", False, "«поезд прибыл»", "«поезд прибыл»",
     f"The train {I('arrived')} late."),
    ("The file won’t open.", True, "", "", ""),
    (f"Our gym {CUT('locates')} near the station.", False, "«зал находится»", "«зал находится»",
     f"Our gym {I('is located')} near the station."),
    ("The lesson starts at nine.", True, "", "", ""),
    (f"The course {CUT('is consisted')} of ten lessons.", False, "«курс состоит»", "«курс состоит»",
     f"The course {I('consists')} of ten lessons."),
    (f"The app {CUT('is developing')} by two people.", False, "«приложение разрабатывают»", "«приложение разрабатывают»",
     f"The app {I('is being developed')} by two people."),
    ("This photo was taken in 2019.", True, "", "", ""),
    (f"Prices {CUT('were risen')} again.", False, "«цены выросли»", "«цены выросли»",
     f"Prices {I('rose')} again."),
]

FIGURE = ladder([
    ("Что случилось?", "ru", "you mean", "вы имеете в виду"),
    (f"What {D('was')} happened?", "en", "you say", "вы говорите"),
    (f"What {I('happened')}?", "en", "say", "скажите"),
], "Fig. 1. Events happen by themselves, so {{happen}} has no passive.",
   "Рис. 1. События происходят сами, поэтому у {{happen}} пассива не бывает.", "fig-passive")

MSG_EN = "Hi! I took the test in your note about the passive: {n}/{t}. I’d like a free trial English lesson."
MSG_RU = "Здравствуйте! Мой результат в тесте из заметки про пассив: {n}/{t}. Хочу записаться на бесплатное пробное занятие по английскому."


def body(note):
    words = section("words", "\n".join([
        head2("Two questions for the verb.", "Два вопроса к глаголу.",
              paras("If the sentence starts with whoever does it, there’s nothing to decide: {{I finished the report}} is active. Ask when it starts with the thing: the report, the meeting, the phone.",
                    "[[1. Can you say {{somebody ___ it}}?]] {{Somebody happened it}} is nonsense, so happen has no passive. {{Somebody finished it}} is fine, so go to question two.",
                    "[[2. Did it just happen, or did somebody do it?]] A meeting starts, and it doesn’t matter who started it: {{the meeting started}}. But a report won’t finish itself: {{the report was finished}}.", lang="en"),
              paras("Если фраза начинается с того, кто делает, думать не о чем: {{I finished the report}} — актив. Вопросы нужны, когда на первом месте сам отчёт, встреча или телефон.",
                    "[[1. Можно ли сказать {{somebody ___ it}}?]] {{Somebody happened it}}, «кто-то случился это», — бессмыслица, пассива у happen нет. {{Somebody finished it}} — нормальная фраза, идём ко второму вопросу.",
                    "[[2. Это просто произошло или это кто‑то сделал?]] Встреча началась и началась, неважно, кто её начал: {{the meeting started}}. А отчёт сам себя не допишет: {{the report was finished}}.", lang="ru")),
        *[group(*g) for g in GROUPS],
        '  <p class="note-cite note-cite--but reveal"><span data-l="en">Was born and is located don’t come out of the two questions, so learn them whole. In conversation people often just say “The office is in the centre”. “The meeting was started at ten” isn’t a mistake either, but it draws attention to whoever started it.</span>'
        '<span data-l="ru">Was born и is located этими вопросами не вычислить, их запоминают целиком. В разговоре вместо is located часто хватает is: The office is in the centre. А The meeting was started at ten — не ошибка, но так вы подчёркиваете, что встречу кто-то начал.</span></p>',
    ]))
    why = section("why", "\n".join([
        head2("Don’t trust \u2011ся.", "На «\u2011ся» не надейтесь.",
              "Случиться, “to happen”, and называться, “to be called”, both end in {{-ся}}, yet in English the first is active and the second is passive. The ending won’t tell you which. But Russian does have a clue: украли, “stole”, with nobody named. That usually means a passive in English: {{my phone was stolen}}. [[{{My phone stole}} makes the phone the thief.]]",
              "«Случиться» и «называться» — глаголы на «\u2011ся», но в английском первый стоит в активе, {{happen}}, а второй в пассиве, {{be called}}. По «\u2011ся» этого не понять. Зато есть другая подсказка: «украли», «доделали», «открыли». Что сделали, сказано, а кто — нет. В английском здесь обычно нужен пассив: {{my phone was stolen}}. [[А {{my phone stole}} значит, что телефон сам что\u2011то украл.]]"),
        pull([
            ("случилось", "happened", both("it just happened: active", "просто произошло: актив")),
            ("называется", "is called", both("people call it that: passive", "так называют люди: пассив")),
            ("тестируется", "is being tested", both("somebody is testing it: passive", "кто-то тестирует: пассив")),
            ("украли", "was stolen", both("nobody is named: passive", "не сказано кто: пассив")),
        ]),
        '  <p class="note-cite note-cite--also reveal"><span data-l="en">It isn’t only Russian. German “Was ist passiert?” and Italian “Che cosa è successo?” are built with is, which gives “What is happened?”. Spanish “nací”, I was born, is active, which gives “I born”.</span>'
        '<span data-l="ru">Ошибаются не только русскоязычные. В немецком Was ist passiert? и в итальянском Che cosa è successo? есть глагол «быть», отсюда What is happened? А испанское nací, «я родился», — актив, отсюда I born.</span></p>',
    ]))
    test = section("practice", "\n".join([
        head2("Which would a native speaker say?", "Какие фразы сказал бы носитель?",
              "Pick every sentence that sounds right to you, then check. [[Some are fine, most are not]].",
              "Отметьте все фразы, которые звучат правильно, и проверьте. [[Какие-то в порядке, большинство — нет]]."),
        "  <!-- DRAFT for Igor (SITE-PLAN.md NQ42): the test sentences. -->",
        ear_test(TEST, MSG_EN, MSG_RU, tg(note["tg_en"])),
    ]), cls=" sec--ear")
    return "\n\n".join([words, why, test])


NOTE = dict(
    slug="passive",
    # The post's own date and link are Igor's to give (NQ42).
    iso="2026-12-21",
    date_short_en="Dec 2026", date_short_ru="декабрь 2026",
    date_long_en="21 December 2026", date_long_ru="21 декабря 2026",
    from_linkedin=True,
    kind_en="Grammar", kind_ru="Грамматика",
    count_en="the passive · 12 phrases · a test", count_ru="пассив · 12 фраз · тест",
    title_en="The report won’t finish itself.", title_ru="Отчёт сам себя не допишет.",
    short_en="The report won’t finish itself", short_ru="Отчёт сам себя не допишет",
    ledger_spec=f'What {D("was")} happened? <span class="ledger__to" aria-hidden="true">→</span> What {I("happened")}?',
    card_en="The report won’t <em>finish itself.</em>", card_ru="Отчёт сам себя <em>не допишет.</em>",
    card_spec='What <span class="x">was</span> happened?<span class="to">→</span>What <span class="ok">happened</span>?',
    h1_en=["The report won’t", "finish itself."], h1_ru=["Отчёт сам себя", "не допишет."],
    stand_en="On paper everyone understands the passive. In practice people struggle with it, or don’t notice they need it. I’ve spent years polishing explanations and exercises to make it a habit. [[When instinct fails, two questions help.]]",
    stand_ru="На бумаге пассив понимают все, а на практике с ним мучаются или не замечают, что он нужен. Я много лет шлифовал объяснения и упражнения, чтобы он получался сам собой. [[А когда интуиция подводит, выручают два вопроса.]]",
    figure=FIGURE,
    comment="/notes/passive/: Igor's LinkedIn post on the passive, set as a note and expanded. The groups and several examples are his; the rest is a draft for Igor to confirm.",
    title="“What was happened?” When to use the passive — Igor Shatsev",
    title_ru_head="Пассив в английском: когда нужен, а когда нет — Игорь Шацев",
    desc_en="“What was happened?” and “I born in 1995”: the passive turns up where it can’t exist and goes missing where it’s needed. Two questions to decide, twelve sentences and a quick test.",
    desc_ru="«What was happened?» и «I born in 1995»: пассив ставят туда, где его не бывает, и забывают там, где он нужен. Два вопроса для проверки, 12 фраз и короткий тест.",
    og_title="The report won’t finish itself: when to use the passive — Igor Shatsev",
    og_desc="What happened, but I was born. Two questions that tell you when English needs the passive, and a test.",
    og_alt="The report won’t finish itself. A note by Igor Shatsev on the English passive.",
    ld_headline="The report won’t finish itself: when to use the passive",
    contact_lede_en="People will understand you with this mistake, so they rarely correct it. In the trial lesson I’ll tell you where your passives are extra and where they’re missing. [[It’s 30 minutes, and it’s free]]. If we’re a good fit, we agree on a plan, online or in Yerevan.",
    contact_lede_ru="С такой ошибкой вас всё равно поймут, поэтому поправляют редко. На пробном занятии скажу, где пассив у вас лишний, а где его не хватает. [[Это 30 минут, бесплатно, без обязательств]]. Если подойдём друг другу, составим план, онлайн или в Ереване.",
    tg_en="Hi! I came from your note about the passive. I’d like to book a free trial English lesson.",
    tg_ru="Здравствуйте! Я с вашей заметки про пассив. Хочу записаться на бесплатное занятие по английскому.",
    body=body,
)
