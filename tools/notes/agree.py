"""/notes/agree/: "I am agree", the first specimen on /english/. Built as a
preview on 2026-11-20 (NOTES-COUNCIL K7), parked on feature/notes-agree
(c4e6e17), published on Igor's word on 2026-12-02 and ported to the
current generator. The standfirst reuses the specimen's explanation;
everything else (forms, look-alikes, practice, the Russian) was written
for the note and is a DRAFT for Igor (SITE-PLAN.md NQ38). The slug leaves
out "am": on /english/ that word stays hidden until the reader asks for it
(W1, J6(b)), and the specimen links here."""
from lib import both, head2, hit, ladder, practice, pull, register, section, spec_pair

D = lambda w: f'<del class="mark--specimen">{w}</del>'
I = lambda w: f'<ins class="mark--target">{w}</ins>'

FORMS = [
    (f"I {D('am')} agree", f"I {I('agree')}"),
    (f"I{D('’m')} not agree", f"I {I('don’t')} agree"),
    (f"{D('Are')} you agree?", f"{I('Do')} you agree?"),
    (f"We {D('are')} agree", f"We {I('agree')}"),
    (f"He {D('is')} agree", f"He {I('agrees')}"),
    (f"I {D('was')} agree", f"I {I('agreed')}"),
]
LOOKALIKES = [
    ("уверен", "I’m sure", both("adjective · am stays", "прилагательное · am на месте")),
    ("готов", "I’m ready", both("adjective · am stays", "прилагательное · am на месте")),
    ("прав", "I’m right", both("adjective · am stays", "прилагательное · am на месте")),
    (hit("согласен", "согласен"), "I agree", both("verb · no am", "глагол · без am")),
]
PRACTICE = [
    "I <b>agree</b> with your point.",
    "I <b>don’t agree</b> with the estimate.",
    "<b>Do</b> you <b>agree</b> with the plan?",
    "We all <b>agree</b> on the deadline.",
    "She <b>agreed</b> to the new terms.",
    "I’m sure, and I <b>agree</b>.",
]

FIGURE = ladder([
    ("Я согласен.", "ru", "Russian · an adjective", "по-русски · прилагательное"),
    (f"I {D('am')} agree.", "en", "the habit", "привычка"),
    (f"I {I('agree')}.", "en", "English · a verb", "по-английски · глагол"),
], "Fig. 1. The same meaning: Russian says it with an adjective, English with the verb {{agree}}.",
   "Рис. 1. Смысл тот же, но по-русски это прилагательное, а по-английски — глагол {{agree}}.", "fig-agree")


def body(note):
    words = section("words", "\n".join([
        head2("One habit, six forms.", "Одна привычка, шесть форм.",
              "The same extra word slips into questions, negatives, the past and every person. Each line: [[what comes out, and what English says]].",
              "Одно и то же лишнее слово пролезает в вопросы, отрицания, прошедшее время и во все лица. В каждой строке — [[как говорят и как правильно]]."),
        spec_pair(f"I {D('am')} agree with you.", f"I {I('agree')} with you."),
        register("Six forms of “I am agree”, and what English says", "Шесть форм «I am agree» и как по-английски",
                 [("What comes out", "Как говорят"), ("What English says", "Как правильно")],
                 [[w, ("register__w", r)] for w, r in FORMS], cls=" register--pairs"),
        # DRAFT for Igor (NQ38): where be + agreed is right.
        '  <p class="note-cite note-cite--but reveal"><span data-l="en">Agreed does turn up after be: We’re agreed (formal), It was agreed that we’d wait. But am before plain agree never works.</span>'
        '<span data-l="ru">Agreed после be бывает: We’re agreed (в официальной речи), It was agreed that we’d wait. А вот am перед agree в начальной форме не ставят никогда.</span></p>',
    ]))
    why = section("why", "\n".join([
        head2("Russian says it with an adjective.", "По-русски это прилагательное.",
              "In Russian, {{уверен}}, {{готов}}, {{прав}} and {{согласен}} are all adjectives. The first three are adjectives in English too, with am, so the fourth gets an am out of habit. [[But agree is a verb]].",
              "«Уверен», «готов», «прав», «согласен» — по-русски это всё прилагательные. Первые три и в английском прилагательные, перед ними нужен am. Вот его по привычке и ставят перед четвёртым. [[А agree — глагол]]."),
        pull(LOOKALIKES),
    ]))
    say = section("practice", "\n".join([
        head2("Say it out loud.", "Скажите вслух.",
              "The last line is the trap: sure keeps its am, and agree doesn’t take one.",
              "Последняя фраза — ловушка: у sure am остаётся, а у agree его нет."),
        practice(PRACTICE, "i. is the specimen's own line; ii.–vi. were written for the note."),
    ]))
    return "\n\n".join([words, why, say])


NOTE = dict(
    slug="agree",
    interview=True,   # its mistake stands on /english/interviews/
    iso="2026-12",
    date_short_en="Dec 2026", date_short_ru="декабрь 2026",
    date_long_en="December 2026", date_long_ru="декабрь 2026",
    from_linkedin=False,
    kind_en="Grammar", kind_ru="Грамматика",
    count_en="agree · 6 forms", count_ru="agree · 6 форм",
    title_en="An adjective or a verb?", title_ru="Прилагательное или глагол?",
    short_en="An adjective or a verb?", short_ru="Прилагательное или глагол?",
    ledger_spec=f'I {D("am")} agree <span class="ledger__to" aria-hidden="true">→</span> I {I("agree")}',
    card_en="An adjective <em>or a verb?</em>", card_ru="Прилагательное <em>или глагол?</em>",
    card_v=2,  # the first card said "A state or an action?"
    card_spec='I <span class="x">am</span> agree<span class="to">→</span>I <span class="ok">agree</span>',
    h1_en=["An adjective", "or a verb?"], h1_ru=["Прилагательное", "или глагол?"],
    stand_en="“I am agree” is a mistake I hear a lot. The Russian word behind it, {{согласен}}, is an adjective, so am feels right. [[But agree is a verb, and it doesn’t need one.]] Add am anyway and you’re still understood, so nobody catches the mistake, and it lives on for years.",
    stand_ru="«I am agree» я слышу очень часто. Русское {{согласен}} — прилагательное, вот и хочется добавить am. [[А agree — глагол, никакого am ему не нужно.]] Вас всё равно понимают, поэтому никто не поправляет, и ошибка живёт годами.",
    figure=FIGURE,
    comment="/notes/agree/: the English page's first specimen as a note.",
    title="“I am agree” or “I agree”? An adjective or a verb — Igor Shatsev",
    title_ru_head="I am agree или I agree? Почему русскоязычные говорят am — Игорь Шацев",
    desc_en="Why Russian speakers say “I am agree”, and the six forms the habit takes: I’m not agree, are you agree, I was agree. Agree is a verb; согласен is an adjective.",
    desc_ru="Почему русскоязычные говорят «I am agree» и в каких шести формах живёт эта привычка: I’m not agree, are you agree, I was agree. Agree — глагол, а «согласен» — прилагательное.",
    og_title="An adjective or a verb? “I am agree” — Igor Shatsev",
    og_desc="Agree is a verb, so it doesn’t need am. Six forms of one habit, and the fix.",
    og_alt="An adjective or a verb? A note by Igor Shatsev on “I am agree”.",
    ld_headline="An adjective or a verb? Why Russian speakers say “I am agree”",
    contact_lede_en="Mistakes like this are easier to hear from the outside. In the trial lesson I’ll tell you which ones you make. [[It’s 30 minutes, and it’s free]]. If we’re a good fit, we agree on a plan, online or in Yerevan.",
    contact_lede_ru="Такие ошибки проще услышать со стороны. На пробном занятии скажу, какие из них есть у вас. [[Это 30 минут, бесплатно, без обязательств]]. Если подойдём друг другу, составим план, онлайн или в Ереване.",
    tg_en="Hi! I came from your note about “I am agree”. I’d like to book a free trial English lesson.",
    tg_ru="Здравствуйте! Я с вашей заметки про «I am agree». Хочу записаться на пробное занятие по английскому.",
    body=body,
)
