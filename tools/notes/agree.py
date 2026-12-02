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
    ("Я согласен.", "ru", "Russian · a state", "по-русски · состояние"),
    (f"I {D('am')} agree.", "en", "the habit", "привычка"),
    (f"I {I('agree')}.", "en", "English · an action", "по-английски · действие"),
], "Fig. 1. The same meaning: Russian uses a word for a state, English a verb, {{agree}}.",
   "Рис. 1. Смысл тот же: в русском — слово-состояние, в английском — глагол {{agree}}.", "fig-agree")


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
        '  <p class="note-cite reveal"><span data-l="en">Agreed does turn up after be: We’re agreed (formal), It was agreed that we’d wait. But am before plain agree never works.</span>'
        '<span data-l="ru">Agreed после be бывает: We’re agreed (в официальной речи), It was agreed that we’d wait. А вот am перед agree в начальной форме не ставят никогда.</span></p>',
    ]))
    why = section("why", "\n".join([
        head2("Russian says it with an adjective.", "По-русски это прилагательное.",
              "Russian describes {{уверен}}, {{готов}}, {{прав}} and {{согласен}} all as states. English keeps three of them as adjectives with am, which is why the fourth slips through: [[agree is a verb]].",
              "«Уверен», «готов», «прав», «согласен» — в русском все четыре описывают состояние. В английском три из них так и остаются прилагательными с am, поэтому четвёртое и проскакивает: [[agree — это глагол]]."),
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
    iso="2026-12",
    date_short_en="Dec 2026", date_short_ru="декабрь 2026",
    date_long_en="December 2026", date_long_ru="декабрь 2026",
    from_linkedin=False,
    kind_en="Grammar", kind_ru="Грамматика",
    count_en="agree · 6 forms", count_ru="agree · 6 форм",
    title_en="A state or an action?", title_ru="Состояние или действие?",
    short_en="A state or an action?", short_ru="Состояние или действие?",
    ledger_spec=f'I {D("am")} agree <span class="ledger__to" aria-hidden="true">→</span> I {I("agree")}',
    card_en="A state <em>or an action?</em>", card_ru="Состояние <em>или действие?</em>",
    card_spec='I <span class="x">am</span> agree<span class="to">→</span>I <span class="ok">agree</span>',
    h1_en=["A state", "or an action?"], h1_ru=["Состояние", "или действие?"],
    stand_en="“I am agree” is one of the three mistakes I hear most often. The Russian word behind it, {{согласен}}, describes a state. [[In English, agree is already the action.]] Add am anyway and you’re still understood, so nobody catches the mistake, and it lives on for years.",
    stand_ru="«I am agree» — одна из трёх ошибок, которые я слышу чаще всего. Русское {{согласен}} описывает состояние. [[А английское agree — уже действие.]] С am фраза всё равно понятна, поэтому ошибку никто не ловит, и она живёт годами.",
    figure=FIGURE,
    comment="/notes/agree/: the English page's first specimen as a note.",
    title="“I am agree” or “I agree”? A state or an action — Igor Shatsev",
    title_ru_head="I am agree или I agree? Почему русскоязычные говорят am — Igor Shatsev",
    desc_en="Why Russian speakers say “I am agree”, and the six forms the habit takes: I’m not agree, are you agree, I was agree. Agree is a verb; согласен is a state.",
    desc_ru="Почему русскоязычные говорят «I am agree» и в каких шести формах живёт эта привычка: I’m not agree, are you agree, I was agree. Agree — глагол, а «согласен» — состояние.",
    og_title="A state or an action? “I am agree” — Igor Shatsev",
    og_desc="Agree is already the action. Six forms of one habit, and the fix.",
    og_alt="A state or an action? A note by Igor Shatsev on “I am agree”.",
    ld_headline="A state or an action? Why Russian speakers say “I am agree”",
    contact_lede_en="Habits like this one sound fine to the speaker, so they rarely get caught. In the trial lesson I’ll catch them as you talk. [[It’s 30 minutes, free, no strings attached]]. If we’re a good fit, we agree on a plan, online or in Yerevan.",
    contact_lede_ru="Такие привычки звучат для говорящего нормально, поэтому их редко ловят. На пробном занятии я буду замечать их прямо по ходу разговора. [[Это 30 минут, бесплатно, без обязательств]]. Если подойдём друг другу, составим план, онлайн или в Ереване.",
    tg_en="Hi! I came from your note about “I am agree”. I’d like to book a free trial English lesson.",
    tg_ru="Здравствуйте! Я с вашей заметки про «I am agree». Хочу записаться на бесплатное занятие по английскому.",
    body=body,
)
