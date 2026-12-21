"""/notes/passive/: Igor's LinkedIn post on the passive (December 2026, sent
in chat on 2026-12-21). His: the three groups and their order, What was
happened, the meeting and the report ("сам себя не допишет", the headline),
I born, is called, is located, and Russian hiding the passive. Everything
else is a DRAFT for Igor (SITE-PLAN.md NQ42): the two questions, the other
sentences, the why, the test and the English.

The Russian was written in Russian, not translated from the English, then
edited in three passes (Igor's editor brief, 2026-12-21). His "случить" is
left out: it is a real verb, for mating animals.
"""
from lib import both, ear_test, head2, hit, ladder, pull, register, section, tg

D = lambda w: f'<del class="mark--specimen">{w}</del>'
I = lambda w: f'<ins class="mark--target">{w}</ins>'
CUT = lambda w: f'<span class="ear__cut">{w}</span>'


def R(sentence, word):
    return f'<span lang="ru">{sentence.replace(word, hit(word, word), 1)}</span>'


# (heading en, ru, rule en, ru, caption en, ru, rows)
GROUPS = [
    ("Never passive", "Пассива не бывает", "nobody does it", "никто этого не делает",
     "Three verbs with no passive", "Три глагола, у которых не бывает пассива", [
         (R("Кнопка исчезла.", "исчезла"), f"The button {I('disappeared')}."),
         (R("Появилась новая ошибка.", "Появилась"), f"A new error {I('appeared')}."),
         (R("Команда состоит из пяти человек.", "состоит"), f"The team {I('consists')} of five people."),
     ]),
    ("Sometimes passive", "Бывает, но не всегда", "by itself, or somebody did it?", "само или кто-то сделал?",
     "The same verbs, active and passive", "Одни и те же глаголы в активе и в пассиве", [
         (R("Фильм закончился в десять.", "закончился"), f"The film {I('finished')} at ten."),
         (R("Фильм доделали только в 2019-м.", "доделали"), f"The film {I('was')} only {I('finished')} in 2019."),
         (R("Планы изменились.", "изменились"), f"The plans {I('changed')}."),
         (R("Пароль сменили.", "сменили"), f"The password {I('was changed')}."),
     ]),
    ("Passive needed", "Без пассива никак", "and it gets forgotten", "а его забывают",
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


# Which would a native speaker say? Five wrong, three right, all DRAFT. None
# repeats the hero, the tables or the level test.
TEST = [
    (f"The train {CUT('was arrived')} late.", False, "«поезд прибыл»", "«поезд прибыл»",
     f"The train {I('arrived')} late."),
    ("The file won’t open.", True, "", "", ""),
    (f"Our gym {CUT('locates')} near the station.", False, "«зал находится»", "«зал находится»",
     f"Our gym {I('is located')} near the station."),
    ("The shop closes at nine.", True, "", "", ""),
    (f"It {CUT('is depended')} on the price.", False, "«зависит от цены»", "«зависит от цены»",
     f"It {I('depends')} on the price."),
    (f"The app {CUT('is developing')} by two people.", False, "«приложение разрабатывают»", "«приложение разрабатывают»",
     f"The app {I('is being developed')} by two people."),
    ("The tickets were sold in an hour.", True, "", "", ""),
    (f"Prices {CUT('were risen')} again.", False, "«цены выросли»", "«цены выросли»",
     f"Prices {I('have risen')} again."),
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
        head2("Ask the verb two questions.", "Задайте глаголу два вопроса.",
              "First: can somebody do it to something? Try {{somebody ___ it}}. {{Somebody happened it}} is nonsense, so happen has no passive. {{Somebody wrote it}} is fine, so write can have one. Then the second question: does it happen by itself? A meeting will end without any help: {{the meeting ended}}. [[A report won’t finish itself: {{the report was finished}}.]]",
              "Первый: бывает ли у него пассив вообще? Подставьте глагол в {{somebody ___ it}}. {{Somebody happened it}}, «кто-то произошёл это», — бессмыслица: пассива у happen нет. {{Somebody wrote it}}, «кто-то это написал», — нормальная фраза: пассив возможен. Тогда второй вопрос: это происходит само? Встреча закончится сама: {{the meeting ended}}. [[А отчёт сам себя не допишет: {{the report was finished}}.]]"),
        *[group(*g) for g in GROUPS],
        '  <p class="note-cite note-cite--but reveal"><span data-l="en">The two questions won’t give you was born and is located, so learn those whole. Have and cost pass the first question, but in their usual sense they stay active: The ticket cost $20. And The meeting was started at ten isn’t a mistake. It just sounds as if the meeting had a start button.</span>'
        '<span data-l="ru">Was born и is located проще запомнить целиком: вопросы тут не помогут. У have и cost в обычном значении пассива нет, хотя первый вопрос они проходят: The ticket cost $20. А The meeting was started at ten — не ошибка, просто звучит так, будто у встречи есть кнопка «Пуск».</span></p>',
    ]))
    why = section("why", "\n".join([
        head2("One ending, different English.", "По-русски всё на «-ся».",
              "Happen, be called, be tested: in Russian all three simply end in {{-ся}} ({{случиться}}, {{называться}}, {{тестироваться}}). English needs a different form each time, and the Russian verb doesn’t tell you which. Sometimes Russian gives no hint at all. «У меня украли телефон» doesn’t look passive, so it comes out as {{my phone stole}}. [[Now the phone is the thief.]]",
              "«Случиться», «называться», «тестироваться» — просто глаголы на «-ся». В английском каждому нужна своя форма, и по русскому глаголу её не угадать. А иногда подсказки нет совсем: во фразе «у меня украли телефон» пассива не видно, вот и выходит {{my phone stole}}. [[То есть телефон сам что‑то украл.]]"),
        pull([
            ("случилось", "happened", both("by itself: active", "происходит само: актив")),
            ("называется", "is called", both("people call it that: passive", "так называют люди: пассив")),
            ("тестируется", "is being tested", both("somebody is testing it: passive", "кто-то тестирует: пассив")),
            ("родился", "was born", both("learn it whole", "запомнить целиком")),
        ]),
        '  <p class="note-cite note-cite--also reveal"><span data-l="en">It isn’t only Russian. German Was ist passiert? and Italian Che cosa è successo? are built with “is”, and out comes What is happened? Spanish nací, “I was born”, is one active verb, and out comes I born.</span>'
        '<span data-l="ru">Спотыкаются на этом не только русскоязычные. В немецком Was ist passiert? и в итальянском Che cosa è successo? есть глагол «быть», отсюда What is happened? А испанское nací, «я родился», — просто глагол в активе, отсюда I born.</span></p>',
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
    stand_ru="На бумаге пассив понимают все, а на практике с ним мучаются или не замечают, что он нужен. Я много лет шлифовал объяснения и упражнения, чтобы он получался сам собой. [[А когда чутьё подводит, выручают два вопроса.]]",
    figure=FIGURE,
    comment="/notes/passive/: Igor's LinkedIn post on the passive, set as a note and expanded. The groups and several examples are his; the rest is a draft for Igor to confirm.",
    title="“What was happened?” When to use the passive — Igor Shatsev",
    title_ru_head="Пассив в английском: когда нужен, а когда нет — Igor Shatsev",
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
