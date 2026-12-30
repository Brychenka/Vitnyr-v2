"""/notes/word-order/: Igor's LinkedIn post "Hurt people hurt people" and
its two slides (16 September 2026, read from LinkedIn analytics on
2026-11-29; the text is in reference/linkedin-posts/BACKLOG.md #26). The
Russian standfirst is his post, lightly cleaned; the English is a
translation. His four sentences, the slides' parse and check, and "The
review blocked the merge" are his. Everything else written for the note is
a DRAFT for Igor (SITE-PLAN.md NQ36).

Planned before building (reference/linkedin-posts/REVIEW.md): hear's ladder
hero with his "The task solves the team", eight sentences in the table,
slide 2's parse as pull rows, the ear test.
"""
from lib import both, ear_test, head2, hit, ladder, pull, register, section, strong, tg

D = lambda w: f'<del class="mark--specimen">{w}</del>'
I = lambda w: f'<ins class="mark--target">{w}</ins>'
RU = lambda s: f'<span lang="ru">{s}</span>'
CUT = lambda w: f'<span class="ear__cut">{w}</span>'
H = lambda w: hit(w, w)


def R(sentence, word):
    return RU(sentence.replace(word, hit(word, word), 1))


# His four sentences and four more (DRAFT); the Russian for each is new.
PHRASES = [
    (R("Это мы можем обсудить позже.", "Это"), f"We can discuss {I('this')} later."),
    (R("Задачу решает команда.", "Задачу"), f"The team solves {I('the task')}."),
    (R("Я хорошо знаю этот сервис.", "хорошо"), f"I know this service {I('well')}."),
    (R("Отчёт менеджера проекта", "Отчёт"), f"the project manager’s {I('report')}"),
    (R("Мне нравится этот проект.", "Мне"), f"{I('I')} like this project."),
    (R("Вчера пришёл новый заказ.", "пришёл"), f"A new order {I('came in')} yesterday."),
    (R("Письмо отправил Иван.", "Письмо"), f"Ivan sent {I('the email')}."),
    (R("Нужно обновить сервер.", "Нужно"), f"{I('We need')} to update the server."),
]

# Which would a native speaker say? Five wrong, three right, all DRAFT.
TEST = [
    (f"I know {CUT('well this service')}.", False, "«хорошо знаю»", "«хорошо знаю»",
     f"I know {I('this service well')}."),
    ("The team fixed the bug yesterday.", True, "", "", ""),
    (f"{CUT('Yesterday came a new client')}.", False, "«вчера пришёл клиент»", "«вчера пришёл клиент»",
     f"{I('A new client came yesterday')}."),
    (f"The manager {CUT('the report already approved')}.", False, "«менеджер отчёт уже одобрил»", "«менеджер отчёт уже одобрил»",
     f"The manager {I('already approved the report')}."),
    ("Please review the request before Friday.", True, "", "", ""),
    (f"{CUT('Very much I like')} this idea.", False, "«очень мне нравится»", "«очень мне нравится»",
     f"{I('I like')} this idea {I('very much')}."),
    ("I speak English quite well.", True, "", "", ""),
    (f"{CUT('Always I check')} my email first.", False, "«всегда проверяю»", "«всегда проверяю»",
     f"{I('I always check')} my email first."),
]

FIGURE = ladder([
    ("Задачу решает команда.", "ru", "you mean", "вы имеете в виду"),
    (f"{D('The task')} solves {D('the team')}.", "en", "you say", "вы говорите"),
    (f"{I('The team')} solves {I('the task')}.", "en", "say", "скажите"),
], "Fig. 1. In Russian the ending shows who acts, so the object can come first. In English the one who acts comes first: {{the team}} solves {{the task}}.",
   "Рис. 1. По-русски роль видна по окончанию, и объект может стоять первым. По-английски первым идёт тот, кто действует: {{the team}} solves {{the task}}.", "fig-word-order")

MSG_EN = "Hi! I took the test in your note about word order: {n}/{t}. I’d like a free trial English lesson."
MSG_RU = "Здравствуйте! Мой результат в тесте из заметки про порядок слов: {n}/{t}. Хочу записаться на бесплатное пробное занятие по английскому."


def body(note):
    words = section("words", "\n".join([
        # Slide 1, «Проверка перед тем, как сказать».
        head2("Who does what to whom.", "Кто, что делает, кого.",
              "A check before you speak: the one who acts goes first, then the action, then the object. Swap the action and the object: {{request the review}}, {{review the request}}. [[Same words, different tasks.]]",
              "Проверка перед тем, как сказать: кто действует — первым словом, потом действие, потом объект. Поменяйте местами действие и объект: {{request the review}}, {{review the request}}. [[Те же слова, разные задачи.]]"),
        register("Eight sentences: Russian order and English order", "Восемь фраз: порядок по-русски и по-английски",
                 [("In Russian", "По-русски"), ("In English", "По-английски")],
                 [[ru, ("register__w", en)] for ru, en in PHRASES], cls=" register--pairs"),
        # DRAFT for Igor (NQ36): not in the post.
        '  <p class="note-cite note-cite--but reveal"><span data-l="en">English can move a word to the front for emphasis (That I didn’t expect), but it’s a deliberate effect. In everyday speech, keep to the usual order: the one who acts, the action, the object.</span>'
        '<span data-l="ru">В английском слово можно вынести вперёд ради акцента (That I didn’t expect), но это звучит нарочито. В обычной речи держитесь порядка «кто — что делает — кого».</span></p>',
        # Not in the post: the test asks for both.
        '  <p class="note-cite note-cite--also reveal"><span data-l="en">' + strong(
            "Adverbs have their own places. {{Always}}, {{often}} and {{already}} go before the main verb: I often work late. After be, they follow it: I’m often busy. {{Well}} and {{very much}} go after the object: I enjoyed it very much.")
        + '</span><span data-l="ru">' + strong(
            "У наречий есть своё место. {{Always}}, {{often}} и {{already}} ставят перед основным глаголом: I often work late. С глаголом be — после него: I’m often busy. {{Well}} и {{very much}} идут после объекта: I enjoyed it very much.")
        + '</span></p>',
    ]))
    why = section("why", "\n".join([
        # The post's explanation and slide 2's parse.
        head2("Order does the job of endings.", "Порядок слов работает вместо окончаний.",
              "In Russian, endings tell you each word’s role before you reach the end of the sentence: обиженные is an adjective, обижают a verb. Hurt has no ending. It has one form and works as both. [[Only position shows who does what to whom]]:",
              "В русском есть падежи и окончания: «обиженные» — прилагательное, «обижают» — глагол. Окончание сообщает роль слова раньше, чем вы дочитаете предложение. У hurt окончания нет: форма одна, а работает и как прилагательное, и как глагол. [[Кто кого — видно только по месту в предложении]]:"),
        pull([
            ("обиженные люди", "hurt people", both("who: first", "кто — первым")),
            ("обижают", "hurt", both("what they do: second", "что делают — вторым")),
            ("людей", "people", both("whom: last", "кого — последним")),
        ]),
        '  <p class="note-cite reveal"><span data-l="en">Get the order wrong and people may ask you to repeat yourself, even if your accent and vocabulary are fine. In “The review blocked the merge”, review, block and merge could each be a verb. Keep the order and everything falls into place.</span>'
        '<span data-l="ru">Собьётесь с порядка — и вас могут переспросить, даже если с произношением и словарным запасом всё хорошо. Во фразе The review blocked the merge глаголом может быть и review, и block, и merge. Помните порядок, и всё встанет на свои места.</span></p>',
    ]))
    test = section("practice", "\n".join([
        head2("Which would a native speaker say?", "Какие фразы сказал бы носитель?",
              "Pick every sentence that sounds right to you, then check. [[Some are fine, most are not]].",
              "Отметьте все фразы, которые звучат правильно, и проверьте. [[Какие-то в порядке, большинство — нет]]."),
        "  <!-- DRAFT for Igor (SITE-PLAN.md NQ36): the test sentences. -->",
        ear_test(TEST, MSG_EN, MSG_RU, tg(note["tg_en"])),
    ]), cls=" sec--ear")
    return "\n\n".join([words, why, test])


NOTE = dict(
    slug="word-order",
    iso="2026-09-16",
    date_short_en="Sep 2026", date_short_ru="сентябрь 2026",
    date_long_en="16 September 2026", date_long_ru="16 сентября 2026",
    linkedin="https://www.linkedin.com/feed/update/urn:li:activity:7505913498514939905/",
    from_linkedin=True,
    kind_en="Grammar", kind_ru="Грамматика",
    count_en="word order · 8 phrases · a test", count_ru="порядок слов · 8 фраз · тест",
    title_en="Hurt people hurt people.", title_ru="Hurt people hurt people — и это не опечатка.",
    short_en="Hurt people hurt people", short_ru="Hurt people hurt people — не опечатка",
    ledger_spec=f'{D("the task")} solves the team <span class="ledger__to" aria-hidden="true">→</span> {I("the team")} solves the task',
    card_en="Hurt people <em>hurt people.</em>", card_ru="Hurt people hurt people — <em>и это не опечатка.</em>",
    card_spec='<span class="x">the task</span> solves the team<span class="to">→</span><span class="ok">the team</span> solves the task',
    # DRAFT; the Russian second line is his slide's heading.
    h1_en=["Hurt people", "hurt people."], h1_ru=["Hurt people hurt people —", "и это не опечатка."],
    # The post's opening, cleaned. The English is a DRAFT.
    stand_en="Even a B2 learner can trip over this line, and the first thought is a typo. [[In English, a word’s place tells you its job.]]",
    stand_ru="На этой фразе может споткнуться и B2. Первая мысль — что это опечатка. [[В английском роль слова задаёт его место.]]",
    figure=FIGURE,
    comment="/notes/word-order/: Igor's LinkedIn post and slides on English word order, set as a note. The Russian standfirst is his post, lightly cleaned; the rest is a draft for Igor to confirm.",
    title="“Hurt people hurt people”: English word order — Igor Shatsev",
    title_ru_head="Порядок слов в английском: hurt people hurt people — Игорь Шацев",
    desc_en="Hurt people hurt people isn’t a typo. Russian shows who does what with endings; English shows it with word order. Eight sentences in Russian order and English order, and a quick test.",
    desc_ru="Почему hurt people hurt people — не опечатка: в русском роль слова задаёт окончание, в английском — место. Восемь фраз и короткий тест.",
    og_title="Hurt people hurt people: English word order — Igor Shatsev",
    og_desc="Russian shows who does what with endings, English with word order. Eight sentences and a test.",
    og_alt="Hurt people hurt people. A note by Igor Shatsev on English word order.",
    ld_headline="Hurt people hurt people: English word order",
    contact_lede_en="Mistakes like this are easier to hear from the outside. In the trial lesson I’ll tell you which ones you make. [[It’s 30 minutes, and it’s free]]. If we’re a good fit, we agree on a plan, online or in Yerevan.",
    contact_lede_ru="Такие ошибки проще услышать со стороны. На пробном занятии скажу, какие из них есть у вас. [[Это 30 минут, бесплатно, без обязательств]]. Если подойдём друг другу, составим план, онлайн или в Ереване.",
    tg_en="Hi! I came from your note about word order. I’d like to book a free trial English lesson.",
    tg_ru="Здравствуйте! Я с вашей заметки про порядок слов. Хочу записаться на бесплатное пробное занятие по английскому.",
    body=body,
)
