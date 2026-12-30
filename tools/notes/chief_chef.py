"""/notes/chief-chef/: Igor's LinkedIn post and five-page carousel "My boss
is not a cook." (31 August 2026, read from LinkedIn analytics on 2026-11-28;
the text and the pages are in reference/linkedin-posts/BACKLOG.md #28). The
Russian is his post and slides, lightly cleaned (ты → вы); the English is a
translation, a DRAFT for Igor. What was written for the note is marked DRAFT
below (SITE-PLAN.md NQ22).

Planned before building (reference/linkedin-posts/REVIEW.md): the hero is
slide 1 as serial's ladder; 01 is slide 5's rule over a table of roles; 02
is slide 2 (one root, two words); the test is slides 3 and 4, all eight
sentences Igor's own.
"""
from lib import both, ear_test, head2, hit, ipa, ladder, pull, register, section, tg

D = lambda w: f'<del class="mark--specimen">{w}</del>'
I = lambda w: f'<ins class="mark--target">{w}</ins>'
RU = lambda s: f'<span lang="ru">{s}</span>'
CUT = lambda w: f'<span class="ear__cut">{w}</span>'

# The slides give boss, manager, head chef, chief engineer, chief of staff,
# head of department and tech lead. DRAFT for Igor: CEO and CTO spelled out,
# and the Russian for each.
ROLES = [
    (RU(f"Мой {hit('шеф', 'шеф')}, руководитель"), f"my {I('boss')}, my {I('manager')}"),
    (RU(f"{hit('Шеф', 'Шеф')}-повар"), f"the {I('chef')}, the head {I('chef')}"),
    (RU("Генеральный директор"), f"CEO, {I('chief')} executive officer"),
    (RU("Технический директор"), f"CTO, {I('chief')} technology officer"),
    (RU("Главный инженер"), f"{I('chief')} engineer"),
    (RU("Руководитель аппарата"), f"{I('chief')} of staff"),
    (RU("Руководитель отдела"), f"{I('head')} of department"),
    (RU("Техлид"), f"{I('tech lead')}"),
]

# Which would a native speaker say? All eight are Igor's, from slides 3 and
# 4: five wrong, three right. Slide 3 has a ninth, "Meet our new ___ of
# Engineering" (chief); left out, because the usual title is head of
# engineering. Slide 4's comma splice ("He's our team chef,
# he makes…") and slide 3's em dash ("Who's cooking tonight — you're…") are
# split into two sentences.
TEST = [
    (f"My {CUT('chef')} told me to fix the bug before the demo.", False, "«шеф велел»", "«шеф велел»",
     f"My {I('manager')} told me to fix the bug before the demo."),
    ("He trained as a chef in Lyon before switching to backend.", True, "", "", ""),
    (f"She’s the {CUT('chef')} of our department now.", False, "«шеф нашего отдела»", "«шеф нашего отдела»",
     f"She’s the {I('head')} of our department now."),
    (f"My {CUT('chief')} asked me to join the retro.", False, "«шеф позвал»", "«шеф позвал»",
     f"My {I('boss')} asked me to join the retro."),
    ("She’s the chief architect on this project.", True, "", "", ""),
    (f"I need approval from the {CUT('chef')}.", False, "«согласовать с шефом»", "«согласовать с шефом»",
     f"I need approval from my {I('manager')}."),
    ("Who’s cooking tonight? You’re the chef, right?", True, "", "", ""),
    (f"He’s our team {CUT('chef')}. He makes all the technical decisions.", False, "«шеф нашей команды»", "«шеф нашей команды»",
     f"He’s our {I('tech lead')}. He makes all the technical decisions."),
]

FIGURE = ladder([
    (f"My {D('chef')} told me to fix the bug.", "en", "you say", "вы говорите"),
    # Slide 1: «Собеседник услышал повара».
    ("Мой <em>повар</em> велел починить баг.", "ru", "they hear", "собеседник слышит"),
    (f"My {I('manager')} told me to fix the bug.", "en", "say", "скажите"),
], "Fig. 1. Russian шеф is both a boss and a cook. In English, {{chef}} is only the cook.",
   "Рис. 1. Русский «шеф» — и начальник, и повар. Английское {{chef}} — только повар.", "fig-chief-chef")

MSG_EN = "Hi! I took the test in your note about “chief” and “chef”: {n}/{t}. I’d like a free trial English lesson."
MSG_RU = "Здравствуйте! Мой результат в тесте из заметки про «chief» и «chef»: {n}/{t}. Хочу записаться на бесплатное пробное занятие по английскому."


def body(note):
    words = section("words", "\n".join([
        # Slide 5, «Правило на созвон».
        head2("Chief is a title. Chef is a cook.", "Chief — должность. Chef — повар.",
              "The word {{chief}} means whoever is in charge, and it lives in titles: chief engineer, chief of staff, the C in CEO. A {{chef}} works in a kitchen and nowhere else. In an office, the person you report to is your boss or your manager. [[Never my chief.]]",
              "Слово {{chief}} — про того, кто во главе, и живёт оно в названиях должностей: chief engineer, chief of staff, буква C в CEO. А {{chef}} — только кухня, и больше нигде. В офисе своего начальника называют boss или manager. [[Но не my chief.]]"),
        register("Who’s who: eight titles in Russian and English", "Кто есть кто: восемь должностей по-русски и по-английски",
                 [("In Russian", "По-русски"), ("In English", "По-английски")],
                 [[ru, ("register__w", en)] for ru, en in ROLES], cls=" register--pairs"),
    ]))
    why = section("why", "\n".join([
        # Slide 2. DRAFT for Igor (NQ22): the two dates (chief about 1300,
        # chef in the 1820s), which explain why English has two words.
        head2("One root. Two words.", "Один корень. Два слова.",
              "Both go back to Old French {{chef}}, “head”. English borrowed it twice, centuries apart: as {{chief}} in the Middle Ages, for a leader, and as {{chef}} in the 1800s, for the kitchen. Russian took it once, as {{шеф}}, [[and made it do both jobs]].",
              "Оба слова восходят к старофранцузскому {{chef}} — «голова», «глава». Английский заимствовал его дважды, с разницей в несколько веков: в Средние века как {{chief}} — про того, кто во главе, в XIX веке как {{chef}} — только про кухню. Русский взял то же слово один раз, «шеф», [[и заставил его работать за двоих]]."),
        pull([
            ("главный, глава", "chief", ipa("/tʃiːf/")),
            ("повар", "chef", ipa("/ʃef/")),
        ]),
        # DRAFT for Igor (NQ22): not on the slides.
        '  <p class="note-cite note-cite--also reveal"><span data-l="en">They sound different too: chief rhymes with beef, chef with Jeff.</span>'
        '<span data-l="ru">И звучат они по-разному: chief рифмуется с beef, chef — с Jeff.</span></p>',
    ]))
    test = section("practice", "\n".join([
        head2("Which would a native speaker say?", "Какие фразы сказал бы носитель?",
              "Pick every sentence that sounds right to you, then check. [[Watch who’s cooking and who’s in charge]].",
              "Отметьте все фразы, которые звучат правильно, и проверьте. [[Следите, кто готовит, а кто руководит]]."),
        ear_test(TEST, MSG_EN, MSG_RU, tg(note["tg_en"])),
    ]), cls=" sec--ear")
    return "\n\n".join([words, why, test])


NOTE = dict(
    slug="chief-chef",
    iso="2026-08-31",
    date_short_en="Aug 2026", date_short_ru="август 2026",
    date_long_en="31 August 2026", date_long_ru="31 августа 2026",
    linkedin="https://www.linkedin.com/feed/update/urn:li:activity:7500086531760754688/",
    from_linkedin=True,
    kind_en="Vocabulary", kind_ru="Лексика",
    count_en="chief · chef · 8 titles · a test", count_ru="chief · chef · 8 должностей · тест",
    title_en="My boss is not a cook.", title_ru="Мой шеф — не повар.",
    short_en="My boss is not a cook", short_ru="Мой шеф — не повар",
    ledger_spec=f'my {D("chef")} <span class="ledger__to" aria-hidden="true">→</span> my {I("manager")}',
    wall=f'my {D("chef")} {I("manager")}',
    card_en="My boss <em>is not a cook.</em>", card_ru="Мой шеф — <em>не повар.</em>",
    card_spec='my <span class="x">chef</span><span class="to">→</span>my <span class="ok">manager</span>',
    # The carousel's title; the Russian is a DRAFT with the same line.
    h1_en=["My boss", "is not a cook."], h1_ru=["Мой шеф —", "не повар."],
    # The post, cleaned, then slide 5 in one line. The English is a DRAFT.
    stand_en="When I ask clients what CEO stands for, I often hear that the C is for chef, a cook. It’s Chief Executive Officer: chief and chef are one letter apart and easy to mix up. [[A chief is in charge, a chef cooks, and the person you report to is your boss or your manager.]]",
    stand_ru="Когда я спрашиваю клиентов, как расшифровывается CEO, часто слышу, что C — это chef, повар. На самом деле — Chief Executive Officer. Chief и chef отличаются одной буквой, и разницу легко не заметить. [[Chief — тот, кто во главе, chef — повар, а своего начальника называют boss или manager.]]",
    figure=FIGURE,
    comment="/notes/chief-chef/: Igor's LinkedIn post and carousel on chief and chef, set as a note. The Russian is his post and slides, lightly cleaned; the English is a translation, a draft for Igor to confirm.",
    title="“My chef told me…”? Chief vs chef — Igor Shatsev",
    title_ru_head="Шеф по-английски: chief, chef или boss? — Игорь Шацев",
    desc_en="Russian шеф is both a boss and a cook, and English splits it: chief is a title (chief engineer, CEO), a chef cooks, and the person you report to is your boss or manager. Eight titles and a quick test.",
    desc_ru="Как сказать «шеф» по-английски: chief, chef или boss? «Шеф» — и начальник, и повар, а в английском это разные слова. Восемь должностей и короткий тест.",
    og_title="My boss is not a cook: chief vs chef — Igor Shatsev",
    og_desc="Chief is a title, a chef cooks, and the person you report to is your boss or manager. Eight titles and a test.",
    og_alt="My boss is not a cook. A note by Igor Shatsev on chief and chef.",
    ld_headline="My boss is not a cook: chief, chef and boss",
    contact_lede_en="In Russian, шеф does every job; in English it’s chief, chef or boss, and the wrong one slips out mid-sentence. In the trial lesson I’ll catch it as you talk. [[It’s 30 minutes, and it’s free]]. If we’re a good fit, we agree on a plan, online or in Yerevan.",
    contact_lede_ru="В русском «шеф» работает за всех, а в английском это chief, chef или boss, и не то слово легко проскакивает посреди фразы. На пробном занятии я буду замечать такое прямо по ходу разговора. [[Это 30 минут, бесплатно, без обязательств]]. Если подойдём друг другу, составим план, онлайн или в Ереване.",
    tg_en="Hi! I came from your note about “chief” and “chef”. I'd like to book a free trial English lesson.",
    tg_ru="Здравствуйте! Я с вашей заметки про «chief» и «chef». Хочу записаться на бесплатное пробное занятие по английскому.",
    body=body,
)
