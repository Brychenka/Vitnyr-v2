"""/notes/feel/: "I feel myself good", the second specimen on /english/
(Igor kept it). Written for the note,
not yet line-edited by Igor. Note: the English page explains this one as a Russian "reflexive
ending built into the verb"; чувствую себя uses a separate reflexive word
(себя), not an ending, so this note says "reflexive word". The slug leaves
out "myself", which /english/ keeps hidden until the reader asks (W1).
Re-edited 2026-12-23 for the readers who look the phrase up: what it means,
whether it is slang, what to say. The meanings of "feel myself" follow
Longman ("not feel yourself") and Wiktionary ("feel oneself"), which calls
the confident sense informal, so the note says "close to slang"."""
from lib import both, head2, hit, ladder, practice, pull, register, section

D = lambda w: f'<del class="mark--specimen">{w}</del>'
I = lambda w: f'<ins class="mark--target">{w}</ins>'

PHRASES = [
    (f"I feel {D('myself')} good", f"I {I('feel')} good"),
    (f"I feel {D('myself')} tired", f"I {I('feel')} tired"),
    (f"I feel {D('myself')} better", f"I {I('feel')} better"),
    (f"How do you feel {D('yourself')}?", f"How do you {I('feel')}?"),
    (f"I feel {D('myself')} at home", f"I {I('feel')} at home"),
    (f"I felt {D('myself')} stupid", f"I {I('felt')} stupid"),
]
# DRAFT for Igor: what "feel myself" does mean, and where slang comes in.
MEANINGS = [
    ("I’m feeling myself today", both("Informal, close to slang: I like myself today, I feel confident or attractive.",
                                      "Разговорное, почти сленг: сегодня я себе нравлюсь, чувствую себя уверенно.")),
    ("I’m not feeling myself today", both("I’m not my usual self: a bit unwell, or just low.",
                                          "Я сегодня сам не свой: нездоровится или просто нет настроения.")),
    ("feel myself", both("Literally, touch myself, sometimes in a sexual sense.",
                         "Буквально — трогать себя, иногда в сексуальном смысле.")),
]
# "-\u2060self": the word joiner stops a line break between the hyphen and
# "self" (the heading broke as "keeps -" / "self for actions" at 1280px).
LOOKALIKES = [
    ("представиться", "introduce myself", both("an action · -\u2060self stays", "действие · -\u2060self на месте")),
    ("ушибиться", "hurt myself", both("an action · -\u2060self stays", "действие · -\u2060self на месте")),
    (hit("чувствую себя", "себя"), "I feel", both("a feeling · no -\u2060self", "ощущение · без -\u2060self")),
]
PRACTICE = [
    "I <b>feel</b> good today.",
    "I <b>feel</b> much better after the call.",
    "How do you <b>feel</b> about the new job?",
    "I <b>felt</b> nervous before the interview.",
    "Let me <b>introduce myself</b>.",
    "<b>Make yourself</b> at home.",
]

FIGURE = ladder([
    ("Я чувствую себя хорошо.", "ru", "Russian · with себя", "по-русски · с «себя»"),
    (f"I feel {D('myself')} good.", "en", "the habit", "привычка"),
    (f"I {I('feel')} good.", "en", "English · feel is enough", "по-английски · хватает feel"),
], "Fig. 1. {{feel}} works on its own. Nothing to add.",
   "Рис. 1. Хватает одного {{feel}}. Добавлять нечего.", "fig-feel")


def body(note):
    words = section("words", "\n".join([
        head2("One habit, six phrases.", "Одна привычка, шесть фраз.",
              "Wherever Russian says {{чувствую себя}}, [[English just says {{feel}}]].",
              "Там, где по-русски {{чувствую себя}}, [[по-английски просто {{feel}}]]."),
        register("Six phrases with an extra myself, and what English says", "Шесть фраз с лишним myself и как правильно",
                 [("What comes out", "Привычка"), ("What English says", "Правильно")],
                 [[w, ("register__w", r)] for w, r in PHRASES], cls=" register--pairs"),
        '  <h3 class="practice__h reveal"><span data-l="en">What feel myself does mean</span><span data-l="ru">А что тогда значит feel myself?</span> '
        '<span class="practice__rule" data-en="with no good after it" data-ru="если без good">with no good after it</span></h3>',
        register("Three meanings of feel myself", "Три значения feel myself",
                 [("What people say", "Как говорят"), ("What it means", "Что это значит")],
                 [[w, ("register__ipa", m)] for w, m in MEANINGS]),
    ]))
    why = section("why", "\n".join([
        head2("English keeps -\u2060self for actions.", "-\u2060self — это про действия.",
              "Russian can’t leave {{себя}} out: {{я чувствую хорошо}} sounds unfinished. English mostly saves {{myself}} for something you do to yourself: {{introduce myself}}, {{hurt myself}}. [[A feeling goes straight after {{feel}}.]]",
              "По-русски без {{себя}} не обойтись: {{я чувствую хорошо}} звучит так, будто фразу не договорили. А в английском {{myself}} обычно нужно, когда вы что-то делаете с собой: {{introduce myself}}, {{hurt myself}}. [[Ощущение ставят сразу после {{feel}}.]]"),
        pull(LOOKALIKES),
    ]))
    say = section("practice", "\n".join([
        head2("Say it out loud.", "Скажите вслух.",
              "{{feel}}, then the feeling. The last two are actions, so they keep {{-\u2060self}}.",
              "После {{feel}} сразу идёт ощущение. В двух последних фразах речь о действиях, там {{-\u2060self}} остаётся."),
        practice(PRACTICE, "i. is the specimen's own line; ii.–vi. were written for the note."),
    ]))
    return "\n\n".join([words, why, say])


NOTE = dict(
    slug="feel",
    iso="2026-11",
    date_short_en="Nov 2026", date_short_ru="ноябрь 2026",
    date_long_en="November 2026", date_long_ru="ноябрь 2026",
    from_linkedin=False,
    kind_en="Grammar", kind_ru="Грамматика",
    count_en="feel · 6 phrases", count_ru="feel · 6 фраз",
    title_en="Nothing to add.", title_ru="Добавлять нечего.",
    short_en="Nothing to add", short_ru="Добавлять нечего",
    ledger_spec=f'I feel {D("myself")} good <span class="ledger__to" aria-hidden="true">→</span> I {I("feel")} good',
    card_en="Nothing <em>to add.</em>", card_ru="Добавлять <em>нечего.</em>",
    card_spec='I feel <span class="x">myself</span> good<span class="to">→</span>I <span class="ok">feel</span> good',
    h1_en=["Nothing", "to add."], h1_ru=["Добавлять", "нечего."],
    stand_en="“I feel myself good” isn’t slang or an idiom. It’s {{я чувствую себя хорошо}} translated word for word, and one of the mistakes I hear most. [[In English, just say {{I feel good}}.]]",
    stand_ru="«I feel myself good» — это «я чувствую себя хорошо», переведённое слово в слово. Это не сленг и не идиома. Обычная ошибка, одна из самых частых, что я слышу. [[По-английски говорят просто {{I feel good}}.]]",
    figure=FIGURE,
    comment="/notes/feel/: the English page's second specimen as a note.",
    title="“I feel myself good”: meaning, and is it slang? — Igor Shatsev",
    title_ru_head="I feel myself good: что значит и сленг ли это? — Игорь Шацев",
    desc_en="It’s the Russian «я чувствую себя хорошо» translated word for word, and it isn’t slang. In English, say “I feel good”. Plus what “feeling myself” does mean.",
    desc_ru="Так дословно переводят «я чувствую себя хорошо». Это не сленг: по-английски говорят I feel good. И что на самом деле значит feeling myself.",
    og_title="Nothing to add: “I feel myself good” — Igor Shatsev",
    og_desc="feel works on its own. Six phrases, and when -self does belong.",
    og_alt="Nothing to add. A note by Igor Shatsev on “I feel myself good”.",
    ld_headline="Nothing to add: why Russian speakers say “I feel myself good”",
    contact_lede_en="Habits like this one sit so deep you stop hearing them. In the trial lesson they’re quick to find. [[It’s 30 minutes, and it’s free]]. If we’re a good fit, we agree on a plan, online or in Yerevan.",
    contact_lede_ru="Такие привычки сидят так глубоко, что их перестаёшь слышать. На пробном занятии их легко найти. [[Это 30 минут, бесплатно, без обязательств]]. Если подойдём друг другу, составим план, онлайн или в Ереване.",
    tg_en="Hi! I came from your note about “I feel myself”. I'd like to book a free trial English lesson.",
    tg_ru="Здравствуйте! Я с вашей заметки про «I feel myself». Хочу записаться на бесплатное занятие по английскому.",
    body=body,
)
