"""/notes/redact/: Igor's LinkedIn post on redact and edit (7 October 2026,
read on 2026-11-28; the text is in reference/linkedin-posts/BACKLOG.md #3).
The post's picture is a press photo, not Igor's, so the note uses none of
it. The Russian standfirst and story are his post, lightly cleaned (ты → вы);
the English is a translation, and the table, test and pull rows in both
languages are new, all DRAFT for Igor. What was written for the note is marked
DRAFT below (SITE-PLAN.md NQ30).

Planned before building (reference/linkedin-posts/REVIEW.md): variant's
shape. The hero is his two lines (redact => цензурировать, edit =>
редактировать) as a dictionary entry; the table answers eight everyday
phrases with редакт-; "why" is the sound-alike and his story; practice is
the test.
"""
from lib import both, ear_test, head2, hit, ipa, pull, register, section, strong, tg

D = lambda w: f'<del class="mark--specimen">{w}</del>'
I = lambda w: f'<ins class="mark--target">{w}</ins>'
RU = lambda s: f'<span lang="ru">{s}</span>'
CUT = lambda w: f'<span class="ear__cut">{w}</span>'
R = lambda w: hit(w, "редак") if "редак" in w else hit(w, "Редак")

# DRAFT for Igor: the phrases are the note's, one per everyday use of
# редактировать, редактор and редакция.
PHRASES = [
    (RU(f"{R('Отредактируйте')} мой текст, пожалуйста."), f"Could you {I('edit')} my text, please?"),
    (RU(f"Я {R('отредактировал')} презентацию."), f"I {I('edited')} the presentation."),
    (RU(f"Сообщение в Telegram можно {R('редактировать')}."), f"You can {I('edit')} a message in Telegram."),
    (RU(f"{R('Редактировать')} профиль"), f"{I('Edit')} profile"),
    (RU(f"{R('Редактор')} кода"), f"code {I('editor')}"),
    (RU(f"Главный {R('редактор')}"), f"{I('editor')}-in-chief"),
    (RU(f"{R('Редакция')} журнала"), f"the magazine’s {I('editors')}"),
    (RU(f"Новая {R('редакция')} договора"), f"the {I('revised version')} of the contract"),
]

# Which would a native speaker say? Five wrong, three right, all DRAFT. The
# first wrong one is the post's own line; the right ones are what redact is
# for: names in a released document, secrets in logs, a public version.
TEST = [
    (f"Could you {CUT('redact')} my text before I send it?", False, "«отредактировать текст»", "«отредактировать текст»",
     f"Could you {I('edit')} my text before I send it?"),
    ("The names of the witnesses were redacted.", True, "", "", ""),
    (f"I {CUT('redacted')} the presentation, and the slides look much better now.", False, "«отредактировал презентацию»", "«отредактировал презентацию»",
     f"I {I('edited')} the presentation, and the slides look much better now."),
    (f"Open the file in any text {CUT('redactor')}.", False, "«текстовый редактор»", "«текстовый редактор»",
     f"Open the file in any text {I('editor')}."),
    ("Passwords and API keys are redacted from the logs.", True, "", "", ""),
    (f"You can {CUT('redact')} a message after you send it.", False, "«редактировать сообщение»", "«редактировать сообщение»",
     f"You can {I('edit')} a message after you send it."),
    ("We published a redacted version of the report.", True, "", "", ""),
    (f"Our {CUT('redactor')} reads every article before it goes out.", False, "«наш редактор»", "«наш редактор»",
     f"Our {I('editor')} reads every article before it goes out."),
]


def role(en, ru):
    return f'<span class="weights__role" data-en="{en}" data-ru="{ru}">{en}</span>'


FIGURE = f"""    <figure class="note-fig entry reveal" aria-labelledby="fig-redact">
      <p class="entry__head" lang="en"><span class="entry__w">redact</span>{ipa("/rɪˈdækt/")}</p>
      <div class="ladder">
        <div class="ladder__row"><span class="ladder__s" lang="ru">{D("редактировать")}</span>{role("looks like", "похоже на")}</div>
        <div class="ladder__row"><span class="ladder__s" lang="ru">замазать, скрыть часть текста перед публикацией</span>{role("means", "значит")}</div>
        <div class="ladder__row"><span class="ladder__s" lang="en">{I("edit")}</span>{role("say instead", "говорите так")}</div>
      </div>
      <figcaption id="fig-redact"><span data-l="en">{strong("Fig. 1. To {{redact}} a document is to black out parts of it before it’s released. When you fix or polish a text, you edit it.")}</span><span data-l="ru">{strong("Рис. 1. {{Redact}} — закрыть часть документа чёрными полосами перед публикацией. Править текст по-английски — edit.")}</span></figcaption>
    </figure>"""

MSG_EN = "Hi! I took the test in your note about “redact”: {n}/{t}. I’d like a free trial English lesson."
MSG_RU = "Здравствуйте! Мой результат в тесте из заметки про «redact»: {n}/{t}. Хочу записаться на бесплатное пробное занятие по английскому."


def body(note):
    words = section("words", "\n".join([
        head2("Edit changes a text. Redact hides parts of it.", "Edit правит текст. Redact скрывает его части.",
              "Almost everything you’d say with редактировать, редактор or редакция, English says with [[edit, editor or the editors]]. In everyday English, redact does one job: taking things out of a document before other people see it.",
              "Почти всё, что по-русски «редактировать», «редактор» или «редакция», по-английски — [[edit, editor или the editors]]. В обычном английском redact нужен для одного: убрать что-то из документа, прежде чем его увидят другие."),
        register("Eight phrases with редакт-, and what English says", "Восемь фраз с корнем «редакт-» и как сказать по-английски",
                 [("In Russian", "По-русски"), ("In English", "По-английски")],
                 [[ru, ("register__w", en)] for ru, en in PHRASES], cls=" register--pairs"),
    ]))
    why = section("why", "\n".join([
        # The lede is the post's story, cleaned. DRAFT for Igor: the Latin
        # root and the three rows.
        head2("Editing isn’t censorship.", "Редактура — не цензура.",
              "Redact sounds like редактировать (both come from Latin redigere), so the brain reaches for the familiar meaning. I first saw redact when the Epstein files were all over the news: a pile of documents, many of them heavily blacked out. [[That wasn’t editing. It was closer to censorship.]] Often, though, the reason is simpler: to protect people and their data. Here’s where redact is the right word:",
              "Redact созвучно с «редактировать» (у обоих латинский корень redigere), и мозг хватается за знакомое значение. Я впервые увидел redact, когда повсюду писали о файлах Эпштейна: уйма документов, и многие сильно замазаны. [[Редактуры там не было, скорее цензура.]] Но часто причина проще: защитить людей и их данные. Вот где redact — правильное слово:"),
        pull([
            ("скрыть имена в документе", "redact the names", both("before the document is released", "перед публикацией документа")),
            ("версия с замазанными фрагментами", "a redacted version", both("the one the public gets to see", "та, что видит публика")),
            ("скрыть пароли в логах", "redact secrets from logs", both("passwords, API keys, personal data", "пароли, API-ключи, персональные данные")),
        ]),
    ]))
    test = section("practice", "\n".join([
        head2("Which would a native speaker say?", "Какие фразы сказал бы носитель?",
              "Pick every sentence that sounds right to you, then check. [[Some are fine, most are not]].",
              "Отметьте все фразы, которые звучат правильно, и проверьте. [[Какие-то в порядке, большинство — нет]]."),
        "  <!-- DRAFT for Igor (SITE-PLAN.md NQ30): the test sentences. -->",
        ear_test(TEST, MSG_EN, MSG_RU, tg(note["tg_en"])),
    ]), cls=" sec--ear")
    return "\n\n".join([words, why, test])


NOTE = dict(
    slug="redact",
    iso="2026-10-07",
    date_short_en="Oct 2026", date_short_ru="октябрь 2026",
    date_long_en="7 October 2026", date_long_ru="7 октября 2026",
    linkedin="https://www.linkedin.com/feed/update/urn:li:activity:7513553712305319936/",
    from_linkedin=True,
    kind_en="Vocabulary", kind_ru="Лексика",
    count_en="redact · 8 phrases · a test", count_ru="redact · 8 фраз · тест",
    title_en="Say redact, get black bars.", title_ru="Скажете redact — получите чёрные полосы.",
    short_en="Say redact, get black bars", short_ru="Скажете redact — получите чёрные полосы",
    ledger_spec=f'{D("redact")} my text <span class="ledger__to" aria-hidden="true">→</span> {I("edit")} my text',
    card_en="Say redact, <em>get black bars.</em>", card_ru="Скажете redact — <em>получите чёрные полосы.</em>",
    card_spec='<span class="x">redact</span> my text<span class="to">→</span><span class="ok">edit</span> my text',
    # The post's opening joke as a headline; DRAFT in both languages.
    h1_en=["Say redact,", "get black bars."], h1_ru=["Скажете redact —", "получите чёрные полосы."],
    # The post's first line, then the answer. The English is a DRAFT.
    stand_en="Ask a colleague to {{redact}} your text, and you’ll get it back with black bars across it. [[When you fix a text, English says edit.]]",
    stand_ru="Попросите коллегу {{redact}} ваш текст — и вам вернут документ в чёрных полосах. [[Редактировать текст по-английски — edit.]]",
    figure=FIGURE,
    comment="/notes/redact/: Igor's LinkedIn post on redact and edit, set as a note. The Russian is his post, lightly cleaned; the English is a translation, a draft for Igor to confirm.",
    title="“Redact my text”? Redact vs edit — Igor Shatsev",
    title_ru_head="Редактировать по-английски: redact или edit? — Игорь Шацев",
    desc_en="Russian speakers ask colleagues to “redact” a text, but redact means blacking out parts of a document before it’s released. Eight phrases with редактировать and what English says (edit, editor), and a quick test.",
    desc_ru="«Redact my text» — частая ошибка: redact значит «скрыть часть документа». Как сказать «редактировать» по-английски: восемь фраз (edit, editor) и короткий тест.",
    og_title="Say redact, get black bars: redact vs edit — Igor Shatsev",
    og_desc="To redact a document is to black out parts of it. To improve a text, English says edit. Eight phrases and a test.",
    og_alt="Say redact, get black bars. A note by Igor Shatsev on the word redact.",
    ld_headline="Say redact, get black bars: redact is not редактировать",
    contact_lede_en="Mistakes like this are easier to hear from the outside. In the trial lesson I’ll tell you which ones you make. [[It’s 30 minutes, and it’s free]]. If we’re a good fit, we agree on a plan, online or in Yerevan.",
    contact_lede_ru="Такие ошибки проще услышать со стороны. На пробном занятии скажу, какие из них есть у вас. [[Это 30 минут, бесплатно, без обязательств]]. Если подойдём друг другу, составим план, онлайн или в Ереване.",
    tg_en="Hi! I came from your note about “redact”. I’d like to book a free trial English lesson.",
    tg_ru="Здравствуйте! Я с вашей заметки про «redact». Хочу записаться на бесплатное пробное занятие по английскому.",
    body=body,
)
