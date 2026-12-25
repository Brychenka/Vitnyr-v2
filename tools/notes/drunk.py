"""/notes/drunk/: Igor's LinkedIn post "I drunk" and its infographic
(22 August 2026, read from LinkedIn analytics on 2026-11-29; the text is in
reference/linkedin-posts/BACKLOG.md #31). The infographic is not used; its
"15–25°" figure is left out. The Russian standfirst is his post, lightly
cleaned; the English is a translation. His two reasons, Fix A (the jaw) and
Fix B (the i → a → u chain) are his. Everything else written for the note
is a DRAFT for Igor (SITE-PLAN.md NQ34).

Planned before building (reference/linkedin-posts/REVIEW.md): hear's ladder
hero (you mean / you say / say), eight sentences in the table, the post's
why and Fix B's chain as pull rows, the ear test.
"""
from lib import both, ear_test, head2, hit, ipa, ladder, pull, register, section, tg

D = lambda w: f'<del class="mark--specimen">{w}</del>'
I = lambda w: f'<ins class="mark--target">{w}</ins>'
RU = lambda s: f'<span lang="ru">{s}</span>'
CUT = lambda w: f'<span class="ear__cut">{w}</span>'
H = lambda w: hit(w, w)

# DRAFT for Igor: the sentences are the note's.
PHRASES = [
    (RU(f"Утром я {H('выпил')} два кофе."), f"I {I('drank')} two coffees this morning."),
    (RU(f"Вчера мы много {H('выпили')}."), f"We {I('drank')} a lot yesterday."),
    (RU(f"Она {H('выпила')} всю воду."), f"She {I('drank')} all the water."),
    (RU(f"Что ты {H('пил')} на вечеринке?"), f"What did you {I('drink')} at the party?"),
    (RU(f"Я не {H('пил')} кофе."), f"I didn’t {I('drink')} coffee."),
    (RU(f"Я уже {H('выпил')} свой чай."), f"I’ve already {I('drunk')} my tea."),
    (RU(f"Ты когда-нибудь {H('пил')} кокосовую воду?"), f"Have you ever {I('drunk')} coconut water?"),
    (RU(f"Он {H('пьян')}."), f"He’s {I('drunk')}."),
]

# Which would a native speaker say? Five wrong, three right, all DRAFT. Two
# wrong ones go the other way (drank after have and after did).
TEST = [
    (f"I {CUT('drunk')} two coffees before the meeting.", False, "«выпил два кофе»", "«выпил два кофе»",
     f"I {I('drank')} two coffees before the meeting."),
    ("We drank a lot of water on the hike.", True, "", "", ""),
    (f"Have you ever {CUT('drank')} kvass?", False, "«drank после have»", "«drank после have»",
     f"Have you ever {I('drunk')} kvass?"),
    (f"Did you {CUT('drank')} the milk?", False, "«drank после did»", "«drank после did»",
     f"Did you {I('drink')} the milk?"),
    ("I’ve never drunk coffee after six.", True, "", "", ""),
    (f"She {CUT('drunk')} the whole bottle of water.", False, "«выпила всю бутылку»", "«выпила всю бутылку»",
     f"She {I('drank')} the whole bottle of water."),
    ("He was too drunk to drive.", True, "", "", ""),
    (f"Yesterday I {CUT('drunk')} too much coffee.", False, "«вчера выпил»", "«вчера выпил»",
     f"Yesterday I {I('drank')} too much coffee."),
]

FIGURE = ladder([
    ("Вчера я выпил кофе.", "ru", "you mean", "вы имеете в виду"),
    (f"Yesterday I {D('drunk')} coffee.", "en", "you say", "вы говорите"),
    (f"Yesterday I {I('drank')} coffee.", "en", "say", "скажите"),
], "Fig. 1. Drink, {{drank}}, {{drunk}}: the second form is for what happened, the third goes after have.",
   "Рис. 1. Drink, {{drank}}, {{drunk}}: вторая форма — для того, что было, третья — после have.", "fig-drunk")

MSG_EN = "Hi! I took the test in your note about “drank”: {n}/{t}. I’d like a free trial English lesson."
MSG_RU = "Здравствуйте! Мой результат в тесте из заметки про «drank»: {n}/{t}. Хочу записаться на бесплатное пробное занятие по английскому."


def body(note):
    words = section("words", "\n".join([
        head2("Each form has its own job.", "У каждой формы своё место.",
              "Drink has three forms: {{drink}}, {{drank}}, {{drunk}}. When you say what happened, use drank. Drunk comes after have, has and had. [[I drank, I’ve drunk.]] In {{he is drunk}} it’s an adjective, пьяный.",
              "У drink три формы: {{drink}}, {{drank}}, {{drunk}}. Когда рассказываете, что было, нужна drank. Drunk ставят после have, has и had. [[I drank, I’ve drunk.]] А в {{he is drunk}} это уже прилагательное: «пьяный»."),
        register("Eight sentences: which form English needs", "Восемь фраз: какая форма нужна по-английски",
                 [("In Russian", "По-русски"), ("In English", "По-английски")],
                 [[ru, ("register__w", en)] for ru, en in PHRASES], cls=" register--pairs"),
        # DRAFT for Igor (NQ34): not in the post.
        '  <p class="note-cite note-cite--but reveal"><span data-l="en">After did and didn’t, the verb goes back to drink: Did you drink it? I didn’t drink it.</span>'
        '<span data-l="ru">После did и didn’t глагол возвращается в начальную форму: Did you drink it? I didn’t drink it.</span></p>',
    ]))
    why = section("why", "\n".join([
        # The post's two reasons and Fix A; Fix B's chain as the pull rows.
        head2("Drop your jaw for drank.", "На drank опустите челюсть.",
              f"The first reason is sound: the {ipa('[ʌ]')} in drunk comes more naturally to a Russian speaker than the open {ipa('[æ]')} in drank, and the brain takes the easy way out. It’s also the word you hear all the time in films and memes, where it means пьяный, so it’s the first form that comes to mind. The verb table and the movements of your mouth live in different kinds of memory, so tie the form to the movement. [[If your jaw didn’t drop, you said drunk.]] Other verbs follow the same i → a → u pattern:",
              f"Первая причина — звук: {ipa('[ʌ]')} в drunk привычнее для русского речевого аппарата, чем открытый {ipa('[æ]')} в drank, и мозг выбирает путь наименьшего сопротивления. К тому же drunk постоянно звучит в фильмах и мемах в значении «пьяный», поэтому оно первым приходит в голову. Таблица глаголов и произношение живут в разных типах памяти, так что форму надо связать с мышечной памятью. [[Если челюсть не опустилась, вы сказали drunk.]] По той же схеме i → a → u меняются и другие глаголы:"),
        pull([
            ("пить", "drink · drank · drunk", both("the one people get wrong", "тот, что надо исправить")),
            ("начинать", "begin · began · begun", both("the same i → a → u", "та же схема i → a → u")),
            ("петь", "sing · sang · sung", both("the same i → a → u", "та же схема i → a → u")),
            ("плавать", "swim · swam · swum", both("the same i → a → u", "та же схема i → a → u")),
        ]),
        '  <p class="note-cite note-cite--also reveal"><span data-l="en">Say the middle forms in a row, drank, began, sang, swam, and drop your jaw on every a. The brain will pick drank more reliably.</span>'
        '<span data-l="ru">Проговаривайте вторые формы подряд: drank, began, sang, swam, опуская челюсть на каждом a. Так мозг будет надёжнее выбирать drank.</span></p>',
    ]))
    test = section("practice", "\n".join([
        head2("Which would a native speaker say?", "Какие фразы сказал бы носитель?",
              "Pick every sentence that sounds right to you, then check. [[Some are fine, most are not]].",
              "Отметьте все фразы, которые звучат правильно, и проверьте. [[Какие-то в порядке, большинство — нет]]."),
        "  <!-- DRAFT for Igor (SITE-PLAN.md NQ34): the test sentences. -->",
        ear_test(TEST, MSG_EN, MSG_RU, tg(note["tg_en"])),
    ]), cls=" sec--ear")
    return "\n\n".join([words, why, test])


NOTE = dict(
    slug="drunk",
    iso="2026-08-22",
    date_short_en="Aug 2026", date_short_ru="август 2026",
    date_long_en="22 August 2026", date_long_ru="22 августа 2026",
    linkedin="https://www.linkedin.com/feed/update/urn:li:activity:7496949827596095488/",
    from_linkedin=True,
    kind_en="Grammar", kind_ru="Грамматика",
    count_en="drank · 8 phrases · a test", count_ru="drank · 8 фраз · тест",
    title_en="I drank. I’ve drunk.", title_ru="Выпил — drank. Drunk — после have.",
    short_en="I drank. I’ve drunk", short_ru="Выпил — drank, drunk — после have",
    ledger_spec=f'I {D("drunk")} coffee <span class="ledger__to" aria-hidden="true">→</span> I {I("drank")} coffee',
    wall=f'I {D("drunk")} {I("drank")} coffee',
    card_en="I drank. <em>I’ve drunk.</em>", card_ru="Выпил — drank. <em>Drunk — после have.</em>",
    card_spec='I <span class="x">drunk</span> coffee<span class="to">→</span>I <span class="ok">drank</span> coffee',
    # DRAFT in both languages.
    h1_en=["I drank.", "I’ve drunk."], h1_ru=["Выпил — drank.", "Drunk — после have."],
    # The post's opening, cleaned. The English is a DRAFT.
    stand_en="I went through my clients’ mistakes to see which irregular verb trips people up most at A2–B1. To my surprise, it was {{drink}}, one of the first verbs anyone learns. [[The past tense of drink is drank.]]",
    stand_ru="Я посмотрел статистику ошибок своих клиентов: какой неправильный глагол чаще всего путают на A2–B1? Сам удивился: самый базовый {{drink}}. [[Прошедшее время drink — drank.]]",
    figure=FIGURE,
    comment="/notes/drunk/: Igor's LinkedIn post on drank and drunk, set as a note. The Russian standfirst is his post, lightly cleaned; the rest is a draft for Igor to confirm.",
    title="“I drunk”? Drink, drank, drunk — Igor Shatsev",
    title_ru_head="Прошедшее время drink: drank или drunk? — Игорь Шацев",
    desc_en="“I drunk coffee” is a common mistake: the past of drink is drank, and drunk goes after have. Why the brain picks drunk, a jaw trick to fix it, eight sentences and a quick test.",
    desc_ru="«I drunk» вместо «I drank» — частая ошибка. Почему мозг выбирает drunk, как это исправить, восемь фраз и короткий тест.",
    og_title="I drank. I’ve drunk. Drink, drank, drunk — Igor Shatsev",
    og_desc="The past of drink is drank; drunk goes after have. Why the brain picks drunk, eight sentences and a test.",
    og_alt="I drank. I’ve drunk. A note by Igor Shatsev on the past tense of drink.",
    ld_headline="I drank, I’ve drunk: the past tense of drink",
    contact_lede_en="Mistakes like this are easier to hear from the outside. In the trial lesson I’ll tell you which ones you make. [[It’s 30 minutes, and it’s free]]. If we’re a good fit, we agree on a plan, online or in Yerevan.",
    contact_lede_ru="Такие ошибки проще услышать со стороны. На пробном занятии скажу, какие из них есть у вас. [[Это 30 минут, бесплатно, без обязательств]]. Если подойдём друг другу, составим план, онлайн или в Ереване.",
    tg_en="Hi! I came from your note about “drank”. I’d like to book a free trial English lesson.",
    tg_ru="Здравствуйте! Я с вашей заметки про «drank». Хочу записаться на бесплатное занятие по английскому.",
    body=body,
)
