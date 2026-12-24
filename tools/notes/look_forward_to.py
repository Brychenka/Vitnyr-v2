"""/notes/look-forward-to/: "I look forward to hear from you", and the other
phrases where to is a preposition and the verb after it takes -ing. Asked for
by Igor on 2026-12-24; no LinkedIn post behind it, so every sentence is a
DRAFT for Igor (SITE-PLAN.md NQ44). The used-to note had one line of this
(He's used to working late) without the reason; the two now link to each other.

The check is "put it after to": I look forward to it, but not I want to it.
Agree is named as the exception (agreed to it, but agreed to help). Left out
on purpose: committed to, where both forms turn up, and prefer X to Y, which is a different question.
"""
from lib import both, ear_test, head2, hit, ladder, pull, register, section, strong, tg

D = lambda w: f'<del class="mark--specimen">{w}</del>'
I = lambda w: f'<ins class="mark--target">{w}</ins>'
CUT = lambda w: f'<span class="ear__cut">{w}</span>'
HIT = lambda w: f'<span class="hit">{w}</span>'
RU = lambda s: f'<span lang="ru">{s}</span>'

PHRASES = [
    (RU("Жду нашей встречи."), f"I’m looking forward to {I('seeing')} you."),
    (RU("Я привык работать из дома."), f"I’m used to {I('working')} from home."),
    (RU("Мы вот-вот подпишем договор."), f"We’re close to {I('signing')} the contract."),
    (RU("Так и не дошли руки ей позвонить."), f"I didn’t get around to {I('calling')} her."),
    (RU("Они против того, чтобы платить дважды."), f"They object to {I('paying')} twice."),
    (RU("Когда дело доходит до писем, я торможу."), f"When it comes to {I('writing')} emails, I’m slow."),
]

FITS = lambda verb: both(f"fits · to {verb}", f"подходит · to {verb}")
NOT = lambda verb: both(f"doesn’t fit · to {verb}", f"не подходит · to {verb}")
CHECK = [
    (f"I look forward to {I('it')}.", FITS("seeing")),
    (f"I’m used to {I('it')}.", FITS("working")),
    (f"I want to {D('it')}.", NOT("see")),
    (f"I used to {D('it')}.", NOT("work")),
]

# Five wrong, three right. One wrong sentence has -ing where the plain verb
# belongs, so "always pick -ing" doesn't pass the test.
TEST = [
    (f"I look forward to {CUT('hear')} from you.", False, "look forward to", "look forward to",
     f"I look forward to {I('hearing')} from you."),
    ("I’m happy to help.", True, "", "", ""),
    (f"I’m used to {CUT('get up')} early.", False, "be used to", "be used to",
     f"I’m used to {I('getting up')} early."),
    ("I used to work in a bank.", True, "", "", ""),
    (f"We decided to {CUT('moving')} the call.", False, "decide to", "decide to",
     f"We decided to {I('move')} the call."),
    (f"We’re close to {CUT('finish')}.", False, "close to", "close to",
     f"We’re close to {I('finishing')}."),
    ("I’m looking forward to the weekend.", True, "", "", ""),
    (f"When it comes to {CUT('cook')}, I’m hopeless.", False, "when it comes to", "when it comes to",
     f"When it comes to {I('cooking')}, I’m hopeless."),
]

FIGURE = ladder([
    ("С нетерпением жду вашего ответа.", "ru", "Russian · a noun", "по-русски · существительное"),
    (f"I look forward to {D('hear')} from you.", "en", "the habit", "привычка"),
    (f"I look forward to {I('hearing')} from you.", "en", "English · verb + -ing", "по-английски · глагол с -ing"),
], "Fig. 1. After this {{to}}, the verb takes -\u2060ing.",
   "Рис. 1. После этого {{to}} нужен глагол с\u00a0-\u2060ing.", "fig-look-forward")

MSG_EN = "Hi! I took the test in your note about “look forward to”: {n}/{t}. I’d like a free trial English lesson."
MSG_RU = "Здравствуйте! Мой результат в тесте из заметки про «look forward to»: {n}/{t}. Хочу записаться на бесплатное пробное занятие по английскому."


def body(note):
    words = section("words", "\n".join([
        head2("Does it fit?", "Подставьте it.",
              "Not sure which {{to}} you have? Put {{it}} after it. [[If {{it}} fits, the verb takes -\u2060ing. If it doesn’t, use the plain verb]].",
              "Не уверены, какое {{to}} перед вами? Подставьте после него {{it}}. [[Если {{it}} подходит, нужен глагол с\u00a0-\u2060ing. Не подходит — глагол в начальной форме]]."),
        register("Four phrases with it after to", "Четыре фразы: it после to",
                 [("Put it after to", "Подставляем it"), ("What you get", "Что получается")],
                 [[w, ("register__ipa", v)] for w, v in CHECK]),
        '  <h3 class="practice__h reveal"><span data-l="en">Where it fits</span><span data-l="ru">Где it подходит</span> '
        '<span class="practice__rule" data-en="to + -ing" data-ru="to + -ing">to + -ing</span></h3>',
        register("Six phrases with to and a verb in -ing", "Шесть фраз, где после to нужен глагол с -ing",
                 [("In Russian", "По-русски"), ("In English", "По-английски")],
                 [[ru, ("register__w", en)] for ru, en in PHRASES], cls=" register--pairs"),
        # Teacher's read, 2026-12-24: "I agreed to it" passes the check, but
        # the verb after agree to is plain.
        strong('  <p class="note-cite note-cite--but reveal"><span data-l="en">{{agree}} breaks the rule. {{I agreed to it}} is fine, but with a verb it’s {{I agreed to help}}.</span>'
        '<span data-l="ru">С {{agree}} проверка не работает. Можно сказать {{I agreed to it}}, но глагол будет без -\u2060ing: {{I agreed to help}}.</span></p>'),
        strong('  <p class="note-cite note-cite--also reveal"><span data-l="en">In an email, {{I look forward to}} is the formal version. {{I’m looking forward to}} is warmer.</span>'
        '<span data-l="ru">В письмах {{I look forward to}} звучит официальнее, а {{I’m looking forward to}} — теплее.</span></p>'),
    ]))
    why = section("why", "\n".join([
        head2("This to is a preposition.", "Здесь to — предлог.",
              "In {{I want to go}}, to only introduces the verb. In {{look forward to}} it’s a preposition, the same one as in {{welcome to Yerevan}}. After a preposition English needs a noun, or a verb turned into one with -\u2060ing: {{after calling}}, {{without asking}}. [[Russian has the same limit]]: you can’t put an infinitive straight after {{к}} either.",
              "В {{I want to go}} это просто частица при глаголе. А в {{look forward to}} — предлог, тот же, что и в {{welcome to Yerevan}}. После предлога нужно существительное или глагол с\u00a0-\u2060ing, который ведёт себя как существительное: {{after calling}}, {{without asking}}. [[То же самое с русским {{к}}]]: инфинитив сразу после него не поставишь."),
        pull([
            (f'близки {HIT("к")} подписанию', "close to signing", both("к + noun · to + -ing", "к + существительное · to + -ing")),
            (hit("близки к тому, чтобы подписать", "к тому, чтобы"), "close to signing", both("Russian has to add «тому, чтобы»", "без «тому, чтобы» не обойтись")),
            ("привык работать", "used to working", both("no к in Russian, so nothing warns you", "тут нет «к», вот и хочется сказать work")),
        ]),
        strong('  <p class="note-cite note-cite--also reveal"><span data-l="en">Don’t mix up the two. {{I used to work late}}: I did once, and don’t now. {{I’m used to working late}}: it no longer bothers me. <a class="note-source__link" href="/notes/used-to/">How used to sounds</a>.</span>'
        '<span data-l="ru">Не путайте. {{I used to work late}} — раньше работал допоздна, сейчас уже нет. {{I’m used to working late}} — привык, меня это уже не напрягает. <a class="note-source__link" href="/notes/used-to/">Как произносится used to</a>.</span></p>'),
    ]))
    test = section("practice", "\n".join([
        head2("Which would a native speaker say?", "Какие фразы сказал бы носитель?",
              "Pick every sentence that sounds right to you, then check. [[Both kinds of to are here]].",
              "Отметьте все фразы, которые звучат правильно, и проверьте. [[Оба to здесь вперемешку]]."),
        "  <!-- DRAFT for Igor (SITE-PLAN.md NQ44): the test sentences. -->",
        ear_test(TEST, MSG_EN, MSG_RU, tg(note["tg_en"])),
    ]), cls=" sec--ear")
    return "\n\n".join([words, why, test])


NOTE = dict(
    slug="look-forward-to",
    iso="2026-12-24",
    date_short_en="Dec 2026", date_short_ru="декабрь 2026",
    date_long_en="24 December 2026", date_long_ru="24 декабря 2026",
    from_linkedin=False,
    kind_en="Grammar", kind_ru="Грамматика",
    count_en="look forward to · 6 phrases · a test", count_ru="look forward to · 6 фраз · тест",
    title_en="English has two to’s.", title_ru="В английском два to.",
    short_en="English has two to’s", short_ru="В английском два to",
    ledger_spec=f'look forward to {D("hear")} <span class="ledger__to" aria-hidden="true">→</span> to {I("hearing")}',
    card_en="English has <em>two to’s.</em>", card_ru="В английском <em>два to.</em>",
    card_spec='look forward to <span class="x">hear</span><span class="to">→</span><span class="ok">hearing</span>',
    h1_en=["English has", "two to’s."], h1_ru=["В английском", "два to."],
    stand_en="“I look forward to hear from you” looks right, because that’s how we all learned our verbs: to go, to see, to hear. [[But this to is a preposition, like after or without, so the verb takes -\u2060ing: {{hearing}}.]]",
    stand_ru="«I look forward to hear from you» выглядит правильно. Глаголы мы так и учили: to go, to see, to hear. [[Но здесь to — предлог, как after или without, и после него нужен глагол с\u00a0-\u2060ing: {{hearing}}.]]",
    figure=FIGURE,
    comment="/notes/look-forward-to/: why look forward to takes -ing, and other phrases that do. Written for the site; a draft for Igor to confirm.",
    title="“Look forward to hear” or “hearing”? Why to takes -ing — Igor Shatsev",
    title_ru_head="Look forward to hear или hearing? Почему после to идёт -ing — Игорь Шацев",
    desc_en="It’s “I look forward to hearing from you”: here to is a preposition, so the verb takes -ing. One quick check, five more phrases like it, and a test.",
    desc_ru="Правильно — I look forward to hearing from you: to здесь предлог, и после него нужен глагол с -ing. Как быстро себя проверить, ещё пять таких фраз и короткий тест.",
    og_title="English has two to’s: look forward to hearing — Igor Shatsev",
    og_desc="Why it’s look forward to hearing, not hear. One quick check, six phrases and a test.",
    og_alt="English has two to’s. A note by Igor Shatsev on “look forward to”.",
    ld_headline="English has two to’s: why it’s look forward to hearing",
    contact_lede_en="Slips like this go out in email after email, and nobody writes back to correct them. In the trial lesson I’ll tell you which ones you make. [[It’s 30 minutes, and it’s free]]. If we’re a good fit, we agree on a plan, online or in Yerevan.",
    contact_lede_ru="Такие ошибки кочуют из письма в письмо, и никто вам о них не скажет. На пробном занятии покажу, какие есть у вас. [[Это 30 минут, бесплатно, без обязательств]]. Если подойдём друг другу, составим план, онлайн или в Ереване.",
    tg_en="Hi! I came from your note about “look forward to”. I’d like to book a free trial English lesson.",
    tg_ru="Здравствуйте! Я с вашей заметки про «look forward to». Хочу записаться на бесплатное занятие по английскому.",
    body=body,
)
