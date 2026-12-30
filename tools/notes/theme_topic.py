"""/notes/theme-topic/: Igor's LinkedIn post and eight-page carousel "Theme
vs Topic" (3 September 2026, read from LinkedIn analytics on 2026-11-28;
the text and the pages are in reference/linkedin-posts/BACKLOG.md #27, the
files in page order). The Russian is his post and slides, lightly cleaned
(ты → вы); the English is a translation, a DRAFT for Igor. What was written
for the note is marked DRAFT below (SITE-PLAN.md NQ26).

Planned before building (reference/linkedin-posts/REVIEW.md): the hero is
page 01's meeting question as serial's ladder; 01 is pages 02 and 04 as
eight phrases; 02 is the calque and page 02's meanings; the test starts
from page 05's four gaps.
"""
from lib import both, ear_test, head2, hit, ipa, ladder, pull, register, section, tg

D = lambda w: f'<del class="mark--specimen">{w}</del>'
I = lambda w: f'<ins class="mark--target">{w}</ins>'
RU = lambda s: f'<span lang="ru">{s}</span>'
CUT = lambda w: f'<span class="ear__cut">{w}</span>'

# All eight are from pages 02, 03 and 04 (the subject line is page 06's
# answer 4). DRAFT for Igor: the Russian for each.
PHRASES = [
    (RU(f"{hit('Тема', 'Тема')} разговора"), f"the {I('topic')}, the {I('subject')}"),
    (RU(f"Сменить {hit('тему', 'тему')}"), f"change the {I('subject')}"),
    (RU(f"Вернуться к {hit('теме', 'теме')}"), f"get back on {I('topic')}"),
    (RU(f"Не отходить от {hit('темы', 'темы')}"), f"stay on {I('topic')}"),
    (RU(f"{hit('Тема', 'Тема')} письма"), f"the {I('subject')} line"),
    (RU(f"Тёмная {hit('тема', 'тема')}"), f"dark {I('theme')} " + both("(or dark mode)", "(или dark mode)")),
    (RU(f"{hit('Тема', 'Тема')} рекламной кампании"), f"the campaign {I('theme')}"),
    (RU(f"{hit('Тема', 'Тема')} конференции"), f"the {I('theme')} of the conference"),
]

# Which would a native speaker say? Page 05's sentences are items 1, 2 and 4
# (its Russian gaps put into English); the rest are DRAFT. Its fourth, "Sorry,
# wrong subject. I replied to the wrong thread", is out: a wrong thread isn't a
# wrong subject line, so item 6 is an email with no subject. Not
# "discuss this theme": Agile and UX research use theme there (cold review).
# Five wrong, three right.
TEST = [
    (f"Can we get back on {CUT('theme')}?", False, "«вернуться к теме»", "«вернуться к теме»",
     f"Can we get back on {I('topic')}?"),
    ("I switched my editor to the dark theme.", True, "", "", ""),
    (f"Let’s change the {CUT('theme')}. This is getting awkward.", False, "«сменить тему»", "«сменить тему»",
     f"Let’s change the {I('subject')}. This is getting awkward."),
    ("The theme of this ad campaign is nostalgia.", True, "", "", ""),
    (f"We’re going off {CUT('theme')} again.", False, "«опять ушли от темы»", "«опять ушли от темы»",
     f"We’re going off {I('topic')} again."),
    (f"Your last email had no {CUT('theme')}.", False, "«письмо без темы»", "«письмо без темы»",
     f"Your last email had no {I('subject line')}."),
    ("The party had a 1920s theme.", True, "", "", ""),
    (f"I’m not an expert on this {CUT('theme')}.", False, "«не эксперт в этой теме»", "«не эксперт в этой теме»",
     f"I’m not an expert on this {I('topic')}."),
]

FIGURE = ladder([
    (f"What’s the {D('theme')} of today’s meeting?", "en", "you say", "вы говорите"),
    # Page 01: «Звучит как вопрос про художественный замысел митинга.»
    ("В чём <em>художественный замысел</em> встречи?", "ru", "they hear", "собеседник слышит"),
    (f"What’s the {I('topic')} of today’s meeting?", "en", "say", "скажите"),
], "Fig. 1. One word, and the question is a different one.",
   "Рис. 1. Одно слово — и вопрос уже другой.", "fig-theme-topic")

MSG_EN = "Hi! I took the test in your note about “theme” and “topic”: {n}/{t}. I’d like a free trial English lesson."
MSG_RU = "Здравствуйте! Мой результат в тесте из заметки про «theme» и «topic»: {n}/{t}. Хочу записаться на бесплатное пробное занятие по английскому."


def body(note):
    words = section("words", "\n".join([
        # Page 02's heading; page 03's line.
        head2("Two different words.", "Два разных слова.",
              "Topic and subject are what a meeting, an email or a call is about. Theme is an idea that ties something bigger together: a book, a campaign, a whole conference. Each talk at the conference has its own topic. Theme is also a look or a style, like a dark theme in an app or the theme of a party. [[Russian has one word; in English, the choice depends on the meaning.]]",
              "Topic и subject — то, о чём встреча, письмо или созвон. Theme — идея, которая объединяет что-то большое: книгу, кампанию, целую конференцию. А у каждого доклада на конференции — свой topic. Ещё theme — это оформление или стиль: тёмная тема в приложении, тематическая вечеринка. [[Слово в русском одно, а в английском выбор зависит от смысла.]]"),
        register("Eight phrases with тема, and what English says", "Восемь фраз со словом «тема» и как сказать по-английски",
                 [("In Russian", "По-русски"), ("In English", "По-английски")],
                 [[ru, ("register__w", en)] for ru, en in PHRASES], cls=" register--pairs"),
    ]))
    why = section("why", "\n".join([
        # The close's heading; page 04's calque line, page 01's footnote
        # and the close's line as the lede. DRAFT for Igor: the third row.
        head2("Theme won’t impress an interviewer.", "Theme не оценят на собеседовании.",
              "Using theme to mean a topic comes straight from Russian. Nobody will say so out loud; they’ll just decide, for a second, that your English is a step lower than it is. [[It shows you were translating, right when you can least afford it.]] In English the words have different jobs:",
              "Theme в значении «тема разговора» — калька с русского. Вслух вам никто ничего не скажет, просто на секунду решат, что ваш английский на ступеньку ниже, чем на самом деле. [[По этому слову слышно, что вы переводили, и слышно это ровно тогда, когда это меньше всего нужно.]] По-английски у этих слов разная работа:"),
        pull([
            ("сквозная мысль, красная нить", "theme", "the theme of the novel"),
            ("предмет разговора", "topic, subject", "the topic of the meeting"),
            ("оформление", "theme", "a dark theme"),
        ]),
        # DRAFT for Igor (NQ26): the post says people mispronounce it; the
        # slides don't say how.
        f'  <p class="note-cite note-cite--also reveal"><span data-l="en">Theme is said {ipa("/θiːm/")}: th as in think, a long ee, and the final e is silent.</span>'
        f'<span data-l="ru">Theme произносится {ipa("/θiːm/")}: th как в think, долгое «и», e на конце не читается.</span></p>',
    ]))
    test = section("practice", "\n".join([
        # Page 06's last line.
        head2("Which would a native speaker say?", "Какие фразы сказал бы носитель?",
              "Pick every sentence that sounds right to you, then check. [[You know the word. The question is when not to use it]].",
              "Отметьте все фразы, которые звучат правильно, и проверьте. [[Слово вы знаете. Вопрос — слышите ли вы, где у него граница]]."),
        "  <!-- DRAFT for Igor (SITE-PLAN.md NQ26): items 3, 5, 6, 7 and 8. -->",
        ear_test(TEST, MSG_EN, MSG_RU, tg(note["tg_en"])),
    ]), cls=" sec--ear")
    return "\n\n".join([words, why, test])


NOTE = dict(
    slug="theme-topic",
    iso="2026-09-03",
    date_short_en="Sep 2026", date_short_ru="сентябрь 2026",
    date_long_en="3 September 2026", date_long_ru="3 сентября 2026",
    linkedin="https://www.linkedin.com/feed/update/urn:li:activity:7501232577673064448/",
    from_linkedin=True,
    kind_en="Vocabulary", kind_ru="Лексика",
    count_en="theme · topic · 8 phrases · a test", count_ru="theme · topic · 8 фраз · тест",
    title_en="Change the subject, not the theme.", title_ru="Тема разговора — не theme.",
    short_en="Change the subject, not the theme", short_ru="Тема разговора — не theme",
    ledger_spec=f'change the {D("theme")} <span class="ledger__to" aria-hidden="true">→</span> change the {I("subject")}',
    wall=f'change the {D("theme")} {I("subject")}',
    card_en="Change the subject, <em>not the theme.</em>", card_ru="Тема разговора — <em>не theme.</em>",
    card_spec='change the <span class="x">theme</span><span class="to">→</span>change the <span class="ok">subject</span>',
    # DRAFT: from the post's question and page 04's change the subject.
    h1_en=["Change the subject,", "not the theme."], h1_ru=["Тема разговора —", "не theme."],
    # The post, cleaned: its first lines, then its two definitions. The English is a DRAFT.
    stand_en="Most of the people I work with love the word theme. That love doesn’t help them say it or use it right. [[A theme is an idea that runs through a book, a film or a project. An everyday meeting, email or call has a topic, or a subject.]]",
    stand_ru="Подавляющее большинство людей, с которыми я работаю, любят слово theme. Но эта любовь не помогает правильно его произносить и использовать. [[Theme — сквозная мысль, которая красной нитью проходит через книгу, фильм или проект, а у обычной встречи, письма или созвона — topic или subject.]]",
    figure=FIGURE,
    comment="/notes/theme-topic/: Igor's LinkedIn post and carousel on theme and topic, set as a note. The Russian is his post and slides, lightly cleaned; the English is a translation, a draft for Igor to confirm.",
    title="“What’s the theme of the meeting?” Theme vs topic — Igor Shatsev",
    title_ru_head="Тема по-английски: theme, topic или subject? — Игорь Шацев",
    desc_en="Russian тема is more than one English word: a topic or subject is what a meeting, an email or a call is about, and a theme is the idea running through a work, or a look (a dark theme). Eight phrases with тема and a quick test.",
    desc_ru="Как сказать «тема» по-английски: theme, topic или subject? Тема разговора — topic или subject, а theme — сквозная мысль или оформление. Восемь фраз и короткий тест.",
    og_title="Change the subject, not the theme: theme vs topic — Igor Shatsev",
    og_desc="A topic is what you talk about. A theme runs through a work, or it’s a look. Eight phrases with тема and a test.",
    og_alt="Change the subject, not the theme. A note by Igor Shatsev on theme and topic.",
    ld_headline="Change the subject, not the theme: theme, topic and subject",
    # DRAFT for Igor.
    contact_lede_en="Mistakes like this are easier to hear from the outside. In the trial lesson I’ll tell you which ones you make. [[It’s 30 minutes, and it’s free]]. If we’re a good fit, we agree on a plan, online or in Yerevan.",
    contact_lede_ru="Такие ошибки проще услышать со стороны. На пробном занятии скажу, какие из них есть у вас. [[Это 30 минут, бесплатно, без обязательств]]. Если подойдём друг другу, составим план, онлайн или в Ереване.",
    tg_en="Hi! I came from your note about “theme” and “topic”. I'd like to book a free trial English lesson.",
    tg_ru="Здравствуйте! Я с вашей заметки про «theme» и «topic». Хочу записаться на бесплатное пробное занятие по английскому.",
    body=body,
)
