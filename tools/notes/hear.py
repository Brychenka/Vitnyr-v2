"""/notes/hear/: Igor's LinkedIn post and three-page carousel "Are you
hear?" (11 September 2026, read from LinkedIn analytics on 2026-11-28; the
text and the pages are in reference/linkedin-posts/BACKLOG.md #24). The
Russian is his post and slides, lightly cleaned (ты → вы); the English is a
translation, a DRAFT for Igor. What was written for the note is marked DRAFT
below (SITE-PLAN.md NQ24).

Planned before building (reference/linkedin-posts/REVIEW.md): the hero is
the mistake as serial's ladder; 01 is page 3's four answers; 02 is page 2's
two anchors, then other verbs that work like hear; the test; the contact.
"""
from lib import ear_test, head2, hit, ladder, pull, register, section, strong, tg

D = lambda w: f'<del class="mark--specimen">{w}</del>'
I = lambda w: f'<ins class="mark--target">{w}</ins>'
RU = lambda s: f'<span lang="ru">{s}</span>'
CUT = lambda w: f'<span class="ear__cut">{w}</span>'

# The first four are page 3's answers, in its order; the Russian for each
# follows its gloss. DRAFT for Igor: the Russian, and the last two rows.
PHRASES = [
    (RU(f"Вы меня {hit('слышите', 'слышите')}?"), f"{I('Can')} you hear me?"),
    (RU(f"Вы меня {hit('услышали', 'услышали')}?"), f"{I('Do')} you hear me?"),
    (RU(f"{hit('Слышу', 'Слышу')} вас."), f"I {I('hear')} you."),
    (RU(f"Теперь вас {hit('слышно', 'слышно')}."), f"I {I('can hear')} you now."),
    (RU(f"Вас не {hit('слышно', 'слышно')}."), f"I {I('can’t hear')} you."),
    (RU(f"Простите, не {hit('расслышал', 'расслышал')}."), f"Sorry, I {I('didn’t hear')} that."),
]

# Which would a native speaker say? Five wrong, three right, all DRAFT, all
# on a call. The wrong ones put a stray be before hear, see, know,
# understand and remember; none repeats the hero or the table (cold review).
# Not "Are you agree?": «согласен» is its own mistake, parked as a note.
TEST = [
    (f"Sorry, {CUT('I’m not hear')} you. You’re on mute.", False, "«я вас не слышу»", "«я вас не слышу»",
     f"Sorry, {I('I can’t hear')} you. You’re on mute."),
    ("Can you see the chat?", True, "", "", ""),
    (f"Wait, {CUT('are you see')} my screen?", False, "«видите мой экран?»", "«видите мой экран?»",
     f"Wait, {I('can you see')} my screen?"),
    (f"{CUT('Are you know')} where the link is?", False, "«знаете, где ссылка?»", "«знаете, где ссылка?»",
     f"{I('Do you know')} where the link is?"),
    ("I can’t see your screen yet.", True, "", "", ""),
    (f"{CUT('Are you understand')} the task?", False, "«понимаете задачу?»", "«понимаете задачу?»",
     f"{I('Do you understand')} the task?"),
    ("Do you need the link again?", True, "", "", ""),
    (f"{CUT('Are you remember')} the file name?", False, "«помните, как называется файл?»", "«помните, как называется файл?»",
     f"{I('Do you remember')} the file name?"),
]

FIGURE = ladder([
    ("Слышите меня?", "ru", "you mean", "вы имеете в виду"),
    (f"{D('Are')} you hear me?", "en", "you say", "вы говорите"),
    (f"{I('Can')} you hear me?", "en", "say", "скажите"),
], "Fig. 1. The are comes from continuous, the hear from simple. Together they make neither.",
   "Рис. 1. Are взято из continuous, hear — из simple. Вместе получается ни то ни другое.", "fig-hear")

MSG_EN = "Hi! I took the test in your note about “hear”: {n}/{t}. I’d like a free trial English lesson."
MSG_RU = "Здравствуйте! Мой результат в тесте из заметки про «hear»: {n}/{t}. Хочу записаться на пробное занятие по английскому."


def body(note):
    words = section("words", "\n".join([
        # Page 3, «Как правильно», and its last line.
        head2("Hear rarely takes -\u2060ing.", "Hear почти не ставят в continuous.",
              "To check the mic on a call, use can: {{Can you hear me?}} The answer is {{Yes, I can hear you}}, or just {{I hear you}}. [[{{Do you hear me?}} asks whether your point landed, and it sounds stern.]]",
              "Когда на созвоне проверяют микрофон, спрашивают с can: {{Can you hear me?}} Отвечают {{Yes, I can hear you}} или просто {{I hear you}}. [[{{Do you hear me?}} — это уже про смысл: дошло ли. И звучит жёстко.]]"),
        register("Six phrases with слышать, and what English says", "Шесть фраз со «слышать» и как сказать по-английски",
                 [("In Russian", "По-русски"), ("In English", "По-английски")],
                 [[ru, ("register__w", en)] for ru, en in PHRASES], cls=" register--pairs"),
        # DRAFT for Igor (NQ24): not on the slides.
        '  <p class="note-cite note-cite--also reveal"><span data-l="en">Outside a mic check, I hear you usually means I get your point, often before a but. ' + strong("To check politely that someone got what you said, ask {{Did you catch that?}}") + '</span>'
        '<span data-l="ru">Вне проверки микрофона I hear you обычно значит «я понимаю, о чём вы», и часто за ним следует but. ' + strong("Чтобы вежливо уточнить, всё ли расслышали, спросите {{Did you catch that?}}") + '</span></p>',
    ]))
    why = section("why", "\n".join([
        # Page 2, «Два якоря, которые тянут в разные стороны»; the post
        # calls them «2 противоборствующие силы». DRAFT for
        # Igor: the three verbs after it.
        head2("Two forces pull in opposite directions.", "Две силы тянут в разные стороны.",
              "The first is “now”. In Russian, {{слышите меня?}} feels like something happening right now, so the brain reaches for continuous, and for are. The second is the verb itself: {{hear}} is a stative verb and almost never takes -\u2060ing, so your ear has no pattern for {{are you hearing}}, and the -\u2060ing stays off. [[One force adds are, the other blocks -\u2060ing, and the form is left half-built both ways.]] See, understand and know also resist -\u2060ing:",
              "Первая — «сейчас». По-русски {{слышите меня?}} ощущается как процесс в моменте, и мозг тянется к continuous, то есть к are. Вторая — сам глагол: {{hear}} — stative verb и в continuous почти не встречается, поэтому {{are you hearing}} вы почти не слышали и -\u2060ing не добавляете. [[Одна сила добавляет are, вторая не даёт добавить -\u2060ing, и получается форма, недоделанная в обе стороны.]] See, understand и know тоже не любят -\u2060ing:"),
        pull([
            ("видеть", "see", "Can you see the slides?"),
            ("понимать", "understand", "I understand."),
            ("знать", "know", "I know."),
        ]),
    ]))
    test = section("practice", "\n".join([
        head2("Which would a native speaker say?", "Какие фразы сказал бы носитель?",
              "Pick every sentence that sounds right to you, then check. [[Watch for a stray are or am]].",
              "Отметьте все фразы, которые звучат правильно, и проверьте. [[Следите за лишними are и am]]."),
        "  <!-- DRAFT for Igor (SITE-PLAN.md NQ24): the test sentences. -->",
        ear_test(TEST, MSG_EN, MSG_RU, tg(note["tg_en"])),
    ]), cls=" sec--ear")
    return "\n\n".join([words, why, test])


NOTE = dict(
    slug="hear",
    iso="2026-09-11",
    date_short_en="Sep 2026", date_short_ru="сентябрь 2026",
    date_long_en="11 September 2026", date_long_ru="11 сентября 2026",
    linkedin="https://www.linkedin.com/feed/update/urn:li:activity:7504139289274937344/",
    from_linkedin=True,
    kind_en="Grammar", kind_ru="Грамматика",
    count_en="hear · 6 phrases · a test", count_ru="hear · 6 фраз · тест",
    title_en="Neither continuous nor simple.", title_ru="Ни continuous, ни simple.",
    short_en="Neither continuous nor simple", short_ru="Ни continuous, ни simple",
    ledger_spec=f'{D("Are")} you hear me? <span class="ledger__to" aria-hidden="true">→</span> {I("Can")} you hear me?',
    wall=f'{D("Are")} {I("Can")} you hear me?',
    card_en="Neither continuous <em>nor simple.</em>", card_ru="Ни continuous, <em>ни simple.</em>",
    card_spec='<span class="x">Are</span> you hear me?<span class="to">→</span><span class="ok">Can</span> you hear me?',
    # DRAFT: the post's own line, «Ни cont, ни simple».
    h1_en=["Neither continuous", "nor simple."], h1_ru=["Ни continuous,", "ни simple."],
    # Page 1 and the post's first lines, then page 3's rule. The English is a DRAFT.
    stand_en="“Are you hear me?” “I’m hear you.” Half my lessons start with this mistake, while we check the mics. [[The word you need is can: Can you hear me? I can hear you.]]",
    stand_ru="«Are you hear me?» «I’m hear you.» С этой ошибки начинается каждое второе моё занятие, пока мы проверяем, работают ли микрофоны. [[А нужен здесь can: Can you hear me? I can hear you.]]",
    figure=FIGURE,
    comment="/notes/hear/: Igor's LinkedIn post and carousel on hear, set as a note. The Russian is his post and slides, lightly cleaned; the English is a translation, a draft for Igor to confirm.",
    title="“Are you hear me?” Can you hear me or Do you hear me? — Igor Shatsev",
    title_ru_head="«Слышите меня?» по-английски: Can you hear me или Do you hear me? — Игорь Шацев",
    desc_en="“Are you hear me?” is half present continuous, half present simple. Why Russian speakers say it on calls, what to say instead (Can you hear me? I can hear you.), six phrases and a quick test.",
    desc_ru="Как сказать «слышите меня?» по-английски: откуда берётся «Are you hear me?», чем Can you hear me отличается от Do you hear me, шесть фраз и короткий тест.",
    og_title="Neither continuous nor simple: “Are you hear me?” — Igor Shatsev",
    og_desc="Hear rarely takes -ing. Ask Can you hear me?, answer I can hear you. Six phrases and a test.",
    og_alt="Neither continuous nor simple. A note by Igor Shatsev on “Are you hear me?”.",
    ld_headline="Neither continuous nor simple: why Russian speakers say “Are you hear me?”",
    # DRAFT for Igor.
    contact_lede_en="This one usually turns up in the first minute of a call. In the trial lesson I’ll catch it, and the ones that come after. [[It’s 30 minutes, and it’s free]]. If we’re a good fit, we agree on a plan, online or in Yerevan.",
    contact_lede_ru="Эта ошибка обычно звучит в первую же минуту созвона. На пробном занятии я поймаю её и те, что прозвучат после. [[Это 30 минут, бесплатно, без обязательств]]. Если подойдём друг другу, составим план, онлайн или в Ереване.",
    tg_en="Hi! I came from your note about “hear”. I'd like to book a free trial English lesson.",
    tg_ru="Здравствуйте! Я с вашей заметки про «hear». Хочу записаться на пробное занятие по английскому.",
    body=body,
)
