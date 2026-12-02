"""/notes/will-be/: Igor's LinkedIn post on be after will (10 August 2026,
read from LinkedIn analytics on 2026-11-29; the text is in
reference/linkedin-posts/BACKLOG.md #35). The post's picture is a stock
image, not Igor's, so the note uses none of it. The Russian standfirst is
his post, lightly cleaned; the English is a translation. His two examples
and his explanation of each are his. Everything else written for the note
is a DRAFT for Igor (SITE-PLAN.md NQ37).

Planned before building (reference/linkedin-posts/REVIEW.md): hear's ladder
hero, eight sentences with будет in the table, his explanations in the why
with four pull rows, the ear test in both directions.
"""
from lib import both, ear_test, head2, hit, ladder, pull, register, section, tg

D = lambda w: f'<del class="mark--specimen">{w}</del>'
I = lambda w: f'<ins class="mark--target">{w}</ins>'
CUT = lambda w: f'<span class="ear__cut">{w}</span>'


def R(sentence, word):
    return f'<span lang="ru">{sentence.replace(word, hit(word, word), 1)}</span>'


# His "I'll be there in 5 minutes" and seven more (DRAFT).
PHRASES = [
    (R("Это будет происходить каждый день.", "будет"), f"It {I('will happen')} every day."),
    (R("Мы будем обсуждать это завтра.", "будем"), f"We {I('will discuss')} it tomorrow."),
    (R("Завтра будет дождь.", "будет"), f"It {I('will rain')} tomorrow."),
    (R("Он будет работать из дома.", "будет"), f"He {I('will work')} from home."),
    (R("Я буду там через пять минут.", "буду"), f"I {I('will be')} there in five minutes."),
    (R("Отчёт будет готов в пятницу.", "будет"), f"The report {I('will be')} ready on Friday."),
    (R("Она будет рада.", "будет"), f"She {I('will be')} happy."),
    (R("Встреча будет в десять.", "будет"), f"The meeting {I('will be')} at ten."),
]

# Which would a native speaker say? Five wrong, three right, all DRAFT.
# Three have a be too many, two are missing one.
TEST = [
    (f"The meeting will {CUT('be start')} at ten.", False, "«будет начинаться»", "«будет начинаться»",
     f"The meeting will {I('start')} at ten."),
    ("I’ll be there in five minutes.", True, "", "", ""),
    (f"Don’t worry, I will {CUT('ready')} by six.", False, "«буду готов»", "«буду готов»",
     f"Don’t worry, I will {I('be ready')} by six."),
    (f"It will {CUT('be rain')} all weekend.", False, "«будет дождь»", "«будет дождь»",
     f"It will {I('rain')} all weekend."),
    ("She’ll be happy to help.", True, "", "", ""),
    (f"We will {CUT('be discuss')} the budget tomorrow.", False, "«будем обсуждать»", "«будем обсуждать»",
     f"We will {I('discuss')} the budget tomorrow."),
    ("The new office will be bigger.", True, "", "", ""),
    (f"My brother will {CUT('in Yerevan')} next week.", False, "«будет в Ереване»", "«будет в Ереване»",
     f"My brother will {I('be in Yerevan')} next week."),
]

FIGURE = ladder([
    ("Это будет происходить каждый день.", "ru", "you mean", "вы имеете в виду"),
    (f"It will {D('be')} happen every day.", "en", "you say", "вы говорите"),
    (f"It will {I('happen')} every day.", "en", "say", "скажите"),
], "Fig. 1. Happen is already the verb, so be has no job here: {{it will happen}}.",
   "Рис. 1. Happen уже глагол, и be здесь нечего делать: {{it will happen}}.", "fig-will-be")

MSG_EN = "Hi! I took the test in your note about “will be”: {n}/{t}. I’d like a free trial English lesson."
MSG_RU = "Здравствуйте! Мой результат в тесте из заметки про «will be»: {n}/{t}. Хочу записаться на бесплатное пробное занятие по английскому."


def body(note):
    words = section("words", "\n".join([
        head2("Is there another verb?", "Есть ли другой глагол?",
              "Will takes one verb in its base form. If the sentence has a verb of its own, that’s the one: {{will happen}}, {{will rain}}, {{will discuss}}. If it doesn’t, because you’re naming a place, a state or a time, the verb is be: {{will be there}}, {{will be ready}}. [[Will be followed by a bare verb is always wrong.]]",
              "После will идёт один глагол в начальной форме. Если у фразы есть свой глагол, он и встаёт после will: {{will happen}}, {{will rain}}, {{will discuss}}. Если глагола нет и вы называете место, состояние или время, нужен be: {{will be there}}, {{will be ready}}. [[Will be с глаголом в начальной форме — всегда ошибка.]]"),
        register("Eight sentences with будет", "Восемь фраз с «будет»",
                 [("In Russian", "По-русски"), ("In English", "По-английски")],
                 [[ru, ("register__w", en)] for ru, en in PHRASES], cls=" register--pairs"),
        # DRAFT for Igor (NQ37): not in the post.
        '  <p class="note-cite reveal"><span data-l="en">Will be is right before an -ing verb, for something in progress at a moment in the future (I’ll be working at ten; rows 02 and 04 could also be will be discussing and will be working), and in the passive (It will be discussed). The mistake is will be with the bare verb.</span>'
        '<span data-l="ru">Will be верно перед глаголом на -ing, когда действие будет идти в какой-то момент в будущем (I’ll be working at ten; во 2-й и 4-й строках можно и will be discussing, will be working), и в страдательном залоге (It will be discussed). Ошибка — will be с глаголом в начальной форме.</span></p>',
    ]))
    why = section("why", "\n".join([
        # His explanation of both examples.
        head2("Two words, one будет.", "Два слова, одно «будет».",
              "When you translate in your head, will and will be can both come out as будет or буду. In {{it will be happen}}, will didn’t register as будет, so be went in to carry it. In {{I will there in five minutes}}, will already sounded like буду, and a second буду felt like one too many. [[That’s how Russian gets into English grammar.]] Check what follows будет:",
              "Из-за перевода в голове will и will be оба могут значить «будет», «буду». В {{it will be happen}} will не прочиталось как «будет», и be добавили, чтобы в предложении было своё «будет». В {{I will there in five minutes}} will уже прочиталось как «буду», и добавлять be, чтобы получилось два «буду», показалось лишним. [[Так русский язык влезает в английскую грамматику.]] Смотрите, что идёт после «будет»:"),
        pull([
            ("будет происходить", "will happen", both("a verb: no be", "глагол — без be")),
            ("будет дождь", "will rain", both("rain is the verb", "rain — глагол")),
            ("буду там", "will be there", both("a place: be", "место — нужен be")),
            ("будет готов", "will be ready", both("a state: be", "состояние — нужен be")),
        ]),
    ]))
    test = section("practice", "\n".join([
        head2("Which would a native speaker say?", "Какие фразы сказал бы носитель?",
              "Pick every sentence that sounds right to you, then check. [[Some are fine, most are not]].",
              "Отметьте все фразы, которые звучат правильно, и проверьте. [[Какие-то в порядке, большинство — нет]]."),
        "  <!-- DRAFT for Igor (SITE-PLAN.md NQ37): the test sentences. -->",
        ear_test(TEST, MSG_EN, MSG_RU, tg(note["tg_en"])),
    ]), cls=" sec--ear")
    return "\n\n".join([words, why, test])


NOTE = dict(
    slug="will-be",
    iso="2026-08-10",
    date_short_en="Aug 2026", date_short_ru="август 2026",
    date_long_en="10 August 2026", date_long_ru="10 августа 2026",
    linkedin="https://www.linkedin.com/feed/update/urn:li:activity:7492613236169576449/",
    from_linkedin=True,
    kind_en="Grammar", kind_ru="Грамматика",
    count_en="will be · 8 phrases · a test", count_ru="will be · 8 фраз · тест",
    title_en="After will, one verb.", title_ru="После will — один глагол.",
    short_en="After will, one verb", short_ru="После will — один глагол",
    ledger_spec=f'it will {D("be")} happen <span class="ledger__to" aria-hidden="true">→</span> it will {I("happen")}',
    card_en="After will, <em>one verb.</em>", card_ru="После will — <em>один глагол.</em>",
    card_spec='it will <span class="x">be</span> happen<span class="to">→</span>it will <span class="ok">happen</span>',
    # DRAFT in both languages.
    h1_en=["After will, one verb.", "Be is a verb too."], h1_ru=["После will — один глагол.", "Be — тоже глагол."],
    # The post's opening, cleaned. The English is a DRAFT.
    stand_en="I keep a document of my clients’ most common mistakes. One turns up for almost everyone, at every level: {{be}} after will, either extra or missing. [[It will happen; I will be there.]]",
    stand_ru="Я веду документ, куда записываю частые ошибки клиентов. Одна из самых частых, почти у всех и на любом уровне: лишнее или пропущенное {{be}} после will. [[It will happen, но I will be there.]]",
    figure=FIGURE,
    comment="/notes/will-be/: Igor's LinkedIn post on be after will, set as a note. The Russian standfirst is his post, lightly cleaned; the rest is a draft for Igor to confirm.",
    title="“It will be happen”? Will or will be — Igor Shatsev",
    title_ru_head="Будущее время: will или will be? — Igor Shatsev",
    desc_en="“It will be happen” and “I will there”: be after will, extra or missing, is one of the commonest mistakes at every level. When to use will be, eight sentences with будет and a quick test.",
    desc_ru="«It will be happen» и «I will there»: лишнее или пропущенное be после will. Когда нужно will be, восемь фраз с «будет» и короткий тест.",
    og_title="After will, one verb: will or will be — Igor Shatsev",
    og_desc="It will happen, but I will be there. When will needs be, eight sentences and a test.",
    og_alt="After will, one verb. A note by Igor Shatsev on will and will be.",
    ld_headline="After will, one verb: will or will be",
    contact_lede_en="Small words like be slip in or drop out when a Russian sentence runs underneath, and you rarely hear it yourself. In the trial lesson I’ll catch them as you talk. [[It’s 30 minutes, free, no strings attached]]. If we’re a good fit, we agree on a plan, online or in Yerevan.",
    contact_lede_ru="Маленькие слова вроде be то вставляются лишний раз, то пропадают, когда в голове звучит русская фраза, и сами вы этого обычно не слышите. На пробном занятии я буду замечать их прямо по ходу разговора. [[Это 30 минут, бесплатно, без обязательств]]. Если подойдём друг другу, составим план, онлайн или в Ереване.",
    tg_en="Hi! I came from your note about “will be”. I’d like to book a free trial English lesson.",
    tg_ru="Здравствуйте! Я с вашей заметки про «will be». Хочу записаться на бесплатное занятие по английскому.",
    body=body,
)
