"""/notes/perspective/: Igor's LinkedIn post on perspective (December 2026).
The post and the brief are in reference/linkedin-posts/perspective.md. The
English came first and Igor approved it (2026-12-26). The Russian is written
from his post, not translated from the English; a DRAFT for him (SITE-PLAN.md
NQ45), with the options weighed for each line in the brief.

His: the five swaps, the three meanings with their examples, "I have some
perspectives", promising as the one word to remember. The note's: a dead-end
job, prospective, the pro- hint, the test. An editor's and a teacher's read
(2026-12-26, in the brief) took out a promising idea and down the line.
"""
from lib import both, ear_test, head2, hit, ladder, pull, register, section, strong, tg

D = lambda w: f'<del class="mark--specimen">{w}</del>'
I = lambda w: f'<ins class="mark--target">{w}</ins>'
CUT = lambda w: f'<span class="ear__cut">{w}</span>'
RU = lambda s: f'<span lang="ru">{s}</span>'

PHRASES = [
    (RU(hit("Перспективный разработчик", "Перспективный")), f"a {I('promising')} developer"),
    (RU(hit("Перспективный проект", "Перспективный")), f"a {I('promising')} project"),
    (RU(hit("Перспективная работа", "Перспективная")), f"a job with {I('good prospects')}"),
    (RU(hit("У меня есть перспективы.", "перспективы")), f"I have {I('good prospects')}."),
    (RU(hit("Работа без перспектив", "без перспектив")), f"a {I('dead-end')} job"),
    (RU(hit("В перспективе это окупится.", "В перспективе")), f"It’ll pay off {I('in the long run')}."),
]

# Five wrong, three right. None repeats a sentence from the page, so the test
# checks the idea and not the memory.
TEST = [
    (f"She’s a very {CUT('perspective')} designer.", False, "«перспективный дизайнер»", "«перспективный дизайнер»",
     f"She’s a very {I('promising')} designer."),
    ("From the customer’s perspective, the app is slow.", True, "", "", ""),
    (f"There are good {CUT('perspectives')} in this field.", False, "«хорошие перспективы»", "«хорошие перспективы»",
     f"There are good {I('prospects')} in this field."),
    (f"{CUT('In perspective')}, it’ll save us money.", False, "«в перспективе»", "«в перспективе»",
     f"{I('In the long run')}, it’ll save us money."),
    ("Nobody got hurt. Let’s keep it in perspective.", True, "", "", ""),
    (f"This job has no {CUT('perspectives')}.", False, "«нет перспектив»", "«нет перспектив»",
     f"This job has no {I('prospects')}."),
    ("I’ve got a call with a prospective client.", True, "", "", ""),
    (f"It’s our most {CUT('perspective')} market.", False, "«перспективный рынок»", "«перспективный рынок»",
     f"It’s our most {I('promising')} market."),
]

FIGURE = ladder([
    ("У меня есть перспективы.", "ru", "in Russian", "по-русски"),
    (f"I have some {D('perspectives')}.", "en", "you say", "вы говорите"),
    # The post: «нейтив поймёт как «у меня есть несколько точек зрения»».
    ('<span data-l="en">I have several points of view.</span><span data-l="ru" lang="ru">У меня несколько точек зрения.</span>', "en", "they hear", "носитель слышит"),
    (f"I have {I('good prospects')}.", "en", "say instead", "скажите"),
], "Fig. 1. {{Perspective}} is how you see things. {{Prospects}} are what’s ahead.",
   "Рис. 1. {{Perspective}} — как вы смотрите на вещи. {{Prospects}} — что вас ждёт.", "fig-perspective")

MSG_EN = "Hi! I took the test in your note about “perspective”: {n}/{t}. I’d like a free trial English lesson."
MSG_RU = "Здравствуйте! Мой результат в тесте из заметки про «perspective»: {n}/{t}. Хочу записаться на пробное занятие по английскому."


def cite(kind, en, ru):
    return strong(f'  <p class="note-cite note-cite--{kind} reveal"><span data-l="en">{en}</span><span data-l="ru">{ru}</span></p>')


def body(note):
    words = section("words", "\n".join([
        head2("If you learn one word, make it promising.", "Если запоминать одно слово, говорите promising.",
              "{{Promising}} works for people, projects and ideas. [[When you mean the career ahead, say {{good prospects}}]].",
              "Так можно сказать и о человеке, и о проекте, и об идее. [[А когда речь о карьере, нужны {{good prospects}}]]."),
        register("Six phrases with перспектива, and what English says", "Шесть фраз про перспективы и как сказать это по-английски",
                 [("In Russian", "По-русски"), ("In English", "По-английски")],
                 [[ru, ("register__w", en)] for ru, en in PHRASES], cls=" register--pairs"),
        cite("also", "{{Prospective}} won’t help here either: it only means “possible”. {{A prospective client}} hasn’t signed yet, and {{a prospective job}} is one you might get.",
             "Осторожнее и с {{prospective}}: это «потенциальный». {{Prospective client}} ещё ничего не подписал, а на {{prospective job}} вас ещё не взяли."),
    ]))
    why = section("why", "\n".join([
        head2("One word in Russian, two in English.", "В русском одно слово, в английском два.",
              "Перспектива is the depth in a drawing and also the future ahead of you. English uses two words: [[{{perspective}} for the drawing and for how you see things, {{prospects}} for the future]]. Here’s where {{perspective}} is right:",
              "У нас перспектива бывает и на рисунке, и в жизни. По-английски [[рисунок и взгляд на вещи — это {{perspective}}, а говоря про будущее, используем {{prospects}}]]. Вот где {{perspective}} к месту:"),
        pull([
            ("точка зрения", "From my perspective, it’s a bad idea.", both("how you see it", "на мой взгляд")),
            ("трезвый взгляд", "It’s one failed interview. Keep it in perspective.", both("how big it really is", "не делайте из мухи слона")),
            ("в\u00a0рисунке", "The perspective in this drawing is off.", both("перспектива in Russian too", "и по-русски перспектива")),
        ]),
        cite("also", "An easy way to remember: {{prospects}}, {{promising}} and {{prospective}} all start with {{pro-}}, Latin for “forward”. {{Perspective}} doesn’t.",
             "Как запомнить: {{prospects}}, {{promising}} и {{prospective}} — про будущее, и все начинаются с {{pro-}}. На латыни это «вперёд»."),
    ]))
    test = section("practice", "\n".join([
        head2("Which would a native speaker say?", "Какие фразы сказал бы носитель?",
              "Pick every sentence that sounds right to you, then check. [[Perspective isn’t always wrong here]].",
              "Отметьте все фразы, которые звучат правильно, и проверьте. [[Иногда {{perspective}} тут к месту]]."),
        "  <!-- DRAFT for Igor (SITE-PLAN.md NQ45): the test sentences. -->",
        ear_test(TEST, MSG_EN, MSG_RU, tg(note["tg_en"])),
    ]), cls=" sec--ear")
    return "\n\n".join([words, why, test])


NOTE = dict(
    slug="perspective",
    interview=True,   # its mistake stands on /english/interviews/
    iso="2026-12-26",
    date_short_en="Dec 2026", date_short_ru="декабрь 2026",
    date_long_en="26 December 2026", date_long_ru="26 декабря 2026",
    from_linkedin=True,   # the post's own link and date: NQ45
    kind_en="Vocabulary", kind_ru="Лексика",
    count_en="perspective · 6 phrases · a test", count_ru="perspective · 6 фраз · тест",
    title_en="Perspective has no prospects.", title_ru="У perspective нет перспектив.",
    short_en="Perspective has no prospects", short_ru="У perspective нет перспектив",
    ledger_spec=f'a {D("perspective")} project <span class="ledger__to" aria-hidden="true">→</span> a {I("promising")} project',
    card_en="Perspective <em>has no prospects.</em>", card_ru="У perspective <em>нет перспектив.</em>",
    card_spec='a <span class="x">perspective</span> project<span class="to">→</span>a <span class="ok">promising</span> project',
    h1_en=["Perspective", "has no prospects."], h1_ru=["У perspective", "нет перспектив."],
    stand_en="“It’s a perspective job.” I hear this a lot: the word looks just like перспективный. [[But {{perspective}} is about how you see things. For the future, say {{promising}} or {{good prospects}}.]]",
    stand_ru="Часто слышу: «It’s a perspective job». Слово похоже на «перспективный», но имеет другие значения. [[{{Perspective}} — это точка зрения. «Перспективный» по-английски будет {{promising}}, а «перспективы» — {{prospects}}.]]",
    figure=FIGURE,
    comment="/notes/perspective/: Igor's LinkedIn post on perspective, set as a note. The Russian is a draft for Igor to confirm.",
    title="“Perspective job”? Promising, prospects or prospective — Igor Shatsev",
    title_ru_head="Перспективный по-английски: perspective или promising? — Игорь Шацев",
    desc_en="“A perspective job” is a common mistake: perspective is a point of view. Say promising, or a job with good prospects. Six phrases, plus prospective, and a test.",
    desc_ru="Перспективный по-английски — promising, а perspective — точка зрения. Как сказать «перспективная работа», «есть перспективы», «в перспективе». И короткий тест.",
    og_title="Perspective has no prospects: how to say перспективный — Igor Shatsev",
    og_desc="Perspective is a point of view. For перспективный, English says promising or with good prospects. Six phrases and a test.",
    og_alt="Perspective has no prospects. A note by Igor Shatsev on the word perspective.",
    ld_headline="Perspective has no prospects: how to say перспективный in English",
    contact_lede_en="Words like this sound so right that you never think to look them up. In the trial lesson I’ll tell you which ones you use. [[It’s 30 minutes, and it’s free]]. If we’re a good fit, we agree on a plan, online or in Yerevan.",
    contact_lede_ru="Такие слова звучат как родные, и проверять их в голову не приходит. На пробном занятии послушаю, какие проскакивают у вас. [[Это 30 минут, бесплатно, без обязательств]]. Если подойдём друг другу, составим план, онлайн или в Ереване.",
    tg_en="Hi! I came from your note about “perspective”. I’d like to book a free trial English lesson.",
    tg_ru="Здравствуйте! Я с вашей заметки про «perspective». Хочу записаться на пробное занятие по английскому.",
    body=body,
)
