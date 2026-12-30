"""/notes/third-s/: Igor's LinkedIn post on the third-person -s (5 August
2026, read from LinkedIn analytics on 2026-11-29; the text is in
reference/linkedin-posts/BACKLOG.md #36). The post's photo is not used. The
Russian standfirst is his post, lightly cleaned; the English is a
translation. The "final boss" and the three reasons are his. Everything
else written for the note is a DRAFT for Igor (SITE-PLAN.md NQ35).

Planned before building (reference/linkedin-posts/REVIEW.md): hear's ladder
hero (you mean / you say / say), eight sentences in the table, his three
reasons in the why with the spellings as pull rows, the ear test.
"""
from lib import both, ear_test, head2, hit, ladder, pull, register, section, tg

D = lambda w: f'<del class="mark--specimen">{w}</del>'
I = lambda w: f'<ins class="mark--target">{w}</ins>'
RU = lambda s: f'<span lang="ru">{s}</span>'
CUT = lambda w: f'<span class="ear__cut">{w}</span>'
H = lambda w: hit(w, w)

# DRAFT for Igor: the sentences are the note's.
PHRASES = [
    (RU(f"Она {H('работает')} в Ереване."), f"She {I('works')} in Yerevan."),
    (RU(f"Мой брат {H('живёт')} в Берлине."), f"My brother {I('lives')} in Berlin."),
    (RU(f"Он {H('ходит')} в зал по утрам."), f"He {I('goes')} to the gym in the mornings."),
    (RU(f"По вечерам он {H('смотрит')} сериалы."), f"He {I('watches')} TV series in the evenings."),
    (RU(f"Она {H('учит')} испанский."), f"She {I('studies')} Spanish."),
    (RU(f"У него {H('есть')} собака."), f"He {I('has')} a dog."),
    (RU(f"Приложение {H('работает')} без интернета."), f"The app {I('works')} offline."),
    (RU(f"Все это {H('знают')}."), f"Everyone {I('knows')} that."),
]

# Which would a native speaker say? Five wrong, three right, all DRAFT. Two
# wrong ones go the other way (an -s after does, don't for doesn't).
TEST = [
    (f"My sister {CUT('work')} in a bank.", False, "«сестра работает»", "«сестра работает»",
     f"My sister {I('works')} in a bank."),
    ("He lives near the office.", True, "", "", ""),
    (f"The app {CUT('don’t')} work without internet.", False, "«don’t вместо doesn’t»", "«don’t вместо doesn’t»",
     f"The app {I('doesn’t')} work without internet."),
    (f"Everyone {CUT('know')} the answer.", False, "«все знают»", "«все знают»",
     f"Everyone {I('knows')} the answer."),
    ("She studies Spanish at the weekends.", True, "", "", ""),
    (f"Does she {CUT('works')} on Fridays?", False, "«-s после does»", "«-s после does»",
     f"Does she {I('work')} on Fridays?"),
    ("My boss never answers emails after six.", True, "", "", ""),
    (f"He {CUT('go')} to the gym every morning.", False, "«ходит в зал»", "«ходит в зал»",
     f"He {I('goes')} to the gym every morning."),
]

FIGURE = ladder([
    ("Она работает в Ереване.", "ru", "you mean", "вы имеете в виду"),
    (f"She {D('work')} in Yerevan.", "en", "you say", "вы говорите"),
    (f"She {I('works')} in Yerevan.", "en", "say", "скажите"),
], "Fig. 1. In present simple, a verb after he, she or it takes an {{-s}}.",
   "Рис. 1. В present simple глагол после he, she или it получает {{-s}}.", "fig-third-s")

MSG_EN = "Hi! I took the test in your note about the -s: {n}/{t}. I’d like a free trial English lesson."
MSG_RU = "Здравствуйте! Мой результат в тесте из заметки про -s: {n}/{t}. Хочу записаться на бесплатное пробное занятие по английскому."


def body(note):
    words = section("words", "\n".join([
        head2("Not just he, she and it.", "Не только he, she и it.",
              "The -s goes on the verb whenever you could replace the subject with he, she or it: {{my boss}}, {{the app}}. {{Everyone}} means a lot of people, but the verb after it works the same way: {{everyone knows}}. [[She works, he goes, the app has.]]",
              "-s нужна, когда подлежащее можно заменить на he, she или it: {{my boss}}, {{the app}}. {{Everyone}} — это «все», но глагол после него такой же, как после he: {{everyone knows}}. [[She works, he goes, the app has.]]"),
        register("Eight sentences: where the -s goes", "Восемь фраз: где нужна -s",
                 [("In Russian", "По-русски"), ("In English", "По-английски")],
                 [[ru, ("register__w", en)] for ru, en in PHRASES], cls=" register--pairs"),
        # DRAFT for Igor (NQ35): not in the post.
        '  <p class="note-cite note-cite--but reveal"><span data-l="en">In questions and negatives, the -s moves to does and doesn’t, and the verb loses it: Does she work? She doesn’t work. After can, must, should and other modal verbs there’s no -s either: She can help.</span>'
        '<span data-l="ru">В вопросах и отрицаниях -s переходит в does и doesn’t, а глагол её теряет: Does she work? She doesn’t work. После can, must, should и других модальных глаголов -s тоже не ставят: She can help.</span></p>',
    ]))
    why = section("why", "\n".join([
        # The post's three reasons.
        head2("Easy to skip, hard to unlearn.", "Пропустить легко, переучиться трудно.",
              "The -s keeps slipping, for three reasons. Without it you’re still understood, so nothing forces you to fix it. You learn it at A1, and the habit of leaving it off forms right then. An old habit is hard to break. [[And while you speak, your working memory is busy with bigger things than one letter.]] When you write it, the spelling has traps of its own:",
              "-s продолжает теряться, и причин три. Без неё вас всё равно понимают, так что ничто не заставляет её исправлять. Её проходят в самом начале, тогда же закрепляется привычка её не ставить, а старую привычку трудно выковырять. [[А пока вы говорите, оперативная память занята делами поважнее одной буквы.]] На письме у -s ещё и свои ловушки:"),
        pull([
            ("смотреть", "watch → watches", both("-es after s, sh, ch, x, z", "-es после s, sh, ch, x, z")),
            ("ходить", "go → goes", both("-es after o, as in does", "-es после o, как в does")),
            ("учить", "study → studies", both("consonant + y → -ies", "согласная + y → -ies")),
            ("иметь", "have → has", both("irregular", "неправильная форма")),
        ]),
    ]))
    test = section("practice", "\n".join([
        head2("Which would a native speaker say?", "Какие фразы сказал бы носитель?",
              "Pick every sentence that sounds right to you, then check. [[Some are fine, most are not]].",
              "Отметьте все фразы, которые звучат правильно, и проверьте. [[Какие-то в порядке, большинство — нет]]."),
        "  <!-- DRAFT for Igor (SITE-PLAN.md NQ35): the test sentences. -->",
        ear_test(TEST, MSG_EN, MSG_RU, tg(note["tg_en"])),
    ]), cls=" sec--ear")
    return "\n\n".join([words, why, test])


NOTE = dict(
    slug="third-s",
    iso="2026-08-05",
    date_short_en="Aug 2026", date_short_ru="август 2026",
    date_long_en="5 August 2026", date_long_ru="5 августа 2026",
    linkedin="https://www.linkedin.com/feed/update/urn:li:activity:7490798930742538240/",
    from_linkedin=True,
    kind_en="Grammar", kind_ru="Грамматика",
    count_en="-s · 8 phrases · a test", count_ru="-s · 8 фраз · тест",
    title_en="The final boss is one letter.", title_ru="Финальный босс — одна буква.",
    short_en="The final boss is one letter", short_ru="Финальный босс — одна буква",
    ledger_spec=f'she {D("work")} <span class="ledger__to" aria-hidden="true">→</span> she {I("works")}',
    wall=f'she {D("work")} {I("works")}',
    card_en="The final boss <em>is one letter.</em>", card_ru="Финальный босс — <em>одна буква.</em>",
    card_spec='she <span class="x">work</span><span class="to">→</span>she <span class="ok">works</span>',
    # DRAFT in both languages; the final boss is his.
    h1_en=["The final boss", "is one letter."], h1_ru=["Финальный босс —", "одна буква."],
    # The post's opening, cleaned. The English is a DRAFT.
    stand_en="In ten years of teaching English, I’ve found that the surprise final boss for learners from A2 to C1 isn’t the future perfect continuous. It’s the most basic tense, present simple, or more exactly the {{-s}} at the end of the verb after he, she and it. [[Even fluent speakers drop it.]]",
    stand_ru="За 10 лет преподавания английского я понял: неожиданный финальный босс для всех от A2 до C1 — не какой-нибудь future perfect continuous, а самый базовый present simple. Точнее, {{-s}} на конце глагола после he, she и it. [[Её теряют даже те, кто говорит свободно.]]",
    figure=FIGURE,
    comment="/notes/third-s/: Igor's LinkedIn post on the third-person -s, set as a note. The Russian standfirst is his post, lightly cleaned; the rest is a draft for Igor to confirm.",
    title="“She work”? The third-person -s — Igor Shatsev",
    title_ru_head="Окончание -s в present simple: she work или she works? — Игорь Шацев",
    desc_en="“She work” for “she works”: the -s after he, she and it trips up learners from A2 to C1. Why it keeps slipping, eight sentences and a quick test.",
    desc_ru="«She work» вместо «she works» — ошибка, которая держится от A2 до C1. Почему -s теряется, восемь фраз и короткий тест.",
    og_title="The final boss is one letter: the third-person -s — Igor Shatsev",
    og_desc="After he, she and it, the verb takes an -s. Why even fluent speakers drop it, eight sentences and a test.",
    og_alt="The final boss is one letter. A note by Igor Shatsev on the third-person -s.",
    ld_headline="The final boss is one letter: the third-person -s",
    contact_lede_en="Mistakes like this are easier to hear from the outside. In the trial lesson I’ll tell you which ones you make. [[It’s 30 minutes, and it’s free]]. If we’re a good fit, we agree on a plan, online or in Yerevan.",
    contact_lede_ru="Такие ошибки проще услышать со стороны. На пробном занятии скажу, какие из них есть у вас. [[Это 30 минут, бесплатно, без обязательств]]. Если подойдём друг другу, составим план, онлайн или в Ереване.",
    tg_en="Hi! I came from your note about the -s. I’d like to book a free trial English lesson.",
    tg_ru="Здравствуйте! Я с вашей заметки про -s. Хочу записаться на бесплатное пробное занятие по английскому.",
    body=body,
)
